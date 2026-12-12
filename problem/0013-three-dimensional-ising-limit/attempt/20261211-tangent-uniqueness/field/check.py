"""Rational checks of the current counts and the two root identities.

See positive-field.md (2)–(4), simple-zero.md (6)–(7), and replica.md (2).
For (6) use imaginary w, so that exp(iw) is a positive rational.

Take exp(h)=2 and integral f. Sum physical edges as zero, positive even
and odd. Track ghost generating series through degree four. In mark
counts divide out each h before taking a rational comparison.
"""

from fractions import Fraction as F
from functools import cache
from itertools import product
from math import factorial, prod


def hyper(exp, parity):
    return (exp + (-1)**parity / exp) / 2


def check(f, edges):
    n = len(f)
    sites = range(n)
    full = (1 << n) - 1
    weight = tuple(F(2)**i for i in f)

    @cache
    def spin(mask, tilted=False, signs=None):
        configs = ((tuple(s[i] if mask >> i & 1 else 0 for i in sites))
                   for s in product((-1, 1), repeat=n)
                   if all(mask >> i & 1 or s[i] == 1 for i in sites))
        Z = t = q = r = F(0)
        v = [F(0)] * n
        g = [[F(0) for j in sites] for i in sites]
        for s in configs:
            y = sum(a * b for a, b in zip(f, s))
            p = prod(w**(s[i]*s[j]) for i, j, w in edges)
            if tilted:
                p *= F(2)**(y if signs is None else sum(
                    f[i]*signs[i]*s[i] for i in sites))
            Z += p
            t += p*y
            q += p*y**2
            r += p*y**4
            for i in sites:
                v[i] += p*s[i]
                for j in sites:
                    g[i][j] += p*s[i]*s[j]
        G = tuple(tuple(g[i][j]/Z-v[i]*v[j]/Z**2 for j in sites)
                  for i in sites)
        return Z / 2**mask.bit_count(), t/Z, q/Z-(t/Z)**2, 3*(q/Z)**2-r/Z, G

    def records():
        for state in product(range(3), repeat=len(edges)):
            parity = cover = 0
            p = F(1)
            for e, (i, j, w) in enumerate(edges):
                if state[e]:
                    cover |= 1 << e
                    if state[e] == 2:
                        parity ^= (1 << i) ^ (1 << j)
                        p *= hyper(w, 1)
                    else:
                        p *= hyper(w, 0)-1
            yield parity, cover, p

    @cache
    def components(cover):
        blocks = [1 << i for i in sites]
        for e, (i, j, _) in enumerate(edges):
            if cover >> e & 1:
                joint = blocks[i] | blocks[j]
                for v in sites:
                    if joint >> v & 1:
                        blocks[v] = joint
        return sorted(set(blocks))

    @cache
    def ghost(block, a, b):
        polynomial = [F(1)] + [F(0)]*4
        Z, dZ = F(1), F(0)
        for i in sites:
            if block >> i & 1:
                for parity in (a >> i & 1, b >> i & 1):
                    g = hyper(weight[i], parity)
                    dZ = dZ*g+Z*f[i]*hyper(weight[i], 1-parity)
                    Z *= g
                    polynomial = [
                        sum((polynomial[k-l]*F(f[i]**l, factorial(l))
                             for l in range(parity, k+1, 2)), F(0))
                        for k in range(5)]
        assert not polynomial[1] and not polynomial[3]
        return Z, dZ, polynomial[0], polynomial[2], polynomial[4]

    law = [F(0)]*(full+1)
    count2 = count4 = total = F(0)
    for (a, x, u), (b, y, v) in product(records(), repeat=2):
        blocks = components(x | y)
        stats = [ghost(c, a & c, b & c) for c in blocks]
        for j, (_, dZ, _, c2, c4) in enumerate(stats):
            w = u*v*prod(s[0] for k, s in enumerate(stats) if k != j)
            count2 += w*c2
            count4 += w*c4
            total += w*dZ/2
        for keep in product((False, True), repeat=len(blocks)):
            mask = sum(c for k, c in zip(keep, blocks) if k)
            law[mask] += u*v*prod(s[2] if k else s[0]-s[2]
                                   for k, s in zip(keep, stats))

    Z, M, chi, _, Gamma = spin(full, True)
    _, _, _, _, G = spin(full)
    assert sum(law) == Z**2
    assert total == Z**2*M
    assert count2 == Z**2*chi
    assert 6*count4 == sum(p*spin(d)[3] for d, p in enumerate(law))
    for i, j in product(sites, repeat=2):
        assert Z**2*Gamma[i][j] == sum(
            p*spin(d)[4][i][j] for d, p in enumerate(law))
    for a in product((0, 1), repeat=n):
        A = sum(a[i]*sum(Gamma[i][j]*f[j] for j in sites)**2 for i in sites)
        B = sum(a[i]*a[j]*G[i][j]*Gamma[i][j] for i in sites for j in sites)
        assert 54*count4*B >= Z**2*A**2
    @cache
    def spin_moment(mask):
        return sum(prod(w**(s[i]*s[j]) for i, j, w in edges) *
                   prod(s[k] for k in sites if mask >> k & 1)
                   for s in product((-1, 1), repeat=n)) / (2**n*spin(full)[0])

    # Reveal the ordinary xy,0 component. The raw weights sum both
    # currents on its complement, so changing its field costs a ratio.
    vacuum = [(cover, weight) for a, cover, weight in records() if not a]
    # A signed deletion factor may exceed one. Its mean still cannot.
    patterns = sorted(set(tuple(sign if f[k] else 1 for k, sign in enumerate(bits))
                          for bits in product((-1, 1), repeat=n)))
    above_one = 0
    comparisons = 0

    for i, j in product(sites, repeat=2):
        sources = (1 << i) ^ (1 << j)
        deleted = [F(0)]*(full+1)
        for a, x, u in records():
            if a != sources:
                continue
            for y, v in vacuum:
                root = next(c for c in components(x | y) if c >> i & 1)
                assert root >> j & 1
                deleted[full ^ root] += u*v
        assert sum(deleted) == spin(full)[0]**2 * G[i][j]
        assert Z**2*Gamma[i][j] == sum(
            p*(spin(d, True)[0]/spin(d)[0])**2 for d, p in enumerate(deleted))
        mass = sum(deleted)
        for signs in patterns:
            signed_Z, *_, signed_gamma = spin(full, True, signs)
            average = deviation = F(0)
            for d, p in enumerate(deleted):
                if not p:
                    continue
                ratio = (spin(d, True, signs)[0] * spin(full)[0]
                         / (spin(d)[0] * signed_Z))**2
                absolute_ratio = (spin(d, True)[0] * spin(full)[0]
                                  / (spin(d)[0] * Z))**2
                assert 0 <= absolute_ratio <= min(ratio, 1)
                above_one += int(ratio > 1)
                average += p * ratio
                deviation += p * abs(1 - ratio)
            comparisons += 1
            assert average * G[i][j] == mass * signed_gamma[i][j]
            assert average <= mass
            assert deviation * G[i][j] <= 2 * mass * (G[i][j] - Gamma[i][j])
        for z, w in product(sites, repeat=2):
            fourth = spin_moment(sources ^ (1 << z) ^ (1 << w))
            separate = (fourth + G[i][j]*G[z][w] - G[i][z]*G[j][w]
                        - G[i][w]*G[j][z])/2
            assert sum(p*spin(d)[4][z][w] for d, p in enumerate(deleted)) == (
                spin(full)[0]**2 * separate)
    print(f"{n} sites, {len(edges)} edges, source {f}, {comparisons} signed checks,"
          f" {above_one} factors above one, all checks passed")
    return above_one


if __name__ == "__main__":
    path = [(0, 1, F(4, 3)), (1, 2, F(7, 5))]
    triangle = path + [(2, 0, F(3, 2))]
    cycle = path + [(2, 3, F(11, 7)), (3, 0, F(5, 4))]
    witnesses = 0
    for f, edges in [
        ((1,), []),
        ((0, 1, 2), path),
        ((1, 1, 1), triangle),
        ((2, 0, 3), triangle),
        ((0, 2, 1, 0), cycle),
        ((3, 0, 1, 2), cycle + [(1, 3, F(17, 11))]),
    ]:
        witnesses += check(f, edges)
    assert witnesses > 0
