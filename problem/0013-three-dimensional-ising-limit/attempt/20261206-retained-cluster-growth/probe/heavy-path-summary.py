"""Summarize exact capped heavy-path gains and pre-seam heavy-pair scores."""

import argparse
from collections import defaultdict
import csv
import gzip
import json
import math
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "layer-summary.py"))
COLLECTOR = BASE["COLLECTOR"]
DATA = COLLECTOR["DATA"] / "heavy-path"
SIZES, PATH_NAMES = (COLLECTOR[key] for key in ("SIZES", "HEAVY_PATH_NAMES"))
PATH_CLASSES = (*PATH_NAMES, "heavy")
ARMS = ("actual", "shadow")


def load(path, side, floating=lambda key: "_score_" in key):
    levels = defaultdict(lambda: defaultdict(int))
    maxima = defaultdict(lambda: defaultdict(float))
    geometry = defaultdict(set)
    with gzip.open(path, "rt", newline="") as source:
        for row in csv.DictReader(source):
            sample = int(row.pop("sample"))
            width = int(row.pop("width"))
            region = row.pop("region")
            if region in geometry[sample, width]:
                raise ValueError(f"duplicated region in {path}: {sample=}, {width=}, {region=}")
            geometry[sample, width].add(region)
            for key, value in row.items():
                if key.endswith("_score_largest"):
                    maxima[width][key] = max(maxima[width][key], float(value))
                else:
                    levels[width][key] += float(value) if floating(key) else int(value)
    samples = sorted({sample for sample, _ in geometry})
    widths = COLLECTOR["widths"](side)
    if not samples or samples != list(range(len(samples))):
        raise ValueError(f"non-contiguous sample prefix in {path}")
    for sample in samples:
        for width in widths:
            expected = {"boundary", "interior"} if side // width > 2 else {"boundary"}
            if geometry[sample, width] != expected:
                raise ValueError(f"missing or extra region in {path}: {sample=}, {width=}")
    for width in widths:
        if levels[width]["parents"] != len(samples) * (side // width)**3:
            raise ValueError(f"parent count mismatch in {path}: {width=}")
    return len(samples), levels, maxima


def estimates_for_level(chains, width):
    summarize = BASE["summarize_chains"]

    def estimate(fields):
        volume = fields["parents"] * width**3
        scale = volume * width**1.5
        result = {}
        for arm in ARMS:
            full = fields[f"{arm}_heavy"]
            for name in PATH_CLASSES:
                gain = fields[f"{arm}_{name}"]
                result[f"{arm}_{name}_share_of_full_heavy"] = gain / full if full else None
                result[f"{arm}_{name}_per_site"] = gain / volume
                result[f"{arm}_{name}_per_site_scaled"] = gain / scale
            light_relay = fields[f"{arm}_zero_internal"] - fields[f"{arm}_direct_hh"]
            result[f"{arm}_via_light_relay_only_share_of_full_heavy"] = light_relay / full if full else None
        for group in ("candidate", "retained"):
            prefix = f"{group}_hh_score"
            result[f"{prefix}_total_per_site_scaled"] = fields[f"{prefix}_total"] / scale
            result[f"{prefix}_mean_parent_largest_scaled"] = fields[f"{prefix}_sum_parent_largest"] / scale
            total = fields[f"{prefix}_total"]
            result[f"{prefix}_largest_share_of_total"] = fields[f"{prefix}_sum_parent_largest"] / total if total else None
        return result

    return summarize(chains, estimate)


def root_growth(lower, upper):
    lower_side, lower_chains = lower
    upper_side, upper_chains = upper

    def estimate(group, side, key):
        return sum(chain[side][key] for chain in group) / (side**3 * sum(chain[side]["parents"] for chain in group))

    def jackknife_variance(drops):
        m = sum(drops) / len(drops)
        return (len(drops) - 1) / len(drops) * sum((entry - m)**2 for entry in drops)

    result = {}
    for arm in ARMS:
        for path in PATH_CLASSES:
            key = f"{arm}_{path}"
            denominator = estimate(lower_chains, lower_side, key)
            numerator = estimate(upper_chains, upper_side, key)
            lower_drops = [estimate(lower_chains[:i] + lower_chains[i+1:], lower_side, key)
                           for i in range(len(lower_chains))]
            upper_drops = [estimate(upper_chains[:i] + upper_chains[i+1:], upper_side, key)
                           for i in range(len(upper_chains))]
            if not denominator or not all(lower_drops):
                result[key] = {"mean": None, "chain_se": None}
                continue
            error = math.sqrt(jackknife_variance([numerator / value for value in lower_drops])
                              + jackknife_variance([value / denominator for value in upper_drops]))
            result[key] = {"mean": numerator / denominator, "chain_se": error}
    return {"from": lower_side, "to": upper_side, "root_gain_per_site_ratio": result}


def summarize(data, sides, replicas):
    panels, host_chains = [], []
    for side in sides:
        samples, chains, maxima = zip(*(load(data / f"free-{side}-{replica}.csv.gz", side)
                                        for replica in replicas), strict=True)
        if len(set(samples)) != 1:
            raise ValueError(f"unequal sample prefixes for L={side}")
        levels = []
        for width in COLLECTOR["widths"](side):
            results = estimates_for_level([chain[width] for chain in chains], width)
            observed = {key: max(entry[width][key] for entry in maxima) / width**4.5
                        for key in maxima[0][width]}
            levels.append({"width": width, "minimum_heavy_mass": math.isqrt(width) + 1,
                           "observed_maximum_score_scaled": observed, "metrics": results})
        panels.append({"side": side, "samples": sum(samples), "levels": levels,
                       "chains": [COLLECTOR["sample_metadata"](side, replica) | {"kept": kept}
                                  for replica, kept in zip(replicas, samples, strict=True)]})
        host_chains.append((side, chains))
    return {
        "format": "retained-fk-heavy-path/1",
        "beta": 0.221654626,
        "normalization": "Per site pools parents in one host layer. Scaled values also divide by parent width^1.5.",
        "chain_se": "Delete one complete chain and recompute ratios. Different sizes use independent deletions.",
        "panels": panels,
        "root_size_comparisons": [root_growth(lower, upper)
                                  for lower, upper in zip(host_chains, host_chains[1:])],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=SIZES, default=list(SIZES))
    parser.add_argument("--replicas", type=int, nargs="+", choices=range(4), default=list(range(4)))
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--output", type=Path, default=HERE / "heavy-path-result.json")
    args = parser.parse_args()
    if len(args.replicas) < 2 or len(set(args.replicas)) != len(args.replicas):
        parser.error("provide at least two distinct replicas")
    if len(set(args.sides)) != len(args.sides):
        parser.error("provide distinct sides")
    result = summarize(args.data, sorted(args.sides), args.replicas)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
