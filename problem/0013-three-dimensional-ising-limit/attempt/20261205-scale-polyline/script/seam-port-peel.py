"""Measure three generations of two-source port peeling on calibrated free boxes."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
from functools import partial
from io import StringIO
import json
from math import sqrt
from pathlib import Path
from statistics import fmean, variance
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
POINTS = {8: 0.110846, 16: 0.116798, 24: 0.125690, 32: 0.126016}
DEPTH = 3
STEM = "seam-port-peel"


def run_chain(binary, burn, draws, thin, seed_base, job):
    side, chain = job
    start = "dense" if chain % 2 else "path"
    seed = seed_base + 100_000 * side + chain
    command = [binary, side, POINTS[side], seed, start, burn, draws, thin]
    result = subprocess.run(list(map(str, command)), capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f"L{side} chain {chain}: {result.stderr.strip()}")
    totals = Counter()
    series = {name: [] for name in ("full", *(f"{d}_any" for d in range(1, DEPTH + 1)))}
    reader = csv.DictReader(StringIO(result.stdout), delimiter="\t")
    for n, row in enumerate(reader, start=1):
        if int(row.pop("sweep")) != burn + thin * n:
            raise RuntimeError("recorded sweep does not match requested burn and thinning")
        values = {key: int(value) for key, value in row.items()}
        totals.update(values)
        for key, trace in series.items():
            trace.append(values[key])
        for depth in range(1, DEPTH + 1):
            totals[f"{depth}_live_exact_{values[f'{depth}_live']}"] += 1
            totals[f"{depth}_hit_multiple"] += values[f"{depth}_hit"] >= 2
            totals[f"{depth}_proper_hole_multiple"] += values[f"{depth}_proper_hole_hit"] >= 2
            totals[f"{depth}_had_unresolved"] += values[f"{depth}_unresolved"] > 0
    if len(series["full"]) != draws:
        raise RuntimeError("incomplete source-current trace")
    for depth in range(1, DEPTH + 1):
        for k in range(2**depth + 1):
            totals.setdefault(f"{depth}_live_exact_{k}", 0)
    print(f"L{side} chain {chain} complete ({totals['full']} four-source meetings)", flush=True)
    meta = {"side": side, "chain": chain, "seed": seed, "start": start, "draws": draws}
    return meta, totals, series


def ratio(chains, numerator, denominator):
    top = [chain[numerator] for chain in chains]
    bottom = [chain[denominator] for chain in chains]
    a, b = sum(top), sum(bottom)
    estimate = {"numerator": a, "denominator": b, "mean": a / b if b else None, "se": None}
    if a and all(b > d for d in bottom) and any(x * b != y * a for x, y in zip(top, bottom)):
        leave_one = [(a - n) / (b - d) for n, d in zip(top, bottom)]
        middle = fmean(leave_one)
        estimate["se"] = sqrt((len(chains) - 1) / len(chains) * sum((p - middle)**2 for p in leave_one))
    return estimate


def split_rhat(series):
    half = len(series[0]) // 2
    chunks = [chunk for chain in series for chunk in (chain[:half], chain[-half:])]
    within = fmean(variance(chunk) for chunk in chunks)
    if not within:
        return None
    between = half * variance([fmean(chunk) for chunk in chunks])
    return sqrt(((half - 1) * within + between) / (half * within))


def report(side, rows):
    counts = [Counter({"draws": meta["draws"], **total}) for meta, total, _ in rows]
    trace = [series for _, _, series in rows]
    diagnostics = {}
    for key in trace[0]:
        values = [chain[key] for chain in trace]
        diagnostics[key] = {
            "split_rhat": split_rhat(values),
            "path_mean": fmean(fmean(chain) for chain in values[::2]),
            "dense_mean": fmean(fmean(chain) for chain in values[1::2]),
        }
    layers = []
    for depth in range(1, DEPTH + 1):
        prefix = f"{depth}_"
        metrics = {key[len(prefix):]: ratio(counts, key, "draws") for key in counts[0] if key.startswith(prefix)}
        for name in ("any", "cumulative", "proper_any", "hole_any", "proper_hole_any", "hit_multiple",
                     "proper_hole_multiple"):
            metrics[f"{name}_given_full"] = ratio(counts, prefix + name, "full")
        for name in ("live0", "live1", "live2", "both", "proper_both", "parent_any", "raw_both"):
            metrics[f"{name}_per_split"] = ratio(counts, prefix + name, prefix + "split")
        metrics["both_given_any_sister_hit"] = ratio(counts, prefix + "both", prefix + "parent_any")
        metrics["proper_hole_both_given_any_sister_hit"] = ratio(counts, prefix + "proper_hole_both",
                                                               prefix + "proper_hole_parent_any")
        metrics["live_per_split"] = ratio(counts, prefix + "live", prefix + "split")
        metrics["hole_hit_per_inheriting_live"] = ratio(counts, prefix + "hole_hit", prefix + "inherited_hole_live")
        layers.append(metrics)
    return {
        "side": side, "strength": POINTS[side], "full": ratio(counts, "full", "draws"),
        "diagnostic": diagnostics, "layer": layers,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", nargs="+", type=int, choices=POINTS, default=list(POINTS))
    parser.add_argument("--chains", type=int, default=8)
    parser.add_argument("--burn", type=int, default=640)
    parser.add_argument("--draws", type=int, default=1024)
    parser.add_argument("--thin", type=int, default=1)
    parser.add_argument("--jobs", type=int, choices=(1, 2), default=2)
    parser.add_argument("--seed-base", type=int, default=2026120653)
    parser.add_argument("--tag", default="")
    args = parser.parse_args()
    if len(set(args.side)) != len(args.side):
        parser.error("each side length must be distinct")
    if args.chains < 4 or args.chains % 2 or args.burn < 0 or args.draws < 4 or args.thin < 1:
        parser.error("need an even chain count of at least four, burn >= 0, draws >= 4 and thin >= 1")
    if args.tag and not args.tag.replace("-", "").isalnum():
        parser.error("tag must contain only letters, digits and hyphens")
    stem = f"{STEM}-{args.tag}" if args.tag else STEM
    jobs = [(side, chain) for side in args.side for chain in range(args.chains)]
    with TemporaryDirectory() as directory:
        binary = Path(directory) / STEM
        subprocess.run(["clang++", "-std=c++17", "-O3", "-DNDEBUG", "-Wno-return-type",
                        str(HERE / f"{STEM}.cpp"), "-o", str(binary)], check=True)
        worker = partial(run_chain, binary, args.burn, args.draws, args.thin, args.seed_base)
        with ThreadPoolExecutor(max_workers=args.jobs) as executor:
            rows = list(executor.map(worker, jobs))
    columns = list(rows[0][0]) + sorted(rows[0][1])
    with (OUTPUT / f"{stem}.tsv").open("w") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for meta, count, _ in rows:
            writer.writerow({**meta, **count})
    summary = {
        "pairing": "cross", "chains": args.chains, "burn": args.burn, "draws": args.draws,
        "thin": args.thin, "seed_base": args.seed_base,
        "monte_carlo_error": "Delete-one-chain jackknife over whole independent chains.",
        "result": [report(side, [row for row in rows if row[0]["side"] == side]) for side in args.side],
    }
    (OUTPUT / f"{stem}.json").write_text(json.dumps(summary, indent=2) + "\n")


if __name__ == "__main__":
    main()
