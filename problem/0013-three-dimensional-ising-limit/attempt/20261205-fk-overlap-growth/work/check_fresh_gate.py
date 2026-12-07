"""Check the prescribed trail and every exterior parity sector in a 4 x 4 x 4 cell."""

from collections import deque
from itertools import product


SIDE = 4
SITES = tuple(product(range(SIDE), repeat=3))
BOUNDARY = [v for v in SITES if 0 in v or SIDE - 1 in v]


def step(site, axis, amount):
    point = list(site)
    point[axis] += amount
    return tuple(point)


def bond(u, v):
    return tuple(sorted((u, v)))


BONDS = {bond(v, step(v, axis, 1))
         for v in SITES for axis in range(3) if v[axis] < SIDE - 1}


def search(start, allowed):
    graph = {}
    for u, v in sorted(allowed):
        graph.setdefault(u, []).append(v)
        graph.setdefault(v, []).append(u)
    parents = {start: None}
    waiting = deque([start])
    while waiting:
        u = waiting.popleft()
        for v in graph.get(u, ()):
            if v not in parents:
                parents[v] = u
                waiting.append(v)
    return parents


def path_to(parents, vertex):
    path = []
    while vertex is not None:
        path.append(vertex)
        vertex = parents[vertex]
    return list(reversed(path))


def certificate(entry, direction):
    across = (direction + 1) % 3
    vertical = (direction + 2) % 3
    z = (1, 1, 1)
    other = step(z, direction, 1)
    removed = {z, other}
    u, v = step(z, across, 1), step(other, across, 1)
    walk = [entry]
    projected = step(entry, vertical, 1 - entry[vertical])
    if projected in removed:
        assert entry[vertical] in (0, SIDE - 1)
        walk.append(step(entry, across, -1))
    while walk[-1][vertical] != 1:
        walk.append(step(walk[-1], vertical, 1 if walk[-1][vertical] == 0 else -1))

    # Stop upon first reaching either end of the reserved parallel edge.
    layer = {e for e in BONDS if all(x[vertical] == 1 and x not in removed for x in e)}
    parents = search(walk[-1], layer - {bond(u, v)})
    to_u, to_v = path_to(parents, u), path_to(parents, v)
    route, last = (to_u, v) if len(to_u) <= len(to_v) else (to_v, u)
    walk.extend(route[1:] + [last])
    forced = {bond(x, y) for x, y in zip(walk, walk[1:])}
    assert len(set(walk)) == len(walk) and not removed.intersection(walk)
    assert bond(walk[-2], walk[-1]) == bond(u, v)
    free = {e for e in BONDS - forced if not removed.intersection(e)}
    tree = search(entry, free)
    assert set(tree) == set(SITES) - removed
    # The boundary map on this tree reaches every even subset. Verify a basis
    # for the exterior defects after prescribing the trail and the isolated gate.
    defect = {entry, walk[-1]}
    for mark in BOUNDARY:
        requested = ({entry} ^ {mark}) ^ defect
        current = set()
        for point in requested:
            path = path_to(tree, point)
            current.symmetric_difference_update(bond(x, y) for x, y in zip(path, path[1:]))
        result = set()
        for x, y in forced | current:
            result.symmetric_difference_update((x, y))
        assert result == {entry} ^ {mark}
    return len(forced)


if __name__ == "__main__":
    lengths = [certificate(entry, axis) for entry in BOUNDARY for axis in range(3)]
    print(f"Verified {len(lengths)} trails, {len(lengths) * len(BOUNDARY)} "
          f"affine parity checks, and connected remainders. Maximum length {max(lengths)}.")
