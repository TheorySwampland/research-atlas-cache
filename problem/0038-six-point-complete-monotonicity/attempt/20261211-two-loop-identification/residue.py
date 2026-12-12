"""Exact contractions of the six-point MHV amplitude, no floating arithmetic.

Use Python >= 3.10. The three input files and their provenance are in residue.md.
Only the displayed polynomial and linear data are read. No author code is run.
"""

import argparse
import hashlib
import itertools
import json
import math
import re
import zipfile
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4] if len(HERE.parents) > 4 else HERE
INPUT = ROOT / "Topic/planar-n4-amplitude/research/six-point-complete-monotonicity/work"
STEIN = "hexagon_coproducts_5loops.m"
COSMIC = "SixGluonAmpsAndCops.m"
EIGHT = "MHV8quintuples.txt"
SHA = {
    STEIN: "337fa11cb69400d82eafcd3318086198e6da4b151fdfcf7eb90e6aa6e1454b72",
    COSMIC: "40f690428de310fd261c83d0ea740cde99c6c45d4845c17c1a9ac06991505adc",
    EIGHT: "2155426dd360d9829236489b519692a8995120f3fd11408c9ac584809559e5e6",
}


def read(name, folder):
    raw = folder / name
    if raw.exists():
        data = raw.read_bytes()
    elif name == STEIN:
        candidates = (HERE / "work" / name, HERE / name, INPUT / "three-loop" / name)
        path = next((p for p in candidates if p.is_file()), None)
        if path is None:
            raise FileNotFoundError(f"Place the original {name} in {HERE / 'work'}")
        data = path.read_bytes()
    else:
        with zipfile.ZipFile(raw.with_suffix(".zip")) as archive:
            data = archive.read(name)
    if hashlib.sha256(data).hexdigest() != SHA[name]:
        raise ValueError(f"Source hash mismatch for {name}")
    return data.decode("latin1").replace("\\\r\n", "").replace("\\\n", "")


def nonzero(d):
    return {k: v for k, v in d.items() if v}


# Parse the tiny exact arithmetic subset in the source .m files.
# A monomial represents (numerator/denominator) * g[row] * basis[column].
# Column < 0 encodes YO. A zero index denotes an absent factor.
TOKEN = re.compile(r"g\[(\d+)\]|(G|YE|YO)\[(\d+),\s*(\d+)\]|(\d+)|\S")


def parse(text, weight):
    tokens = TOKEN.finditer(text)
    token = next(tokens, None)

    def take():
        nonlocal token
        t = token
        token = next(tokens, None)
        return t

    def factor():
        t = take()
        if t[1]:
            return [(1, 1, int(t[1]), 0)]
        if t[2]:
            assert int(t[3]) == weight
            return [(1, 1, 0, int(t[4]) * (-1 if t[2] == "YO" else 1))]
        if t[5]:
            return [(int(t[5]), 1, 0, 0)]
        if t[0] == "(":
            out = summation()
            assert take()[0] == ")"
            return out
        raise ValueError(text[t.start():t.start() + 75])

    def summation():
        out = []
        while True:
            sign = 1
            if token[0] in ("+", "-"):
                if take()[0] == "-":
                    sign = -1
            terms = factor()
            while token and token[0] in ("*", "/"):
                op = take()[0]
                rhs = factor()
                if op == "/":
                    (d, unit, row, col), = rhs
                    assert d and (unit, row, col) == (1, 0, 0)
                    terms = [(a, b*d, r, c) for a, b, r, c in terms]
                else:
                    prod = []
                    for a, b, r, c in terms:
                        for h, k, t, j in rhs:
                            assert not (r and t) and not (c and j)
                            prod.append((a*h, b*k, r or t, c or j))
                    terms = prod
            if sign == -1:
                terms = [(-a, b, r, c) for a, b, r, c in terms]
            out.extend(terms)
            if token is None or token[0] not in ("+", "-"):
                return out

    result = summation()
    assert token is None
    return result


class Tables:
    def __init__(self, text):
        self.text = text
        tags = list(re.finditer(r"(?m)^(\w+(?:\[[^]\r\n]+\])?)\s*=\s*", text))
        self.pos = {}
        for i, m in enumerate(tags):
            name = m[1].replace(" ", "")
            end = tags[i+1].start() if i+1 < len(tags) else len(text)
            assert name not in self.pos
            self.pos[name] = m.end(), end

    def __getitem__(self, name):
        start, end = self.pos[name]
        return self.text[start:end].split("(*", 1)[0].strip()

    def row(self, name, weight):
        result = defaultdict(Q)
        for n, d, r, c in parse(self[name], weight):
            assert not r and (c or not n)
            if n:
                result[c] += Q(n, d)
        return nonzero(result)


def direction(axis, old=False):
    # T_axis = -log(axis), branch delta -> +1 at the origin.
    if old:
        return {axis: -1, "y" + axis: -1}
    return {**{letter: -1 if a == axis else 1 for a, letter in zip("uvw", "abc")},
            "m" + axis: 1, "y" + axis: -1}


