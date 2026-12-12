"""Exact checks for the finite graph portion of the fusion argument.

Run with uv run python -B check.py. Each edge stores integers a,b with
exp(J)=a/b. Spin sums, current sums and all comparisons use exact integers.
"""

from collections import Counter
from functools import cache
from itertools import combinations, product
from math import prod
import json


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def mask(*sites):
    return sum(1 << i for i in sites)


def support_partition(n, edges, support):
    group = [1 << i for i in range(n)]
    for k in bits(support):
        i, j, *_ = edges[k]
        union = group[i] | group[j]
        for v in bits(union):
            group[v] = union
    return tuple(sorted(set(group)))


def all_together(block, labels):
    return block & labels == labels


def dispersed(partition, left, right):
    return all(not (block & left and block & right) for block in partition)


def two_blocks(partition, left, right):
    return (dispersed(partition, left, right)
            and any(all_together(block, left) for block in partition)
            and any(all_together(block, right) for block in partition))


class Graph:
    """Keep the spin calculation independent of the current calculation."""

    def __init__(self, n, edges):
        assert len(edges) >= n
        self.n = n
        self.edges = tuple(edges)
        self.size = 1 << len(edges)
        self.full = (1 << n) - 1
        self.spin = cache(self._spin)
        self.allowed = cache(self._allowed)
        self.support_partition = cache(
            lambda s: support_partition(n, self.edges, s))
        self.z = self.spin(self.full)[0]

    def _spin(self, domain):
        # Sum over the full bitset. A deleted spin is an independent sign.
        # The fair-prior factor 2**(-n) is included after the Walsh transform.
        out = []
        for minus in range(1 << self.n):
            weight = 1
            for i, j, a, b in self.edges:
                if domain >> i & domain >> j & 1:
                    weight *= b*b if (minus >> i ^ minus >> j) & 1 else a*a
                else:
                    weight *= a*b
            out.append(weight)
        for i in range(self.n):
            step = 1 << i
            for j in range(1 << self.n):
                if not j & step:
                    p, q = out[j], out[j | step]
                    out[j], out[j | step] = p+q, p-q
        return [v << (len(self.edges)-self.n) for v in out]

    def _allowed(self, boundary):
        # For each permitted edge set M, sum over currents supported in M.
        # An even parity edge in M may have zero multiplicity.
        values = [0] * self.size
        for odd in range(self.size):
            source = 0
            for k in bits(odd):
                i, j, _, _ = self.edges[k]
                source ^= (1 << i) | (1 << j)
            if source != boundary:
                continue
            weight = prod((a*a-b*b) if odd >> k & 1 else 2*a*b
                          for k, (_, _, a, b) in enumerate(self.edges))
            values[odd] += weight
            variable = self.size - 1 - odd
            part = variable
            while part:
                w = weight
                for k in bits(part):
                    _, _, a, b = self.edges[k]
                    w = (w // (2*a*b)) * (a*a + b*b)
                values[part | odd] += w
                part = (part-1) & variable
        assert values[-1] == self.spin(self.full)[boundary]
        return values

    def pair(self, red, blue):
        # Invert subset summation to recover the union of occupied edges.
        table = [a*b for a,b in zip(self.allowed(red), self.allowed(blue))]
        for j in range(len(self.edges)):
            step = 1 << j
            for m in range(self.size):
                if m & step:
                    table[m] -= table[m ^ step]
        assert min(table) >= 0
        histogram = Counter()
        for m, mass in enumerate(table):
            if mass:
                histogram[self.support_partition(m)] += mass
        return histogram


def check_response(graph, result):
    """Check fusion (6) for ordered endpoints, allowing shared sites and several weights."""
    n = graph.n
    for graph_set in [graph.full, graph.full ^ 1, graph.full ^ 4]:
        s = graph.spin(graph_set)
        z = s[0]
        g = [[s[mask(i, j)] if i != j else z for j in range(n)]
             for i in range(n)]
        for a, b, y, d in product(bits(graph_set), repeat=4):
            if a == b or a == d or b == y or y == d:
                continue
            u2 = (g[a][b]*g[y][d] + g[a][y]*g[b][d] + g[a][d]*g[b][y]
                  - z*s[(1 << a) ^ (1 << b) ^ (1 << y) ^ (1 << d)])
            assert u2 >= 0
            for w in [[1]*n, [1+i*i for i in range(n)],
                      [int(i % 2 == 0) for i in range(n)]]:
                numerator = sum(w[i]*g[a][i]*g[b][i]*g[y][i]*g[d][i]
                                for i in bits(graph_set))

                def denominator(i,j,k,l):
                    return sum(w[v]*w[t]*g[v][t]**2
                               * (g[i][v]*g[j][t]+g[i][t]*g[j][v])
                               * (g[k][v]*g[l][t]+g[k][t]*g[l][v])
                               for v in bits(graph_set) for t in bits(graph_set))
                assert numerator**2 <= 2*u2*(
                    denominator(a,b,y,d)+denominator(a,d,y,b))
                result["fixed_endpoints"] += 1


def check_determinant(graph, result):
    """Check the odd projection determinant and its exact event formula."""
    s = graph.spin(graph.full)
    for total in range(1, graph.full + 1):
        if total.bit_count() not in (4,6,8):
            continue
        hist = graph.pair(total,0)
        for x, y in combinations(bits(total), 2):
            remaining = total ^ mask(x,y)
            inner = remaining
            while inner:
                if inner.bit_count() % 2:
                    outer = remaining ^ inner
                    ix, jy = inner | (1 << x), outer | (1 << y)
                    determinant = (s[remaining]*s[mask(x,y)]
                                   - s[inner | (1 << y)]*s[outer | (1 << x)])
                    covariance = s[0]*s[total] - s[ix]*s[jy]
                    odd = sum(v for partition,v in hist.items()
                              if any((block & ix).bit_count() % 2
                                     for block in partition))
                    assert abs(determinant) <= covariance == odd
                    result["odd_determinant"] += 1
                inner = (inner-1) & remaining


def check_mark(graph, result, red, blue, a, b):
    """Check power fusion (7), including the multi-source version."""
    z, spin = graph.z, graph.spin(graph.full)
    hist = graph.pair(red,blue)
    records = sum(v for p,v in hist.items() if two_blocks(p,red|a,blue|b))
    new = graph.pair(a,b)
    cost = sum(v for p,v in new.items() if dispersed(p,a,b))
    assert records*z*z <= spin[red|a]*spin[blue|b]*cost
    result["two_mark_inequality"] += 1
    result["positive_left_side"] += int(records > 0)
    if records:
        # First reordering in the proof. Compare two actual source sectors.
        target = sum(v for p,v in graph.pair(red,b).items()
                     if dispersed(p, red, b)
                     and any(all_together(k,red|a) for k in p))
        assert records*z <= spin[blue|b]*target
        assert target*z <= spin[red|a]*cost
        result["intermediate_mass"] += 2

def even_partitions(points):
    if points == 0:
        yield ()
        return
    i = points & -points
    rest = points ^ i
    part = rest
    while part:
        if part.bit_count() % 2:
            for partition in even_partitions(rest ^ part):
                yield (i | part,) + partition
        part = (part-1) & rest


def check_parity(result):
    """Check that an admissible switch splits at least half the affected pairs."""
    for pairs in range(1, 6):
        labels = (1 << (2*pairs))-1
        patterns = [3 << (2*i) for i in range(pairs)]
        for partition in even_partitions(labels):
            affected = sum(p not in partition for p in patterns)
            witness = False
            for chosen in range(labels+1):
                if any((block & chosen).bit_count() % 2 for block in partition):
                    continue
                count = sum((chosen & p).bit_count() % 2 for p in patterns)
                if 2*count >= affected:
                    witness = True
                    break
            assert witness
            result["split_labels"] += 1


def graph_of_size(n, variant=0):
    pairs = [(k,(k+1) % n) for k in range(n)]
    pairs.extend([(0,n//2), (1,n//2+1)])
    if variant:
        pairs.append((2,n-1))
    edges = []
    for k,(i,j) in enumerate(pairs):
        b = 2 + (k+variant) % 4
        a = b + 1 + (3*k+variant) % 2
        edges.append((i,j,a,b))
    return Graph(n,edges)


def main():
    result = Counter()
    for variant in range(2):
        g = graph_of_size(6,variant)
        check_response(g,result)
        check_determinant(g,result)
    g = graph_of_size(8)
    check_determinant(g,result)
    for n in (8,10,12):
        graph = g if n == 8 else graph_of_size(n)
        for trial in range(12):
            labels = [(i+trial) % n for i in range(n)]
            if trial % 3 == 2:
                labels[1],labels[n//2] = labels[n//2],labels[1]
            left = n//2 - (n//2) % 2
            first,second = labels[:left],labels[left:]
            # Keep two labels per side for new marks. A second family
            # exercises multi-band switching with four fresh marks.
            for x in range(2,left,2):
                for y in range(2,n-left,2):
                    check_mark(graph,result,mask(*first[:x]),mask(*second[:y]),
                               mask(*first[x:]),mask(*second[y:]))
    check_parity(result)
    print(json.dumps(result,indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
