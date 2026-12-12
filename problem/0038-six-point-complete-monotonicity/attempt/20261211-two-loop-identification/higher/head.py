"""Contractions above weight eleven. The last coproduct letter acts first."""

from source import *
from flint import fmpz_mat, ctx
from collections import defaultdict

ctx.threads = 1


def choices(w):
    if not w:
        return "01LBG"
    if w.endswith("L"):
        return "LBG"
    return "01"


def words_at(d):
    a = [""]
    for j in range(d):
        a = [s + x for s in a for x in choices(s)]
    return a


def denominator(items):
    return math.lcm(*{int(x.denominator) for x in items})


def scale(v, h):
    d = int(v.denominator)
    assert h % d == 0
    return int(v.numerator) * (h // d)


def compact(m, den):
    if den == 1:
        return m, den
    d = den
    for x in m:
        d = math.gcd(d, int(x))
        if d == 1:
            break
    return (m if d == 1 else m / d), den // d


def matrix(rows, keys):
    m = fmpz_mat(len(rows), len(keys))
    cols = {j: h for h, j in enumerate(keys)}
    d = denominator(x for row in rows for x in row.values())
    for i, row in enumerate(rows):
        for j, x in row.items():
            if x:
                m[i, cols[j]] = scale(x, d)
    return m, d


def concat(parts):
    a = math.lcm(*(d for _, m, d in parts))
    keys = []
    w = parts[0][1].ncols()
    dst = fmpz_mat(sum(m.nrows() for _, m, d in parts), w)
    for labels, m, d in parts:
        assert w == m.ncols() and m.nrows() == len(labels)
        for i in range(len(labels)):
            for j in range(w):
                if m[i, j]:
                    dst[len(keys) + i, j] = m[i, j] * (a // d)
        keys.extend(labels)
    return keys, dst, a


def top8():
    text = "".join(re.sub(r"#[^\n]*", "", read(EIGHT, DATA)).split()).replace("\\", "")
    one = ezfile("EZMHVcoproducts111.txt")

    def content(tag):
        start = text.index(tag + ":=") + len(tag) + 2
        assert text[start] in "[{"
        return text[start + 1 : text.index("]:" if text[start] == "[" else "}:", start)]

    def rules(groups, count):
        p = {}
        for b in groups:
            for stanza in re.split(r",(?=E\()", content(b)):
                l, r = stanza.split("=")
                k = l[2:-1]
                assert l.startswith("E(") and l.endswith(")") and k not in p
                p[k] = {}
                for u, q in linear(r, rel):
                    add(p[k], {u: Q(q.numerator, q.denominator)})
        assert len(p) == count
        assert all(not row.keys() & p.keys() for row in p.values())
        return p

    rel = re.compile(r"([+-])(?:(\d+(?:/\d+)?)\*)?E\(([abcuvwm,y]+)\)")
    spec = [
        (["singlerels3"], 3),
        (["doublerelseven15", "doublerelsodd18"], 33),
        (["triplerelseven68", "triplerelsodd59"], 127),
        (["quadrelseven195", "quadrelsodd197"], 392),
        (["quint8rels1110"], 1110),
    ]
    raw = {"": {"": Q(1)}}
    values = {(8, ""): expression(geteq(one, "EZMHVg8_111"))}
    for n, (groups, count) in enumerate(spec, 1):
        rs = rules(groups, count)
        nxt = {}
        for w, col in raw.items():
            for h in choices(w):
                q = {}
                for b, x in col.items():
                    for e, r in OPS[h].items():
                        key = e + ("," + b if b else "")
                        add(q, rs.get(key, {key: 1}), x * r)
                nxt[w + h] = q
        raw = nxt
        if n == 5:
            break
        tag = ("c", "dc", "tc", "qc")[n - 1]
        assigned = {
            k: expression(x) for k, x in re.findall(rf"EZMHVg8{tag}_111\[([^]]+)\]:=([^:]+):", one)
        }
        assert len(assigned) == (6, 21, 62, 166)[n - 1]
        for w, col in raw.items():
            v = {}
            for a, x in col.items():
                add(v, assigned[a], x)
            values[8, w] = v
    keys = re.findall(r"E\(([abcuvwm,y]+)\)", content("MHV8quintuples_list"))
    expr = re.split(r"(?<=\)),", content("MHV8quintuples_values"))
    assert len(set(keys)) == len(keys) == len(expr) == 384
    v, t = matrix(raw.values(), keys)
    d = math.lcm(*set(map(int, re.findall(r"/(\d+)", ",".join(expr)))))
    w = fmpz_mat(len(expr), DIM[11])
    item = re.compile(r"([+-])(?:(\d+)(?:/(\d+))?\*)?Y([EO])\(11,(\d+)\)")
    for i, e in enumerate(expr):
        if e == "0":
            continue
        x = e if e[0] in "+-" else "+" + e
        pos = 0
        for m in item.finditer(x):
            assert m.start() == pos and d % int(m[3] or 1) == 0
            pos = m.end()
            a = int(m[2] or 1) * (d // int(m[3] or 1)) * (-1 if m[1] == "-" else 1)
            j = index(11, int(m[5]) * (1 if m[4] == "E" else -1))
            w[i, j] += a
        assert pos == len(x)
    row, den = compact(v * w, d * t)
    return ([(8, w) for w in raw], row, den), values


def old(n):
    g = tables()
    if n <= 5:
        v = {
            index(2 * n, j): Q(q.numerator, q.denominator)
            for j, q in g.row(f"e{n}uvw", 2 * n).items()
        }
        return [(n, "")], *matrix([v], range(DIM[2 * n]))
    length = 2 * n - 11
    vals = {(n, ""): expression(g[f"e{n}111"])}
    raw = {"": {"": Q(1)}}
    for a in range(1, length + 1):
        raw = {
            w + l: {
                j + ("," + b if b else ""): c * v for j, c in OPS[l].items() for b, v in r.items()
            }
            for w, r in raw.items()
            for l in choices(w)
        }
        if a < length:
            for w, r in raw.items():
                v = {}
                for b, x in r.items():
                    add(v, expression(g[f"e7consts[{b}]"]), x)
                vals[n, w] = v
    tail = sorted({b for row in raw.values() for b in row})
    v, t = matrix(raw.values(), tail)
    rows = []
    for b in tail:
        rows.append(
            {
                index(11, i): Q(z.numerator, z.denominator)
                for i, z in g.row(f"e{n}uvw[{b}]", 11).items()
            }
        )
    w, d = matrix(rows, range(DIM[11]))
    return ([(n, w) for w in raw], *compact(v * w, t * d)), vals


def header():
    r8, z8 = top8()
    r7, z7 = old(7)
    r6, z6 = old(6)
    return concat([r6, r7, r8]), z8 | z7 | z6


if __name__ == "__main__":
    (keys, m, den), z = header()
    print("first", m.nrows(), m.ncols(), den.bit_length(), len(z))
    for j in [6, 7, 8]:
        print(j, [(k, list(v)[:1]) for (l, k), v in z.items() if l == j and v][:5])
