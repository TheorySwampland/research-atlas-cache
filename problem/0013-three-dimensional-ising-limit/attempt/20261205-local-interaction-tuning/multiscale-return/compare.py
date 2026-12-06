# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Compare the two return estimates on exactly the same variance normalization."""

import argparse
import json
from pathlib import Path
import runpy
import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixed", type=Path)
    parser.add_argument("median", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    here = Path(__file__).parent
    geom = runpy.run_path(str(here / "core-study.py"))["Geometry"](8)
    jackknife = runpy.run_path(str(here / "median-study.py"))["jackknife"]
    core = json.loads((args.fixed/"core-summary.json").read_text())["cases"]["8"]["validation"]
    median = json.loads(args.median.read_text())["models"]

    def ratio(core_group, bank_group):
        q = geom.metrics(core_group.mean(axis=0), 1.0, False)
        weights, weighted_inverse, _ = bank_group.mean(axis=0)
        return {"median_to_two_point_bound": (4/3) * q["D"] / q["T"] * weighted_inverse / weights}

    results = {}
    for name, model in (("original","original"), ("uniform","common"), ("multiscale","selected")):
        selected = [r for r in core["chains"] if r["model"] == model]
        core_group = np.stack([geom.load(args.fixed/"chains"/r["file"]).mean(axis=0) for r in selected])
        bank_group = np.array(median[name]["replicate_block_means_product_numerator_and_weighted_median"])
        results[name] = jackknife((core_group, bank_group), ratio, ("independent_core", "median_banks"))
    args.output.write_text(json.dumps(results, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