def linear(expr, word):
    """Strict linear parser for the Maple expressions in the eight-loop file."""
    if expr == "0":
        return
    if expr[0] not in "+-":
        expr = "+" + expr
    pos = 0
    for t in word.finditer(expr):
        if t.start() != pos:
            raise ValueError(expr[pos:pos+100])
        yield t[3], Q((t[1] if t[1] == "-" else "") + (t[2] or "1"))
        pos = t.end()
    if pos != len(expr):
        raise ValueError(expr[pos:pos+100])


def quintuple(text):
    text = "".join(re.sub(r"#[^\n]*", "", text).split()).replace("\\", "")
    relation = re.compile(r"([+-])(?:(\d+(?:/\d+)?)\*)?E\(([abcuvwm,y]+)\)")
    value = re.compile(r"([+-])(?:(\d+(?:/\d+)?)\*)?(Y[EO]\(11,\d+\))")

    def content(tag):
        start = text.index(tag + ":=") + len(tag) + 2
        assert text[start] in "[{"
        return text[start+1:text.index("]:" if text[start] == "[" else "}:", start)]

    def reduce_tail(row, blocks, count):
        table = {}
        for block in blocks:
            for assignment in re.split(r",(?=E\()", content(block)):
                lhs, rhs = assignment.split("=")
                assert lhs.startswith("E(") and lhs.endswith(")")
                lhs = lhs[2:-1]
                assert lhs not in table
                table[lhs] = rhs
        assert len(table) == count
        out = defaultdict(Q)
        for suffix, coeff in row.items():
            for letter, scale in direction("w").items():
                tail = letter + ("," + suffix if suffix else "")
                if tail in table:
                    for symbol, rational in linear(table[tail], relation):
                        assert symbol not in table
                        out[symbol] += scale * coeff * rational
                else:
                    out[tail] += scale * coeff
        return nonzero(out)

    row = {"": Q(1)}
    for blocks, count in [
        (["singlerels3"], 3), (["doublerelseven15", "doublerelsodd18"], 33),
        (["triplerelseven68", "triplerelsodd59"], 127),
        (["quadrelseven195", "quadrelsodd197"], 392), (["quint8rels1110"], 1110)
    ]:
        row = reduce_tail(row, blocks, count)
    keys = re.findall(r"E\(([abcuvwm,y]+)\)", content("MHV8quintuples_list"))
    values = re.split(r"(?<=\)),", content("MHV8quintuples_values"))
    assert len(set(keys)) == len(values) == len(keys) == 384 and row.keys() <= set(keys)
    result = defaultdict(Q)
    for key, expr in zip(keys, values):
        if key in row:
            for symbol, coeff in linear(expr, value):
                j = int(symbol[6:-1]) * (-1 if symbol[1] == "O" else 1)
                result[j] += coeff * row[key]
    return nonzero(result)


def amplitude(tables, loop, old, aux):
    """Return coefficients in a=2g^2 including (-1)^L, after max(2L-11,0) w steps."""
    if old or loop <= 5:
        row = tables.row(f"euvw[{loop}]" if old else f"e{loop}uvw", 2*loop)
    elif loop == 8:
        row = quintuple(aux)
    else:
        row = defaultdict(Q)
        for letters in itertools.product(direction("w"), repeat=2*loop-11):
            code = f"e{loop}uvw[" + ",".join(letters) + "]"
            scale = math.prod(direction("w")[c] for c in letters)
            for j, c in tables.row(code, 11).items():
                row[j] += scale*c
    return {j: Q(-1, 2)**loop * x for j, x in nonzero(row).items()}


