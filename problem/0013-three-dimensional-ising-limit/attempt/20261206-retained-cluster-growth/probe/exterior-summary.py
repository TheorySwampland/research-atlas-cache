"""Joint original-chain errors for tile moments on genuinely free exteriors."""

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
PROBE = runpy.run_path(str(HERE / "exterior.py"))
INTERIOR = runpy.run_path(str(HERE / "face-recombination-summary.py"))
DATA = PROBE["DATA"]
CHAINS = tuple(range(PROBE["REPLICAS"]))
AXES = (0, 1, 2)
GRAPHS = ("p75", "native")
TILES = (1, 2, 4, 8)
SITES = ("all_any", "heavy_three", "heavy_star", "heavy_fixed_star")


def load(data, side):
    audit = set()
    with gzip.open(data / f"audit-{side}.csv.gz", "rt", newline="") as source:
        for row in csv.DictReader(source):
            key = int(row["chain"]), int(row["sample"])
            if key in audit:
                raise ValueError(f"duplicate replay audit row: {side=}, {key=}")
            audit.add(key)
    kept, leftover = divmod(len(audit), len(CHAINS))
    if not kept or leftover or audit != {(chain, sample) for chain in CHAINS for sample in range(kept)}:
        raise ValueError(f"incomplete native/P75 archive check at l={side}")
    sites = defaultdict(lambda: defaultdict(int))
    observed = set()
    with gzip.open(data / f"site-{side}.csv.gz", "rt", newline="") as source:
        for row in csv.DictReader(source):
            sample, left, right, axis = (int(row[key]) for key in ("sample", "left_chain", "right_chain", "axis"))
            graph = row["graph"]
            key = sample, left, right, axis, graph
            values = [int(row[field]) for field in SITES]
            if key in observed or any(a < b for a, b in zip(values, values[1:])):
                raise ValueError(f"invalid exact site-partner audit at l={side}: {key}")
            observed.add(key)
            for field, value in zip(SITES, values, strict=True):
                sites[left, right, axis, graph][field] += value
    expected = {(s, a, b, axis, graph) for s in range(kept) for a in CHAINS for b in CHAINS if a != b
                for axis in AXES for graph in GRAPHS}
    if observed != expected:
        raise ValueError(f"missing ordered distinct-chain site rows at l={side}")
    moments = {}
    with gzip.open(data / f"tile-{side}.csv.gz", "rt", newline="") as source:
        for row in csv.DictReader(source):
            left, right, axis, tile, lo, hi = (int(row[key]) for key in
                ("left_chain", "right_chain", "axis", "tile", "left_mass_bin", "right_mass_bin"))
            graph = row["graph"]
            key = left, right, axis, graph, tile, lo, hi
            event, first, second, framewise = (float(row[k]) for k in ("event", "w1", "w2", "framewise"))
            if (key in moments or left == right or (0, left, right, axis, graph) not in expected
                or tile not in TILES or not 0 < event <= first <= second
                or not 0 < framewise <= event * (1 + 1e-12)):
                raise ValueError(f"invalid pooled tile stratum at l={side}: {key}")
            moments[key] = event, first, second, framewise
    return sites, moments, kept


def ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def estimate(records, side, chains, axes=AXES):
    sites, moments, kept = records
    count = kept * len(chains) * (len(chains) - 1)
    normalization = 4 / (count * (2 * side)**4.5)
    chains, axes = set(chains), set(axes)
    combined = defaultdict(lambda: [0., 0., 0., 0.])
    for (left, right, axis, graph, tile, bin_a, bin_b), values in moments.items():
        if left in chains and right in chains and axis in axes:
            cell = combined[axis, graph, tile, bin_a, bin_b]
            for i, value in enumerate(values):
                cell[i] += value
    tile_values = defaultdict(lambda: defaultdict(float))
    for (_, graph, tile, _, _), (event, first, second, framewise) in combined.items():
        summary = tile_values[graph, tile]
        summary["exact"] += event
        summary["aggregate_first"] += first * first / second
        summary["framewise"] += framewise

    result = {}
    for graph in GRAPHS:
        exact_sites = {
            key: sum(cell[key] for (a, b, d, g), cell in sites.items()
                     if a in chains and b in chains and d in axes and g == graph) * normalization
            for key in SITES
        }
        measurements = {f"site_{key}_scaled": value for key, value in exact_sites.items()}
        for tile in TILES:
            cell = tile_values[graph, tile]
            for key in ("exact", "aggregate_first", "framewise"):
                measurements[f"tile{tile}_{key}_scaled"] = cell[key] * normalization
            measurements[f"tile{tile}_aggregate_first_share_of_exact"] = ratio(cell["aggregate_first"], cell["exact"])
        site_heavy = measurements["tile1_exact_scaled"]
        if not exact_sites["heavy_three"] <= site_heavy <= exact_sites["all_any"] * (1 + 1e-12):
            raise ValueError(f"exact three/heavy/all site masses do not nest at l={side}, graph={graph}")
        measurements["site_heavy_share_of_all"] = ratio(site_heavy, exact_sites["all_any"])
        result[graph] = measurements
    return result


