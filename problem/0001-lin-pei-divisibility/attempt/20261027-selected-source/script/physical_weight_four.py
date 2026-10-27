"""Explicit physical permutation-twisted seed-vacuum weight-four functional.

No ordinary U_0 evaluation is used. The root-field inputs may be Fractions or
the exact Root class of check-current-low-returns.py. Original source scalars
and inverse current metrics stay in the caller's state coefficients.

PBW words have the existing format (slot, positive degree, current label),
ordered increasingly by degree within each slot. `alg` provides `metric` and
`bracket`, exactly as the batch-6 Algebra class does.
"""

from fractions import Fraction as F


def vector(x):
    return x if isinstance(x, dict) else {x: F(1)}


def vadd(*terms):
    out = {}
    for scalar, value in terms:
        for x, a in vector(value).items():
            out[x] = out.get(x, F(0)) + scalar * a
    return {x: a for x, a in out.items() if a}


def bracket(alg, x, y):
    out = {}
    for a, ca in vector(x).items():
        for b, cb in vector(y).items():
            for z, coefficient in alg.bracket.get((a, b), {}).items():
                out[z] = out.get(z, F(0)) + ca * cb * coefficient
    return {z: a for z, a in out.items() if a}


def metric(alg, x, y):
    return sum((ca * cb * alg.metric.get((a, b), F(0))
                for a, ca in vector(x).items() for b, cb in vector(y).items()), F(0))


def triple(alg, x, y, z):
    return metric(alg, bracket(alg, x, y), z)


def H(alg, x, y, u, v):
    """B(S(x,y),S(u,v)), where S is the symmetric weight-two product."""
    return (metric(alg, x, u) * metric(alg, y, v)
            + metric(alg, x, v) * metric(alg, y, u)
            - (metric(alg, bracket(alg, x, u), bracket(alg, y, v))
               + metric(alg, bracket(alg, x, v), bracket(alg, y, u))) / 2)


def weight_three_lowerings(alg, entries):
    """Return (L_1^2 v,L_2 v) as current vectors for the actual PBW word."""
    degrees = tuple(d for d, x in entries)
    labels = [x for d, x in entries]
    if degrees == (3,):
        return vadd((6, labels[0])), vadd((3, labels[0]))
    if degrees == (1, 2):
        xy = bracket(alg, *labels)
        return vadd((4, xy)), xy
    if degrees == (2, 1):
        xy = bracket(alg, *labels)
        return vadd((2, xy)), vadd((2, xy))
    assert degrees == (1, 1, 1), degrees
    x, y, z = labels
    l11 = vadd((2, bracket(alg, x, bracket(alg, y, z))))
    l2 = vadd((1, bracket(alg, bracket(alg, x, y), z)),
              (metric(alg, x, y), z), (metric(alg, x, z), y),
              (metric(alg, y, z), x))
    return l11, l2


def weight_four_vacuum_lowerings(alg, entries):
    """Return (<1,L_4v>,<1,L_2^2v>); these are explicit scalar formulas."""
    degrees = tuple(d for d, x in entries)
    labels = [x for d, x in entries]
    if degrees == (4,):
        return F(0), F(0)
    if degrees in ((1, 3), (3, 1)):
        value = 3 * metric(alg, *labels)
        return value, value
    if degrees == (2, 2):
        return 4 * metric(alg, *labels), F(0)
    if degrees in ((1, 1, 2), (2, 1, 1)):
        return 2 * triple(alg, *labels), F(0)
    if degrees == (1, 2, 1):
        value = triple(alg, *labels)
        return value, 3 * value
    assert degrees == (1, 1, 1, 1), degrees
    x, y, z, w = labels
    U = metric(alg, bracket(alg, x, y), bracket(alg, z, w))
    V = metric(alg, bracket(alg, x, z), bracket(alg, y, w))
    W = metric(alg, bracket(alg, x, w), bracket(alg, y, z))
    K = (metric(alg, x, y) * metric(alg, z, w)
         + metric(alg, x, z) * metric(alg, y, w)
         + metric(alg, x, w) * metric(alg, y, z))
    return U, 2 * K - V - W


