"""Exact finite-field certificates for the three-point family. No period values."""
from __future__ import annotations

from collections import Counter, defaultdict
from functools import cache
from itertools import product
import argparse
import json

P = 8191
assert all(P % i for i in range(2, 91))


def lyndon(w):
    return bool(w) and all(w < w[i:] for i in range(1, len(w)))


@cache
def bracket_expansion(w: str):
    """Standard Lyndon bracketing in the free associative algebra."""
    if len(w) == 1:
        return {w: 1}
    j = next(i for i in range(1, len(w)) if lyndon(w[i:]))
    a, b = bracket_expansion(w[:j]), bracket_expansion(w[j:])
    c = Counter()
    for u, x in a.items():
        for v, y in b.items():
            c[u+v] += x*y
            c[v+u] -= x*y
    return {v: x for v, x in c.items() if x}


def binary_lyndon(n):
    for bits in product("01", repeat=n-2):
        w = "0" + "".join(bits) + "1"
        if lyndon(w):
            yield w


def compositions(n):
    if not n:
        yield ()
        return
    for first in range(1, n+1):
        for after in compositions(n-first):
            yield (first,)+after


def convergent(n):
    return [a for a in compositions(n) if a[-1] > 1]


def stuffle(a, b):
    if not a or not b:
        yield a+b
        return
    for c in stuffle(a[1:], b):
        yield (a[0],)+c
    for c in stuffle(a, b[1:]):
        yield (b[0],)+c
    for c in stuffle(a[1:], b[1:]):
        yield (a[0]+b[0],)+c


@cache
def word(a):
    return "".join("1" + "0"*(i-1) for i in a)


class PackedRank:
    """All lanes have 32 bits. A single scaled addition is < P^2+P."""
    def __init__(self, n):
        self.n = n
        self.one = ((1 << (32*n))-1)//((1 << 32)-1)
        self.mask = P*self.one
        self.pivots = {}

    def reduce(self, z):
        # Two 13-bit chunks, with 2**13 = 1 mod P.
        a = (z & self.mask) + ((z >> 13) & self.mask)
        return a - (((a+self.one) >> 13) & self.one)*P

    def add(self, z):
        while z:
            j = ((z & -z).bit_length()-1)//32
            a = (z >> (32*j)) & P
            r = self.pivots.get(j)
            if r is None:
                self.pivots[j] = self.reduce(z * pow(a, -1, P))
                return True
            z = self.reduce(z + (P-a)*r)
        return False

    def nullspace(self):
        for i in range(self.n):
            if i not in self.pivots:
                u = [0]*self.n
                u[i] = 1
                for j in sorted(self.pivots, reverse=True):
                    z = self.pivots[j]
                    u[j] = -sum(((z >> (32*k)) & P)*u[k]
                                for k in range(j+1, self.n) if u[k]) % P
                yield u


def odd_words(n, least=3):
    if n == 0:
        yield ()
    for a in range(least, n+1, 2):
        for rest in odd_words(n-a, least):
            yield (a,)+rest


def lie_words(n):
    return sorted(w for w in odd_words(n) if lyndon(w))


