#!/usr/bin/env python3
"""Exact checks of the actual physical-square low-Casimir placement.

The matrix fixtures verify reflection-trace identities; they are not proposed
holomorphic VOA examples. Actual state statements have proofs in the note.
"""

from __future__ import annotations

import argparse
import json
from math import comb
from pathlib import Path
from random import Random


def choose(n: int, k: int) -> int:
    return comb(n, k) if 0 <= k <= n else 0


def clean(p):
    return {i: a for i, a in p.items() if a}


def add(*ps):
    out = {}
    for p in ps:
        for i, a in p.items():
            out[i] = out.get(i, 0) + a
    return clean(out)


def scale(p, c):
    return clean({i: c * a for i, a in p.items()})


def mul(p, q):
    out = {}
    for i, a in p.items():
        for j, b in q.items():
            out[i + j] = out.get(i + j, 0) + a * b
    return clean(out)


def deriv(p):
    return clean({i - 1: i * a for i, a in p.items()})


def oneplus(n):
    return {i: comb(n, i) for i in range(n + 1)}


def singular(h):
    return {-h - q - 1: (-1) ** q * comb(h + q, q)
            for q in range(h + 1)}


def star_kernel(d, h):
    return mul(oneplus(d + h), singular(h))


def cross_kernel(d, level, r):
    return mul(oneplus(d + level), {
        -level - r - q - 1: (-1) ** q * comb(level + r + q, q)
        for q in range(level - r + 1)
    })


def val(p, n):
    assert n
    n = abs(n)
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def madd(a, b):
    return [[x + y for x, y in zip(ar, br)] for ar, br in zip(a, b)]


def mscale(a, c):
    return [[c * x for x in row] for row in a]


def mmul(a, b):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)]
            for row in a]


def zero(n):
    return [[0] * n for _ in range(n)]


def ident(n, d=1):
    return [[d if i == j else 0 for j in range(n)] for i in range(n)]


def refl(a, perm):
    return [[a[perm[i]][perm[j]] for j in range(len(perm))]
            for i in range(len(perm))]


def rtrace(a, perm):
    return sum(a[perm[i]][i] for i in range(len(perm)))


def parity_matrix(perm, sign, rng):
    n = len(perm)
    out = zero(n)
    seen = set()
    for i in range(n):
        for j in range(n):
            if (i, j) in seen:
                continue
            mate = (perm[i], perm[j])
            seen.update([(i, j), mate])
            v = rng.randrange(-5, 6) if sign == 1 or mate != (i, j) else 0
            out[i][j] = v
            out[mate[0]][mate[1]] = sign * v
    assert refl(out, perm) == mscale(out, sign)
    return out


def physical_convolution(states, h, perm):
    return sum(rtrace(mmul(states[i], states[2 * h - i]), perm)
               for i in range(2 * h + 1))


