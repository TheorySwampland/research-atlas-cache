"""Reconstruct magnetic-weighted estimates and paired errors from batch sums."""

import csv
import sys
from collections import defaultdict
from math import sqrt
from pathlib import Path
from statistics import mean


def statistics(total):
    weight = total["weight"]
    hard = total["hard"] / weight
    return {
        key: total[key] / weight
        for key in (
            "cut", "hard", "one_per_level", "last_level", "best_level",
            "multiple_levels", "native_hit", "sampled_certificate",
            "rank", "terminal_residual", "soft", "new_bridge",
        )
    } | {
        "reconstructed": hard + total["terminal_residual"] / weight,
        "reconstruction_minus_direct": (
            hard + (total["terminal_residual"] - total["native_hit"]) / weight
        ),
        "gain_over_last": hard - total["last_level"] / weight,
        "gain_over_best": hard - total["best_level"] / weight,
    }


def jackknife(replicates, key):
    values = [rep[key] for rep in replicates]
    center = mean(values)
    return sqrt((len(values) - 1) / len(values) * sum((v - center)**2 for v in values))


def add(rows, keys):
    return {key: sum(float(row[key]) for row in rows) for key in keys}


def summarize(rows):
    keys = list(rows[0])[5:]
    total = add(rows, keys)
    assert total["weight"] > 0 and total["weight2"] > 0
    chains = defaultdict(list)
    for row in rows:
        chains[row["chain"]].append(row)
    assert len(chains) == 6 and all(len(chain) == 12 for chain in chains.values())
    def omit(group):
        removed = add(group, keys)
        return statistics({key: total[key] - removed[key] for key in keys})
    chain_reps = [omit(chain) for chain in chains.values()]
    batch_reps = [omit([row]) for row in rows]
    print(f'W={rows[0]["width"]}, sweeps={sum(int(r["steps"]) for r in rows)}, '
          f'weight ESS={total["weight"]**2/total["weight2"]:.1f}')
    for key, value in statistics(total).items():
        error = max(jackknife(chain_reps, key), jackknife(batch_reps, key))
        print(f"  {key:30s} {value:.6f} ({error:.6f})")


if __name__ == "__main__":
    default = Path(__file__).resolve().parent.parent / "output" / "cycle-gate-batch.tsv"
    with (Path(sys.argv[1]) if len(sys.argv) > 1 else default).open() as data:
        grouped = defaultdict(list)
        for row in csv.DictReader(data, delimiter="\t"):
            grouped[int(row["width"])].append(row)
    for width in sorted(grouped):
        summarize(grouped[width])