def generator(n):
    """Stop once an upper bound meets the known motivic Lie dimension."""
    words = list(binary_lyndon(n))
    rows = defaultdict(int)
    for i, w in enumerate(words):
        for term, x in bracket_expansion(w).items():
            rows[term] += (x % P) << (32*i)
    # Every input row has entries < P.
    rk = PackedRank(len(words))
    target = len(words)-len(lie_words(n))
    flip = str.maketrans("01", "10")
    for w, row in rows.items():
        other = w[::-1].translate(flip)
        if w < other:
            rk.add(rk.reduce(row+rows.get(other,0)))
    checked = 0
    for i in range(1, n//2+1):
        for a in ([(1,)] if i == 1 else convergent(i)):
            for b in convergent(n-i):
                if len(rk.pivots) == target:
                    break
                v = 0
                for c in stuffle(a, b):
                    r = rows.get(word(c), 0)
                    if r:
                        if len(c) % 2:
                            r = (P*rk.one - r)
                        v = rk.reduce(v+r)
                rk.add(v)
                checked += 1
            if len(rk.pivots) == target:
                break
        if len(rk.pivots) == target:
            break
    if len(rk.pivots) != target:
        raise AssertionError((n, len(words), len(rk.pivots), target))
    depth_one = "1"+"0"*(n-1)
    for u in rk.nullspace():
        v = Counter()
        for x, w in zip(u, words):
            if x:
                for s, a in bracket_expansion(w).items():
                    v[s] += a*x
        if v[depth_one] % P:
            scale = pow(v[depth_one], -1, P)
            return ({s: (a*scale) % P for s, a in v.items() if a % P},
                    dict(weight=n, free_lie=len(words), rank=target,
                         tested_stuffle=checked, nullity=len(words)-target))
    raise AssertionError("depth one missing")


def tree(w):
    if len(w) == 1:
        return w[0]
    j = next(i for i in range(1, len(w)) if lyndon(w[i:]))
    return (tree(w[:j]), tree(w[j:]))


@cache
def weight(t):
    return t if isinstance(t, int) else sum(map(weight, t))


def graph_codes(length):
    # Last label 2, penultimate 0 using S3. Reversal is not required.
    for u in product("012", repeat=length-2):
        w = "".join(u)+"02"
        if all(x != y for x,y in zip(w,w[1:])):
            yield w


def test_graphs(n, generators):
    columns = [w for w in lie_words(n) if len(w) > 1]
    trees = [tree(w) for w in columns]

    @cache
    def evaluate(t, w):
        assert len(w) == weight(t)
        if isinstance(t, int):
            if "2" in w:
                return (evaluate(t,w.replace("2","1",1))
                        -evaluate(t,w.replace("2","0",1))) % P
            return generators[t].get(w,0)
        a,b = t
        return (ihara(a,b,w)-ihara(b,a,w)) % P

    def ihara(a,b,w):
        # b a + D_a(b), D_a(0)=0 and D_a(1)=a1-1a.
        m = weight(a)
        k = len(w)-m
        s = evaluate(b,w[:k])*evaluate(a,w[k:])
        for j in range(k):
            if w[j] == w[j+m] == "0":
                continue
            mult = evaluate(b,w[:j]+"1"+w[j+m+1:])
            if w[j+m] != "0":
                s += mult*evaluate(a,w[j:j+m])
            if w[j] != "0":
                s -= mult*evaluate(a,w[j+1:j+m+1])
        return s % P

    # Independent ordinary field elimination with a square minor witness.
    pivots = {}
    witnesses = []
    det = 1
    for u in graph_codes((n-3)//2):
        v = [(evaluate(t,u[::-1]+"01"+u+"1")
              -evaluate(t,u[::-1]+"10"+u+"1")) % P for t in trees]
        for j in range(len(v)):
            a = v[j]
            if not a:
                continue
            if j in pivots:
                v = [(x-a*y) % P for x,y in zip(v,pivots[j])]
            else:
                det = det*a*pow(-1,sum(i>j for i in pivots),P) % P
                pivots[j] = [x*pow(a,-1,P) % P for x in v]
                witnesses.append(u)
                break
        if len(pivots) == len(columns):
            break
    # Check the selected minor using Gaussian elimination with row swaps.
    mtx = [[(evaluate(t,u[::-1]+"01"+u+"1")
            -evaluate(t,u[::-1]+"10"+u+"1")) % P for t in trees]
           for u in witnesses]
    if len(pivots)==len(columns):
        verify = 1
        for j in range(len(columns)):
            i = next(i for i in range(j,len(columns)) if mtx[i][j])
            if i != j:
                verify *= -1
                mtx[i],mtx[j] = mtx[j],mtx[i]
            verify = verify*mtx[j][j] % P
            for i in range(j+1,len(columns)):
                f = mtx[i][j]*pow(mtx[j][j],-1,P)
                mtx[i] = [(x-f*y)%P for x,y in zip(mtx[i],mtx[j])]
        assert verify==det
    else:
        det = 0
    evaluate.cache_clear()
    return dict(weight=n, columns=columns, rank=len(pivots),
                codes=witnesses, determinant=det)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--through",type=int,default=17)
    args = parser.parse_args()
    data = dict(prime=P, generator=[], graph=[])
    generators = {}
    for n in range(3,args.through-5,2):
        generators[n], info = generator(n)
        data["generator"].append(info)
        bracket_expansion.cache_clear()
    for n in range(11,args.through+1,2):
        data["graph"].append(test_graphs(n,generators))
    print(json.dumps(data,indent=2))


if __name__ == "__main__":
    main()
