"""Exact certificate for crossing.md. Requires only Python's standard library.

All radial data and all jets are polynomials over Q(sqrt(2)).
No sampled spectrum, conformal-block library or optimizer is used.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import comb, factorial, isqrt
from functools import lru_cache


@dataclass(frozen=True)
class K:
    """a + b sqrt(2). Components are integers or Fractions."""

    a: object = 0
    b: object = 0

    def __bool__(self):
        return bool(self.a or self.b)

    def __neg__(self):
        return K(-self.a, -self.b)

    def __add__(self, v):
        return K(self.a + v.a, self.b + v.b) if isinstance(v, K) else K(self.a + v, self.b)

    __radd__ = __add__

    def __sub__(self, v):
        return self + (-v)

    def __rsub__(self, v):
        return (-self) + v

    def __mul__(self, v):
        if isinstance(v, K):
            return K(self.a*v.a + 2*self.b*v.b, self.b*v.a + self.a*v.b)
        return K(self.a*v, self.b*v)

    __rmul__ = __mul__

    def __truediv__(self, v):
        assert isinstance(v, (int, F))
        return self * (F(1) / v)

    def __pow__(self, n):
        assert type(n) is int and n >= 0
        out = K(1)
        for _ in range(n):
            out *= self
        return out


ROOT = K(0, 1)
R = 3 - 2*ROOT
X = F("0.51815")
X_RADIUS = F("0.00015")
ORDER = 9
WEIGHT = [
    9867569638835,
    7739528178610, -3625941875874,
    -1378193835580, 4043870076188, -4377872390713,
    53405183028, -329670661348, 520596817943, -181563404442,
    -5687674776, 34193025742, -56125293285, 35564773876, -13395486868,
]
DERIV = [(d-j, j) for d in range(1, ORDER+1, 2) for j in range(0, d+1, 2)]
assert len(DERIV) == len(WEIGHT)


# Ordinary polynomials with the lowest coefficient first.
def add(p, q):
    out = [0] * max(len(p), len(q))
    for i, v in enumerate(p):
        out[i] = v
    for i, v in enumerate(q):
        out[i] += v
    return out


def scale(p, v):
    return [u*v for u in p]


def mul(p, q):
    if not p or not q:
        return []
    out = [0] * (len(p)+len(q)-1)
    for i, u in enumerate(p):
        if u:
            for j, v in enumerate(q):
                if v:
                    out[i+j] += u*v
    return out


def power(p, n):
    out = [1]
    for _ in range(n):
        out = mul(out, p)
    return out


def shift(p, start):
    """Replace z by start + z."""
    q = [0] * len(p)
    for i, v in enumerate(p):
        if v:
            for j in range(i+1):
                q[j] += v * (comb(i, j)*start**(i-j))
    return q


def prod(polys):
    out = [1]
    for poly in polys:
        out = mul(out, poly)
    return out


# Total-degree jets in (t,w).
def jmul(g, h):
    out = {}
    for (i, j), u in g.items():
        for (m, n), v in h.items():
            if i+j+m+n <= ORDER:
                k = (i+m, j+n)
                out[k] = out.get(k, 0) + u*v
    return {k: v for k, v in out.items() if v}


def jadd(g, h, factor=1):
    out = dict(g)
    for k, v in h.items():
        out[k] = out.get(k, 0) + factor*v
    return out


def jpow(g, m):
    out = {(0, 0): K(1)}
    for _ in range(m):
        out = jmul(out, g)
    return out


def jet_weight():
    """Q as a dictionary (E-degree, J-degree, box-degree) -> K.
    J = j(j+1), x = X + X_RADIUS * xi, |xi| <= 1.
    """
    # u'(t)^2 = 2/(1+exp(sqrt(2)t)), u'(0)=1, u=log(rho(z(t))).
    sq, der = [K(1)], [K(1)]
    for n in range(1, ORDER):
        sq.append(-sum(sq[n-i]*ROOT**i/(2*factorial(i)) for i in range(1, n+1)))
        der.append((sq[n]-sum(der[n-i]*der[i] for i in range(1, n)))/2)
    assert der[1] == -ROOT/4 and der[2] == K(F(-1, 16))
    even, odd = {}, {}
    for n in range(1, ORDER+1):
        for j in range(n+1):
            (odd if j % 2 else even)[n-j, j] = der[n-1]*comb(n, j)/n
    # s = 2(cosh(odd)-1), P_j(1+s/2) as a polynomial in J.
    s = {}
    for k in range(2, ORDER+1, 2):
        s = jadd(s, jpow(odd, k), F(2, factorial(k)))
    leg = [{} for _ in range(1+ORDER//2)]
    coeff = [F(1)]
    for k in range(len(leg)):
        sk = jpow(s, k)
        for j, factor in enumerate(coeff):
            leg[j] = jadd(leg[j], sk, factor)
        coeff = scale(mul(coeff, [-k*(k+1), 1]), F(1, 4*(k+1)**2))
    base = {(n, 0): (-ROOT*X)**n / factorial(n) for n in range(ORDER+1)}
    ans = {}
    for m in range(ORDER+1):
        amp = jmul(base, jpow(even, m))
        for j in range(1+(ORDER-m)//2):
            series = jmul(amp, leg[j])
            for h in range(ORDER-m-2*j+1):
                val = sum(factorial(i)*factorial(k)*a*series.get((i-h, k), 0)
                          for (i, k), a in zip(DERIV, WEIGHT) if i >= h)
                if val:
                    ans[m, j, h] = val*(-ROOT*X_RADIUS)**h/(factorial(m)*factorial(h)*10**13)
    return ans


# Legendre transitions. Return sparse maps j -> rational coefficients.
def angular_add(*pairs):
    out = {}
    for c, poly in pairs:
        for j, v in poly.items():
            out[j] = out.get(j, 0)+c*v
    return {j:v for j, v in out.items() if v}


def z_times(poly):
    out = {}
    for j, v in poly.items():
        out[j+1] = out.get(j+1, 0)+F(j+1, 2*j+1)*v
        if j:
            out[j-1] = out.get(j-1, 0)+F(j, 2*j+1)*v
    return out


def cheb(poly, n, second):
    a, b = poly, angular_add((2 if second else 1, z_times(poly)))
    for _ in range(n):
        a, b = b, angular_add((2, z_times(b)), (-1, a))
    return a


@lru_cache(None)
def transition(m, j):
    f0 = {j: F(1)}
    f1 = angular_add((j, z_times(f0)), (-j, {j-1: F(1)} if j else {}))
    d0 = angular_add((4, cheb(f1, 2*m-1, True)))
    d1 = angular_add((4, cheb(f0, 2*m, False)), (2, f0))
    return {k: (d0.get(k, 0), d1.get(k, 0)) for k in set(d0) | set(d1)}


def block_basis(delta, ell, depth):
    """(D, {(n,j): D * B_{n,j}}) in z = Delta - delta, D>0 on z>=0.
    All entries in this routine are rational.
    """
    common = [1]
    coeff = {(0, ell): [F(1)]}
    for n in range(1, depth+1):
        tmp = {}
        for (m, j), poly in coeff.items():
            for k, (u, v) in transition(n-m, j).items():
                tmp[k] = add(tmp.get(k, []), mul(poly, [u+v*(delta+2*m), v]))
        tmp = {j:v for j, v in tmp.items() if any(v)}
        assert all(max(0, ell-2*n) <= j <= ell+2*n and j % 2 == 0 for j in tmp)
        denom = {j: [2*n*(2*delta+2*n-3)+j*(j+1)-ell*(ell+1), 4*n] for j in tmp}
        assert all(v[0] > 0 for v in denom.values())
        factor = prod(denom.values())
        common = mul(common, factor)
        coeff = {k:mul(poly, factor) for k, poly in coeff.items()}
        for j, poly in tmp.items():
            coeff[n, j] = mul(poly, prod(v for k, v in denom.items() if k != j))
    return common, coeff


def state_poly(q, j):
    """Columns h of powers xi^h, each column a polynomial in E."""
    out = [[K()]*(ORDER+1-h) for h in range(ORDER+1)]
    for (m, k, h), value in q.items():
        out[h][m] += value*(j*(j+1))**k
    return out


def block_poly(q, delta, ell, depth):
    den, coeff = block_basis(delta, ell, depth)
    # Before applying Q, collect the moments of the common-denominator block.
    out = [[] for _ in range(ORDER+1)]
    states = {}
    for (n, j), numerator in coeff.items():
        if j not in states:
            states[j] = state_poly(q, j)
        weight = R**(2*n)
        for h, poly in enumerate(states[j]):
            term = mul(numerator, scale(shift(poly, delta+2*n), weight))
            out[h] = add(out[h], term)
    return den, out

# Power coefficients -> Bernstein controls. All transformations are exact.
def bern(p, n, width=F(1)):
    p = p+[0]*(n+1-len(p))
    assert len(p) == n+1
    if width is None:
        # (1-t)^n p(t/(1-t)), 0 <= t <= 1
        return [v * F(1, comb(n, i)) for i, v in enumerate(p)]
    q = [v*F(1, comb(n, i))*width**i for i, v in enumerate(p)]
    return [sum(q[i]*comb(j, i) for i in range(j+1)) for j in range(n+1)]


DIGITS = 10**110
LOW = isqrt(2*DIGITS**2)
GRID = 10**45


def enclosure(value):
    """Directed integer bound for GRID * value, including sqrt(2)."""
    z = value if isinstance(value, K) else K(value)
    a, b = F(z.a)*GRID, F(z.b)*GRID/DIGITS
    x0 = a+b*LOW
    x1 = x0+b
    return min(x0, x1)//1, -((-max(x0, x1))//1)


def pack(vec):
    """Flatten the intervals for a control with its xi polynomial."""
    return [n for a in vec for n in enclosure(a)]


def negative(c):
    # Upper end of the constant plus absolute values of all xi terms.
    return c[1]+sum(max(-c[i], c[i+1]) for i in range(2, len(c), 2)) < 0


def split(row):
    """Two de Casteljau tables at 1/2. Scale every output by 2^degree."""
    n = len(row)-1
    left, right = [], []
    for k in range(n+1):
        left.append([a << (n-k) for a in row[0]])
        right.append([a << (n-k) for a in row[-1]])
        row = [[x+y for x, y in zip(u, v)] for u, v in zip(row, row[1:])]
    return left, right[::-1]


def check(row, depth=0, idx=0):
    if all(negative(c) for c in row):
        return 1, depth
    if depth >= 24:
        raise AssertionError(("unproved Bernstein interval", idx, 2**depth))
    l, r = split(row)
    a, b = check(l, depth+1, idx*2)
    c, d = check(r, depth+1, idx*2+1)
    return a+c, max(b, d)


def check_high(q):
    # Energy E = 16/(1-t), J = v E(E-1).
    # Clear (1-t)^9. b[v-degree][xi-degree] is a polynomial in t.
    b = [[[] for _ in range(ORDER+1)] for _ in range(1+ORDER//2)]
    for (m, j, h), val in q.items():
        term = mul(power([15, 1], j), power([1, -1], ORDER-m-2*j))
        b[j][h] = add(b[j][h], scale(term, val*16**(m+j)))
    grid = [[bern(p, ORDER) for p in row] for row in b]
    data = []
    for i in range(ORDER+1):
        vals = [bern([row[h][i] for row in grid], ORDER//2) for h in range(ORDER+1)]
        data.append([pack(vec) for vec in zip(*vals)])
    # Sufficient to certify each t-Bernstein coefficient on the v interval.
    return [check(row) for row in data]


def low(q, delta, j, depth, width=None):
    _, cols = block_poly(q, F(delta), j, depth)
    n = max(map(len, cols))-1
    rows = zip(*(bern(col, n, width) for col in cols))
    return check([pack(v) for v in rows])


def verify():
    assert LOW**2 < 2*DIGITS**2 < (LOW+1)**2
    q = jet_weight()
    print("all E >= 16", check_high(q), flush=True)
    # Stress and identity. Only the constant terms in Delta-3 are needed.
    den, cols = block_poly(q, F(3), 2, 7)
    stress = scale(mul([col[0] for col in cols], power([X, X_RADIUS], 2)), (4*R)**3/den[0])
    identity = [p[0] for p in state_poly(q, 0)]
    assert negative(pack(identity))
    assert negative(pack(add(identity, scale(stress, F(20, 19)))))
    print("identity and stress at c=19/20 are negative in combination", flush=True)
    print("energy", low(q, "1.20", 0, 7, F("0.215")), flush=True)
    for j, gap, depth in [(0, "3.82", 7), (2, "5.4", 6), (4, 5, 6), (6, 7, 5),
                          (8, 9, 4), (10, 11, 3), (12, 13, 2), (14, 15, 1)]:
        assert F(gap) + 2*(depth+1) >= 16
        print("spin", j, "gap", gap, low(q, gap, j, depth), flush=True)
    print("certificate verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please enable Python assertions.")
    verify()
