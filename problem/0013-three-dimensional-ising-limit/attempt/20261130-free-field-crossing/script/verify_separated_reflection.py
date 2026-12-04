"""Exact two-plane Wick and bond-response test on a 3x3x6 periodic cylinder."""

from fractions import Fraction
import json

import numpy as np
from sympy import prevprime
from threadpoolctl import threadpool_limits


WIDTH = 3
LAYERS = 6
SIZE = 2**(WIDTH**2)
PACKET_PAIRS = [
    ("x", "x"), ("x", "mx"), ("x", "y"), ("sum", "one"),
    ("sum", "sum"), ("sum", "even"), ("even", "even"),
    ("Q", "Q"), ("Q", "odd"), ("odd", "odd"), ("px", "py"),
]


def insertion_data():
    def index(x, y):
        return x % WIDTH + WIDTH * (y % WIDTH)
    states = np.arange(SIZE)
    spin = 1-2*((states[:, None] >> np.arange(WIDTH**2)) & 1)
    edges = [(index(x, y), index(x+dx, y+dy)) for x in range(WIDTH)
             for y in range(WIDTH) for dx, dy in ((1, 0), (0, 1))]
    equal = sum(spin[:, a] == spin[:, b] for a, b in edges)
    assert np.all(equal % 2 == 0)
    ham = np.array([i.bit_count() for i in range(SIZE)])
    vertical_equal = WIDTH**2 - ham[states[:, None] ^ states[None, :]]
    def two_depth(v):
        return v[:, None]+v[None, :]
    x, mx, y, my = [spin[:, index(i, j)] for i, j in
                     [(1, 0), (-1, 0), (0, 1), (0, -1)]]
    px, py = two_depth(x)*two_depth(mx), two_depth(y)*two_depth(my)
    ex, ey = two_depth(x*mx), two_depth(y*my)
    obs = {"x": two_depth(x), "mx": two_depth(mx), "y": two_depth(y),
           "one": np.ones_like(px), "px": px, "py": py, "sum": px+py,
           "Q": px-py, "even": ex+ey, "odd": ex-ey}
    assert all(np.array_equal(A, A.T) for A in obs.values())
    assert np.any(obs["sum"] != obs["even"]) and np.any(obs["Q"] != obs["odd"])
    return equal, vertical_equal, obs


def exact_traces(horizontal, vertical):
    equal, vertical_equal, observables = insertion_data()
    # The horizontal equal-edge count is even. H^(1/2)KH^(1/2) is an
    # integer matrix for these integer equal-spin/unequal-spin ratios.
    # For six layers: Z <= 512^6 (h^18 v^9)^6; |insertions| <= 8 each.
    raw_bound = 64*(SIZE*horizontal**18*vertical**9)**LAYERS
    modulus, combined, p = 1, {}, 2**19
    while modulus <= 2*raw_bound:
        p = int(prevprime(p))
        assert SIZE*(p-1)**2 < 2**53 and SIZE**2*(p-1) < 2**53
        diag = np.asarray([pow(horizontal, int(k)//2, p) for k in equal])
        ku = np.asarray([pow(vertical, k, p) for k in range(WIDTH**2+1)])
        T = (((diag[:, None]*ku[vertical_equal]) % p)*diag[None, :]) % p
        T = T.astype(np.float64)
        powers = {1: T}
        for n in range(2, LAYERS//2+1):
            powers[n] = (powers[n-1] @ T) % p
        matrices = {key: (T*obs) % p for key, obs in observables.items()}
        residues = {}
        # Hermitian, real two-depth insertions, separated by s transfer links.
        # Trace(M_U T^s M_V T^(4-s)). Every matrix dot product is an
        # exact integral binary64 operation by the bound on p above.
        for s in (1, 2):
            other = LAYERS-2-s
            left_matrices = {}
            for a, b in [("one", "one")] + PACKET_PAIRS:
                if a not in left_matrices:
                    left_matrices[a] = (((powers[other] @ matrices[a]) % p)
                                        @ powers[s]) % p
                residues[s, a, b] = int(((left_matrices[a] * matrices[b].T) % p).sum()) % p
        inverse = pow(modulus, -1, p)
        for key, residue in residues.items():
            old = combined.get(key, 0)
            combined[key] = old + modulus * (((residue-old)*inverse) % p)
        modulus *= p
    for key in combined:
        if combined[key] > modulus//2:
            combined[key] -= modulus
        assert abs(combined[key]) <= raw_bound
    assert combined[1, "one", "one"] == combined[2, "one", "one"] > 0
    Z = combined[1, "one", "one"]
    return {key: Fraction(value, Z) for key, value in combined.items()}


def check(horizontal, vertical):
    H = exact_traces(horizontal, vertical)
    assert H[1, "sum", "one"] == H[2, "sum", "one"]
    p = H[1, "sum", "one"]/2
    plane = {}
    for s in (1, 2):
        g0, g2, gd = (H[s, "x", z] for z in ("x", "mx", "y"))
        q, c = H[s, "Q", "Q"], H[s, "sum", "sum"]-4*p*p
        W = p*p+2*gd*gd
        dp = W-H[s, "px", "py"]
        da = g0*g0+g2*g2-(c+q)/4
        Wc = 2*(g0*g0+g2*g2+2*gd*gd)
        assert 0 < dp == 2*gd*gd+(q-c)/4 and da > 0
        assert Wc-c == 2*(dp+da)
        plane[s] = (gd, W, Wc, dp, da, q, c)
    gd, W, _, dp, _, q, c = plane[2]
    _, _, Wc0, dp0, da0, _, c0 = plane[1]
    R, h = H[2, "Q", "odd"], H[2, "odd", "odd"]
    w = H[1, "sum", "even"]-H[2, "sum", "even"]
    j = H[1, "even", "even"]-H[2, "even", "even"]
    assert h > 0 and j > 0 and R != 0 and w != 0
    qp, cp = R*R/h, w*w/j
    assert 0 < qp <= q and 0 < cp <= c0-c
    signed = (2*gd*gd+(qp-Wc0+cp)/4)/W
    oracle = (2*gd*gd+(q-Wc0+c0-c)/4)/W
    assert oracle == (dp-(da0+dp0)/2)/W
    assert signed <= oracle <= dp/W
    if (horizontal, vertical) == (2, 2):
        assert signed < oracle < 0 < dp/W
        assert qp/q > Fraction(994, 1000) and cp/(c0-c) > Fraction(988, 1000)
    def value(x):
        return {"rational": str(x), "decimal": round(float(x), 10)}
    return {"horizontal_equal_spin_weight": horizontal, "vertical_equal_spin_weight": vertical,
            "packet_weights_on_adjacent_depths": [1, 1], "facing_layer_gaps": [1, 2],
            "cross_plane_bond_odd_projection_fraction": value(qp/q),
            "difference_form_even_bond_projection_fraction": value(cp/(c0-c)),
            "signed_certificate_over_W": value(signed),
            "all_observable_ceiling_over_W": value(oracle),
            "true_perpendicular_deficit_over_W_at_gap_2": value(dp/W),
            "gap_1_average_deficit_over_gap_2_W": value((da0+dp0)/(2*W))}


if __name__ == "__main__":
    with threadpool_limits(limits=1, user_api="blas"):
        result = check(2, 2)
    print(json.dumps({"status": "pass", "geometry": "3x3x6 fully periodic ferromagnetic Ising model",
                      "calculation": "integer transfer traces via exact modular products and CRT",
                      "model": result}, indent=2))

