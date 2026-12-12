"""Integer checks of (3) in colour.md, using distinguishable magnetic tags."""

from itertools import product
from random import Random

COSINE = (0, 1, 0, 0, 0, -1, 0, -1, 0, 0, 0, 1)


def kernel(rows, width):
    pivots = {}
    for v in rows:
        while v:
            p = v.bit_length() - 1
            if p not in pivots:
                pivots[p] = v
                break
            v ^= pivots[p]
    basis = [1 << j for j in range(width) if j not in pivots]
    for j, row in sorted(pivots.items()):
        basis = [x | ((((row & x).bit_count()) % 2) << j) for x in basis]
    x = 0
    yield x
    for t in range(1, 1 << len(basis)):
        x ^= basis[(t & -t).bit_length() - 1]
        yield x


def pair_count(vertices, edges, tags):
    """Aggregate all split weights by the subset of red external tags."""
    n = len(tags)
    rows = [0] * vertices
    for j, v in enumerate(tags):
        rows[v] ^= 1 << j
    for j, (u, v) in enumerate(edges, n):
        rows[u] ^= 1 << j
        rows[v] ^= 1 << j
    if any(row.bit_count() % 2 for row in rows):
        return {}
    dist = {}
    for mask in kernel(rows, n + len(edges)):
        if not mask & 1:
            continue
        parent = list(range(2 * vertices))

        def find(i):
            while i != parent[i]:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        def endpoint(v, tag):
            return v + vertices * ((mask >> tag) & 1)

        for j, (u, v) in enumerate(edges, n):
            parent[find(endpoint(u, j))] = find(endpoint(v, j))
        marked = [find(endpoint(v, j)) for j, v in enumerate(tags)]
        if marked.count(marked[0]) < 4:
            continue
        empty = len({find(v) for v in range(2 * vertices)} - set(marked))
        e = len(edges) - 2 * vertices + n - 1 + empty
        assert e >= 0
        word = (mask >> 1) & ((1 << (n - 1)) - 1)
        dist[word] = dist.get(word, 0) + (1 << e)
    return dist


def direct_count(vertices, edges, tags):
    """Use the unaveraged factor 1 - N1 + N2, with no root reach test."""
    dist = {}
    n = len(tags) - 1
    for colours in product(range(4), repeat=n + len(edges)):
        degree = [0] * vertices
        degree[tags[0]] ^= 1
        for v, c in zip(tags[1:], colours):
            degree[v] ^= 1 << c
        for (u, v), c in zip(edges, colours[n:]):
            degree[u] ^= 1 << c
            degree[v] ^= 1 << c
        if any(degree):
            continue
        external = colours[:n]
        word = sum((c < 2) << j for j, c in enumerate(external))
        dist[word] = dist.get(word, 0) + 1 - external.count(0) + external.count(1)
    return {k: v for k, v in dist.items() if v}


def score(n, dist, signs):
    return sum(v * COSINE[(n - 2 * (s ^ signs).bit_count()) % 12] for s, v in dist.items())


def sample(vertices, n, edge_count, rng):
    """Give all local degrees even by planting unoriented trails, then forget them."""
    pairs = (n + 1) // 2
    starts = [rng.randrange(vertices) for _ in range(pairs)]
    ends = starts.copy()
    edges = []
    for _ in range(edge_count):
        j = rng.randrange(pairs)
        u = ends[j]
        v = (u + rng.randrange(1, vertices)) % vertices
        edges.append((u, v))
        ends[j] = v
    tags = starts + ends
    rng.shuffle(tags)
    return edges, tags


def main():
    rng = Random(47296)
    direct = 0
    checked = nonzero = 0
    for n in (1, 3, 5, 7, 9):
        for vertices in range(2, 6):
            for k in range(12):
                edges, tags = sample(vertices, n, k % 6, rng)
                dist = pair_count(vertices, edges, tags)
                if len(edges) + n <= 7:
                    assert dist == direct_count(vertices, edges, tags)
                    direct += 1
                for word in range(1 << (n - 1)):
                    value = score(n, dist, word)
                    if value < 0:
                        raise AssertionError((n, vertices, edges, tags, word, value))
                    nonzero += value > 0
                    checked += 1
    print("paired vs four-colour", direct)
    print("signs up to global change", checked, "positive", nonzero)


if __name__ == "__main__":
    main()
