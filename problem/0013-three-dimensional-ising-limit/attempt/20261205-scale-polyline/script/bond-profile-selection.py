# /// script
# dependencies = ["numpy"]
# ///
"""Select global bond profiles on four chains and test them on four held-out chains."""

import argparse
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path

import numpy as np


ROOT = Path(__file__).resolve().parent
SIDES = (8, 16, 32)
TRAIN = (0, 1, 2, 3)
HELD_OUT = (4, 5, 6, 7)
SCHEDULE = ROOT.parent / "output" / "bond-profile-schedule.json"
RESULT = ROOT.parent / "output" / "bond-profile-result.json"
SIGNED_SCHEDULE = ROOT.parent / "output" / "bond-profile-signed-schedule.json"
SIGNED_RESULT = ROOT.parent / "output" / "bond-profile-signed-result.json"
T95_DF3 = 3.182446305
AXES = np.eye(3, dtype=int)
NN_OFFSETS = tuple(map(tuple, AXES))
FACE_OFFSETS = tuple(tuple(offset) for a, b in combinations(AXES, 2) for offset in (a + b, a - b))
PROFILES = {"mixed": (1, 1), "nearest": (1, 0), "half_face": (0, 1)}
SIGNED_PROFILES = {"nearest_minus_quarter_half_face": (1, -0.25),
                   "half_face_minus_quarter_nearest": (-0.25, 1)}
FIT_RULE = {
    "relative_slope_floor": 0.05,
    "absolute_slope_floor": 1e-12,
    "maximum_amplitude_factor": 16,
    "monotonicity_grid_points": 17,
    "minimum_importance_ess_fraction": 0.5,
}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def save_json(path, data):
    path.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")


def read_json(path):
    return json.loads(path.read_text())


def load_chains(fine_side, replicas, coupling):
    side = fine_side // 2
    source = ROOT.parent / "output" / "raw" / "coarse" / "weak" / f"L{fine_side}"
    configs, log_weights, observables, counts, provenance = [], [], [], [], []
    for replica in replicas:
        path = source / f"sample-{replica:02d}.npz"
        with np.load(path, allow_pickle=False) as sample:
            assert int(sample["side"]) == fine_side and float(sample["coupling"]) == coupling
            weight, marks = sample["weight"], sample["mark"]
            assert np.all(np.isfinite(weight) & (weight > 0))
            assert marks.shape == (len(weight), 4) and np.all(np.isfinite(marks))
            left, right = np.triu_indices(4, 1)
            observables.append(np.column_stack((np.mean(marks[:, left] * marks[:, right], axis=1),
                                               np.prod(marks, axis=1))))
            configs.append(np.unpackbits(sample["config"], axis=1, bitorder="little")
                           .reshape(-1, side, side, side))
            log_weights.append(np.log(weight))
            counts.append(len(weight))
            provenance.append({"replica": replica, "seed": int(sample["seed"]),
                               "draws": len(weight), "file_sha256": digest(path)})
    assert len({chain["seed"] for chain in provenance}) == len(provenance)
    return (np.concatenate(configs), np.concatenate(log_weights), np.concatenate(observables),
            np.r_[0, np.cumsum(counts)], provenance)


def bond_energy(config):
    """Use the same oriented periodic bond multiplicities as the frozen replay."""
    volume = int(np.prod(config.shape[1:]))
    nearest, half_face = np.empty(len(config)), np.empty(len(config))
    for start in range(0, len(config), 512):
        block = config[start:start + 512]
        for offsets, output, factor in ((NN_OFFSETS, nearest, 1), (FACE_OFFSETS, half_face, 0.5)):
            total = np.zeros(len(block), dtype=np.int32)
            for offset in offsets:
                different = np.count_nonzero(block ^ np.roll(block, offset, axis=(1, 2, 3)), axis=(1, 2, 3))
                total += volume - 2 * different
            output[start:start + len(block)] = factor * total
    return nearest, half_face


def normalized(log_weight):
    weight = np.exp(log_weight - log_weight.max())
    return weight / weight.sum()


def summarize(log_weight, observables):
    weight = normalized(log_weight)
    c, f = np.sum(weight[:, None] * observables, axis=0)
    return {"C": float(c), "F": float(f), "K": float(3 * c**2 - f),
            "importance_ess": float(1 / np.sum(weight**2))}


def response(log_weight, pair, operator, strength):
    weight = normalized(log_weight + strength * operator)
    c = float(np.sum(weight * pair))
    slope = float(np.sum(weight * (pair - c) * operator))
    return c, slope


