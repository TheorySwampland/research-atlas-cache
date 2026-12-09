# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3", "python-flint==0.9.0"]
# ///
"""Certify S_1(beta)>0 and S_2(beta)<0 over a closed temperature interval.

Only the 4^3 magnetization partition polynomial is read at the anchors.
Chebyshev interpolation with an analytic positive-weight remainder bounds
all temperatures between them. Arb encloses the interpolation, normalized
variance, model calibration, and two-field responses on every interval.
"""

import json
import math
from pathlib import Path

import numpy as np
from flint import arb, ctx

HERE = Path(__file__).resolve().parent
ctx.prec = 100
LO, HI = arb("0.20"), arb("0.254")
NN = 20
CENTER, WIDTH = (LO + HI) / 2, HI - LO
REL = arb("0.0000000001")
ONE_AROUND = arb(1, "0.0000000001")
# A priori arithmetic-depth bound for the anchor transfer. A coefficient
# approximation is checked against 1 +/- r relative to the approximation,
# so computed/true lies between 1/(1+r) and 1/(1-r). Use the more
# conservative arithmetic u=2^-52 and 128 positive add/multiply roundings.
r = arb(2) ** -45
u = arb(2) ** -52
assert (1 - u) ** 128 / (1 + r) ** 52 > 1 - REL
assert (1 + u) ** 128 / (1 - r) ** 52 < 1 + REL


def sm(xs):
    return sum(xs, start=arb(0))


def approx_coeff(x):
    y = float(x)
    yy = arb(y)
    r = arb(2) ** -45
    assert yy * (1 - r) < x < yy * (1 + r)
    return y


def geometry(side):
    n = side**2
    states = np.arange(1 << n, dtype=np.int64)
    spins = 2 * ((states[:, None] >> np.arange(n)) & 1) - 1
    edges = [(i * side + j, i * side + j + 1) for i in range(side) for j in range(side - 1)]
    edges += [(i * side + j, (i + 1) * side + j) for i in range(side - 1) for j in range(side)]
    intra = sum(spins[:, i] * spins[:, j] for i, j in edges)
    return states, spins, intra


def anchor_histogram(beta):
    """Positive binary64 layer transfer, with a proved relative error budget.

    4 intralayer and 48 between-layer input factors per summand; each factor
    checked in Arb to lie within relative 2^-45 of its true positive value.
    At most 48 binary transfer additions and 51 multiplications on any
    path, plus a 16-deep pairwise reduction. Relative binary64 rounding
    <=2^-53 for positive normal add/mul. Thus total relative error is
    below 1e-10 (even using 2^-52 for arithmetic). Exact zeros stay zero.
    All nonzero intermediates lie between e^(-144*.254) and
    2^64 e^(144*.254) up to this negligible envelope; no under/overflow.
    """
    side = 4
    n = 16
    states, spins, intra = geometry(side)
    plus = (spins.sum(axis=1) + n) // 2
    powers = np.asarray([approx_coeff((beta * k).exp()) for k in range(-24, 25)])
    weight = powers[intra + 24]
    same = approx_coeff(beta.exp())
    diff = approx_coeff((-beta).exp())
    mass = np.zeros((len(states), n + 1))
    mass[states, plus] = weight
    groups = [np.flatnonzero(plus == k) for k in range(n + 1)]
    for level in range(1, 4):
        for bit in range(n):
            t = mass.reshape(-1, 2, 2**bit, mass.shape[1])
            lo = t[:, 0].copy()
            hi = t[:, 1].copy()
            t[:, 0] = same * lo + diff * hi
            t[:, 1] = diff * lo + same * hi
        new = np.zeros((len(states), (level + 1) * n + 1))
        for k, rows in enumerate(groups):
            new[rows, k : k + mass.shape[1]] = mass[rows] * weight[rows, None]
        mass = new
    while len(mass) > 1:
        mass = mass[::2] + mass[1::2]
    hist = mass[0]
    # If computed/true is in 1 +/- REL, true is in this positive quotient.
    return [arb(float(x)) / ONE_AROUND for x in hist]


