"""Summarize the dyadic spatial distribution of native weighted face sources."""

import argparse
import csv
import gzip
import json
import math
import runpy
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
STOPPED = runpy.run_path(str(HERE / "frontier-stopped.py"))
SIZES, CHAINS, RANK = (STOPPED[k] for k in ("SIZES", "CHAINS", "RANK"))
IDENTITY = ("L", "s", "chain", "sample")
OCCUPANCY = tuple(f"occupied_{i}" for i in range(1, 5))
MEASURES = (
    "entropy", "collision", "split", "outside_one", "outside_two", "diagonal",
    "occupancy_entropy", *OCCUPANCY, "two_level_entropy",
)
DIFFERENCES = {
    "occupancy_minus_mass": ("occupancy_entropy", "entropy"),
    "two_level_minus_one": ("two_level_entropy", "occupancy_entropy"),
    "two_level_minus_mass": ("two_level_entropy", "entropy"),
}
COLUMNS = (*IDENTITY, "level", "parent_side", "weight", *MEASURES)


def parse_dyadic(row, cols):
    depth = row["L"].bit_length() - 1
    size = 1 + len(MEASURES)
    if len(cols) != depth * size:
        raise ValueError("incomplete dyadic observer record")
    levels = []
    for k in range(depth):
        start = k * size
        weight = int(cols[start])
        values = dict(zip(MEASURES, map(float, cols[start + 1:start + size]), strict=True))
        tol = 1e-10 * max(1, weight)
        occupancy_entropy = math.fsum(values[k] * math.log2(i) for i, k in enumerate(OCCUPANCY, 1))
        if (
            weight < 0
            or (levels and weight != levels[0]["weight"])
            or not all(math.isfinite(q) and q >= 0 for q in values.values())
            or abs(values["collision"] + values["split"] - weight) > tol
            or not .25 * weight - tol <= values["collision"] <= weight + tol
            or any(values[k] > 2 * weight + tol for k in ("entropy", "occupancy_entropy", "two_level_entropy"))
            or not 0 <= values["outside_two"] <= values["outside_one"] <= .75 * weight + tol
            or values["diagonal"] > values["split"] + tol
            or abs(math.fsum(values[k] for k in OCCUPANCY) - weight) > tol
            or abs(occupancy_entropy - values["occupancy_entropy"]) > tol
        ):
            raise ValueError(f"inconsistent child mass at {tuple(row[j] for j in IDENTITY)} level {k + 1}")
        levels.append(dict(level=k + 1, parent_side=1 << (k + 1), weight=weight, **values))
    row["levels"] = levels


def check_archives(frames):
    def key(row):
        return tuple(int(row[k]) for k in IDENTITY)

    with gzip.open(HERE / "frontier-stopped-face-rows.csv.gz", "rt") as stream:
        native = {key(r): int(r["native"]) for r in csv.DictReader(stream)}
    entropy, mass = Counter(), Counter()
    with gzip.open(HERE / "frontier-stopped-face-hist-rows.csv.gz", "rt") as stream:
        for row in csv.DictReader(stream):
            w = int(row["weight"])
            mass[key(row)] += w
            entropy[key(row)] += w * math.log2(int(row["c"]))
    if mass != native:
        raise ValueError("face marking and native face archives disagree")
    levels = []
    for frame in frames:
        identity = key(frame)
        if any(r["weight"] != native[identity] for r in frame["levels"]):
            raise ValueError(f"dyadic level lost native face mass at {identity}")
        total = math.fsum(r["entropy"] for r in frame["levels"])
        if not math.isclose(total, entropy[identity], abs_tol=1e-7, rel_tol=1e-10):
            raise ValueError(f"dyadic entropy did not telescope at {identity}")
        for k in ("occupancy_entropy", "two_level_entropy"):
            observed = math.fsum(r[k] for r in frame["levels"])
            if observed - total > 1e-10 * max(1, total):
                raise ValueError(f"route exceeds uniform terminal entropy at {identity} for {k}")
        levels.extend({k: frame[k] for k in IDENTITY} | r for r in frame["levels"])
    return levels


