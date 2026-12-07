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
BURN = 1024
DRAWS = 4096
THIN = 3
MASKS = ("physical", "mirror_union", "folded_root")
KERNEL_COUNTS = ("physical_hit", "projection_hit", "folded_hit", "four_connected", "root_removed", "root_portless")
KERNEL_AVERAGES = ("average_root_removed", "average_root_portless")


def run(job):
    binary, side, strength, replica, kernel = job
    seed = int.from_bytes(sha256(f"{STEM}:{side}:{replica}".encode()).digest()[:8], "big")
    command = [binary, *map(str, (side, seed, BURN, DRAWS, THIN, strength))]
    if kernel:
        command.append("--kernel")
    text = subprocess.run(command, check=True, capture_output=True, text=True).stdout
    raw, = csv.DictReader(StringIO(text), delimiter="\t")
    row = {key: (float(value) if key in KERNEL_AVERAGES else int(value)) for key, value in raw.items()}
    if row["draws"] != DRAWS or row["side"] != side or row["seed"] != seed:
        raise ValueError("native parent-pair records were incomplete")
    for mask in MASKS:
        if not 0 <= row[f"{mask}_both"] <= row[f"{mask}_endpoints"] <= row["pair"]:
            raise ValueError("inconsistent endpoint removal counts")
        if not 0 <= row[f"{mask}_cut"] <= row["pair"] - row[f"{mask}_endpoints"]:
            raise ValueError("a cut counted a removed endpoint")
    if not row["physical_size"] <= row["mirror_union_size"] <= row["folded_root_size"]:
        raise ValueError("nested masks reported inconsistent sizes")
    if kernel and not (row["root_removed"] + row["root_portless"] <= row["projection_hit"]
                       and row["physical_hit"] <= min(row["four_connected"], row["projection_hit"])
                       and row["projection_hit"] <= row["folded_hit"] <= row["pair"]):
        raise ValueError("source kernel counts violate their containment checks")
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
    return result


def kish(rows, weight):
    square = sum_column(rows, f"{weight}_square")
    return sum_column(rows, weight)**2 / square if square else None


def report(rows):
    values = estimate(rows)
    omitted = [estimate(rows[:i] + rows[i + 1:]) for i in range(len(rows))]
    summary = {}
    for key, value in values.items():
        error = None
        if all(key in other for other in omitted):
            samples = [other[key] for other in omitted]
            mean = fsum(samples) / len(samples)
            error = sqrt((len(samples) - 1) / len(samples) * fsum((v - mean)**2 for v in samples))
        summary[key] = {"value": value, "jackknife_se": error}
    return {
        "side": rows[0]["side"], "seam_strength": rows[0]["seam_strength"],
        "window_size": rows[0]["window_size"], "parent_pairs": sum_column(rows, "draws"),
        "positive_weight_parent_pairs": sum_column(rows, "positive_pairs"),
        "parent_weight_sums": {key: sum_column(rows, key) for key in ("first", "second", "pair")},
        "parent_weight_kish_ess": {key: kish(rows, key) for key in ("first", "second", "pair")},
        "estimate": summary,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--kernel", action="store_true")
    kernel = parser.parse_args().kernel
    reference_name = "seam-hole-cross-budget-refined.json"
    reference = json.loads((OUTPUT / reference_name).read_text())
    with TemporaryDirectory() as temp:
        binary = str(Path(temp) / STEM)
        subprocess.run(["clang++", "-std=c++17", "-O3", "-Wno-return-type",
                        str(HERE / f"{STEM}.cpp"), "-o", binary], check=True)
        jobs = [(binary, row["side"], row["seam_strength"], j, kernel) for row in reference["results"]
                for j in range(REPLICAS)]
        with ThreadPoolExecutor(max_workers=8) as pool:
            rows = list(pool.map(run, jobs))
    stem = "seam-hole-source-kernel" if kernel else STEM
    if kernel:
        with (OUTPUT / f"{STEM}.tsv").open(newline="") as stream:
            previous = {int(row["seed"]): row for row in csv.DictReader(stream, delimiter="\t")}
        for row in rows:
            old = previous[row["seed"]]
            if {key: str(row[key]) for key in old} != old:
                raise ValueError("source-kernel replay changed a field of the reference draw")
    with (OUTPUT / f"{stem}.tsv").open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    result = {
        "reference_strengths": reference_name, "beta": .221654626, "replicas": REPLICAS,
        "burn_sweeps_per_chain": BURN, "thinning_sweeps_per_chain": THIN,
        "parent_pairs_per_replica": DRAWS,
        "source_support_law": "Uniform sourced affine parity in the first FK graph. Independently retain each open even edge with probability tanh(J/2).",
        "parent_weights": "First and second parent weights N1, N2 count mirror-connected marks in W1 and W2. Pair weight N1*N2, with all second marks read.",
        "results": [report([row for row in rows if row["side"] == ref["side"]]) for ref in reference["results"]],
    }
    if kernel:
        result.update({"reference_parent_and_first_source_run": f"{STEM}.json",
                       "second_source": "A uniform mirror-connected W2 mark and a sourced affine current in its FK graph, using a separate stream.",
                       "root_average": "In the full first folded root, use the original W1 weights to average removed and surviving portless roots."})
    (OUTPUT / f"{stem}.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