def interpolation():
    # Exact temperature nodes are represented as balls, evaluated with the
    # positive path guarantee. Nodes and DCT trigonometric factors in Arb.
    theta = [arb.pi() * (2 * j + 1) / (2 * NN) for j in range(NN)]
    nodes = [CENTER + WIDTH * t.cos() / 2 for t in theta]
    data = []
    for j, b in enumerate(nodes):
        data.append(anchor_histogram(b))
        print("anchor", j, float(b), flush=True)
    coefs = []
    for k in range(NN):
        c = [(t * k).cos() * (arb(1 if k == 0 else 2) / NN) for t in theta]
        coefs.append([sm(d[m] * x for d, x in zip(data, c)) for m in range(65)])
    # Exact Chebyshev root product <=2(WIDTH/4)^NN; each p_m^(NN)
    # <=144^NN exp(144 WIDTH) p_m(beta). This is relative to true p.
    err = 2 * (144 * WIDTH).exp() * (144 * WIDTH / 4) ** NN / math.factorial(NN)
    assert err < arb("0.0000000012")
    allowance = arb(1, "0.0000000012")
    return coefs, allowance, err


def parent_law(beta, coefs, allowance):
    # Centered Taylor form of the Chebyshev polynomial. Direct ball
    # Clenshaw loses the common x near ±1. Markov's inequality gives
    # sup |T_k''| <= k^4 on [-1,1], enough to bound the quadratic remainder.
    x = 2 * (beta - CENTER) / WIDTH
    x0 = x.mid()
    delta = x - x0
    assert -1 < x0 < 1
    tt = [arb(1), x0]
    dt = [arb(0), arb(1)]
    for k in range(2, NN):
        tt.append(2 * x0 * tt[-1] - tt[-2])
        dt.append(2 * tt[-2] + 2 * x0 * dt[-1] - dt[-2])
    dx = abs(delta).upper()
    out = []
    for m in range(65):
        p = sm(coefs[k][m] * tt[k] for k in range(NN))
        der = sm(coefs[k][m] * dt[k] for k in range(NN))
        rem = sm(abs(coefs[k][m]).upper() * k**4 for k in range(2, NN)) * dx**2 / 2
        p += delta * der + rem * arb(0, 1)
        out.append(p / allowance)
    # Fold the exact spin-flip symmetry into 33 bins, no approximation.
    return [out[32]] + [out[32 - j] + out[32 + j] for j in range(1, 33)]


def child_count_table():
    states = np.arange(256, dtype=np.int64)
    sp = 2 * ((states[:, None] >> np.arange(8)) & 1) - 1
    edges = [(i, i ^ (1 << j)) for i in range(8) for j in range(3) if i < (i ^ (1 << j))]
    aligned = sum(sp[:, i] == sp[:, j] for i, j in edges)
    plus = (sp.sum(axis=1) + 8) // 2
    counts = np.zeros((9, 13), dtype=np.int64)
    np.add.at(counts, (plus, aligned), 1)
    return [[int(v) for v in row] for row in counts]


CHILD = child_count_table()
MM = list(range(0, 65, 2))
M2 = [m * m for m in MM]


def child_law(beta):
    powers = [(beta * (2 * i - 12)).exp() for i in range(13)]
    return [sm(n * p for n, p in zip(row, powers) if n) for row in CHILD]


def ratio(weights, values):
    # Center the numerator around a fixed number near its ratio. This is an
    # exact identity and reduces the common denominator's interval cost.
    total = sm(weights)
    v0 = (sm(w.mid() * v.mid() for w, v in zip(weights, values)) / total.mid()).mid()
    return v0 + sm(w * (v - v0) for w, v in zip(weights, values)) / total


def conv(x, y):
    out = [arb(0) for _ in range(len(x) + len(y) - 1)]
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            out[i + j] += a * b
    return out


def H_prior(beta, sigma2):
    w = child_law(beta)
    vc = ratio(w, [arb(m * m) for m in range(-8, 9, 2)])
    rho = (sigma2 / 4096) / (vc / 64)
    if not rho > arb(1) / 4:
        return None
    strong = [p * (arb(2) * m * m / (7 * vc)).exp() for p, m in zip(w, range(-8, 9, 2))]
    half = conv(conv(w, w), conv(strong, strong))
    p = conv(half, half)
    return [p[32]] + [p[32 - j] + p[32 + j] for j in range(1, 33)]


