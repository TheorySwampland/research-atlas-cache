"""Verify universal norm/inertia constraints and native norms of mixed-code shells."""

from fractions import Fraction
from math import comb, log, log2, prod, sqrt
import json

import sympy as sp

from verify_ordered_transport import (
    check_small_matrix, partial_transpose, rank_counts, seed, subspaces, support,
)


def swap_check(d):
    D = d*d
    swap = sp.Matrix(D, D, lambda i, j: int(i == (j % d)*d + j//d))
    phi = sp.Matrix(D, 1, lambda i, _: int(i//d == i % d))
    A = sp.eye(D) + swap
    Z = phi*phi.T
    r = A.rank()
    assert A - partial_transpose(Z, d) == sp.eye(D)
    assert D/r <= 2
    norm_lower = 2*(D-r+sp.sqrt(D*(D-r)))/r
    assert norm_lower <= d
    assert (sp.simplify(norm_lower-d) == 0) == (d == 2)
    # The symmetric occupation basis has d diagonal rows of Schmidt
    # rank 1 and d(d-1)/2 off-diagonal rows of Schmidt rank 2.
    positive_slots = d + 3*comb(d, 2)
    negative_slots = comb(d, 2)
    assert positive_slots >= D and negative_slots == D-r
    # A real external isometry and its conjugate coincide. The next
    # check deliberately uses a complex one to test the conjugation.
    external = sp.Matrix([1, sp.I] + [0]*(d-2))/sp.sqrt(2)
    physical = sp.eye(d)[:, :2]
    left = sp.kronecker_product(external, physical)
    right = sp.kronecker_product(external.conjugate(), physical)
    a, z = left.H*A*left, right.H*Z*right
    assert a - partial_transpose(z, 2) == sp.eye(2)
    assert max(a.eigenvals()) <= 2 and max(z.eigenvals()) <= d
    # Add a residual large enough to make one eigenvalue of Gamma A'
    # nonpositive. A'=I-F/d is PSD and Z'=0.
    A_approx = sp.eye(D)-swap/d
    error = A_approx-sp.eye(D)
    assert max(abs(x) for x in error.eigenvals()) == sp.Rational(1, d)
    positives = sum(n for v, n in partial_transpose(A_approx, d).eigenvals().items()
                    if v > 0)
    assert positives == D-1 == (1-sp.Rational(1, d*d))*D
    return {"dimension": D, "rank_A": r, "norm_Z": d,
            "universal_norm_Z_lower": str(norm_lower),
            "rank_Z_negative_slots": negative_slots,
            "perturbed_positive_inertia": positives}


def mixed_ensemble(alphabets):
    Q = prod(alphabets)
    bits = Q.bit_length()-1
    n = len(alphabets)
    counts = subspaces(bits)
    lamb = prod(Fraction(q+1, q) for q in alphabets)
    corr = prod(Fraction(q*q-q+2, q*q) for q in alphabets)
    cross = prod(1 + Fraction((q-1)**2, 2*q) for q in alphabets)
    word_norm = [prod(Fraction(q, q-1) for i, q in enumerate(alphabets)
                      if support(word, alphabets) & (1 << i)) for word in range(Q)]
    rates = []
    for k in range(bits+1):
        samples = []
        for code in counts:
            if len(code) == 2**k:
                a, z = rank_counts(alphabets, code)
                samples.append((a, z, sum(word_norm[word] for word in code if word)))
        bounds = (Q*(lamb+2**(bits-k)*corr), 2**(n+k)*cross, 2**k*lamb)
        actual = [Fraction(sum(s[j] for s in samples), len(samples)) for j in range(3)]
        assert all(x <= y for x, y in zip(actual, bounds))
        assert any(all(x <= 4*y for x, y in zip(s, bounds)) for s in samples)
        rates.append({"code_bits": k, "code_count": len(samples),
                      "mean_native_crossed_norm": str(actual[-1]),
                      "native_crossed_norm_bound": str(bounds[-1])})
    return {"alphabet": alphabets, "rate_checks": rates}


def constants():
    a, b = log2(3/2), log2(6/5)
    g = lambda t: (1+t**1.5)**(2/3)
    lam = lambda q: log2(1+1/q)
    beta = lambda q: -log2(1-1/q+2/q**2)
    def holder(C, slope):
        v = slope/(1+C)
        return (1+C)*(1-(1-v**3)**(1/3))
    C = log2(7/4)/b
    creation = holder(C, 1+C*a)
    crossed = 2+a-g(1)
    dmax = 2**(-1/3)
    derivative_min = 1+a-dmax+log2(35/24)/b*(a-dmax)
    assert derivative_min > 0 and g(1) > 1+a
    assert 2-g(1) < creation < .498247 and crossed < .997562
    assert (2/3)*(1+.5**1.5)**(-1/3) > .6
    assert lam(4) < .6*sqrt(.3) and lam(8) < .6*sqrt(.12)
    mid_uncorrected = 1-g(.3)+(2-beta(4))*.3
    C_mid = (1+beta(4)-beta(8))/(lam(4)-lam(8))
    mid_corrected = holder(C_mid, 2-beta(4)+C_mid*lam(4))
    assert mid_uncorrected < .44 and mid_corrected < .366 and .3*lam(4) < .097
    small = .12*log2(5/sqrt(.12))
    assert small < .463 and 2/(5*log(2)) < .578
    return {"native_creation_upper_exponent": creation,
            "native_crossed_upper_exponent": crossed,
            "crossed_rank_upper_exponent": 4-g(1)-log2(8/5),
            "crossed_norm_derivative_lower_bound": derivative_min,
            "middle_uncorrected_creation_upper": mid_uncorrected,
            "middle_corrected_creation_upper": mid_corrected,
            "small_shell_block_bit_fraction_upper": small,
            "balanced_universal_norm_lower_exponent": 2-g(1),
            "balanced_rms_schmidt_lower_exponent": 1-2**(-1/3)}


def wick_check():
    # Label three species by doubled energies, including a degeneracy at 3.
    weights = (1, 3, 3)
    def occupants(E):
        return [(a, b, c) for c in range(E//3+1) for b in range((E-3*c)//3+1)
                for a in [E-3*b-3*c]]
    L, e = 6, 3
    left, right, out = (occupants(E) for E in (L, e, L+e))
    create = sp.zeros(len(out), len(left)*len(right))
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            combined = tuple(x+y for x, y in zip(a, b))
            count = prod(comb(n, k) for n, k in zip(combined, b))
            create[out.index(combined), i*len(right)+j] = sp.sqrt(count)
    rows = create*create.T
    assert rows.is_diagonal()
    for i, n in enumerate(out):
        assert sum(x*y for x, y in zip(n, weights)) == L+e
        assert rows[i, i] <= sum(comb(sum(n), j) for j in range(e+1))
    A = create.T*create
    Z = partial_transpose(A, len(right))-sp.eye(A.rows)
    assert all(x >= 0 for x in Z.eigenvals())
    assert max(Z.eigenvals()) <= len(right)*max(rows.diagonal())
    return {"doubled_energies": [L, e], "native_creation_norm": int(max(rows.diagonal())),
            "physical_dimension": len(right)}


if __name__ == "__main__":
    matrix_example = check_small_matrix({q: seed(q) for q in (2, 4)})
    print(json.dumps({"status": "pass", "swap": [swap_check(d) for d in (2, 3, 4)],
                      "mixed_matrix_ranks": matrix_example,
                      "mixed_ensemble": [mixed_ensemble(q) for q in
                                         ((2, 4), (4,), (8,), (2, 2), (4, 4))],
                      "wick_row_bound": wick_check(), "shell_exponent": constants()},
                     indent=2))

