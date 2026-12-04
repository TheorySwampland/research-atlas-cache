"""Exact checks of partial-swap compression and Bell tilting; run with uv."""
from fractions import Fraction
from itertools import combinations
import json
from math import log2

import sympy as sp


def character(u, v):
    return (-1)**((u & v).bit_count())


# Autocorrelations of arbitrary word sets give nonnegative coefficients
# and nonnegative swap eigenvalues. Check all Fourier marginals from
# three-bit subsets including nonlinear and nonaffine supports.
marginals = 0
weighted_sets = 0
for size in range(1, 9):
    for B in combinations(range(8), size):
        weighted_sets += 1
        weights = [Fraction(sum((b ^ u) in B for b in B), size) for u in range(8)]
        eigen = [sum(weights[u]*character(u, s) for u in range(8)) for s in range(8)]
        assert min(eigen) >= 0 and max(eigen) == size
        for T in range(8):
            z = sum((1 << u.bit_count())*weights[u]
                    for u in range(1, 8) if (u & T) == u)
            if z != 0:
                continue
            for v in range(8):
                if (v & T) == v:
                    assert sum(eigen[s] for s in range(8) if (s & T) == v) == (
                        1 << (3-T.bit_count()))
                    marginals += 1
            assert size <= 1 << (3-T.bit_count())


def partial_transpose(a, ext_dim, phys_dim):
    return sp.Matrix(ext_dim*phys_dim, ext_dim*phys_dim, lambda k, l:
                     a[(l//phys_dim)*phys_dim + k % phys_dim,
                       (k//phys_dim)*phys_dim + l % phys_dim])


def swap_mask(bits, u):
    dim = 1 << bits
    return sp.Matrix(dim**2, dim**2, lambda k, l:
                     int((k//dim, k % dim) == (
                         (l//dim & ~u) | (l % dim & u),
                         (l % dim & ~u) | (l//dim & u))))


def kraus_depolarize(matrix, gamma):
    # Random Pauli formula for D_gamma^tensor 2.
    pauli = [sp.eye(2), sp.Matrix([[0, 1], [1, 0]]),
             sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.diag(1, -1)]
    weights = [(1+3*gamma)/4] + [(1-gamma)/4]*3
    out = sp.zeros(4)
    for u, wu in zip(pauli, weights):
        for v, wv in zip(pauli, weights):
            operator = sp.kronecker_product(u, v)
            out += wu*wv*operator*matrix*operator.H
    return out


N = 4
I = sp.eye(16)
F = [swap_mask(2, u) for u in range(4)]
Bell = [partial_transpose(F[1 << j], 4, 4)/2 for j in range(2)]
assert all(P*P == P and P.rank() == 4 for P in Bell)
flags = {}
for mask in range(4):
    flag = sp.eye(16)
    for j in range(2):
        flag *= Bell[j] if mask & (1 << j) else I-Bell[j]
    flags[mask] = flag
assert sum(flags.values(), sp.zeros(16)) == I

# These bases use non-real vectors entangled across sites within a leg.
vx = sp.Matrix([[1,0,0],[0,1,1],[0,1,-1],[sp.I,0,0]])/sp.sqrt(2)
vy = sp.Matrix([[1,0],[0,1],[0,-sp.I],[1,0]])/sp.sqrt(2)
assert vx.H*vx == sp.eye(3) and vy.H*vy == sp.eye(2)
Ux = sp.kronecker_product(vx, vy)
Uz = sp.kronecker_product(vx.conjugate(), vy)
Q = Uz*Uz.H
A = I + (F[1]+F[2])/2
Z = partial_transpose(A-I, 4, 4)
Ar, Zr = (Ux.H*A*Ux).applyfunc(sp.simplify), (Uz.H*Z*Uz).applyfunc(sp.simplify)
assert Ar-partial_transpose(Zr, 3, 2) == sp.eye(6)
assert Ar.is_positive_semidefinite and Zr.is_positive_semidefinite
assert Ar.rank() * 2 >= 6 and Ar.trace() >= 6
for swap in F:
    assert sp.simplify(sp.trace(Ux.H*swap*Ux)) >= 0
# Here Rn=log2||A||=1, forcing every |T|>1 sector into support.
forced = flags[3]
assert Z-2*forced == flags[1]+flags[2]
assert Zr.rank() >= (Q*forced*Q).rank() >= sp.simplify(sp.trace(Q*forced*Q))

gamma = sp.Rational(1, 2)
q = (1+3*gamma)/4
rho = I
for P in Bell:
    rho *= q*P+(1-q)*(I-P)/3
px, py = vx*vx.H, vy*vy.H
mass = sp.simplify(sp.trace(Q*rho))
assert mass == sp.simplify(sp.trace(py*kraus_depolarize(px, gamma))/4)
assert mass >= (sp.Rational(3, 4)*sp.Rational(1, 2))**2
assert mass == sum(q**k*((1-q)/3)**(2-k)*sp.simplify(sp.trace(Q*flags[T]))
                   for T in flags for k in [T.bit_count()])


def entropy_cost(x):
    return x*log2(4*x)+(1-x)*log2(4*(1-x)/3)


lo, hi = 0.0, 0.75
for _ in range(60):
    mid = (lo+hi)/2
    if mid < entropy_cost(1-mid):
        lo = mid
    else:
        hi = mid
common_floor = 2-hi
fixed_floor = 2-entropy_cost(2**(2/3)-1)
assert 1.6015547 < common_floor < 1.6015548
assert 1.6317988 < fixed_floor < 1.6317990
print(json.dumps({
    "status": "pass", "weighted_swap_fixtures": weighted_sets,
    "uniform_marginal_values": marginals, "complex_compressed_ranks": [Ar.rank(), Zr.rank()],
    "bell_tilt_probability": str(mass),
    "finite_reverse_holder_lower_bound": str((sp.Rational(3,4)/2)**2),
    "common_exponent_lower_bound": common_floor, "physical_first_exponent_crossed_floor": fixed_floor
}, indent=2))
