#!/usr/bin/env python3
"""Measure one-bridge coverage for ordinary double-sourceless current clusters."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from functools import partial
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import tempfile


SCRIPT = Path(__file__).resolve().parent
THRESHOLDS = (8, 16, 32, 64, 128)
CLASSES = ("A", "B", "certified", "no_bridge", "no_split_in_band", "root_side_outside_band")
BETA = 0.221654626
SEED_NAMESPACE = "vacuum-bridge-20261206-v1"
MASS_TAIL = runpy.run_path(str(SCRIPT / "vacuum-tail-run.py"))
jackknife = MASS_TAIL["jackknife"]
ratio = MASS_TAIL["ratio"]


def seeds(side, chain):
    return [
        int.from_bytes(hashlib.sha256(f"{SEED_NAMESPACE}/{side}/{chain}/{stream}".encode())
                       .digest()[:8], "big")
        for stream in range(5)
    ]


def sample_chain(exe, side, burn, kept, lag, chain):
    rng_seeds = seeds(side, chain)
    args = [exe, side, BETA, *rng_seeds, burn, kept, lag]
    result = subprocess.run([str(arg) for arg in args], capture_output=True, text=True, check=True)
    halves = [
        {"draws": 0, "union_find_audits": 0,
         "root_count": [{key: 0 for key in CLASSES} for _ in THRESHOLDS]}
        for _ in range(2)
    ]
    width = len(CLASSES)
    for t, line in enumerate(result.stdout.splitlines()):
        audit, *raw = map(int, line.split(","))
        if len(raw) != width * len(THRESHOLDS) or audit != (t % 16 == 0):
            raise RuntimeError(f"invalid sampler row {t}")
        half = halves[t >= kept // 2]
        half["draws"] += 1
        half["union_find_audits"] += audit
        for i, row in enumerate(half["root_count"]):
            start = i * width
            a, b, *partition = raw[start:start + width]
            if min(a, b, *partition) < 0 or a + b > side**3 or b != sum(partition):
                raise RuntimeError(f"invalid root counts at sampler row {t}, threshold {THRESHOLDS[i]}")
            if i + 1 < len(THRESHOLDS) and b != sum(raw[start + width : start + width + 2]):
                raise RuntimeError(f"adjacent mass tails disagree at sampler row {t}")
            for key, count in zip(CLASSES, (a, b, *partition)):
                row[key] += count
    if sum(half["draws"] for half in halves) != kept:
        raise RuntimeError(f"expected {kept} measurements")
    return {"id": chain, "seed": rng_seeds, "half": halves}


def summarize(side, burn, kept, lag, chains):
    roots = side**3
    threshold = []
    for i, n in enumerate(THRESHOLDS):
        halves = [
            [[half["root_count"][i][key] for key in CLASSES] + [half["draws"] * roots]
             for half in chain["half"]]
            for chain in chains
        ]
        rows = [[a + b for a, b in zip(first, second)] for first, second in halves]
        row_data = {
            "n": n,
            "root_probability": {
                key: jackknife(rows, lambda x: ratio(x[j], x[-1]))
                for j, key in enumerate(CLASSES)
            },
            "C": jackknife(rows, lambda x: ratio(x[2], x[0])),
            "B_over_A": jackknife(rows, lambda x: ratio(x[1], x[0])),
            "theta": jackknife(rows, lambda x: ratio(x[1], x[0] + x[1])),
            "theta_from_C_and_uncovered_ratio": jackknife(
                rows, lambda x: ratio(sum(x[2:6]), x[0] + sum(x[2:6]))),
            "uncovered_over_A": jackknife(rows, lambda x: ratio(sum(x[3:6]), x[0])),
            "uncovered_given_B": jackknife(rows, lambda x: ratio(sum(x[3:6]), x[1])),
            "fraction_given_B": {
                key: jackknife(rows, lambda x: ratio(x[j], x[1]))
                for j, key in enumerate(CLASSES[2:], start=2)
            },
        }
        for h, label in enumerate(("first_half", "second_half")):
            half_rows = [half[h] for half in halves]
            row_data[f"C_{label}"] = jackknife(half_rows, lambda x: ratio(x[2], x[0]))
            row_data[f"theta_{label}"] = jackknife(half_rows, lambda x: ratio(x[1], x[0] + x[1]))
        if row_data["theta"] != row_data["theta_from_C_and_uncovered_ratio"]:
            raise RuntimeError("theta disagrees with the certified/uncovered decomposition")
        threshold.append(row_data)
    return {
        "boundary": "free",
        "side": side,
        "root": "uniform over all sites, averaged exactly in each draw",
        "burn": burn,
        "kept_per_chain": kept,
        "lag": lag,
        "chains": len(chains),
        "draws": kept * len(chains),
        "union_find_audits": sum(
            half["union_find_audits"] for chain in chains for half in chain["half"]
        ),
        "error": "delete-one-chain jackknife; all sites and draws in a chain are retained as one unit",
        "threshold": threshold,
        "chain": chains,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, default=32)
    parser.add_argument("--burn", type=int, default=256)
    parser.add_argument("--kept", type=int, default=1024)
    parser.add_argument("--lag", type=int, default=1)
    parser.add_argument("--chains", type=int, default=8)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    if args.side < 2 or args.burn < 0 or args.kept < 2 or args.lag < 1 or args.chains < 2 or args.workers < 1:
        parser.error("invalid sampling parameters")
    output = SCRIPT.parent / "output" / f"vacuum-bridge-free-L{args.side}.json"
    with tempfile.TemporaryDirectory(prefix="vacuum-bridge-") as directory:
        exe = Path(directory) / "vacuum-bridge"
        subprocess.run([
            "c++", "-O3", "-std=c++17", str(SCRIPT / "vacuum-bridge-sampler.cpp"), "-o", str(exe),
        ], check=True)
        graph_check = subprocess.check_output([exe, "--check"], text=True).strip()
        print(graph_check, flush=True)
        worker = partial(sample_chain, exe, args.side, args.burn, args.kept, args.lag)
        print(f"free L={args.side}, {args.chains} chains x {args.kept} draws", flush=True)
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            chains = list(pool.map(worker, range(args.chains)))
    report = summarize(args.side, args.burn, args.kept, args.lag, chains)
    report.update(beta=BETA, seed_namespace=SEED_NAMESPACE, graph_check=graph_check)
    output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    for row in report["threshold"]:
        print(row["n"], "C", row["C"], "theta", row["theta"], "uncovered | B", row["uncovered_given_B"])
    print(output)


if __name__ == "__main__":
    main()
