# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Fixed-sum odd-octant integration on the centered reverse seam."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess

import numpy as np

from block_reference import exact_reference


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "seam-counterterm"
BASE = runpy.run_path(str(HERE / "centered-seam.py"))
CXX_SOURCE = HERE / "seam-counterterm.cpp"
ANCESTRAL_SOURCE = HERE / "centered-seam.cpp"
FORMAT = "seam-counterterm/1"
REPLICAS = 8
CHUNK = 512
TEMPERATURES = (.25, .5, 1.)


def _write_json(path, data):
    pending = path.with_suffix(".pending")
    pending.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")
    pending.replace(path)


def _compile():
    binary = RAW / "seam-counterterm"
    if not binary.exists() or binary.stat().st_mtime < max(CXX_SOURCE.stat().st_mtime, ANCESTRAL_SOURCE.stat().st_mtime):
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        str(CXX_SOURCE), "-o", str(pending)], check=True)
        pending.replace(binary)
    return binary


def _run(binary, table, potential, prefix, replica, chunk, kept):
    label = f"{FORMAT}:{prefix}:{replica}:{chunk}:{kept}"
    seed = int.from_bytes(sha256(label.encode()).digest()[:8], "big")
    path = RAW / f"{prefix}-{replica:02d}-{chunk:02d}-{kept}.bin"
    if not path.exists():
        pending = path.with_suffix(".pending")
        subprocess.run([str(binary), str(table), str(potential), str(seed), str(kept), str(pending)], check=True)
        pending.replace(path)
    values = np.fromfile(path, dtype="=f8")
    if len(values) != 10*kept or not np.isfinite(values).all():
        raise ValueError(f"invalid integrated sample rows in {path}")
    return values.reshape(kept, 10)


def _draw(binary, workers, side, beta, levels, draws):
    data = {"L": side, "beta": beta, "levels": levels}
    key = sha256(json.dumps(data, sort_keys=True).encode() + CXX_SOURCE.read_bytes() + ANCESTRAL_SOURCE.read_bytes()).hexdigest()[:12]
    prefix = f"L{side}-{key}"
    table = RAW / f"{prefix}.table"
    if not table.exists():
        BASE["make_table"](table, side, beta, levels)
    potential = RAW / f"{prefix}-radial.txt"
    potential.write_text("\n".join(" ".join(str(row[key]) for key in ("d", "a", "u")) for row in levels) + "\n")
    _write_json(RAW / f"{prefix}-inputs.json", data)

    def draw_replica(replica):
        return np.concatenate([
            _run(binary, table, potential, prefix, replica, chunk, min(CHUNK, draws - start))
            for chunk, start in enumerate(range(0, draws, CHUNK))
        ])

    rows = np.stack(list(workers.map(draw_replica, range(REPLICAS))))
    return prefix, rows


def _endpoint(paired):
    c, f, logw = paired.reshape(-1, 3).T
    weights = np.exp(logw - np.max(logw))
    weights /= weights.sum()
    wc, wf = weights @ c, weights @ f
    k = 3 * wc**2 - wf
    k0 = 3 * c.mean()**2 - f.mean()
    return np.array([wc, wf, k, k - k0])


def _gate(logw):
    weight = np.exp(logw - np.max(logw))
    weight /= weight.sum()
    fraction = weight.max()
    ess = 1 / np.square(weight).sum()
    replica_ess = weight.sum(axis=1)**2 / np.square(weight).sum(axis=1)
    passed = ess >= max(BASE["ESS_MINIMUM"], BASE["ESS_FRACTION"] * weight.size) and fraction <= BASE["MAXIMUM_WEIGHT"]
    return {"ess": float(ess), "ess_fraction": float(ess / weight.size),
            "largest_weight_fraction": float(fraction), "smallest_replica_ess": float(replica_ess.min()),
            "largest_replica_weight_fraction": float(weight.sum(axis=1).max()), "overlap_pass": bool(passed)}


def _measure(rows, log_weight, unit):
    result = _gate(log_weight)
    result["log_weight"] = {"mean": float(log_weight.mean()), "sd": float(log_weight.std()),
                            "min": float(log_weight.min()), "max": float(log_weight.max())}
    if result["overlap_pass"]:
        paired = np.stack((rows[:, :, 0], rows[:, :, 1], log_weight), axis=2)
        value, error = BASE["_jackknife"](paired, _endpoint)
        value[-1] /= unit
        error[-1] /= unit
        result["estimate"] = BASE["_as_estimates"](("C", "F", "K", "paired_change_K_over_native_V_squared"), value, error)
    return result


