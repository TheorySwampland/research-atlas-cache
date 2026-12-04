"""Exact finite erasure-rank checks and asymptotic branch values."""

from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import combinations, product
from math import comb, log2
import json

import numpy as np


def subspaces(n, k):
    """Enumerate binary subspaces by their unique reduced echelon basis."""
    for pivots in combinations(range(n), k):
        free = [(row, col) for row, pivot in enumerate(pivots)
                for col in range(pivot + 1, n) if col not in pivots]
        for mask in range(1 << len(free)):
            rows = [1 << pivot for pivot in pivots]
            for index, (row, col) in enumerate(free):
                if mask & (1 << index):
                    rows[row] |= 1 << col
            span = [0]
            for row in rows:
                span.extend([u ^ row for u in span])
            yield span


def zero_intersection(n, k, weight):
    if weight + k > n:
        return Fraction(0)
    result = Fraction(1)
    for i in range(k):
        result *= Fraction(2**n - 2**(weight + i), 2**n - 2**i)
    return result


def prefix_lower_bounds(n, k):
    """Integer ambiguity rank floors from choosing one suffix word per prefix."""
    m = min(2*k, n)
    lower = []
    for s in range(1, k+1):
        t = m-k+s
        suffix_weight = (n-m)*2**(s-1) // (2**s-1)
        lower.append(comb(m, t)*3**(m-t)*4**(n-m-suffix_weight))
    return lower


def exact_ensemble(n, k):
    flags = range(2**n)
    multiplicities = [3**(n - flag.bit_count()) for flag in flags]
    single_words = Counter()
    fail_counts = [0] * (n + 1)
    total_collision = total_rank = total_union = total_create = count = 0
    deterministic_floor = max(prefix_lower_bounds(n, k), default=0)
    for span in subspaces(n, k):
        count += 1
        words = span[1:]
        single_words.update(words)
        union = sum(4**(n - u.bit_count()) for u in words)
        total_union += union
        total_create += sum(2**(2*n - u.bit_count() - k) for u in span)
        rank = collision = count_by_flags = 0
        for flag, multiplicity in zip(flags, multiplicities):
            copies = sum(u & flag == u for u in words)
            if copies:
                rank += multiplicity
                fail_counts[flag.bit_count()] += 1
            count_by_flags += copies * multiplicity
            collision += comb(copies, 2) * multiplicity
        assert rank >= deterministic_floor
        assert count_by_flags == union
        assert 0 <= union - rank <= collision
        total_rank += rank
        total_collision += collision

    lam = Fraction(2**k - 1, 2**n - 1)
    lam2 = lam * Fraction(2**k - 2, 2**n - 2) if n > 1 else 0
    assert all(single_words[u] == count * lam for u in range(1, 2**n))
    assert lam2 <= lam**2
    assert total_union == count * lam * (5**n - 4**n)
    assert total_create == count * Fraction(4**n, 2**k) * (
        1 + lam * (Fraction(3, 2)**n - 1))
    collision_pred = 0
    for t in range(n + 1):
        assert fail_counts[t] == count * comb(n, t) * (1 - zero_intersection(n, k, t))
        collision_pred += comb(n, t) * 3**(n-t) * comb(2**t - 1, 2) * lam2
    assert total_collision == count * collision_pred
    assert total_rank == sum(value * 3**(n - t) for t, value in enumerate(fail_counts))
    return count


