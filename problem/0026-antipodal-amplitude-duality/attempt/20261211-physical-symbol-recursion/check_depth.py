"""All-order four-slot identities over Q. No integrated symbols are inputs."""

import sys
from itertools import product, permutations
import sympy as s

sys.dont_write_bytecode = True
from check_third import check as suffix_check


def linear():
    W, pairs = suffix_check()
    k = s.kronecker_product
    I = s.eye(6)
    E = s.eye
    P = s.Matrix(
        [[0, -1, -1, 0, -1, -1], [-1, 0, -1, -1, 0, -1], [-1, -1, 0, -1, -1, 0]]
    )
    eta = I[0, :] + I[2, :] + I[4, :]
    B3 = k(I, pairs) * s.Matrix.hstack(*(k(W, E(6)) * k(I, pairs)).nullspace())
    L, T, Zt = eta, (I[0, :] - I[2, :]), -I[4, :]
    R = I[0, :] + I[1, :] + I[3, :] + I[4, :]
    Y = I[1, :]

    def read(*chars):
        return k(*chars[::-1]) * B3

    pdual = (pairs.T * pairs).inv() * pairs.T
    R1 = I[2, :] + I[1, :] + I[5, :] + I[4, :]

    duo = s.Matrix.vstack(*(k(P[i, :], P[j, :]) for i, j in permutations(range(3), 2)))
    trip = s.Matrix.vstack(
        *(
            k(I[i, :], I[j, :], I[h, :]) - k(I[j, :], I[i, :], I[h, :])
            for i, j, h in product(range(3), repeat=3)
            if i != j and len({i, j, h}) == 2
        ),
        *(
            k(I[i, :], I[j, :], I[h, :]) - k(I[i, :], I[h, :], I[j, :])
            for i, j, h in product(range(3), repeat=3)
            if j != h and len({i, j, h}) == 2
        ),
    )
    B3 = B3 * s.Matrix.hstack(*(s.Matrix.vstack(k(duo, I), trip) * B3).nullspace())
    B4 = k(I, B3) * s.Matrix.hstack(
        *(k(s.Matrix.vstack(W, duo), E(36)) * k(I, B3)).nullspace()
    )

    def read4(*chars):
        return k(*chars[::-1]) * B4

    B = s.Matrix.vstack(*(k(v, pdual) * B3 for v in (L, T, Zt)))
    DDD = s.Matrix.vstack(B, read(L, L, R), read(L, L, Y), read(Y, Y, Y))
    coef = (B3.T * B3).inv() * B3.T
    DB = s.Matrix.vstack(*(k(v, DDD * coef) * B4 for v in (L, T, Zt)))
    ofour = s.Matrix.vstack(
        DB, read4(L, L, L, R), read4(L, L, L, Y), read4(L, L, L, R1), read4(Y, Y, Y, Y)
    )

    assert B3.cols == 12 and B4.cols == 26

    def combination(data):
        return sum(
            (s.Rational(c) * ofour[i, :] for i, c in data.items()), s.zeros(1, B4.cols)
        )

    assert read4(L, L, R, R) == read4(L, L, R, T - Zt - L)
    # Each group of 21 contains L(f,g), T(f,g), C(f,g) and l l R, l l y, y y y.
    test = combination(
        {
            0: -2,
            3: 1,
            4: 2,
            5: 9,
            6: 2,
            9: -1,
            11: 1,
            18: -4,
            20: 4,
            30: -1,
            32: -1,
            39: 4,
            48: 4,
            51: 1,
            53: -1,
            63: 4,
            64: s.Rational(1, 2),
            66: 4,
        }
    )
    assert test == 4 * read4(R, L, L, R)
    print("both identities on 26 independent suffixes")


