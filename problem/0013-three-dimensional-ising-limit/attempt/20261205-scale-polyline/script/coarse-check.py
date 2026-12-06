# /// script
# dependencies = ["numpy"]
# ///
"""Check all saved populations against direct reweighting of the initial blocked draws."""

import csv
import importlib.util
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("coarse_replay", HERE / "coarse-replay.py")
REPLAY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REPLAY)

OBSERVABLES = {
    "spin_C": "Cpoint",
    "spin_F_both": "F4point",
    "window_C": "C",
    "window_F": "F4",
    "window_V": "V",
    "window_D": "D",
    "window_D_over_V2": "D_over_V_squared",
    "window_negative_D_over_C2": "minus_D_over_C_squared",
}
LINEAR_OBSERVABLES = ("spin_C", "spin_F_both", "window_C", "window_F", "window_V")


def keys(config):
    return np.ascontiguousarray(config).view(np.dtype((np.void, config.shape[1]))).ravel()


def audit_output(checkpoint, kept, log_scores, samples):
    stored = checkpoint["value"]
    state_keys = keys(checkpoint["config"])
    shift = float(checkpoint["log_weight_shift"])
    max_error = 0.0
    for replica, (config, score, sample) in enumerate(zip(kept, log_scores, samples, strict=True)):
        packed = np.packbits(config, bitorder="little", axis=1)
        passed = keys(packed)
        index = np.searchsorted(state_keys, passed)
        np.testing.assert_array_equal(state_keys[index], passed)
        weight = sample["weight"] * np.exp(score - shift)
        values = REPLAY.weighted_moments(weight, sample["mark"])
        expected = np.column_stack([
            np.bincount(index, weights=row, minlength=len(stored)) for row in values.T
        ])
        np.testing.assert_allclose(stored[:, replica], expected, rtol=2e-12, atol=1e-12)
        max_error = max(max_error, float(np.max(np.abs(stored[:, replica] - expected))))
    return max_error


def stage_audit(directory, trace, samples, spin):
    side0 = trace["fine_side"] // 2
    previous = directory / "initial.npz"
    initial = REPLAY.read_checkpoint(previous)
    paths = sorted(directory.glob("sample-*.npz"))
    initial_hash = REPLAY.digest(previous)
    assert initial["parent_sha256"].tolist() == [REPLAY.digest(path) for path in paths]
    assert initial["seeds"].tolist() == [int(sample["seed"]) for sample in samples]
    log_scores = [np.zeros(len(grid)) for grid in spin]
    initial_error = audit_output(initial, [grid.reshape(len(grid), -1) for grid in spin], log_scores, samples)
    del initial
    stages = [{"sha256": initial_hash, "max_abs_moment_error": initial_error}]
    for stage in trace["stages"]:
        assert REPLAY.RAW / stage["input"] == previous
        before = stage["side_before"]
        after = stage["side_after"]
        stride = side0 // before
        for grid, score in zip(spin, log_scores, strict=True):
            current = grid[:, ::stride, ::stride, ::stride].reshape(len(grid), -1)
            score += stage["lambda"] * REPLAY.twice_tilt_operator(current, before) / 2
        stride = side0 // after
        keep = [grid[:, ::stride, ::stride, ::stride].reshape(len(grid), -1) for grid in spin]
        output = REPLAY.RAW / stage["output"]
        assert REPLAY.digest(previous) == stage["input_sha256"]
        assert REPLAY.digest(output) == stage["output_sha256"]
        checkpoint = REPLAY.read_checkpoint(output)
        assert checkpoint["parent_sha256"] == stage["input_sha256"]
        assert checkpoint["side"] == after
        assert checkpoint["source_lambda"] == stage["lambda"]
        error = audit_output(checkpoint, keep, log_scores, samples)
        stages.append({"sha256": stage["output_sha256"], "max_abs_moment_error": error})
        previous = output
    coverage = trace["coverage"]
    for table in ("table", "tetra_trace", "walsh"):
        if table in coverage:
            assert REPLAY.digest(REPLAY.RAW / coverage[table]) == coverage[f"{table}_sha256"]
    with (REPLAY.RAW / coverage["tetra_trace"]).open() as file:
        tetra = list(csv.DictReader(file, delimiter="\t"))
    bits = np.unpackbits(np.arange(16, dtype=np.uint8)[:, None], axis=1, bitorder="little")[:, :4]
    signs = 2 * bits.astype(int) - 1
    pair = ((signs.sum(axis=1))**2 - 4) / 12
    product = signs.prod(axis=1)
    both = np.array([float(row["both_probability"]) for row in tetra])
    even = np.array([float(row["even_probability"]) for row in tetra])
    pooled = trace["terminal"]["pooled"]
    np.testing.assert_allclose([both @ pair, even @ product, both @ product],
                               [pooled["spin_C"], pooled["spin_F"], pooled["spin_F_both"]], atol=1e-14)
    for mask, numerator in enumerate(REPLAY.COLUMNS[REPLAY.MOMENT_START:REPLAY.SQUARE_START], 1):
        summed = math.fsum(float(row[numerator]) for row in tetra)
        np.testing.assert_allclose(summed, pooled["window_moment_by_mask"][mask], atol=1e-14)
    return stages


def observations(trace):
    pooled = trace["terminal"]["pooled"]
    errors = trace["terminal"]["jackknife_se"]
    return {key: {"mean": pooled[key], "se": errors[key]} for key in OBSERVABLES}


