"""Five-letter mixed reductions and a finite angular test.

This is a rational calculation on the possible dual slots. No loop amplitudes.
"""
import argparse
import sys

sys.dont_write_bytecode = True
from check_fifth_suffix import I, Suffix, kernel, letters, s


def stack(*blocks):
    return s.SparseMatrix.vstack(*(s.SparseMatrix(M) for M in blocks))


def span(rows):
    m, idx = rows.to_DM().to_field().rref(method="GJ")
    return s.SparseMatrix(m.to_Matrix()[:len(idx), :])


def fifth():
    module = Suffix(5, 5, 4)
    basis = module.solution(5)
    _, (p, _) = module.data()
    plus, minus, outer = p[3, :]*basis, p[1, :]*basis, p[4, :]*basis
    zero = s.zeros(1, 5)
    diff = (plus-minus)/4
    expected = [
        (plus/2, (plus+minus)/4, plus/2),
        (zero, zero, diff),
        (8*outer-2*plus, diff, diff),
        (zero, zero, zero)]
    for j in range(4):
        for (i, k), wanted in zip(("rr", "ry", "yr"), expected[j]):
            word = "l"*j+i+"l"*(3-j)+k
            assert module.read(word[::-1])*basis == wanted
    print("All twelve mixed rows verified")


def angular(order):
    # x,y,z mean lambda. h,l,j mean radial r_x,r_y,r_z respectively.
    letters["h"] = I[3, :]+I[1, :]+I[2, :]
    letters["j"] = I[5, :]+I[0, :]+I[1, :]
    # Matrices use the reversed order, so prefix a missing lambda-block
    # on the right in the second family.
    module = Suffix(order, order, order)
    basic = [s.eye(1) for _ in range(3)]
    cuts = [s.eye(1) for _ in range(3)]
    for d in range(1, order+1):
        module.build(d)
        for i, (alpha, beta, c) in enumerate([
                ("ljx", "yzh", "x"), ("hjy", "xzl", "y"), ("hlz", "xyj", "z")]):
            basic[i] = span(stack(*(basic[i]*module.left(d, x) for x in alpha)))
            cuts[i] = span(stack(*(cuts[i]*module.left(d, x) for x in beta),
                                 module.read(c*d)))
        raw = kernel(stack(*basic)).cols
        both = kernel(stack(*basic, *cuts)).cols
        print("length, possible, missing before/after cuts", d, module.dim[d], raw, both,
              flush=True)
        if d <= 8:
            assert module.dim[d] == (3, 6, 12, 24, 46, 88, 167, 315)[d-1]
            assert raw == (0, 0, 0, 0, 1, 2, 15, 42)[d-1]
            assert both == 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--length", type=int, default=6)
    args = parser.parse_args()
    fifth()
    angular(args.length)
