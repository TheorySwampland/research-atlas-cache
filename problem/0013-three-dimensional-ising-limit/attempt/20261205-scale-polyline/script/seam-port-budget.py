"""Measure the seam budget by a same-shore current and independent switching sample."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from dataclasses import dataclass
import gzip
from hashlib import sha256
from io import StringIO
import json
from math import sqrt
from pathlib import Path
import runpy
from statistics import fmean
import subprocess
from tempfile import TemporaryDirectory
from time import perf_counter


HERE = Path(__file__).resolve().parent
STEM = "seam-port-budget"
OUTPUT = HERE.parent / "output" / STEM
FIELDS = ("ports", "tanh", "kept", "already")
REPLICAS = 8
TARGET_SE = .012
summarize_series = runpy.run_path(str(HERE / "seam-port-source-chain.py"))["summarize"]


@dataclass(frozen=True)
class Plan:
    side: int
    strength: float
    burn: int
    draws: int
    label: str


PLANS = {side: Plan(side, strength, *lengths, f"L{side}") for side, strength, lengths in (
    (64, .158093, (900, 4096)), (48, .130300, (900, 4096)),
    (32, .126016, (600, 2048)), (16, .116798, (600, 2048)),
)}
INITIAL_L48 = Plan(48, .136775, 900, 2048, "L48-initial")


def read_trace(trace, plan):
    reader = csv.DictReader(StringIO(trace), delimiter="\t")
    series = {field: [] for field in FIELDS}
    for count, row in enumerate(reader, 1):
        assert int(row["sweep"]) == plan.burn + count
        assert int(row["already"]) <= int(row["kept"])
        for field in FIELDS:
            series[field].append(float(row[field]))
    assert len(series["ports"]) == plan.draws
    return series


def collect(binary, plan, replica):
    start = "path" if replica % 2 == 0 else "dense"
    seed_label = plan.label.removeprefix("L")
    tag = f"{STEM}:side={seed_label}:batch=1:replica={replica}"
    seed = int.from_bytes(sha256(tag.encode()).digest()[:8], "big")
    args = [binary, plan.side, plan.strength, seed, start, plan.burn, plan.draws, 1]
    path = OUTPUT / f"{plan.label}-batch1-chain{replica}.tsv.gz"
    began = perf_counter()
    trace = subprocess.run(map(str, args), capture_output=True, text=True, check=True).stdout
    seconds = perf_counter() - began
    series = read_trace(trace, plan)
    with gzip.open(path, "wt", compresslevel=3) as stream:
        stream.write(trace)
    return series, {"chain": replica, "start": start, "batch": 1, "seed": seed,
                    "trace": path.name, "seconds": seconds}


def average(rows, field, lo=None, hi=None):
    return fmean(fmean(series[field][lo:hi]) for series, _ in rows)


def ratio(rows, lo=None, hi=None):
    return average(rows, "tanh", lo, hi) / average(rows, "kept", lo, hi)


def summarize(plan, rows, wall_seconds=None):
    draws = plan.draws
    y = average(rows, "kept")
    eta = ratio(rows)
    influence = [[(a - eta * b) / y for a, b in zip(series["tanh"], series["kept"])] for series, _ in rows]
    stat = summarize_series(influence)
    # The jackknife uses the actual ratio in each deletion.
    kept = [ratio(rows[:k] + rows[k + 1:]) for k in range(len(rows))]
    jackknife = sqrt((len(rows) - 1) / len(rows) * sum((v - fmean(kept))**2 for v in kept))
    se = max(jackknife, stat["se"])
    ess = sum((draw - stat["mean"])**2 for chain in influence for draw in chain) / (len(rows) * draws - 1) / se**2
    return {
        "side": plan.side, "strength": plan.strength, "eta": eta, "se": se, "ratio_jackknife_se": jackknife,
        "ess": min(ess, len(rows) * draws), "target_se": TARGET_SE, "rounds": sorted({meta["batch"] for _, meta in rows}),
        "tanh": summarize_series([series["tanh"] for series, _ in rows]),
        "switch": summarize_series([series["kept"] for series, _ in rows]),
        "already": average(rows, "already"), "mean_ports": average(rows, "ports"),
        "prob_zero_ports": fmean(fmean(port == 0 for port in series["ports"]) for series, _ in rows),
        "influence": stat, "ratio_early": ratio(rows, hi=draws // 2), "ratio_late": ratio(rows, lo=draws // 2),
        "ratio_path": ratio([row for row in rows if row[1]["start"] == "path"]),
        "ratio_dense": ratio([row for row in rows if row[1]["start"] == "dense"]),
        "burn": plan.burn, "draws_per_chain": draws, "wall_seconds": wall_seconds,
        "chain_ratio": [ratio([row]) for row in rows], "chains": [meta for _, meta in rows],
    }


def write_result(path, result):
    path.write_text(json.dumps(result, indent=2) + "\n")
    print(f"L={result['side']} s={result['strength']:.6f}, eta={result['eta']:.6f} +/- {result['se']:.6f}, "
          f"ESS={result['ess']:.0f}, split Rhat={result['influence']['split_rhat']:.4f}, "
          f"wall={result['wall_seconds']}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--side", type=int, choices=PLANS, nargs="+")
    group.add_argument("--initial-l48", action="store_true")
    parser.add_argument("--workers", type=int, choices=range(1, 5), default=4)
    args = parser.parse_args()
    if args.initial_l48:
        plans = [INITIAL_L48]
    else:
        plans = [PLANS[side] for side in args.side or PLANS]
    OUTPUT.mkdir(exist_ok=True)
    with TemporaryDirectory() as temp:
        binary = str(Path(temp) / STEM)
        subprocess.run(["clang++", "-std=c++20", "-O3", "-Wno-return-type",
                        str(HERE / f"{STEM}.cpp"), "-o", binary], check=True)
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            for plan in plans:
                began = perf_counter()
                pending = [pool.submit(collect, binary, plan, replica) for replica in range(REPLICAS)]
                rows = [job.result() for job in pending]
                report = summarize(plan, rows, perf_counter() - began)
                write_result(OUTPUT / f"{plan.label}-batch1.json", report)


if __name__ == "__main__":
    main()
