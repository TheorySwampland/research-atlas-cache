# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Compare the actual squared two-point bubble in the central block of the trial."""

import argparse
from pathlib import Path
import json
import runpy
import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixed", type=Path)
    parser.add_argument("matched", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    here = Path(__file__).parent
    geometry = runpy.run_path(str(here / "core-study.py"))["Geometry"]
    jackknife = runpy.run_path(str(here / "median-study.py"))["jackknife"]
    results = []
    for dose, folder in (("fixed",args.fixed), ("matched",args.matched)):
        for size, case in json.loads((folder / "core-summary.json").read_text())["cases"].items():
            geom = geometry(int(size))
            models = {}
            for record in case["validation"]["chains"]:
                # The only cohort shared between the two doses is the undeformed reference.
                source = args.fixed if dose=="matched" and record["model"]=="original" else folder
                orbit_means = geom.load(source / "chains" / record["file"]).mean(axis=0)[:len(geom.g_count)]
                models.setdefault(record["model"], []).append(orbit_means)
            models = {name: np.stack(group) for name, group in models.items()}

            def shells(group):
                n = len(group)
                squared = (group.sum(axis=0)**2 - (group**2).sum(axis=0)) / (n*(n-1))
                return np.bincount(geom.shell, weights=squared[geom.g_orbit], minlength=4) / geom.sites

            def level(group):
                values = shells(group)
                return {"B":values.sum(), **{f"shell_{i}":v for i,v in enumerate(values)}}

            def ratio(group, reference):
                return {"ratio":shells(group).sum()/shells(reference).sum()}

            for name, group in models.items():
                output = jackknife((group,),level)
                if name != "original":
                    output["to_original"] = jackknife((group,models["original"]),ratio)["ratio"]
                results.append({"R":int(size), "dose":dose, "model":name, **output})
    args.output.write_text(json.dumps(results, indent=2, allow_nan=False)+"\n")


if __name__ == "__main__":
    main()
