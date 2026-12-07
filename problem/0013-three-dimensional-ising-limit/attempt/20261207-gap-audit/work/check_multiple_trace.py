"""Exact geometric multiplicity, equal-pattern mass, and independent relay checks."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from random import Random


def linf(x, y):
    return max(abs(a-b) for a, b in zip(x, y))


def plus(x, y):
    return tuple(a+b for a, b in zip(x, y))


def delta(x, y):
    return tuple(a-b for a, b in zip(x, y))


def paths():
    rng = Random(352013)
    result = []
    for i in range(7):
        pos = [0, 0, 0]
        path = [tuple(pos)]
        for k in range(1050):
            if i != 0:
                for _ in range(rng.randrange(4)):
                    pos[rng.choice((1, 2))] += rng.choice((-1, 1))
                    path.append(tuple(pos))
            pos[0] += 1
            path.append(tuple(pos))
        result.append(path)
    return result


def examine(path, h, separation, m):
    result = []
    for t in range(210, 221, h):
        i = next(i for i, x in enumerate(path) if x[0] == t)
        u = path[i]
        marks = [u]
        for j in range(1, m):
            while linf(path[i], u) < j * separation:
                i += 1
            assert linf(path[i], u) == j * separation
            marks.append(path[i])
        assert all(linf(a, b) >= separation for i, a in enumerate(marks) for b in marks[:i])
        label = tuple(tuple(x // h for x in delta(v, u)) for v in marks[1:])
        result.append((marks, label))
    return result


def check_geometry(r):
    h = max(1, r // 12)
    m, separation = 3, 25
    data = [examine(p, h, separation, m) for p in paths()]
    n = len(data[0])
    offsets = list(product(range(h), repeat=3))
    hist = Counter(label for row in data for _, label in row)
    matching_pairs, translations = 0, 0
    max_congestion = 0
    for a, b in product(data, repeat=2):
        counts = Counter()
        for (red, red_label), (blue, blue_label) in product(a, b):
            if red_label != blue_label:
                continue
            matching_pairs += 1
            for e in offsets:
                w = plus(delta(red[0], blue[0]), e)
                for x, y in zip(red, blue):
                    assert sum(map(abs, delta(x, plus(y, w)))) <= r
                counts[w] += 1
        assert not counts or max(counts.values()) <= n
        max_congestion = max(max_congestion, max(counts.values(), default=0))
        translations += len(counts)
    assert matching_pairs == sum(k*k for k in hist.values())
    assert translations * n >= h**3 * matching_pairs
    alpha = F(matching_pairs, (n*len(data))**2)
    print("pattern",r,h,n,len(hist),alpha,matching_pairs,translations,max_congestion,sep="\t")


def check_relay():
    rho = F(2, 9)
    for length in range(7):
        total = F(0)
        for red in product((0, 1), repeat=length):
            for blue in product((0, 1), repeat=length):
                if any(all(red[:j]) and all(blue[j:]) for j in range(length+1)):
                    opened = sum(red) + sum(blue)
                    total += rho**opened * (1-rho)**(2*length-opened)
        assert total == (1+length*(1-rho))*rho**length
        print("relay", length, total, sep="\t")


if __name__ == "__main__":
    print("pattern\tr\th\tN\tnlabels\talpha\tnmatches\tdistinct_translations_over_pairs\tmax_congestion")
    for radius in (0, 12, 24):
        check_geometry(radius)
    print("relay\tlength\tsuccess_probability_at_rho=2/9")
    check_relay()
