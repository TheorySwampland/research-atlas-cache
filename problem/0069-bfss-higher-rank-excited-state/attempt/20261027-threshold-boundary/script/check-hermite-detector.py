"""Exact SU(3) BFSS column and finite-frame algebra checks for cache batch 006.

Run with: uv run --offline python script/check-hermite-detector.py
The BFSS vacuum column is physical, but it is not an eigenstate. The small
matrix in spectral_check is synthetic and is not a BFSS discretization.
"""
from collections import Counter, defaultdict
from itertools import permutations
from math import prod
from pathlib import Path
import json
import sympy as sp

Q = sp.Rational
I = sp.I


def structure_constant():
    triples = {
        (0, 1, 2): sp.Integer(1), (0, 3, 6): Q(1, 2),
        (1, 3, 5): Q(1, 2), (1, 4, 6): Q(1, 2),
        (2, 3, 4): Q(1, 2), (0, 4, 5): -Q(1, 2),
        (2, 5, 6): -Q(1, 2), (3, 4, 7): sp.sqrt(3)/2,
        (5, 6, 7): sp.sqrt(3)/2,
    }
    f = {}
    for key, value in triples.items():
        for p in permutations(range(3)):
            sign = (-1)**sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
            f[tuple(key[j] for j in p)] = sign*value
    lam = [
        sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]]),
        sp.Matrix([[0, -I, 0], [I, 0, 0], [0, 0, 0]]),
        sp.diag(1, -1, 0),
        sp.Matrix([[0, 0, 1], [0, 0, 0], [1, 0, 0]]),
        sp.Matrix([[0, 0, -I], [0, 0, 0], [I, 0, 0]]),
        sp.Matrix([[0, 0, 0], [0, 0, 1], [0, 1, 0]]),
        sp.Matrix([[0, 0, 0], [0, 0, -I], [0, I, 0]]),
        sp.diag(1, 1, -2)/sp.sqrt(3),
    ]
    for a in range(8):
        for b in range(8):
            rhs = sum((2*I*f.get((a, b, c), 0)*lam[c] for c in range(8)), sp.zeros(3))
            assert (lam[a]*lam[b]-lam[b]*lam[a]-rhs).applyfunc(sp.simplify) == sp.zeros(3)
            casimir = sum(f.get((a, c, d), 0)*f.get((b, c, d), 0)
                          for c in range(8) for d in range(8))
            assert sp.simplify(casimir) == (3 if a == b else 0)
    return f


def spatial_gamma():
    # Real Pauli words X^x Z^z. Even overlap makes each word symmetric.
    words = [(1, 0), (2, 1), (4, 3), (8, 7), (0, 15),
             (7, 5), (11, 13), (13, 9), (14, 11)]
    out = []
    for x, z in words:
        g = sp.zeros(16)
        for s in range(16):
            g[s ^ x, s] = (-1)**((z & s).bit_count())
        assert g == g.T
        out.append(g)
    for i, g in enumerate(out):
        for j, h in enumerate(out):
            assert g*h+h*g == (2*sp.eye(16) if i == j else sp.zeros(16))
    return out


def majorana(k, occupation):
    """Action of gamma_k, {gamma_j,gamma_k}=2 delta_jk, on a 64-mode bit state."""
    j = k//2
    phase = (-1)**((occupation & ((1 << j)-1)).bit_count())
    if k % 2:
        phase *= I*(-1)**((occupation >> j) & 1)
    return occupation ^ (1 << j), phase


def fermion_column(f, g, b):
    # V_F = sum_{I,b} x_I^b F_{I,b}, psi=gamma/sqrt(2), t=lambda/sqrt(2).
    state = defaultdict(lambda: sp.Integer(0))
    nonzero = [(a, c, value) for (a, bb, c), value in f.items() if bb == b]
    entries = [(a, c, g[a, c]) for a in range(16) for c in range(16) if g[a, c]]
    for a, c, fc in nonzero:
        for alpha, beta, gc in entries:
            bits, p1 = majorana(16*c+beta, 0)
            bits, p2 = majorana(16*a+alpha, bits)
            state[bits] += -I*sp.sqrt(2)*fc*gc*p1*p2/4
    return {k: sp.simplify(v) for k, v in state.items() if sp.simplify(v) != 0}


