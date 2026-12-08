"""Enumerate two adjacent FK leaves to check marking, collision and thermal transfer."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import isclose

from check_protected_face import fk_table


def mean(rows, function):
    return sum(weight * function(*values) for values, weight in rows.items())


def partition(mask, edges, size):
    groups = list(range(size))
    for i, (u, v) in enumerate(edges):
        if mask & (1 << i):
            before, after = groups[v], groups[u]
            groups = [after if g == before else g for g in groups]
    return tuple(groups)


def event_y(left, right, u, marks=None):
    points = [x for x in range(len(left)) if left[x] == left[u]] if marks is None else marks
    groups = {right[x] for x in points}
    return sum(g in groups for g in right)


def compare_tilt(native, independent, k, u):
    def weight(left, right):
        return left.count(left[u])**k

    def ordered_capture(left, right):
        group = [x for x, g in enumerate(left) if g == left[u]]
        return sum(event_y(left, right, u, marks) for marks in product(group, repeat=k))

    z = mean(native, weight)
    assert z == mean(independent, weight)
    assert mean(native, ordered_capture) >= mean(independent, ordered_capture)
    size = len(next(iter(native))[0])
    # Every increasing right-hand coverage threshold transfers under the same tilt.
    for threshold in range(1, size+1):
        def count(left, right):
            group = [x for x, g in enumerate(left) if g == left[u]]
            return sum(event_y(left, right, u, marks) >= threshold for marks in product(group, repeat=k))
        sep = mean(independent, count) / z
        original = mean(native, lambda a,b: int(event_y(a,b,u) >= threshold))
        second = mean(native, lambda a,b: weight(a,b)**2)
        assert mean(native, count) >= sep*z
        assert original >= sep**2*z*z/second


def check_two_leaves():
    size = 3
    inner = ((0,1),(1,2))
    left_edges = [(x,y,Q(1,3)) for x,y in inner]
    right_edges = [(x+size,y+size,Q(2,5)) for x,y in inner]
    seam = [(x,x+size,Q(1,4)) for x in range(size)]
    # The last site represents an additional genuine path around the leaves.
    extra = [(2,6,Q(1,2)),(6,5,Q(1,3))]
    edges = left_edges + right_edges + seam + extra
    native = Counter()
    completion = defaultdict(list)
    for mask, labels, probability in fk_table(7,edges):
        key = partition(mask,inner,size), partition(mask >> len(inner),inner,size)
        native[key] += probability
        completion[key].append((labels,probability))
    left, right = Counter(), Counter()
    for (a,b),weight in native.items():
        left[a] += weight
        right[b] += weight
    independent = {(a,b):p*q for a,p in left.items() for b,q in right.items()}
    for (a,b), readings in completion.items():
        mass = native[a,b]
        counts = Counter(zip(a,b))
        pairs = [(a.count(u),b.count(v),n) for (u,v),n in counts.items()]
        assert sum(event_y(a,b,u) for u in range(size)) == sum(i*j for i,j,_ in pairs)
        assert sum(i*j for i,j,_ in pairs) == sum(n*(i+j-n)+(i-n)*(j-n) for i,j,n in pairs)
        for u in range(size):
            projected = {y for y in range(size)
                         if any(a[x]==a[u] and b[x]==b[y] for x in range(size))}
            thermal = [sum(labels[u]==labels[size+y] for y in projected) for labels,_ in readings]
            for theta in (.5,7/12,1.):
                expected = sum(w*v**theta for (_,w),v in zip(readings,thermal)) / mass
                assert expected + 1e-12 >= float(seam[0][2])*len(projected)**theta
            # A three-tile example with one endpoint in each selected tile.
            theta = eta = float(seam[0][2]) / 4
            bound = (float(seam[0][2])-theta-eta+theta*eta)/((1-theta)*(1-eta))
            prob = sum(w for (_,w),v in zip(readings,thermal) if v >= eta*len(projected)) / mass
            assert float(prob) + 1e-12 >= bound
    for u in range(size):
        for k in (1,2,3):
            compare_tilt(native, independent, k, u)
    for cutoff in (1,2,3):
        acc = {}
        for name, law in (("native",native),("product",independent)):
            moments = defaultdict(float)
            for (a,b),probability in law.items():
                for (u,v),n in Counter(zip(a,b)).items():
                    sa, sb = a.count(u), b.count(v)
                    if sa < cutoff:
                        continue
                    w = float(probability) * sa / size
                    moments["P"] += float(probability)*n/size
                    moments["Y"] += w*sb
                    for g in (0.,.5,1.):
                        moments["f",g] += w*n*sb**g
                        moments["r",g] += w*n*n*sb**(2*g-1)
            acc[name]=moments
        z, d = acc["native"], acc["product"]
        assert isclose(z["P"],d["P"])
        for g in (0.,.5,1.):
            assert z["f",g]+1e-12 >= d["f",g]
            assert z["Y"]+1e-12 >= d["f",g]**2/z["r",g]


def check_counterexample():
    t = Q(1,3)
    rows = fk_table(4, [(i,j,t) for i,j in ((0,1),(2,3),(0,2),(1,3))])
    single = sum(w for mask, _, w in rows if mask & 1)
    both = sum(w for mask, _, w in rows if mask & 3 == 3)
    assert single == Q(14,41) and both == Q(5,41)
    assert 1 + 2*single - both == Q(64,41) < 1 + 2*single - single**2 == Q(2633,1681)


if __name__ == "__main__":
    check_two_leaves()
    check_counterexample()
    print("Verified rooted transfer, ordered marks, collision, dilution and the native FK counterexample.")