def compression_check():
    n, k = 4, 2
    p, tilt = Fraction(1, 4), Fraction(2, 5)
    x_leg = [0, 1, 4, 5, 6, 11, 14, 15]
    y_leg = [0, 2, 4, 5, 7, 9, 10, 11, 13, 14, 15]
    all_bits = 2**n - 1
    flags = range(2**n)
    weights = []
    cylinder_weights = []
    for flag in flags:
        trace = Fraction(0)
        cylinder_trace = Fraction(0)
        for x in x_leg:
            for y in y_leg:
                match = all_bits ^ (x ^ y)
                if flag & match == flag:
                    trace += Fraction(1, 2**match.bit_count())
        for x in range(2**(n-1)):
            for y in range(2**(n-1)):
                match = all_bits ^ (x ^ y)
                if flag & match == flag:
                    cylinder_trace += Fraction(1, 2**match.bit_count())
        multiplicity = 3**(n - flag.bit_count())
        cylinder_weights.append(cylinder_trace / multiplicity)
        weights.append(trace / multiplicity)
    assert set(cylinder_weights) == {Fraction(1, 2), Fraction(1, 6)}
    assert all(0 <= w <= 1 for w in weights)

    def flag_mass(prob, flag):
        return prob**flag.bit_count() * (1 - prob)**(n - flag.bit_count())

    weighted_p = [flag_mass(p, flag) * w for flag, w in zip(flags, weights)]
    tilted = sum(flag_mass(tilt, flag) * w for flag, w in zip(flags, weights))
    density = Fraction(len(x_leg) * len(y_leg), 4**n)
    assert sum(weighted_p) == density
    assert tilted**4 >= density**5
    u_weight = [
        sum(w for flag, w in zip(flags, weighted_p) if u & flag == u) for u in flags
    ]
    assert all(w <= p**u.bit_count() for u, w in enumerate(u_weight))
    assert sum(u_weight[1:]) == (1+p)**n * tilted - density
    total_weight = count = 0
    for span in subspaces(n, k):
        words = span[1:]
        count += 1
        union = sum(u_weight[u] for u in words)
        total_weight += union
        ambiguity = pairs = 0
        for flag, w in zip(flags, weighted_p):
            copies = sum(u & flag == u for u in words)
            ambiguity += w * bool(copies)
            pairs += w * comb(copies, 2)
        assert 0 <= union - ambiguity <= pairs
    lam = Fraction(2**k - 1, 2**n - 1)
    assert total_weight == count * lam * sum(u_weight[1:])
    return {"ambient_qubits": n, "leg_dimensions": [len(x_leg), len(y_leg)],
            "unbiased_mass": str(density), "tilted_mass": str(tilted),
            "code_count": count, "dyadic_cylinder_minimum_flag_mass": str(min(cylinder_weights))}


def adaptive_projection_check():
    """Compare Pauli flags, reductions and shortening on complex projected legs."""
    n, dim = 3, 8
    eye = np.eye(2)
    paulis = [eye, np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]),
              np.diag([1, -1])]
    states = []
    for labels in product(range(4), repeat=n):
        unitary = np.kron(np.kron(paulis[labels[0]], paulis[labels[1]]), paulis[labels[2]])
        mask = sum(1 << (n-i-1) for i, label in enumerate(labels) if label)
        vector = unitary.T.reshape(-1) / dim**0.5
        states.append((mask, unitary, vector))
    rng = np.random.default_rng(132147)

    def random_projection(size, rank):
        q, _ = np.linalg.qr(rng.normal(size=(size, rank)) + 1j*rng.normal(size=(size, rank)))
        return q @ q.conj().T

    def reduction(matrix, u):
        keep = [i for i in range(n) if u & (1 << (n-i-1))]
        discard = [i for i in range(n) if i not in keep]
        order = keep + discard + [n+i for i in keep] + [n+i for i in discard]
        du, dv = 2**len(keep), 2**len(discard)
        tensor = matrix.reshape([2]*(2*n)).transpose(order).reshape(du, dv, du, dv)
        return tensor.trace(axis1=1, axis2=3)/dim

    dense = (random_projection(dim, 4), random_projection(dim, 3))
    core = random_projection(4, 3)
    orthogonal = (np.kron(np.diag([1, 0]), core), np.kron(np.diag([0, 1]), core))
    largest_error = 0.0
    shortened_cases = 0
    for px, py in [dense, orthogonal]:
        def overlap(u):
            return (np.trace(px @ u @ py @ u.conj().T)/dim).real
        noise = 0.4
        pauli_mean = sum((noise/4)**mask.bit_count()*(1-3*noise/4)**(n-mask.bit_count())
                         * overlap(u) for mask, u, _ in states)
        density = (np.trace(px)*np.trace(py)).real/dim**2
        assert pauli_mean >= density**(1/noise) - 1e-12
        short = [(mask, u) for mask, u, _ in states if mask.bit_count() <= 1]
        j, translate = max(short, key=lambda entry: overlap(entry[1]))
        if px is orthogonal[0]:
            assert abs(overlap(np.eye(dim))) < 1e-12 and j == 4
        aligned = translate @ py @ translate.conj().T
        beta = overlap(translate)
        q = np.kron(px.conj(), py)
        q_aligned = np.kron(px.conj(), aligned)
        original = []
        selected = []
        for mask, u, v in states:
            original.append((v.conj() @ q @ v).real)
            selected.append((v.conj() @ q_aligned @ v).real)
            choi = (np.trace(aligned @ u @ px @ u.conj().T)/dim).real
            largest_error = max(largest_error, abs(selected[-1]-choi))
        for word in range(dim):
            eligible = [selected[i] for i, (mask, _, _) in enumerate(states) if not word & mask]
            rho_p, rho_s = reduction(px, word), reduction(aligned, word)
            retained = (2**word.bit_count()*np.trace(rho_p @ rho_s)).real
            largest_error = max(largest_error, abs(sum(eligible)/len(eligible) - retained))
            assert retained >= beta**2 - 1e-12
        for k in range(n+1):
            for span in subspaces(n, k):
                words = span[1:]
                shortened = [word for word in words if not word & j]
                h = [sum(not word & mask for word in words) for mask, _, _ in states]
                hs = [sum(not word & mask for word in shortened) for mask, _, _ in states]
                original_short = sum(x for x, count in zip(original, hs) if count)/dim**2
                aligned_short = sum(x for x, count in zip(selected, hs) if count)/dim**2
                largest_error = max(largest_error, abs(original_short - aligned_short))
                loss = sum(count-bool(count) for count in h) / dim**2
                union = sum(4.0**(-word.bit_count()) for word in shortened)
                assert original_short >= beta**2*union-loss-1e-12
                shortened_cases += 1
        # Tr(Q_A P_sym)/3^n is the Choi overlap of product depolarizing noise gamma=1/3.
        swap = np.eye(4)[[0, 2, 1, 3]]
        symmetric = (np.eye(4)+swap)/2
        grouped = np.kron(np.kron(symmetric, symmetric), symmetric).reshape([2]*(4*n))
        order = [2*i for i in range(n)] + [2*i+1 for i in range(n)]
        grouped = grouped.transpose(order + [x+2*n for x in order]).reshape(dim**2, dim**2)
        create = (np.trace(np.kron(px, py) @ grouped)/3**n).real
        depolarized = sum((1/6)**mask.bit_count()*(1/2)**(n-mask.bit_count())
                          * overlap(u) for mask, u, _ in states)
        largest_error = max(largest_error, abs(create - depolarized))
        assert create >= density**1.5-1e-12
    assert largest_error < 1e-12
    return {"qubits_per_leg": n, "projection_pairs": 2, "code_pair_checks": shortened_cases,
            "alignment_of_disjoint_legs": "one-site Pauli flip",
            "tolerance": "1e-12"}


