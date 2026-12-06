# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Estimate four-window signals from disjoint, final Markov-chain cohorts."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.stats import t


def read_cohort(directory, setting):
    records = []
    for index in range(setting["chains"]):
        relative_path = setting["filename"].format(chain=index)
        path = directory / relative_path
        with path.open() as stream:
            header = stream.readline().strip().split(",")
            columns = [header.index(s) for s in ("Vfk", "Cfk", "Wfk")]
            data = np.loadtxt(stream, delimiter=",", usecols=columns, ndmin=2)
        if len(data) != setting["sweeps"] or not np.isfinite(data).all():
            raise ValueError(f"Invalid final chain {path}")
        split = len(data) // 2
        records.append({"file": relative_path, "mean": data.mean(axis=0).tolist(),
                        "first_half": data[:split].mean(axis=0).tolist(),
                        "last_half": data[split:].mean(axis=0).tolist()})
    return records


def independent_square(values):
    # Products across independent chains remove the additive bias of squaring a noisy mean.
    n = len(values)
    return (values.sum() ** 2 - values @ values) / (n * (n - 1))


def moments(chains):
    v, c, w = chains.T
    v2 = independent_square(v)
    c2 = independent_square(c)
    numerator = 3 * c2 - w.mean()
    return v.mean(), c.mean(), v2, c2, numerator


def observables(hard, seam, quartic, layered):
    vh, ch, vh2, _, kh = moments(hard)
    vs, cs, vs2, cs2, ks = moments(seam)
    vq, cq, vq2, _, kq = moments(quartic)
    _, cl, _, cl2, kl = moments(layered)
    return {
        "hard_D": kh / vh2,
        "hard_C_over_V": ch / vh,
        "seam_D": ks / vs2,
        "seam_retention": cs / ch,
        "seam_returned_bound": ks / vh2,
        "seam_p_meet": ks / (2 * cs2),
        "hard_minus_returned_bound": (kh - ks) / vh2,
        "fixed_layers_retention": cl / ch,
        "fixed_layers_returned_bound": kl / vh2,
        "fixed_layers_p_meet": kl / (2 * cl2),
        "quartic_D": kq / vq2,
        "quartic_C_over_V": cq / vq,
        "quartic_minus_hard_C_over_V": cq / vq - ch / vh,
        "quartic_minus_hard_D": kq / vq2 - kh / vh2,
    }


def previous_strength(hard, seam, previous):
    hard_c, seam_c, previous_c = (group[:, 1].mean() for group in (hard, seam, previous))
    return {"previous_strength_retention": previous_c / hard_c,
            "retuning_gain_in_retention": (seam_c - previous_c) / hard_c}


def burn_check(hard, seam, longer):
    _, _, vh2, _, _ = moments(hard)
    vs, _, _, _, ks = moments(seam)
    vl, _, _, _, kl = moments(longer)
    return {"long_burn_seam_V": vl, "long_burn_minus_primary_seam_V": vl - vs,
            "long_burn_returned_bound": kl / vh2, "long_burn_minus_primary_bound": (kl - ks) / vh2}


def summarize(cohorts, statistics, scale_count):
    groups = [np.array([r["mean"] for r in cohort]) for cohort in cohorts]
    points = statistics(*groups)
    variance_parts = {name: [] for name in points}
    for group_id, chains in enumerate(groups):
        replications = []
        for j in range(len(chains)):
            resample = list(groups)
            resample[group_id] = np.delete(chains, j, axis=0)
            replications.append(statistics(*resample))
        for name in points:
            samples = np.array([row[name] for row in replications])
            contribution = (len(chains) - 1) / len(chains) * np.sum((samples - samples.mean()) ** 2)
            variance_parts[name].append(contribution)

    results = {}
    for name, point in points.items():
        parts = np.array(variance_parts[name])
        variance = parts.sum()
        denominator = sum(part ** 2 / (len(group) - 1) for part, group in zip(parts, groups))
        dof = variance ** 2 / denominator if denominator else np.inf
        se = np.sqrt(variance)
        half_width = t.ppf(.975, dof) * se
        results[name] = {"estimate": point, "se": se, "df": dof if np.isfinite(dof) else None,
                         "ci95": [point - half_width, point + half_width]}
        if name in ("seam_returned_bound", "fixed_layers_returned_bound", "quartic_D"):
            results[name]["lower_simultaneous_95"] = point - t.ppf(1 - .05 / scale_count, dof) * se
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("raw", type=Path)
    parser.add_argument("--setting", type=Path, default=Path(__file__).with_name("running-setting.json"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    settings = json.loads(args.setting.read_text())
    report = {
        "estimator": "V,C,W are FK-integrated sign-window moments. C^2 and V^2 use products across distinct independent chains.",
        "uncertainty": "Delete one independent chain at a time within each group. Sum group variances, Welch-Satterthwaite t intervals. Bounds are one-sided Bonferroni across radii within each observable separately.",
        "rows": [],
    }
    scales = settings["scales"]
    for case in scales:
        models = ("reference", "seam", "quartic", "layered")
        records = {name: read_cohort(args.raw, case[name]) for name in models}
        estimates = summarize([records[name] for name in models], observables, len(scales))
        if "previous" in case:
            records["previous"] = read_cohort(args.raw, case["previous"])
            estimates.update(summarize([records[name] for name in ("reference", "seam", "previous")],
                                       previous_strength, len(scales)))
        if "long_burn" in case:
            records["long_burn"] = read_cohort(args.raw, case["long_burn"])
            estimates.update(summarize([records[name] for name in ("reference", "seam", "long_burn")],
                                       burn_check, len(scales)))
        report["rows"].append({"R": case["R"], "setting": case, "chain_VCW": records, "results": estimates})
    args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