def fit_direction(log_weight, observables, operator, mixed_strength, start_c, target_c, slope_floor):
    pair = observables[:, 0]
    change = target_c - start_c
    _, initial_slope = response(log_weight, pair, operator, 0.0)
    if abs(initial_slope) < slope_floor:
        return {"status": "initial response slope below threshold", "initial_slope": initial_slope}
    sign = float(np.sign(change * initial_slope))
    bound = abs(mixed_strength)
    limit = FIT_RULE["maximum_amplitude_factor"] * bound
    while True:
        end_c, _ = response(log_weight, pair, operator, sign * bound)
        if (end_c - target_c) * change >= 0:
            break
        if bound >= limit:
            return {"status": "target outside amplitude bound", "initial_slope": initial_slope}
        bound *= 2

    low, high = 0.0, bound
    for _ in range(44):
        midpoint = (low + high) / 2
        midpoint_c, _ = response(log_weight, pair, operator, sign * midpoint)
        if (midpoint_c - target_c) * change >= 0:
            high = midpoint
        else:
            low = midpoint
    strength = sign * (low + high) / 2
    slope_sign = float(np.sign(initial_slope))
    slope_min = min(slope_sign * response(log_weight, pair, operator, strength * fraction)[1]
                    for fraction in np.linspace(0, 1, FIT_RULE["monotonicity_grid_points"]))
    if slope_min < slope_floor:
        return {"status": "nonmonotone or flat sampled response", "minimum_signed_slope": slope_min}
    estimate = summarize(log_weight + strength * operator, observables)
    if abs(estimate["C"] - target_c) > 1e-12:
        return {"status": "matched pair residual exceeds 1e-12"}
    if estimate["importance_ess"] < FIT_RULE["minimum_importance_ess_fraction"] * len(pair):
        return {"status": "importance ESS below half the draws", **estimate}
    return {"status": "matched", "amplitude": strength, "minimum_signed_slope": slope_min, **estimate}


def fit_stage(config, log_weight, observables, mixed_strength, profiles):
    nearest, half_face = bond_energy(config)
    operator = nearest + half_face
    mixed = summarize(log_weight + mixed_strength * operator, observables)
    start = summarize(log_weight, observables)
    change = mixed["C"] - start["C"]
    entries = {"mixed": {"amplitude": mixed_strength, **mixed}}
    chosen, fallback = "mixed", None
    if abs(change) <= 1e-12 or mixed_strength == 0:
        fallback = "mixed target response within 1e-12 of zero"
    else:
        mixed_slope = change / mixed_strength
        slope_floor = max(FIT_RULE["absolute_slope_floor"], FIT_RULE["relative_slope_floor"] * abs(mixed_slope))
        minimum = min(np.sign(mixed_slope) * response(log_weight, observables[:, 0], operator,
                                                     mixed_strength * point)[1]
                      for point in np.linspace(0, 1, FIT_RULE["monotonicity_grid_points"]))
        entries["mixed"]["minimum_signed_slope"] = float(minimum)
        if minimum < slope_floor:
            fallback = "nonmonotone or flat sampled mixed response"
        else:
            for name, (nn_factor, face_factor) in profiles.items():
                if name != "mixed":
                    alternative = nn_factor * nearest + face_factor * half_face
                    entries[name] = fit_direction(log_weight, observables, alternative, mixed_strength,
                                                  start["C"], mixed["C"], slope_floor)
            if all(entry.get("status") == "matched" for name, entry in entries.items() if name != "mixed"):
                chosen = min(entries, key=lambda name: entries[name]["F"])
            else:
                fallback = "at least one alternative profile did not pass the matching checks"
    amplitude = entries[chosen]["amplitude"]
    strength = [amplitude * factor for factor in profiles[chosen]]
    side = config.shape[1]
    stage = {"side": side, "input_C": start["C"], "mixed_target_C": mixed["C"],
             "chosen_profile": chosen, "strength_nn_half_face": strength, "fallback": fallback,
             "candidate": entries}
    return stage, log_weight + strength[0] * nearest + strength[1] * half_face


def decimate(config):
    return config[:, ::2, ::2, ::2] if config.shape[1] > 2 else config


def fit(signed):
    profiles = PROFILES | SIGNED_PROFILES if signed else PROFILES
    study = {"fit_rule": FIT_RULE, "basis": "N and H, where H is half the oriented face-diagonal sum", "size": {}}
    if signed:
        study.update(exploratory=True, profile_coefficients_nn_half_face=profiles)
    for fine_side in SIDES:
        pilot = ROOT.parent / "output" / "raw" / "lift" / str(fine_side) / "pilot.json"
        pilot_data = read_json(pilot)
        coupling, *mixed = pilot_data["couplings"]
        assert pilot_data["L"] == fine_side and len(mixed) == fine_side.bit_length() - 2
        config, log_weight, observables, _, provenance = load_chains(fine_side, TRAIN, coupling)
        stages = []
        for amplitude in mixed:
            stage, log_weight = fit_stage(config, log_weight, observables, amplitude, profiles)
            stages.append(stage)
            config = decimate(config)
        study["size"][fine_side] = {"fine_coupling": coupling, "pilot_sha256": digest(pilot),
                                    "training_chains": provenance, "stage": stages}
        print(f"L={fine_side} training " + ", ".join(f"{stage['side']}:{stage['chosen_profile']}"
                                                   for stage in stages), flush=True)
    save_json(SIGNED_SCHEDULE if signed else SCHEDULE, study)


