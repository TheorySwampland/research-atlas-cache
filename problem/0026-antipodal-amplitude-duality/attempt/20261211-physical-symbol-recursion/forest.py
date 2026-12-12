"""Top Fourier words from anchored trees, with exact rational coefficients.

Letters X, Z, M, C, I are log A, -log(1+A), log(1-A),
log(1-A+A^2), log(1+A^2). Output uses ascending Laurent powers.
"""

from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb, factorial


@cache
def shuffle(a, b):
    if not a or not b:
        return {a + b: 1}
    out = defaultdict(int)
    for w, c in shuffle(a[1:], b).items():
        out[a[0] + w] += c
    for w, c in shuffle(a, b[1:]).items():
        out[b[0] + w] += c
    return dict(out)


def plus(out, scale, f):
    if scale:
        for w, c in f.items():
            out[w] += scale * c


def clean(out):
    return {w: c for w, c in out.items() if c}


def mul(*factors):
    out = {"": Q(1)}
    for f in factors:
        new = defaultdict(Q)
        for w, c in out.items():
            for z, b in f.items():
                plus(new, c * b, shuffle(w, z))
        out = clean(new)
    return out


def partitions(n, parts):
    if not parts:
        if n == 0:
            yield ()
    else:
        for k in range(n + 1):
            for rest in partitions(n - k, parts - 1):
                yield (k,) + rest


# Tree = (charge, thermal pole order, line height in hundredths, branches).
# A branch (k,t) denotes (q_child-q_parent)^(-k).
@cache
def charge(tree):
    return tree[0] + sum(charge(b) for _, b in tree[3])


def reroot(tree):
    """Each possible root and the sign of all edge reversals."""
    yield 1, tree
    e, d, r, links = tree
    for i, (k, child) in enumerate(links):
        tail = (e, d, r, links[:i] + links[i + 1 :])
        for sign, sub in reroot(child):
            ce, cd, cr, edges = sub

            # Insert tail at the old child, even if it is no longer root.
            def graft(t):
                a, b, h, children = t
                if h == child[2]:
                    return (a, b, h, children + ((k, tail),))
                return (a, b, h, tuple((w, graft(z)) for w, z in children))

            yield sign * (-1) ** k, graft((ce, cd, cr, edges))


@cache
def residue(tree):
    """Top polynomial of the residue when this vertex crosses an integer."""
    e, d, r, links = tree
    out = defaultdict(Q)
    for j, *cuts in partitions(d - 1, len(links) + 1):
        factors = [{"X" * j: Q(e**j)}]
        scale = 1
        for i, (k, sub) in zip(cuts, links):
            scale *= comb(k + i - 1, i)
            factors.append(anchored(r, k + i, sub))
        plus(out, scale, mul(*factors))
    return clean(out)


def marked_free(tree, anchor):
    """Integrate the isolated free branch, retaining only simple residues."""
    e = charge(tree)
    # dlog(1-(-A)^e) in the chosen letter basis.
    residue_letters = {
        1: {"Z": -1},
        2: {"Z": -1, "M": 1},
        3: {"Z": -1, "C": 1},
        4: {"Z": -1, "M": 1, "I": 1},
    }[e]
    for sign, root in reroot(tree):
        p = residue(root)
        for w, c in residue_letters.items():
            yield sign * Q(c, e), p, w
        if root[2] < anchor:
            yield -sign, p, "X"


def remove(branch, side):
    """Remove one inverse edge by the derivative; side is the retained tree."""
    h, tree = branch
    e, d, r, links = tree
    if h == 1:
        yield charge(tree), side(None), tree
    else:
        yield charge(tree), side((h - 1, tree)), None
    for i, link in enumerate(links):

        def retain(change):
            pieces = links[:i] + (() if change is None else (change,)) + links[i + 1 :]
            return side((h, (e, d, r, pieces)))

        yield from remove(link, retain)


@cache
def anchored(anchor, power, tree):
    """Integral with one fixed parent at q=0 and no free component."""
    out = defaultdict(Q)
    for scale, kept, detached in remove((power, tree), lambda x: x):
        left = {"": Q(1)} if kept is None else anchored(anchor, *kept)
        if detached is None:
            plus(out, scale, {w + "X": c for w, c in left.items()})
        else:
            for z, right, letter in marked_free(detached, anchor):
                plus(
                    out, z * scale, {w + letter: c for w, c in mul(left, right).items()}
                )
    return clean(out)


def tree_words(e, d, levels, edges, contour, pref):
    """Return numerator over A^4-1; edges (i,j) mean (q_i-q_j)^(-1)."""
    assert sum(e) == 4 and len(edges) == len(e) - 1
    neighbors = [[] for _ in e]
    for i, j in edges:
        neighbors[i].append(j)
        neighbors[j].append(i)

    def visit(i, parent):
        return (
            e[i],
            d[i],
            contour[i] - 100 * levels[i],
            tuple((1, visit(j, i)) for j in neighbors[i] if j != parent),
        )

    def first_sign(i, parent):
        return (-1) ** int((i, parent) not in edges and parent != -1) * prod_int(
            first_sign(j, i) for j in neighbors[i] if j != parent
        )

    tree = visit(0, -1)
    shift = sum(a * b for a, b in zip(e, levels))
    overall = pref + shift
    for sign, root in reroot(tree):
        n = root[2] // 100 + 1
        exp = overall + 4 * n
        yield exp, first_sign(0, -1) * sign * (-1) ** (shift % 2), residue(root)


def prod_int(xs):
    n = 1
    for x in xs:
        n *= x
    return n


