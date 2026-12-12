"""Exact two- and three-loop checks of the two highest first-power lengths."""
import json
import sys
from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from pathlib import Path

root = Path(sys.argv[1])


@cache
def shuffle(x, y):
    if not x or not y:
        return {x + y: 1}
    result = defaultdict(int)
    for w, n in shuffle(x[1:], y).items():
        result[x[:1] + w] += n
    for w, n in shuffle(x, y[1:]).items():
        result[y[:1] + w] += n
    return dict(result)


def two_loop():
    data = json.loads((root / "physical-connection.json").read_text())
    source = data["form_factor_residue_matrix_sparse"]
    entries = [defaultdict(list) for _ in range(6)]
    for i, letter in enumerate("abcdef"):
        for row, col, value in source[letter]:
            entries[i][col].append((row, Fraction(value)))
    h = defaultdict(Fraction)
    for word in product(range(6), repeat=4):
        state = {0: 1}
        for i in word:
            result = defaultdict(Fraction)
            for pos, c in state.items():
                for row, value in entries[i][pos]:
                    result[row] += c * value
            state = result
        h[word] = state[13]
    one = [(i, j+3) for i in range(3) for j in range(3) if i != j]
    for left, right in product(one, repeat=2):
        for w, n in shuffle(left, right).items():
            h[w] -= Fraction(n, 2)
    image = ({0: 1, 1: -1, 2: -1}, {0: -1, 1: 1, 2: -1}, {0: -1, 1: -1, 2: 1},
             {0: -1, 3: 1}, {1: -1, 4: 1}, {2: -1, 5: 1})
    r = defaultdict(Fraction)
    for word, value in h.items():
        if not value:
            continue
        for terms in product(*(image[i].items() for i in word)):
            coefficient = value
            for _, sign in terms:
                coefficient *= sign
            r[tuple(i for i, _ in terms)] += coefficient
    return {w: c for w, c in r.items() if c}


def three_loop():
    data = json.loads((root / "three-loop-target.json").read_text())
    return {tuple(w): Fraction(c) for w, c in data["remainder_three_loop_primitive"]}


def check(loop, r, previous):
    # U, B, L are 0, 1, 2. Entries with key j multiply A**j.
    normal = {0: 0, 1: 2, 2: 1, 3: 1, 5: 0}
    reg = {2: {0: -1, -1: -1}, 4: {0: -1}, 5: {0: 1, 1: 1}}
    leading = defaultdict(Fraction)
    second = defaultdict(Fraction)
    for w, c in r.items():
        for j, target in ((0, leading), (1, second)):
            if j == 1 and w[-1] != 1:
                continue
            if 4 in w[:-1-j]:
                continue
            prefix = tuple(normal[i] for i in w[:-1-j])
            for power, sign in reg.get(w[-1-j], {}).items():
                target[prefix, power] += c * sign
    tau = {w: c for (w, p), c in leading.items() if p == 1 and c}
    inv = {-1: 1, 0: 2, 1: 1}
    for w, c in tau.items():
        for p, coeff in inv.items():
            leading[w, p] -= coeff * c
            if w[-1] == 2:
                second[w[:-1], p] -= coeff * c
    assert not any(leading.values())
    for w, c in tau.items():
        if w[-1] in (0, 1):
            second[w[:-1], 0] -= c
        if w[-1] == 2:
            for p in [-1, 1]:
                second[w[:-1], p] += c
    for p in [-1, 1]:
        lower = previous if loop > 2 else {((p+1)//2,): 2}
        for w, c in lower.items():
            for v, n in shuffle((2,), w).items():
                second[v, p] -= 2*c*n
    nonzero = {w: c for w, c in second.items() if c}
    assert not nonzero, (loop, len(nonzero), list(nonzero.items())[:5])
    print(f"L={loop}  input={len(r)}  tau={len(tau)}  residual=0")
    return tau


if __name__ == "__main__":
    check(3, three_loop(), check(2, two_loop(), {}))
