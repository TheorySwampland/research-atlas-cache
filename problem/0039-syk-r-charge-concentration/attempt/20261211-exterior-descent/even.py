"""The two exact Lefschetz maps on the intervening 14-variable block."""
from functools import cache
from itertools import combinations

from quintic import block, minor, prime, system


@cache
def b(k, i):
    return [a for a in combinations(range(14), k) if sum(a) % 7 == i % 7]


def form(k, seed):
    return {a: pow(j + seed, 11, prime) for j, a in enumerate(b(k, 0), 1)}


C = form(5, 2)
L = form(2, 27)
L2 = {}
for a, u in L.items():
    for z, v in L.items():
        if set(a).isdisjoint(z):
            k = tuple(sorted(a + z))
            sign = (-1)**sum(i > j for i in a for j in z)
            L2[k] = (L2.get(k, 0) + sign*u*v) % prime


def verify():
    strong = [406, 673, 479, 402, 661, 119, 969]
    determinants = {5: [238, 178, 567, 4, 4, 567, 831],
                    6: [406, 780, 505, 233, 416, 902, 774]}
    for i in range(7):
        rank, det = minor(block(C, b(4, i), b(9, i)))
        print("window", i, rank, det)
        assert rank == len(b(4, i)) and det == strong[i] != 0
    for j, action in [(5, L2), (6, L)]:
        for i in range(7):
            m = system([b(j, i), b(9-j, i)], [
                (b(j+5, i), {0: C}), (b(14-j, i), {0: action, 1: C})])
            expected = len(m[0]) - len(b(j-5, i))
            rank, det = minor(m)
            print("map", j, i, len(m[0]), expected, rank, det)
            assert rank == expected and det == determinants[j][i] != 0


if __name__ == "__main__":
    verify()