def markers():

    D = s.Symbol("D")
    C, T = s.symbols("C T", commutative=False)
    q = s.Symbol("q")
    Y, b3, b4, b04, H3, H4, IW, E3, M, N = s.symbols(
        "Y b3 b4 b04 H3 H4 IW E3 M N", commutative=False
    )
    # right-action notation used left, like operators on columns
    E = T - C
    fx, fy = (D + C) * Y, C * Y
    gz, gx = (D + C - T) * Y / 4, (D + C + T) * Y / 4
    gy = (D + C) * Y / 2  # D dy=fy-2gy gives gy=(D+C)Y/2
    dr = -Y
    rr = 4 * gz
    llr = D**2 * Y - b3
    lly = -(D**2) * Y - D * C * Y
    lllr = -b4 + 3 * D * llr + D**3 * dr
    llly = -b04 / 2 - D**3 * Y
    H3 = -3 * D**2 * Y / 4 + q * Y / 2 - IW / 4
    H4 = D**3 * Y / 2 + D * IW / 2 - q * D * Y + E3 - M
    rlr = (
        -H3
        + llr
        + lly / 4
        + D * (-fx / 2 + fy - gx + gz)
        + T * (fx / 2 - gx / 2 + gz / 2)
        + C * (gx + gz) / 2
    )
    rllr = (
        H4
        + lllr
        + llly / 8
        + D**2 * (-fx / 2 + gx / 4 + gy / 2 + 9 * gz / 4)
        + D * T * (fx / 2 - gx / 4 + gz / 4)
        + D * (-llr + H3)
        - T**2 * (gx + gz) / 4
        + T * llr
        + C * T * (fx + gx / 4 - gz / 4)
    )
    kin = (
        (T - C - D) * llr / 8
        + (-(D**3) * dr - 3 * D * llr + lllr) / 16
        + 7 * D**2 * rr / 8
        - 5 * D * rlr / 4
        + rllr / 2
    )
    spec = (
        -9 * b4 / 16
        + 3 * D * b3 / 8
        - 5 * E * b3 / 8
        - E * D**2 * Y / 4
        + 3 * (E**2 + 2 * q) * D * Y / 16
        - 3 * D * IW / 16
        - (M + N) / 2
    )
    diff = s.expand(kin - spec)

    t0, t1, t2, p, p2, p3 = s.symbols("u v w p p2 p3")
    b1 = t1 + t0**2 / 2
    n, r = s.symbols("n b", commutative=False)
    a = n - r
    J = r - n / 2
    mseq = {
        Y: s.Integer(1),
        b3: t0 * a + b1,
        b04: 2 * (a**3 + r**3) + 3 * (a * a * r + a * r * r + r * r * a + r * a * a),
        E3: (p**3 - 3 * p * p2 + 2 * p3) / 6,
        N: -(p**3 - 3 * p * p2 + 2 * p3) / 6,
    }

    def calc(expr):
        out = 0
        for term in s.Add.make_args(s.expand(expr)):
            scales, ops = term.args_cnc()
            f = mseq[ops[-1]]
            for v in ops[-2::-1]:
                for j in range(v.as_base_exp()[1]):
                    f = (
                        (n * f + f * n) / 2
                        if v.as_base_exp()[0] == C
                        else (J * f + f * J + p * f - 2 * q * f.diff(p))
                    )
                    f = s.expand(f)
            out += s.prod(scales).subs(D, -t0) * f
        return s.expand(out)

    def reduce4(expr):
        out = 0
        for term in s.Add.make_args(s.expand(expr)):
            scales, ops = term.args_cnc()
            ord = ""
            for v in ops:
                ord += str(v.as_base_exp()[0]) * int(v.as_base_exp()[1])
            if ord.count("n") > 1:
                gaps = ord.split("n")
                scales.extend(
                    [
                        {0: t0, 1: b1, 2: t2 + t0 * t1 + t0**3 / 6}[len(g)]
                        for g in gaps[1:-1]
                    ]
                )
                ord = "b" * (len(gaps[0])) + "n" + "b" * (len(gaps[-1]))
            out += s.prod(scales) * s.prod(n if v == "n" else r for v in ord)
        return s.expand(out)

    g = reduce4(calc(diff))
    assert g == 0
    print("fourth layer: zero marker residual")


if __name__ == "__main__":
    linear()
    markers()
