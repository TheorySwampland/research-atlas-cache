# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Compare opposite and equal fields with a positive two-current deletion certificate."""

from fractions import Fraction as Fr
from itertools import product
import json
import math
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
PREVIOUS = runpy.run_path(str(HERE / "paired-field.py"))
HELPER = PREVIOUS["HELPER"]
STRENGTHS = (.025, .05)


def exact_deletion_check():
    edges = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (1, 3))
    roots = 0, 4
    terminal2 = (0, 1, 1, 0, 0)
    terminal3 = (0, 0, 0, 1, 1)
    J_exp, field_exp = Fr(5, 4), Fr(4, 3)
    n = 5
    full = (1 << n)-1
    root_bits = sum(1 << i for i in roots)
    z, t, plus, minus, native_pair, p, q, cp, cm = ({} for _ in range(9))
    max_order = 10
    for mask in range(full+1):
        verts = [i for i in range(n) if (mask >> i) & 1]
        base = []
        weighted = [[], []]
        for choice in product((-1, 1), repeat=len(verts)):
            x = [0]*n
            for i, y in zip(verts, choice):
                x[i] = y
            energy = sum(x[i]*x[j] for i, j in edges)
            weight = J_exp**energy / 2**len(verts)
            u = sum(a*y for a, y in zip(terminal2, x))
            v = sum(a*y for a, y in zip(terminal3, x))
            base.append((weight, x[0], x[4], u, v))
            for dest, h in zip(weighted, (u+v, u-v)):
                dest.append((weight*field_exp**h, x[0], x[4]))
        z[mask] = sum(row[0] for row in base)
        t[mask] = z[mask]*sum(w*x*y for w, x, y, _, _ in base)
        native_pair[mask] = sum(w*u*v for w, _, _, u, v in base)/z[mask]
        for rows, normal, covariance in zip(weighted, (plus, minus), (cp, cm)):
            total = sum(w for w, _, _ in rows)
            normal[mask] = total/z[mask]
            covariance[mask] = (sum(w*a*b for w, a, b in rows)/total
                                - sum(w*a for w, a, _ in rows)*sum(w*b for w, _, b in rows)/total**2)
        p[mask], q[mask] = [], []
        for m in range(0, max_order+1, 2):
            total_plus = sum(w*(u+v)**m for w, _, _, u, v in base)
            total_minus = sum(w*(u-v)**m for w, _, _, u, v in base)
            denom = 2*math.factorial(m)*z[mask]
            p[mask].append((total_plus+total_minus)/denom)
            q[mask].append((total_plus-total_minus)/denom)
    connected = {}
    for mask in range(full+1):
        if mask & root_bits != root_bits:
            continue
        rest = sum(mass*z[mask ^ sub]**2 for sub, mass in connected.items() if sub & mask == sub)
        connected[mask] = t[mask]-rest
    if min(connected.values()) < 0:
        raise ArithmeticError("negative connected current weight")
    root = {mask: w*z[full ^ mask]**2/t[full] for mask, w in connected.items()}
    if sum(root.values()) != 1:
        raise ArithmeticError("incorrect sourced cluster normalization")
    native = t[full]/z[full]**2
    for normal, covariance in ((plus, cp), (minus, cm)):
        recovered = native*sum(w*(normal[full ^ mask]/normal[full])**2 for mask, w in root.items())
        if recovered != covariance[full]:
            raise ArithmeticError("ordinary-field covariance failed pointwise cluster formula")
    nonzero = 0
    for mask, w in root.items():
        if not w:
            continue
        small = full ^ mask
        for m in range(1, max_order//2+1):
            b = sum(q[full][k]*p[small][m-k]-p[full][k]*q[small][m-k] for k in range(m+1))
            if b < 0 or (m == 1 and b != native_pair[full]-native_pair[small]):
                raise ArithmeticError("incorrect deletion numerator coefficient")
        if minus[small]/minus[full] < plus[small]/plus[full]:
            raise ArithmeticError("opposite-field ratio smaller on a root cluster")
        nonzero += 1
    return {"vertices": n, "positive_probability_root_sets": nonzero, "coefficient_order": max_order,
            "equal_field_covariance": str(cp[full]), "opposite_field_covariance": str(cm[full]),
            "exact_zero_field_pair": str(native)}


def exact_free_bound():
    weights = json.loads((HERE.parent / "output" / "exact-free-wick.json").read_text())["clamped_weights"]
    base = {tuple(1 if x == "+" else -1 for x in k): value for k, value in weights.items()}
    tanh = Fr(1, 25)
    small_lo, small_hi = tanh, tanh/(1-tanh**2)
    field = (tanh, 2*tanh/(1+tanh**2))
    gaps = []
    for k in field:
        covariance = []
        for sign in (-1, 1):
            tilted = {x: w*(1+k*x[1])*(1+sign*k*x[2]) for x, w in base.items()}
            z = sum(tilted.values())
            c14 = sum(w*x[0]*x[3] for x, w in tilted.items())/z
            c14 -= sum(w*x[0] for x, w in tilted.items())*sum(w*x[3] for x, w in tilted.items())/z**2
            covariance.append(c14)
        gaps.append(covariance[0]-covariance[1])
    if min(gaps) <= 0:
        raise ArithmeticError("wrong finite field ordering on free cube")
    # var of each unit site is one.  exp(x)<=1/(1-x) and q<=atanh(q)<=q/(1-q*q).
    m1_upper = 1/(1-2*small_hi**2)
    m2_upper = 1/(1-8*small_hi**2)
    p1_lower = gaps[0]/(2*small_hi**2)
    p2_upper = gaps[1]/(8*small_lo**2)
    certified = (p1_lower/m1_upper - m2_upper**3*p2_upper/4)*4/3
    simple = Fr(int(certified*10**8), 10**8)
    if not 0 < simple <= certified:
        raise ArithmeticError("free cube two-dose rational bound failed")
    return {"L": 4, "beta": "atanh(1/5)", "tanh_small_source": str(tanh),
            "two_pair_covariance_differences": list(map(str, gaps)),
            "rational_lower": str(certified), "rounded_down": str(simple), "decimal": float(certified)}


def interval(replicas):
    def read(stats):
        result = PREVIOUS["extrapolate"](stats)
        norm = sum(np.sqrt(stats[i]) for i in (1, 2))
        gap1, gap2 = [result[f"K_estimator_at_{s}"] for s in STRENGTHS]
        m1, m2 = (math.exp(s*s*norm**2/2) for s in STRENGTHS)
        # True measured Z's give sharper constants than the Gaussian cap:
        # positivity ensures 1 <= Z_D(±h) <= max cap even for deleted signed fields.
        weights = [(result[f"same_{s}_Z_ratio"], result[f"opposite_{s}_Z_ratio"]) for s in STRENGTHS]
        r = (STRENGTHS[0]/STRENGTHS[1])**2
        lower = (gap1/m1-r*m2**3*gap2)/(1-r)
        upper = min(m1**3*gap1, m2**3*gap2)
        factors = []
        for (a, b), cap in zip(weights, (m1, m2)):
            # (Ab+Ba)/(2 A²B²), using 1<=a_deleted,b_deleted<=cap.
            lo = (a+b)/(2*a**2*b**2)
            factors.append((lo, cap*lo))
        calibrated = (gap1/factors[0][1]-r*gap2/factors[1][0])/(1-r)
        return {"relative_lower": lower, "relative_upper": upper,
                "ordinary_ratio_calibrated_lower": calibrated, "small_field_readout": gap1,
                "large_field_readout": gap2, "three_field_audit": result["reconstructed_K"]}
    stack = np.stack(replicas)
    center = read(stack.mean(axis=0))
    leave = [read(np.delete(stack, i, axis=0).mean(axis=0)) for i in range(len(stack))]
    return {key: {"value": v, "replica_se": float(math.sqrt(len(stack)-1)*
                np.std([row[key] for row in leave]))} for key, v in center.items()}


def evaluate(side, confirmation):
    train = [HELPER["load_replica"]("free", side, i)[0] for i in HELPER["TRAIN"]]
    unit = np.mean([np.mean(x[:, :4]**2) for x in train])
    replicas = []
    for i in HELPER["HOLDOUT"]:
        group = HELPER["load_orbit"](side, i, train[0].shape[1], confirmation)
        replicas.append(PREVIOUS["one_replica"](group[:, :, :4], unit))
    return {"L": side, "long_confirmation": confirmation, "frozen_V": float(unit),
            "results": interval(replicas)}


def main():
    measures = [evaluate(k, confirmation) for k, confirmation in
                ((8, False), (8, True), (16, False), (16, True), (32, False))]
    result = {"source_strength": list(STRENGTHS), "beta_for_sampling": 0.221654626,
              "uncertainty": "joint delete-one-whole-heldout-chain; temperature and frozen physical strengths are numerical",
              "exact_cluster_test": exact_deletion_check(), "exact_free_4": exact_free_bound(),
              "free_box": measures}
    HELPER["write"](HERE.parent / "output" / "polarity-return-result.json", result)
    for row in measures:
        print(row["L"], row["long_confirmation"], row["results"]["relative_lower"])


if __name__ == "__main__":
    main()
