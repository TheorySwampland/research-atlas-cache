"""Recompute the table from the integer totals in the two batch files."""
import csv
import math
import statistics
from collections import defaultdict
from pathlib import Path

OUTPUT = Path(__file__).resolve().parent.parent / "output"


def batches(filename, width_field, sum_fields):
    by_width = defaultdict(list)
    with (OUTPUT / filename).open() as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            by_width[int(row[width_field])].append(
                (int(row["chain"]), tuple(int(row[name]) for name in sum_fields))
            )
    return by_width


def estimate(rows, statistic):
    all_sums = [values for _, values in rows]
    total = tuple(map(sum, zip(*all_sums)))
    by_chain = defaultdict(list)
    for chain, values in rows:
        by_chain[chain].append(values)
    chain_sums = [tuple(map(sum, zip(*group))) for group in by_chain.values()]

    def jackknife(groups):
        leave_one = [statistic(*(v - w for v, w in zip(total, g))) for g in groups]
        n = len(leave_one)
        return (n - 1) / math.sqrt(n) * statistics.stdev(leave_one)

    return statistic(*total), max(jackknife(all_sums), jackknife(chain_sums))


if __name__ == "__main__":
    hard = batches("wall-avoidance.tsv", "W", ["miss", "sweeps"])
    free = batches("free-column.tsv", "width", ["sum_ab", "sum_aa", "sum_bb"])
    print("W\tp_miss\tSE_p\trho\tSE_rho\tfinite_graph_rhs")
    for width in sorted(hard.keys() & free.keys()):
        p, p_error = estimate(hard[width], lambda misses, sweeps: misses / sweeps)
        rho, rho_error = estimate(free[width], lambda ab, aa, bb: ab / math.sqrt(aa * bb))
        rhs = 0.75 * rho**3 / -math.log(p)
        print(f"{width}\t{p:.6f}\t{p_error:.6f}\t{rho:.7f}\t{rho_error:.7f}\t{rhs:.7g}")
