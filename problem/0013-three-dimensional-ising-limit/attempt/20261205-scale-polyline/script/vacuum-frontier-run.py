"""Read mass-doubling mechanisms at fixed stopping times in double vacuum currents."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
import json
from math import fsum, isfinite, sqrt
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
SOURCE = HERE / "vacuum-frontier.cpp"
LEVELS = (4, 8, 16, 32)
BETA = 0.221654626
FORMAT = "vacuum-frontier/1"
COLUMNS = ("attempted", "reached", "observed_double", "already_double",
           "one_exterior", "several_exterior", "large_parity_fraction_sum")
PARITY_COLUMNS = ("attempted", "reached", "observed_double",
                  "parity_reached", "parity_observed_double")
ROLES = ("FK-A", "FK-B", "parity-A", "parity-B", "sprinkle", "anchor")


def write_report(path, data):
    pending = path.with_suffix(".pending")
    pending.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")
    pending.replace(path)


def seed_for(boundary, side, chain, role):
    key = f"{FORMAT}:{boundary}:{side}:{chain}:{role}"
    return int.from_bytes(sha256(key.encode()).digest()[:8], "big")


def combine(groups):
    return [tuple(fsum(column) for column in zip(*level)) for level in zip(*groups)]


def read_raw(path, anchors, kept):
    halves = [[[0.] * len(COLUMNS) for _ in LEVELS] for _ in range(2)]
    with path.open(newline="") as stream:
        count = 0
        for count, row in enumerate(csv.reader(stream), start=1):
            if len(row) != 1 + (len(COLUMNS) - 1) * len(LEVELS) or int(row[0]) != anchors:
                raise ValueError(f"malformed row {count} in {path}")
            half = 0 if count <= kept // 2 else 1
            numbers = [float(x) for x in row[1:]]
            for j, target in enumerate(halves[half]):
                start = j * (len(COLUMNS) - 1)
                hit, observed, stopped, one, several, large = numbers[start:start + len(COLUMNS) - 1]
                if (any(not isfinite(x) for x in (hit, observed, stopped, one, several, large))
                    or not 0 <= stopped <= observed <= hit <= anchors
                    or min(one, several, large) < 0 or stopped + one + several > hit + 1e-10
                    or large > hit + 1e-10):
                    raise ValueError(f"invalid event counts at row {count} of {path}")
                next_start = start + len(COLUMNS) - 1
                if j + 1 < len(LEVELS) and observed != numbers[next_start]:
                    raise ValueError(f"nested tail events disagree at row {count} of {path}")
                for i, value in enumerate((anchors, hit, observed, stopped, one, several, large)):
                    target[i] += value
    if count != kept:
        raise ValueError(f"wrong configuration count in {path}")
    return halves


def run_chain(binary, folder, args, side, chain, anchors):
    seeds = [seed_for(args.boundary, side, chain, role) for role in ROLES]
    path = folder / f"L{side}-chain-{chain:02d}.csv"
    command = [str(binary), str(side), args.boundary, str(BETA), *(str(s) for s in seeds),
               str(args.burn), str(args.kept), str(args.lag), str(anchors)]
    if not path.exists():
        pending = path.with_suffix(".pending")
        with pending.open("w") as stream:
            subprocess.run(command, check=True, stdout=stream)
        read_raw(pending, anchors, args.kept)
        pending.replace(path)
    halves = read_raw(path, anchors, args.kept)
    return {"index": chain, "seeds": seeds, "raw": str(path.relative_to(OUTPUT)),
            "first_half": halves[0], "second_half": halves[1], "all": combine(halves)}


def metric(counts):
    attempts, reached, observed, stopped, one, several, parity = counts
    predicted = stopped + one + several

    def ratio(a, b):
        return a / b if b else None

    return {
        "probability_reached": ratio(reached, attempts),
        "theta_observed": ratio(observed, reached),
        "theta_from_frontier": ratio(predicted, reached),
        "theta_paired_difference": ratio(predicted - observed, reached),
        "already_double_given_reached": ratio(stopped, reached),
        "one_exterior_given_reached": ratio(one, reached),
        "several_exterior_given_reached": ratio(several, reached),
        "already_double_share_of_success": ratio(stopped, predicted),
        "one_exterior_share_of_success": ratio(one, predicted),
        "several_exterior_share_of_success": ratio(several, predicted),
        "mean_large_parity_fraction_given_reached": ratio(parity, reached),
    }


def summarize(chains, measure=metric, columns=COLUMNS):
    totals = combine([chain["all"] for chain in chains])
    first = combine([chain["first_half"] for chain in chains])
    second = combine([chain["second_half"] for chain in chains])
    result = {}
    replicas = len(chains)
    for j, n in enumerate(LEVELS):
        count = totals[j]
        estimates = measure(count)
        leave_out = [measure(tuple(x - y for x, y in zip(count, chain["all"][j])))
                     for chain in chains]
        stderr = {}
        for key in estimates:
            values = [row[key] for row in leave_out]
            if None in values or replicas < 2:
                stderr[key] = None
                continue
            center = fsum(values) / replicas
            stderr[key] = sqrt((replicas - 1) / replicas * fsum((x - center)**2 for x in values))
        result[str(n)] = {"totals": dict(zip(columns, count)), "estimate": estimates,
                          "stderr": stderr, "first_half": measure(first[j]),
                          "second_half": measure(second[j])}
    return result


def parity_metric(counts):
    attempts, full, full_double, parity, parity_double = counts
    theta_full = full_double / full if full else None
    theta_parity = parity_double / parity if parity else None
    return {
        "probability_full": full / attempts,
        "probability_parity": parity / attempts,
        "probability_difference": (parity - full) / attempts,
        "parity_retention_given_full": parity / full if full else None,
        "parity_retention_given_full_double": parity_double / full_double if full_double else None,
        "theta_full": theta_full,
        "theta_parity": theta_parity,
        "theta_difference": theta_parity - theta_full if full and parity else None,
    }


def read_parity_replay(replay, original, kept, anchors):
    halves = [[[0] * len(PARITY_COLUMNS) for _ in LEVELS] for _ in range(2)]
    stride = len(PARITY_COLUMNS) - 1
    count = 0
    with replay.open(newline="") as new, original.open(newline="") as old:
        rows = zip(csv.reader(new), csv.reader(old), strict=True)
        for count, (row, original_row) in enumerate(rows, start=1):
            values = [int(x) for x in row]
            if len(values) != 1 + stride * len(LEVELS) or values[0] != anchors:
                raise ValueError(f"malformed parity replay at row {count} in {replay}")
            half = 0 if count <= kept // 2 else 1
            for j, target in enumerate(halves[half]):
                start = 1 + stride * j
                full, full_double, parity, parity_double = values[start:start + stride]
                old_start = 1 + (len(COLUMNS) - 1) * j
                if [full, full_double] != [int(x) for x in original_row[old_start:old_start + 2]]:
                    raise ValueError(f"full-support counts disagree at row {count} in {replay}")
                if not (0 <= parity_double <= parity <= full <= anchors and parity_double <= full_double):
                    raise ValueError(f"parity tails violate support inclusion at row {count} in {replay}")
                if j + 1 < len(LEVELS) and parity_double != values[start + stride + 2]:
                    raise ValueError(f"nested parity tails disagree at row {count} in {replay}")
                for i, value in enumerate((anchors, full, full_double, parity, parity_double)):
                    target[i] += value
    if count != kept:
        raise ValueError(f"wrong replay configuration count in {replay}")
    return halves


def replay_chain(binary, folder, reference, side, chain):
    old = OUTPUT / chain["raw"]
    out = folder / old.name
    anchors, kept = reference["anchors_per_configuration"], reference["kept"]
    command = [str(binary), side, reference["boundary"], str(reference["beta"]),
               *(str(s) for s in chain["seeds"]), str(reference["burn"]), str(kept),
               str(reference["lag"]), str(anchors), "--parity-comparison"]
    if not out.exists():
        pending = out.with_suffix(".pending")
        with pending.open("w") as stream:
            subprocess.run(command, check=True, stdout=stream)
        read_parity_replay(pending, old, kept, anchors)
        pending.replace(out)
    halves = read_parity_replay(out, old, kept, anchors)
    return {"index": chain["index"], "seeds": chain["seeds"], "raw": str(out.relative_to(OUTPUT)),
            "first_half": halves[0], "second_half": halves[1], "all": combine(halves)}


def run_parity_replay(binary, paths, workers, source_hash):
    for path in paths:
        reference = json.loads(path.read_text())
        folder = OUTPUT / "raw" / "vacuum-frontier" / f"parity-{path.stem}"
        folder.mkdir(parents=True, exist_ok=True)
        report = OUTPUT / path.name.replace("vacuum-frontier-", "vacuum-frontier-parity-", 1)
        data = {key: reference[key] for key in
                ("boundary", "beta", "burn", "kept", "lag", "chain_count",
                 "anchors_per_configuration", "levels", "uncertainty")}
        data.update({"format": "vacuum-frontier-parity/1", "reference": path.name,
                     "source_sha256": source_hash, "columns": PARITY_COLUMNS,
                     "replay_check": "every configuration, threshold and chain matches the reference full-support counts",
                     "extent": {}})
        with ThreadPoolExecutor(max_workers=workers) as executor:
            work = {side: [executor.submit(replay_chain, binary, folder, reference, side, chain)
                           for chain in group["chains"]] for side, group in reference["extent"].items()}
            for side, pending in work.items():
                chains = [future.result() for future in pending]
                data["extent"][side] = {"result": summarize(chains, parity_metric, PARITY_COLUMNS),
                                        "chains": chains}
                write_report(report, data)
                print(f"{reference['boundary']} L={side} parity replay complete", flush=True)
        print(report)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--boundary", choices=("periodic", "free"), default="periodic")
    parser.add_argument("--side", type=int, nargs="+", default=[8, 16, 24, 32])
    parser.add_argument("--chains", type=int, default=8)
    parser.add_argument("--burn", type=int, default=1024)
    parser.add_argument("--kept", type=int, default=2048)
    parser.add_argument("--lag", type=int, default=2)
    parser.add_argument("--anchors", type=int, default=32, help="periodic anchors per configuration")
    parser.add_argument("--replay", type=Path, nargs="+", help="pair parity-only tails with existing reports")
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    if (any(side < 4 or side > 64 or side % 2 for side in args.side)
        or len(set(args.side)) != len(args.side)
        or args.chains < 2 or args.kept < 2 or args.kept > 1_000_000
        or args.burn < 0 or args.lag < 1 or not 1 <= args.anchors <= 256 or args.jobs < 1):
        parser.error("invalid sampling parameters")
    anchors = args.anchors if args.boundary == "periodic" else 8
    src_hash = sha256(SOURCE.read_bytes() + (HERE / "current-geometry-sampler.cpp").read_bytes()).hexdigest()
    tag = f"{args.boundary}-b{args.burn}-k{args.kept}-l{args.lag}-a{anchors}-{src_hash[:8]}"
    folder = OUTPUT / "raw" / "vacuum-frontier" / tag
    report = OUTPUT / f"vacuum-frontier-{tag}-c{args.chains}-L{'-'.join(map(str, args.side))}.json"
    with TemporaryDirectory(prefix="vacuum-frontier-") as tmp:
        binary = Path(tmp) / "vacuum-frontier"
        subprocess.run(["c++", "-O3", "-std=c++20", "-Wno-return-type",
                        str(SOURCE), "-o", str(binary)], check=True)
        audit = subprocess.check_output([str(binary), "--audit"], text=True).strip().split(",")
        if args.replay:
            run_parity_replay(binary, args.replay, args.jobs, src_hash)
            return
        folder.mkdir(parents=True, exist_ok=True)
        data = {
            "format": FORMAT, "boundary": args.boundary, "beta": BETA,
            "burn": args.burn, "kept": args.kept, "lag": args.lag, "chain_count": args.chains,
            "anchors_per_configuration": anchors, "levels": LEVELS, "columns": COLUMNS,
            "source_sha256": src_hash,
            "audit": {"anchor_threshold_fixture_cases": int(audit[0]),
                      "exhausted_sprinkle_masks_per_case": 2**int(audit[1]),
                      "max_error": float(audit[2])},
            "anchor_design": ("uniform with replacement, independently of the currents"
                              if args.boundary == "periodic" else "all eight central sites"),
            "queue": "site FIFO with direction order +x,-x,+y,-y,+z,-z",
            "uncertainty": "delete-one-independent-chain jackknife of pooled ratios",
            "probability_categories": {
                "already_double": "stopped S has mass at least 2n",
                "one_exterior": "S plus one attached exterior component attains 2n",
                "several_exterior": "S plus all attached exterior components attains 2n, with no single component sufficient",
            },
            "parity_fraction": "fraction of the full root cluster's mass in parity-union components of at least six sites",
            "extent": {},
        }
        with ThreadPoolExecutor(max_workers=args.jobs) as executor:
            work = {side: [executor.submit(run_chain, binary, folder, args, side, chain, anchors)
                           for chain in range(args.chains)] for side in args.side}
            for side, pending in work.items():
                chains = [future.result() for future in pending]
                data["extent"][str(side)] = {"result": summarize(chains), "chains": chains}
                write_report(report, data)
                print(f"{args.boundary} L={side} complete", flush=True)
    print(report)


if __name__ == "__main__":
    main()
