# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Fit the signed interaction on pilot files, freeze it, then evaluate fresh replicas."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import numpy as np
from scipy.stats import t as student

HERE = Path(__file__).resolve().parent
BETA = 0.221654626
CORE_VOLUME = 64


def save(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def read_stage(raw, stage, count):
    witness_phase = "pilot" if stage == "pilot" else "validation"
    files = [
        sorted((raw / "witness" / witness_phase).glob("replica-*.csv")),
        sorted((raw / "meeting").glob(stage + "-*.csv")),
        sorted((raw / "spin").glob(stage + "-*.csv")),
    ]
    if any(len(group) != count for group in files):
        raise ValueError(f"Expected {count} complete files for each of the three {stage} streams")
    data = [np.stack([np.genfromtxt(p, delimiter=",", names=True) for p in group]) for group in files]
    hashes = {str(p.relative_to(raw)): sha256(p.read_bytes()).hexdigest() for group in files for p in group}
    return data, hashes


def columns(table, prefix):
    return np.stack([table[f"{prefix}{i}"] for i in range(6)], axis=-1)


def current_log_weight(table, coupling):
    # sinh(J) for odd occupancy and cosh(J)-1 = 2 sinh(J/2)^2 for positive even.
    odd = np.log(np.sinh(coupling) / np.sinh(BETA))
    even = 2 * np.log(np.sinh(coupling / 2) / np.sinh(BETA / 2))
    return columns(table, "o") @ odd + columns(table, "e") @ even


def summaries(data, amplitudes):
    witness, meeting, spins = data
    delta = np.column_stack((amplitudes, -np.asarray(amplitudes))).ravel()
    coupling = BETA + delta
    double_log_coupling = coupling**2 / BETA
    arm = witness["weight"]
    marked = np.divide(arm, witness["median"], out=np.zeros_like(arm), where=witness["median"] > 0)
    L4 = np.exp(current_log_weight(witness, coupling))
    witness_rows = (arm, arm * L4, marked, marked * L4)
    L2_log = current_log_weight(meeting, coupling)
    L2 = np.exp(L2_log)
    connected = meeting["weight"] * meeting["meet"]
    pair_double = meeting["weight"] * np.exp(current_log_weight(meeting, double_log_coupling))
    meeting_rows = (connected, connected * L2, connected * L2 * L2_log, pair_double)
    # Inversion maps delta to -delta and leaves the vacuum spin measure unchanged.
    spin = np.cosh(columns(spins, "s") @ delta).mean(axis=1, keepdims=True)
    return [np.column_stack([x.mean(axis=1) for x in group]) for group in (witness_rows, meeting_rows)] + [spin]


def metrics(groups):
    arm, arm_h, marked, marked_h = np.mean(groups[0], axis=0)
    meet, meet_h, meet_h_log, pairs_double = np.mean(groups[1], axis=0)
    z = groups[2].mean()
    witness_ratio = marked_h / marked / z**4
    physical_ratio = meet_h / meet / z**2
    exact = witness_ratio / physical_ratio
    jensen = witness_ratio * z**2 * np.exp(-meet_h_log / meet_h)
    raw_native_witness = CORE_VOLUME * marked / 3
    two_point = raw_native_witness * (marked_h / marked)**2 / (2 * pairs_double * z**4)
    return {
        "partition": z,
        "arrival": arm_h / arm / z**4,
        "reciprocal_return": (marked_h / arm_h) / (marked / arm),
        "modified_witness": witness_ratio,
        "physical_four_point": physical_ratio,
        "transported_witness": exact,
        "jensen_return": jensen,
        "jensen_fraction_of_exact": jensen / exact,
        "two_point_return_over_native_witness": two_point,
        "native_witness_fraction_of_physical": raw_native_witness / (2 * meet),
    }


def uncertainty(groups, eval_fn, logarithmic=True):
    estimate = eval_fn(groups)
    keys = list(estimate)
    variances = []
    for i, g in enumerate(groups):
        dropped = [
            list(eval_fn(groups[:i] + [np.delete(g, j, axis=0)] + groups[i+1:]).values())
            for j in range(len(g))
        ]
        arr = np.array(dropped)
        if logarithmic:
            arr = np.log(arr)
        variances.append((len(g)-1) / len(g) * ((arr - arr.mean(axis=0))**2).sum(axis=0))
    variance = np.sum(variances, axis=0)
    denominator = sum(v**2 / (len(g) - 1) for v, g in zip(variances, groups))
    degrees = np.divide(variance**2, denominator, out=np.full_like(variance, 1e6), where=denominator > 0)
    spread = student.ppf(0.975, degrees) * np.sqrt(variance)
    out = {}
    for k, width, df in zip(keys, spread, degrees):
        v = estimate[k]
        ci = v * np.exp([-width, width]) if logarithmic else np.array([v-width, v+width])
        out[k] = {"estimate": float(v), "ci95": ci.tolist(), "df": float(df)}
    return out


def responses(data, prior, level):
    eps = 1.0e-5
    plus, minus = np.array(prior), np.array(prior)
    plus[level] += eps
    minus[level] -= eps
    paired = [np.stack(x, axis=1) for x in zip(summaries(data, plus), summaries(data, minus))]
    def evaluate(groups):
        hi = metrics([g[:, 0] for g in groups])
        lo = metrics([g[:, 1] for g in groups])
        return {k: (np.log(hi[k]) - np.log(lo[k])) / (2 * eps)
                for k in ("arrival", "reciprocal_return", "physical_four_point", "transported_witness")}
    return uncertainty(paired, evaluate, logarithmic=False)


def fit(data, hashes, plan, protocol_path):
    amps = [0., 0., 0.]
    fits = []
    for level in range(3):
        rows = []
        for base in sorted(plan["candidate_base_amplitudes_ordered"], key=lambda x: (abs(x), x)):
            trial = amps.copy()
            trial[level] = base / (level + 1)
            vals = metrics(summaries(data, trial))
            rows.append({"amplitudes": trial, "metrics": vals})
        winner = max(rows, key=lambda row: row["metrics"]["transported_witness"])
        amps = winner["amplitudes"]
        fits.append({"chosen": amps, "candidates": rows})
    return {"all_levels": amps, "stages": fits, "pilot_sha256": hashes,
            "protocol_sha256": sha256(protocol_path.read_bytes()).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("fit", "confirm"))
    parser.add_argument("--protocol", type=Path, default=HERE / "protocol.json")
    parser.add_argument("--raw", type=Path, default=HERE / "raw")
    parser.add_argument("--choice", type=Path, default=HERE / "choice.json")
    parser.add_argument("--result", type=Path, default=HERE / "result.json")
    args = parser.parse_args()
    plan = json.loads(args.protocol.read_text())
    if args.phase == "fit":
        pilot, hashes = read_stage(args.raw, "pilot", 5)
        chosen = fit(pilot, hashes, plan, args.protocol)
        if args.choice.exists() and json.loads(args.choice.read_text()) != chosen:
            raise ValueError("Existing frozen selection differs from pilot replay")
        if not args.choice.exists():
            save(args.choice, chosen)
        print(chosen["all_levels"])
        return
    chosen = json.loads(args.choice.read_text())
    if chosen["protocol_sha256"] != sha256(args.protocol.read_bytes()).hexdigest():
        raise ValueError("Protocol differs from the one used at freeze")
    data, hashes = read_stage(args.raw, "holdout", 12)
    stages = [stage["chosen"] for stage in chosen["stages"]]
    profiles = {"base": [0., 0., 0.], **{f"stage_{i+1}": a for i, a in enumerate(stages)},
                "reverse": [-v for v in stages[-1]]}
    record = {
        "amplitudes": chosen["all_levels"],
        "profiles": {k: uncertainty(summaries(data, a), metrics) for k, a in profiles.items()},
        "responses_at_entry": [responses(data, [0., 0., 0.] if i == 0 else stages[i-1], i)
                               for i in range(3)],
        "uncertainty": "Delete one complete replica in each independent ensemble. Pointwise Welch–Satterthwaite t intervals on log ratios; slopes on their original scale.",
        "holdout_sha256": hashes,
    }
    save(args.result, record)
    print(json.dumps(record["profiles"]["stage_3"], indent=2))


if __name__ == "__main__":
    main()
