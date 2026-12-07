"""Exact rational cross-check on a 2 by 1 by 6 ladder, tanh(beta)=1/3.

Compute native and released source weights, revealed-graph vacuum expressions,
and an independent wired-FK rank benchmark by enumeration. Standard library only.
"""
from collections import Counter
from fractions import Fraction


def ladder(layers):
    return [(2*z, 2*z+1) for z in range(layers)] + [
        (2*z+i, 2*z+i+2) for z in range(layers-1) for i in (0, 1)]


def geometry(n, edges):
    """Cache component masks for every bond configuration by adding one edge."""
    base = tuple(1 << i for i in range(n))
    comps = [base]
    parity = [0]
    for i, j in edges:
        bit = (1 << i) ^ (1 << j)
        merged = []
        for prior in comps:
            a, b = prior[i], prior[j]
            merged.append(prior if a == b else
                          tuple(a | b if m == a or m == b else m for m in prior))
        comps += merged
        parity += [s ^ bit for s in parity]
    return comps, parity


def support_weights(edges, comps, parity, mark):
    # sinh(2 beta)=3/4, cosh(2 beta)-1=1/4. The common factor 4**len(edges)
    # times 2**n absorbs the denominators of the support and coloring weights.
    raw = [3**s.bit_count() if b == mark else 0 for s, b in enumerate(parity)]
    for e in range(len(edges)):
        h = 1 << e
        for base in range(0, len(raw), 2*h):
            for j in range(base, base+h):
                raw[j+h] += raw[j]
    return [v << (2*(len(edges)-i.bit_count())+len(set(comps[i])))
            for i, v in enumerate(raw)]


def spin_green(edges, kept, x, y):
    """Independent spin trace; exp(2 beta)=2 gives integer relative weights."""
    if (kept & (1 << x)) == 0 or (kept & (1 << y)) == 0:
        return Fraction()
    subedges = [(i, j) for i, j in edges
                if (kept >> i) & (kept >> j) & 1]
    z, source, state = 0, 0, kept
    while True:
        same = sum(1 for i, j in subedges if not ((state >> i) ^ (state >> j)) & 1)
        weight = 1 << same
        z += weight
        source += -weight if ((state >> x) ^ (state >> y)) & 1 else weight
        if state == 0:
            break
        state = (state-1) & kept
    return Fraction(source, z)


def unique(c, x, y, forbidden):
    return c[x] == c[y] and not (c[x] & forbidden)


def main():
    n, edges = 12, ladder(6)
    full = (1 << n)-1
    # Tips in layers 1,4, hard caps on 0,5. Native ghost neighbors are the
    # exterior active planes in the four-layer interior cylinder.
    cap = 3 | (3 << 10)
    outer = cap | (3 << 2) | (3 << 8)
    comps, parity = geometry(n, edges)
    vacuum = support_weights(edges, comps, parity, 0)
    native_edges = ladder(4) + [(i, 8) for i in (0, 1, 6, 7)]
    native_cs, native_ps = geometry(9, native_edges)
    nv = sum(support_weights(native_edges, native_cs, native_ps, 0))
    source_total = 0
    xp, yps = 2, (8, 9)
    roots = Counter()
    native_total = 0
    for yp in yps:
        mark = (1 << xp) | (1 << yp)
        forbidden = outer ^ mark
        weights = support_weights(edges, comps, parity, mark)
        pair_total = 0
        residual = Counter()
        residual_on_root = Counter()
        for c, w, v in zip(comps, weights, vacuum):
            remaining = full
            for cluster in set(c):
                if cluster & forbidden:
                    remaining &= ~cluster
            residual[remaining] += v
            if unique(c, xp, yp, forbidden):
                roots[c[xp]] += w
                pair_total += w
                residual_on_root[remaining] += v
        gs = {s: spin_green(edges, s, xp, yp) for s in residual}
        assert pair_total == sum(v*gs[s] for s, v in residual.items())
        assert pair_total == sum(v/gs[s] for s, v in residual_on_root.items())
        source_total += pair_total

        u, v = xp-2, yp-2
        nm = (1 << u) | (1 << v)
        native_forbidden = ((1 << 8) | 3 | (3 << 6)) ^ nm
        ns = support_weights(native_edges, native_cs, native_ps, nm)
        native_total += sum(w for c, w in zip(native_cs, ns)
                            if unique(c, u, v, native_forbidden))

    # Independent enumeration of wired physical FK, p=1/2: each edge mask's
    # weight is 2 to the number of components missing the pinned sites.
    kcap = [sum(bool(s & cap) for s in set(c)) for c in comps]
    fk = [1 << (len(set(c))-b) for c, b in zip(comps, kcap)]
    fk_z = sum(fk)
    screened = Fraction()
    for root, w in roots.items():
        if not w:
            continue
        residual = sum(1 << e for e, (i, j) in enumerate(edges)
                       if not ((root >> i) | (root >> j)) & 1)
        ranks = Counter()
        for i, occ in enumerate(fk):
            ranks[kcap[i & residual]-kcap[i]] += occ
        assert min(ranks) == 0
        price = sum(Fraction(m, 1 << b) for b, m in ranks.items())/fk_z
        screened += w*price**2
    # The other lower tip has the same sum by transverse reflection.
    native = Fraction(2*native_total, nv)
    released = Fraction(2*source_total, sum(vacuum))
    screened *= Fraction(2, sum(vacuum))
    assert native <= screened <= released
    for name, val in [('native', native), ('released', released),
                      ('screened', screened), ('E_two', screened/released)]:
        print(name, val, float(val))


if __name__ == '__main__':
    main()