def h(x):
    return -x*log2(x) - (1-x)*log2(1-x)


def distance(rate):
    lo, hi = 0.0, 0.5
    for _ in range(70):
        mid = (lo+hi)/2
        if h(mid) < 1-rate:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def exponent(rate):
    if rate < 1-h(0.2):
        return 2*distance(rate)
    if rate < 0.6:
        return 1-rate-log2(1.25)
    if rate < 0.75:
        x = 1-rate
        return x*log2(x/0.25) + (1-x)*log2((1-x)/0.75)
    return 0


def mean_to_union_ratio(n, k):
    """High-precision finite mean from the Gaussian-binomial formula."""
    with localcontext() as ctx:
        ctx.prec = n + 25
        two = Decimal(2)
        avoid = Decimal(1)
        rank = Decimal(0)
        for t in range(n + 1):
            rank += comb(n, t)*3**(n-t) * (1-avoid)
            if t < n and t <= n-k:
                avoid *= (1 - two**(k+t-n)) / (1 - two**(t-n))
        mean_union = (5**n-4**n) * (two**k-1)/(two**n-1)
        assert 0 < rank <= mean_union
        return format(rank/mean_union, ".26g")


def main():
    exhaustive = {str(n): sum(exact_ensemble(n, k) for k in range(n+1))
                  for n in range(1, 7)}
    assert exhaustive["6"] == 2825
    a = 2**(2/3)
    physical = 2-a
    symmetric = log2(8/5)/2
    expurgated = 1-h(0.2)
    assert expurgated < symmetric < physical < 1-log2(1.5) < 0.6
    assert abs(2-exponent(physical) - (3-a+log2(1.25))) < 1e-13
    assert abs(2-exponent(symmetric) - log2(10)/2) < 1e-13
    assert abs(2*distance(expurgated) - (1-expurgated-log2(1.25))) < 1e-13
    assert abs(exponent(0.6) - (0.4-log2(1.25))) < 1e-13
    rates = [0.1, expurgated, symmetric, physical, 0.6, 0.7, 0.75, 0.85]
    result = {
        "scope": "Exact small-code and projection identities; branch values are analytic limits.",
        "subspaces_enumerated_by_length": exhaustive,
        "weighted_product_projection": compression_check(),
        "adaptive_product_projection": adaptive_projection_check(),
        "limiting_tradeoff": [
            {"rate": r, "creation_exponent": max(2-r, log2(3)),
             "crossed_exponent": 2-exponent(r)} for r in rates
        ],
        "all_code_straight_line_bound": {
            "balanced_cap_crossed_exponent": 1+physical*log2(3),
            "worst_cut_exponent": 2-1/log2(6),
            "finite_prefix_checked": "every positive prefix kernel test for all enumerated codes"
        },
        "balanced_rate_ensemble_mean_to_first_moment": [
            {"length": n, "dimension": round(physical*n),
             "ratio": mean_to_union_ratio(n, round(physical*n))}
            for n in [32, 64, 128, 256, 512]
        ]
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
