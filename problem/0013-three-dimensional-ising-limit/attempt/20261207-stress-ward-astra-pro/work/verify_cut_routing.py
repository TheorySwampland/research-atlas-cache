"""Check disjoint paths for every ordered pair of entrance sites of the cut box."""

from itertools import permutations, product


def neighbors(site, box):
    for axis in range(3):
        for step in (-1, 1):
            point = list(site)
            point[axis] += step
            neighbor = tuple(point)
            if neighbor in box:
                yield neighbor


def axis_route(start, target, order):
    point = list(start)
    yield tuple(point)
    for axis in order:
        while point[axis] != target[axis]:
            point[axis] += 1 if target[axis] > point[axis] else -1
            yield tuple(point)


def reachable(start, target, excluded, adjacency):
    if start in excluded or target in excluded:
        return False
    seen = {start}
    queue = [start]
    for vertex in queue:
        if vertex == target:
            return True
        for neighbor in adjacency[vertex]:
            if neighbor not in seen and neighbor not in excluded:
                seen.add(neighbor)
                queue.append(neighbor)
    return False


def verify():
    box = set(product(range(-2, 4), range(-2, 3), range(4)))
    adjacency = {vertex: tuple(neighbors(vertex, box)) for vertex in box}
    entries = sorted((x, y, z) for x, y, z in box
                     if x in (-2, 3) or y in (-2, 2) or z == 3)
    assert len(entries) == 84
    left, right = (0, 0, 0), (1, 0, 0)
    orders = list(permutations(range(3)))
    for first in entries:
        candidates = [{first, *axis_route(step, left, order)}
                      for step in (first, *adjacency[first]) for order in orders]
        for second in entries:
            if second != first and not any(
                    reachable(second, right, route, adjacency) for route in candidates):
                raise AssertionError((first, second))
    return len(entries) * (len(entries) - 1)


if __name__ == "__main__":
    print("Ordered entrance pairs with disjoint prescribed paths:", verify())
