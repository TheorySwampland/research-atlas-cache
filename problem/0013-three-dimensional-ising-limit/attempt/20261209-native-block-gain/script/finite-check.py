# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Joint jackknife of the two signed costs; independent small-cube transfer sum."""

import json
import runpy
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OLD = HERE.parent.parent / "20261205-scale-polyline"
BLOCK = runpy.run_path(str(OLD / "script" / "block_reference.py"))
logsum = BLOCK["_logsum"]
convolve = BLOCK["_log_convolve"]
fit_quadratic = BLOCK["_fit_quadratic"]
tilt = BLOCK["_tilt"]
BETA = 0.221654626
KEYS = (
    "rho",
    "epsilon",
    "D_native",
    "D_uniform",
    "D_split",
    "split_minus_uniform",
    "uniform_minus_native",
    "S_total",
    "child_d",
    "linear_extra",
    "split_over_half_linear_extra",
    "uniform_over_half_linear_extra",
    "S_over_half_linear_extra",
    "native_minus_split_F1",
    "native_minus_split_F2",
)
COST_KEYS = ("split_minus_uniform", "uniform_minus_native", "S_total")
FIELD_KEYS = ("native_minus_split_F1", "native_minus_split_F2")


def fourfold(log_weights):
    pair = convolve(log_weights, log_weights)
    return convolve(pair, pair)


def normalized_histogram(counts, side):
    support = np.flatnonzero(counts)
    indices = np.arange(support[0], support[-1] + 1)
    prob = counts[indices] / counts.sum()
    x = 2 * indices / side**3 - 1
    variance = prob @ x**2
    with np.errstate(divide="ignore"):
        return np.log(prob), x / np.sqrt(variance), variance


def pressures(log_law, x):
    normalizer = logsum(log_law)
    return np.array([logsum(log_law + h * x) - normalizer for h in (1, 2)])


def two_fields(log_law, x):
    first, second = pressures(log_law, x)
    return 4 * first - second


def compare(child_counts, parent_counts, side):
    law, x, v = normalized_histogram(child_counts, side)
    parent, y, vp = normalized_histogram(parent_counts, 2 * side)
    rho = vp / v
    eps = min(0.4, max(0.0, 0.8 * (1 - 1 / (8 * rho))))
    weak = fourfold(law)
    reference_fields = []
    for e in (0.0, eps):
        strong = fourfold(law + e / (1 + e) * x * x) if e else weak
        prior = convolve(strong, weak)
        step = (x[1] - x[0]) / (8 * np.sqrt(rho))
        z = step * (np.arange(len(prior)) - (len(prior) - 1) / 2)
        coeff = fit_quadratic(prior, z * z, 0.0)
        fitted, _ = tilt(prior, z * z, coeff, 0.0)
        assert abs(np.exp(fitted) @ z**2 - 1) < 1.0e-10
        reference_fields.append(pressures(fitted, z))
    uniform, split = reference_fields
    native = pressures(parent, y)
    du, dh, di = (4 * first - second for first, second in (uniform, split, native))
    a, b = dh - du, du - di
    delta_one, delta_two = native - split
    assert abs(a + b - (delta_two - 4 * delta_one)) < 1.0e-12
    d = 3 - np.exp(law) @ x**4
    linear_extra = 8 * rho**2 * (6 * eps**2 + eps**4) * d
    return np.array(
        [
            rho,
            eps,
            di,
            du,
            dh,
            a,
            b,
            a + b,
            d,
            linear_extra,
            2 * a / linear_extra,
            2 * b / linear_extra,
            2 * (a + b) / linear_extra,
            delta_one,
            delta_two,
        ]
    )


def covariance(rows):
    return (len(rows) - 1) * np.cov(rows, rowvar=False, bias=True)


def summarize(child, parent, side):
    c, p = child.sum(axis=0), parent.sum(axis=0)
    val = compare(c, p, side)
    joint = np.array([compare(c - ci, p - pi, side) for ci, pi in zip(child, parent)])
    # Since the runs at different sizes are independent, delete one chain
    # in the child or parent stratum separately; retain all within-size covariance.
    j_child = np.array([compare(c - ci, p, side) for ci in child])
    j_parent = np.array([compare(c, p - pi, side) for pi in parent])
    cov_joint = covariance(joint)
    cov_independent = covariance(j_child) + covariance(j_parent)
    indices = [KEYS.index(k) for k in COST_KEYS]
    field_indices = [KEYS.index(k) for k in FIELD_KEYS]
    return {
        "child_side": side,
        "chain_count": len(child),
        "samples_per_chain_child": [int(x / 2) for x in child.sum(axis=1)],
        "samples_per_chain_parent": [int(x / 2) for x in parent.sum(axis=1)],
        "metrics": {
            key: {"value": float(v), "paired_se": float(sj), "stratified_se": float(si)}
            for key, v, sj, si in zip(
                KEYS, val, np.sqrt(np.diag(cov_joint)), np.sqrt(np.diag(cov_independent))
            )
        },
        "cost_covariance_order": COST_KEYS,
        "cost_covariance_paired": cov_joint[np.ix_(indices, indices)].tolist(),
        "cost_covariance_stratified": cov_independent[np.ix_(indices, indices)].tolist(),
        "field_covariance_order": FIELD_KEYS,
        "field_covariance_stratified": cov_independent[
            np.ix_(field_indices, field_indices)
        ].tolist(),
    }


