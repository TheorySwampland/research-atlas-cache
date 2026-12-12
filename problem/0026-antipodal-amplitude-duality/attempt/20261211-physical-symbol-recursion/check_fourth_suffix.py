"""Exact rational suffix and boundary tests for fourth_suffix.md.

Usage: uv run --with sympy python check_fourth_suffix.py [FFmultifinalentry.txt]
The optional file is the published Maple relation list, checked by SHA-256.
No spectrum, loop-level symbol input or network access is used here.
"""

from functools import lru_cache
from itertools import permutations, product
from math import prod
from pathlib import Path
import ast
import hashlib
import re
import sys

import sympy as s

I = s.eye(6)
alphabet = "xyzXYZ"
e = [I[:, j] for j in range(6)]
K = I[:, [1, 3, 5]]
T = I[:, [0, 2, 4]]
a = [e[i+3] - e[i] for i in range(3)]
d2 = [2*e[i] - sum(e[:3], s.zeros(6, 1)) for i in range(3)]
dual = s.Matrix.hstack(*a, *[d/2 for d in d2]).inv()
P = s.Matrix([
    [0, 1, 1, 1, 0, 0],
    [1, 0, 1, 0, 1, 0],
    [1, 1, 0, 0, 0, 1],
    [0, -1, -1, 0, -1, -1],
    [-1, 0, -1, -1, 0, -1],
    [-1, -1, 0, -1, -1, 0],
])
eta = P[1, :]
piv = ("yxxx", "yyxx", "yyyy", "yYyy", "XXxx", "ZZzz")


def kron(*args):
    z = s.ones(1)
    for m in args:
        a, b = z.shape
        x, y = m.shape
        vals = list(m.todok().items())
        z = s.SparseMatrix(a*x, b*y, {(i*x+j, k*y+l): v*w
                                        for (i, k), v in z.todok().items()
                                        for (j, l), w in vals})
    return z


def kernel(M):
    v = s.SparseMatrix(M).nullspace()
    return s.SparseMatrix(s.Matrix.hstack(*v)) if v else s.zeros(M.cols, 0)


def rowspace(M):
    R, indices = M.rref()
    return R[:len(indices), :]


def index(word):
    k = 0
    for x in word:
        k = 6*k + alphabet.index(x)
    return k


