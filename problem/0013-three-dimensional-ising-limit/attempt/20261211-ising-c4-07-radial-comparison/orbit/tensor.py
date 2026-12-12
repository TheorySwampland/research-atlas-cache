"""Exact arithmetic checks for the homogeneous T, theta, theta ansatz."""
from collections import defaultdict
from fractions import Fraction as F
from math import comb


class Poly(dict):
    def __init__(self, terms=()):
        d = defaultdict(F)
        for key, value in terms:
            d[key] += value
        super().__init__((key, val) for key, val in d.items() if val)

    def __add__(self, other):
        return Poly([*self.items(), *other.items()])

    def __mul__(self, other):
        if not isinstance(other, Poly):
            return Poly((k, v * other) for k, v in self.items())
        return Poly((tuple(i + j for i, j in zip(a, b)), x * y)
                    for a, x in self.items() for b, y in other.items())

    __rmul__ = __mul__

    def __neg__(self):
        return self * -1

    def __sub__(self, other):
        return self + (-other)

    def deriv(self, n):
        def parts():
            for k, v in self.items():
                a = list(k)
                a[n] -= 1
                yield tuple(a), v * k[n]
        return Poly(parts())

    def flip(self, n=0):
        j = 1 if n == 0 else 2
        return Poly(((k[j], k[1], k[0]) if j == 2 else (k[1], k[0], k[2]), v)
                    for k, v in self.items())

    def show(self):
        ans = []
        for (i,j,k), a in sorted(self.items()):
            ans.append(str(a) + "".join(label + ("^"+str(n) if n != 1 else "")
                                       for label,n in zip("uvw",(i,j,k)) if n))
        return " + ".join(ans).replace("+ -", "- ") or "0"

    def specialize(self, s, tp=0):
        # u=1, v=1+2xt+t^2, w=t^2. Return coefficients in t^s x^tp.
        a = F()
        for (i,j,k), val in self.items():
            even = s - 2*k - tp
            if even < 0 or even % 2 or even//2+tp > j:
                continue
            a += val * comb(j,tp) * 2**tp * comb(j-tp,even//2)
        return a


def mon(i,j,k):
    return Poly([((i,j,k), F(1))])


u, v, w = (mon(1,0,0), mon(0,1,0), mon(0,0,1))
h = (u + v - w)*F(1,2)
Z = Poly()


def gen(maxpole=3):
    for m, deg, sym in ((0,3,True),(1,2,False),(2,2,True)):
        for i in range(deg + maxpole + 1):
            for j in range(deg + maxpole + 1-i):
                if sym and j < i:
                    continue
                a = mon(i,j,deg-i-j)
                if sym and j != i:
                    a += a.flip()
                arr = [Z,Z,Z]
                arr[m] = a
                yield tuple(arr)


def trace(a,b,d):
    return 3*a + v*b + u*b.flip() + 2*h*d


def div(a,b,d):
    return ((2*u*a.deriv(0) - 5*a) +
            (2*u*v*b.deriv(0)+2*h*v*b.deriv(1)-3*(v+h)*b) +
            (2*u*h*d.deriv(0)+2*u*v*d.deriv(1)-(u+5*h)*d))


def conditions(a,b,d,no_log=False):
    c = b.flip()
    out = {}
    def require(key, expr):
        for k,val in expr.items():
            out[(key,k)] = val
    require("div", div(a,b,d))
    tr = trace(a,b,d)
    require("sym", tr - tr.flip(1))
    out["a0"] = sum(val for (i,j,k), val in a.items() if not i)
    out["b0"] = sum(val for (i,j,k), val in b.items() if not i)
    for key, expr, cap in (("normal",v*a,0), ("AA",v*v*b + c + 2*v*d,0),
                           ("An",c+v*d,-1), ("nn",c,-2)):
        for s in range(-6,cap+1):
            for p in range(7):
                val = expr.specialize(s,p)
                if val:
                    out[(key,s,p)] = val
    if no_log:
        # trace is symmetric on solutions, so use w->0.
        out["log"] = tr.specialize(2,0)+tr.specialize(2,2)/3
    return out


def solve(terms, check):
    allrows = {}
    m = len(terms)
    for j, entry in enumerate(terms):
        for key, val in check(*entry).items():
            if val:
                row = allrows.setdefault(key, [F(0)] * m)
                row[j] = F(val)
    pivots = {}
    for row in allrows.values():
        for j in range(m):
            if not row[j]:
                continue
            if j in pivots:
                row = [x - row[j]*y for x,y in zip(row,pivots[j])]
            else:
                pivots[j] = [x / row[j] for x in row]
                break
    out = []
    for j in range(m):
        if j in pivots:
            continue
        vec = [F(0)]*m
        vec[j] = F(1)
        for i in sorted(pivots,reverse=True):
            vec[i] = -sum(x*y for x,y in zip(vec,pivots[i]))
        T = tuple(sum((c*t[k] for c,t in zip(vec,terms)),Z)
                  for k in range(3))
        assert not any(check(*T).values())
        out.append(T)
    return out


def report(extra=False):
    S = solve(list(gen()), lambda a,b,d:conditions(a,b,d,extra))
    print("dimension",len(S),"no_log",extra)
    for i,(a,b,d) in enumerate(S):
        tr = trace(a,b,d)
        print(i,"tr=",tr.show(), "log=", tr.specialize(2,0)+tr.specialize(2,2)/3)
        print("  a=",a.show(),"\n  b=",b.show(),"\n  d=",d.show())


if __name__ == "__main__":
    report()
    report(True)
