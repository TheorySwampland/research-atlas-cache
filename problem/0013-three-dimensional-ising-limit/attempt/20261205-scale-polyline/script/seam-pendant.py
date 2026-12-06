"""Paired whole-box bounds after adaptive thinning of single-site leaf clusters."""
import argparse
import csv
import hashlib
import json
import math
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from statistics import fmean, pstdev

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "seam-pendant"
SAMPLES = {16: 256, 32: 192, 64: 192}
BURN, STRIDE = 512, 4


def job(side, index):
    seed = int.from_bytes(hashlib.sha256(f"pendant-v1/{side}/{index}".encode()).digest()[:8], "big")
    count = SAMPLES[side]
    return (side, seed, BURN, count, STRIDE, index % 2, RAW / f"projected-{side}-{index}-{count}.csv")


def analyze(chains, side):
    draws = [row for chain in chains for row in chain]
    mean = lambda field: fmean(row[field] for row in draws)
    def variance(field):
        # Remove the product of means using distinct stationary outer chains.
        means = [fmean(row[field] for row in chain) for chain in chains]
        off_diagonal = fmean(x * y for i, x in enumerate(means) for j, y in enumerate(means) if i != j)
        return fmean(row[field]**2 for row in draws) - off_diagonal

    unit = mean("outer2")
    old_cost = 3 * variance("old_t16") / unit**2
    new_cost = 3 * variance("shadow_t16") / unit**2
    result = {
        "removed": mean("removed"),
        "fraction_possible_lower_bonds_removed": mean("removed") / (6 * side**2),
        "native_open_removed": mean("open_removed"),
        "native_variance_in_external_units": unit,
        "normalized_variance_lost_on_edited_report": (mean("shadow_t16") - mean("new_t16")) / unit,
        "shadow_minus_native_variance_check": (mean("shadow_t16") - mean("old_t16")) / unit,
        "correction_to_naive_variance_charge": new_cost - 3 * variance("new_t16") / unit**2,
        "old_vertices": mean("old_v"), "new_vertices": mean("new_v"),
        "old_edges": mean("old_e"), "new_edges": mean("new_e"),
    }
    for h in (2, 4):
        old_k = mean(f"old_k{h}") / unit**2
        new_k = mean(f"new_k{h}") / unit**2
        projected_k = mean(f"projected_k{h}") / unit**2
        result.update({f"baseline_{h}": old_k - old_cost, f"adaptive_{h}": new_k - new_cost,
                       f"paired_{h}": (new_k - old_k) - (new_cost - old_cost),
                       f"projected_{h}": projected_k - new_cost,
                       f"projection_gain_{h}": projected_k - new_k,
                       f"projected_paired_{h}": (projected_k - old_k) - (new_cost - old_cost)})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", choices=SAMPLES, type=int, default=list(SAMPLES))
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--output", type=Path, default=OUTPUT / "seam-pendant.json")
    args = parser.parse_args()
    args.output.parent.mkdir(exist_ok=True, parents=True)
    RAW.mkdir(exist_ok=True, parents=True)
    if args.run:
        subprocess.run(["c++", "-std=c++20", "-O3", HERE / "seam-pendant.cpp", "-o", RAW / "sample"], check=True)
        subprocess.run([RAW / "sample", "--verify"], check=True)
    result = []
    for side in args.sides:
        jobs = [job(side, i) for i in range(8)]
        if args.run:
            def run(parameters):
                if not parameters[-1].exists():
                    subprocess.run([RAW / "sample", *map(str, parameters)], check=True)
            with ThreadPoolExecutor(4) as workers:
                list(workers.map(run, jobs))
        chains = []
        budgets = [side * side // d for d in (128, 32, 8)]
        for *_, file in jobs:
            with file.open() as stream:
                rows = [{k: float(v) for k, v in row.items()} for row in csv.DictReader(stream)]
            if len(rows) != 3 * SAMPLES[side] or [r["budget"] for r in rows] != budgets * SAMPLES[side]:
                raise ValueError(f"incomplete sample {file}")
            chains.append(rows)
        for budget in budgets:
            group = [[r for r in c if r["budget"] == budget] for c in chains]
            estimate = analyze(group, side)
            subsamples = [analyze(group[:i] + group[i + 1:], side) for i in range(len(group))]
            se = {key: math.sqrt(len(group)-1) * pstdev(row[key] for row in subsamples) for key in estimate}
            result.append(dict(side=side, budget=budget, n_per_chain=SAMPLES[side],
                               burn=BURN, stride=STRIDE, seeds=[j[1] for j in jobs],
                               starts=["ordered" if j[5] else "random" for j in jobs],
                               files=[str(j[-1].relative_to(OUTPUT)) for j in jobs],
                               estimate=estimate, chain_se=se))
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
