# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Evaluate the monotone two-point envelopes on the frozen three-level validation."""
import json
from pathlib import Path
import runpy
import numpy as np

HERE = Path(__file__).resolve().parent
method = runpy.run_path(str(HERE / "response.py"))


def read_wick(meeting, spin, delta):
    weighted_pairs = meeting["weight"] * np.exp(method["current_log_weight"](meeting, method["BETA"] + delta))
    energy = method["columns"](spin, "s")
    reflected = delta.reshape(3, 2)[:, ::-1].ravel()
    zr = (np.exp(energy @ delta) + np.exp(energy @ reflected)) / 2
    return weighted_pairs.mean(axis=1), zr.mean(axis=1)


def metrics(groups):
    s0, s1 = groups[0].mean(axis=0)
    paired = groups[1].mean(axis=0)
    z = groups[2].mean(axis=0)
    w0, w1, wplus, wminus = 3 * paired / z**2
    native = 64 * s0 / 3
    modified = 64 * s1 / (3 * z[1]**4)
    return {"upper_vs_base_cost_in_native_witness_units": (wplus-w0)/native,
            "modified_vs_lower_cost_in_native_witness_units": (w1-wminus)/native,
            "full_bracket_width_in_native_witness_units": (wplus-wminus)/native,
            "modified_minus_upper_cost_in_native_witness_units": (modified - (wplus-w0))/native,
            "modified_minus_lower_cost_in_native_witness_units": (modified - (w1-wminus))/native,
            "upper_wick_vs_native_wick": wplus/w0,
            "lower_wick_vs_native_wick": wminus/w0}


def main():
    a = np.array(json.loads((HERE / "choice.json").read_text())["all_levels"])
    data, _ = method["read_stage"](HERE / "raw", "holdout", 12)
    phases = np.column_stack((a, -a)).ravel()
    marked = method["summaries"](data, a)[0][:, 2:4]
    pairs, spin = zip(*(read_wick(data[1], data[2], d) for d in
                        (np.zeros(6), phases, np.maximum(phases, 0), np.minimum(phases, 0))))
    groups = [marked, np.column_stack(pairs), np.column_stack(spin)]
    table = method["uncertainty"](groups, metrics, logarithmic=False)
    method["save"](HERE / "envelope.json", {"scope":"Secondary calculation on the frozen validation data.",
                                          "estimates":table})
    for name, stat in table.items():
        print(name, stat["estimate"], stat["ci95"])


if __name__ == "__main__":
    main()
