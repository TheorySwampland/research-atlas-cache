# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3", "python-flint==0.9.0"]
# ///
"""Outward-rounded Arb certificate for the 4^3 free cube at exact decimal beta.

No original nonzero-field parent partition function is evaluated. Binary64
only proposes fixed rational g coefficients and a bracket center for a; all
subsequent bounds and required strict inequalities are certified in Arb.
"""

import json
import math
from pathlib import Path

import numpy as np
from flint import arb, ctx

HERE = Path(__file__).resolve().parent
ctx.prec = 100
BETA = arb("0.221654626")
# Use weights exp(2 beta) for aligned and 1 for opposed spins. The omitted
# exp(-beta) per edge cancels exactly in all normalized quantities.
KAPPA = (2 * BETA).exp()


def dot(left, right):
    return sum((a * b for a, b in zip(left, right)), start=arb(0))


def tensor_k(v, n=16):
    """Unnormalized positive kernel, proportional to exp(beta z.z')."""
    out = list(v)
    for bit in range(n):
        step = 1 << bit
        for start in range(0, len(v), 2 * step):
            for i in range(start, start + step):
                j = i + step
                lo, hi = out[i], out[j]
                out[i] = KAPPA * lo + hi
                out[j] = lo + KAPPA * hi
    return out


def lattice_layers():
    side = 4
    states = np.arange(1 << 16, dtype=np.int64)
    spins = 2 * ((states[:, None] >> np.arange(16)) & 1) - 1
    edges = [(i * side + j, i * side + j + 1) for i in range(side) for j in range(side - 1)]
    edges += [(i * side + j, (i + 1) * side + j) for i in range(side - 1) for j in range(side)]
    aligned = sum(spins[:, i] == spins[:, j] for i, j in edges)
    powers = [KAPPA**i for i in range(len(edges) + 1)]
    mag = [int(x) for x in spins.sum(axis=1)]
    base = [powers[i] for i in aligned]
    return mag, base


def parent_input(mag, base):
    k0 = tensor_k(base)
    k1 = tensor_k([b * m for b, m in zip(base, mag)])
    k2 = tensor_k([b * m * m for b, m in zip(base, mag)])
    w = [b * x for b, x in zip(base, k0)]
    d1 = [b * (x + m * y) for b, x, m, y in zip(base, k1, mag, k0)]
    d2 = [b * (x + 2 * m * y + m * m * z) for b, x, m, y, z in zip(base, k2, mag, k1, k0)]
    kw = tensor_k(w)
    normalizer = dot(w, kw)
    sigma2 = 2 * (dot(d2, kw) + dot(d1, tensor_k(d1))) / normalizer
    assert sigma2 > 0
    pi = [x * y / normalizer for x, y in zip(w, kw)]
    return w, normalizer, sigma2, pi


