#!/usr/bin/env python3
"""Measure the three-child spatial recursion on double odd-edge clusters."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import partial
import hashlib
import json
import math
from pathlib import Path
import runpy
import subprocess
import tempfile


SCRIPT = Path(__file__).resolve().parent
DESTINATION = SCRIPT.parent / "output" / "vacuum-three-result.json"
BETA = 0.221654626
SEED_NAMESPACE = "vacuum-three-20261206-v1"
PLAN = ((8, 256, 4096), (16, 256, 2048), (32, 320, 1024), (64, 384, 384))
CHAINS = 8
FIELDS = 16
jackknife = runpy.run_path(str(SCRIPT / "vacuum-tail-run.py"))["jackknife"]


def sample(executable, side, burn, kept, chain):
    seeds = [
        int.from_bytes(hashlib.sha256(f"{SEED_NAMESPACE}/{side}/{chain}/{j}".encode()).digest()[:8], "big")
        for j in range(4)
    ]
    argv = [executable, side, BETA, *seeds, burn, kept]
    completed = subprocess.run([str(arg) for arg in argv], check=True, capture_output=True, text=True)
    levels = side.bit_length() - 1
    samples = iter(completed.stdout.splitlines())
    totals = [[0] * FIELDS for _ in range(levels)]
    moments = [[0.0] * 8 for _ in range(2)]
    passing_any_block = [0] * levels
    highest_pass = Counter()
    hard_hits = 0
    root_scores = Counter()
    for _ in range(kept):
        fraction = []
        for j in range(levels):
            row = [int(value) for value in next(samples).split(",")]
            if len(row) != FIELDS:
                raise RuntimeError(f"unexpected level output {row}")
            blocks = (side // (2 << j))**3
            if sum(row[7:]) != blocks or row[0] > blocks:
                raise RuntimeError(f"unexpected block count on level {j}")
            fraction.append(row[0] / blocks)
            passing_any_block[j] += row[0] > 0
            for i, value in enumerate(row):
                totals[j][i] += value
        u = int(fraction[-1])
        hard_hits += u
        root_scores[row[2]] += 1
        highest_pass[max(j for j, f in enumerate(fraction) if f > 0)] += 1
        for a, scope in zip((sum(fraction[1:]), sum(fraction[1:-1])), moments):
            e = math.exp(a)
            weight = e
            for j in range(4):
                scope[j] += weight
                scope[4 + j] += u * weight
                weight *= e
    if next(samples, None) is not None:
        raise RuntimeError("sampler returned extra measurements")
    return {
        "id": chain, "seed": seeds, "draws": kept, "total": totals, "hard_hits": hard_hits,
        "draws_with_any_passing_block": passing_any_block,
        "highest_passing_level": dict(highest_pass), "root_score_histogram": dict(root_scores),
        "tilt_including_root": moments[0], "tilt_excluding_root": moments[1],
    }


def measure(rows, formula):
    result = jackknife(rows, formula)
    if result["mean"] == 0:
        result["se"] = None
    return result


def summarize(side, burn, kept, chains):
    def per_level(j, columns, formula):
        return measure([[*(chain["total"][j][i] for i in columns), chain["draws"]]
                        for chain in chains], formula)

    level_summary = []
    for j in range(side.bit_length() - 1):
        length = 2 << j
        nblocks = (side // length)**3
        level_summary.append({
            "level": j, "cube_side": length, "blocks_per_draw": nblocks,
            "hard_pass_probability_per_block": per_level(j, [0], lambda x: x[0] / (x[1] * nblocks)),
            "hard_pass_blocks": sum(c["total"][j][0] for c in chains),
            "probability_any_hard_block": measure(
                [[c["draws_with_any_passing_block"][j], c["draws"]] for c in chains], lambda x: x[0] / x[1]),
            "hard_usable_clusters_per_block": per_level(j, [1], lambda x: x[0] / (x[1] * nblocks)),
            "flexible_max_score_squared_over_volume": per_level(
                j, [5], lambda x: x[0] / (x[1] * side**3)),
            "true_max_mass_squared_over_volume": per_level(
                j, [6], lambda x: x[0] / (x[1] * side**3)),
            "best_hard_arity_per_block": [
                per_level(j, [7 + arity], lambda x: x[0] / (x[1] * nblocks))
                for arity in range(9)
            ],
        })
    root = level_summary[-1]
    k = root["level"]
    hard_density = per_level(k, [0], lambda x: x[0] * 9**k / (x[1] * side**3))
    survival_root = per_level(k, [0], lambda x: (x[0] / x[1])**(1 / k))
    reweight = {}
    for scope in ("tilt_including_root", "tilt_excluding_root"):
        rows = [[*c[scope], c["draws"]] for c in chains]
        rows_at_lambda = []
        for lam, index, twice_index in ((1, 0, 1), (2, 1, 3)):
            u_index = 4 + index
            u_twice = 4 + twice_index
            rows_at_lambda.append({
                "lambda": lam,
                "partition_ratio": measure(rows, lambda x: x[index] / x[-1]),
                "partition_ratio_at_double_lambda": measure(rows, lambda x: x[twice_index] / x[-1]),
                "tilted_probability_U": measure(rows, lambda x: x[u_index] / x[index]),
                "tilted_probability_U_at_double_lambda": measure(rows, lambda x: x[u_twice] / x[twice_index]),
                "cauchy_return_factor": measure(rows, lambda x: x[index]**2 / (x[-1] * x[twice_index])),
                "cauchy_global_lower_bound": measure(
                    rows, lambda x: x[u_index]**2 / (x[-1] * x[twice_index])),
                "cauchy_event_lower_bound": measure(
                    rows, lambda x: x[u_index]**2 / (x[-1] * x[u_twice]) if x[u_twice] > 0 else 0),
            })
        reweight[scope] = rows_at_lambda
    return {
        "side": side, "draws": kept * len(chains), "kept_per_chain": kept, "burn": burn,
        "root_hard_hits": sum(c["hard_hits"] for c in chains), "root_hard_density": hard_density,
        "hard_pass_probability_power_1_over_k": survival_root,
        "reweight": reweight, "level": level_summary, "chain": chains,
    }


def growth(smaller, larger):
    previous, current = smaller["level"][-1], larger["level"][-1]
    def ratio(a, b):
        x, y = b["mean"], a["mean"]
        if y == 0:
            return {"mean": None, "se": None}
        estimate = x / y
        error = (math.hypot(b["se"] / y, x * a["se"] / y**2)
                 if a["se"] is not None and b["se"] is not None else None)
        return {"mean": estimate, "se": error}
    return {key: ratio(previous[key], current[key]) for key in (
        "hard_pass_probability_per_block", "flexible_max_score_squared_over_volume",
        "true_max_mass_squared_over_volume",
    )} | {"hard_density": ratio(smaller["root_hard_density"], larger["root_hard_density"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=[s for s, _, _ in PLAN])
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    prior = json.loads(DESTINATION.read_text())["size"] if DESTINATION.exists() and args.sides else []
    with tempfile.TemporaryDirectory(prefix="vacuum-three-") as directory, ThreadPoolExecutor(
        max_workers=args.workers
    ) as pool:
        executable = Path(directory) / "vacuum-three"
        subprocess.run(["c++", "-O3", "-std=c++17", str(SCRIPT / "vacuum-three-sampler.cpp"),
                        "-o", str(executable)], check=True)
        subprocess.run([str(executable), "--self-check"], check=True)
        for side, burn, kept in PLAN:
            if args.sides and side not in args.sides:
                continue
            print(f"L={side} running {CHAINS} chains x {kept} draws", flush=True)
            chains = list(pool.map(partial(sample, executable, side, burn, kept), range(CHAINS)))
            row = summarize(side, burn, kept, chains)
            prior = sorted([r for r in prior if r["side"] != side] + [row], key=lambda r: r["side"])
            growth_table = [
                {"from_side": a["side"], "to_side": b["side"], **growth(a, b)}
                for a, b in zip(prior, prior[1:]) if 2 * a["side"] == b["side"]
            ]
            result = {"beta": BETA, "seed_namespace": SEED_NAMESPACE, "leaf_side": 2,
                      "size": prior, "doubling": growth_table}
            DESTINATION.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
            root = row["level"][-1]
            print(f"L={side} hits {row['root_hard_hits']} of {row['draws']}, "
                  f"flexible {root['flexible_max_score_squared_over_volume']}", flush=True)


if __name__ == "__main__":
    main()
