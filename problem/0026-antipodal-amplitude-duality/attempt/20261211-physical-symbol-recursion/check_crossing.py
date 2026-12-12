"""Single angular crossing on physical-first nine-letter symbols.

All ranks use rational arithmetic. No perturbative coefficient is read.
"""
import argparse
from itertools import permutations
from math import prod
import sys

import sympy as s

sys.dont_write_bytecode = True
from check_fifth_suffix import kernel, kron, rank

J = s.SparseMatrix.eye(9)
D, M, Y = J[:, :3], J[:, 3:6], J[:, 6:]
cyclic = ((0, 1, 2), (1, 2, 0), (2, 0, 1))


def stack(*blocks):
    return s.SparseMatrix.vstack(*(s.SparseMatrix(M) for M in blocks))


def span(A):
    R, pivots = A.to_DM().to_field().rref(method="GJ")
    return s.SparseMatrix(R.to_Matrix()[:len(pivots), :])


def wedge(y):
    # The local coordinates are log y_i. A rational sample is used only
    # as a necessary integrability condition on a generic tensor.
    P = J[:3, :3]

    def log(*indices):
        t = prod(y[j] for j in indices)
        return s.Rational(t, t-1)*sum((P[:, j] for j in indices), s.zeros(3, 1))

    q = []
    for i, j, k in cyclic:
        u = P[:, i]+log(j)+log(k)-log(i, j)-log(i, k)
        U = log(i)+log(i, j, k)-log(i, j)-log(i, k)
        q.append((u, U-u, P[:, i]))
    total = sum((t[0] for t in q), s.zeros(3, 1))
    F = s.Matrix.hstack(*(2*t[0]-total for t in q), *(t[1] for t in q), *(t[2] for t in q))
    return stack(*(kron(F[i, :], F[j, :])-kron(F[j, :], F[i, :]) for i, j, _ in cyclic))


def relations():
    W = span(stack(*(wedge(y) for k in (5, 6) for y in permutations((2, 3, k)))))
    both = span(stack(W, *(kron(D[:, i], D[:, j]).T for i, j, _ in cyclic)))
    assert W.rows == 26 and both.rows == 29
    return both


def angular():
    # Rows dual to log(x_i/(x_j x_k)), log((1-x_i)/x_i), log Y_i.
    x, _, z = ((D[:, i]-D[:, j]-D[:, k]-M[:, i]).T for i, j, k in cyclic)
    e, R = M[:, 1].T+x+z, -2*D[:, 2].T
    b = z-Y[:, 2].T
    n = x+Y[:, 0].T+b-e
    N = x-Y[:, 0].T+z+Y[:, 2].T-e
    return e, R, b, n, N


def fifth(extract):
    def read(w):
        row = s.SparseMatrix.eye(1)
        for step, letter in zip(extract, w):
            row = row*step[letter]
        return row

    assert read("reeernN") == (3*read("eeereen")-read("eereeen")-read("eereern")
                                +2*read("eereren")+2*read("eerreen")-read("reeeren"))
    assert 2*read("eerernN") == (2*read("eeeeren")+3*read("eeerren")-2*read("eereeen")
                                  -2*read("eerreen")+read("eerrren")
                                  -2*read("eeernbn")-2*read("eerrnbn"))


def check(order):
    rel = relations()
    e, R, b, n, N = angular()
    E = s.SparseMatrix.eye(1)
    H = s.SparseMatrix.zeros(0, 1)
    prev_n = None
    prev = D
    extract = []
    dim = [1, 3]
    for d in range(1, order+1):
        if d >= 2:
            tail = kron(J, prev)
            system = kron(rel, s.eye(dim[d-2]))*tail
            prev = kernel(system)
            dim.append(prev.cols)

        def append(v):
            return kron(v, s.eye(dim[d-1]))*prev

        ee, rr, bb, nn, NN = map(append, (e, R, b, n, N))
        if d <= 7:
            extract.append(dict(zip("erbnN", (ee, rr, bb, nn, NN))))
        if d == 7:
            fifth(extract)
        # The latest read amplitude slot appears on the left in prev.
        En = E*nn
        H = span(stack(H*ee, H*bb, H*nn, En))
        E = span(stack(E*ee, E*rr, E*bb))
        if d >= 2:
            C = prev_n*NN
            stats = (dim[d], E.rows, H.rows, rank(C), rank(C*kernel(H)))
            print(d, stats, flush=True)
            if d <= 9:
                expected = [(6, 5, 1, 0, 0), (13, 9, 3, 1, 0),
                            (26, 15, 8, 2, 0), (51, 25, 18, 4, 0),
                            (98, 41, 38, 8, 0), (184, 67, 76, 14, 0),
                            (340, 109, 148, 26, 0), (613, 177, 279, 45, 0)]
                assert stats == expected[d-2]
        prev_n = En


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--length", type=int, default=7)
    check(parser.parse_args().length)
