"""Run independent free-boundary ordinary FK chains and summarize chain means."""

import argparse
import csv
import hashlib
import json
import math
import re
import statistics
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


METRICS = ("V", "C", "F4")
ONE_ROOM_METRICS = ("V1", "Vo", "C1", "Co", "C01", "C02", "C03", "C12", "C13", "C23")
BETA = 0.221654626


def parse_case(value):
    fields = value.split(",")
    if len(fields) != 5 or not re.fullmatch(r"[a-z][a-z0-9_-]*", fields[0]):
        raise argparse.ArgumentTypeError("expected profile,R,t0,t1,t2")
    try:
        side = int(fields[1])
        fractions = [float(x) for x in fields[2:]]
    except ValueError as error:
        raise argparse.ArgumentTypeError(str(error)) from error
    if side < 4 or side % 4 != 0 or not all(0 <= t <= 1 for t in fractions):
        raise argparse.ArgumentTypeError("expected positive R divisible by 4 and contact fractions in [0,1]")
    return fields[0], side, fractions


def replica_seed(profile, side, chain, one_room):
    model = "ordinary-one" if one_room else "ordinary"
    label = f"20261205-calibrated-spin-tree:{model}:{profile}:R{side}:{chain}"
    return int.from_bytes(hashlib.sha256(label.encode()).digest()[:8], "big")


def read_replica(path, sweeps, metrics):
    with path.open() as stream:
        reader = csv.DictReader(stream)
        rows = [{metric: float(row[metric]) for metric in metrics} for row in reader]
    if len(rows) != sweeps or not all(math.isfinite(x) for row in rows for x in row.values()):
        raise RuntimeError(f"incomplete or nonfinite chain data in {path}")
    return rows


def summarize(rows, metrics):
    return {metric: statistics.fmean(row[metric] for row in rows) for metric in metrics}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("cases", type=parse_case, nargs="+")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("raw") / "ordinary")
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--chains", type=int, default=5)
    parser.add_argument("--burn", type=int, default=512)
    parser.add_argument("--sweeps", type=int, default=2048)
    parser.add_argument("--one-room", action="store_true", help="soften only the low-low-low chamber")
    args = parser.parse_args()
    if args.workers < 1 or args.chains < 2 or args.burn < 0 or args.sweeps < 2 or args.sweeps % 2:
        parser.error("expected workers >= 1, chains >= 2, burn >= 0, and even sweeps >= 2")
    if len({(profile, side) for profile, side, _ in args.cases}) != len(args.cases):
        parser.error("a profile and R combination may only occur once")

    args.output.mkdir(parents=True, exist_ok=True)
    binary = args.binary.resolve(strict=True)
    prefix = "one-" if args.one_room else ""
    metrics = METRICS + ONE_ROOM_METRICS if args.one_room else METRICS
    jobs = []
    for profile, side, fractions in args.cases:
        case = args.output / f"{prefix}{profile}-R{side}"
        case.mkdir(exist_ok=True)
        config = case / "config.json"
        settings = {"profile": profile, "R": side, "beta": BETA, "fractions": fractions,
                    "burn": args.burn, "sweeps": args.sweeps}
        if args.one_room:
            settings["one_room"] = True
        if config.exists() and json.loads(config.read_text()) != settings:
            raise RuntimeError(f"incompatible chain settings in {config}")
        config.write_text(json.dumps(settings, indent=2) + "\n")
        jobs.extend((case, settings, chain) for chain in range(args.chains))

    def run(job):
        case, settings, chain = job
        profile, side = settings["profile"], settings["R"]
        destination = case / f"chain-{chain}.csv"
        seed = replica_seed(profile, side, chain, args.one_room)
        if not destination.exists():
            start = time.monotonic()
            temporary = destination.with_suffix(".partial")
            arguments = [side, args.burn, args.sweeps, seed, *settings["fractions"], BETA]
            flags = ["--one-room"] if args.one_room else []
            with temporary.open("w") as stream:
                subprocess.run([binary, *flags, *map(str, arguments)], stdout=stream, check=True)
            rows = read_replica(temporary, args.sweeps, metrics)
            temporary.replace(destination)
            print(f"{case.name}/{chain}: {args.sweeps} sweeps, seed {seed}, "
                  f"{time.monotonic() - start:.1f} s", flush=True)
        else:
            rows = read_replica(destination, args.sweeps, metrics)
        n = len(rows) // 2
        return settings, {"chain": chain, "seed": seed, "mean": summarize(rows, metrics),
                          "first_half": summarize(rows[:n], metrics), "second_half": summarize(rows[n:], metrics)}

    results = {}
    with ThreadPoolExecutor(max_workers=args.workers) as executor:
        for settings, replica in executor.map(run, jobs):
            key = settings["profile"], settings["R"]
            results.setdefault(key, {**settings, "replicas": []})["replicas"].append(replica)
    for result in results.values():
        replicas = result["replicas"]
        result["mean"] = summarize([replica["mean"] for replica in replicas], metrics)
        result["se"] = {metric: statistics.stdev(replica["mean"][metric] for replica in replicas)
                        / math.sqrt(len(replicas)) for metric in metrics}
        for half in ("first_half", "second_half"):
            result[half] = summarize([replica[half] for replica in replicas], metrics)
        print(f'{result["profile"]} R={result["R"]}: '
              + ", ".join(f'{m}={result["mean"][m]:.8g} ± {result["se"][m]:.3g}'
                          for m in (*METRICS, "C1") if m in metrics))
    args.summary.write_text(json.dumps(list(results.values()), indent=2) + "\n")


if __name__ == "__main__":
    main()
