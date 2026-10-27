#!/usr/bin/env python3
"""Exact checks for the derivative-current odd Casimir and return compiler.

Dimension vectors are algebraic fixtures, not asserted VOA characters.
No floating-point roots or external packages are used.
"""
from pathlib import Path
import argparse
import importlib.util
import json
import sys
from fractions import Fraction as F
from math import comb

sys.dont_write_bytecode = True
base = Path(__file__).resolve().parent
source = base / 'check-contact-circle-casimir.py'
spec = importlib.util.spec_from_file_location('batch3', source)
v = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = v
spec.loader.exec_module(v)


def run_checks():
    checks = 0
    output = []
    for m in (5, 7, 11, 13, 17):
        R = v.Cyclic(m)
        q = [R.zero] + [R.q(r) for r in range(1, m)]
        w = [R.zero]
        for r in range(1, m):
            inverse = R.zero
            for k in range(m - 1):
                inverse = R.add(inverse, R.monomial(r * k, F(m - 1 - k, m)))
            w.append(R.mul(q[r], R.mul(R.add(R.number(1), R.monomial(r)), inverse)))

        def half(values):
            out = R.zero
            for r in range(1, (m + 1) // 2):
                out = R.add(out, values[r])
            return R.rational(out)

        expected = -F((m * m - 1) * (m * m - 4) * (m * m + 5), 15120)
        assert half([R.mul(x, x) for x in w]) == expected
        for ell in range(1, (m + 1) // 2):
            values = [R.zero] + [R.mul(w[r], R.add(R.monomial(r * ell), R.monomial(-r * ell, -1)))
                                   for r in range(1, m)]
            assert half(values) == F(ell * (m - ell) * (m - 2 * ell), 6)
            checks += 1
        n = min(3, (m - 1) // 2)
        dims = [1] + [5 * s + 1 for s in range(1, n)] + [12 * n + 1]
        D = dims[n]
        b = {ell: ell * sum(dims[n - k * ell] for k in range(1, n // ell + 1))
             for ell in range(1, n + 1)}
        psi, Z = [R.zero], [R.zero]
        for r in range(1, m):
            pr = R.scale(R.add(R.number(F(1, 12)), q[r]), D)
            zr = R.scale(w[r], D)
            for ell, bl in b.items():
                pr = R.add(pr, R.scale(R.add(R.add(R.monomial(r * ell), R.monomial(-r * ell)), R.number(-2)), bl))
                zr = R.add(zr, R.scale(R.add(R.monomial(r * ell), R.monomial(-r * ell, -1)), ell * bl))
            psi.append(pr)
            Z.append(zr)
            gamma = R.add(R.scale(R.add(zr, R.scale(pr, -m)), F(1, 2)), R.number(F(m * D, 24)))
            assert all(v.valuation(x, 2) >= 0 and v.valuation(x, 3) >= 0 for x in gamma)
        Y = half([R.mul(Z[r], w[r]) for r in range(m)])
        formula = D * expected + sum(F(ell * ell * bl * (m - ell) * (m - 2 * ell), 6)
                                     for ell, bl in b.items())
        assert Y == formula and all(v.valuation(Y, p) >= 0 for p in (2, 3))
        checks += m
        output.append({'m': m, 'n': n, 'dimensions': dims, 'Y': str(Y)})
    for ell in range(1, 21):
        A, B, M = F(7, 3), F(-5, 2), F(13, 7)
        P = (M - A) / 2
        J = ell * A + comb(ell + 1, 3) * B
        direct23 = ((ell - 2) * J + ell * M) / 2
        direct32 = (-(ell + 2) * J + ell * M) / 2
        compiled23 = ell * P + comb(ell, 2) * A + 2 * comb(ell + 1, 4) * B
        compiled32 = ell * P - comb(ell + 1, 2) * A - 2 * comb(ell + 2, 4) * B
        assert direct23 == compiled23 and direct32 == compiled32
        F1, F3, F5 = F(11, 5), F(-3, 7), F(17, 11)
        Fi = [-2 * F1 + F3, F1, -F3, F3, 0, F5]
        direct33 = sum(comb(ell + 2, i) * value for i, value in enumerate(Fi))
        compiled33 = ell * (F1 - F3) + comb(ell + 1, 3) * F3 + comb(ell + 2, 5) * F5
        assert direct33 == compiled33
        checks += 1
    return {'status': 'passed', 'exact_checks': checks, 'root_fixtures': output,
           'derivative_root_sums': 'passed', 'explicit_Gamma_integrality': 'passed',
           'six_observation_coefficients': 'passed'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    report = run_checks()
    args.output.write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report))

