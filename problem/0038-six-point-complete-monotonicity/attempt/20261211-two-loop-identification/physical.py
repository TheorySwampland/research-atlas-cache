"""Match the local noncosmic tables, including all corner periods, to 1609.00669."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import ast
import hashlib
import json
import re

from residue import INPUT, STEIN, Tables, read, parse, amplitude

INPUT_DIGEST = {
    4: 'd054eb66b78ecda28f3e07198a7c560bcd8cfdc38b15761507684a45482553ff',
    5: '3883fe07604861a6cdff323fae09b29cc0dcaf6476d4686c5260dc6c9397162c',
}


def nonzero(d):
    return {i: x for i, x in d.items() if x}


def mul(u, v):
    w = defaultdict(Q)
    for i, x in u.items():
        for j, y in v.items():
            w[tuple(sorted(i+j))] += x*y
    return nonzero(w)


def addto(u, v, a=1):
    for i, x in v.items():
        u[i] = u.get(i, 0) + a*x


@lru_cache(None)
def polynomial(s):
    """Only integer literals and polynomials in the enumerated indeterminates."""
    s = ''.join(s.split()).replace('^', '**')
    s = re.sub(r'g\[(\d+)\]', r'g\1', s)
    s = re.sub(r'Z\[(\d+)(?:,(\d+))?\]', r'z\1\2', s)

    def convert(node):
        if isinstance(node, ast.Constant):
            assert type(node.value) is int
            return {(): Q(node.value)} if node.value else {}
        if isinstance(node, ast.Name):
            assert re.fullmatch(r'g[1-9][0-9]*|z(?:[2357]|53|73)', node.id)
            return {(node.id,): Q(1)}
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return {i: -x for i, x in convert(node.operand).items()}
        assert isinstance(node, ast.BinOp)
        v, w = convert(node.left), convert(node.right)
        if isinstance(node.op, (ast.Add, ast.Sub)):
            addto(v, w, 1 if isinstance(node.op, ast.Add) else -1)
            return nonzero(v)
        if isinstance(node.op, ast.Mult):
            return mul(v, w)
        assert set(w) == {()} and w[()] > 0 and w[()].denominator == 1
        if isinstance(node.op, ast.Div):
            return {i: x/w[()] for i, x in v.items()}
        assert isinstance(node.op, ast.Pow) and w[()] <= 5
        a = {(): Q(1)}
        for _ in range(int(w[()])):
            a = mul(a, v)
        return a
    return convert(ast.parse(s, mode='eval').body)


def local(loop):
    data = (INPUT/{4: 'four-loop-scan', 5: 'five-loop-scan'}[loop]/'system-exact.json').read_bytes()
    assert hashlib.sha256(data).hexdigest() == INPUT_DIGEST[loop]
    return json.loads(data)


def match(loop):
    system = local(loop)
    off, dim = system['offset'], system['dimension']
    assert off == [sum(dim[:k]) for k in range(2*loop+1)]
    assert sum(dim) == len(system['boundary'])
    m = Tables(read(STEIN, INPUT))
    count = 0
    assert set(system['matrix']) == {p+x for x in 'uvw' for p in ('', '1-', 'y')}
    for letter, edges in system['matrix'].items():
        tag = 'MG'+letter.replace('1-', 'om')
        coeff = defaultdict(Q)
        for k in range(1, 2*loop+1):
            for n, d, i, j in parse(m[f'{tag}[{k}]'], k-1):
                if not n:
                    continue
                assert 1 <= i <= dim[k] and 1 <= j <= dim[k-1]
                coeff[off[k]+i-1, off[k-1]+j-1] += Q(n, d)
        z = {(i, j): Q(x) for i, j, x in edges}
        assert len(z) == len(edges) and z == nonzero(coeff)
        count += len(z)

    for k, n in enumerate(dim):
        total = {}
        for i in range(1, n+1):
            row = system['boundary'][off[k]+i-1]
            assert row['weight'] == k and row['index'] == i
            addto(total, mul({(f'g{i}',): Q(1)}, polynomial(row['exact'])))
        assert nonzero(total) == polynomial(m[f'G111[{k}]'])
    for k in range(1, loop+1):
        z = {i-off[2*k]+1: Q(x)*(-1)**k for i, x in system['amplitude'][str(k)]}
        assert z == amplitude(m, k, True, None)
    print('matched', loop, 'entries', count, 'corner states', sum(dim), 'MHV rows', loop)
    return system


def boundary(system, loop):
    out = {}
    for i, a in system['amplitude'][str(loop)]:
        addto(out, polynomial(system['boundary'][i]['exact']), Q(a)*(-1)**loop)
    return nonzero(out)


if __name__ == '__main__':
    for n in (4, 5):
        sys = match(n)
        print('signed value at 111', boundary(sys, n))