def calibrate_q(prior, sigma2, width, m2_values=M2, qmax=0.02):
    pp = np.asarray([float(p.mid()) for p in prior])
    m2 = np.asarray(m2_values, dtype=float)
    target = float(sigma2.mid())
    l, r = 0.0, qmax
    for _ in range(30):
        q = (l + r) / 2
        ww = pp * np.exp(q * m2)
        if ww @ m2 < target * ww.sum():
            l = q
        else:
            r = q
    mid = arb(f"{(l + r) / 2:.14f}")
    rad = max(1e-11, 0.02 * width)

    def residual(q):
        return sm(p * (q * m).exp() * (m - sigma2) for p, m in zip(prior, m2_values))

    for _ in range(12):
        rr = arb(f"{rad:.16g}")
        a, b = mid - rr, mid + rr
        if a > 0 and residual(a) < 0 and residual(b) > 0:
            # Hull includes full Arb endpoint balls. Calling union also works
            # for endpoints if they are represented as nonzero-radius balls.
            return a.union(b)
        rad *= 2
    return None


def D_fixed(weights, q, s, mag=MM):
    """Bound D for interval weights at fixed q,s, with common-weight cancellation.

    Put p0=midpoint weights and Delta=p-p0. For each log partition term,
    log Z=log Z0+Delta Z/Z0+R with |R|<=B^2/(2(1-B)^2), B>=|Delta Z/Z0|.
    Combine the three linear terms before multiplying the shared Delta p.
    """
    p0 = [p.mid() for p in weights]
    delta = [p - v for p, v in zip(weights, p0)]
    m2 = [m * m for m in mag]
    a0 = [(q * m).exp() for m in m2]
    aa = [
        a0,
        [a * (s * m).cosh() for a, m in zip(a0, mag)],
        [a * (2 * s * m).cosh() for a, m in zip(a0, mag)],
    ]
    zz = [sm(p * a for p, a in zip(p0, row)) for row in aa]
    D0 = -3 * zz[0].log() + 4 * zz[1].log() - zz[2].log()
    # Sums of independent perturbations, with exact shared linear term.
    err = arb(0)
    factors = (-3, 4, -1)
    for k, row in enumerate(aa):
        b = abs(sm(d * a for d, a in zip(delta, row)) / zz[k]).upper()
        if not b < 1:
            return None
        err += abs(factors[k]) * b * b / (2 * (1 - b) ** 2)
    lin = sm(d * sm(factors[k] * aa[k][j] / zz[k] for k in range(3)) for j, d in enumerate(delta))
    return D0 + lin + err * arb(0, 1)


def D_interval(weights, q, s, mag=MM):
    # q,s midpoint proposal is exact. Extend by a rectangular mean value
    # bound, preserving cancellation of first derivatives of the D combination.
    q0, s0 = q.mid(), s.mid()
    d = D_fixed(weights, q0, s0, mag)
    if d is None:
        return None
    m2 = [m * m for m in mag]
    w = [p * (q * m).exp() for p, m in zip(weights, m2)]
    cs = [[arb(1) for m in mag], [(s * m).cosh() for m in mag], [(2 * s * m).cosh() for m in mag]]
    tilts = [[p * c for p, c in zip(w, row)] for row in cs]
    if not (q - q0).is_zero():
        m2 = [arb(m) for m in m2]
        ve = [ratio(t, m2) for t in tilts]
        d += (q - q0) * (4 * ve[1] - ve[2] - 3 * ve[0])
    if not (s - s0).is_zero():
        mu = [ratio(tilts[h], [m * (h * s * m).tanh() for m in mag]) for h in (1, 2)]
        d += (s - s0) * (4 * mu[0] - 2 * mu[1])
    return d


def certify(beta, coefs, allowance, width):
    p = parent_law(beta, coefs, allowance)
    if not all(x > 0 for x in p):
        return None
    sigma2 = ratio(p, [arb(m) for m in M2])
    if not sigma2 > 0:
        return None
    scale = 1 / sigma2.sqrt()
    prior = H_prior(beta, sigma2)
    if prior is None:
        return None
    q = calibrate_q(prior, sigma2, width)
    if q is None:
        return None
    d_h = D_interval(prior, q, scale)
    d_i = D_interval(p, arb(0), scale)
    if d_h is None or d_i is None:
        return None
    return d_h - d_i


def certify_b1(beta, width):
    # Parent is the true 2^3 magnetization law, from the exact 256-state
    # energy table. For single-spin children both kinds of block have X²=1,
    # so H has the ordinary 8-spin binomial prior with a fitted root tilt.
    m = list(range(0, 9, 2))
    m2 = [x * x for x in m]
    hist = child_law(beta)
    p = [hist[4]] + [hist[4 - j] + hist[4 + j] for j in range(1, 5)]
    sigma2 = ratio(p, [arb(x) for x in m2])
    if not sigma2 > 0:
        return None
    scale = 1 / sigma2.sqrt()
    prior = [arb(math.comb(8, 4))] + [arb(2 * math.comb(8, 4 + j)) for j in range(1, 5)]
    q = calibrate_q(prior, sigma2, width, m2, 0.3)
    if q is None:
        return None
    d_h = D_interval(prior, q, scale, m)
    d_i = D_interval(p, arb(0), scale, m)
    if d_h is None or d_i is None:
        return None
    return d_h - d_i