def leave_one_out(trace):
    replica = trace["terminal"]["replica"]
    rows = np.array([[r[key] for key in LINEAR_OBSERVABLES] for r in replica])
    masses = np.array([r["mass"] for r in replica])
    moment = (masses @ rows - masses[:, None] * rows) / (masses.sum() - masses[:, None])
    result = dict(zip(LINEAR_OBSERVABLES, moment.T, strict=True))
    c, f, v = (result[key] for key in ("window_C", "window_F", "window_V"))
    d = f - 3 * c**2
    result.update(window_D=d, window_D_over_V2=d / v**2, window_negative_D_over_C2=-d / c**2)
    return result


def paired_difference(frozen, zero, traces):
    model, baseline = [leave_one_out(trace) for trace in traces]
    return {
        key: {
            "mean": frozen[key]["mean"] - zero[key]["mean"],
            "se": float(np.sqrt((len(model[key]) - 1) * np.var(model[key] - baseline[key]))),
        }
        for key in OBSERVABLES
    }


def independent_difference(coarse, lift_summary):
    lift = {key: lift_summary["moments"][reference] for key, reference in OBSERVABLES.items()}
    result = {}
    for key in OBSERVABLES:
        difference = coarse[key]["mean"] - lift[key]["mean"]
        se = math.hypot(coarse[key]["se"], lift[key]["se"])
        result[key] = {"mean": difference, "se": se, "z": difference / se if se else None}
    return {"lift": lift, "coarse_minus_lift": result}


def l4_control():
    directory = REPLAY.RAW / "sanity" / "L4"
    with (HERE.parent / "output" / "exact-logweight.tsv").open() as file:
        exact = list(csv.DictReader(file, delimiter="\t"))
    assert [int(row["mask"]) for row in exact] == list(range(256))
    bit = np.unpackbits(np.arange(256, dtype=np.uint8)[:, None], axis=1, bitorder="little")
    sign = 2 * bit.astype(int) - 1
    pair = [(a, b) for a in range(8) for b in range(a + 1, 8) if (a ^ b).bit_count() == 2]
    c = np.mean([sign[:, a] * sign[:, b] for a, b in pair], axis=0)
    f = np.mean([np.prod(sign[:, sites], axis=1) for sites in (REPLAY.TETRA, REPLAY.OTHER_TETRA)], axis=0)
    # Every distinct axis pair and face diagonal has coefficient 2 in O on side 2.
    operator = np.sum([2 * sign[:, a] * sign[:, b] for a in range(8) for b in range(a + 1, 8)
                       if (a ^ b).bit_count() in (1, 2)], axis=0)
    np.testing.assert_array_equal(REPLAY.twice_tilt_operator(bit, 2), 2 * operator)
    result = {}
    for model in ("frozen", "zero"):
        trace = json.loads((directory / model / "trace.json").read_text())
        strength = trace["stages"][0]["lambda"]
        score = np.array([float(row["log_weight_J215"]) for row in exact]) + strength * operator
        weight = np.exp(score - score.max())
        probability = weight / weight.sum()
        coarse = observations(trace)
        result[model] = {
            "lambda": strength, "spin_C_exact": float(probability @ c), "spin_F_both_exact": float(probability @ f),
            "spin_C_sampled": coarse["spin_C"], "spin_F_both_sampled": coarse["spin_F_both"],
        }
    return result


def main():
    lift_path = HERE.parent / "output" / "lift-result.json"
    lift = json.loads(lift_path.read_text())
    report = {
        "raw_directory": "raw/coarse", "lift_summary_sha256": REPLAY.digest(lift_path),
        "standard_errors": "Delete-one-replica jackknife; independent coarse minus lifted SE added in quadrature.",
        "importance_ess": "Weight-only ESS over original draws; MCMC dependence is handled by replica errors.",
        "effective_table": "Empirical side-2 pushforward; full-cube and global-spin-flip orbit means before log Walsh coefficients.",
        "L4_exact_control": l4_control(), "L": {},
    }
    for side in (8, 16, 32):
        directory = REPLAY.RAW / "weak" / f"L{side}"
        samples = [REPLAY.read_checkpoint(path) for path in sorted(directory.glob("sample-*.npz"))]
        spin = [
            np.unpackbits(sample["config"], axis=1, bitorder="little").reshape(-1, *([side // 2] * 3))
            for sample in samples
        ]
        traces, result = [], {}
        for model in ("frozen", "zero"):
            path = directory / model / "trace.json"
            trace = json.loads(path.read_text())
            traces.append(trace)
            stage_checks = stage_audit(directory, trace, samples, spin)
            obs = observations(trace)
            reference = "tuned" if model == "frozen" else "weak"
            validation = lift["L"].get(str(side), {}).get("validation", {})
            result[model] = {
                "coarse": obs, "coverage": trace["coverage"],
                "stage_checks": stage_checks,
                "importance_ess_by_stage": [stage["after"]["pooled"]["importance_ess"] for stage in trace["stages"]],
                "minimum_replica_ess": min(r["importance_ess"] for r in trace["terminal"]["replica"]),
            }
            if reference in validation:
                result[model].update(independent_difference(obs, validation[reference]))
            error = max(stage["max_abs_moment_error"] for stage in stage_checks)
            print(f"L={side} {model} stage check: maximum grouped numerator discrepancy {error:.2g}", flush=True)
        result["frozen_minus_zero"] = paired_difference(result["frozen"]["coarse"], result["zero"]["coarse"], traces)
        report["L"][side] = result
    (HERE.parent / "output" / "coarse-result.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