def advance(tables, jobs, weight, old):
    """All row-vector products at one weight, using common denominators."""
    scaled = {}
    for key, (axis, row) in jobs.items():
        den = math.lcm(*(x.denominator for x in row.values()))
        vec = {j: x.numerator*(den//x.denominator) for j, x in row.items()}
        scaled[key] = (direction(axis, old), den, vec)
    labels = set().union(*(d.keys() for d, _, _ in scaled.values()))
    output = {k: defaultdict(Q) for k in scaled}
    for label in sorted(labels):
        for sign in ([1] if old or weight < 3 else [1, -1]):
            if old:
                name = f"MG{label}[{weight}]"
            else:
                name = f"MY{'E' if sign == 1 else 'O'}{weight}[{label}]"
            entries = parse(tables[name], weight-1)
            den = math.lcm(*set(d for n, d, r, c in entries))
            mat = defaultdict(list)
            for n, d, r, c in entries:
                if not n:
                    continue
                assert r
                if not c:
                    assert not old and weight == 1
                    c = 1
                mat[r*sign].append((c, n*(den//d)))
            del entries
            for key, (directions, scale, row) in scaled.items():
                if label not in directions:
                    continue
                values = defaultdict(int)
                for i, x in row.items():
                    for j, n in mat.get(i, ()):
                        values[j] += x*n
                for j, n in values.items():
                    if n:
                        output[key][j] += Q(n*directions[label], den*scale)
            del mat
    return {k: nonzero(row) for k, row in output.items()}


def needed(loop):
    d = 2*loop
    for n in range(d-3, d+1):
        for p in range(n, 0, -1):
            for q in range(min(p, n-p), -1, -1):
                r = n-p-q
                if 0 <= r <= q and d-n <= 3-bool(q):
                    yield "w"*p + "v"*q + "u"*r


def contract(tables, loops, old, aux=None):
    active = defaultdict(dict)
    todo = set()
    wanted = set()
    for loop in loops:
        power = 0 if old else max(0, 2*loop-11)
        active[2*loop-power][loop, "w"*power] = amplitude(tables, loop, old, aux)
        for seq in needed(loop):
            assert seq.startswith("w"*power)
            wanted.add((loop, seq))
            todo.update((loop, seq[:k]) for k in range(power+1, len(seq)+1))
    results = {}
    for w in range(max(active), 0, -1):
        jobs = {(loop, seq): (seq[-1], active[w][loop, seq[:-1]])
                for loop, seq in todo if 2*loop-len(seq) == w-1}
        layer = advance(tables, jobs, w, old)
        active[w-1].update(layer)
        for (loop, seq), row in layer.items():
            if (loop, seq) in wanted:
                indices = tuple(seq.count(letter) for letter in "wvu")
                factor = math.prod(math.factorial(i) for i in indices)
                results[(loop, *indices)] = {j: val/factor for j, val in row.items()}
    assert len(results) == len(wanted)
    return dict(sorted(results.items()))


def predicted(key, old):
    """Right sides of (R0) through (R3) in residue.md, still in the author bases."""
    loop, p, q, r = key
    remaining = 2*loop-p-q-r
    assert p >= q >= r >= 0
    m, n, h = (p//2, q//2, r//2)
    B = Q(1, 4**(m+n+h)*math.factorial(m)*math.factorial(n)*math.factorial(h))
    if remaining == 0:
        return {} if (p % 2 or q % 2 or r % 2) else {1: B}
    if remaining == 1:
        odd_axis = [axis for axis, k in enumerate((r, q, p), start=1) if k % 2]
        if len(odd_axis) > 1:
            return {}
        if old:
            return {odd_axis[0]: B/2}
        return {j: -B/4 for j in (1, 2, 3) if j != odd_axis[0]}
    if remaining == 2:
        if (p % 2 or q % 2 or r % 2):
            (i,) = [j for j, t in enumerate((r, q, p), start=1) if t % 2 == 0]
            if old:
                return {j: -B/4 for j in (2*i-1, 2, 4, 6)}
            # YE[2, 3/2/1] correspond to (log a/b/c)^2, respectively.
            return {j: -B/8 for j in (1, 2, 3, 4, 5, 6) if j != 4-i}
        if old:
            return {2: -(r+1)*B/2, 4: -(q+1)*B/2, 6: -(p+1)*B/2}
        return {5: -(r+1)*B/4, 4: -(q+1)*B/4, 6: -(p+1)*B/4}
    assert remaining == 3 and q == 0
    if old:
        return {9: B/4, 12: (loop-1)*B/2, 13: B/4}
    return {4: B/8, 5: B/8, 1: (loop-1)*B/4, -1: B/8}


def check(rows, loops, old):
    keys = {(loop, seq.count("w"), seq.count("v"), seq.count("u"))
            for loop in loops for seq in needed(loop)}
    assert keys == rows.keys()
    stats = {}
    payload = []
    for key in sorted(keys):
        row = rows[key]
        assert row == predicted(key, old), (key, row, predicted(key, old))
        loop, p, q, r = key
        stats.setdefault(loop, [0]*4)[2*loop-p-q-r] += 1
        payload.append([key, [[i, str(c)] for i, c in sorted(row.items())]])
    raw = json.dumps(payload, separators=(",", ":")).encode()
    return {"count": len(keys), "by_loop_and_remaining_weight": stats,
            "rows_sha256": hashlib.sha256(raw).hexdigest()}


def main():
    if not __debug__:
        raise RuntimeError("Do not disable assertions")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=HERE/"work")
    parser.add_argument("--steinmann-only", action="store_true")
    args = parser.parse_args()
    loops = range(2, 6)
    old = Tables(read(STEIN, args.source))
    result = {"Steinmann": check(contract(old, loops, True), loops, True)}
    if not args.steinmann_only:
        loops = range(2, 9)
        cosmic = Tables(read(COSMIC, args.source))
        aux = read(EIGHT, args.source)
        rows = contract(cosmic, loops, False, aux)
        result["Cosmic"] = check(rows, loops, False)
    result["input_sha256"] = {STEIN: SHA[STEIN]} if args.steinmann_only else SHA
    result["check"] = "Every requested exact rational row equals (R0)-(R3)."
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