def thermal(e, pairs):
    # Thermal sine differences turn into differences of cotangents.
    for choice in product((0, 1), repeat=len(pairs)):
        d = list(e)
        for (i, j), bit in zip(pairs, choice):
            d[(j, i)[bit]] += 1
        yield (-1) ** sum(choice), tuple(d)


def denominator(x):
    return (1 - x * x) * (4 - x * x)


def slope(x):
    return -2 * x * (5 - 2 * x * x)


def localized(species):
    # (kind, charge vector, cotangent edges, contour, external shift).
    # Real part of p = 1/2+ir for a scalar or gluon, ir for a fermion.
    contour, pref = {"FF": ((51, 48), -2), "FP": ((51, -4), -1), "PP": ((-4, -6), 0)}[
        species
    ]
    args = ((2, 2), ((0, 1), (0, 1)), contour, pref)
    if species == "FF":
        for h in [-1, 1]:
            yield args, (h, 0), ((0, 1),), Q(1, 4 * h)
    if species == "FP":
        for h in [0, 1]:
            yield args, (h, 0), ((0, 1),), 4 * h - 2
    if species == "PP":
        for h in [-2, -1, 1, 2]:
            yield args, (h, 0), ((0, 1),), Q(3 if abs(h) == 1 else -1, 2 * h)


def mixed(species):
    # Relative variables a=p_0-p_1, b=p_0-p_2, c=p_1-p_2.
    fer = species == "Pss"
    args = ((2, 1, 1), ((0, 1), (0, 2)), (-4 if fer else 51, 48, 54), -1 if fer else -2)
    edges = ((0, 1), (0, 2), (1, 2))
    poles = (-2, 1) if fer else (0,)
    hits = set()
    for a, b in product(poles, repeat=2):
        hits.add((a, b))
    for d, c in product(poles, (-2, -1, 1, 2)):
        hits.add((d, c + d))
        hits.add((d - c, d))
    for a, b in sorted(hits):
        c = b - a

        def factor(x):
            if fer:
                return -2 * x - 1 if x in poles else 2 - x - x * x
            return 1 if x == 0 else x

        denom = (
            factor(a)
            * factor(b)
            * (slope(c) if denominator(c) == 0 else denominator(c))
        )
        numer = -12 * (10 - a - b - 2 * a * b) if fer else 12
        tree = tuple(
            h
            for h, present in zip(edges, (a in poles, b in poles, denominator(c) == 0))
            if present
        )
        yield args, (0, -a, -b), tree, Q(numer, denom)


def scalar():
    args = ((1, 1, 1, 1), ((0, 2), (1, 3)), (46, 48, 52, 54), -2)
    poles = (-2, -1, 1, 2)
    edges = ((0, 1), (1, 2), (2, 3), (3, 0))
    hits = set()
    for x in product(poles, repeat=3):
        for j in range(4):
            hits.add(x[:j] + (-sum(x),) + x[j:])

    def numerator(v):
        x, y, z = v[0] - v[2], v[1] - v[3], (v[0] + v[2] - v[1] - v[3]) / 2
        return (
            Q(9, 8)
            * x
            * y
            * (
                7 * x**4
                + 18 * x * x * y * y
                + 7 * y**4
                - 56 * z * z * (x * x + y * y)
                - 176 * (x * x + y * y)
                + 112 * z**4
                + 448 * z * z
                + 1024
            )
        )

    for hit in sorted(hits):
        a, b, c, h = hit
        v = tuple(map(Q, (0, -a, -a - b, h)))
        den = prod_int(slope(i) if i in poles else denominator(i) for i in hit)
        val = numerator(v)
        if all(i in poles for i in hit):
            assert val == 0
            # Exact central first derivative of the degree <= 6 numerator.
            for j in range(3):
                diff = tuple(int(i <= j) for i in range(4))

                def step(k):
                    return numerator([a + k * b for a, b in zip(v, diff)])

                dv = sum(
                    q * (step(n) - step(-n))
                    for n, q in [(1, Q(3, 4)), (2, -Q(3, 20)), (3, Q(1, 60))]
                )
                if dv:
                    yield args, v, edges[:j] + edges[j + 1 :], dv / den
        else:
            j = next(k for k, i in enumerate(hit) if i not in poles)
            if val:
                yield args, v, edges[:j] + edges[j + 1 :], val / den


def sector(species):
    inp = (
        scalar()
        if species == "ssss"
        else mixed(species)
        if species.endswith("ss")
        else localized(species)
    )
    out = defaultdict(lambda: defaultdict(Q))
    for (e, pairs, contour, pref), v, edges, factor in inp:
        for sig, d in thermal(e, pairs):
            for exp, sign, words in tree_words(e, d, v, edges, contour, pref):
                plus(out[exp], sig * sign * factor, words)
    return {i: clean(f) for i, f in out.items() if any(f.values())}


def counts(ans):
    print("modes", [(i, len(f)) for i, f in sorted(ans.items())])
    print("ZZXXX", [(i, f["ZZXXX"]) for i, f in sorted(ans.items()) if f.get("ZZXXX")])
    bad = {
        i: {w: c for w, c in f.items() if any(z in w for z in "MCI")}
        for i, f in ans.items()
    }
    print("extra", {i: len(f) for i, f in bad.items() if f})


if __name__ == "__main__":
    total = defaultdict(lambda: defaultdict(Q))
    for species in ["FF", "FP", "PP", "Fss", "Pss", "ssss"]:
        print(species)
        ans = sector(species)
        counts(ans)
        for i, f in ans.items():
            plus(total[i], 1, f)
    print("total")
    counts({i: clean(f) for i, f in total.items() if any(f.values())})
