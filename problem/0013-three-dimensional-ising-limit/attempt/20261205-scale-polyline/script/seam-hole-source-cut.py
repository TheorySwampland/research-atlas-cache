"""Read the physical source-hole diagnostic with independent FK parent chains."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
from io import StringIO
import json
from math import fsum, sqrt
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
STEM = "seam-hole-source-cut"
REPLICAS = 12
CROSS_REPLICAS = 24
BURN = 1024
DRAWS = 4096
THIN = 3
MASKS = ("physical", "mirror_union", "folded_root")
KERNEL_COUNTS = ("physical_hit", "projection_hit", "folded_hit", "four_connected", "root_removed", "root_portless")
KERNEL_AVERAGES = ("average_root_removed", "average_root_portless")
PORT_COUNTS = (
    "left_connected", "right_connected", "both_connected", "half_connected", "join_once", "join_multiple",
    "odd_retained", "odd_retained_join", "single_odd_sector", "single_odd_connected", "single_odd_join",
    "odd_retained_single", "direct_half", "direct_join_once", "direct_join_multiple", "even_port_present",
)
DEEP_LABELS = ("first_left", "first_right", "second_left", "second_right")


def run(job):
    binary, side, strength, replica, mode = job
    seed = int.from_bytes(sha256(f"{STEM}:{side}:{replica}".encode()).digest()[:8], "big")
    command = [binary, *map(str, (side, seed, BURN, DRAWS, THIN, strength))]
    if mode:
        command.append(mode)
    text = subprocess.run(command, check=True, capture_output=True, text=True).stdout
    raw, = csv.DictReader(StringIO(text), delimiter="\t")
    float_columns = (*KERNEL_AVERAGES, "parent_window_variance")
    row = {key: (float(value) if key in float_columns else int(value)) for key, value in raw.items()}
    if row["draws"] != DRAWS or row["side"] != side or row["seed"] != seed:
        raise ValueError("native parent-pair records were incomplete")
    for mask in MASKS:
        if not 0 <= row[f"{mask}_both"] <= row[f"{mask}_endpoints"] <= row["pair"]:
            raise ValueError("inconsistent endpoint removal counts")
        if not 0 <= row[f"{mask}_cut"] <= row["pair"] - row[f"{mask}_endpoints"]:
            raise ValueError("a cut counted a removed endpoint")
    if not row["physical_size"] <= row["mirror_union_size"] <= row["folded_root_size"]:
        raise ValueError("nested masks reported inconsistent sizes")
    if mode and not (row["root_removed"] + row["root_portless"] <= row["projection_hit"]
                     and row["physical_hit"] <= min(row["four_connected"], row["projection_hit"])
                     and row["projection_hit"] <= row["folded_hit"] <= row["pair"]):
        raise ValueError("source kernel counts violate their containment checks")
    if mode == "--port-join":
        half = row["port_half_connected"]
        if half != row["port_left_connected"] + row["port_right_connected"] - row["port_both_connected"]:
            raise ValueError("left and right events did not reconstruct the half-connected class")
        if half + row["port_join_once"] + row["port_join_multiple"] != row["four_connected"]:
            raise ValueError("port classes did not reconstruct physical four-source connectivity")
        if sum(row[f"port_{name}"] for name in ("direct_half", "direct_join_once", "direct_join_multiple")) != row["physical_hit"]:
            raise ValueError("port classes did not reconstruct direct source overlap")
    if mode == "--cross-pair":
        half = row["cross_port_half_connected"]
        if half != row["cross_port_left_connected"] + row["cross_port_right_connected"] - row["cross_port_both_connected"]:
            raise ValueError("cross half-connected class did not reconstruct its two sides")
        if half + row["cross_port_join_once"] + row["cross_port_join_multiple"] != row["cross_four_connected"]:
            raise ValueError("cross port classes did not reconstruct physical four-source connectivity")
        if not row["cross_physical_hit"] <= row["cross_four_connected"] <= row["cross_weight"]:
            raise ValueError("cross source counts violate containment")
    return {**row, "seam_strength": strength}


def sum_column(rows, column):
    return sum(row[column] for row in rows)


def estimate(rows):
    draws = sum_column(rows, "draws")
    window = rows[0]["window_size"]
    weight = sum_column(rows, "pair")
    result = {
        "first_mirror_correlation": sum_column(rows, "first") / (draws * window),
        "second_mirror_correlation": sum_column(rows, "second") / (draws * window),
        "mean_pair_parent_weight": weight / draws,
    }
    if not weight:
        return result
    for mask in MASKS:
        removed = sum_column(rows, f"{mask}_endpoints")
        cut = sum_column(rows, f"{mask}_cut")
        result.update({
            f"{mask}_surviving_cut_probability": cut / weight,
            f"{mask}_any_endpoint_removed_probability": removed / weight,
            f"{mask}_both_endpoints_removed_probability": sum_column(rows, f"{mask}_both") / weight,
            f"{mask}_mean_vertices": sum_column(rows, f"{mask}_size") / weight,
        })
        if removed < weight:
            result[f"{mask}_cut_given_surviving"] = cut / (weight - removed)
    for left, right in zip(MASKS, MASKS[1:]):
        result[f"{right}_minus_{left}_cut"] = (
            result[f"{right}_surviving_cut_probability"] - result[f"{left}_surviving_cut_probability"])
    result["twice_physical_minus_mirror_union_cut"] = (
        2 * result["physical_surviving_cut_probability"] - result["mirror_union_surviving_cut_probability"])
    if "four_connected" in rows[0]:
        probabilities = {key: sum_column(rows, key) / weight for key in (*KERNEL_COUNTS, *KERNEL_AVERAGES)}
        result.update(probabilities)
        result.update({
            "root_kernel": probabilities["root_removed"] + probabilities["root_portless"],
            "average_root_kernel": probabilities["average_root_removed"] + probabilities["average_root_portless"],
            "four_connected_minus_physical_hit": probabilities["four_connected"] - probabilities["physical_hit"],
            "folded_hit_minus_four_connected": probabilities["folded_hit"] - probabilities["four_connected"],
        })
    if "port_left_connected" in rows[0]:
        totals = {name: sum_column(rows, f"port_{name}") for name in PORT_COUNTS}
        result.update({f"port_{name}": value / weight for name, value in totals.items()})
        full = sum_column(rows, "four_connected")
        seam = totals["join_once"] + totals["join_multiple"]
        if full:
            for name in ("half_connected", "join_once", "join_multiple", "odd_retained", "single_odd_connected"):
                result[f"port_{name}_among_four_connected"] = totals[name] / full
        if seam:
            for name in ("join_once", "join_multiple", "odd_retained_join", "single_odd_join"):
                result[f"port_{name}_among_seam_connections"] = totals[name] / seam
        if totals["single_odd_connected"]:
            result["port_odd_retained_among_single_odd_connections"] = (
                totals["odd_retained_single"] / totals["single_odd_connected"])
        for name, direct in (("half_connected", "direct_half"), ("join_once", "direct_join_once"),
                             ("join_multiple", "direct_join_multiple")):
            if totals[name]:
                result[f"port_direct_overlap_among_{name}"] = totals[direct] / totals[name]
    if "cross_weight" in rows[0]:
        cross_weight = sum_column(rows, "cross_weight")
        connected = sum_column(rows, "cross_four_connected")
        straight_connected = sum_column(rows, "four_connected")
        result.update({
            "cross_to_straight_weight_ratio": cross_weight / weight,
            "cross_pair_mass": cross_weight / (draws * window * window),
            "straight_pair_mass": weight / (draws * window * window),
            "cross_connected_mass": connected / (draws * window * window),
            "straight_connected_mass": straight_connected / (draws * window * window),
            "cross_four_connected_in_straight_units": connected / weight,
            "cross_minus_straight_four_connected_in_straight_units": (connected - straight_connected) / weight,
        })
        if cross_weight:
            port = {name: sum_column(rows, f"cross_port_{name}") for name in PORT_COUNTS}
            result.update({f"cross_port_{name}": value / cross_weight for name, value in port.items()})
            result.update({
                "cross_physical_hit": sum_column(rows, "cross_physical_hit") / cross_weight,
                "cross_four_connected": connected / cross_weight,
                "cross_join_needed": (port["join_once"] + port["join_multiple"]) / cross_weight,
            })
            for label in DEEP_LABELS:
                result[f"cross_mean_deep_odd_{label}"] = sum_column(rows, f"cross_deep_odd_sum_{label}") / cross_weight
                result[f"cross_deep_one_{label}"] = sum_column(rows, f"cross_deep_one_{label}") / cross_weight
            for label in ("left", "right", "both"):
                result[f"cross_deep_one_{label}"] = sum_column(rows, f"cross_deep_one_{label}") / cross_weight
            if connected:
                result["cross_deep_one_both_among_connected"] = sum_column(rows, "cross_deep_one_both_connected") / connected
                result["cross_global_single_odd_among_connected"] = port["single_odd_connected"] / connected
    return result


def kish(rows, weight):
    square = sum_column(rows, f"{weight}_square")
    return sum_column(rows, weight)**2 / square if square else None


def jackknife(rows, estimator):
    values = estimator(rows)
    omitted = [estimator(rows[:i] + rows[i + 1:]) for i in range(len(rows))]
    summary = {}
    for key, value in values.items():
        error = None
        if all(key in other for other in omitted):
            samples = [other[key] for other in omitted]
            mean = fsum(samples) / len(samples)
            error = sqrt((len(samples) - 1) / len(samples) * fsum((v - mean)**2 for v in samples))
        summary[key] = {"value": value, "jackknife_se": error}
    return summary


def report(rows):
    result = {
        "side": rows[0]["side"], "seam_strength": rows[0]["seam_strength"],
        "window_size": rows[0]["window_size"], "parent_pairs": sum_column(rows, "draws"),
        "positive_weight_parent_pairs": sum_column(rows, "positive_pairs"),
        "parent_weight_sums": {key: sum_column(rows, key) for key in ("first", "second", "pair")},
        "parent_weight_kish_ess": {key: kish(rows, key) for key in ("first", "second", "pair")},
        "estimate": jackknife(rows, estimate),
    }
    if "observed_port_left_connected" in rows[0]:
        result["port_observations"] = {name: sum_column(rows, f"observed_port_{name}") for name in PORT_COUNTS}
    if "cross_weight" in rows[0]:
        result["cross_positive_weight_parent_pairs"] = sum_column(rows, "cross_positive_pairs")
        result["cross_weight_kish_ess"] = kish(rows, "cross_weight")
        result["cross_port_observations"] = {name: sum_column(rows, f"observed_cross_port_{name}") for name in PORT_COUNTS}
    return result


def contrast_estimate(pairs):
    original, tuned = zip(*pairs)
    draws, window = sum_column(original, "draws"), original[0]["window_size"]
    variance = sum_column(original, "parent_window_variance") / (draws * window**2)
    comparison = {"original_four_window_variance": variance}
    values = {}
    for label, rows in (("original", original), ("tuned", tuned)):
        weight = sum_column(rows, "pair")
        direct = sum_column(rows, "physical_hit")
        certificate = 2 * direct / (draws * window**2)
        values[label] = {
            "direct_overlap": direct / weight,
            "projected_overlap": sum_column(rows, "projection_hit") / weight,
            "four_connected": sum_column(rows, "four_connected") / weight,
            "qu_qv": weight / (draws * window**2),
            "certificate_unit_windows": certificate,
            "certificate_original_variance_units": certificate / variance**2,
        }
    for field, before in values["original"].items():
        after = values["tuned"][field]
        comparison.update({f"original_{field}": before, f"tuned_{field}": after,
                           f"difference_{field}": after - before})
        if before:
            comparison[f"ratio_{field}"] = after / before
    return comparison


def write_strength_contrast(rows):
    reference = "seam-port-join-cross.tsv"
    with (OUTPUT / reference).open(newline="") as stream:
        raw = csv.DictReader(stream, delimiter="\t")
        keys = ("side", "seed", "window_size", "draws", "pair", "pair_square", "physical_hit", "projection_hit",
                "four_connected", "seam_strength")
        tuned_rows = [{key: float(row[key]) if key == "seam_strength" else int(row[key]) for key in keys} for row in raw]
    match = {row["seed"]: row for row in tuned_rows}
    pairs = [(row, match[row["seed"]]) for row in rows]
    for original, adjusted in pairs:
        if any(original[key] != adjusted[key] for key in ("side", "draws", "window_size")):
            raise ValueError("strength contrast mismatched its paired parent or window")
    output = OUTPUT / "seam-port-strength-contrast"
    with output.with_suffix(".tsv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    result = {"tuned_reference": reference, "original_strength": .221654626,
              "variance_normalization": "Original parent variance of the sum of four unit-mass windows divided by sqrt(2).",
              "parent_pairs_per_replica": DRAWS, "replicas": CROSS_REPLICAS, "results": []}
    for side in sorted({row["side"] for row in rows}):
        subset = [p for p in pairs if p[0]["side"] == side]
        original, tuned = zip(*subset)
        result["results"].append({"side": side, "tuned_strength": tuned[0]["seam_strength"],
                                  "parent_pairs": sum_column(original, "draws"),
                                  "original_pair_weight_kish_ess": kish(original, "pair"),
                                  "tuned_pair_weight_kish_ess": kish(tuned, "pair"),
                                  "estimate": jackknife(subset, contrast_estimate)})
    output.with_suffix(".json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--kernel", action="store_true")
    modes.add_argument("--port-join", action="store_true")
    modes.add_argument("--cross-pair", action="store_true")
    modes.add_argument("--strength-contrast", action="store_true")
    args = parser.parse_args()
    mode = ("--strength-contrast" if args.strength_contrast else "--cross-pair" if args.cross_pair else
            "--port-join" if args.port_join else "--kernel" if args.kernel else "")
    replicas = CROSS_REPLICAS if args.cross_pair or args.strength_contrast else REPLICAS
    reference_name = "seam-hole-cross-budget-refined.json"
    reference = json.loads((OUTPUT / reference_name).read_text())
    with TemporaryDirectory() as temp:
        binary = str(Path(temp) / STEM)
        subprocess.run(["clang++", "-std=c++17", "-O3", "-Wno-return-type",
                        str(HERE / f"{STEM}.cpp"), "-o", binary], check=True)
        jobs = [(binary, row["side"], .221654626 if args.strength_contrast else row["seam_strength"], j, mode)
                for row in reference["results"]
                for j in range(replicas)]
        with ThreadPoolExecutor(max_workers=8) as pool:
            rows = list(pool.map(run, jobs))
    if args.strength_contrast:
        write_strength_contrast(rows)
        return
    stem = "seam-port-join-cross" if args.cross_pair else (
        "seam-port-join-probe" if args.port_join else ("seam-hole-source-kernel" if args.kernel else STEM))
    if mode:
        previous_stem = "seam-hole-source-kernel" if args.port_join or args.cross_pair else STEM
        with (OUTPUT / f"{previous_stem}.tsv").open(newline="") as stream:
            previous = {int(row["seed"]): row for row in csv.DictReader(stream, delimiter="\t")}
        for row in rows:
            if args.cross_pair and row["seed"] not in previous:
                continue
            old = previous[row["seed"]]
            if {key: str(row[key]) for key in old} != old:
                raise ValueError("source-kernel replay changed a field of the reference draw")
    with (OUTPUT / f"{stem}.tsv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    result = {
        "reference_strengths": reference_name, "beta": .221654626, "replicas": replicas,
        "burn_sweeps_per_chain": BURN, "thinning_sweeps_per_chain": THIN,
        "parent_pairs_per_replica": DRAWS,
        "source_support_law": "Uniform sourced affine parity in the first FK graph. Independently retain each open even edge with probability tanh(J/2).",
        "parent_weights": "First and second parent weights N1, N2 count mirror-connected marks in W1 and W2. Pair weight N1*N2, with all second marks read.",
        "results": [report([row for row in rows if row["side"] == ref["side"]]) for ref in reference["results"]],
    }
    if mode:
        result.update({"reference_parent_and_first_source_run": f"{STEM}.json",
                       "second_source": "A uniform mirror-connected W2 mark and a sourced affine current in its FK graph, using a separate stream.",
                       "root_average": "In the full first folded root, use the original W1 weights to average removed and surviving portless roots."})
    if args.port_join:
        result.update({"reference_source_pair_run": "seam-hole-source-kernel.json",
                       "port_classes": "Half already connected; neither half connected but one opposite block touches both odd blocks; other connections by multiple seam excursions.",
                       "odd_only": "Remove a face edge iff positive but even in both currents. Keep interiors unchanged."})
    if args.cross_pair:
        result.update({"cross_parent_weight": "Count common eligible (i,j) with i~j* in parent 1 and j~i* in parent 2. Draw one uniformly eligible pair.",
                       "cross_currents": "Independent sourced affine currents for i to j* and j to i* given the chosen pair and their FK parents.",
                       "cross_deep_ports": "Count odd seam endpoints connected to each deep endpoint in its own single-current physical half.",
                       "cross_original_straight_replicas": REPLICAS})
    (OUTPUT / f"{stem}.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