def summarize(rows, custom_intervals=()):
    result = {}
    for L in SIZES:
        subset = [r for r in rows if r["L"] == L]
        depth = L.bit_length() - 1
        levels = range(1, depth+1)
        by_chain = {
            c: {k: [r for r in subset if (r["chain"], r["level"]) == (c, k)] for k in levels}
            for c in CHAINS
        }
        counts = {
            c: {k: {name: math.fsum(r[name] for r in group) for name in ("weight", *MEASURES)}
                for k, group in by_level.items()}
            for c, by_level in by_chain.items()
        }
        if any(len(data) != STOPPED["FRAMES"] for g in by_chain.values() for data in g.values()):
            raise ValueError(f"incomplete dyadic level archive at {L}")

        def section(first, last):
            selected = range(first, last+1)
            weights = {c: counts[c][first]["weight"] for c in CHAINS}

            totals = {key: {c: math.fsum(counts[c][k][key] for k in selected) for c in CHAINS}
                      for key in MEASURES}
            for key, (a, b) in DIFFERENCES.items():
                totals[key] = {c: totals[a][c] - totals[b][c] for c in CHAINS}

            def estimate(divide):
                return {
                    key: RANK["jackknife"](
                        (L,), lambda g: sum(total[c] for c in g[L]) / (divide * sum(weights[c] for c in g[L]))
                    )
                    for key, total in totals.items()
                }

            return {
                "levels": [first, last],
                "parent_sides": [1 << first, 1 << last],
                "relative_sides": [(1 << first) / L, (1 << last) / L],
                "per_level": estimate(len(selected)),
                "sum_over_levels": estimate(1),
            }

        choices = {
            "all": (1, depth),
            "omit_two_coarsest": (1, depth-2),
            "omit_two_finest": (3, depth),
            "omit_both_ends": (3, depth-2),
        }
        choices.update({f"levels_{i}_{j}": (i,j) for i,j in custom_intervals if 1 <= i <= j <= depth})
        result[L] = {
            "levels": {k: section(k,k) for k in levels},
            "intervals": {key: section(i,j) for key,(i,j) in choices.items() if i<=j},
        }
    return result


def collect(directory, jobs, binary=None):
    return STOPPED["collect"](directory, jobs, binary, ("--face-dyadic",), parse_dyadic)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--replay-directory", type=Path, help="reuse existing dyadic observer CSV")
    source.add_argument("--aggregate", type=Path, help="summarize a previously saved dyadic aggregate")
    parser.add_argument("--interval", type=int, nargs=2, action="append", default=[],
                        metavar=("FIRST", "LAST"), help="summarize an inclusive parent-level interval")
    args = parser.parse_args()
    if any(not 1 <= a <= b <= max(SIZES).bit_length()-1 for a,b in args.interval):
        parser.error("interval endpoints must be ordered valid parent levels")

    if args.aggregate is not None:
        with gzip.open(args.aggregate, "rt") as stream:
            rows = [
                {k: (float(r[k]) if k in MEASURES else int(r[k])) for k in COLUMNS}
                for r in csv.DictReader(stream)
            ]
        print(json.dumps(summarize(rows, args.interval), indent=2))
        return
    if args.replay_directory is not None:
        frames = collect(args.replay_directory, args.jobs)
    else:
        with TemporaryDirectory(prefix="frontier-stopped-face-dyadic-") as temp:
            directory = Path(temp)
            frames = collect(directory, args.jobs, STOPPED["build"](directory))
    STOPPED["verify_original"](frames)
    rows = check_archives(frames)
    result = summarize(rows, args.interval)
    with gzip.open(HERE / "frontier-stopped-face-dyadic-rows.csv.gz", "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "frontier-stopped-face-dyadic-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
