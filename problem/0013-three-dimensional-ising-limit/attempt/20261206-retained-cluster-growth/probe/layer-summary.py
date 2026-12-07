"""Summarize layer and contact geometry using a whole-chain jackknife."""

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
COLLECTOR = runpy.run_path(str(HERE / "layer-probe.py"))
DATA, BINS, SIZES = (COLLECTOR[key] for key in ("DATA", "BINS", "SIZES"))


def load(path):
    layers = defaultdict(lambda: defaultdict(int))
    samples = set()
    with gzip.open(path, "rt", newline="") as source:
        reader = csv.DictReader(source)
        for row in reader:
            sample, width, region = (row.pop(field) for field in ("sample", "width", "region"))
            sample, width = int(sample), int(width)
            samples.add(sample)
            for key, value in row.items():
                number = float(value) if key.startswith("direct_lower") else int(value)
                layers[width, region][key] += number
                layers[width, "whole"][key] += number
    if samples != set(range(len(samples))) or not samples:
        raise ValueError(f"chain sample identifiers invalid in {path}")
    return len(samples), layers


def summarize_chains(chains, estimator):
    def estimate(group):
        merged = defaultdict(int)
        for chain in group:
            for key, value in chain.items():
                merged[key] += value
        return estimator(merged)

    central = estimate(chains)
    count = len(chains)
    leave_one_out = [estimate(chains[:i] + chains[i + 1:]) for i in range(count)]
    estimates = {}
    for key, value in central.items():
        jackknife = [entry[key] for entry in leave_one_out]
        if value is None or any(entry is None for entry in jackknife):
            error = None
        else:
            center = mean(jackknife)
            error = math.sqrt((count - 1) / count * sum((entry - center)**2 for entry in jackknife))
        estimates[key] = {"mean": value, "chain_se": error}
    return estimates


def total(fields, name):
    return sum(fields[f"{name}_{bin}"] for bin in BINS)


def level_metrics(fields, width):
    before = fields["before"]
    gain = fields["actual_gain"]
    after = fields["after"]
    volume = width**3 * fields["parents"]
    lower = total(fields, "direct_lower")
    actual_direct = total(fields, "actual_direct")
    shadow_direct = total(fields, "shadow_direct")
    shadow_gain = fields["shadow_gain"]
    if after != before + gain:
        raise ValueError("square sums do not telescope")
    return {
        "before_per_site": before / volume,
        "after_per_site": after / volume,
        "gain_per_site": gain / volume,
        "native_per_site": fields["native_second"] / volume if fields["native_second"] else None,
        "growth": after / before,
        "growth_from_pre_seam_direct_lower": 1 + lower / before,
        "growth_from_actual_direct": 1 + actual_direct / before,
        "growth_from_independent_bundle_closure": 1 + shadow_gain / before,
        "pre_seam_lower_share_of_actual_gain": lower / gain,
        "actual_direct_share_of_actual_gain": actual_direct / gain,
        "independent_closure_share_of_actual_gain": shadow_gain / gain,
        "independent_direct_share_of_independent_gain": shadow_direct / shadow_gain,
        "independent_direct_over_pre_seam_lower": shadow_direct / lower,
        "actual_direct_over_pre_seam_lower": actual_direct / lower,
        "actual_tail_gain_per_site": (gain - actual_direct) / volume,
        "independent_tail_gain_per_site": (shadow_gain - shadow_direct) / volume,
        "mean_candidate_pairs_per_parent": fields["available"] / fields["parents"],
        "mean_actual_open_bonds_per_parent": fields["open_bonds"] / fields["parents"],
    }


def contact_metrics(fields, bins):
    def band(key):
        return sum(fields[f"{key}_{bin}"] for bin in bins)

    def ratio(numerator, denominator):
        return numerator / denominator if denominator else None

    return {
        "selected_share": ratio(band("selected"), total(fields, "selected")),
        "pre_seam_lower_share": ratio(band("direct_lower"), total(fields, "direct_lower")),
        "actual_direct_share": ratio(band("actual_direct"), total(fields, "actual_direct")),
        "actual_open_by_count": ratio(band("open"), band("selected")),
        "independent_open_by_count": ratio(band("shadow_open"), band("selected")),
        "lower_probability_by_mass_product": ratio(band("direct_lower"), band("potential")),
        "actual_open_by_mass_product": ratio(band("actual_direct"), band("potential")),
        "independent_open_by_mass_product": ratio(band("shadow_direct"), band("potential")),
    }