def run():
    counts = {}
    kernel_checks = 0
    for h in range(13):
        s = singular(h)
        kh = (-1) ** h * (2 * h + 1) * comb(2 * h, h)
        inner = add(scale(s, -(h + 1)), scale(mul({0: 1, 1: 1}, deriv(s)), -1))
        assert inner == {-2 * h - 2: kh}
        for d in (0, 1, 2, 3, 7):
            k = star_kernel(d, h)
            # Differentiate the actual first Ward input, including its weight.
            left = add(scale(deriv(mul({0: 1, 1: 1}, k)), -1), scale(k, d))
            circle = mul(oneplus(d + h), {-2 * h - 2: 1})
            assert left == scale(circle, kh)
            # Actual difference from Z(b *_h a) for the right Ward input.
            right_difference = add(mul({0: 1, 1: 1}, deriv(k)), scale(k, 1 - d))
            assert right_difference == scale(circle, -kh)
            transfer = add(*(scale(mul(oneplus(d), {-2 * h + j - 2: 1}), comb(h, j))
                             for j in range(h + 1)))
            assert transfer == circle
            kernel_checks += 3
    counts['higher_product_kernel_and_native_transfer'] = kernel_checks

    low_coefficients = 0
    hankel_checks = 0
    second_placement = 0
    for h in range(5, 17):
        ds = range(min(h, 9))
        rows = {}
        for i in range(2 * h + 1):
            forward = star_kernel(h, h) if i == 0 else {}
            reverse = cross_kernel(h, h, i) if 1 <= i <= h else {}
            rows[i] = {}
            for d in ds:
                mode = 2 * h - d - 1
                assert forward.get(mode, 0) == 0
                assert reverse.get(mode, 0) == 0
                coefficient = 0 if i == 0 else choose(h + i - 1, mode)
                assert coefficient == choose(h + i - 1, 2 * h - d - 1)
                rows[i][d] = coefficient
                low_coefficients += 1
        for d in ds:
            for e in ds:
                actual = sum(rows[i][d] * rows[2 * h - i][e]
                             for i in range(2 * h + 1))
                assert actual == comb(4 * h - 1, d + e)
                hankel_checks += 1
        second = cross_kernel(h, 2 * h, h)
        for d in range(4):
            assert second.get(2 * h - d - 1, 0) == 0
            second_placement += 1
    counts['literal_low_component_coefficients'] = low_coefficients
    counts['complete_hankel_convolutions'] = hankel_checks
    counts['second_placement_low_absence'] = second_placement

    coefficients = []
    valuation_checks = 0
    for h in range(5, 133):
        n = 4 * h - 1
        eta = comb(n, 2) - comb(n, 3)
        kap = comb(n, 4) - 2 * comb(n, 5) + comb(n, 6)
        assert 3 * eta == -2 * (4 * h - 1) * (2 * h - 1) * (2 * h - 3)
        assert 45 * kap == 2 * (h - 2) * (h - 1) * (2 * h - 1) * (4 * h - 1) * (4 * h - 3) * (4 * h - 15)
        assert val(2, 2 * eta) == 2
        assert val(2, kap) == 1 + val(2, h - 1) + val(2, h - 2)
        assert val(2, comb(n, 6)) == val(2, h - 1)
        assert (kap % 3 != 0) == (h % 9 in (0, 4, 8))
        valuation_checks += 6
        if h <= 12:
            coefficients.append({'h': h, 'eta': eta, 'kappa': kap,
                                 'v2_kappa': val(2, kap), 'v3_kappa': val(3, kap),
                                 'odd_square_residual': comb(n, 6) % 2})
    counts['exact_coefficient_factorizations_and_valuations'] = valuation_checks

    rng = Random(103028)
    matrix_checks = 0
    for perm in ([0], [1, 0], [0, 2, 1], [1, 0, 3, 2], [0, 2, 1, 4, 3]):
        n = len(perm)
        for h in range(5, 13):
            a = parity_matrix(perm, 1, rng)
            odd = parity_matrix(perm, -1, rng)
            c3 = madd(odd, mscale(a, -1))
            c0 = ident(n, rng.randrange(1, 7))
            assert madd(c3, refl(c3, perm)) == mscale(a, -2)
            states = []
            full = []
            reduced_full = []
            for i in range(2 * h + 1):
                co = choose(h + i - 1, 2 * h - 1)
                ca = choose(h + i - 1, 2 * h - 3)
                cb = choose(h + i - 1, 2 * h - 4)
                state = madd(madd(mscale(c0, co), mscale(a, ca)), mscale(c3, cb))
                states.append(state)
                rest = [[rng.randrange(-4, 5) for _ in range(n)] for _ in range(n)]
                whole = madd(state, rest)
                full.append(whole)
                reduced_full.append(madd(whole, mscale(odd, -cb)))
            nn = 4 * h - 1
            eta = comb(nn, 2) - comb(nn, 3)
            kap = comb(nn, 4) - 2 * comb(nn, 5) + comb(nn, 6)
            target = rtrace(mmul(c0, c0), perm) + 2 * eta * rtrace(mmul(c0, a), perm) + kap * rtrace(mmul(a, a), perm)
            assert physical_convolution(states, h, perm) == target
            assert physical_convolution(full, h, perm) == physical_convolution(reduced_full, h, perm)
            # The exact state comparison at its genuine higher-Zhu action.
            z = zero(n)
            comm = lambda x, y: madd(mmul(x, y), mscale(mmul(y, refl(x, perm)), -1))
            k3, k5, k6 = comb(nn, 3), comb(nn, 5), comb(nn, 6)
            bh, eh = divmod(k6, 2)
            delta = madd(madd(mscale(madd(mmul(c0, odd), mmul(odd, c0)), k3),
                              mscale(madd(mmul(a, odd), mmul(odd, a)), k5 - k6)),
                         mscale(mmul(odd, odd), k6))
            rhs = madd(madd(mscale(comm(odd, c0), k3), mscale(comm(odd, a), k5 - k6)),
                       madd(mscale(comm(odd, odd), bh), mscale(mmul(odd, odd), eh)))
            assert delta == rhs
            assert rtrace(rhs, perm) == 0
            matrix_checks += 4
    counts['independent_reflection_matrix_comparisons'] = matrix_checks
    return {'status': 'passed', 'arithmetic': 'exact integers only',
            'scope': 'Original fixed physical-state compiler and native Ward identities; matrix fixtures are algebraic, not holomorphic VOA realizations.',
            'checks_by_group': counts, 'total_checks': sum(counts.values()),
            'sample_coefficients': coefficients,
            'remaining_conditions': ['The actual original-cleared C2 operator integrality is not supplied by these coefficient checks.',
                                     'All other input-weight blocks and complete exterior/secondary source entries remain.']}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    result = run()
    encoded = json.dumps(result, indent=2) + '\n'
    if args.output:
        args.output.write_text(encoded)
    print(encoded, end='')


if __name__ == '__main__':
    main()
