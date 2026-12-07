from functools import cache
from itertools import permutations
from math import prod

from check_exhausted_route import (
    EDGES, FULL, PARITIES, Q, T, component, fk, ht, leg, quotient_leg, sector, source, trace,
)


@cache
def restored(kept, c, d):
    return sum(
        weight * quotient_leg(opened, FULL ^ kept, c, d)
        for opened, weight in fk(kept).items()
        if component(opened, c) != component(opened, d)
    )


@cache
def attachment(kept, visited, part):
    if visited & part:
        return Q(1)
    return 1 - prod(
        1 - T[e]
        for e, (x, y) in enumerate(EDGES)
        if not ((1 << e) & kept)
        and (((1 << x) & visited and (1 << y) & part)
             or ((1 << y) & visited and (1 << x) & part))
    )


def check(a, b, c, d, policy):
    direct = total = same_cluster_sample = Q(0)
    for odd, weight in PARITIES[source(a, b)].items():
        _, kept, _ = trace(FULL, a, odd, policy)
        direct += weight * restored(kept, c, d) / ht(FULL)
        total += weight * (leg(FULL, c, d) - leg(kept, c, d)) / ht(FULL)

    for opened, weight in fk(FULL).items():
        if any(component(opened, a) != component(opened, v) for v in (b, c, d)):
            continue
        odds = sector(opened, a, b)
        for odd in odds:
            report, kept, last = trace(FULL, a, odd, policy)
            left = component(opened & kept, c)
            right = component(opened & kept, d)
            if left == right:
                continue
            visited = sum(1 << v for v in ({last} | {site for _, site, _ in report}))
            kernel = quotient_leg(opened & kept, FULL ^ kept, c, d)
            inclusion = attachment(kept, visited, left) * attachment(kept, visited, right)
            same_cluster_sample += weight * kernel / (len(odds) * inclusion)

    assert same_cluster_sample == direct <= total
    return direct < total


def main():
    strict = 0
    count = 0
    for marks in permutations(range(6), 4):
        for policy in (0, 1):
            strict += check(*marks, policy)
            count += 1
    assert strict
    print(f"Verified {count} exact inverse-attachment equalities and nonnegative edge-marginal residuals")


if __name__ == "__main__":
    main()