def load_counts(side):
    rows = []
    for chain in range(8):
        file = (
            OLD
            / "output"
            / "raw"
            / "wick-path"
            / "free"
            / f"L{side}"
            / f"wick-path-replica-{chain:02d}.npz"
        )
        with np.load(file, allow_pickle=False) as data:
            block = data["block"]
            meta = json.loads(data["metadata"].item())
            assert meta["J"] == BETA and meta["L"] == side and meta["replica"] == chain
            assert len(block) == meta["kept"] and block.shape[1:] == (side // 2,) * 3
            total = block.sum(axis=(1, 2, 3), dtype=np.int64)
        counts = np.bincount((side**3 + total) // 2, minlength=side**3 + 1)
        rows.append(counts + counts[::-1])
    return np.asarray(rows)


def exact_histogram(side):
    """Free nearest-neighbor cube; transfer through 2D spin layers.

    Positive polynomial coefficients in z count the total number of + spins.
    The between-layer matrix factors into side**2 binary 2x2 matrices;
    apply each bit's 2x2 map, so the 4^3 sum never stores a 65536-square matrix.
    All configurations are included (no MC and no truncation), in float64.
    """
    n = side**2
    states = np.arange(2**n, dtype=np.int64)
    bits = ((states[:, None] >> np.arange(n)) & 1).astype(np.int64)
    spins = 2 * bits - 1
    positive = bits.sum(axis=1)
    edges = [(i * side + j, i * side + j + 1) for i in range(side) for j in range(side - 1)]
    edges += [(i * side + j, (i + 1) * side + j) for i in range(side - 1) for j in range(side)]
    intra = sum((spins[:, i] * spins[:, j] for i, j in edges), start=np.zeros(len(states)))
    weight = np.exp(BETA * intra)
    mass = np.zeros((len(states), n + 1))
    mass[states, positive] = weight
    same, different = np.exp(BETA), np.exp(-BETA)
    groups = [np.flatnonzero(positive == m) for m in range(n + 1)]
    for level in range(1, side):
        for bit in range(n):
            # For this bit, combine previous spins 0 and 1 into the next spin.
            tensor = mass.reshape(-1, 2, 2**bit, mass.shape[1])
            lo = tensor[:, 0].copy()
            hi = tensor[:, 1].copy()
            tensor[:, 0] = same * lo + different * hi
            tensor[:, 1] = different * lo + same * hi
        new = np.zeros((len(states), (level + 1) * n + 1))
        for m, rows in enumerate(groups):
            new[rows, m : m + mass.shape[1]] = mass[rows] * weight[rows, None]
        mass = new
    hist = mass.sum(axis=0)
    # Flip symmetry is exact except for summation rounding.
    assert np.max(np.abs(hist - hist[::-1])) <= 1.0e-12 * hist.max()
    hist = (hist + hist[::-1]) / 2
    return hist / hist.sum()


def brute_two_cube():
    states = np.arange(256, dtype=np.int64)
    spins = 2 * ((states[:, None] >> np.arange(8)) & 1) - 1
    edges = [(i, i ^ (1 << k)) for i in range(8) for k in range(3) if i < (i ^ (1 << k))]
    energy = sum(spins[:, i] * spins[:, j] for i, j in edges)
    hist = np.bincount((8 + spins.sum(axis=1)) // 2, weights=np.exp(BETA * energy), minlength=9)
    return hist / hist.sum()


def main():
    counts = {s: load_counts(s) for s in (8, 16, 32)}
    out = {
        "beta": BETA,
        "boundary": "free",
        "fields": [1, 2],
        "method": "Same zero-field chains as 20261205 split-block-seam. Compute both costs together. "
        "Paired delete-chain jackknife matches earlier methodology; stratified jackknife "
        "treats different box sizes as independent and preserves within-size common-input covariance. "
        "Errors exclude missed histogram tails and temperature systematic error.",
        "rows": [],
        "small_exact": [],
    }
    for side in (8, 16):
        row = summarize(counts[side], counts[2 * side], side)
        out["rows"].append(row)
        print(side, {key: row["metrics"][key] for key in COST_KEYS}, flush=True)
    exact = {s: exact_histogram(s) for s in (1, 2, 4)}
    assert np.max(np.abs(exact[2] - brute_two_cube())) < 1.0e-14
    for s in (1, 2):
        val = compare(exact[s], exact[2 * s], s)
        out["small_exact"].append({"child_side": s, **dict(zip(KEYS, map(float, val)))})
        print("exact", s, dict(zip(KEYS, val)), flush=True)
    out["small_exact_method"] = (
        "Exact finite configuration sum by positive polynomial layer transfer (float64); "
        "2^3 result independently brute-force checked."
    )
    (HERE.parent / "output" / "finite-check-result.json").write_text(
        json.dumps(out, indent=2, allow_nan=False) + "\n"
    )


if __name__ == "__main__":
    main()