def physical4(alg, m, roots, inverse_difference, states):
    """Evaluate ell_0 on a weight-four current PBW state, including all corrections.

    roots[i] = z_i = zeta_m**i.
    inverse_difference may be a dictionary keyed by (i,j), or a callable:
        inverse_difference(i,j) = 1/(z_i-z_j), i != j.
    states maps complete PBW words to their exact original coefficients.
    """
    inv = inverse_difference if callable(inverse_difference) else lambda i, j: inverse_difference[i, j]
    a1, a2 = F(1 - m, 2), F(m * m - 1, 12)
    b4 = F((m * m - 1) * (11 * m * m + 1), 480)
    b22 = a2 * a2 / 2
    qcache = {}

    def q(i, j):
        if (i, j) not in qcache:
            dij = inv(i, j)
            qcache[i, j] = roots[i] * roots[j] * dij * dij
        return qcache[i, j]

    def K22(i, j):
        value = q(i, j)
        return (m * m - 1) * value - 6 * value * value

    def phi_derivative(i, j, k):
        phi = roots[i] * roots[j] * roots[k] * inv(i, j) * inv(i, k) * inv(j, k)
        return (1 - m - roots[i] * (inv(i, j) + inv(i, k))) * phi

    answer = 0
    for word, source_coefficient in states.items():
        by_slot = {}
        for slot, degree, label in word:
            by_slot.setdefault(slot, []).append((degree, label))
        weights = {i: sum(d for d, x in entries) for i, entries in by_slot.items()}
        assert sum(weights.values()) == 4, word
        profile = tuple(sorted(weights.values(), reverse=True))
        if profile == (4,):
            entries = next(iter(by_slot.values()))
            l4, l22 = weight_four_vacuum_lowerings(alg, entries)
            value = b4 * l4 + b22 * l22
        elif profile == (3, 1):
            i = next(i for i, weight in weights.items() if weight == 3)
            j = next(j for j, weight in weights.items() if weight == 1)
            u = by_slot[j][0][1]
            l11, l2 = weight_three_lowerings(alg, by_slot[i])
            factor = roots[i] * inv(i, j) - a1
            value = q(i, j) * (factor * factor * metric(alg, l11, u) / 2
                               + a2 * metric(alg, l2, u))
        elif profile == (2, 2):
            i, j = sorted(by_slot)
            left, right = by_slot[i], by_slot[j]
            if len(left) == len(right) == 1:
                assert left[0][0] == right[0][0] == 2
                value = metric(alg, left[0][1], right[0][1]) * K22(i, j)
            elif len(left) == 1 or len(right) == 1:
                derivative, normal = (left, right) if len(left) == 1 else (right, left)
                assert derivative[0][0] == 2 and all(d == 1 for d, x in normal)
                x = derivative[0][1]
                u, v = [x for d, x in normal]
                value = metric(alg, x, bracket(alg, u, v)) * K22(i, j) / 2
            else:
                assert all(d == 1 for d, x in left + right)
                x, y = [x for d, x in left]
                u, v = [x for d, x in right]
                qq = q(i, j)
                value = (H(alg, x, y, u, v) * qq * qq
                         + a2 * a2 * metric(alg, x, y) * metric(alg, u, v)
                         + metric(alg, bracket(alg, x, y), bracket(alg, u, v)) * K22(i, j) / 4)
        elif profile == (2, 1, 1):
            i = next(i for i, weight in weights.items() if weight == 2)
            j, k = sorted(j for j, weight in weights.items() if weight == 1)
            u, v = by_slot[j][0][1], by_slot[k][0][1]
            heavy = by_slot[i]
            derivative = phi_derivative(i, j, k)
            if len(heavy) == 1:
                assert heavy[0][0] == 2
                value = triple(alg, heavy[0][1], u, v) * derivative
            else:
                assert tuple(d for d, x in heavy) == (1, 1)
                x, y = [x for d, x in heavy]
                value = (H(alg, x, y, u, v) * q(i, j) * q(i, k)
                         + a2 * metric(alg, x, y) * metric(alg, u, v) * q(j, k)
                         + metric(alg, bracket(alg, x, y), bracket(alg, u, v)) * derivative / 2)
        else:
            assert profile == (1, 1, 1, 1), profile
            i, j, k, ell = sorted(by_slot)
            x, y, z, w = [by_slot[s][0][1] for s in (i, j, k, ell)]
            U = metric(alg, bracket(alg, x, y), bracket(alg, z, w))
            V = metric(alg, bracket(alg, x, z), bracket(alg, y, w))
            prefactor = roots[i] * roots[j] * roots[k] * roots[ell]
            value = (metric(alg, x, y) * metric(alg, z, w) * q(i, j) * q(k, ell)
                     + metric(alg, x, z) * metric(alg, y, w) * q(i, k) * q(j, ell)
                     + metric(alg, x, w) * metric(alg, y, z) * q(i, ell) * q(j, k)
                     + U * prefactor * inv(i, j) * inv(i, ell) * inv(j, k) * inv(k, ell)
                     - V * prefactor * inv(i, k) * inv(i, ell) * inv(j, k) * inv(j, ell))
        answer += source_coefficient * value / (m ** 4)
    return answer
