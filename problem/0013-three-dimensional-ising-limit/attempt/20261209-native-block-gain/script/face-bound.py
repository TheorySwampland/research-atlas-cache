# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""A reflection-plane certificate from a compressed boundary report.

C(h) uses P g only, not P f.  Exact full-plane pressure is a separate check.
"""

import json
import runpy
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PLANE = runpy.run_path(str(HERE / "plane-check.py"))
FINITE = PLANE["FINITE"]
BETA = FINITE["BETA"]


def face_data(side):
    n = side**2
    states = np.arange(2**n, dtype=np.int64)
    bits = (states[:, None] >> np.arange(n)) & 1
    spins = 2 * bits - 1
    intra_edges = [(i * side + j, i * side + j + 1) for i in range(side) for j in range(side - 1)]
    intra_edges += [
        (i * side + j, (i + 1) * side + j) for i in range(side - 1) for j in range(side)
    ]
    intra = sum(spins[:, i] * spins[:, j] for i, j in intra_edges)
    w0 = np.exp(BETA * intra)
    mag = spins.sum(axis=1)
    same, different = np.exp(BETA), np.exp(-BETA)

    def apply_k(v):
        """K(z,z')=exp(beta z.z'); tensor product over n face sites."""
        values = np.ascontiguousarray(v).copy()
        for bit in range(n):
            tmp = values.reshape(-1, 2, 2**bit)
            lo, hi = tmp[:, 0].copy(), tmp[:, 1].copy()
            tmp[:, 0] = same * lo + different * hi
            tmp[:, 1] = different * lo + same * hi
        return values

    def half_weight(hraw):
        w = w0 * np.exp(hraw * mag)
        we = w.copy()
        for layer in range(1, side // 2):
            w = we * apply_k(w)
        return w

    w = w0.copy()
    moment1 = w * mag
    moment2 = w * mag**2
    for layer in range(1, side // 2):
        a, b, c = (apply_k(x) for x in (w, moment1, moment2))
        w = w0 * a
        moment1 = w0 * (b + mag * a)
        moment2 = w0 * (c + 2 * mag * b + mag**2 * a)
    kw = apply_k(w)
    normalizer = w @ kw
    sigma2 = 2 * (moment2 @ kw + moment1 @ apply_k(moment1)) / normalizer
    variance = sigma2 / side**6
    pi = w * kw / normalizer
    assert np.isclose(pi.sum(), 1, rtol=0, atol=1e-14)
    return mag, apply_k, half_weight, w, kw, normalizer, pi, variance


def report_bound(magnetization, f_by_field, k, w, kw, pi, d_h):
    ids = np.unique(magnetization, return_inverse=True)[1]
    mass = np.bincount(ids, weights=pi)
    estimates = []
    for h, f in f_by_field.items():
        g_report = np.bincount(ids, weights=pi * f) / mass
        g = g_report[ids]
        pg = k(w * g) / kw
        # Certificate input: f, g, P g, pi only.  Do not read P f.
        c_h = 2 * np.dot(pi * f, pg) - np.dot(pi * g, pg)
        eps_h = np.dot(pi, (f - g) ** 2)
        assert c_h > 0
        # An algebraically identical form avoids close subtraction of two large
        # scalar products; this diagnostic measures final-arithmetic sensitivity.
        c_check = np.dot(pi * (2 * f - g), pg)
        assert abs(c_check - c_h) < 1.0e-10
        estimates.append(
            {
                "field": h,
                "C": float(c_h),
                "epsilon": float(eps_h),
                "upper_Z": float(c_h + eps_h),
                "C_alternative_abs_difference": float(abs(c_check - c_h)),
            }
        )
    one, two = estimates
    low = d_h - 4 * np.log(one["upper_Z"]) + np.log(two["C"])
    high = d_h - 4 * np.log(one["C"]) + np.log(two["upper_Z"])
    return {
        "report": "total face magnetization",
        "report_values": len(mass),
        "fields": estimates,
        "S_lower": float(low),
        "S_upper": float(high),
        "S_upper_negative": bool(high < 0),
    }


def run(side):
    mag, k, half_weight, w, kw, normalizer, pi, variance = face_data(side)
    # The exact original parent variance is a certificate input (zero-field
    # second moments). H comes solely from the true isolated child histogram
    # and this variance, without evaluating the original nonzero-field pressure.
    child = side // 2
    child_hist = FINITE["exact_histogram"](child)
    law, x, v = FINITE["normalized_histogram"](child_hist, child)
    rho = variance / v
    e = min(0.4, max(0.0, 0.8 * (1 - 1 / (8 * rho))))
    d_h = float(PLANE["reference"](law, x, rho, e)[3])
    h_sqrt = side**3 * np.sqrt(variance)
    field_w = {h: half_weight(h / h_sqrt) for h in (1, 2)}
    f_by_field = {h: wh / w for h, wh in field_w.items()}
    bounds = report_bound(mag, f_by_field, k, w, kw, pi, d_h)
    # Independent validation only: exact pressure from two half-field weights.
    exact_z = {h: float(wh @ k(wh) / normalizer) for h, wh in field_w.items()}
    exact_d = 4 * np.log(exact_z[1]) - np.log(exact_z[2])
    exact_s = d_h - exact_d
    for bound in bounds["fields"]:
        z = exact_z[bound["field"]]
        assert bound["C"] - 1.0e-12 <= z <= bound["upper_Z"] + 1.0e-12
        bound["validation_exact_Z_minus_C"] = float(z - bound["C"])
    assert bounds["S_lower"] - 1.0e-12 <= exact_s <= bounds["S_upper"] + 1.0e-12
    # Check against the earlier independent full-cube polynomial layer sum.
    exact_hist = FINITE["exact_histogram"](side)
    pl, py, v_check = FINITE["normalized_histogram"](exact_hist, side)
    d_check = FINITE["two_fields"](pl, py)
    assert abs(v_check - variance) < 1.0e-12 and abs(d_check - exact_d) < 1.0e-11
    return {
        "child_side": child,
        "parent_side": side,
        "rho": float(rho),
        "parent_variance": float(variance),
        "D_H": d_h,
        "reports": [bounds],
        "validation_only": {
            "Z_exact": exact_z,
            "D_I_exact": float(exact_d),
            "S_exact": float(exact_s),
            "variance_difference_from_full_cube_sum": float(variance - v_check),
            "D_I_difference_from_full_cube_sum": float(exact_d - d_check),
        },
    }


def main():
    out = {
        "beta": BETA,
        "boundary": "free",
        "arithmetic": "float64 positive tensor-product sums (no interval rounding); validation pressures not used in certificate bounds.",
        "method": "The variance of the real parent is frozen using the zero-field half weights and their first two total-spin moments. H uses the true isolated child's law and this variance. C(h)=2<f,Pg>-<g,Pg> uses only applying P to the projected g. eps=E_pi[(f-g)^2]. Exact Z is computed separately for validation.",
        "rows": [],
    }
    for side in (2, 4):
        row = run(side)
        out["rows"].append(row)
        print(json.dumps(row, indent=2), flush=True)
    (HERE.parent / "output" / "face-bound-result.json").write_text(
        json.dumps(out, indent=2, allow_nan=False) + "\n"
    )


if __name__ == "__main__":
    main()
