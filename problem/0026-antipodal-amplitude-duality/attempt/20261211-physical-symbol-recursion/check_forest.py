"""Independent calculation of all length-five terms of the two omitted sources."""

import sys

sys.dont_write_bytecode = True
from forest import Q, defaultdict, comb, product, plus, mul, clean, anchored, sector


def negative():
    out = defaultdict(lambda: defaultdict(Q))
    for j in range(-1, 4):
        c = -comb(4, j + 1)  # c_j times (-1)^j
        for k in range(1, 5):
            for i, r in product((0, 1), repeat=2):
                h = 4 - k - i - r
                if h < 0:
                    continue
                f = {"X" * h: Q(2**h * (-1) ** (i + r))}
                for tilt in [-2, 2]:
                    tree = (1, 1 + i, 150, ((1, (1, 1 + r, 150 - 100 * j + tilt, ())),))
                    plus(out[j - 3], Q(c, 2), mul(f, anchored(0, k, tree)))
                if j:
                    tree = (2, 2 + i + r, 25 if j < 3 else -4, ())
                    plus(
                        out[j - 3],
                        Q(c * (1 if j > 0 else -1), 2),
                        mul(f, anchored(0, k, tree)),
                    )
    return {k: clean(f) for k, f in out.items() if any(f.values())}


def check():
    total = defaultdict(lambda: defaultdict(Q))
    for name in ("FF", "FP", "PP", "Fss", "Pss", "ssss"):
        for i, f in sector(name).items():
            plus(total[int(i)], 1, f)
    bad = {w for f in total.values() for w, c in f.items() if c and set(w) - set("XZ")}
    assert not bad, bad
    neg = negative()
    k2 = {
        "XXXZZ": -4,
        "XXZXZ": -6,
        "XXZZX": -8,
        "XZXXZ": -6,
        "XZXZX": -4,
        "ZXXZX": 12,
        "ZXZXX": 32,
        "ZZXXX": 64,
    }
    k1 = {"XXXZX": 4, "XXZXX": 10, "XZXXX": 22, "ZXXXX": 44}
    expected = defaultdict(lambda: defaultdict(Q))
    for j in range(5):
        plus(expected[-j], -comb(4, j), k2)
        if j <= 1:
            plus(expected[-j], -comb(4, j), k1)
    assert neg == expected
    assert neg[-4]["ZZXXX"] == -64
    assert total[-4]["ZZXXX"] == -64  # numerator, denominator is A^4-1
    print(
        "four-large-particle tensor numerator",
        sum(len(clean(f)) for f in total.values()),
    )
    print("negative-power tensor", sum(len(f) for f in neg.values()))
    print("extra letters", len(bad))
    for i, f in neg.items():
        plus(total[i], -1, f)
        plus(total[i + 4], 1, f)
    rem = {i: clean(f) for i, f in total.items() if any(f.values())}
    assert not rem, rem
    print("all length-five terms cancel")


if __name__ == "__main__":
    check()
