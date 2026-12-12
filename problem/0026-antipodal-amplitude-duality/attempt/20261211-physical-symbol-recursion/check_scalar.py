# /// script
# requires-python = ">=3.10"
# dependencies = ["sympy>=1.12"]
# ///
"""Exact polynomial and tensor identities for scalar.md, with no sampling."""

import sys
from collections import defaultdict
from functools import cache
from itertools import combinations, permutations, product
from math import prod

sys.dont_write_bytecode = True

from sympy import QQ
from sympy.polys.rings import ring

R, x, y, a, b = ring("x,y,a,b", QQ)
zero, one = R(0), R(1)
fund = tuple(range(4))
holes = tuple(combinations(fund, 2))


def parity(p):
    return (-1) ** sum(s > t for j, t in enumerate(p) for s in p[:j])


def metric(A, B):
    return 0 if set(A) & set(B) else parity(A+B)


def dual(A):
    return tuple(i for i in fund if i not in A)


def clean(vector):
    return {k: v for k, v in vector.items() if v}


def wedge(A, B):
    i, j = A
    k, l = B
    return {(i, j, k, l): one, (j, i, k, l): -one,
            (i, j, l, k): -one, (j, i, l, k): one}


def r44(vector, d, i):
    out = defaultdict(lambda: zero)
    for p, v in vector.items():
        other = p[:i] + (p[i+1], p[i]) + p[i+2:]
        out[p] += v
        out[other] -= d*v
    return clean(out)


def r66(vector, d):
    out = defaultdict(lambda: zero)
    for p, v in vector.items():
        A, B = p[-2:]
        out[p] -= (d-2)*v
        out[p[:-2]+(B, A)] += d*(d-2)*v
        if metric(A, B):
            for C in holes:
                out[p[:-2]+(C, dual(C))] += d*metric(A, B)*metric(C, dual(C))*v
    return clean(out)


def lax(vector, value, i):
    """u-x minus the sum of the two auxiliary transpositions on a wedge."""
    out = defaultdict(lambda: zero)
    for p, v in vector.items():
        out[p] += value*v
        for j in range(2):
            aux = p[i][j]
            new = p[i][:j] + (p[0],) + p[i][j+1:]
            if new[0] == new[1]:
                continue
            key = (aux,) + p[1:i] + (tuple(sorted(new)),) + p[i+1:]
            out[key] -= parity(new)*v
    return clean(out)


def fusion_and_rll():
    for A, B in product(holes, repeat=2):
        initial = wedge(A, B)
        for i, u in [(1, x+1), (0, x), (2, x), (1, x-1)]:
            initial = r44(initial, u, i)
        rhs = defaultdict(lambda: zero)
        for (C, D), v in r66({(A, B): one}, x).items():
            for p, w in wedge(C, D).items():
                rhs[p] += x*(x+1)*v*w
        assert initial == clean(rhs)
        for i in fund:
            state = {(i, A, B): one}
            lhs = lax(lax(r66(state, x), y+x, 2), y, 1)
            rhs = r66(lax(lax(state, y, 2), y+x, 1), x)
            assert lhs == rhs


def unpaired(U, V):
    """Belitsky seed, with independent final spectral parameters in the recursion."""
    n = len(U)

    @cache
    def coefficient(sig, v):
        for i in range(n-1):
            if sig.index(i) > sig.index(i+1):
                prev = tuple(2*i+1-j if j in (i, i+1) else j for j in sig)
                crossed = v[:i]+(v[i+1], v[i])+v[i+2:]
                d = v[i]-v[i+1]
                return ((1-d)*coefficient(prev, crossed)-coefficient(prev, v)).exquo(d)
        return prod(((2-U[j]+v[i])*(3-U[i]+v[j])
                     for j in range(n) for i in range(j)), start=one)

    result = {p: coefficient(p, V) for p in permutations(range(n))}
    coefficient.cache_clear()
    return result


