"""Exact tests with two independently sampled currents on a square with a diagonal."""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import factorial, prod


EDGES = ((0, 1), (1, 2), (2, 3), (3, 0), (1, 3))
VERTICES = range(4)
ALL = (1 << len(EDGES)) - 1


@cache
def partition(mask):
    group = list(VERTICES)
    for i, (u, v) in enumerate(EDGES):
        if mask & (1 << i):
            old, new = group[v], group[u]
            group = [new if label == old else label for label in group]
    return tuple(group)


def connected(mask, a, b):
    labels = partition(mask)
    return labels[a] == labels[b]


def cut_rank(mask, removed):
    kept_components = len(set(partition(mask & ~removed)))
    removed_components = len(set(partition(mask & removed)))
    return len(VERTICES) + len(set(partition(mask))) - kept_components - removed_components


def current_tables():
    # exp(J)=2. A common factor 4 per lattice bond makes all weights integral.
    table = defaultdict(lambda: defaultdict(int))
    for state in product(range(3), repeat=len(EDGES)):
        mask = boundary = 0
        for i, (u, v) in enumerate(EDGES):
            if state[i]:
                mask |= 1 << i
            if state[i] == 2:
                boundary ^= (1 << u) | (1 << v)
        table[boundary][mask] += prod((4, 1, 3)[category] for category in state)
    return table


def main():
    table = current_tables()

    @cache
    def mass(source, allowed):
        return sum(w for support, w in table[source].items() if not support & ~allowed)

    configs = orders = 0
    first_strict = rank_strict = False
    for a, b in combinations(VERTICES, 2):
        source = (1 << a) | (1 << b)
        weights = defaultdict(int)
        for first, w in table[source].items():
            for second, v in table[0].items():
                weights[first | second] += w * v
        denominator = sum(weights.values())
        for removed in range(ALL + 1):
            kept = ALL ^ removed
            survival = Fraction(mass(source, kept) * mass(0, ALL), mass(0, kept) * mass(source, ALL))
            conditioned = Fraction()
            cut_conditioned = first_bill = root_bill = Fraction()
            first_records = []
            for mask, w in weights.items():
                assert connected(mask, a, b)
                roots = partition(mask)
                root_mask = sum(1 << i for i, (u, _) in enumerate(EDGES)
                                if mask & (1 << i) and roots[u] == roots[a])
                contacts = root_mask & removed
                count = contacts.bit_count()
                pivot_mask = sum(1 << i for i in range(len(EDGES))
                                 if contacts & (1 << i) and not connected(mask ^ (1 << i), a, b))
                if count:
                    first_bill += Fraction(w * pivot_mask.bit_count(), count)
                    first_records.append((contacts, pivot_mask, w))
                tilt = Fraction(w, 2**cut_rank(mask, removed))
                conditioned += tilt
                if not connected(mask & kept, a, b):
                    cut_conditioned += tilt
                    root_bill += Fraction(w, 2**cut_rank(root_mask, removed))
            assert conditioned / denominator == Fraction(
                mass(0, kept) * mass(0, removed), 4**len(EDGES) * mass(0, ALL)
            )
            assert cut_conditioned / conditioned == 1 - survival
            assert first_bill / denominator <= 1 - survival
            assert root_bill / denominator <= 1 - survival
            to_delete = [1 << i for i in range(len(EDGES)) if removed & (1 << i)]
            order_sum = 0
            for order in permutations(to_delete):
                first_mass = sum(w for contacts, pivots, w in first_records
                                 if next(e for e in order if contacts & e) & pivots)
                assert Fraction(first_mass, denominator) <= 1 - survival
                order_sum += first_mass
                orders += 1
            assert first_bill == Fraction(order_sum, factorial(len(to_delete)))
            if len(to_delete) == 1:
                u, v = EDGES[removed.bit_length() - 1]
                old_edge_spin = Fraction(mass((1 << u) | (1 << v), kept), mass(0, kept))
                assert (1 + Fraction(3, 5) * old_edge_spin) * first_bill / denominator == 1 - survival
            first_strict |= 0 < first_bill / denominator < 1 - survival
            rank_strict |= 0 < root_bill / denominator < 1 - survival
            configs += 1
    assert first_strict and rank_strict
    print(f"Verified {configs} source/cut pairs, {orders} deterministic orders, the one-bond cost and cycle tilts.")


if __name__ == "__main__":
    main()
