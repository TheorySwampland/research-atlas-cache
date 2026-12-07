import argparse
import csv
import math
from collections import defaultdict


PAIRINGS = (
    ("Y01", "Y23", "Y01_Y23"),
    ("Y02", "Y13", "Y02_Y13"),
    ("Y03", "Y12", "Y03_Y12"),
)
KERNELS = (
    "direct", "one", "two", "parallel", "block_one", "block_two", "trace",
    "full_certified", "full_lower", "full_upper",
)


def total(groups):
    return {key: math.fsum(group[key] for group in groups) for key in groups[0]}


def estimate(sums):
    n = sums["sweeps"]
    variance = sums["V"] / n
    four = sums["four"] / n
    covariance = math.fsum(
        sums[product] / n - (sums[left] / n) * (sums[right] / n)
        for left, right, product in PAIRINGS
    )
    kurtosis = 2 * four - covariance
    result = {
        "d": kurtosis / variance**2,
        "e": four / variance**2,
        "d_over_e": kurtosis / four,
        "split": sums["split"] / sums["four"],
        "exact_weight": sums["exact_weight"] / sums["split"],
    }
    for key in ("distance1", "distance2", "distance3", "distance4p"):
        result[key] = sums[key] / sums["split"]
    for key in KERNELS:
        result[f"{key}_contact"] = sums[key] / sums["split"]
        result[f"{key}_over_k"] = 3 * sums[key] / n / kurtosis
    for key, reference in (("two", "one"), ("block_two", "block_one"), ("full_lower", "two")):
        result[f"{key}_gain_over_k"] = 3 * (sums[key] - sums[reference]) / n / kurtosis
    result["full_bracket_width_over_k"] = 3 * (sums["full_upper"] - sums["full_lower"]) / n / kurtosis
    if "inverse_two" in sums:
        for kernel in ("two", "certified", "lower", "upper"):
            result[f"inverse_{kernel}_over_k"] = 3 * sums[f"inverse_{kernel}"] / n / kurtosis
        result["inverse_full_gain_over_k"] = 3 * (sums["inverse_lower"] - sums["full_lower"]) / n / kurtosis
        result["inverse_full_bracket_width_over_k"] = (
            3 * (sums["inverse_upper"] - sums["inverse_lower"]) / n / kurtosis
        )
        result["internal_fraction"] = 1 - result["inverse_lower_over_k"]
        result["exact_inverse_weight"] = sums["reweighted_exact"] / sums["weight"]
        result["mean_attachment_product"] = sums["attachment_product"] / sums["split"]
        result["mean_inverse_attachment"] = sums["weight"] / sums["split"]
        for key in ("on_path0", "on_path1", "on_path2"):
            result[key] = sums[key] / sums["split"]
        result["nominal_inverse_ess_fraction"] = (
            sums["weight"]**2 / (sums["weight_squared"] * sums["splits"])
        )
    return result


def jackknife(sums, groups):
    deleted = [
        estimate({key: sums[key] - group[key] for key in sums}) for group in groups
    ]
    n = len(deleted)
    errors = {}
    for key in deleted[0]:
        mean = math.fsum(row[key] for row in deleted) / n
        errors[key] = math.sqrt((n - 1) / n * math.fsum((row[key] - mean) ** 2 for row in deleted))
    return errors


def report(side, rows):
    groups = defaultdict(list)
    for row in rows:
        groups[(int(row["seed"]), int(row["chain"]))].append(
            {key: float(value) for key, value in row.items() if key not in {"L", "seed", "chain", "block"}}
        )
    blocks = [block for chain in groups.values() for block in chain]
    chains = [total(chain) for chain in groups.values()]
    if len(chains) < 2 or len({chain["sweeps"] for chain in chains}) != 1:
        raise ValueError("the delete-one-chain jackknife requires equally long independent chains")
    if len({block["sweeps"] for block in blocks}) != 1:
        raise ValueError("the delete-one-block jackknife requires equally long blocks")
    sums = total(chains)
    if not math.isclose(sums["split"], math.fsum(sums[key] for key in
                        ("distance1", "distance2", "distance3", "distance4p"))):
        raise ValueError("distance weights do not add up")
    if not (0 < sums["split"] <= sums["four"] and sums["full_lower"] <= sums["full_upper"]
            and sums["full_certified"] >= sums["block_two"]):
        raise ValueError("inconsistent contact and quotient sums")
    if "inverse_two" in sums:
        if not math.isclose(sums["split"], math.fsum(sums[key] for key in
                            ("on_path0", "on_path1", "on_path2"))):
            raise ValueError("path-contact weights do not add up")
        if not (sums["inverse_lower"] <= sums["inverse_upper"]
                and sums["inverse_certified"] >= sums["inverse_two"]
                and sums["inverse_two"] >= sums["two"]):
            raise ValueError("inconsistent inverse-attachment estimates")

    result = estimate(sums)
    chain_error = jackknife(sums, chains)
    block_error = jackknife(sums, blocks)
    print(
        f"L={side} chains={len(chains)} blocks={len(blocks)} sweeps={sums['sweeps']:.0f}"
        f" S>0={sums['checked']:.0f} split_draws={sums['splits']:.0f} exact_draws={sums['exact']:.0f}"
        f" V={sums['V']/sums['sweeps']/((side//4)**6):.8g}"
    )
    for key, value in result.items():
        print(f"{key:26} {value:.8g}  chain_se={chain_error[key]:.4g}  block_se={block_error[key]:.4g}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", nargs="+")
    paths = parser.parse_args().csv
    by_side = defaultdict(list)
    for path in paths:
        with open(path, newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                by_side[int(row["L"])].append(row)
    for side, rows in sorted(by_side.items()):
        report(side, rows)


if __name__ == "__main__":
    main()
