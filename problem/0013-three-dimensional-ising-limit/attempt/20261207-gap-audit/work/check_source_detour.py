"""Check the local-record visit inequality and parity projection with integer FK weights."""
from collections import Counter
from fractions import Fraction

edges = [(0, 1), (1, 2), (0, 2), (0, 3), (1, 3), (1, 4), (2, 5), (3, 4), (4, 5)]
n = 6
inside = 7
box = [0, 1, 2]

def components(mask):
    group = list(range(n))
    for i, (u, v) in enumerate(edges):
        if mask >> i & 1:
            old, new = group[v], group[u]
            group = [new if x == old else x for x in group]
    return group

state = range(1 << len(edges))
partition = [components(s) for s in state]
boundary = [0] * len(state)
for s in state:
    for i, (u, v) in enumerate(edges):
        if s >> i & 1:
            boundary[s] ^= (1 << u) ^ (1 << v)

def contained(mask):
    subset = mask
    while True:
        yield subset
        if subset == 0:
            return
        subset = (subset-1) & mask

def check(record):
    inner = partition[record]
    reps = [v for i, v in enumerate(box) if all(inner[v] != inner[u] for u in box[:i])]
    pair = [[0] * n for _ in range(n)]
    visit = [[Fraction() for _ in range(n)] for _ in range(n)]
    total = 0
    for w in state:
        if w & inside != record:
            continue
        cells = partition[w]
        weight = 2 ** len(set(cells))  # FK edge odds v=1, p=1/2
        total += weight
        for x in range(n):
            for y in range(n):
                if cells[x] != cells[y]:
                    continue
                pair[x][y] += weight
                target = (1 << x) ^ (1 << y)
                counts = Counter()
                hits = 0
                for odd in contained(w):
                    if boundary[odd] != target:
                        continue
                    counts[odd & ~inside] += 1
                    hits += any(partition[odd][x] == partition[odd][v] for v in box)
                expected = set()
                for ext in contained(w & ~inside):
                    defects = boundary[ext] ^ target
                    for v in set(inner):
                        if sum((defects >> u) & 1 for u in range(n) if inner[u] == v) % 2:
                            break
                    else:
                        expected.add(ext)
                assert set(counts) == expected and len(set(counts.values())) == 1
                visit[x][y] += Fraction(weight*hits, sum(counts.values()))
    for x in range(n):
        for y in range(n):
            # All g factors have the same original conditional FK normalizer.
            rhs = sum(pair[x][v] * pair[y][v] for v in reps)
            assert visit[x][y] * total <= rhs

if __name__ == "__main__":
    for record in range(8):
        check(record)
    print("8 internal records x 36 ordered pairs; all 512 FK graphs and projected parity fibers checked")
