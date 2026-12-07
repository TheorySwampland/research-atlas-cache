"""Compare six fixed face-to-volume observables on the archived reports."""

import argparse
import csv
import gzip
import json
import math
import runpy
from pathlib import Path
from statistics import mean
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
STOPPED = runpy.run_path(str(HERE / "frontier-stopped.py"))
SIZES, CHAINS, RANK = (STOPPED[k] for k in ("SIZES", "CHAINS", "RANK"))
IDENTITY = ("L", "s", "chain", "sample")
MASS = ("known", "tree", "native")
NEAR_ZERO_FRACTION = .01


def parse_face(row, cols):
    if len(cols) != 3:
        raise ValueError("incomplete face-volume output")
    known, tree, native = int(cols[0]), float(cols[1]), int(cols[2])
    s = row["s"]
    pairs = 6 * 256 * s**5
    if (
        not math.isfinite(tree)
        or not 0 <= known <= native <= pairs
        or not known - 1e-10*max(1, known) <= tree <= pairs + 1e-10*pairs
    ):
        where = tuple(row[k] for k in IDENTITY)
        raise ValueError(f"inconsistent face-volume count at {where}")
    row.update(known=known, tree=tree, native=native)


def fraction(numerator, denominator):
    a, b = sum(numerator.values()), sum(denominator.values())
    if b <= 0:
        return {"mean": None, "chain_se": None}
    drops = [
        (a - numerator[c]) / (b - denominator[c]) for c in CHAINS if b > denominator[c]
    ]
    error = None
    if len(drops) == len(CHAINS):
        error = math.sqrt((len(CHAINS) - 1)/len(CHAINS) * sum((d - mean(drops))**2 for d in drops))
    return {"mean": a/b, "chain_se": error}


def concentration(rows, key):
    per_chain = {c: sum(r[key] for r in rows if r["chain"] == c) for c in CHAINS}
    total = sum(per_chain.values())
    largest = max(rows, key=lambda r: r[key])
    chain = max(per_chain, key=per_chain.get)
    limit = NEAR_ZERO_FRACTION * total / len(rows)
    return {
        "zero_frames": sum(r[key] == 0 for r in rows),
        "near_zero_frames": sum(r[key] <= limit for r in rows),
        "near_zero_limit": limit,
        "heaviest_chain": {"chain": chain, "share": per_chain[chain]/total} if total else None,
        "heaviest_frame": {
            "chain": largest["chain"], "sample": largest["sample"], "share": largest[key]/total
        } if total else None,
    }


def summarize(rows):
    chain_means = {}
    sizes = {}
    for L in SIZES:
        s = L // 4
        subset = [r for r in rows if r["L"] == L]
        group = {c: [r for r in subset if r["chain"] == c] for c in CHAINS}
        data = {c: {k: mean(r[k] for r in group[c]) for k in MASS} for c in CHAINS}
        chain_means[L] = data

        def values(key, subtract=None):
            return {c: data[c][key] - (data[c][subtract] if subtract else 0) for c in CHAINS}

        scores = {}
        for key in MASS:
            def scaled(g, d):
                return mean(data[c][key] for c in g[L]) / d
            scores[key] = {
                "mean_pairs": RANK["jackknife"]((L,), lambda g: scaled(g, 1)),
                "per_s_power_7_over_2": RANK["jackknife"]((L,), lambda g: scaled(g, s**3.5)),
                "pair_fraction": RANK["jackknife"]((L,), lambda g: scaled(g, 6*256*s**5)),
                "concentration": concentration(subset, key),
            }
        sizes[L] = {
            "scores": scores,
            "tree_over_native": fraction(values("tree"), values("native")),
            "extra_tree_over_extra_native": fraction(values("tree", "known"), values("native", "known")),
        }

    def normalize(groups, L, key):
        return mean(chain_means[L][c][key] for c in groups[L]) / (L//4)**3.5

    scale = {}
    for lo, hi in ((64, 128), (128, 256), (64, 256)):
        if lo not in chain_means or hi not in chain_means:
            continue
        estimates = {}
        for key in MASS:
            lower = [chain_means[lo][c][key] for c in CHAINS]
            if not sum(lower):
                estimates[key] = {"mean": None, "chain_se": None}
            elif max(lower) >= sum(lower):
                point = normalize({hi: CHAINS}, hi, key) / normalize({lo: CHAINS}, lo, key)
                estimates[key] = {"mean": point, "chain_se": None}
            else:
                estimates[key] = RANK["jackknife"](
                    (lo, hi), lambda g: normalize(g, hi, key) / normalize(g, lo, key)
                )
        scale[f"{lo//4}_to_{hi//4}"] = estimates
    return {
        "sizes": sizes,
        "normalized_leaf_width_ratio": scale,
        "near_zero_fraction_of_mean": NEAR_ZERO_FRACTION,
        "chain_means": chain_means,
    }


def collect(directory, jobs, binary=None):
    return STOPPED["collect"](directory, jobs, binary, ("--face",), parse_face)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=6)
    parser.add_argument("--replay-directory", type=Path, help="reuse existing face-volume observer CSV")
    args = parser.parse_args()
    if args.replay_directory is not None:
        rows = collect(args.replay_directory, args.jobs)
    else:
        with TemporaryDirectory(prefix="frontier-stopped-face-") as temp:
            directory = Path(temp)
            rows = collect(directory, args.jobs, STOPPED["build"](directory))
    STOPPED["verify_original"](rows)
    result = summarize(rows)
    with gzip.open(HERE / "frontier-stopped-face-rows.csv.gz", "wt", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=IDENTITY+MASS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    (HERE / "frontier-stopped-face-result.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
