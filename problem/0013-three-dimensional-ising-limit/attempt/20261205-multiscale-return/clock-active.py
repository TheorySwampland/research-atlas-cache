# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "scipy"]
# ///
"""Secondary clock analysis restricted to environments with actual marks."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import linprog


def load_chains(read_chain, scratch, stage, records, profile):
    chains = []
    for record in records:
        burn, sweeps = map(int, record["arguments"][3:5])
        path = scratch / f"{stage}-b{burn}-n{sweeps}-c{record['chain']}.bin"
        manifest = json.loads(path.with_suffix(".json").read_text())
        if manifest["arguments"] != record["arguments"] or path.stat().st_size != record["bytes"]:
            raise ValueError(f"Archived data do not match the original chain record {path}")
        chains.append(read_chain(path, sweeps, profile))
    return chains


def fit_one_mark(chains, sites):
    arm_mass = sum(chain.arm_weight.sum() for chain in chains)
    bubble_mass = sum(chain.bubble_weight.sum() for chain in chains)
    arm_loss = sum(chain.arm_weight @ chain.arm_occupation for chain in chains) / (arm_mass * sites)
    bubble_loss = sum(chain.bubble_weight @ chain.bubble_occupation for chain in chains) / (bubble_mass * sites)
    objective = np.maximum(1 - 4 * arm_loss, 0) ** 2 / (1 - bubble_loss)
    uniform = sites / sites.sum()
    target = float(uniform @ arm_loss)
    fit = linprog(-objective, A_eq=np.array([np.ones(len(sites)), arm_loss]), b_eq=[1, target],
                  bounds=[(minimum, 1.0) for minimum in 0.1 * uniform], method="highs")
    if not fit.success:
        raise RuntimeError(f"One-mark shell allocation failed: {fit.message}")
    if abs(fit.x.sum() - 1) > 1e-10 or abs(fit.x @ arm_loss - target) > 1e-10:
        raise RuntimeError("One-mark allocation did not satisfy its training constraints")
    return {"uniform": uniform.tolist(), "selected": fit.x.tolist(),
            "minimum_shell_probability": (0.1 * uniform).tolist(),
            "arm_loss_by_shell": arm_loss.tolist(), "bubble_loss_by_shell": bubble_loss.tolist(),
            "gain_by_shell": objective.tolist(), "target_arm_loss": target,
            "uniform_training_stratified_gain": float(uniform @ objective),
            "selected_training_stratified_gain": float(fit.x @ objective)}


def analyze(summary, chains, fit, gain, jackknife):
    sites = np.array(summary["shell_site_counts"])
    k = len(sites)
    active = ((np.arange(2**k)[:, None] >> np.arange(k)) & 1).astype(bool)
    model_names = ("uniform", summary["selected"], "sequential")
    rates = [np.array(summary["candidates"][name]["lambda"]) for name in model_names]
    probabilities = []
    for rate in rates:
        none = np.exp(-rate * sites)
        probabilities.append(np.prod(np.where(active, -np.expm1(-rate * sites), none), axis=1))
    p_single = [np.array(fit[name]) for name in ("uniform", "selected")]

    def projection(occ, weights):
        output = [np.array([weights.sum()])]
        for rate in rates:
            survive = np.exp(-(occ * rate)) * -np.expm1(-(sites - occ) * rate) / -np.expm1(-sites * rate)
            strata = np.ones((len(occ), len(active)))
            for j in range(k):
                strata[:, active[:, j]] *= survive[:, j, None]
            output.append(weights @ strata)
        one_per_shell = 1 - occ / sites
        output.extend((weights @ np.cumprod(one_per_shell, axis=1), weights @ one_per_shell))
        return np.concatenate(output)

    sums = np.array([[projection(c.arm_occupation, c.arm_weight),
                      projection(c.bubble_occupation, c.bubble_weight)] for c in chains])
    strata_end = 1 + len(model_names) * len(active)

    def estimate(total):
        avg = total / total[:, :1]
        strata = avg[:, 1:strata_end].reshape(2, len(model_names), len(active))
        stages = np.c_[np.ones(2), avg[:, strata_end:strata_end + k]]
        single = avg[:, strata_end + k:]
        out = {}

        def add(name, a, b):
            out[f"{name}/A"] = a
            out[f"{name}/B"] = b
            out[f"{name}/arm_loss"] = 1 - a
            out[f"{name}/pooled_gain"] = gain(a, b)

        for name, prob, a, b in zip(model_names, probabilities, *strata):
            p0 = prob[0]
            denominator = 1 - p0
            add(f"{name}_conditional_active", (prob @ a - p0) / denominator,
                (prob @ b - p0) / denominator)
            out[f"{name}_conditional_active/stratified_gain"] = (
                sum(p * gain(x, y) for p, x, y in zip(prob[1:], a[1:], b[1:]) if p * y > 0)
                / denominator
            )

        for j, (a, b) in enumerate(stages.T):
            add(f"one_in_each_stage_{j}", a, b)
        for j, (a, b) in enumerate(single.T):
            add(f"one_in_shell_{j}", a, b)
        single_gains = np.array([gain(a, b) for a, b in single.T])
        for name, p in zip(("single_uniform", "single_selected"), p_single):
            a, b = single @ p
            add(name, a, b)
            out[f"{name}/stratified_gain"] = p @ single_gains

        def compare(first, second, metrics, ratios):
            for metric in metrics:
                left = out[f"{first}/{metric}"]
                right = out[f"{second}/{metric}"]
                out[f"{first}_vs_{second}/{metric}_difference"] = left - right
                if ratios and metric.endswith("gain"):
                    out[f"{first}_vs_{second}/{metric}_ratio"] = left / right

        metrics = ("A", "B", "arm_loss", "pooled_gain", "stratified_gain")
        for name in model_names[1:]:
            compare(f"{name}_conditional_active", "uniform_conditional_active", metrics, ratios=True)
        compare("single_selected", "single_uniform", metrics, ratios=True)
        for stage in range(1, k + 1):
            compare(f"one_in_each_stage_{stage}", f"one_in_each_stage_{stage - 1}",
                    ("A", "B", "arm_loss", "pooled_gain"), ratios=False)
        return out

    estimates = jackknife(sums, estimate)
    original = summary["validation"]["stratified"]["estimates"]
    for name, prob in zip(model_names, probabilities):
        p0 = prob[0]
        key_map = {"A": "A_recovered", "B": "B_recovered", "stratified_gain": "stratified_gain"}
        for current, previous in key_map.items():
            recovered = p0 + (1 - p0) * estimates[f"{name}_conditional_active"][current]["mean"]
            if abs(recovered - original[name][previous]["mean"]) > 1e-12:
                raise ValueError(f"Failed to recover original {previous} from active strata for {name}")
    for j in range(k):
        for slot, previous in (("A", "a"), ("B", "b")):
            direct_loss = 1 - estimates[f"one_in_shell_{j}"][slot]["mean"]
            moment_loss = summary["validation"]["estimates"][f"slope_{j}"][previous]["mean"] / sites[j]
            if abs(direct_loss - moment_loss) > 1e-12:
                raise ValueError(f"One-mark loss disagrees with occupancy identity in shell {j}")
    return estimates


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--summary", type=Path, default=Path(__file__).with_name("clock-summary.json"))
    parser.add_argument("--chains", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("clock-active.json"))
    args = parser.parse_args()
    functions = runpy.run_path(str(Path(__file__).with_name("clock-study.py")))
    raw_summary = args.summary.read_bytes()
    summary = json.loads(raw_summary)
    profile = np.array(summary["fixed_F_profile"])
    pilot = load_chains(functions["read_chain"], args.chains, "pilot", summary["pilot_chains"], profile)
    fit = fit_one_mark(pilot, np.array(summary["shell_site_counts"]))
    validation = load_chains(functions["read_chain"], args.chains, "validation",
                             summary["validation_chains"], profile)
    estimates = analyze(summary, validation, fit, functions["gain"], functions["jackknife"])
    result = {"source_summary": str(args.summary), "source_sha256": sha256(raw_summary).hexdigest(),
              "R": summary["R"], "L": summary["L"], "shell_site_counts": summary["shell_site_counts"],
              "analysis_timing": "Secondary checks chosen after inspecting the original clock trials.",
              "uncertainty": "Paired delete-one-validation-chain t intervals conditional on the fixed F profile and pilot fit.",
              "one_mark_pilot_fit": fit, "estimates": estimates}
    functions["write_json"](args.output, result)


if __name__ == "__main__":
    main()