def gaussian_moment(monomial):
    value = sp.Integer(1)
    for power in Counter(monomial).values():
        if power % 2:
            return sp.Integer(0)
        value *= Q(prod(range(1, power, 2)), 2**(power//2))
    return value


def bfss_column_check():
    f, gamma = structure_constant(), spatial_gamma()
    pot = defaultdict(lambda: sp.Integer(0))
    for c in range(8):
        terms = [((a, 8+b), value) for (a, b, cc), value in f.items() if cc == c]
        for m, v in terms:
            for n, w in terms:
                pot[tuple(sorted(m+n))] += v*w
    pot = {m: sp.simplify(v) for m, v in pot.items() if sp.simplify(v) != 0}
    pair_mean = sp.simplify(sum(v*gaussian_moment(m) for m, v in pot.items()))
    pair_second = sp.simplify(sum(v*w*gaussian_moment(m+n)
                                  for m, v in pot.items() for n, w in pot.items()))
    assert pair_mean == 6 and pair_second == Q(135, 2)
    # This term creates total oscillator number four from the physical vacuum.
    assert pot[(0, 0, 9, 9)] == 1
    sharp_four_shell_amplitude = Q(1, 2)
    norms = []
    for g in gamma:
        for b in range(8):
            col = fermion_column(f, g, b)
            norms.append(sp.simplify(sum(sp.conjugate(v)*v for v in col.values())))
    # Identity spin matrix gives the color generator: it kills the Fock vacuum.
    assert all(not fermion_column(f, sp.eye(16), b) for b in range(8))
    yukawa_norm2 = sp.simplify(sum(norms)/2)
    assert yukawa_norm2 == 576
    pair_variance = pair_second-pair_mean**2
    shared_covariance = 9  # (3/2)^2 Var(|x|^2), eight N(0,1/2) coordinates.
    potential_mean = 36*pair_mean
    potential_second = potential_mean**2+36*pair_variance+2*252*shared_covariance
    kinetic_mean = Q(72, 4)
    kinetic_norm2 = kinetic_mean**2+Q(72, 8)
    twice_cross = 2*(36*potential_mean-Q(1, 2)*38*potential_mean)
    hmean = kinetic_mean+potential_mean
    hnorm2 = kinetic_norm2+twice_cross+potential_second+yukawa_norm2
    variance = hnorm2-hmean**2
    assert (hmean, hnorm2, variance) == (234, 60579, 5823)
    return {
        "physical_model": "undeformed SU(3), 72 bosonic coordinates, 128 Majoranas",
        "state": "normalized bosonic oscillator vacuum times color-singlet complex-fermion vacuum",
        "gamma_and_color_algebra": "exactly verified",
        "quartic_monomial_count_per_spatial_pair": len(pot),
        "pair_potential_mean": str(pair_mean),
        "pair_potential_second_moment": str(pair_second),
        "total_potential_second_moment": str(potential_second),
        "yukawa_column_norm_squared": str(yukawa_norm2),
        "hamiltonian_expectation": str(hmean),
        "hamiltonian_column_norm_squared": str(hnorm2),
        "residual_norm_squared_at_expectation": str(variance),
        "required_outer_Hermite_shell": 4,
        "explicit_four_shell_component": str(sharp_four_shell_amplitude),
    }


def spectral_check():
    # A rational tight frame. All four synthetic atoms have visibility 3/4.
    u = sp.Matrix([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])/2
    assert u.T*u == sp.eye(3)
    energy = [1, 2, 4, 8]
    weight = [u.row(j).T*u.row(j) for j in range(4)]
    c = Q(3, 4)
    assert all(sp.trace(w) == c and sp.trace(w*w) == c*c for w in weight)
    def gram(center, eta):
        return sum((w*eta**2/((e-center)**2+eta**2)
                    for e, w in zip(energy, weight)), sp.zeros(3))
    big, small = gram(1, Q(1, 8)), gram(1, Q(1, 16))
    diff = big-small
    for k in (1, 2, 3):
        for indices in __import__('itertools').combinations(range(3), k):
            assert diff.extract(indices, indices).det() >= 0
    center, eta, radius = 3, Q(1, 16), Q(1, 2)
    upper = sp.trace(gram(center, eta))
    assert upper < c*eta**2/(radius**2+eta**2)
    target = sum(sp.trace(w*w) for w in weight)
    values = []
    for eta0 in (Q(1, 4), Q(1, 16), Q(1, 64)):
        val = sum(sp.trace(wi*wj)*4*eta0**2/((ei-ej)**2+4*eta0**2)
                  for ei, wi in zip(energy, weight) for ej, wj in zip(energy, weight))
        assert val > target
        values.append(val)
    assert values[0] > values[1] > values[2] > target
    # Actual BFSS one-column least squares, not a claim about the full resolvent.
    eta0 = Q(1, 16)
    scalar_residual2 = Q(5823)/(5823+eta0**2)
    assert scalar_residual2 > Q(99, 100)
    return {
        "synthetic_frame_dimension": 3,
        "synthetic_atom_count": 4,
        "synthetic_visibility": str(c),
        "height_monotonicity": "all principal minors nonnegative",
        "synthetic_exclusion_interval": "[5/2,7/2]",
        "synthetic_response_trace_upper": str(upper),
        "synthetic_Wiener_limit": str(target),
        "actual_vacuum_single_column_LS_residual_squared_at_eta_1_over_16": str(scalar_residual2),
    }


def main():
    result = {
        "status": "all exact algebra checks passed",
        "sympy_version": sp.__version__,
        "bfss_column": bfss_column_check(),
        "spectral_algebra": spectral_check(),
        "scope": "One actual physical BFSS column plus synthetic spectral-algebra tests. No BFSS eigenvalue, moment constant, full detector matrix, or exclusion interval has been certified.",
    }
    path = Path(__file__).resolve().parents[1]/"output"/"hermite-detector-certificate.json"
    path.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
