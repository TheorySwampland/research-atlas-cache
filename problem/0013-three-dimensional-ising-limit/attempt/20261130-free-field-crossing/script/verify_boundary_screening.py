"""Exact finite projection checks and normalization of the two-ball bound."""

from itertools import product
import json
from math import gamma, isclose, pi, sin

import sympy as sp


def ball_constant():
    rows = []
    for s in (0.6, 0.75, 0.875, 0.95, 0.99):
        riesz = 4**s * pi**1.5 * gamma(s) / gamma(1.5 - s)
        jump = 4**s * gamma(1.5 + s) / (pi**1.5 * abs(gamma(-s)))
        torsion = 4**s * gamma(1 + s) * gamma(1.5 + s) / gamma(1.5)
        coefficient = gamma(1.5)**2 * sin(pi*s) / (pi*s*gamma(1.5-s)*gamma(1.5+s))
        assert isclose(riesz*jump / torsion**2, coefficient, rel_tol=1e-13)
        rows.append([s, round(coefficient, 12)])
    s = sp.symbols("s")
    elementary = sp.sin(2*sp.pi*s) / (8*sp.pi*s*(sp.Rational(1, 4)-s**2))
    endpoint = sp.limit(elementary / (1-s), s, 1)
    assert endpoint == sp.Rational(1, 3)
    return {"numerical_values": rows, "exact_endpoint_slope": str(endpoint)}


def green_comparison():
    left = sp.Matrix([[5, -1], [-1, 4]])
    right = sp.Matrix([[4, -1], [-1, 6]])
    jump = sp.Matrix([[1, 2], [2, 1]]) / 4
    precision = left.row_join(-jump).col_join((-jump.T).row_join(right))
    assert precision.is_positive_definite
    cross_green = precision.inv()[:2, 2:]
    one_jump = left.inv() * jump * right.inv()
    minimum_jump = left.inv() * (min(jump)*sp.ones(2)) * right.inv()
    assert min(cross_green - one_jump) > 0
    assert min(one_jump - minimum_jump) > 0
    assert sp.diag(left, right).inv()[:2, 2:] == sp.zeros(2)
    return {"minimum_two_component_entry": str(min(cross_green)),
            "minimum_one_jump_entry": str(min(one_jump))}


def cube_projection():
    # Cube corners 0 and 7 have separate interiors and no common bond.
    edges = [(i, j) for i in range(8) for j in range(i+1, 8)
             if (i ^ j).bit_count() == 1]
    exterior = range(1, 7)
    weights = {}
    conditional = {}
    for spins in product((-1, 1), repeat=8):
        weight = 2**sum(spins[i] == spins[j] for i, j in edges)
        weights[spins] = weight
        key = spins[1:7]
        row = conditional.setdefault(key, [0, 0, 0, 0])
        for i, value in enumerate((1, spins[0], spins[7], spins[0]*spins[7])):
            row[i] += weight*value
    total = sum(weights.values())

    def average(observable):
        return sum(w*observable(t) for t, w in weights.items()) / sp.Integer(total)

    for weight, x, y, xy in conditional.values():
        assert xy*weight == x*y

    def raw_mean(t, side):
        row = conditional[t[1:7]]
        return sp.Rational(row[side], row[0])

    gram = sp.Matrix([[average(lambda t: t[i]*t[j]) for j in exterior]
                      for i in exterior])
    vx = sp.Matrix([average(lambda t: t[i]*t[0]) for i in exterior])
    vy = sp.Matrix([average(lambda t: t[i]*t[7]) for i in exterior])
    hx = gram.inv()*vx
    hy = gram.inv()*vy

    def prediction(t, coefficients):
        return sum(coefficients[i-1]*t[i] for i in exterior)

    error_cross = average(lambda t: (raw_mean(t, 1)-prediction(t, hx))
                           * (raw_mean(t, 2)-prediction(t, hy)))
    assert error_cross == average(lambda t: t[0]*t[7])-vx.dot(hy)
    error = average(lambda t: (raw_mean(t, 1)-prediction(t, hx))**2)
    replica_moment = average(lambda t: raw_mean(t, 1)**2)
    assert error == replica_moment-vx.dot(hx) and error > 0

    def pair(i, j):
        return average(lambda t: t[i]*t[j])

    def cumulant(i, j, k, l):
        return (average(lambda t: t[i]*t[j]*t[k]*t[l]) - pair(i, j)*pair(k, l)
                - pair(i, k)*pair(j, l) - pair(i, l)*pair(j, k))

    neighbors = (1, 2, 4)
    cubic = average(lambda t: (t[0]-prediction(t, hx))*t[1]*t[2]*t[4])
    assert cubic == (cumulant(0, *neighbors)
                     - sum(hx[i-1]*cumulant(i, *neighbors) for i in exterior))
    assert cubic != 0
    return {"configurations": len(weights), "conditional_exteriors": len(conditional),
            "conditional_mean_cross_error": str(error_cross),
            "conditional_mean_squared_error": str(error), "cubic_covariance": str(cubic)}


if __name__ == "__main__":
    print(json.dumps({"ball_constant": ball_constant(), "green_comparison": green_comparison(),
                      "exact_cube": cube_projection()}, indent=2))
