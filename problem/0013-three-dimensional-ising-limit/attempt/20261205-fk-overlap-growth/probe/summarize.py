"""Summarize the full-cube replications in sample.csv."""

import csv
from math import sqrt
from pathlib import Path
from statistics import fmean, stdev
import sys


def mean_and_se(values):
    return fmean(values), stdev(values) / sqrt(len(values))


def ratio_and_se(current, previous):
    current_mean = fmean(current)
    previous_mean = fmean(previous)
    ratio = current_mean / previous_mean
    residual = [a - ratio * b for a, b in zip(current, previous, strict=True)]
    return ratio, stdev(residual) / (sqrt(len(residual)) * previous_mean)


def column(series, level, method):
    return [sample[level][method] for sample in series.values()]


def format_estimate(value_and_se):
    value, se = value_and_se
    return f"{value:.6f} ± {se:.6f}"


def summarize(path):
    side = seed = None
    series = {}
    with path.open(newline="") as stream:
        for row in csv.DictReader(stream):
            row_side, row_seed, replicate, level, grouped, iid = map(
                int, (row[key] for key in ("L", "seed", "sample", "level", "T_grouped", "T_iid"))
            )
            if side is None:
                side, seed = row_side, row_seed
            if (row_side, row_seed) != (side, seed):
                raise ValueError("expected one L and seed throughout")
            sample = series.setdefault(replicate, {0: (1.0, 1.0)})
            if level in sample:
                raise ValueError(f"repeated level {level} for sample {replicate}")
            sample[level] = (grouped / side**3, iid / side**3)

    height = side.bit_length() - 1
    if any(sorted(sample) != list(range(height + 1)) for sample in series.values()):
        raise ValueError("incomplete sample")
    print(f"L={side}, seed={seed}, samples={len(series)}")
    print("| 块边长 | 组合束 u | 独立边 u | 组合束增长比 | 独立边增长比 | 配对 u 差 | 配对增长量差 |")
    print("| ---: | ---: | ---: | ---: | ---: | ---: | ---: |")
    for level in range(1, height + 1):
        grouped = column(series, level, 0)
        iid = column(series, level, 1)
        grouped_previous = column(series, level - 1, 0)
        iid_previous = column(series, level - 1, 1)
        gap = [a - b for a, b in zip(grouped, iid, strict=True)]
        added_gap = [
            delta - (a - b)
            for delta, a, b in zip(gap, grouped_previous, iid_previous, strict=True)
        ]
        estimates = (
            mean_and_se(grouped),
            mean_and_se(iid),
            ratio_and_se(grouped, grouped_previous),
            ratio_and_se(iid, iid_previous),
            mean_and_se(gap),
            mean_and_se(added_gap),
        )
        print(f"| {2**level} | " + " | ".join(map(format_estimate, estimates)) + " |")


if __name__ == "__main__":
    summarize(Path(sys.argv[1]))