def _checks(rows):
    l = rows[:, :, 3:6]
    exact_cancel = np.exp(np.subtract(l, l))
    zero_weight = float(np.max(np.abs(exact_cancel - 1)))
    if zero_weight != 0 or np.any(l < -1e-8):
        raise ArithmeticError("fixed-sum free-energy normalization or cancellation failed")
    return {"max_abs_exp_L_minus_L_error": zero_weight,
            "max_abs_L_at_zero": float(np.max(np.abs(rows[:, :, 7]))),
            "max_abs_L_second_finite_difference_error": float(np.max(np.abs(rows[:, :, 8]))),
            "max_abs_bottom_log_coefficient_error_vs_256_masks": float(np.max(rows[:, :, 9]))}


def _baseline(raw):
    c, f, variance, r2 = raw.reshape(-1, 4).mean(axis=0)
    return np.array([c, f, 3*c**2 - f, variance, r2])


def _diagnose(binary, workers, pilot, draws):
    side, beta = pilot["L"], pilot["beta"]
    levels = next(row["levels"] for row in pilot["design"] if row["u"] == .15)
    prefix, rows = _draw(binary, workers, side, beta, levels, draws)
    native = pilot["native_validation"]["V"]
    unit = native["estimate"]**2
    stats, spreads = BASE["_jackknife"](rows[:, :, [0, 1, 2, 6]], _baseline)
    h = exact_reference(side, levels)
    root_second = h["levels"][-1]["second_moment_scaled"] * (levels[-1]["d"] / side**3)**2
    truth = np.asarray([h["w2"], h["F"], h["K"], root_second])
    if np.any(np.abs(stats[[0, 1, 2, 4]] - truth) > 6 * spreads[[0, 1, 2, 4]]):
        raise ArithmeticError(f"L{side} samples fail exact H spot check")
    result = {"L": side, "beta": beta, "levels": levels, "replicas": REPLICAS, "draws_per_replica": draws,
              "raw_prefix": prefix, "native_V": native, "exact_H_K_over_native_V_squared": h["K"] / unit,
              "exact_H": dict(zip(("C", "F", "K", "root_mean_square"), truth.tolist())),
              "sampled_H": BASE["_as_estimates"](("C", "F", "K", "L_second", "root_mean_square"), stats, spreads),
              "check": _checks(rows), "response": []}
    for i, t in enumerate(TEMPERATURES):
        l = rows[:, :, 3+i]
        quadratic = (t*t / 2) * rows[:, :, 2]
        result["response"].append({"t": t, "centered_residual": _measure(rows, l, unit),
                                   "with_quadratic_counterterm": _measure(rows, l - quadratic, unit)})
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, nargs="+", choices=(8, 16), default=(8, 16))
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    parser.add_argument("--draws", type=int, default=1024, help="independent draws per replica")
    parser.add_argument("--output", type=Path, default=HERE.parent / "output" / "seam-counterterm-result.json")
    args = parser.parse_args()
    if args.draws < CHUNK or args.draws % CHUNK:
        parser.error("draws must be a positive multiple of 512 to reuse complete cached chunks")
    RAW.mkdir(parents=True, exist_ok=True)
    binary = _compile()
    pilot = {row["L"]: row for row in json.loads((HERE.parent / "output" / "block-reference.json").read_text())["size"]}
    report = json.loads(args.output.read_text()) if args.output.exists() else {
        "format": FORMAT,
        "integration": "independent H ancestral even-spin and top-sum draws; normalized positive field-dependent polynomials compute every odd fixed-sum partition exactly up to floating arithmetic",
        "centered_residual": "conditional log weight L(t,G) for H exp(t O), using both periodic seam faces along each axis",
        "quadratic_counterterm": "conditional log weight L(t,G) - t² L″(0,G)/2, with exact odd-spin covariance at fixed top sums",
        "full_counterterm_control": "conditional weight exp(L-L) is one; its marked even-window moments agree with H by construction",
        "units": "fixed native held-out window variance squared; delete-one-replica errors conditional on this unit",
        "importance_gate": {"ess_minimum": BASE["ESS_MINIMUM"], "ess_fraction_minimum": BASE["ESS_FRACTION"],
                            "maximum_largest_weight_fraction": BASE["MAXIMUM_WEIGHT"]},
        "size": [],
    }
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        levels = next(row["levels"] for row in pilot[8]["design"] if row["u"] == .15)[:2]
        _, control = _draw(binary, workers, 4, pilot[8]["beta"], levels, 16)
        report["L4_control"] = _checks(control)
        for side in sorted(set(args.side)):
            result = _diagnose(binary, workers, pilot[side], args.draws)
            report["size"] = sorted([row for row in report["size"] if row["L"] != side] + [result],
                                    key=lambda row: row["L"])
            _write_json(args.output, report)
            print(f"L{side}: odd fixed-sum integration complete for {REPLICAS * args.draws} draws", flush=True)


if __name__ == "__main__":
    main()
