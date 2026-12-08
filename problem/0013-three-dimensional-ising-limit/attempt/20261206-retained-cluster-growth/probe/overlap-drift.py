"""Pool the matched finite scale increments and evaluate the single-cluster square bound."""

import csv
import gzip
import json
import runpy
from collections import defaultdict
from functools import cache
from itertools import combinations
from pathlib import Path
from statistics import mean


HERE = Path(__file__).resolve().parent
COLLAR = runpy.run_path(str(HERE / "overlap-collar.py"))
SIDES = tuple(COLLAR["SIDES"])
CHAINS = tuple(COLLAR["CHAINS"])
jackknife = COLLAR["jackknife"]


def pooled_increments():
    with gzip.open(COLLAR["ARCHIVE"], "rt") as stream:
        groups = COLLAR["assess"](COLLAR["decode"](stream))

    @cache
    def piece(side, scope, kept):
        width = side // 4
        records = [row for row in groups[side, width]
                   if row["left"] in kept and row["right"] in kept]
        totals = defaultdict(int)
        for row in records:
            child = [row[f"halo_child{i}"] for i in range(8)]
            chosen = min(range(8), key=lambda i: (-child[i], row[f"halo_rep{i}"]))
            baseline = sum(mass**2 for mass in child)
            totals["new_square"] += row[f"{scope}_square"] - row["halo_child_square_sum"]
            totals["truncated_gain"] += row[f"{scope}_halo_y1_square"] - baseline
            totals["fixed_gain"] += row[f"{scope}_halo_anchor{chosen}"]**2 - baseline
            totals["eight_gain"] += row[f"{scope}_halo_oracle1_square"] - baseline
            totals["maximum_gain"] += row[f"{scope}_max_square"] - baseline
        normalizer = len(records) * width**3
        return {key: value / normalizer for key, value in totals.items()}

    def total(active, scope, key):
        return sum(piece(side, scope, tuple(active[side]))[key] for side in SIDES)

    output = {}
    for scope in ("union", "parent"):
        def fraction(active, key):
            numerator = total(active, scope, key)
            denominator = total(active, scope, "new_square")
            if denominator <= 0:
                raise ValueError("nonpositive pooled square gain in a chain deletion")
            return numerator / denominator

        output[scope] = {
            "new_square": jackknife(SIDES, lambda active: total(active, scope, "new_square")),
            **{key: jackknife(SIDES, lambda active: fraction(active, key))
               for key in ("truncated_gain", "fixed_gain", "eight_gain", "maximum_gain")},
        }
    return output


def moment_floor():
    singles = defaultdict(list)
    joint = defaultdict(list)
    with gzip.open(HERE / "overlap-single-rows.csv.gz", "rt") as stream:
        for row in csv.DictReader(stream):
            side, width, chain = (int(row[k]) for k in ("L", "w", "chain"))
            if side == 4 * width:
                singles[side, row["scope"], chain].append((int(row["largest"])**2, int(row["square"])))
    with gzip.open(HERE / "bulk-overlap-rows.csv.gz", "rt") as stream:
        for row in csv.DictReader(stream):
            side, width, a, b = (int(row[k]) for k in ("L", "w", "left", "right"))
            if side == 4 * width:
                joint[side, a, b].append(int(row["full_square"]))
    if any(len(group) != COLLAR["FRAMES"] for group in (*singles.values(), *joint.values())):
        raise ValueError("incomplete original-chain mean")
    one_mean = {key: tuple(map(mean, zip(*values))) for key, values in singles.items()}
    pair_mean = {key: mean(values) for key, values in joint.items()}

    def read(active, side, scope, metric):
        pairs = tuple(combinations(active[side], 2))
        if metric == "single_leading_share":
            largest, total = map(mean, zip(*(one_mean[side, scope, a] for a in active[side])))
            return largest / total
        component = 0 if metric == "lower" else 1
        numerator = mean(one_mean[side, scope, a][component] * one_mean[side, scope, b][component]
                         for a, b in pairs)
        variance = mean(pair_mean[side, a, b] for a, b in pairs)
        return numerator / ((side // 4)**6 * variance)

    metrics = ("lower", "single_leading_share", "susceptibility_ratio")
    return {side: {scope: {metric: jackknife((side,), lambda groups: read(groups, side, scope, metric))
                           for metric in metrics} for scope in ("cropped", "full")} for side in SIDES}


if __name__ == "__main__":
    print(json.dumps({"pooled": pooled_increments(), "single_square_floor": moment_floor()}, indent=2))