def field_weight(h, sigma2, mag, base):
    scale = h / sigma2.sqrt()
    exp = [(scale * m).exp() for m in range(-16, 17, 2)]
    first = [b * exp[(m + 16) // 2] for m, b in zip(mag, base)]
    return [x * y for x, y in zip(first, tensor_k(first))]


def fixed_report(h, sigma2, mag, base, w, normalizer, pi):
    wh = field_weight(h, sigma2, mag, base)
    f = [x / y for x, y in zip(wh, w)]
    ids = [(m + 16) // 2 for m in mag]
    masses, weighted = [arb(0) for _ in range(17)], [arb(0) for _ in range(17)]
    for i, p, q in zip(ids, pi, f):
        masses[i] += p
        weighted[i] += p * q
    # These decimal strings are fixed exact rational constants, not intervals
    # for the conditional expectations. The inequality is valid for every g.
    constants = [f"{float(p / q):.12f}" for p, q in zip(weighted, masses)]
    gs = [arb(x) for x in constants]
    g = [gs[i] for i in ids]
    wg = [x * y for x, y in zip(w, g)]
    kg = tensor_k(wg)
    c = (2 * dot(wh, kg) - dot(wg, kg)) / normalizer
    eps = sum((p * (x - y) ** 2 for p, x, y in zip(pi, f, g)), start=arb(0))
    assert c > 0 and eps >= 0
    return c, eps, constants


def conv(x, y):
    z = [arb(0) for _ in range(len(x) + len(y) - 1)]
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            z[i + j] += a * b
    return z


def child_histogram():
    states = np.arange(256, dtype=np.int64)
    spins = 2 * ((states[:, None] >> np.arange(8)) & 1) - 1
    edges = [(i, i ^ (1 << j)) for i in range(8) for j in range(3) if i < (i ^ (1 << j))]
    aligned = sum(spins[:, i] == spins[:, j] for i, j in edges)
    magnet = spins.sum(axis=1)
    levels = [KAPPA**i for i in range(len(edges) + 1)]
    hist = [arb(0) for _ in range(9)]
    for m, k in zip(magnet, aligned):
        hist[(int(m) + 8) // 2] += levels[k]
    return hist


def H_input(sigma2):
    # True isolated 2^3 child law, enumerated without the parent field.
    weak = child_histogram()
    m = list(range(-8, 9, 2))
    child_sigma2 = sum((p * t * t for p, t in zip(weak, m)), start=arb(0)) / sum(
        weak, start=arb(0)
    )
    child_v = child_sigma2 / 64
    parent_v = sigma2 / 4096
    rho = parent_v / child_v
    # rho>1/4 implies the asymmetry cap e=2/5; gamma=e/(1+e)=2/7.
    assert rho > arb(1) / 4
    gamma = arb(2) / 7
    strong = [p * (gamma * t * t / child_sigma2).exp() for p, t in zip(weak, m)]
    half = conv(conv(strong, strong), conv(weak, weak))
    prior = conv(half, half)
    y = [t / sigma2.sqrt() for t in range(-64, 65, 2)]
    y2 = [t * t for t in y]

    # Binary64 bisection only proposes a rational bracket center. Monotonicity
    # of the tilted variance establishes the fitted value from the Arb signs.
    p = np.asarray([float(x) for x in prior])
    q = np.asarray([float(x) for x in y2])
    l, r = -2.0, 2.0
    for _ in range(60):
        a = (l + r) / 2
        w = p * np.exp(a * q)
        if (w @ q) / w.sum() < 1:
            l = a
        else:
            r = a
    center = f"{(l + r) / 2:.12f}"
    radius = "0.0000000001"
    alo = arb(center) - arb(radius)
    ahi = arb(center) + arb(radius)

    def signed_variance(a):
        w = [p * (a * q).exp() for p, q in zip(prior, y2)]
        return sum((p * (q - 1) for p, q in zip(w, y2)), start=arb(0)) / sum(w, start=arb(0))

    fl, fr = signed_variance(alo), signed_variance(ahi)
    assert fl < 0 and fr > 0
    # Enclose both full endpoint balls, not just their rounded midpoints.
    a = arb(center, "0.000000000100001")
    assert a.contains(alo) and a.contains(ahi)
    z = [
        sum((p * (a * q + h * x).exp() for p, q, x in zip(prior, y2, y)), start=arb(0))
        for h in (0, 1, 2)
    ]
    d = 4 * z[1].log() - z[2].log() - 3 * z[0].log()
    return d, rho, a, fl, fr, child_v, center, radius


def outward_decimal(x, digits=12):
    """Explicit decimal endpoints, certified to lie outside the Arb ball.

    Float merely proposes integer endpoints; Arb strict comparisons prove
    the rational endpoints surround the full ball. Decimal strings use no
    additional floating arithmetic.
    """
    scale = 10**digits
    low = math.floor(float(x.lower()) * scale) - 1
    high = math.ceil(float(x.upper()) * scale) + 1
    while not arb(low) / scale < x:
        low -= 1
    while not arb(high) / scale > x:
        high += 1

    def fmt(n):
        sign = "-" if n < 0 else ""
        q, r = divmod(abs(n), scale)
        return f"{sign}{q}.{r:0{digits}d}"

    return [fmt(low), fmt(high)]


def main():
    mag, base = lattice_layers()
    w, normalizer, sigma2, pi = parent_input(mag, base)
    print("Arb parent variance:", sigma2 / 4096, flush=True)
    d_h, rho, a, fl, fr, child_v, center, radius = H_input(sigma2)
    print("Arb D_H:", d_h, flush=True)
    c1, e1, g1 = fixed_report(1, sigma2, mag, base, w, normalizer, pi)
    print("Arb field 1:", c1, e1, flush=True)
    c2, e2, g2 = fixed_report(2, sigma2, mag, base, w, normalizer, pi)
    print("Arb field 2:", c2, e2, flush=True)
    s_lower = d_h - 4 * (c1 + e1).log() + c2.log()
    s_upper = d_h - 4 * c1.log() + (c2 + e2).log()
    assert s_upper < 0
    interval = [outward_decimal(s_lower)[0], outward_decimal(s_upper)[1]]
    output = {
        "beta_exact_decimal": "0.221654626",
        "boundary": "free",
        "parent_side": 4,
        "child_side": 2,
        "arithmetic": "python-flint Arb real ball arithmetic at 100-bit working precision. All input decimals are enclosed by Arb, every noninteger operation uses Arb, and reported decimal endpoints are checked by Arb strict inequalities. Only integer geometry, proposing fixed rational g, the calibration bracket center, and proposing output endpoints use non-Arb arithmetic.",
        "parent_variance_outward_decimal": outward_decimal(sigma2 / 4096),
        "child_variance_outward_decimal": outward_decimal(child_v),
        "variance_ratio_outward_decimal": outward_decimal(rho),
        "H_quadratic_calibration": {
            "center_exact_decimal": center,
            "radius_exact_decimal": radius,
            "a_outward_decimal": outward_decimal(a),
            "V_minus_one_at_left_outward_decimal": outward_decimal(fl, 15),
            "V_minus_one_at_right_outward_decimal": outward_decimal(fr, 15),
        },
        "D_H_outward_decimal": outward_decimal(d_h),
        "report": "total face magnetization (17 values from -16 through 16 by 2)",
        "fields": [
            {
                "field": h,
                "fixed_g_exact_decimals": g,
                "C_outward_decimal": outward_decimal(c),
                "epsilon_outward_decimal": outward_decimal(e),
                "upper_Z_outward_decimal": outward_decimal(c + e),
            }
            for h, c, e, g in ((1, c1, e1, g1), (2, c2, e2, g2))
        ],
        "S_lower_ball_outward_decimal": outward_decimal(s_lower),
        "S_upper_ball_outward_decimal": outward_decimal(s_upper),
        "S_certified_interval": interval,
        "original_nonzero_field_Z_used": False,
    }
    print("Certified S interval:", interval, flush=True)
    (HERE.parent / "output" / "face-bound-arb-result.json").write_text(
        json.dumps(output, indent=2, allow_nan=False) + "\n"
    )


if __name__ == "__main__":
    main()
