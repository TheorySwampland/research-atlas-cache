"""Pre-duality form-factor tails from arXiv:2012.12286v2, through g^10.

read_tail(root, "yyyy") returns d_yyyy, divided by F_0. The keys are
(loop, log(v) power, tuple of U=0 and B=1), as in check_match.py.
root points to the old work directory. Letters are read rightmost first.
"""

from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import cache
from hashlib import sha256
from itertools import product
from math import comb, factorial, lcm
from pathlib import Path
import re
import sys


SOURCE = "source/arxiv-2012.12286v2/anc/cEandRsymbols.txt"
DIGEST = "34099198db05c27a8d13f9f5bbc5e1d7e2e604f5f9598fde15a1c0a13e4135c9"
ALPHABET = "uvwxyz"
ROTATE = [bytes.maketrans(bytes(range(6)), bytes((i+j) % 3 + 3*(i//3)
                                               for i in range(6))) for j in range(3)]
# The projected alphabet here is U, B, log(v), zero.
PHI = bytes.maketrans(bytes(range(6)), bytes((0, 2, 1, 1, 3, 0)))
DUAL = {
    "x": tuple(F(i, 2) for i in (0, 1, 1, 1, 0, 0)),
    "y": tuple(F(i, 2) for i in (1, 0, 1, 0, 1, 0)),
    "z": tuple(F(i, 2) for i in (1, 1, 0, 0, 0, 1)),
    "l": (0, 1, 0, 0, 0, 0),
    "R": (0, 0, 0, 0, 0, -1),
}


def encode(s):
    for old, new in zip("uvw", "xyz"):
        s = s.replace("1-" + old, new)
    return bytes(ALPHABET.index(i) for i in s.replace(",", ""))


def clean(t):
    return {w: c for w, c in t.items() if c}


@cache
def load(root):
    """Read the SB data and the linear reconstruction rules, without evaluation."""
    raw = (root / SOURCE).read_bytes()
    if sha256(raw).hexdigest() != DIGEST:
        raise ValueError("wrong version of cEandRsymbols.txt")
    assignment = re.compile(r"^(cE|R)([1-5])symb(?:Coprod\[([^\]]+)\])?\s*=\s*([^;]+);", re.M)
    entries = re.compile(r"([+-]?\d+)\*SB\[([uvwxyz,]+)\]")
    blocks, rules = defaultdict(dict), defaultdict(dict)
    for typ, num, tail, body in assignment.findall(raw.decode("ascii")):
        key = typ, int(num)
        suffix = encode(tail)
        body = "".join(body.split())
        if "SB[" in body:
            terms = entries.findall(body)
            if "".join(c+"*SB["+w+"]" for c, w in terms) != body:
                raise ValueError(("unparsed SB data", key, tail))
            block = {encode(w): int(c) for c, w in terms}
            if (len(block) != len(terms) or suffix in blocks[key]
                    or any(len(w)+len(suffix) != 2*int(num) for w in block)):
                raise ValueError(("invalid SB block", key, tail))
            blocks[key][suffix] = block
            continue
        # Ancillary comments contain actual assignment syntax for the
        # dependent coproducts. Parse only homogeneous linear combinations.
        pattern = re.compile(r"([+-]?)(?:(\d+(?:/\d+)?)\*)?"
                             + typ + num + r"symbCoprod\[([^\]]+)\]")
        hits = list(pattern.finditer(body))
        if body != "0" and "".join(x[0] for x in hits) != body:
            raise ValueError(("unparsed rule", key, tail, body))
        for rotate in ROTATE:
            left = suffix.translate(rotate)
            rhs = [(encode(w).translate(rotate), F(sign+(c or "1")))
                   for sign, c, w in (x.groups() for x in hits)]
            if any(len(w) != len(left) for w, _ in rhs) or left in rules[key]:
                raise ValueError(("invalid coproduct rule", key, tail))
            rules[key][left] = rhs
    if sum(map(len, blocks.values())) != 12:
        raise ValueError("unexpected number of input blocks")
    return blocks, rules


@cache
def expansion(root, key):
    """Map every suffix to a linear combination of rotated supplied blocks."""
    blocks, rules = load(root)
    basis = blocks[key]
    r = len(next(iter(basis)))
    known = {tail.translate(rot): {(tail, j): F(1)}
             for tail in basis for j, rot in enumerate(ROTATE[:3 if r else 1])}

    @cache
    def resolve(tail):
        if tail in known:
            return known[tail]
        for i in range(r):
            if tail[i:] in rules[key]:
                ans = defaultdict(F)
                for end, c in rules[key][tail[i:]]:
                    for block, v in resolve(tail[:i]+end).items():
                        ans[block] += c*v
                return clean(ans)
        raise ValueError(("missing suffix", key, tail))

    return {bytes(w): resolve(bytes(w)) for w in product(range(6), repeat=r)}


def rows(letters):
    """Use common integer rows in the large sparse loops."""
    result, denom = [], 1
    for row in letters:
        if isinstance(row, str):
            row = DUAL[row]
        row = tuple(map(F, row))
        if len(row) != 6:
            raise ValueError("each dual vector must have six entries")
        d = lcm(*(x.denominator for x in row))
        denom *= d
        result.append(tuple(int(x*d) for x in row))
    return tuple(result), denom


def clip(w, coeff, dual):
    for i, row in zip(reversed(w), dual):
        coeff *= row[i]
        if not coeff:
            break
    return coeff


@cache
def projected(root, key, block, rot, dual):
    """Project a supplied prefix once, before adjoining any uncut suffix."""
    src = load(root)[0][key][block]
    turn = ROTATE[rot]
    end = 2*key[1]-len(block)-len(dual)
    out = Counter()
    for w, c in src.items():
        w = w.translate(turn)
        left = w[:end].translate(PHI)
        if 3 in left or 2 in left.rstrip(b"\2"):
            continue
        out[left] += clip(w, c, dual)
    return clean(out)


def raw(root, letters, typ="cE"):
    """Phi after contraction, before division. typ='R' gives loops 2 to 4."""
    root = Path(root).resolve()
    dual, denom = rows(letters)
    out = defaultdict(F)
    if not dual and typ == "cE":
        out[0, 0, ()] = F(1)
    for key in load(root)[0]:
        family, loop = key
        if family != typ or 2*loop < len(dual):
            continue
        table = expansion(root, key)
        r = len(next(iter(table)))
        # First clip the supplied suffix. Collect equal projected remainders.
        weights = defaultdict(lambda: defaultdict(F))
        for w, expr in table.items():
            z = clip(w, 1, dual)
            tail = w[:max(0, r-len(dual))].translate(PHI)
            if not z or 3 in tail or 2 in tail.rstrip(b"\2"):
                continue
            for label, value in expr.items():
                weights[label][tail] += z*value
        for (base, rot), columns in weights.items():
            for tail, c in clean(columns).items():
                for left, v in projected(root, key, base, rot, dual[r:]).items():
                    w = left + tail
                    word = w.rstrip(b"\2")
                    if 2 in word:
                        continue
                    k = len(w) - len(word)
                    out[loop, k, tuple(word)] += c*v/(denom*factorial(k))
    return clean(out)


def times_X(data):
    """Shuffle with X = B - U, retaining multiplicities."""
    out = defaultdict(F)
    for (loop, k, w), c in data.items():
        for j in range(len(w)+1):
            for a in (0, 1):
                out[loop, k, w[:j]+(a,)+w[j:]] += (2*a-1)*c
    return clean(out)


def read_tail(root, letters="yyyy"):
    """Read rightmost first, then multiply by exp(q*(log(v)^2 + X^2))."""
    term = raw(root, letters)
    result = Counter(term)
    power = 0
    while term:
        power += 1
        nxt = Counter({(l+1, k+2, w): c/power
                       for (l, k, w), c in term.items() if l < 5})
        reduced = {key: c for key, c in term.items() if key[0] < 5}
        for (l, k, w), c in times_X(times_X(reduced)).items():
            nxt[l+1, k, w] += c/power
        term = clean(nxt)
        result.update(term)
    return clean(result)


@cache
def shuffle(a, b):
    if not a or not b:
        return {a+b: 1}
    out = Counter()
    for x, y in ((a, b), (b, a)):
        for w, n in shuffle(x[1:], y).items():
            out[x[:1]+w] += n
    return out


def compare_remainders(root, tails):
    """Bell recurrence for d_k from the independently supplied R2,R3,R4."""
    connected = {}
    for k in range(1, 9):
        row = "y"*k
        d = raw(root, row, "R")
        d.update({w: c for w, c in raw(root, row).items() if w[0] == 1})
        connected[k] = d
        rhs = defaultdict(F)
        for j in range(1, k+1):
            for (l, h, w), c in connected[j].items():
                for (m, t, z), v in tails[k-j].items():
                    if l+m > 4:
                        continue
                    for u, a in shuffle(w, z).items():
                        rhs[l+m, h+t, u] += a*c*v*comb(k-1, j-1)
        assert clean(rhs) == {w: c for w, c in tails[k].items() if w[0] <= 4}, k


def integrability(root, loop):
    """Check the whole symbol as a sum of prefix tensor suffix products."""
    key = "cE", loop
    blocks = load(root)[0][key]
    table = expansion(root, key)
    basis = defaultdict(dict)
    denom = lcm(*(c.denominator for eq in table.values() for c in eq.values()))
    for tail, eq in table.items():
        for label, c in eq.items():
            basis[label][tail] = int(c*denom)
    pieces = []
    for (base, j), end in basis.items():
        start = {w.translate(ROTATE[j]): c for w, c in blocks[base].items()}
        pieces.append((start, end))

    # Exact integer encoding of a degree <= 4 polynomial in u,v after
    # clearing all six dlog denominators. Each linear form has l1 norm <= 3.
    bound = sum(sum(map(abs, a.values()))*sum(map(abs, b.values())) for a, b in pieces)
    u = 1 + 3**4 * bound
    v = u**5
    values = [u, v, 1-u-v, 1-u, 1-v, u+v]
    du, dv = (1, 0, -1, -1, 0, 1), (0, 1, -1, 0, -1, 1)
    total = 1
    for t in values:
        total *= t
    wedge = [[(du[i]*dv[j]-du[j]*dv[i])*total//(a*b)
              for j, b in enumerate(values)] for i, a in enumerate(values)]

    def internal(block):
        for p in range(len(next(iter(block)))-1):
            out = defaultdict(int)
            for w, c in block.items():
                out[w[:p]+w[p+2:]] += c*wedge[w[p]][w[p+1]]
            assert not any(out.values()), (loop, "internal", p)

    for block in blocks.values():  # Other starts are affine cyclic permutations.
        assert all(w[0] < 3 for w in block)
        internal(block)
    for end in basis.values():
        internal(end)
    # At the seam keep each fixed remaining suffix separate. The sum over
    # supplied blocks is essential here, even if each block is integrable.
    for suffix in {w[1:] for end in basis.values() for w in end if w}:
        out = defaultdict(int)
        for start, end in pieces:
            column = [(w[0], c) for w, c in end.items() if w[1:] == suffix]
            if not column:
                continue
            coeff = [sum(row[j]*c for j, c in column) for row in wedge]
            for w, a in start.items():
                out[w[:-1]] += a*coeff[w[-1]]
        assert not any(out.values()), (loop, "seam", suffix)
    return len(basis), sum(bool(d) for d in table.values())


def main(root):
    root = Path(root).resolve()
    expected = {bytes((i, j)): 2 if j == i+3 else -2
                for i in range(3) for j in (i, i+3)}
    assert load(root)[0]["cE", 1][b""] == expected
    for loop in range(1, 6):
        print("integrable", loop, "basis/suffix counts", integrability(root, loop))
    tails = [read_tail(root, "y"*k) for k in range(11)]
    assert tails[0] == {(0, 0, ()): F(1)}
    compare_remainders(root, tails)
    print("R2, R3, R4 agree for all repeated y contractions through eight slots")
    for k, data in enumerate(tails[1:], 1):
        assert all(data[l, t, tuple(1-i for i in w)] == c
                   for (l, t, w), c in data.items())
        assert all(2*l == k+t+len(w) for l, t, w in data)
        print("y"*k, [sum(l == i for l, t, w in data) for i in range(1, 6)])


    print("d_yyyy table, words in binary order, omitting complementary copies")
    for l in range(2, 6):
        for k in range(2*l-3):
            n = 2*l-4-k
            words = product((0, 1), repeat=n)
            data = [tails[4].get((l, k, w), 0) for w in words if not w or not w[0]]
            print(l, k, ",".join(map(str, data)))


if __name__ == "__main__":
    main(sys.argv[1])
