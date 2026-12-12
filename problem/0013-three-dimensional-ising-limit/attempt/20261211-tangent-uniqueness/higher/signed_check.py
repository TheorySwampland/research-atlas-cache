"""Exact finite graph checks for signed.md and corridor.md.

The spin sums and double-current support weights use check.py. Run via
uv run python -B signed_check.py from this directory.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations
import json

from check import Graph, graph_of_size, mask


def verify(graph, result):
    full = graph.full
    z = graph.z
    spin = graph.spin(full)
    vertices = range(graph.n)

    @cache
    def green(i, j, removed=0):
        if removed & ((1 << i) | (1 << j)):
            return Fraction(0)
        values = graph.spin(full ^ removed)
        return Fraction(values[(1 << i) ^ (1 << j)], values[0])

    def cluster(partition, i):
        return next(block for block in partition if block >> i & 1)

    pairs = graph.pair(0, 0)
    assert sum(pairs.values()) == z*z
    marginal = Counter()
    joint = Counter()
    for partition, count in pairs.items():
        for block in partition:
            marginal[block] += count
        for left, right in combinations(partition, 2):
            joint[left, right] += count

    # Each cluster event requests an exact vertex set, with exterior
    # partition sums read independently from the spin enumeration.
    for (left, right), count in joint.items():
        numerator = graph.spin(full ^ (left | right))[0] * z
        denominator = graph.spin(full ^ left)[0] * graph.spin(full ^ right)[0]
        assert count*z*z*denominator**2 == marginal[left]*marginal[right]*numerator**2
        result["partition_ratio"] += 1

    for a, c, x in permutations(vertices, 3):
        correction = sum(count * (
            green(a, x, cluster(p, c)) - green(c, x, cluster(p, a)))
            for p, count in pairs.items())
        assert correction == z*z*(1+green(a,c))*(green(a,x)-green(c,x))
        result["single_signed"] += 1

    # Conditional identities with BOTH rare factors present. The exceptional
    # contribution when a revealed component hits one far label is not dropped.
    # Count each representative of index flips on either side just once.
    for a, c, b, e in permutations(vertices, 4):
        if a >= c or b >= e:
            continue
        u, v = green(a,c), green(b,e)
        p_weight, q_weight = 1-u*u, 1-v*v
        p_pair = sum(count for groups, count in pairs.items()
                     if cluster(groups,c) != cluster(groups,a)
                     and cluster(groups,e) != cluster(groups,b))
        w = Fraction(spin[mask(a,c,b,e)],z)
        assert p_pair <= z*z*(p_weight*q_weight+w*w-u*u*v*v)
        expected = (green(a,b)-green(a,e)-green(c,b)+green(c,e)) / ((1-u)*(1-v))
        retained = Fraction(0)
        touching = Fraction(0)
        for i, other, sign in ((a,c,1),(c,a,-1)):
            for groups, count in pairs.items():
                left = cluster(groups,other)
                if left >> i & 1:
                    continue
                if left & mask(b,e):
                    touching += sign*count*(green(i,b,left)-green(i,e,left))
                elif cluster(groups,b) != cluster(groups,e):
                    factor = (1+v)/(1+green(b,e,left))
                    retained += sign*count*factor*(
                        green(i,b,left | cluster(groups,e))
                        - green(i,e,left | cluster(groups,b)))
        assert z*z*expected == retained/(p_weight*q_weight) + touching/(p_weight*(1-v))
        result["double_signed"] += 1
        result["nonzero_exception"] += int(touching != 0)

    # Ordered two-visit sandwich from the exact current histogram.
    for a, b in combinations(vertices, 2):
        sourced = graph.pair(mask(a,b),0)
        for i, j in permutations([k for k in vertices if k not in (a,b)], 2):
            count = sum(c for groups,c in sourced.items()
                        if cluster(groups,a) & mask(i,j) == mask(i,j))
            forward = green(a,i)*green(i,j)*green(j,b)
            backward = green(a,j)*green(i,j)*green(i,b)
            assert forward <= Fraction(count,z*z) <= forward+backward
            result["two_visit"] += 1


def main():
    result = Counter()
    for variant in range(2):
        verify(graph_of_size(6,variant),result)
    # Two nearly frozen endpoint pairs test divisions by very small
    # disagreement probabilities, with a non-symmetric intervening graph.
    edges = [(0,1,101,1),(3,4,89,1),(0,2,3,2),(1,5,5,3),
             (2,3,5,4),(5,4,11,7),(2,5,9,8)]
    verify(Graph(6,edges),result)
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
