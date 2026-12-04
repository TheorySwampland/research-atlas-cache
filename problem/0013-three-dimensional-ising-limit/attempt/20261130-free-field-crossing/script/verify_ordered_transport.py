"""Check the mixed binary-code transport construction with exact ranks."""

from fractions import Fraction
from itertools import product
import json
from math import log, log2, prod

import sympy as sp


def partial_transpose(matrix, physical_dim):
    return sp.Matrix(matrix.rows, matrix.cols, lambda i, j: matrix[
        j // physical_dim * physical_dim + i % physical_dim,
        i // physical_dim * physical_dim + j % physical_dim])


def seed(q):
    create = sp.zeros(q + 1, 2*q)
    remove = sp.zeros(q - 1, 2*q)
    for k in range(q):
        for i, n in enumerate((k, q-1-k)):
            col = 2*k + i
            create[k + (i == 0), col] = sp.sqrt(n+1)
            if n:
                remove[k - (i == 0), col] = sp.sqrt(n)
    A, G = create.T * create, remove.T * remove
    assert create * create.T == q * sp.eye(q+1)
    assert remove * remove.T == q * sp.eye(q-1)
    assert A - partial_transpose(G, 2) == sp.eye(2*q)
    assert A.rank() == q+1 and G.rank() == q-1
    return (A - sp.eye(2*q))/(q-1), G/(q-1)


def subspaces(bits):
    spaces = {frozenset({0})}
    for word in range(1, 1 << bits):
        spaces |= {space | {u ^ word for u in space}
                   for space in spaces if word not in space}
    return spaces


def support(word, alphabets):
    result = 0
    for i, q in enumerate(alphabets):
        word, value = divmod(word, q)
        if value:
            result |= 1 << i
    return result


def rank_counts(alphabets, code):
    group_size = prod(alphabets)
    supports_dual = {support(v, alphabets) for v in range(group_size)
                     if all((v & u).bit_count() % 2 == 0 for u in code)}
    supports_primal = {support(u, alphabets) for u in code if u}

    def dimension(mask):
        return prod(q-1 if mask & (1 << i) else q+1
                    for i, q in enumerate(alphabets))

    rank_A = sum(dimension(mask) for mask in supports_dual)
    rank_Z = sum(dimension(mask) for mask in range(1 << len(alphabets))
                 if any((mask & marked) == marked for marked in supports_primal))
    return rank_A, rank_Z


def check_small_matrix(seeds):
    alphabets = (2, 4)
    code = {0, 3, 5, 6}
    ext = list(product(range(2), range(4)))
    phys = list(product(range(2), repeat=2))
    # Local tensor order interlaces external and physical factors.
    reindex = [(2*x[0]+y[0])*8 + 2*x[1]+y[1] for x in ext for y in phys]
    A, Z = sp.zeros(32), sp.zeros(32)
    for u in code:
        mask = support(u, alphabets)
        factors = []
        crossed = []
        for i, q in enumerate(alphabets):
            B, G = seeds[q]
            factors.append(B if mask & (1 << i) else sp.eye(2*q))
            crossed.append(G if mask & (1 << i) else sp.eye(2*q))
        A += sp.kronecker_product(*factors).extract(reindex, reindex)
        if u:
            Z += sp.kronecker_product(*crossed).extract(reindex, reindex)
    assert A - partial_transpose(Z, 4) == sp.eye(32)
    ranks = rank_counts(alphabets, code)
    assert (A.rank(), Z.rank()) == ranks
    for gram in (A, Z):
        assert all(value.is_nonnegative for value in gram.eigenvals())
    assert max(A.eigenvals()) == len(code)
    largest_Z = sum(prod(Fraction(q, q-1) for i, q in enumerate(alphabets)
                         if support(u, alphabets) & (1 << i)) for u in code if u)
    assert max(Z.eigenvals()) == largest_Z
    return ranks


def check_random_bounds():
    alphabets = (2, 4)
    spaces = subspaces(3)
    assert len(spaces) == 16
    summary = []
    for k in range(4):
        ranks = [rank_counts(alphabets, code) for code in spaces if len(code) == 2**k]
        a = Fraction(sum(x for x, _ in ranks), len(ranks))
        z = Fraction(sum(x for _, x in ranks), len(ranks))
        assert a <= 15 + Fraction(32 * 7, (2**k) * 4)
        assert z <= Fraction(32 * (2**k) * 5 * 17, 8 * 4 * 8)
        summary.append({"code_bits": k, "codes": len(ranks),
                        "exact_mean_first_rank": str(a), "exact_mean_crossed_rank": str(z)})
    return summary


def shell_dimensions(ceiling):
    counts = [1] + [0]*ceiling
    for odd in range(1, ceiling+1, 2):
        for _ in range(odd):
            for n in range(odd, ceiling+1):
                counts[n] += counts[n-odd]
    return counts


def main():
    seeds = {q: seed(q) for q in (2, 4, 5, 6)}
    matrix_ranks = check_small_matrix(seeds)
    ensemble = check_random_bounds()
    counts = shell_dimensions(12)
    ext, phys, capacity = counts[7], counts[5], counts[12]
    assert (ext, phys, capacity) == (22, 9, 210)
    alphabets = (2, 2, 2, 4)
    assert prod(alphabets) >= ext and 2**len(alphabets) >= phys
    code = {0, 7, 10, 13, 17, 22, 27, 28}
    assert all(x ^ y in code for x in code for y in code)
    padded_ranks = rank_counts(alphabets, code)
    assert padded_ranks == (162, 116)
    assert padded_ranks[0] <= capacity and padded_ranks[1] < ext*phys
    ell, v = log2(5/4), log2(119/32)
    b = 2+2*ell-v
    kappa = 1-ell+v-(1-b**3)**(1/3)
    assert 0 < b < 1 and 1.73905 < kappa < 1.739057
    assert 2**(2/3) > log2(3) and log2(9/5) > 2**(-1/3)
    assert (2/3)*(1+2**(-1.5))**(-1/3) > 0.6
    assert 2*2**(-1/0.3)/log(2) < 0.53 * 0.3**0.5
    assert log2(5/4) < 0.6*0.3**0.5
    # Round two low-shell factors for m=19, n=4; the exact native
    # dimensions and largest eigenvalues are products of local ones.
    low_sizes = (4, 5)
    assert 19 <= prod(low_sizes) <= 19 * Fraction(5, 4)
    assert prod(q+1 for q in low_sizes) == 30
    print(json.dumps({"status": "pass", "mixed_positive_matrix": {
        "dimension": 32, "code": [0, 3, 5, 6], "native_ranks": matrix_ranks},
        "random_ensemble": ensemble, "finite_shell_embedding": {
        "external_energy": "7/2", "physical_energy": "5/2", "output_energy": 6,
        "external_dimension": ext, "physical_dimension": phys, "output_capacity": capacity,
        "padded_verified_ranks": padded_ranks,
        "rank_upper_bounds_after_coordinate_compression": padded_ranks},
        "auxiliary_oscillator_dimensions": sorted(seeds),
        "asymptotic_upper_coefficient": kappa,
        "first_and_crossed_norm_upper_exponents": [1, 3-2**(2/3)]}, indent=2))


if __name__ == "__main__":
    main()
