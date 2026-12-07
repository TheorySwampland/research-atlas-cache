"""Check the random-root exposure identities using exact integer weights on K4."""

from collections import deque
from fractions import Fraction
from itertools import combinations

weights = (1, 2, 3, 5)
edges = list(combinations(range(len(weights)), 2))
coeff = (2, -1, 3, 1, -2, 4)
total_f = sum(weights)
n_edges = len(edges)
incident = [[] for _ in weights]
for e, (u, v) in enumerate(edges):
    incident[u].append((e, v))
    incident[v].append((e, u))


def explore(start, opened, eligible):
    reached = {start}
    read = set()
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for e, v in incident[u]:
            if eligible & (1 << e) and v not in reached:
                read.add(e)
                if opened & (1 << e):
                    reached.add(v)
                    queue.append(v)
    return sum(weights[u] for u in reached), read


def component_masses(opened):
    parts = [{u} for u in range(len(weights))]
    for e, (u, v) in enumerate(edges):
        if opened & (1 << e):
            a = next(group for group in parts if u in group)
            b = next(group for group in parts if v in group)
            if a is not b:
                parts.remove(b)
                a.update(b)
    return [sum(weights[u] for u in group) for group in parts]


def quadratic(opened):
    return sum(mass**2 for mass in component_masses(opened))


def check():
    normalizer = 0
    first_level = [0] * n_edges
    pivotal = [0] * n_edges
    exposure = [0] * n_edges
    read_square = root_full = root_read = root_second = third = 0
    for spin in range(1 << len(weights)):
        eligible = sum(1 << e for e, (u, v) in enumerate(edges)
                       if ((spin >> u) & 1) == ((spin >> v) & 1))
        # p=1/3. Relative spin weight is (2/3) per disagreeing edge.
        spin_weight = 2 ** (n_edges - eligible.bit_count()) * 3 ** eligible.bit_count()
        for coins in range(1 << n_edges):
            a = spin_weight * 2 ** (n_edges - coins.bit_count())
            normalizer += a
            opened = eligible & coins
            q = quadratic(opened)
            score = [3 * ((coins >> e) & 1) - 1 for e in range(n_edges)]
            linear = sum(v * xi for v, xi in zip(coeff, score))
            for e, xi in enumerate(score):
                first_level[e] += a * q * xi
                pivotal[e] += a * (q - quadratic(opened & ~(1 << e)))
            summed_root_mass = 0
            for u, w in enumerate(weights):
                mass, read = explore(u, opened, eligible)
                stopped = sum(coeff[e] * score[e] for e in read)
                summed_root_mass += w * mass
                b = a * w
                root_second += b * mass**2
                root_full += b * mass * linear
                root_read += b * mass * stopped
                read_square += b * stopped**2
                for e in read:
                    exposure[e] += b
            assert summed_root_mass == q
            third += a * sum(mass**3 for mass in component_masses(opened))
    assert first_level == [2 * b for b in pivotal]
    assert root_full == root_read == sum(v * a for v, a in zip(coeff, first_level))
    assert read_square == 2 * sum(v**2 * q for v, q in zip(coeff, exposure))
    assert root_second == third
    # Cauchy bound for the normalized independent coins, with sup revealment.
    delta = Fraction(max(exposure), normalizer * total_f)
    coeff_norm2 = Fraction(sum(a**2 for a in first_level),
                           2 * normalizer**2 * total_f**4)
    root_l2sq = Fraction(root_second, normalizer * total_f**3)
    assert coeff_norm2 <= delta * root_l2sq
    print("PASS: 16 spin states x 64 independent coin states x 4 roots")
    print("max revealment =", delta, "; first-level norm squared =", coeff_norm2)


if __name__ == "__main__":
    check()