def wedge():
    u, v = s.symbols("u v")
    lines = (u, v, 1-u-v, 1-u, 1-v, u+v)
    W = s.zeros(15, 36)
    for i, j in permutations(range(6), 2):
        jac = lines[i].diff(u)*lines[j].diff(v) - lines[j].diff(u)*lines[i].diff(v)
        poly = jac*prod(lines[m] for m in range(6) if m not in (i, j))
        for (k, l), coeff in s.Poly(poly, u, v).terms():
            W[k*(11-k)//2 + l, 6*i+j] = coeff
    return s.SparseMatrix(W*kron(P, P))


def bases():
    W = wedge()
    pairs = s.SparseMatrix.hstack(
        *(kron(a[i], e[i]) for i in range(3)), *(kron(d, d) for d in d2))
    assert (W*pairs).is_zero_matrix
    three = kron(I, pairs)
    three = three*kernel(kron(W, I)*three)
    assert three.cols == 15
    # Compress the last three factors in their independent basis.
    base = kron(I, three)
    closure = kron(W, s.eye(36))*base
    full = kernel(closure)
    assert full.cols == 39
    left = kron(K, s.eye(15))
    left = left*kernel(closure*left)
    assert left.cols == 9
    read = kron(eta, eta, eta)*three
    left = left*kernel(kron(I, read)*left)
    assert left.cols == 6
    left = left*((base*left)[list(map(index, piv)), :]).inv()
    B = base*left
    assert B[list(map(index, piv)), :] == I
    assert B[[index("yzzz"), index("yyzz")], :] == I[:2, :]
    assert (kron(I, eta, eta, eta)*B).is_zero_matrix
    # Compatibility with one more retained letter. The same readout on
    # the last four letters must vanish when the first letter is in K.
    free = full*kernel(kron(eta, read)*full)
    assert free.cols == 38
    seed = kron(T, left).row_join(kron(K, free))
    lift = kernel(kron(W, s.eye(15))*seed)
    assert lift.shape == (132, 38)
    trace = lift[:18, :]
    assert rowspace(kernel(trace.T).T) == s.eye(18)[[12, 13, 16, 17], :]
    print("suffix3=15, suffix4=39, ker(Phi)=9, first power=6, one more letter=38 -> 14")
    crossing(three, seed, lift)
    return three, B


def sparse_words(B, length):
    table = {}
    for (row, col), val in B.todok().items():
        word = tuple(row // 6**j % 6 for j in reversed(range(length)))
        table.setdefault(word, [0]*B.cols)[col] = val
    return table


def constraints(B, length, rules, final=False):
    """Read rows in the a,b,c,d,e,f basis, preserving every other slot."""
    W = sparse_words(B, length)
    out = []
    for rule in rules:
        n = len(next(iter(rule)))
        letters = [([ord(x)-97 for x in word], s.Rational(c)) for word, c in rule.items()]
        positions = [length-n] if final else range(length-n+1)
        for p in positions:
            rows = {}
            for addr, vals in W.items():
                z = sum(c*prod(dual[i, j] for i, j in zip(seq, addr[p:p+n]))
                        for seq, c in letters)
                if not z:
                    continue
                key = addr[:p]+addr[p+n:]
                row = rows.setdefault(key, [0]*B.cols)
                for j, v in enumerate(vals):
                    row[j] += z*v
            out.extend(rows.values())
    return s.Matrix(out) if out else s.zeros(0, B.cols)


def lambda_swaps(B, length, size):
    rows = []
    for i, j in permutations("xyz", 2):
        for word in product((i, j), repeat=size):
            for pre in product(alphabet, repeat=length-size):
                rows.append(B[index(pre+word), :]-B[index(pre+tuple(sorted(word))), :])
    return s.Matrix.vstack(*rows)


def empirical(filename):
    """Only verified ancillary bytes are parsed, without evaluating input."""
    raw = Path(filename).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == "563c4365c29f325629e869d84af6b686db9c8d6d90bc860e3b097e943e975cd1"

    def parse(node):
        if isinstance(node, ast.Name):
            assert re.fullmatch(r"E[a-f]+", node.id)
            return s.Symbol(node.id)
        if isinstance(node, ast.Constant):
            assert isinstance(node.value, int)
            return s.Integer(node.value)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            return (-1 if isinstance(node.op, ast.USub) else 1)*parse(node.operand)
        assert isinstance(node, ast.BinOp)
        op = {ast.Add: lambda a, b: a+b, ast.Sub: lambda a, b: a-b,
              ast.Mult: lambda a, b: a*b, ast.Div: lambda a, b: a/b}
        return op[type(node.op)](parse(node.left), parse(node.right))

    found = {}
    text = re.sub(r"#[^\n]*", "", raw.decode())
    for name, chunk in re.findall(r"(\w+rels\d+)\s*:=\s*\[(.*?)\]\s*:", text, re.S):
        count = int(re.search(r"(\d+)$", name)[1])
        if count not in (3, 12, 24, 48):
            continue
        chunk = re.sub(r"\s+", "", chunk).replace(chr(92), "")
        chunk = re.sub(r"E\(([a-f,]+)\)", lambda m: "E"+m[1].replace(",", ""), chunk)
        rules = []
        for eq in chunk.split(","):
            l, r = eq.split("=")
            expr = parse(ast.parse(l+"-("+r+")", mode="eval").body).expand()
            rules.append({str(k)[1:]: v for k, v in expr.as_coefficients_dict().items()})
        assert len(rules) == count
        found[len(next(iter(rules[0])))] = rules
    assert {k: len(v) for k, v in found.items()} == {1: 3, 2: 12, 3: 24, 4: 48}
    return found


def taylor(B, order=3):
    R = I[0, :]+I[1, :]+I[3, :]+I[4, :]
    S = I[2, :]+I[1, :]+I[4, :]+I[5, :]
    slots = (eta, I[1, :], R, S)
    W = sparse_words(B, 4)

    @lru_cache(None)
    def read(seq):
        row = s.zeros(1, B.cols)
        for addr, vals in W.items():
            z = prod(slots[i][j] for i, j in zip(seq, addr))
            if z:
                row += z*s.Matrix([vals])
        return row

    rows = {}

    def visit(seq, size, power, value):
        if len(seq) == 4:
            rows.setdefault((size, power), s.zeros(1, B.cols))
            rows[size, power] += value*read(seq)
            return
        if size:
            visit(seq+(0,), size, power, value/size)
        for j in range(1, order+1-size):
            step = value/(size+j)
            visit(seq+(1,), size+j, power, -2*step)
            visit(seq+(2,), size+j, power+j, (-1)**j*step)
            visit(seq+(3,), size+j, power-j, (-1)**j*step)

    visit((), 0, 0, s.S.One)
    return rows


def crossing(three, seed, lift):
    """Apply ES and the internal sum rule also across the new first letter."""
    J = [dual[j, :] for j in range(6)]
    total = sum(J[:3], s.zeros(1, 6))
    stein = s.Matrix.vstack(*(kron(J[i+3], J[j+3]) for i, j in permutations(range(3), 2)))
    triple = s.Matrix.vstack(*(kron(J[i], total, J[j]) for i, j in permutations(range(3), 2)))
    # The final pair satisfies ES by construction. The other three positions
    # act on two explicit letters and one compressed three-letter block.
    V = seed*lift
    es = s.Matrix.vstack(
        kron(stein, s.eye(15))*V,
        kron(I, kron(stein, s.eye(36))*kron(I, three))*V,
        kron(s.eye(36), kron(stein, I)*three)*V)
    tri = s.Matrix.vstack(
        (kron(triple, s.eye(36))*kron(s.eye(36), three))*V,
        kron(I, kron(triple, I)*kron(I, three))*V,
        kron(s.eye(36), triple*three)*V)
    blind = s.Matrix([0, 1, 1, 0, 1, 1])
    visible = lift[:18, :]
    test = kron(s.eye(3), kernel(blind.T).T)*visible
    for cond, rank, projected, pure in [
            (es, 16, 7, s.Matrix([[1, 0, 0], [0, 1, 0]])),
            (es.col_join(tri), 19, 6, s.Matrix([[1, 1, 0]]))]:
        assert cond.rank() == rank
        all_visible = visible*kernel(cond)
        assert all_visible.rank() == projected
        abc = all_visible[[0, 1, 2, 6, 7, 8, 12, 13, 14], :]
        test_rows = s.eye(9)[[6, 7], :]
        if rank == 19:
            test_rows = test_rows.col_join(s.Matrix([[2, -1, 0, -2, 1, 0, 0, 0, 0]]))
        assert rowspace(kernel(abc.T).T) == rowspace(test_rows)
        image = visible*kernel(cond.col_join(test))
        assert image.rank() == pure.rows
        assert rowspace(image[[2, 8, 14], :].T) == pure
    print("crossing ES and triple: C(a)=C(b)=X(2a-b)=0")


def check():
    three, B = bases()
    same = [{i+j: 1} for i, j in zip("abcdef", "defabc")]
    es = [{i+j: 1} for i, j in permutations("def", 2)]
    trip = [{i+t+j: 1 for t in "abc"} for i, j in permutations("abc", 2)]
    third = [{"cdd": 1, "cee": 1}, {"bff": 1, "bdd": 1}, {"aee": 1, "aff": 1}]
    fourth = [{"fdbd": 1}, {"dece": 1}, {"efaf": 1}]
    assert constraints(B, 4, same+trip).is_zero_matrix
    E = constraints(B, 4, es)
    H = constraints(B, 4, third, final=True)
    H3 = constraints(three, 3, third, final=True)
    assert H3.rank() == 3 and rowspace(H3) == rowspace(lambda_swaps(three, 3, 3))
    assert rowspace(H) == I[:2, :] == rowspace(lambda_swaps(B, 4, 4))
    L = s.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 1],
                  [2, 1, -1], [-3, 1, 0], [-3, 1, 0]])
    assert E.rank() == 3 and (E*L).is_zero_matrix
    special = s.Matrix([0, 0, 1, -1, 0, 0])
    allrows = E.col_join(H)
    alt = H.col_join(constraints(B, 4, fourth, final=True))
    for Q in (allrows, alt):
        assert Q.rank() == 5 and (Q*special).is_zero_matrix
    assert B*special == kron(e[1], e[1]-e[4], e[1]-e[4], e[1])
    blind = s.Matrix([0, 1, 1, 0, 1, 1])
    h = e[3]+e[5]-e[1]
    assert B*blind == kron(h, h, d2[1], d2[1])
    print("extra rank: equal-index pairs and internal triples 0, ES 3, third 2, both 5")
    if len(sys.argv) > 1:
        rels = empirical(sys.argv[1])
        assert rowspace(constraints(three, 3, rels[3], True)) == rowspace(H3)
        for n, target in [(1, 0), (2, 0), (3, 2), (4, 5)]:
            M = constraints(B, 4, rels[n], True)
            assert M.rank() == target and (M*special).is_zero_matrix
        print("published relation counts 3,12,24,48 have ranks 0,0,2,5")

    rows = taylor(B)
    second = s.Matrix.vstack(*(rows[2, i] for i in range(-2, 3)))
    expected = s.Matrix([[-5, -1, 0, -4, 0, 1], [32, 0, 0, -16, 0, 0],
                         [144, 16, 0, -24, 0, 0], [32, 0, 0, -16, 0, 0],
                         [-5, -1, 0, -4, 1, 0]])
    assert second*8 == expected and second.rank() == 4
    assert (second[[4, 3, 2], :]*L) == s.Matrix([[-4, -1, 1], [0, -4, 4], [24, -2, 6]])/2
    assert second*blind == s.Matrix([0, 0, 2, 0, 0])
    assert kernel(E.col_join(second[[4, 3], :])) == blind
    assert (second[2, :] + 6*second[4, :] - 2*second[3, :] - 2*I[2, :])*L == s.zeros(1, 3)
    # The one-loop tensor restricted to the two soft directions
    # followed by y has an upper-triangular generating polynomial.
    beta = 2*I[0, :] - eta
    frame = sum((kron(a[j], e[j]) for j in range(3)), s.zeros(36, 1))
    cuts = [eta, beta, I[1, :]]
    blocks = s.Matrix(3, 3, lambda i, j: (kron(cuts[i], cuts[j])*frame)[0])
    assert blocks == s.Matrix([[-2, 0, 1], [0, -2, -1], [0, 0, -1]])
    reduced = L*s.Matrix([[1, 0], [2, 0], [0, 1]])
    assert second[[4, 3, 2], :]*reduced == s.Matrix([[-6, 1], [-8, 4], [20, 6]])/2
    thirdpower = s.Matrix.vstack(*(rows[3, i] for i in range(-3, 4)))
    assert second.col_join(thirdpower).rank() == 6
    print("Taylor ranks through second, third:", second.rank(), second.col_join(thirdpower).rank())

    Ew = s.Matrix([[1, 0, 1, 0, 1, 0], [0, 1, 1, 1, 0, 0], [0, 0, 2, 0, 0, 0]])
    for Swap, i in [([0, 1, 2, 3, 4, 5], 4), ([2, 1, 0, 5, 4, 3], 5)]:
        U = Ew[:, Swap]
        result = kron(U, U, U, U)*B
        test = s.Matrix([[2, 0, 0, 1, 0, 0], [0, 2, 0, 3, 0, 0], [0, 0, 2, 7, 0, 0]])
        test[1, i] = test[2, i] = -2
        assert rowspace(result) == rowspace(test)
        assert result.col_join(E).col_join(I[:2, :]).rank() == 6
    print("exceptional endpoints have rank 3 per side")


if __name__ == "__main__":
    check()