def cycle_count(p):
    total = 0
    for i in range(len(p)):
        j = p[i]
        while i < j:
            j = p[j]
        total += int(i == j)
    return total


def cross_holes(k, z, w):
    """Central pair. External spinor count k is 0 or 1."""
    U = (a,)*k + (z, z-1)
    V = (w, w-1) + (b,)*k
    c = unpaired(U, V)
    denominator = (3-z+w)*(2-z+w)*((2-a+w)*(3-z+b))**k
    result = defaultdict(lambda: zero)
    for ext in product(fund, repeat=2*k):
        for A, B in product(holes, repeat=2):
            left = ext[:k]+A
            right = dual(B)+ext[k:]
            value = sum((v for p, v in c.items()
                         if all(left[i] == right[j] for i, j in enumerate(p))),
                        start=zero)
            result[ext+(A, B)] = 2*metric(B, dual(B))*value.exquo(denominator)
    return clean(result)


def scalar_creation(A, B, C, D):
    U = (A, A-1, B, B-1)
    V = (C, C-1, D, D-1)
    denominator = prod((3-i+j)*(2-i+j) for i in (A, B) for j in (C, D))
    ti, tp, tk = zero, zero, zero
    for p, value in unpaired(U, V).items():
        ti += value*4**cycle_count(p)
        tp += value*4**cycle_count(tuple((i+2) % 4 for i in p))
        tk += value*6*parity(p)
    # O(6) pairing Gram matrix has diagonal 36 and off-diagonal 6.
    measured = tuple((8*s-(ti+tp+tk)).exquo(240*denominator) for s in (tk, ti, tp))
    expected = ((A-D-3)*(B-C-2)*((A-C-2)*(B-D-3)-(C-D)+2),
                -(A-B-2)*(B-C-2)*(C-D-2)*(A-D-3),
                (A-B-2)*(C-D-2)*((A-C-2)*(B-D-3)-(C-D)+1))
    assert measured == tuple(4*e for e in expected)
    return measured


def central_watson():
    for k in range(2):
        lhs = {p: (x+1)*(x+2)*v for p, v in cross_holes(k, x, zero).items()}
        assert lhs == r66(cross_holes(k, zero, x), x)
    # k=2 after projecting the spectators to the two exterior wedges.
    p = scalar_creation(a, x, zero, b)
    s = scalar_creation(a, zero, x, b)
    rhs = (-(x-2)*s[0]+x*(x-2)*s[1],
           -(x-2)*s[1]+x*(x-2)*s[0],
           (x-2)*(x-1)*s[2]+x*(6*s[2]+s[0]+s[1]))
    assert tuple((x+1)*(x+2)*v for v in p) == rhs


@cache
def polynomial(X, Y):
    """Equation (2), with one common Vandermonde and exact division."""
    if not Y:
        return one
    result = zero
    for i, y0 in enumerate(Y):
        rest = Y[:i]+Y[i+1:]
        factor = prod((u-v for u, v in combinations(rest, 2)), start=one)
        factor *= (-1)**i * polynomial(X[1:], rest)
        for sign in (1, -1):
            term = sign*(X[0]-y0+2*sign)
            term *= prod(((X[0]-v)**2-4)*(y0-v+3*sign) for v in rest)
            term *= prod((u-y0+sign)*(u-y0+2*sign) for u in X[1:])
            result += factor*term
    return result.exquo(4*prod((u-v for u, v in combinations(Y, 2)), start=one))


