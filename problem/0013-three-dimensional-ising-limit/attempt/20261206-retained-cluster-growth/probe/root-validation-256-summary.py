"""Summarize the frozen root path test on the original four L256 chains."""

import argparse
import csv
import gzip
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "layer-summary.py"))
COLLECTOR = BASE["COLLECTOR"]
SIDE = COLLECTOR["VALIDATION_SIDE"]
DATA = COLLECTOR["DATA"] / "root-validation-256"
REFERENCE_GAINS = ("actual_heavy_only", "shadow_heavy_only", "actual_heavy", "shadow_heavy")


def load(path, expected):
    totals = {key: 0 for key in (*REFERENCE_GAINS, "heavy_best_path", "heavy_path_mass_half")}
    count = 0
    with gzip.open(path, "rt", newline="") as source:
        for row in csv.DictReader(source):
            if int(row["sample"]) != count or int(row["width"]) != SIDE:
                raise ValueError(f"unexpected root row sequence in {path}")
            for key in totals:
                totals[key] += float(row[key]) if key == "heavy_best_path" else int(row[key])
            count += 1
    if count != expected:
        raise ValueError(f"expected {expected} stored samples in {path}, got {count}")
    return totals | {"samples": count}


def estimate(fields):
    scale = fields["samples"] * SIDE**4.5
    integrated = fields["heavy_best_path"]
    half = fields["heavy_path_mass_half"] / 2
    metrics = {
        "integrated_best_path_scaled": integrated / scale,
        "half_probability_lower_scaled": half / scale,
        "half_probability_lower_over_integrated": half / integrated,
    }
    for key in REFERENCE_GAINS:
        gain = fields[key]
        metrics[f"{key}_scaled"] = gain / scale
        metrics[f"integrated_best_path_over_{key}"] = integrated / gain
        metrics[f"half_probability_lower_over_{key}"] = half / gain
    return metrics


def summarize(data):
    metadata = [COLLECTOR["sample_metadata"](SIDE, replica) for replica in range(4)]
    chains = [load(data / f"free-{SIDE}-{chain['replica']}.csv.gz", chain["kept"]) for chain in metadata]
    return {
        "format": "retained-fk-root-validation-256/1",
        "side": SIDE,
        "threshold": 0.5,
        "geodesics": "Selected heavy-heavy contact bundles on the reached children, root only.",
        "samples": sum(chain["samples"] for chain in chains),
        "chain_se": "Paired deletion of one entire chain, recomputing all fractions.",
        "pooled": BASE["summarize_chains"](chains, estimate),
        "chains": [source | {"root": estimate(record)} for source, record in zip(metadata, chains, strict=True)],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--output", type=Path, default=HERE / "root-validation-256-result.json")
    args = parser.parse_args()
    result = summarize(args.data)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
