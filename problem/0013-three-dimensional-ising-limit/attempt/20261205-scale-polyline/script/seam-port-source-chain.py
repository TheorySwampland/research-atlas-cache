"""Run independent source-conditioned Gibbs chains and report their Monte Carlo error."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
from functools import partial
import gzip
from io import StringIO
import json
from math import sqrt
from pathlib import Path
from statistics import fmean, variance
import subprocess
from tempfile import TemporaryDirectory
from time import monotonic

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
STEM = "seam-port-source-chain"
BETA = 0.221654626
TARGET_SE = 0.02
PAIRINGS = ("straight", "cross")
EVENTS = (
    "direct", "projected", "full", "left", "right", "half", "both", "seam_needed",
    "union_extra", "odd_retained", "single_odd", "odd_loss",
)
DIAGNOSTICS = (
    "odd_seam_i", "odd_seam_j", "size_i", "size_j", "odd_i", "odd_j",
    "i_x", "i_y", "i_z", "j_x", "j_y", "j_z",
)


def configuration(text):
    try:
        side_text, strength_text = text.split(":")
        side, strength = int(side_text), float(strength_text)
    except ValueError as error:
        raise argparse.ArgumentTypeError("use L:strength") from error
    if side < 8 or side > 64 or side % 4 or not 0 < strength <= BETA:
        raise argparse.ArgumentTypeError("L must be a multiple of four in [8, 64], 0 < strength <= beta")
    return side, strength


def read_trace(trace, side, burn, draws, thin):
    reader = csv.DictReader(StringIO(trace), delimiter="\t")
    scopes = ("own", "joint") if "own_i_left" in reader.fieldnames else ()
    counts = [f"{scope}_{color}_{shore}" for scope in scopes
              for color in ("i", "j") for shore in ("left", "right")]
    conjunctions = [f"{scope}_one_{shore}" for scope in scopes
                    for shore in ("left", "right", "either", "both", "either_full")]
    series = {key: [] for key in (*EVENTS, *DIAGNOSTICS, *counts, *conjunctions)}
    for row in reader:
        index = len(series["full"])
        if int(row["sweep"]) != burn + thin * (index + 1):
            raise ValueError("recorded sweep did not match requested burn/thin")
        for key in (*EVENTS[:-1], *DIAGNOSTICS[:-6]):
            series[key].append(int(row[key]))
        series["odd_loss"].append(int(row["full"]) - int(row["odd_retained"]))
        for key in counts:
            series[key].append(int(row[key]))
        for scope in scopes:
            left = all(int(row[f"{scope}_{color}_left"]) == 1 for color in ("i", "j"))
            right = all(int(row[f"{scope}_{color}_right"]) == 1 for color in ("i", "j"))
            for shore, event in (("left", left), ("right", right), ("either", left or right),
                                 ("both", left and right), ("either_full", (left or right) and int(row["full"]))):
                series[f"{scope}_one_{shore}"].append(int(event))
        for mark in ("i", "j"):
            site = int(row[mark])
            x, yz = divmod(site, side * side)
            y, z = divmod(yz, side)
            for axis, value in zip("xyz", (x, y, z)):
                series[f"{mark}_{axis}"].append(value)
    if len(series["full"]) != draws:
        raise ValueError("incomplete Gibbs trace")
    return series


def obtain_trace(binary, output, burn, draws, thin, deep_ports, resume, task):
    side, strength, pairing, chain, seed = task
    start = "dense" if chain % 2 else "path"
    filename = output / f"L{side}-s{strength:.12g}-{pairing}-{chain:02d}.tsv.gz"
    began = monotonic()
    rss = None
    reused = binary is None or (resume and filename.is_file())
    if reused:
        with gzip.open(filename, "rt") as stream:
            trace = stream.read()
    else:
        command = [binary, side, strength, pairing, seed, start, burn, draws, thin]
        if deep_ports and pairing == "cross":
            command.append("--deep-ports")
        process = subprocess.run(list(map(str, command)), capture_output=True, text=True)
        if process.returncode:
            raise RuntimeError(f"chain {task} failed: {process.stderr.strip()}")
        trace = process.stdout
        label, _, value = process.stderr.strip().partition(" ")
        if label == "peak_rss_bytes":
            rss = int(value)
    series = read_trace(trace, side, burn, draws, thin)
    if not reused:
        staged = filename.with_suffix(".tmp")
        with gzip.open(staged, "wt", compresslevel=3) as stream:
            stream.write(trace)
        staged.replace(filename)
    record = {
        "chain": chain, "seed": seed, "start": start,
        "trace": str(filename.relative_to(OUTPUT)),
        "elapsed_seconds": round(monotonic() - began, 3) if not reused else None,
        "peak_rss_bytes": rss,
    }
    return (side, strength, pairing), record, series


def positive_sequence_time(chains):
    """Within-chain pooled autocovariances with initial monotone positive pairs."""
    length = len(chains[0])
    means = list(map(fmean, chains))
    centered = [[point - middle for point in chain] for chain, middle in zip(chains, means)]
    zero = sum(sum(point * point for point in chain) for chain in centered)
    if not zero:
        return None

    def rho(lag):
        return (sum(sum(a * b for a, b in zip(chain[:length - lag], chain[lag:]))
                    for chain in centered) / zero)

    total = prior = 1 + rho(1)
    for lag in range(2, min(length // 4, 256), 2):
        adjacent = rho(lag) + rho(lag + 1)
        if adjacent <= 0:
            break
        prior = min(prior, adjacent)
        total += prior
    return max(1., 2 * total - 1)


def split_rhat(chains):
    half = len(chains[0]) // 2
    parts = [piece for values in chains for piece in (values[:half], values[-half:])]
    within = fmean(variance(piece) for piece in parts)
    if not within:
        return None
    between = half * variance([fmean(piece) for piece in parts])
    return sqrt(((half - 1) * within + between) / (half * within))


def summarize(chains):
    draws = len(chains[0])
    total = len(chains) * draws
    means = list(map(fmean, chains))
    grand = fmean(means)
    single_draw_var = sum(sum((v - grand)**2 for v in chain) for chain in chains) / (total - 1)
    independent_chain_se = sqrt(variance(means) / len(chains))
    autocorrelation_time = positive_sequence_time(chains)
    batch_errors = {}
    for size in (16, 64, 256):
        if draws < 4 * size:
            continue
        means_at_size = [fmean(chain[i:i + size]) for chain in chains
                         for i in range(0, draws - size + 1, size)]
        batch_errors[str(size)] = sqrt(variance(means_at_size) / len(means_at_size))
    autocorrelation_se = sqrt(single_draw_var * autocorrelation_time / total) if autocorrelation_time else None
    se = (max(independent_chain_se, autocorrelation_se or 0, *batch_errors.values())
          if single_draw_var else None)
    return {
        "mean": grand, "se": se, "independent_chain_se": independent_chain_se,
        "batch_se": batch_errors, "autocorrelation_se": autocorrelation_se,
        "autocorrelation_time_records": autocorrelation_time, "split_rhat": split_rhat(chains),
        "conservative_ess": min(float(total), single_draw_var / se**2) if se else None,
        "early_mean": fmean(fmean(chain[:draws // 2]) for chain in chains),
        "late_mean": fmean(fmean(chain[-(draws // 2):]) for chain in chains),
        "path_mean": fmean(means[::2]), "dense_mean": fmean(means[1::2]), "chain_mean": means,
    }


def report(key, records, target_se):
    side, strength, pairing = key
    records.sort(key=lambda row: row[0]["chain"])
    series = [trace for _, trace in records]
    estimates = {name: summarize([chain[name] for chain in series]) for name in series[0]}
    target = estimates["full"]["se"]
    direct_error = estimates["direct"]["se"]
    return {
        "side": side, "strength": strength, "window_size": (side // 4)**3, "pairing": pairing,
        "chains": [meta for meta, _ in records], "estimate": estimates,
        "target_se_achieved_for_full": target is not None and target <= target_se,
        "target_se_achieved_for_direct": direct_error is not None and direct_error <= target_se,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--point", type=configuration, required=True, action="append")
    parser.add_argument("--pairing", choices=(*PAIRINGS, "both"), default="both")
    parser.add_argument("--tag", required=True)
    parser.add_argument("--chains", type=int, default=8)
    parser.add_argument("--burn", type=int, default=512)
    parser.add_argument("--draws", type=int, default=2048)
    parser.add_argument("--thin", type=int, default=1)
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--seed-base", type=int, default=2026120613)
    parser.add_argument("--deep-ports", action="store_true")
    parser.add_argument("--target-se", type=float, default=TARGET_SE)
    reuse = parser.add_mutually_exclusive_group()
    reuse.add_argument("--report-only", action="store_true")
    reuse.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    if len(set(args.point)) != len(args.point):
        parser.error("--point must not repeat an L/strength setting")
    if args.chains < 4 or args.chains % 2 or args.burn < 0 or args.draws < 16 or args.thin < 1 or args.jobs < 1:
        parser.error("need an even --chains >= 4, --burn >= 0, --draws >= 16, --thin >= 1, --jobs >= 1")
    if not args.tag.replace("-", "").isalnum():
        parser.error("tag may only contain letters, numbers and hyphens")
    if not 0 < args.target_se < 0.5:
        parser.error("--target-se must be in (0, 0.5)")
    output = OUTPUT / f"{STEM}-{args.tag}"
    pairings = PAIRINGS if args.pairing == "both" else (args.pairing,)
    manifest = {"points": args.point, "pairings": pairings, "chains": args.chains, "burn": args.burn,
                "draws": args.draws, "thin": args.thin, "seed_base": args.seed_base}
    if args.deep_ports:
        manifest["deep_ports"] = True
    if args.target_se != TARGET_SE:
        manifest["target_se"] = args.target_se
    manifest_text = json.dumps(manifest, indent=2) + "\n"
    old_meta = {}
    if args.report_only or args.resume:
        if (output / "run.json").read_text() != manifest_text:
            parser.error("arguments do not match recorded run")
        previous = output / "summary.json"
        if previous.is_file():
            old_meta = {row["trace"]: row for result in json.loads(previous.read_text())["results"]
                        for row in result["chains"]}
    else:
        output.mkdir()
        (output / "run.json").write_text(manifest_text)

    groups = {(side, strength, pairing): [] for side, strength in args.point for pairing in pairings}
    # Interleave initializations, source pairings and sizes under limited parallelism.
    jobs = [(side, strength, pairing, chain,
             args.seed_base + 1_000_000 * point + 100_000 * PAIRINGS.index(pairing) + chain)
            for chain in range(args.chains)
            for point, (side, strength) in enumerate(args.point) for pairing in pairings]
    with TemporaryDirectory() as temp:
        binary = None
        if not args.report_only:
            binary = Path(temp) / STEM
            subprocess.run(["clang++", "-std=c++17", "-O3", "-DNDEBUG", "-Wno-return-type",
                            str(HERE / f"{STEM}.cpp"), "-o", str(binary)], check=True)
        worker = partial(obtain_trace, binary, output, args.burn, args.draws, args.thin, args.deep_ports, args.resume)
        with ThreadPoolExecutor(max_workers=args.jobs) as executor:
            for future in as_completed([executor.submit(worker, job) for job in jobs]):
                key, meta, trace = future.result()
                if meta["elapsed_seconds"] is None:
                    meta = old_meta.get(meta["trace"], meta)
                groups[key].append((meta, trace))
                print(key, meta["chain"], meta["elapsed_seconds"], flush=True)
    summary = {
        **manifest, "beta": BETA, "target_probability_se": args.target_se,
        "monte_carlo_error": ("Maximum of independent-chain, batch-means, and initial positive-sequence "
                              "estimates. Constant observations carry no estimated SE."),
        "results": [report(key, records, args.target_se) for key, records in groups.items()],
    }
    (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")


if __name__ == "__main__":
    main()