def boundary_metrics(chains_by_region, width):
    paired = []
    for boundary, interior in zip(chains_by_region["boundary"], chains_by_region["interior"], strict=True):
        paired.append({f"{region}_{key}": value for region, fields in
                       (("boundary", boundary), ("interior", interior)) for key, value in fields.items()})

    def contrast(fields):
        regions = {}
        for region in ("boundary", "interior"):
            prefix = f"{region}_"
            regions[region] = level_metrics(
                {key.removeprefix(prefix): value for key, value in fields.items() if key.startswith(prefix)},
                width,
            )
        boundary, interior = (regions[key] for key in ("boundary", "interior"))
        return {f"interior_minus_boundary_{key}": interior[key] - boundary[key]
                for key in ("growth", "growth_from_pre_seam_direct_lower",
                            "growth_from_independent_bundle_closure")}

    return summarize_chains(paired, contrast)


def geometric_growth(chains, widths):
    records = []
    for chain in chains:
        row = {}
        for width in widths:
            layer = chain[width, "whole"]
            for key in ("before", "actual_gain", "shadow_gain"):
                row[width, key] = layer[key]
            row[width, "direct_lower"] = total(layer, "direct_lower")
            row[width, "actual_direct"] = total(layer, "actual_direct")
        records.append(row)

    def estimate(aggregates):
        return {key: math.exp(mean(math.log1p(aggregates[width, key] / aggregates[width, "before"])
                                   for width in widths))
                for key in ("actual_gain", "shadow_gain", "direct_lower", "actual_direct")}

    return summarize_chains(records, estimate)


def summarize(data, sides, replicas):
    panels = []
    for side in sides:
        per_chain = [load(data / f"free-{side}-{replica}.csv.gz") for replica in replicas]
        samples, chains = zip(*per_chain, strict=True)
        if len(set(samples)) != 1:
            raise ValueError(f"unequal chain lengths for L={side}: {samples}")
        widths = COLLECTOR["widths"](side)
        levels = []
        for width in widths:
            regions = {region: [chain[width, region] for chain in chains]
                       for region in ("whole", "interior", "boundary")
                       if (width, region) in chains[0]}
            level = {
                "width": width,
                "regions": {region: summarize_chains(group, lambda fields: level_metrics(fields, width))
                            for region, group in regions.items()},
                "whole_host_contacts": {
                    name: summarize_chains(regions["whole"], lambda fields: contact_metrics(fields, bins))
                    for name, bins in [(name, (name,)) for name in BINS] + [("4_plus", BINS[2:])]
                },
                "whole_host_growth_by_chain": [level_metrics(chain, width)["growth"]
                                               for chain in regions["whole"]],
            }
            if "interior" in regions:
                level["paired_boundary_contrast"] = boundary_metrics(regions, width)
            levels.append(level)
        panels.append({
            "side": side, "samples": sum(samples),
            "chains": [COLLECTOR["sample_metadata"](side, replica) | {"kept": kept}
                       for replica, kept in zip(replicas, samples, strict=True)],
            "levels": levels,
            "same_host_geometric_growth": geometric_growth(chains, widths),
        })
    return {
        "format": "retained-fk-layer-probe/1",
        "beta": 0.221654626,
        "boundary_condition": "free",
        "leaf_width": 8,
        "retained_fraction": 0.75,
        "chain_se": "Whole-chain delete-one jackknife; all ratios recomputed after deletion.",
        "panels": panels,
    }


def heavy_host_metrics(chains, side, widths):
    records = []
    for chain in chains:
        row = {"samples": len(chain[widths[0]])}
        for width in widths:
            if len(chain[width]) != row["samples"]:
                raise ValueError("unequal heavy-audit samples between layers")
            for key in ("before", "actual_gain", "shadow_gain", "actual_heavy", "shadow_heavy"):
                row[width, key] = sum(sample[key] for sample in chain[width])
        records.append(row)

    def estimate(fields):
        leaf = fields[widths[0], "before"]
        volume = side**3 * fields["samples"]
        metrics = {"leaf_per_site": leaf / volume}
        for arm in ("actual", "shadow"):
            def geometric(key):
                return math.exp(mean(math.log1p(fields[width, key] / fields[width, "before"])
                                     for width in widths))

            key = f"{arm}_heavy"
            terminal = leaf + sum(fields[width, key] for width in widths)
            full_terminal = leaf + sum(fields[width, f"{arm}_gain"] for width in widths)
            metrics |= {
                f"{arm}_heavy_geometric_growth": geometric(key),
                f"{arm}_all_geometric_growth": geometric(f"{arm}_gain"),
                f"{arm}_heavy_terminal_second": terminal / fields["samples"],
                f"{arm}_heavy_terminal_per_site": terminal / volume,
                f"{arm}_all_terminal_per_site": full_terminal / volume,
                f"{arm}_heavy_terminal_per_site_scaled": terminal / (volume * side**1.5),
                f"{arm}_heavy_terminal_effective_growth": (terminal / leaf)**(1 / len(widths)),
            }
        return metrics

    return summarize_chains(records, estimate)


