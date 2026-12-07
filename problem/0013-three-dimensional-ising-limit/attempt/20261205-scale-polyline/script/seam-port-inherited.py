"""Summarize the fixed-dose child and fixed-budget parent torus panel."""

import argparse
import csv
import json
import math
import statistics
from collections import defaultdict
from pathlib import Path


ARMS = ("native", "parent", "inherited")
TARGET = 0.275
SOURCE_FIELDS = ("qu", "qv", "products", "square", "direct", "full", "eligible")


def average(values):
    return statistics.mean(values)


def read_panel(path):
    groups = defaultdict(lambda: defaultdict(list))
    with path.open() as source:
        for row in csv.DictReader(source, delimiter="\t"):
            arm = row.pop("arm")
            numeric = {key: float(value) for key, value in row.items()}
            groups[int(numeric["report"])][arm].append(numeric)
    if sorted(groups) != list(range(len(groups))):
        raise ValueError(f"missing report index in {path}")
    return [groups[i] for i in sorted(groups)]


def source(rows, kind, denominator, mass, variance):
    work = {field: sum(row[f"{kind}_{field}"] for row in rows) for field in SOURCE_FIELDS}
    p_direct = work["direct"] / work["products"] if work["products"] else None
    p_full = work["full"] / work["products"] if work["products"] else None
    ess = work["products"] ** 2 / work["square"] if work["square"] else 0
    normalization = mass**2 if kind == "window" else mass
    return {
        "qu": work["qu"] / denominator / normalization,
        "qv": work["qv"] / denominator / normalization,
        "quqv": work["products"] / denominator / normalization**2,
        "eligible_pairs": work["eligible"],
        "pair_weight_kish": ess,
        "p_direct": p_direct,
        "p_full": p_full,
        "direct_raw": 2 * work["direct"] / denominator / normalization**2,
        "full_raw": 2 * work["full"] / denominator / normalization**2,
        "direct_over_v2": 2 * work["direct"] / denominator / normalization**2 / variance**2,
        "full_over_v2": 2 * work["full"] / denominator / normalization**2 / variance**2,
    }


def measure(groups, arm, mode, clean):
    rows = [row for report in groups for row in report[arm]]
    if not rows:
        return {}
    all_draws = sum(row["draws"] for row in rows)
    if mode == "fixed":
        rows = [row for row in rows if row["eligible"]]
    scale, variance, mass = clean
    cross = sum(row["b_sum"] for row in rows) / all_draws / mass**2
    window = source(rows, "window", all_draws, mass, variance)
    mirror = source(rows, "mirror", all_draws, mass, variance)
    fk_cumulant = sum(row["fk_cumulant_sum"] for row in rows) / all_draws / mass**4 / variance**2
    return {
        "budget": cross / scale,
        "cross_raw": cross,
        "fk_cumulant_over_v2": fk_cumulant,
        "fk_minus_current_over_v2": fk_cumulant - window["full_over_v2"],
        "draws": all_draws,
        **{f"window_{key}": value for key, value in window.items()},
        **{f"mirror_{key}": value for key, value in mirror.items()},
    }


def difference(a, b):
    fields = ("budget", "window_direct_over_v2", "window_full_over_v2", "fk_cumulant_over_v2",
              "window_direct_raw", "window_full_raw", "window_p_direct", "window_p_full",
              "mirror_direct_raw", "mirror_full_raw", "mirror_p_direct", "mirror_p_full")
    return {key: (a[key] - b[key] if a[key] is not None and b[key] is not None else None)
            for key in fields if key in a and key in b}


def levels(groups, clean):
    matched = [report for report in groups if report["inherited"][0]["eligible"]]
    model = {arm: measure(groups, arm, "endpoint", clean) for arm in ARMS}
    model["inherited_fixed"] = measure(groups, "inherited", "fixed", clean)
    model["inherited_fixed_minus_parent"] = difference(model["inherited_fixed"], model["parent"])
    model["inherited_endpoint_minus_parent"] = difference(model["inherited"], model["parent"])
    for arm in ARMS:
        model[f"{arm}_attainable_reports"] = measure(matched, arm, "endpoint", clean)
    model["inherited_matched_minus_parent"] = difference(
        model["inherited_attainable_reports"], model["parent_attainable_reports"])
    model["inherited_endpoint_over_native"] = {
        key: model["inherited"][key] / model["native"][key]
        for key in ("window_direct_raw", "window_full_raw", "mirror_direct_raw", "mirror_full_raw")
        if model["native"][key] > 0
    }
    return model


def jackknife(values):
    if len(values) < 2 or any(value is None for value in values):
        return None
    center = average(values)
    return math.sqrt((len(values) - 1) / len(values) * sum((value - center) ** 2 for value in values))


