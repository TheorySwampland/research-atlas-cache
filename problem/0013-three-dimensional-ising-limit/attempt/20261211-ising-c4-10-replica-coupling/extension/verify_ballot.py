"""Exact algebra check of ballot.md (4), (7) on one two-level fixture.

Run from extension with uv run --no-project python -B verify_ballot.py.
No approximation, sample or external input.
"""
from fractions import Fraction as F
from itertools import product
from math import prod

# Two chains. Probe the first site of one chain, with the other untouched.
coupling = (F(1, 2), F(2, 3), F(2, 5), F(3, 4))
edge = ((0, 1), (1, 2), (3, 4), (4, 5))
position = ((1, 4), (2, 5), (1, 5), (2, 4), (0, 5))
amplitude = (F(3, 2), F(2, 3))
branch = ((0, 1, 2), (3,), (4,))
upper = (F(2, 5), F(1, 5), F(4, 7))
lower = (F(5, 7), F(1, 6), F(2, 3), F(1, 4), F(3, 5))
aux = (F(3), F(4))
epsilon = F(1, 8)
history = list(product((-1, 1), repeat=2))


def rule(level, prefix):
    if level == 0:
        return F(4, 3), tuple(F(i, 7) for i in (1, 7, 3, 6, 4))
    if prefix == -1:
        return F(5, 3), (F(1), F(2, 3), F(1, 2))
    return F(6, 5), (F(1, 3), F(3, 4), F(4, 5))


def parity(labels):
    sites = [0] * 6
    for a in labels:
        sites[a] ^= 1
    if any(sum(sites[j:j+3]) % 2 for j in (0, 3)):
        return None
    return tuple(sites[j] for j in (0, 2, 3, 5))


def sites(table):
    return [position[i][l] for i, l in table.items()]


def moment(labels):
    p = parity(labels)
    if p is None:
        return F(0)
    return prod(t for t, used in zip(coupling, p) if used)


def hot(table):
    return [a for a, children in enumerate(branch) if sum(i in table for i in children) % 2]


def coeff(block, level, label):
    if label is None:
        return aux[level]**(len(block) - len(block)%2) * (3 if len(block) == 3 else 1)
    if not block:
        return 1
    if len(block) == 2:
        return 0
    lam, h = rule(level, label[0])
    sign = label[level]
    if len(block) == 1:
        return F(1, 2) + sign*epsilon*h[block[0]]
    return -sign*epsilon*lam**2*prod(h[i] for i in block)


def weight(table, label=None):
    top = hot(table)
    out = coeff(top, 1, label) * prod(upper[j] for j in top)
    for b in branch:
        out *= coeff([i for i in b if i in table], 0, label)
    return out * prod(amplitude[l]*lower[i] for i, l in table.items())


def targeted(probe):
    """Original signed sum, using only spin moments."""
    acc = {h: F(0) for h in history}
    for choice in product(range(5), repeat=5):
        a = {i: x-1 for i, x in enumerate(choice) if 1 <= x <= 2}
        b = {i: x-3 for i, x in enumerate(choice) if 3 <= x <= 4}
        if len(a)%2 == 0 or len(b)%2 or set(hot(a)) & set(hot(b)):
            continue
        u = weight(b) * moment([probe] + sites(a)) * moment(sites(b))
        for h in history:
            acc[h] += u*weight(a, h)
    return acc


def gate(block, values, level, label):
    lam, h = rule(level, label[0])
    y = [h[i]*values[i] for i in block]
    term = sum(y) - ((lam/aux[level])**2*prod(y) if len(block) == 3 else 0)
    return (F(1, 2)*sum(values[i] for i in block) + label[level]*epsilon*term)/len(block)


def transition(block, chosen, values, level, label):
    lam, h = rule(level, label[0])
    other = [lam*h[i]*values[i]/aux[level] for i in block if i != chosen]
    prob = F(1, 2) + label[level]*epsilon*h[chosen]*(1-prod(other) if other else 1)
    assert F(1, 3) <= prob <= F(2, 3)
    return prob


def records(probe, x, labels):
    """Exact two-current partitions and integral of a polynomial of degree at most four."""
    for bits in product((0, 1), repeat=4):
        colors = list(range(6))
        mass = F(1)
        for e, (a, b), p, q, t in zip(bits, edge, parity([probe, x]), parity(labels), coupling):
            active = 1 if p or q else t**2
            mass *= active if e else 1-active
            if e:
                colors = [colors[a] if v == colors[b] else v for v in colors]
        if not mass:
            continue
        root = colors[probe]
        assert root == colors[x]
        other = set(colors) - {root}
        for assignment in product((-1, 1), repeat=len(other)):
            value = dict(zip(other, assignment))
            for step, w in zip(range(-2, 3), (7, 32, 12, 32, 7)):
                value[root] = F(step, 2)
                yield mass*F(w, 90*2**len(other)), [value[c] for c in colors]


def marked(layer):
    """New positive expression. D is reconstructed from the marked even background."""
    probe = 3*layer
    acc = {h: F(0) for h in history}
    for chosen in range(5):
        j = next(k for k, b in enumerate(branch) if chosen in b)
        x = position[chosen][layer]
        for choice in product(range(3), repeat=5):
            b = {i: v-1 for i, v in enumerate(choice) if v}
            if chosen in b or j in hot(b) or len(b)%2 or not moment(sites(b)):
                continue
            d = dict(b)
            d[chosen] = layer
            top = hot(d)
            sub = [[i for i in br if i in d] for br in branch]
            w = amplitude[layer]*upper[j]*lower[chosen]*weight(b)*moment(sites(b))*moment([probe, x])
            assert w*len(top)*len(sub[j]) == weight(d)*moment(sites(b))*moment([probe, x])
            for pr, val in records(probe, x, sites(b)):
                signs = {i: val[position[i][l]] for i, l in d.items()}
                total = F(0)
                for h in history:
                    child = {k: gate(sub[k], signs, 0, h) for k in top if k != j}
                    p = transition(sub[j], chosen, signs, 0, h)*transition(top, j, child, 1, h)
                    total += p
                    acc[h] += w*pr*p
                assert total == 1
    return acc


for layer in (0, 1):
    before = targeted(3*layer)
    after = marked(layer)
    assert before == after and all(v > 0 for v in before.values())
print("Exact ballot identity passed for both probes and all four histories.")
