"""Joint original-chain jackknife for actual and recombined root faces."""

import argparse
from collections import defaultdict
import csv
import gzip
import json
import math
from pathlib import Path
import runpy
from statistics import mean


HERE = Path(__file__).resolve().parent
PROBE = runpy.run_path(str(HERE / "face-recombination.py"))
DATA, SIZES, REPLICAS, FACES = (PROBE[k] for k in ("DATA", "SIZES", "REPLICAS", "FACES"))
INTEGER_FIELDS = ("ab_any", "ab_three", "ab_star", "pairs_any", "pairs_three", "pairs_star")
SCORES = ("ab_any", "ab_three", "ab_star", "direct", "collision", "collision_binned")


def load(data, side):
    baseline = defaultdict(lambda: defaultdict(int))
    baseline_rows = set()
    with gzip.open(data / f"hhalf-{side}.csv.gz", "rt", newline="") as source:
        for row in csv.DictReader(source):
            sample, chain = int(row["sample"]), int(row["chain"])
            if (sample, chain) in baseline_rows or row["hhalf_replay"] != row["hhalf_archive"]:
                raise ValueError(f"invalid Hhalf pairing at {side=}, {sample=}, {chain=}")
            baseline_rows.add((sample, chain))
            for key in ("hhalf_replay", "hhalf_archive"):
                baseline[chain][key] += int(row[key])
            baseline[chain]["samples"] += 1
    kept = baseline[0]["samples"]
    if kept <= 0 or baseline_rows != {(k, r) for k in range(kept) for r in range(REPLICAS)}:
        raise ValueError(f"incomplete Hhalf pairing at {side=}")

    records = defaultdict(lambda: defaultdict(int))
    present = set()
    with gzip.open(data / f"face-{side}.csv.gz", "rt", newline="") as source:
        for row in csv.DictReader(source):
            sample, left, right, face = (int(row.pop(key)) for key in ("sample", "left_chain", "right_chain", "face"))
            key = (sample, left, right, face)
            if key in present:
                raise ValueError(f"duplicate face row at {side=}: {key}")
            present.add(key)
            for field, value in row.items():
                integer = field.removeprefix("all_").removeprefix("retained_") in INTEGER_FIELDS
                records[left, right, face][field] += int(value) if integer else float(value)
    if present != {(k, a, b, f) for k in range(kept) for a in range(REPLICAS)
                   for b in range(REPLICAS) for f in range(FACES)}:
        raise ValueError(f"incomplete face rows at {side=}")
    return records, baseline, kept


def estimates(records, baseline, kept, side, faces, chains):
    # A mixed observation belongs to both original chains. Dropping a chain
    # removes every ordered mixed pair in which it contributed either side.
    count = len(chains)
    total = {"actual": defaultdict(int), "mixed": defaultdict(int)}
    for left in chains:
        for right in chains:
            group = total["actual" if left == right else "mixed"]
            for face in faces:
                for key, value in records[left, right, face].items():
                    group[key] += value
    denominators = {"actual": kept * count, "mixed": kept * count * (count - 1)}
    norm = side**4.5
    result = {}
    for key in ("hhalf_replay", "hhalf_archive"):
        average = sum(baseline[chain][key] for chain in chains) / denominators["actual"]
        result[key] = average
        result[f"{key}_scaled"] = average / norm
    hhalf = result["hhalf_replay"]

    def ratio(numerator, denominator):
        return numerator / denominator if denominator else None

    for group, rank in (("actual", "all"), ("actual", "retained"), ("mixed", "all")):
        prefix = f"{group}_{rank}"
        numerators = {key: value / denominators[group]
                      for key, value in total[group].items() if key.startswith(rank + "_")}
        value = lambda measure: numerators[f"{rank}_{measure}"]
        for key in SCORES:
            result[f"{prefix}_{key}"] = value(key)
            result[f"{prefix}_{key}_scaled"] = value(key) / norm
            result[f"{prefix}_{key}_over_hhalf"] = ratio(value(key), hhalf)
        for key in ("pairs_any", "pairs_three", "pairs_star"):
            result[f"{prefix}_{key}"] = value(key)
        for basis in ("ab", "pairs"):
            result[f"{prefix}_{basis}_star_over_three"] = ratio(value(f"{basis}_star"), value(f"{basis}_three"))
        for key in ("collision", "collision_binned"):
            result[f"{prefix}_{key}_over_three"] = ratio(value(key), value("ab_three"))
    for key in ("ab_any", "ab_three", "ab_star", "pairs_any", "pairs_three", "pairs_star", "direct"):
        result[f"mixed_over_actual_{key}"] = ratio(result[f"mixed_all_{key}"], result[f"actual_all_{key}"])
        result[f"p75_over_actual_{key}"] = ratio(result[f"actual_retained_{key}"], result[f"actual_all_{key}"])
    return result


def jackknife(records, baseline, kept, side, faces):
    def estimate(chains):
        return estimates(records, baseline, kept, side, faces, chains)

    chains = list(range(REPLICAS))
    central = estimate(chains)
    dropped = [estimate(chains[:i] + chains[i+1:]) for i in chains]
    result = {}
    for key, value in central.items():
        subset = [record[key] for record in dropped]
        error = None
        if value is not None and all(entry is not None for entry in subset):
            center = mean(subset)
            error = math.sqrt((REPLICAS - 1) / REPLICAS * sum((entry - center)**2 for entry in subset))
        result[key] = {"mean": value, "chain_se": error}
    return result


def summarize(data, sides):
    panels = []
    for side in sides:
        records, baseline, kept = load(data, side)
        panels.append({
            "side": side, "original_samples": kept * REPLICAS,
            "ordered_mixed_samples": kept * REPLICAS * (REPLICAS - 1),
            "records_per_original_chain": kept,
            "root": jackknife(records, baseline, kept, side, list(range(FACES))),
            "faces": [{"face": face, "metrics": jackknife(records, baseline, kept, side, [face])}
                      for face in range(FACES)],
        })
    return {
        "format": "retained-fk-face-recombination/1",
        "beta": 0.221654626,
        "cutoff": "mass > floor(sqrt(L)) on the actual reached root children",
        "star": "all four 3-site L shapes within every 2-by-2 face square",
        "triple_collision_bins": "unordered dyadic endpoint masses, computed separately within each face and frame",
        "mixed": "all ordered distinct original chains at the same sample number, no reflection or rotation",
        "chain_se": "Delete one original chain and every ordered mixed pair using it on either side.",
        "panels": panels,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=SIZES, default=list(SIZES))
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--output", type=Path, default=HERE / "face-recombination-result.json")
    args = parser.parse_args()
    if len(set(args.sides)) != len(args.sides):
        parser.error("provide distinct sides")
    result = summarize(args.data, sorted(args.sides))
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
