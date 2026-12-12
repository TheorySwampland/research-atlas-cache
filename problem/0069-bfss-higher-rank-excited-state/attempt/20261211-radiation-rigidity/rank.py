"""Exact elimination of short rows over a prime field."""
from collections import defaultdict
import sys
from fiber import matrix


def reduce_matrix(n, rows, p, stop):
    cols = [set() for _ in range(n)]
    buckets = defaultdict(set)
    for i, r in enumerate(rows):
        buckets[len(r)].add(i)
        for j in r:
            cols[j].add(i)
    lower = 1
    pivot = set()
    while True:
        while lower <= stop and not buckets[lower]:
            lower += 1
        if lower > stop:
            break
        i = buckets[lower].pop()
        r = rows[i]
        j = min(r, key=lambda k: len(cols[k]))
        assert j not in pivot
        pivot.add(j)
        inv = pow(r[j], -1, p)
        for k in r:
            cols[k].remove(i)
        for a in tuple(cols[j]):
            s = rows[a]
            buckets[len(s)].remove(a)
            w = s[j] * inv % p
            for k, v in r.items():
                x = (s.get(k, 0) - w * v) % p
                if x:
                    if k not in s:
                        cols[k].add(a)
                    s[k] = x
                elif k in s:
                    del s[k]
                    cols[k].remove(a)
            assert j not in s
            if s:
                lower = min(lower, len(s))
                buckets[len(s)].add(a)
        rows[i] = {}
    return sorted(set(range(n)) - pivot), [r for r in rows if r]


if __name__ == "__main__":
    seen = set()
    for part in range(4):
        n, table = matrix(part)
        assert seen.isdisjoint(table)
        seen.update(table)
        rows = list(table.values())
        del table
        keep, rest = reduce_matrix(n, rows, 13, 24)
        print(part, len(rest), len(keep))
        idx = {k: v for v, k in enumerate(keep)}
        for row in rest:
            print(len(row), *(item for k, x in row.items() for item in (idx[k], x)))
        sys.stdout.flush()
        print("part", part, "width", n, "pivots", n - len(keep),
              "remaining", len(rest), len(keep), file=sys.stderr)
        del rest, rows
