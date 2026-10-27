#!/usr/bin/env python3
"""Exact complete C3 top-return and original exterior-metric checks.

Tensor-current modes are computed independently of the norm formula.
Coefficient fixtures are not claimed to be holomorphic VOA realizations.
"""

import argparse
from fractions import Fraction as F
from itertools import combinations, permutations
import importlib.util
from math import comb
from pathlib import Path
import json
import sys

sys.dont_write_bytecode = True


def module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    value = importlib.util.module_from_spec(spec)
    sys.modules[name] = value
    spec.loader.exec_module(value)
    return value


def sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(len(p))
                      for j in range(i + 1, len(p)))


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def trace(a):
    return sum(a[i][i] for i in range(len(a)))


def root_vectors(engine, m, dims):
    ring = engine.Cyclic(m)
    n, D = len(dims) - 1, dims[-1]
    b = {ell: ell * sum(dims[n - j * ell]
                       for j in range(1, n // ell + 1))
         for ell in range(1, n + 1)}
    inverse, psi, Z = [ring.zero], [ring.zero], [ring.zero]
    for r in range(1, m):
        inv = ring.zero
        for j in range(m - 1):
            inv = ring.add(inv, ring.monomial(r * j, F(m - 1 - j, m)))
        inverse.append(inv)
        q = ring.q(r)
        w = ring.mul(q, ring.mul(ring.add(ring.number(1), ring.monomial(r)), inv))
        pp = ring.scale(ring.add(q, ring.number(F(1, 12))), D)
        zz = ring.scale(w, D)
        for ell, value in b.items():
            pp = ring.add(pp, ring.scale(ring.add(
                ring.add(ring.monomial(r * ell), ring.monomial(-r * ell)),
                ring.number(-2)), value))
            zz = ring.add(zz, ring.scale(ring.add(
                ring.monomial(r * ell), ring.monomial(-r * ell, -1)), ell * value))
        psi.append(pp)
        Z.append(zz)
    return ring, b, inverse, psi, Z


def closed_Z2(m, D, b):
    return (-F(D * D * (m*m-1) * (m*m-4) * (m*m+5), 15120)
            + F(D, 3) * sum(ell*ell*v*(m-ell)*(m-2*ell) for ell, v in b.items())
            - m * sum(ell*ell*v*v for ell, v in b.items()))


def check_Z2(engine):
    records = []
    for m in (5, 7, 11, 13, 17):
        n = min(3, (m-1)//2)
        dims = [1] + [3*s+2 for s in range(1, n)] + [12*n+1]
        ring, b, _, _, Z = root_vectors(engine, m, dims)
        total = ring.zero
        for r in range(1, (m+1)//2):
            total = ring.add(total, ring.mul(Z[r], Z[r]))
        got = ring.rational(total)
        assert got == closed_Z2(m, dims[-1], b)
        assert engine.valuation(got, 2) >= 0
        assert engine.valuation(got, 3) >= 0
        records.append({'m': m, 'dimensions': dims, 'exact_root_norm': str(got)})
    return records


def check_current_top(engine, returns):
    records = []
    for m, n, level, c in ((5, 1, 1, 1), (5, 2, 2, 2),
                            (7, 1, 3, 1), (7, 2, 9, 3)):
        dims = [1, 3, 9][:n+1]
        tau012 = {0: F(0), 1: F(-4), 2: F(-24)}
        ring, bdim, invroot, psi, Z = root_vectors(engine, m, dims)
        metric = {(0, 2): F(level), (2, 0): F(level), (1, 1): F(2*level)}
        dual = {0: (2, -F(1, level)), 1: (1, -F(1, 2*level)),
                2: (0, -F(1, level))}
        eps = (-1)**(n*m)
        a, Q = {}, {}

        def add_state(out, word, value):
            word = tuple(sorted(word))
            out[word] = ring.add(out.get(word, ring.zero), value)
            if out[word] == ring.zero:
                del out[word]

        half = range(1, (m+1)//2)
        for r in half:
            for p in range(m):
                for x, (y, dy) in dual.items():
                    edge = ((p, 0, x), ((p+r)%m, 0, y))
                    add_state(a, edge, ring.scale(psi[r], -F(eps*c, m*m)*dy))
                    coeff = ring.scale(Z[r], F(eps*c, m**3)*dy)
                    add_state(Q, ((p, 1, x), ((p+r)%m, 0, y)), coeff)
                    add_state(Q, ((p, 0, x), ((p+r)%m, 1, y)), ring.scale(coeff, -1))

        reps = set()
        for subset in combinations(range(m), 3):
            reps.add(min(tuple(sorted((x+s)%m for x in subset)) for s in range(m)))

        def inverse_difference(r, s):
            # 1/(zeta^r-zeta^s) = -zeta^-s/(1-zeta^(r-s)).
            return ring.mul(ring.monomial(-s, -1), invroot[(r-s)%m])

        trace_values = []
        for i, j, k in sorted(reps):
            x, y = (i-k)%m, (j-k)%m
            numerator = ring.zero
            for u in range(2*n+3):
                for v in range(2*n+3):
                    coefficient = F(0)
                    for (kind, grade), amount in returns.pcoeff(n, u, v).items():
                        coefficient += amount * ((-2*level)*dims[grade]
                                                 if kind == 'd' else tau012[grade])
                    numerator = ring.add(numerator, ring.monomial(u*x+v*y, coefficient))
            inverse = ring.mul(ring.monomial(-n*(x+y)), inverse_difference(x, y))
            inverse = ring.mul(inverse, inverse_difference(x, 0))
            inverse = ring.mul(inverse, inverse_difference(y, 0))
            value012 = ring.mul(numerator, inverse)
            trace_values.append(value012)
            for labels in permutations(range(3)):
                duals = [dual[z] for z in labels]
                multiplier = F(2*eps*c, m**3)*sign(labels)
                for _, d in duals:
                    multiplier *= d
                coeff = ring.scale(value012, multiplier)
                for shift in range(m):
                    word = tuple(((slot+shift)%m, 0, out[0])
                                 for slot, out in zip((i, j, k), duals))
                    add_state(Q, word, coeff)

        translated = {}
        for word, coeff in a.items():
            for index, (slot, deriv, label) in enumerate(word):
                w = list(word)
                w[index] = (slot, deriv+1, label)
                add_state(translated, w, ring.scale(coeff, deriv+1))
        state_b = {word: ring.scale(value, F(1, 2)) for word, value in translated.items()}
        for word, value in Q.items():
            add_state(state_b, word, ring.scale(value, F(1, 2)))

        def contraction(left, right, top_mode):
            # Direct actual current modes at each tensor slot. For the top
            # product, (T^[d]x) has coefficient (-1)^d binom(k+d,d)x_k;
            # x_k y_-k 1 = k kappa(x,y)1.
            grouped = {}
            for word, value in right.items():
                grouped.setdefault(tuple(x[0] for x in word), []).append((word, value))
            result = ring.zero
            for lw, lc in left.items():
                for rw, rc in grouped.get(tuple(x[0] for x in lw), []):
                    factor = F(1)
                    for (_, d, x), (_, e, y) in zip(lw, rw):
                        if not top_mode and d != e:
                            factor = 0
                            break
                        local = metric.get((x, y), F(0))
                        if top_mode:
                            local *= (-1)**d * comb(d+e+1, d) * (e+1)
                        else:
                            local *= -(d+1)  # Original B=-kappa and Hasse Gram.
                        factor *= local
                    if factor:
                        result = ring.add(result, ring.scale(ring.mul(lc, rc), factor))
            return result

        got = contraction(state_b, state_b, True)
        norm_a = contraction(a, a, False)
        norm_Q = contraction(Q, Q, False)
        assert got == ring.add(ring.scale(norm_a, -5), ring.scale(norm_Q, -F(1, 4)))
        z2 = ring.zero
        trace_norm = ring.zero
        for r in half:
            z2 = ring.add(z2, ring.mul(Z[r], Z[r]))
        for value in trace_values:
            trace_norm = ring.add(trace_norm, ring.scale(ring.mul(value, value), F(3, level**3)))
        bracket = ring.add(ring.scale(z2, 3), trace_norm)
        explicit = ring.scale(bracket, F(4*c*c, m**5))
        assert norm_Q == explicit
        psi2 = ring.zero
        for r in half:
            psi2 = ring.add(psi2, ring.mul(psi[r], psi[r]))
        assert norm_a == ring.scale(psi2, F(3*c*c, m**3))
        stress_B = F(n*m*(c*dims[-1])**2, 12)
        full_W = ring.add(got, ring.number(-5*stress_B))
        full_B = ring.add(norm_a, ring.number(stress_B))
        assert full_W == ring.add(ring.scale(full_B, -5), ring.scale(bracket, -F(c*c, m**5)))
        records.append({'m': m, 'n': n, 'affine_sl2_level': level,
                        'original_c': c, 'three_slot_orbits': len(reps),
                        'actual_current_state_terms': len(state_b),
                        'full_W': str(ring.rational(full_W)),
                        'norm_correction': str(ring.rational(ring.scale(bracket, F(c*c, m**5))))})
    return records


def check_metric(engine):
    bracket = engine.old.BRACKET
    matrices = [[[F(bracket.get((a, b), {}).get(c, 0)) for b in range(3)]
                 for c in range(3)] for a in range(3)]
    K = [[trace(matmul(matrices[a], matrices[b])) for b in range(3)] for a in range(3)]
    tau = {(a, b, d): trace(matmul(matmul(matrices[a], matrices[b]), matrices[d]))
           for a in range(3) for b in range(3) for d in range(3)}
    assert tau[0, 1, 2] == -4
    out = []
    for level in (1, 2, 3, 9, 27):
        Ginv = [[F(0), F(0), F(1, level)],
                [F(0), F(1, 2*level), F(0)],
                [F(1, level), F(0), F(0)]]
        direct = F(0)
        for a, b, d in permutations(range(3)):
            for i, j, k in permutations(range(3)):
                direct -= tau[a, b, d]*tau[i, j, k]*Ginv[a][i]*Ginv[b][j]*Ginv[d][k]
        J = matmul(Ginv, K)
        matrix = trace(matmul(matmul(J, J), J))/4
        wedge = -6*tau[0, 1, 2]**2*engine.old.determinant(Ginv)
        assert direct == matrix == wedge == F(48, level**3)
        bounds = []
        for p in (2, 3):
            delta = max(0, max(-engine.valuation(x, p) for row in Ginv for x in row if x))
            wedge_delta = max(0, -engine.valuation(engine.old.determinant(Ginv), p))
            assert engine.valuation(p**wedge_delta*direct, p) >= engine.valuation(6, p)
            bounds.append({'prime': p, 'delta_current': delta, 'delta_wedge3': wedge_delta,
                           'Omega_11_valuation': engine.valuation(direct, p),
                           'two_metric_bound_holds': engine.valuation(p**(2*delta)*direct, p) >= 0})
        out.append({'level': level, 'Omega_11': str(direct), 'bounds': bounds})
    assert not out[3]['bounds'][1]['two_metric_bound_holds']
    return out


def check_primary_change():
    count = 0
    for A, B, M, S, Tq, Zq in ((F(2), F(3), F(5), F(7), F(11), F(13)),
                              (F(1, 2), F(2, 3), F(3, 5), F(4, 7), F(5, 11), F(6, 13))):
        U, V, W = (S+3*A-4*M)/4, (Tq-6*A)/4, (Zq-20*B)/4
        for ell in range(1, 31):
            aa = ell*A+comb(ell+1, 3)*B
            qq = ell*S+comb(ell+1, 3)*Tq+comb(ell+2, 5)*Zq
            direct = ((4-ell*ell)*aa-4*ell*M+qq)/4
            assert direct == ell*U+comb(ell+1, 3)*V+comb(ell+2, 5)*W
            count += 1
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--support-dir', type=Path, default=Path(__file__).parent)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    engine = module('odd_top_engine', args.support_dir/'check-contact-circle-casimir.py')
    returns = module('odd_top_return', args.support_dir/'check-neutral-return.py')
    report = {'status': 'passed', 'scope': 'exact current-mode and root identities; no holomorphic VOA realization claim',
              'derivative_root_norm': check_Z2(engine),
              'actual_tensor_current_top_modes': check_current_top(engine, returns),
              'original_metric_contractions': check_metric(engine),
              'primary_change_coefficients': check_primary_change()}
    args.output.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({'status': report['status'], 'root_norm_cases': len(report['derivative_root_norm']),
                      'actual_current_top_mode_cases': len(report['actual_tensor_current_top_modes']),
                      'original_metric_cases': len(report['original_metric_contractions']),
                      'primary_change_checks': report['primary_change_coefficients']}))


if __name__ == '__main__':
    main()