def summarize_omissions(data, panels):
    result = []
    for panel in panels:
        side = panel["side"]
        chains = []
        for metadata in panel["chains"]:
            replica = metadata["replica"]
            by_sample_and_width = defaultdict(lambda: defaultdict(int))
            with gzip.open(data / f"free-{side}-{replica}.csv.gz", "rt", newline="") as source:
                for row in csv.DictReader(source):
                    sample = int(row["sample"])
                    width = int(row["width"])
                    record = by_sample_and_width[sample, width]
                    for key in ("largest_omitted_mass", "largest_omitted_score"):
                        number = int(row[key]) if key == "largest_omitted_mass" else float(row[key])
                        record[key] = max(number, record[key])
                    for key in ("omitted_direct_lower", "retained_direct_lower", "two_edge_upper", "tree_gain"):
                        record[key] += float(row[key])
                    for key in ("before", "actual_gain", "shadow_gain", "actual_heavy", "shadow_heavy"):
                        record[key] += int(row[key])
            by_width = defaultdict(list)
            for (_, width), record in sorted(by_sample_and_width.items()):
                by_width[width].append(record)
            chains.append(by_width)

        levels = []
        widths = COLLECTOR["widths"](side)
        for width in widths:
            records = [chain[width] for chain in chains]
            sums = [{key: sum(row[key] for row in chain) for key in chain[0]} | {"samples": len(chain)}
                    for chain in records]

            def estimate(fields):
                return {
                    "mean_host_max_omitted_mass": fields["largest_omitted_mass"] / fields["samples"],
                    "mean_host_max_omitted_score": fields["largest_omitted_score"] / fields["samples"],
                    "omitted_share_of_candidate_direct_lower": fields["omitted_direct_lower"]
                    / (fields["omitted_direct_lower"] + fields["retained_direct_lower"]),
                    "independent_distance_at_most_two_growth_union_upper": 1
                    + (fields["retained_direct_lower"] + fields["two_edge_upper"]) / fields["before"],
                    "independent_kruskal_tree_growth_lower": 1 + fields["tree_gain"] / fields["before"],
                    "independent_full_graph_growth": 1 + fields["shadow_gain"] / fields["before"],
                    "independent_full_minus_kruskal_gain_per_before":
                    (fields["shadow_gain"] - fields["tree_gain"]) / fields["before"],
                    "actual_heavy_gain_share": fields["actual_heavy"] / fields["actual_gain"],
                    "independent_heavy_gain_share": fields["shadow_heavy"] / fields["shadow_gain"],
                    "actual_heavy_growth": 1 + fields["actual_heavy"] / fields["before"],
                    "independent_heavy_growth": 1 + fields["shadow_heavy"] / fields["before"],
                }

            levels.append({
                "width": width, "samples": sum(map(len, records)),
                "minimum_marked_mass": math.isqrt(width) + 1,
                "observed_max_omitted_mass": max(row["largest_omitted_mass"] for chain in records for row in chain),
                "observed_max_omitted_score": max(row["largest_omitted_score"] for chain in records for row in chain),
                **summarize_chains(sums, estimate),
            })
        result.append({"side": side, "levels": levels,
                       "heavy_endpoint_same_host": heavy_host_metrics(chains, side, widths)})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", type=int, nargs="+", choices=SIZES, default=list(SIZES))
    parser.add_argument("--replicas", type=int, nargs="+", choices=range(4), default=list(range(4)))
    parser.add_argument("--data", type=Path, default=DATA)
    parser.add_argument("--omission-data", type=Path)
    parser.add_argument("--output", type=Path, default=HERE / "layer-result.json")
    args = parser.parse_args()
    if len(set(args.replicas)) < 2 or len(set(args.replicas)) != len(args.replicas):
        parser.error("provide at least two distinct replicas")
    result = summarize(args.data, args.sides, args.replicas)
    if args.omission_data is not None:
        result["omission_prefix"] = summarize_omissions(args.omission_data, result["panels"])
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
