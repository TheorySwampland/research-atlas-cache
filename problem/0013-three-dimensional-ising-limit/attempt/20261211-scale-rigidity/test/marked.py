"""Two spins with correlation 1/5. Check the signed mixed cumulant exactly."""

from fractions import Fraction
from itertools import product
from math import prod

rho = Fraction(1, 5)
signs = list(product((-1, 1), repeat=2))
prob = [(1 + rho * x * y) / 4 for x, y in signs]


def mixed(labels):
    """Joint cumulant by partitions grouped by the block of its first index."""

    def moment(part):
        return sum(
            w * prod(s[j] if j != 2 else s[0] - s[1] for j in part)
            for w, s in zip(prob, signs)
        )

    def cumulant(part):
        result = moment(part)
        for mask in range((1 << (len(part) - 1)) - 1):
            head = part[:1] + tuple(
                j for i, j in enumerate(part[1:]) if (mask >> i) & 1
            )
            tail = tuple(j for i, j in enumerate(part[1:]) if not ((mask >> i) & 1))
            result -= cumulant(head) * moment(tail)
        return result

    return cumulant(labels)


A = mixed((0, 0, 1, 1, 0, 0))
B = mixed((0, 0, 1, 1, 0, 1))
D = mixed((0, 0, 1, 1, 2, 2))
assert (A, B, D) == (16 * rho**2, 4 * rho + 12 * rho**3, 2 * (A - B)) and D < 0
print(A, B, D)
