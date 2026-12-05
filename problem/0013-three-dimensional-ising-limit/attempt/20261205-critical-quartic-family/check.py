"""Check the bundle bubble term and the pinning bound by exact finite sums."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import prod


def check_bundle(block_count, n):
    sites = range(block_count)
    blocks = [list(range(x * n, (x + 1) * n)) for x in sites]
    count = block_count * n
    edges = []
    for x in sites:
        edges.extend((i, j, Q(x + 1, 7)) for i, j in combinations(blocks[x], 2))
    for x in range(block_count - 1):
        edges.extend((i, j, Q(1, 8 + x)) for i in blocks[x] for j in blocks[x + 1])

    # The factors 1+t*s_i*s_j are Gibbs weights with tanh(J)=t.
    table = []
    for spins in product((-1, 1), repeat=count):
        weight = prod(1 + t * spins[i] * spins[j] for i, j, t in edges)
        table.append((spins, weight))
    total = sum(weight for _, weight in table)
    g = [[sum(weight * s[i] * s[j] for s, weight in table) / total
          for j in range(count)] for i in range(count)]

    source = [Q(x + 1) for x in sites]
    aux = [Q(1, x + 1) for x in sites]
    scale = [Q(2, n + x) for x in sites]
    amplitude = [n * value for value in scale]
    block_g = [[scale[x] * scale[y] * sum(g[i][j] for i in blocks[x] for j in blocks[y])
                for y in sites] for x in sites]
    micro_source = [source[x] * scale[x] for x in sites for _ in blocks[x]]
    micro_aux = [aux[x] * amplitude[x] ** 2 / n for x in sites for _ in blocks[x]]
    micro_f = [sum(value * a for value, a in zip(row, micro_source)) for row in g]
    block_f = [sum(value * a for value, a in zip(row, source)) for row in block_g]
    numerator = sum(w * f ** 2 for w, f in zip(aux, block_f)) ** 2
    assert numerator == sum(w * f ** 2 for w, f in zip(micro_aux, micro_f)) ** 2

    denominator = sum(micro_aux[i] * micro_aux[j] * g[i][j] ** 2
                      for i in range(count) for j in range(count))
    bubble = sum(aux[x] * aux[y] * block_g[x][y] ** 2 for x in sites for y in sites)
    contact = sum(aux[x] ** 2 * (amplitude[x] ** 2 - block_g[x][x]) ** 2 / (n - 1)
                  for x in sites)
    assert denominator == bubble + contact

    variance = sum(a * f for a, f in zip(source, block_f))
    fourth = sum(weight * sum(a * z for a, z in zip(micro_source, s)) ** 4
                 for s, weight in table) / total
    deficit = 3 * variance ** 2 - fourth
    assert 9 * deficit * denominator >= numerator
    assert deficit * sum(micro_source) ** 2 >= 2 * variance ** 3


if __name__ == "__main__":
    for block_count, n in ((2, 2), (2, 4), (3, 3)):
        check_bundle(block_count, n)
        print(f"Exact checks passed on {block_count} bundles of {n} spins")