def variance(values):
    average = mean(values)
    count = len(values)
    return (count - 1) / count * sum((value - average)**2 for value in values)


def jackknife(records, side, axes=AXES):
    central = estimate(records, side, CHAINS, axes)
    drops = [estimate(records, side, tuple(a for a in CHAINS if a != omit), axes) for omit in CHAINS]
    result = {}
    for graph, values in central.items():
        result[graph] = {}
        for key, value in values.items():
            leaveouts = [record[graph][key] for record in drops]
            error = math.sqrt(variance(leaveouts)) if value is not None and all(x is not None for x in leaveouts) else None
            result[graph][key] = {"mean": value, "chain_se": error}
    return result, drops


def comparison(numerator, numerator_drop, denominator, denominator_drop):
    first_drops = [entry / denominator for entry in numerator_drop]
    second_drops = [numerator / entry for entry in denominator_drop]
    return {"mean": numerator / denominator, "chain_se": math.sqrt(variance(first_drops) + variance(second_drops))}


def match_references(side, exterior, drops):
    parent = 2 * side
    exterior_score = exterior["p75"]
    out = {}
    older_metrics = {"tile1_exact_scaled": "mixed_all_ab_any_scaled",
                     "site_heavy_three_scaled": "mixed_all_ab_three_scaled",
                     "site_heavy_star_scaled": "mixed_all_ab_star_scaled"}
    if parent in (64, 128):
        cells, baseline, kept = INTERIOR["load"](INTERIOR["DATA"], parent)
        axes = list(range(INTERIOR["FACES"]))
        full = INTERIOR["estimates"](cells, baseline, kept, parent, axes, list(CHAINS))
        prior_drops = [INTERIOR["estimates"](cells, baseline, kept, parent, axes, [a for a in CHAINS if a != drop])
                       for drop in CHAINS]
        for key, metric in older_metrics.items():
            earlier = [record[metric] for record in prior_drops]
            out[key] = {
                "interior_mixed": {"mean": full[metric], "chain_se": math.sqrt(variance(earlier))},
                "exterior_over_interior": comparison(exterior_score[key]["mean"], [entry["p75"][key] for entry in drops],
                                                     full[metric], earlier),
            }
        hhalf = full["hhalf_replay_scaled"]
        hhalf_drop = [record["hhalf_replay_scaled"] for record in prior_drops]
    else:
        validation = json.loads((HERE / "root-validation-256-result.json").read_text())
        hhalf = validation["pooled"]["half_probability_lower_scaled"]["mean"]
        reference = [row["root"]["half_probability_lower_scaled"] for row in validation["chains"]]
        hhalf_drop = [mean(reference[i] for i in CHAINS if i != drop) for drop in CHAINS]
    out["hhalf"] = {
        "root_reference": {"mean": hhalf, "chain_se": math.sqrt(variance(hhalf_drop))},
        "p75_exterior_over_hhalf": {
            key: comparison(exterior_score[key]["mean"], [entry["p75"][key] for entry in drops], hhalf, hhalf_drop)
            for key in ("site_heavy_three_scaled", "site_heavy_star_scaled", "site_heavy_fixed_star_scaled",
                        *(f"tile{tile}_{measure}_scaled" for tile in TILES for measure in ("exact", "aggregate_first")))
        },
    }
    return out


def summarize(data, sizes):
    panels = []
    for side in sorted(sizes):
        records = load(data, side)
        root, drops = jackknife(records, side)
        panels.append({
            "child_side": side, "parent_side": 2 * side, "minimum_heavy_mass": math.isqrt(2 * side) + 1,
            "samples_per_chain": records[-1], "ordered_pairs_per_sample": len(CHAINS) * (len(CHAINS) - 1),
            "root": root,
            "axes": {name: jackknife(records, side, (axis,))[0] for axis, name in enumerate("xyz")},
            "omit_original_chain": drops,
            "references": match_references(side, root, drops),
        })
    return {"format": "retained-fk-exterior/1", "factor_per_axis": 4,
            "normalization": "4 times the three aligned axis patch estimates divided by (2 * child_side)^4.5",
            "chain_se": "Delete an original chain and all ordered pairs containing it. Different host sizes use independent deletions.",
            "panels": panels}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=PROBE["SIZES"], default=list(PROBE["SIZES"]))
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--output", type=Path, default=HERE / "exterior-result.json")
    args = parser.parse_args()
    if len(set(args.sides)) != len(args.sides):
        parser.error("provide distinct free-child sides")
    result = summarize(args.data, args.sides)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
