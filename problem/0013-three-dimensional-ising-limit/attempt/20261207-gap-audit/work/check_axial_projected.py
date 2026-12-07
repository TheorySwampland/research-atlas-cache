"""Cross-sheet source on the five-site sewn-scale fixture, for every partial record."""
from fractions import Fraction
from itertools import product
from check_sewn_scale import activation, n, partial, rest, root

positions, weights = (n + 1, n + 4), (2, 3)
full_den = full_num = floating_records = 0
for mask in range(1 << len(partial)):
    labels, partial_weight = activation(root, partial, mask)
    base = labels[:n]
    projected = [(base.index(labels[y]), w) for y, w in zip(positions, weights)
                 if labels[y] in base]
    floating_records += len(projected) < len(positions)
    den = num = proj_den = proj_num = 0
    for residual in range(1 << len(rest)):
        full, weight = activation(labels, rest, residual)
        first, reduced_weight = activation(base, rest, residual)
        weight *= 2 ** len(set(full))
        reduced_weight *= 2 ** len(set(first))
        den += weight
        num += weight * sum(w for y, w in zip(positions, weights) if full[y] == full[0])
        proj_den += reduced_weight
        proj_num += reduced_weight * sum(w for y, w in projected if first[y] == first[0])
    assert num * proj_den == proj_num * den
    full_num += partial_weight * num
    full_den += partial_weight * den

spin_num = spin_den = 0
for spin in product((-1, 1), repeat=2*n):
    w = 1
    for u, v, bond in partial + rest:
        if spin[u] == spin[v]:
            w *= 1 + bond
    spin_den += w
    spin_num += w * spin[0] * sum(b * spin[y] for y, b in zip(positions, weights))
assert full_num * spin_den == full_den * spin_num
assert floating_records > 0
print("1024 partial traces checked;", floating_records, "with floating mass; moment",
      Fraction(spin_num, spin_den))