def summarize(path, reports, blocks, log):
    groups = read_panel(path)
    if len(groups) != reports or any(set(report) != set(ARMS) or
            any(len(rows) != blocks for rows in report.values()) for report in groups):
        raise ValueError(f"incomplete panel in {path}")
    first = groups[0]["native"][0]
    mass = int(first["window_mass"])
    clean = first["clean_cross"] / mass**2, first["clean_variance"] / mass**2, mass
    fits = levels(groups, clean)
    leave_one = [levels(groups[:index] + groups[index + 1:], clean) for index in range(len(groups))]
    reference = []
    lines = log.read_text().splitlines()
    for line in lines:
        columns = line.split("\t")
        if columns[0] == "reference":
            _, _, _, cross, variance = columns
            reference.append((float(cross) / 1024 / mass**2, float(variance) / 1024 / mass**2))
    if len(reference) != 16:
        raise ValueError(f"incomplete independent clean normalization in {log}")
    leave_reference = []
    for index in range(len(reference)):
        kept = reference[:index] + reference[index + 1:]
        leave_reference.append(levels(groups, (*map(average, zip(*kept)), mass)))

    result = {}
    for panel, values in fits.items():
        result[panel] = {}
        for key, value in values.items():
            sampling_se = jackknife([trial[panel].get(key) for trial in leave_one])
            reference_se = jackknife([trial[panel].get(key) for trial in leave_reference])
            se = math.hypot(sampling_se, reference_se) if sampling_se is not None and reference_se is not None else None
            result[panel][key] = {"estimate": value, "se": se}

    def batch_se(values):
        return statistics.stdev(values) / math.sqrt(blocks) if blocks > 1 else None

    branch = []
    for index, report in enumerate(groups):
        first = report["inherited"][0]
        cap_b, cap_se = first["cap_b"], first["cap_se"]
        sample = measure([report], "inherited", "endpoint", clean)
        control = measure([report], "parent", "endpoint", clean)
        branch.append({
            "report": index, "eligible": bool(first["eligible"]), "seam": first["seam"],
            "holdout_b": sample["budget"], "parent_holdout_b": control["budget"],
            "holdout_b_batch_se": batch_se(
                row["b_sum"] / row["draws"] / mass**2 / clean[0] for row in report["inherited"]),
            "holdout_direct_raw_batch_se": batch_se(
                2 * row["window_direct"] / row["draws"] / mass**4 for row in report["inherited"]),
            "holdout_full_raw_batch_se": batch_se(
                2 * row["window_full"] / row["draws"] / mass**4 for row in report["inherited"]),
            "cap_b": cap_b, "cap_b_batch_se": cap_se, "fit_b": first["fit_b"],
            "cap_separated_upper": cap_b + 2 * cap_se < TARGET,
            "cap_separated_lower": cap_b - 2 * cap_se > TARGET,
            "fold_horizon": int(first["cftp"]),
            "removed_half": int(first["removed"]), "lost_u": int(first["lost_u"]), "lost_v": int(first["lost_v"]),
            **{f"{kind}_{key}": sample[f"{kind}_{key}"] for kind in ("window", "mirror") for key in
               ("eligible_pairs", "pair_weight_kish", "p_direct", "p_full", "direct_raw", "full_raw")},
        })
    controls = {arm: {"seam": first_arm["seam"], "fit_b": first_arm["fit_b"], "cap_b": first_arm["cap_b"]}
                for arm in ("native", "parent") for first_arm in [groups[0][arm][0]]}
    if not any(line.startswith("real ") for line in lines):
        raise ValueError(f"missing completed runtime in {log}")
    return {
        "side": int(first["side"]), "reports": reports, "blocks": blocks,
        "sweeps_per_chain_arm_report": int(first["draws"]) * blocks,
        "clean": {
            "cross_S": clean[0], "half_sum_variance_V": clean[1], "window_mass": mass,
            "cross_se": statistics.stdev(v[0] for v in reference) / math.sqrt(len(reference)),
            "variance_se": statistics.stdev(v[1] for v in reference) / math.sqrt(len(reference)),
        },
        "runtime": [line for line in lines if line.startswith(("real ", "user ", "sys "))],
        "controls": controls,
        "eligible_reports": sum(item["eligible"] for item in branch),
        "endpoint_clear_below_target": sum(item["cap_separated_upper"] for item in branch),
        "endpoint_clear_above_target": sum(item["cap_separated_lower"] for item in branch),
        "levels": result, "branch": branch,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("panels", nargs="+", type=Path)
    parser.add_argument("--log-directory", required=True, type=Path)
    parser.add_argument("--reports", type=int, default=24)
    parser.add_argument("--blocks", type=int, default=8)
    args = parser.parse_args()
    results = [summarize(p, args.reports, args.blocks, args.log_directory / p.with_suffix(".log").name)
               for p in args.panels]
    args.output.write_text(json.dumps({"target_b_over_S": TARGET, "panel": results}, indent=2) + "\n")


if __name__ == "__main__":
    main()
