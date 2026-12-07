"""Price the tree-capacity guarantee and pair the two-scale estimates on identical chains."""

import csv
import gzip
import json
import math
import runpy
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
TREE = runpy.run_path(str(HERE / "frontier-stopped-tree.py"))
RANK, CHAINS, SIZES = (TREE[k] for k in ("RANK", "CHAINS", "SIZES"))
GRAPHS = TREE["GRAPHS"]
C = math.sqrt(2 / 3)


def records(filename):
    with gzip.open(HERE / filename, "rt", newline="") as f:
        rows = list(csv.DictReader(f))
    found = {tuple(int(r[k]) for k in ("L", "chain", "sample")): r for r in rows}
    if len(found) != len(rows) or len(rows) != len(SIZES) * len(CHAINS) * TREE["STOPPED"]["FRAMES"]:
        raise ValueError("incomplete or duplicate frozen frames")
    return found


def summarize():
    forest = records("frontier-stopped-tree-rows.csv.gz")
    plane = records("frontier-stopped-plane-rows.csv.gz")
    if forest.keys() != plane.keys():
        raise ValueError("tree and plane frame identities differ")
    groups = {}
    for (L, chain, sample), r in forest.items():
        old = plane[L, chain, sample]
        if any(int(r[k]) != int(old[k]) for k in ("m0", "selected", "seed_site", "winner")):
            raise ValueError("stopping report differs across observers")
        values = {"m0": int(r["m0"]), "winner": int(r["winner"]),
                  "direct": float(r["all_direct"]), "full": float(r["all_max"]),
                  "realized_near": int(old["realized_near"]),
                  "plane": float(old["certified_independent_two"])}
        for graph in GRAPHS:
            direct, tree, one, best = (float(r[f"{graph}_{k}"]) for k in ("direct", "tree", "one", "max"))
            floor = direct + C * (tree - direct)
            combined = max(one, floor + best - tree)
            if not direct <= combined + 1e-7 or combined > best + 1e-7:
                raise ValueError("capacity floor outside deterministic bounds")
            values[f"{graph}_flow"] = floor
            values[f"{graph}_flow_one"] = combined
        groups.setdefault((L, chain), []).append(values)
    stats = {(L, c): {k: mean(v[k] for v in vals) for k in vals[0]}
             for (L, c), vals in groups.items()}
    archive = json.loads((HERE / "frontier-stopped-result.json").read_text())["chain_means"]

    def value(g, L, key):
        return mean(stats[L, c][key] for c in g[L])

    def native(g, L):
        return mean(archive[str(L)][str(c)]["native"] for c in g[L])

    def ratio(g, L, key, calibrated):
        mass = value(g, L, "m0") + value(g, L, key)
        if calibrated:
            mass += native(g, L) - value(g, L, "winner")
        return mass / (4**2.25 * native(g, L // 4))

    def aligned(g, key, calibrated):
        return ratio(g, 64, key, calibrated) * ratio(g, 256, key, calibrated)

    keys = ["direct", "full", "plane"] + [f"{graph}_{k}" for graph in GRAPHS for k in ("flow", "flow_one")]
    jack = RANK["jackknife"]
    sizes = {}
    for L in SIZES:
        sizes[L] = {
            key: {
                "mean_new": jack((L,), lambda g: value(g, L, key)),
                "calibrated_ratio": jack((L, L // 4), lambda g: ratio(g, L, key, True)),
            } for key in keys
        }
        sizes[L]["full_share_of_realized_near"] = jack(
            (L,), lambda g: value(g, L, "full") / value(g, L, "realized_near")
        )
    products = {}
    differences = {}
    for mode, cal in (("raw", False), ("calibrated", True)):
        products[mode] = {k: jack((16, 64, 256), lambda g: aligned(g, k, cal)) for k in keys}
        differences[mode] = {
            k: jack((16, 64, 256), lambda g: aligned(g, "full", cal) - aligned(g, k, cal))
            for k in ("direct", "plane")
        }
    return {"increments_retained": C, "sizes": sizes, "products": products, "paired_differences": differences}


if __name__ == "__main__":
    (HERE / "tree-capacity-result.json").write_text(json.dumps(summarize(), indent=2) + "\n")
