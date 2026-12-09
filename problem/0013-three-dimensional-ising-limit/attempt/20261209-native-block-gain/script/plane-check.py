# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Resolve the signed two-field pressure difference into three plane contributions."""

import json
import runpy
from functools import partial
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
FINITE = runpy.run_path(str(HERE / "finite-check.py"))
OLD = FINITE["OLD"]
BETA = FINITE["BETA"]
fit_quadratic, tilt = FINITE["fit_quadratic"], FINITE["tilt"]
series = ("T", "E", "O", "D", "c")
models = ("H", "U", "I", "H_minus_U", "U_minus_I", "H_minus_I")
fields = np.array([1.0, 2.0])


def L(x):
    return float(4 * x[0] - x[1])


def components(u, v, w, c):
    logcosh_cov = np.log(np.cosh(fields**2 * c))
    t = 2 * L(np.log(u))
    e = L(np.log(v) - 2 * np.log(u) - logcosh_cov)
    o = L(np.log1p(w / v) - fields**2 * c + logcosh_cov)
    d = L(np.log(v + w))
    assert abs(t + e + o - d) < 5.0e-13
    return np.array([t, e, o, d, c])


def load_samples(side):
    planes = []
    count_rows = []
    for k in range(8):
        path = (
            OLD
            / "output"
            / "raw"
            / "wick-path"
            / "free"
            / f"L{side}"
            / f"wick-path-replica-{k:02d}.npz"
        )
        with np.load(path, allow_pickle=False) as f:
            meta = json.loads(f["metadata"].item())
            assert (meta["J"], meta["L"], meta["replica"]) == (BETA, side, k)
            x = f["block"]
        half = side // 4
        assert x.shape[1:] == (side // 2,) * 3 and len(x) == meta["kept"]
        total = x.sum(axis=(1, 2, 3), dtype=np.int64)
        z = []
        for axis in range(1, 4):
            left = np.swapaxes(x, 1, axis)[:, :half].sum(axis=(1, 2, 3), dtype=np.int64)
            z.append(np.stack([left, total - left], axis=-1))
        planes.append(np.stack(z, axis=1))
        counts = np.bincount((side**3 + total) // 2, minlength=side**3 + 1)
        count_rows.append(counts + counts[::-1])
    return np.asarray(planes), np.asarray(count_rows)


def native_sample(planes, side, parent_variance):
    # In zero field simultaneously flipping both half magnetizations does not
    # change any of these estimators. Pool both halves and all three axes.
    a, b = (
        planes[..., 0] / (side**3 * np.sqrt(parent_variance)),
        planes[..., 1] / (side**3 * np.sqrt(parent_variance)),
    )
    ya = a + b
    assert abs(np.mean(ya**2) - 1) < 1.0e-12
    u, v, w = [], [], []
    for h in fields:
        ca, cb = np.cosh(h * a), np.cosh(h * b)
        u.append((ca + cb).mean() / 2)
        v.append((ca * cb).mean())
        w.append((np.sinh(h * a) * np.sinh(h * b)).mean())
        assert abs(v[-1] + w[-1] - np.cosh(h * ya).mean()) < 1.0e-12
    return components(np.asarray(u), np.asarray(v), np.asarray(w), np.mean(a * b))


def reference(law, x, rho, e):
    # One half of a coordinate plane contains two strong and two weak
    # children (the even corners are the strong group), or four equal ones.
    child = np.exp(law - np.max(law))
    strong_log = law + e / (1 + e) * x * x
    strong = np.exp(strong_log - np.max(strong_log))
    half = np.convolve(np.convolve(child, child), np.convolve(strong, strong))
    half /= half.max()
    prior = np.convolve(half, half)
    # Direct (not FFT), nonnegative convolution; all endpoints on the actual
    # observed support are positive and well within the float64 dynamic range.
    # Bound the smallest positive pair product away from underflow in these runs.
    assert np.min(half[half > 0]) > 1.0e-140 and np.min(prior[prior > 0]) > 1.0e-280
    with np.errstate(divide="ignore"):
        logprior = np.log(prior)
    step = (x[1] - x[0]) / (8 * np.sqrt(rho))
    a = step * (np.arange(len(half)) - (len(half) - 1) / 2)
    y = step * (np.arange(len(prior)) - (len(prior) - 1) / 2)
    coeff = fit_quadratic(logprior, y * y, 0.0)
    fit, _ = tilt(logprior, y * y, coeff, 0.0)
    p = np.exp(fit)
    assert abs(p @ y**2 - 1) < 1.0e-10
    # Fixed common weight at each half-sum. Dividing its mass by the
    # positive unweighted coefficient conditions on that total magnetization.
    weight = np.zeros_like(prior)
    np.divide(p, prior, out=weight, where=prior > 0)
    assert np.all(np.isfinite(weight))
    ea2 = weight @ np.convolve(half * a * a, half)
    c = 0.5 - ea2  # Var Y = 1, identical half laws
    # cosh(A-B) can be evaluated as exp(A-B) by flip symmetry, and
    # cosh(A±B) = cosh A cosh B ± sinh A sinh B.
    u, v, w = [], [], []
    for h in fields:
        u.append(weight @ np.convolve(half * np.cosh(h * a), half))
        cy = p @ np.cosh(h * y)
        cq = weight @ np.convolve(half * np.exp(h * a), half * np.exp(-h * a))
        v.append((cy + cq) / 2)
        w.append((cy - cq) / 2)
    arr = components(np.asarray(u), np.asarray(v), np.asarray(w), c)
    assert abs(arr[3] - FINITE["two_fields"](fit, y)) < 2.0e-12
    return arr


def vector(child, parent, side, native_calc):
    law, x, child_variance = FINITE["normalized_histogram"](child, side)
    parent_law, y, parent_variance = FINITE["normalized_histogram"](parent, 2 * side)
    rho = parent_variance / child_variance
    e = min(0.4, max(0.0, 0.8 * (1 - 1 / (8 * rho))))
    h = reference(law, x, rho, e)
    u = reference(law, x, rho, 0.0)
    i = native_calc(parent_variance)
    assert abs(i[3] - FINITE["two_fields"](parent_law, y)) < 2.0e-12
    return np.stack([h, u, i, h - u, u - i, h - i])


def cov(rows):
    flat = np.asarray(rows).reshape(len(rows), -1)
    return (len(rows) - 1) * np.cov(flat, rowvar=False, bias=True)


def serialize(row):
    return {model: dict(zip(series, map(float, x))) for model, x in zip(models, row)}


def sample_summary(side, cc, pp, planes):
    child, parent = cc.sum(axis=0), pp.sum(axis=0)
    full = partial(native_sample, planes, 2 * side)
    point = vector(child, parent, side, full)
    child_rows, parent_rows, joint_rows = [], [], []
    for j, (c, p) in enumerate(zip(cc, pp)):
        remaining = np.delete(planes, j, axis=0)
        omitted = partial(native_sample, remaining, 2 * side)
        child_rows.append(vector(child - c, parent, side, full))
        parent_rows.append(vector(child, parent - p, side, omitted))
        joint_rows.append(vector(child - c, parent - p, side, omitted))
    covariance = cov(child_rows) + cov(parent_rows)
    joint_covariance = cov(joint_rows)
    delta_indices = np.arange(3 * len(series), 6 * len(series))
    return {
        "child_side": side,
        "value": serialize(point),
        "stratified_se": serialize(np.sqrt(np.diag(covariance)).reshape(point.shape)),
        "paired_se": serialize(np.sqrt(np.diag(joint_covariance)).reshape(point.shape)),
        "difference_covariance_order": [f"{m}:{s}" for m in models[3:] for s in series],
        "difference_covariance_stratified": covariance[
            np.ix_(delta_indices, delta_indices)
        ].tolist(),
        "difference_covariance_paired": joint_covariance[
            np.ix_(delta_indices, delta_indices)
        ].tolist(),
    }


def exact_plane(side, variance):
    """Independent layer transfer for plane fields and contrast susceptibility."""
    n = side**2
    states = np.arange(2**n, dtype=np.int64)
    spins = 2 * ((states[:, None] >> np.arange(n)) & 1) - 1
    edges = [(i * side + j, i * side + j + 1) for i in range(side) for j in range(side - 1)]
    edges += [(i * side + j, (i + 1) * side + j) for i in range(side - 1) for j in range(side)]
    intra = sum(spins[:, i] * spins[:, j] for i, j in edges)
    base_w = np.exp(BETA * intra)
    mag = spins.sum(axis=1, dtype=np.int64) / (side**3 * np.sqrt(variance))
    same, different = np.exp(BETA), np.exp(-BETA)

    def transfer(weight):
        for bit in range(n):
            block = weight.reshape(-1, 2, 2**bit, weight.shape[1])
            lo, hi = block[:, 0].copy(), block[:, 1].copy()
            block[:, 0] = same * lo + different * hi
            block[:, 1] = different * lo + same * hi

    # First three columns carry the zero-field contrast moments; the six
    # remaining columns are finite positive fields on a half, both halves,
    # and opposite halves, at h=1 and 2.
    weight = np.zeros((len(states), 9))
    for level in range(side):
        sign = 1 if level < side // 2 else -1
        half = 1 if sign == 1 else 0
        src = np.ravel(np.column_stack((fields * half, fields, fields * sign)))
        local = mag * sign
        if level == 0:
            weight[:, 0], weight[:, 1], weight[:, 2] = base_w, base_w * local, base_w * local**2
            weight[:, 3:] = base_w[:, None] * np.exp(mag[:, None] * src)
        else:
            transfer(weight)
            w0, w1, w2 = weight[:, 0].copy(), weight[:, 1].copy(), weight[:, 2].copy()
            weight[:, 0] = base_w * w0
            weight[:, 1] = base_w * (w1 + local * w0)
            weight[:, 2] = base_w * (w2 + 2 * local * w1 + local * local * w0)
            weight[:, 3:] *= base_w[:, None] * np.exp(mag[:, None] * src)
    sums = weight.sum(axis=0)
    c = (1 - sums[2] / sums[0]) / 4
    u, cy, cq = (sums[3:] / sums[0]).reshape(2, 3).T
    v, w = (cy + cq) / 2, (cy - cq) / 2
    assert abs(sums[1] / sums[0]) < 1.0e-12
    return components(u, v, w, c)


def brute_two_plane(variance):
    states = np.arange(256, dtype=np.int64)
    spins = 2 * ((states[:, None] >> np.arange(8)) & 1) - 1
    edges = [(i, i ^ (1 << k)) for i in range(8) for k in range(3) if i < (i ^ (1 << k))]
    energy = sum(spins[:, i] * spins[:, j] for i, j in edges)
    weight = np.exp(BETA * energy)
    prob = weight / weight.sum()
    a, b = (
        spins[:, :4].sum(axis=1) / (8 * np.sqrt(variance)),
        spins[:, 4:].sum(axis=1) / (8 * np.sqrt(variance)),
    )
    av, bv = fields[:, None] * a, fields[:, None] * b
    u = np.cosh(av) @ prob
    v = (np.cosh(av) * np.cosh(bv)) @ prob
    w = (np.sinh(av) * np.sinh(bv)) @ prob
    return components(u, v, w, prob @ (a * b))


def main():
    gaussian_c = 0.17
    gaussian_v = 0.5 - gaussian_c
    gu = np.exp(fields**2 * gaussian_v / 2)
    gv = gu**2 * np.cosh(fields**2 * gaussian_c)
    gw = gu**2 * np.sinh(fields**2 * gaussian_c)
    assert np.max(np.abs(components(gu, gv, gw, gaussian_c)[:4])) < 1.0e-13
    raw = {s: load_samples(s) for s in (8, 16, 32)}
    check = json.loads((HERE.parent / "output" / "finite-check-result.json").read_text())
    result = {
        "beta": BETA,
        "boundary": "free",
        "fields": fields.tolist(),
        "method": "Pool all three physical center planes and both halves at each native sample. "
        "Reference halves each use two strong and two weak children. "
        "Direct nonnegative convolution, same variance matching. "
        "Joint jackknife for every difference, same chain deletions as finite-check. "
        "c=E[AB] in the common parent unit Var(A+B)=1.",
        "rows": [],
        "small_exact": [],
    }
    for s in (8, 16):
        row = sample_summary(s, raw[s][1], raw[2 * s][1], raw[2 * s][0])
        previous = next(r for r in check["rows"] if r["child_side"] == s)
        for target, key in zip(models[3:], FINITE["COST_KEYS"]):
            assert abs(row["value"][target]["D"] - previous["metrics"][key]["value"]) < 3.0e-9
            assert (
                abs(row["stratified_se"][target]["D"] - previous["metrics"][key]["stratified_se"])
                < 3.0e-9
            )
        result["rows"].append(row)
        print(s, {key: row["value"][key] for key in models}, flush=True)
        print(
            s, "stratified se", {key: row["stratified_se"][key] for key in models[3:]}, flush=True
        )
    exacts = {s: FINITE["exact_histogram"](s) for s in (1, 2, 4)}
    variance2 = FINITE["normalized_histogram"](exacts[2], 2)[2]
    assert np.max(np.abs(exact_plane(2, variance2) - brute_two_plane(variance2))) < 1.0e-13
    for s in (1, 2):
        val = vector(exacts[s], exacts[2 * s], s, partial(exact_plane, 2 * s))
        prev = next(r for r in check["small_exact"] if r["child_side"] == s)
        for target, key in zip(models[3:], FINITE["COST_KEYS"]):
            assert abs(serialize(val)[target]["D"] - prev[key]) < 3.0e-9
        result["small_exact"].append({"child_side": s, "value": serialize(val)})
        print("exact", s, serialize(val), flush=True)
    (HERE.parent / "output" / "plane-check-result.json").write_text(
        json.dumps(result, indent=2, allow_nan=False) + "\n"
    )


if __name__ == "__main__":
    main()