def closed_form(X, Y, T):
    denominator = prod(((u-v)**2-9 for u, v in combinations(T, 2)), start=one)
    for t in T:
        denominator *= prod((u-t+2 for u in X), start=one)
        denominator *= prod((v-t-3 for v in Y), start=one)
    m = len(T)
    scale = 2**m*(-1)**(m*len(X)+m*(m-1)//2)
    return scale*polynomial(X+tuple(t+1 for t in T), Y+T).exquo(denominator)


def traces():
    """Compare the independent permutation tensors and the two-colour sum."""
    for n, m in [(0, 1), (0, 2), (0, 3), (1, 0), (1, 1), (1, 2)]:
        T = ((a, b)[:m] if n else (a, b, zero)[3-m:])
        X, Y = ((x,), (zero,)) if n else ((), ())
        U = T + ((x, x-1) if n else ())
        V = ((zero, -one) if n else ()) + T[::-1]
        target = tuple(len(U)-1-i for i in range(m)) + ((0, 1) if n else ())
        numerator = zero
        for p, value in unpaired(U, V).items():
            loops = cycle_count(tuple(target.index(i) for i in p))
            numerator += 4**loops*value
        normalization = R(2**m)
        if n:
            normalization *= 12*(2-x)*(3-x)*prod((3-x+t)*(2-t) for t in T)
        direct = (-1)**(m*(m-1)//2)*numerator.exquo(normalization)
        assert direct == closed_form(X, Y, T)
    # The six-scalar block and the homogeneous order at its first cycle.
    block = polynomial((x, R(3), one), (y, R(2), zero))
    assert block*2 == 15*x*(x-4)*(x+1)*(x+2)*(y-5)*(y-4)*(y-3)*(y+1)
    t = x
    assert polynomial((R(2), R(2)+t, one), (zero, one, y)).evaluate([(x, 0), (y, 0)]) == 186624
    polynomial.cache_clear()


def endcap():
    """Four-scalar terminal tensor in the ordered (14, 13, 12) pairing basis."""
    e0 = (one, zero, zero)
    e2 = (zero, zero, one)

    def D(d):
        return (d-1)*(d-2)

    def B(i, z, source):
        k = 0 if i == 2 else 2
        out = [zero]*3
        for j, v in enumerate(source):
            out[k] += z*v*(6 if j == k else 1)
            out[j] -= (z-2)*v
            out[j if j == k else 3-j-k] += z*(z-2)*v
        return tuple(out)

    def scale(c, v):
        return tuple(c*w for w in v)

    assert B(1, -x-2, B(2, -x, e2)) == scale(D(x+2)*D(-x-2), e0)
    assert B(1, x, B(2, x+y, B(1, y, e2))) == B(2, y, B(1, x+y, B(2, x, e2)))

    # Formal spectral points (x,y,a,0), alternating signs.
    nodes = (zero, R(-2), y, y-2)
    values = (scale(D(y)*D(-a), e0), B(3, -a, B(2, -y, e2)),
              B(2, a-y, B(3, -y, e0)), scale(D(a-y)*D(y), e2))
    delta = prod(u-v for u, v in combinations(nodes, 2))
    normalized = [zero]*3
    for i, v in enumerate(values):
        rest = nodes[:i]+nodes[i+1:]
        term = (-1)**i*prod(u-w for u, w in combinations(rest, 2))*prod(x-u for u in rest)
        for j in range(3):
            normalized[j] += v[j]*term
    normalized = tuple(p.exquo(2*delta) for p in normalized)

    # Independent formulas from FFOPE III, "4scalarM".
    def s2(p, q, r, s):
        return ((p-s)*(p-q+2)*(q-r+2)*(r-s+2)).exquo(R(4))

    def s1(p, q, r, s):
        d, e = q-p, s-r
        num = (d*e+1)*(d+2)*(e+2)*s2(p, q, r, s)-D(d)*D(e)*s2(q, p, s, r)
        return num.exquo((-d-e)*(d+2)*(e+2))

    assert normalized == (s1(x, y, a, zero), s2(x, y, a, zero), s1(y, a, zero, x+2))


def homogeneous_endcap():
    """Construct and check the eight-scalar homogeneous solution of (41)."""
    from fractions import Fraction
    from collections import deque

    slots = tuple(range(8))

    def pairings(indices):
        if not indices:
            yield ()
            return
        for j in range(1, len(indices)):
            for d in pairings(indices[1:j]+indices[j+1:]):
                yield ((indices[0], indices[j]),)+d

    diagrams = tuple(pairings(slots))

    def move(d, perm):
        return tuple(sorted(tuple(sorted((perm[i], perm[j]))) for i, j in d))

    def relabel(vector, perm):
        return {move(d, perm): v for d, v in vector.items()}

    def swap(i):
        return slots[:i]+(i+1, i)+slots[i+2:]

    def cup(d, i):
        if (i, i+1) in d:
            return d, 6
        mate = {v: u for pair in d for u, v in (pair, pair[::-1])}
        perm = list(slots)
        perm[mate[i]], perm[i+1] = i+1, mate[i]
        return move(d, perm), 1

    def symmetric_minus_trace(vector, i):
        out = defaultdict(int)
        for d, v in vector.items():
            out[d] += v
            out[move(d, swap(i))] += v
            other, count = cup(d, i)
            out[other] -= count*v
        return out

    # The leading coefficient is the determinant of the two groups of four slots.
    seeds = {4: {tuple(enumerate(p)): parity(p) for p in permutations(slots[4:])}}
    assert sum(v*6**cycle_count(tuple(j-4 for _, j in d))
               for d, v in seeds[4].items()) == 360

    @cache
    def coeff(marks):
        perm = marks+tuple(j for j in slots if j not in marks)
        return {d: v*parity(perm) for d, v in relabel(seeds.get(len(marks), {}), perm).items()}

    # Generate the lower coefficients using the last identity in (42).
    for k in (3, 2, 1, 0):
        rhs = {i: symmetric_minus_trace(coeff(slots[:k]+(i,)), i) for i in range(k, 7)}
        seed = {d: Fraction(rhs[6][d], 2) for d in diagrams if (6, 7) in d}
        queue = deque(seed)
        while queue:
            d = queue.popleft()
            for i in range(7):
                if i+1 == k:
                    continue
                other = move(d, swap(i))
                value = (0 if i < k else rhs[i][d])-seed[d]
                if other in seed:
                    assert seed[other] == value
                else:
                    seed[other] = value
                    queue.append(other)
        assert len(seed) == len(diagrams) == 105
        seeds[k] = clean(seed)

    # Verify every instance, including the vanishing coefficients above degree four.
    for k in range(9):
        for marks in combinations(slots, k):
            v = coeff(marks)
            for i in range(7):
                if i in marks and i+1 in marks:
                    assert relabel(v, swap(i)) == {d: -c for d, c in v.items()}
                elif i in marks or i+1 in marks:
                    alternate = tuple(sorted(set(marks) ^ {i, i+1}))
                    assert relabel(v, swap(i)) == {d: -c for d, c in coeff(alternate).items()}
                else:
                    rhs = symmetric_minus_trace(coeff(tuple(sorted(marks+(i,)))), i)
                    for d in diagrams:
                        assert v.get(d, 0)+v.get(move(d, swap(i)), 0) == rhs[d]
            # Rotate (p_1,...,p_8) to (p_2,...,p_8,p_1+2).
            turn = slots[1:]+(0,)
            moved = tuple(sorted((j-1) % 8 for j in marks))
            rhs = relabel(coeff(moved), turn)
            if 0 not in marks:
                for d, value in relabel(coeff(moved+(7,)), turn).items():
                    rhs[d] = rhs.get(d, 0)+2*value
            assert v == {d: -value for d, value in rhs.items() if value}
            reflected = tuple(7-i for i in marks[::-1])
            assert v == {d: (-1)**k*c for d, c in relabel(coeff(reflected), slots[::-1]).items()}
    coeff.cache_clear()


if __name__ == "__main__":
    fusion_and_rll()
    central_watson()
    traces()
    endcap()
    homogeneous_endcap()
    print("Exact fusion, RLL, central Watson, trace and both endcap checks passed.")
