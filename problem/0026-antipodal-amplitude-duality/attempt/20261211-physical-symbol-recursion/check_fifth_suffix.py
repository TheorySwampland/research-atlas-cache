"""Rational certificates for fifth_suffix.md. Uses the six lines of check_fourth_suffix.

Run with uv run --with sympy python check_fifth_suffix.py [FFmultifinalentry.txt].
The optional argument is the original, SHA-256-pinned ancillary file.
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

sys.dont_write_bytecode = True
from check_fourth_suffix import I, K, T, a, d2, dual, e, eta, kron, wedge


def kernel(M):
    R, pivots = M.to_DM().to_field().rref(method="GJ")
    free = sorted(set(range(M.cols)) - set(pivots))
    col = {k: i for i, k in enumerate(free)}
    entries = {(j, i): 1 for i, j in enumerate(free)}
    for (i, j), v in R.to_Matrix().todok().items():
        if j in col:
            entries[pivots[i], col[j]] = -v
    return s.SparseMatrix(M.cols, len(free), entries)


W = wedge()
pair_basis = s.SparseMatrix.hstack(
    *(kron(a[i], e[i]) for i in range(3)), *(kron(d, d) for d in d2))
letters = dict(zip("xyzXYZ", list(I.row(i) for i in range(6))))
letters.update({
    "l": eta,
    "r": I[0, :]+I[1, :]+I[3, :]+I[4, :],
    "s": I[2, :]+I[1, :]+I[4, :]+I[5, :],
})
letters.update({i: dual[i, :] for i in range(6)})
total = sum((dual[i, :] for i in range(3)), s.zeros(1, 6))
es_rows = s.Matrix.vstack(*(
    kron(dual[i+3, :], dual[j+3, :]) for i, j in permutations(range(3), 2)))
trip_rows = s.Matrix.vstack(*(
    kron(dual[i, :], total, dual[j, :]) for i, j in permutations(range(3), 2)))


class Suffix:
    """N[j] expresses each j-slot basis vector in V times the previous basis."""

    def __init__(self, es, triple, swap, published=None):
        self.es = es
        self.triple = triple
        self.swap = swap
        self.published = published or {}
        self.N = [s.eye(1), I[:, :3], kron(I, I[:, :3].T)*pair_basis]
        self.dim = [1, 3, 6]
        self.cache = {(): s.eye(1)}
        self.bare = {}
        self.allowed = {}

    @lru_cache(None)
    def left(self, j, letter):
        return kron(letters[letter], s.eye(self.dim[j-1]))*self.N[j]

    def read(self, word):
        w = tuple(word)
        if w not in self.cache:
            self.cache[w] = self.read(w[1:])*self.left(len(w), w[0])
        return self.cache[w]

    def empirical_rows(self, rels):
        out = []
        for row in rels:
            length = len(next(iter(row)))
            val = s.zeros(1, self.dim[length])
            for word, q in row.items():
                val += q*self.read(tuple(ord(t)-97 for t in word))
            out.append(val)
        return s.Matrix.vstack(*out)

    def swap_rows(self, j):
        out = []
        for i, k in ("xy", "xz", "yz"):
            for w in product((i, k), repeat=j):
                if w != tuple(sorted(w)):
                    out.append(self.read(w)-self.read(sorted(w)))
        return s.Matrix.vstack(*out)

    def build(self, j):
        if len(self.N) > j:
            return
        self.build(j-1)
        conn = kron(I, self.N[-1])
        rows = W.col_join(es_rows) if j <= self.es else W
        equations = kron(rows, s.eye(self.dim[-2]))*conn
        if j <= self.triple:
            extra = kron(trip_rows, s.eye(self.dim[-3]))*kron(s.eye(36), self.N[-2])
            equations = equations.col_join(extra*conn)
        N = kernel(equations)
        self.N.append(N)
        self.dim.append(N.cols)
        if j <= self.swap or j in self.published:
            more = s.zeros(0, N.cols)
            if j <= self.swap:
                more = more.col_join(self.swap_rows(j))
            if j in self.published:
                more = more.col_join(self.empirical_rows(self.published[j]))
            self.N[j] = N*kernel(more)
            self.dim[j] = self.N[j].cols
            self.cache = {(): s.eye(1)}
            self.left.cache_clear()

    def solution(self, j):
        self.build(j)
        if j not in self.allowed:
            H = kernel(kron(T.T, s.eye(self.dim[j-1]))*self.N[j])
            self.bare[j] = H.cols
            eq = kron(I, self.read("l"*(j-1)))*self.N[j]
            self.allowed[j] = H*kernel(eq*H)
        return self.allowed[j]

    @lru_cache(None)
    def taylor(self, j, order):
        """Read the suffix backwards, combining equal powers at every step."""
        self.build(j)

        @lru_cache(None)
        def visit(length, power, target):
            if length == 0:
                return {0: s.eye(1)} if power == target else {}
            terms = {}
            for step in range(int(power == 0), target-power+1):
                new = power+step
                options = (("l", 0, 1),) if step == 0 else (
                    ("y", 0, -2), ("r", step, (-1)**step), ("s", -step, (-1)**step))
                for degree, tail in visit(length-1, new, target).items():
                    for letter, offset, value in options:
                        key = degree+offset
                        terms.setdefault(key, s.zeros(1, self.dim[length]))
                        terms[key] += s.Rational(value, new)*tail*self.left(length, letter)
            return terms

        return {(n, k): v for n in range(1, order+1)
                for k, v in visit(j, 0, n).items()}

    def data(self, j=5, order=3):
        self.build(j)
        rows = self.taylor(j, order)
        powers = [s.Matrix.vstack(*(rows[i, k] for k in range(-i, i+1)))
                  for i in range(2, order+1)]
        return self.read("y"*j), powers

    def project(self, j, M):
        self.build(j)
        value = s.eye(1)
        for k in range(1, j+1):
            value = kron(M, value)*self.N[k]
        return value


def rank(M):
    return M.cols-kernel(M).cols


def profile(S, j=5):
    rows = S.solution(j)
    y, powers = S.data(j)
    P, Q = [v*rows for v in powers]
    return (S.dim[j], S.bare[j], rows.cols, rank(P), rank(P.col_join(y*rows)),
            rank(P.col_join(Q)), rank(P.col_join(Q).col_join(y*rows)))


def check_five(S):
    B = S.solution(5)
    raw_c, (raw_P, raw_Q) = S.data()
    c, P, Q = raw_c*B, raw_P*B, raw_Q*B
    assert B.cols == 5 and rank(P) == 4
    assert 3*(P[1, :]+P[3, :]) == 4*P[2, :]
    R = raw_c.col_join(raw_P[[4, 3, 1, 0], :])
    assert rank(R*B) == 5
    Z = B*(R*B).inv()
    for sign in (-1, 1):
        p, q = P[2+sign, :], P[2+2*sign, :]
        assert 864*Q[3+3*sign, :] == -72*c-896*q+35*p
        assert 16*Q[3+2*sign, :] == -8*c-5*p
        assert 32*Q[3+sign, :] == -40*c+29*p-4*P[2, :]
    assert 12*Q[3, :] == -20*c+13*P[2, :]
    assert S.read("yxxyz")*B == (P[1, :]-P[3, :])/16
    K5 = S.project(5, I)*Z[:, 0]
    assert K5 == kron(e[1], e[1]-e[4], e[1], e[1]-e[4], e[1])
    full = S.project(5, I)*Z
    for j, i in [(1, 0), (4, 2)]:
        assert full[:, j] == 8*kron(e[i+3], e[i]-e[i+3], e[i+3], e[i]-e[i+3], e[i])
    assert full*s.Matrix([0, 1, 4, 4, 1]) == 2*kron(e[1], e[1]-e[4], e[4], e[1]-e[4], e[1])
    # Exceptional endpoint maps, v/u fixed and v/w fixed.
    Ew = s.Matrix([[1, 0, 1, 0, 1, 0], [0, 1, 1, 1, 0, 0], [0, 0, 2, 0, 0, 0]])
    Eu = Ew[:, [2, 1, 0, 5, 4, 3]]
    for M, indices in ((Ew, [0, 1, 2]), (Eu, [0, 3, 4])):
        test = S.project(5, M)*Z
        assert rank(test) == 3 and rank(test.col_join(s.eye(5)[indices, :])) == 3
    return R



def check_seven():
    S = Suffix(5, 5, 3)
    B = S.solution(5)
    c, (P, Q) = S.data()
    a0, b0 = S.read("yxxxx"), S.read("yyxxx")
    R = s.Matrix.vstack(c, P[[4, 3, 1, 0], :], a0, b0)
    assert rank(R*B) == B.cols == 7
    assert (S.read("yzzzz")-a0)*B == s.zeros(1, 7)
    assert (S.read("yyzzz")-b0)*B == s.zeros(1, 7)
    h = P[2, :] - 3*(P[1, :]+P[3, :])/4
    j = Q[5, :]+c/2+5*P[3, :]/16
    assert ((h-32*a0-2*b0)*B).is_zero_matrix
    assert ((j+10*a0/3+b0/2)*B).is_zero_matrix
    assert ((Q[6, :]+c/12+28*P[4, :]/27-35*P[3, :]/864+31*a0/27+b0/12)*B).is_zero_matrix
    assert rank(P.col_join(c).col_join(Q[5, :])*B) == 7
    assert rank(P.col_join(Q[[5, 6], :])*B) == 7
    assert rank(kron(I, S.swap_rows(4))*S.N[5]*B) == 2
    assert (kron(I, S.swap_rows(4))*S.N[5]*B*kernel(R[-2:, :]*B)).is_zero_matrix
    Ew = s.Matrix([[1, 0, 1, 0, 1, 0], [0, 1, 1, 1, 0, 0], [0, 0, 2, 0, 0, 0]])
    for U, side in [(Ew, 1), (Ew[:, [2, 1, 0, 5, 4, 3]], -1)]:
        M = S.project(5, U)*B
        expected = s.Matrix.vstack(c+6*a0+b0, P[2+2*side, :], P[2+side, :]-16*a0)*B
        assert rank(M) == rank(expected) == rank(M.col_join(expected)) == 3


def check_lift(S, dim, hidden, projected):
    """Sixth-letter compatibility. Coordinate order is c, P2, P1, P-1, P-2."""
    R = check_five(S)
    B = S.solution(5)
    S.build(6)
    assert S.dim[6] == dim
    constraints = kron(T.T, kernel(B.T).T).col_join(kron(K.T, S.read("l"*5)))
    H = kernel(constraints*S.N[6])
    assert H.cols == hidden
    L = s.Matrix.vstack(eta, I[0, :]-I[2, :], -I[4, :])
    J = kron(L, R)*S.N[6]*H
    assert rank(J) == projected == 12
    assert J[12, :] == J[13, :] == 4*J[11, :]
    assert J[14, :] == J[11, :]
    assert rank(J[[0, 5, 10], :]*kernel(J[[i for i in range(15) if i % 5], :])) == 3


def read_ancillary(filename):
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
        chunk = re.sub(r"\s+", "", chunk).replace(chr(92), "")
        chunk = re.sub(r"E\(([a-f,]+)\)", lambda m: "E"+m[1].replace(",", ""), chunk)
        rules = []
        for eq in chunk.split(","):
            left, right = eq.split("=")
            expression = parse(ast.parse(left+"-("+right+")", mode="eval").body).expand()
            rules.append({str(k)[1:]: v for k, v in expression.as_coefficients_dict().items()})
        assert len(rules) == count
        found[len(next(iter(rules[0])))] = rules
    assert [len(found[j]) for j in range(1, 9)] == [3, 12, 24, 48, 99, 185, 355, 651]
    return found


def check_published(path):
    empirical = read_ancillary(path)
    # Tensor support of the single-variable family on the last eight letters.
    for j, rules in empirical.items():
        for row in rules:
            for x, y, z in [("a", "e", "f"), ("c", "d", "e")]:
                assert row.get(x*(j-1)+y, 0)+row.get(x*(j-1)+z, 0) == 0
    S = Suffix(4, 0, 3)
    S.build(4)
    A = S.swap_rows(4)
    B = S.empirical_rows(empirical[4])
    assert rank(A) == rank(B) == rank(A.col_join(B)) == 2
    S = Suffix(0, 0, 0, empirical)
    assert profile(S) == (45, 7, 5, 4, 5, 5, 5)
    check_lift(S, 85, 21, 12)
    print("Ancillary relations verified including all eight binary suffixes.")


def main():
    table = [
        ((4, 0, 3), (63, 14, 11, 5, 6, 10, 11)),
        ((5, 0, 3), (60, 11, 8, 5, 6, 8, 8)),
        ((5, 5, 3), (58, 10, 7, 5, 6, 7, 7)),
        ((5, 0, 4), (51, 9, 6, 5, 6, 6, 6)),
        ((5, 5, 4), (49, 8, 5, 4, 5, 5, 5)),
    ]
    for params, expected in table:
        S = Suffix(*params)
        result = profile(S)
        assert result == expected
        print("ES, triples, swaps", params, "->", result)
    check_seven()
    check_lift(S, 108, 29, 12)
    check_lift(Suffix(6, 6, 4), 102, 23, 12)
    print("Taylor formulas, endpoints and six-slot projections verified.")
    if "--growth" in sys.argv:
        S = Suffix(7, 7, 4)
        for j in range(3, 8):
            print("length", j, "->", profile(S, j), flush=True)
    options = [path for path in sys.argv[1:] if path != "--growth"]
    if options:
        check_published(options[0])


if __name__ == "__main__":
    main()