def compare(selected, reference, observables, bounds, native_variance, reference_name="all_mixed"):
    draw_count = len(selected)
    columns = ("C", "F", "K")

    def measure(index):
        chosen = summarize(selected[index], observables[index])
        baseline = summarize(reference[index], observables[index])
        delta = {key: chosen[key] - baseline[key] for key in columns}
        delta["K_over_V_native_squared"] = delta["K"] / native_variance**2
        return {"selected": chosen, reference_name: baseline, "delta": delta}

    pooled = measure(slice(None))
    chain = []
    omitted = []
    for position, replica in enumerate(HELD_OUT):
        begin, end = bounds[position:position + 2]
        chain.append({"replica": replica, **measure(slice(begin, end))})
        retained = np.r_[0:begin, end:draw_count]
        omitted.append(measure(retained)["delta"])
    statistics = {}
    for key, value in pooled["delta"].items():
        se = float(np.sqrt((len(omitted) - 1) * np.var([row[key] for row in omitted])))
        statistics[key] = {"paired_jackknife_se": se,
                           "paired_t3_95_interval": [value - T95_DF3 * se, value + T95_DF3 * se]}
    return {"draws": draw_count, "pooled": pooled, "chain": chain, "uncertainty": statistics}


def test(signed):
    schedule = SIGNED_SCHEDULE if signed else SCHEDULE
    study = read_json(schedule)
    result = {"schedule_sha256": digest(schedule), "size": {}}
    if signed:
        original_study = read_json(SCHEDULE)
        result.update(exploratory=True, original_three_schedule_sha256=digest(SCHEDULE))
    for fine_side in SIDES:
        fitted = study["size"][str(fine_side)]
        config, initial, observables, bounds, chains = load_chains(fine_side, HELD_OUT, fitted["fine_coupling"])
        assert {row["seed"] for row in chains}.isdisjoint(row["seed"] for row in fitted["training_chains"])
        selected, reference = initial.copy(), initial.copy()
        if signed:
            original = original_study["size"][str(fine_side)]
            assert all(fitted[key] == original[key] for key in ("fine_coupling", "pilot_sha256", "training_chains"))
            original_weight = initial.copy()
        for stage_index, frozen in enumerate(fitted["stage"]):
            assert config.shape[1] == frozen["side"]
            nearest, half_face = bond_energy(config)
            lambdas = frozen["strength_nn_half_face"]
            selected += lambdas[0] * nearest + lambdas[1] * half_face
            reference += frozen["candidate"]["mixed"]["amplitude"] * (nearest + half_face)
            if signed:
                original_stage = original["stage"][stage_index]
                assert original_stage["side"] == frozen["side"]
                assert original_stage["candidate"]["mixed"]["amplitude"] == frozen["candidate"]["mixed"]["amplitude"]
                nn_strength, face_strength = original_stage["strength_nn_half_face"]
                original_weight += nn_strength * nearest + face_strength * half_face
            config = decimate(config)
        native_path = ROOT.parent / "output" / "raw" / "lift" / str(fine_side) / "validation.json"
        native_variance = read_json(native_path)["native"]["moments"]["V"]["mean"]
        values = compare(selected, reference, observables, bounds, native_variance)
        counts = np.bincount(np.packbits(config.reshape(-1, 8), axis=1, bitorder="little")[:, 0], minlength=256)
        result["size"][fine_side] = {"held_out_chains": chains, "V_native": native_variance,
                                     "native_validation_sha256": digest(native_path),
                                     "terminal_observed_masks": int(np.count_nonzero(counts)),
                                     "minimum_observed_mask_draws": int(counts[counts > 0].min()), **values}
        pooled, uncertainty = values["pooled"], values["uncertainty"]
        key = "K_over_V_native_squared"
        print(f"L={fine_side} ΔK/V_native²={pooled['delta'][key]:+.6g} "
              f"SE={uncertainty[key]['paired_jackknife_se']:.3g} "
              f"ESS={pooled['selected']['importance_ess']:.0f}/{pooled['all_mixed']['importance_ess']:.0f}",
              flush=True)
        if signed:
            against_original = compare(selected, original_weight, observables, bounds, native_variance, "original_three")
            result["size"][fine_side]["against_original_three"] = against_original
            print(f"L={fine_side} vs original three ΔK/V_native²={against_original['pooled']['delta'][key]:+.6g} "
                  f"SE={against_original['uncertainty'][key]['paired_jackknife_se']:.3g}", flush=True)
    save_json(SIGNED_RESULT if signed else RESULT, result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("fit", "test"))
    parser.add_argument("--signed", action="store_true", help="use the fixed exploratory signed extension")
    args = parser.parse_args()
    {"fit": fit, "test": test}[args.action](args.signed)


if __name__ == "__main__":
    main()