def main():
    coefs, allowance, err = interpolation()
    print("interpolation error", err, flush=True)
    # Adaptive dyadic intervals with exact rational decimal endpoints.
    # beta=0.20+(0.054)*k/2**depth: Arb represents the full closed interval.
    stack = [(0, 0)]
    accepted = []
    tested = 0
    low_global = 0
    b1_low_global = 10**8
    b1_high_global = 0
    while stack:
        dep, k = stack.pop()
        ll = LO + WIDTH * k / (1 << dep)
        rr = LO + WIDTH * (k + 1) / (1 << dep)
        beta = ll.union(rr)
        # The depth-9 run already proves the sign. One more uniform level
        # leaves a substantially less conservative uniform negative margin.
        s = certify(beta, coefs, allowance, float(WIDTH / (1 << dep))) if dep >= 10 else None
        sb1 = certify_b1(beta, float(WIDTH / (1 << dep))) if s is not None and s < 0 else None
        tested += 1
        if s is not None and s < 0 and sb1 is not None and sb1 > 0:
            # Record explicit decimal outward S upper; the proposed integer
            # endpoint is strictly checked with Arb, not trusted from float.
            n = math.ceil(float(s.upper()) * 10**8) + 1
            while not arb(n) / 10**8 > s:
                n += 1
            b1lo = math.floor(float(sb1.lower()) * 10**8) - 1
            while not arb(b1lo) / 10**8 < sb1:
                b1lo -= 1
            b1hi = math.ceil(float(sb1.upper()) * 10**8) + 1
            while not arb(b1hi) / 10**8 > sb1:
                b1hi += 1
            b1_low_global = min(b1_low_global, b1lo)
            b1_high_global = max(b1_high_global, b1hi)
            accepted.append((dep, k, n, b1lo))
            low = math.floor(float(s.lower()) * 10**8) - 1
            while not arb(low) / 10**8 < s:
                low -= 1
            low_global = min(low_global, low)
        elif dep >= 18:
            raise ArithmeticError(f"cannot certify dyadic cell {dep, k}: {s}, {sb1}")
        else:
            stack.extend([(dep + 1, 2 * k + 1), (dep + 1, 2 * k)])
        if tested % 256 == 0:
            print("tested", tested, "accepted", len(accepted), "depth", dep, flush=True)
    maxupper = max(x[2] for x in accepted)
    minwidth = min(0.054 / (1 << x[0]) for x in accepted)
    position = 0
    for dep, k, n, b1lo in sorted(accepted, key=lambda v: v[1] << (18 - v[0])):
        assert position == k << (18 - dep)
        position += 1 << (18 - dep)
    assert position == 1 << 18
    assert maxupper < 0 and b1_low_global > 0

    def decimal(n):
        q, r = divmod(abs(n), 10**8)
        return f"{'-' if n < 0 else ''}{q}.{r:08d}"

    result = {
        "beta_interval": ["0.20", "0.254"],
        "parent_side": 4,
        "child_side": 2,
        "anchors": NN,
        "anchor_relative_error_envelope": "1e-10",
        "interpolation_relative_error_envelope": "1.2e-9",
        "working_precision_bits": ctx.prec,
        "dyadic_cells": len(accepted),
        "tested_cells": tested,
        "minimum_width": minwidth,
        "uniform_S_upper_integer_1e8": maxupper,
        "uniform_S_upper_decimal": decimal(maxupper),
        "uniform_S_lower_decimal": decimal(low_global),
        "b1_uniform_S_lower_decimal": decimal(b1_low_global),
        "b1_uniform_S_upper_decimal": decimal(b1_high_global),
        "cell_convention": "[0.20+0.054*k/2^depth, 0.20+0.054*(k+1)/2^depth]; third entry is strict S_2 upper bound, fourth is strict S_1 lower bound, both in units 1e-8",
        "cells": [list(x) for x in accepted],
    }
    (HERE.parent / "output" / "temperature-check-result.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print("CERTIFIED", len(accepted), maxupper, b1_low_global, flush=True)


if __name__ == "__main__":
    main()
