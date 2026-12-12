"""Additional lower-length condition at weight two, in the function candidate only.

Use the actual relations in MHV9septuples_function.txt. Parse linear forms,
never execute the supplied Maple routines or evaluate any period.
"""

from symbol9 import (
    DATA,
    HERE,
    Q,
    add,
    advance,
    digest_row,
    extend,
    index,
    json,
    math,
    re,
    sha,
    zipfile,
)
from residue import predicted

ZIP_SHA256 = "307c1b910634ac861b4d2c45c8271744400abf135c111a36c42afb9eb3b254f9"
TEXT_SHA256 = "b0cfeaa532467559fa5305e9809aac3b6b9e11b25607a7ffcfa450abaae5272a"
REL = re.compile(rb"([+-])(?:(\d+(?:/\d+)?)\*)?(E\([abcuvwm,y]+\))")
TERM = re.compile(rb"([+-])(?:(\d+(?:/\d+)?)\*)?Y([EO])\(11,(\d+)\)")


def terms(expr, lower=False):
    expr = expr.translate(None, b" \n\r\t")
    if expr == b"0":
        return
    if expr[0] not in b"+-":
        expr = b"+" + expr
    pos = 0
    for m in (TERM if lower else REL).finditer(expr):
        assert m.start() == pos
        pos = m.end()
        key = index(11, int(m[4]) * (1 if m[3] == b"E" else -1)) if lower else m[3].decode()
        yield key, (Q(m[2]) if m[2] else Q(1)) * (-1 if m[1] == b"-" else 1)
    assert pos == len(expr)


def upper_function():
    file = DATA / "MHV9septuples_function.zip"
    assert sha(file.read_bytes()) == ZIP_SHA256
    with zipfile.ZipFile(file) as z:
        raw = z.read("MHV9septuples_function.txt")
    assert sha(raw) == TEXT_SHA256
    recorded = json.loads((HERE / "symbol9.json").read_text())["levels"]
    row = {"E()": Q(-1, 2) ** 9}
    names = [
        "singlerels3",
        "doublerels33",
        "triplerels127",
        "quadrels392",
        "quint9rels1094",
        "sext9rels2708",
    ]
    for level, name in enumerate(names):
        start = raw.index((name + " :=").encode())
        a = raw.index(b"\n", start) + 1
        b = raw.index(b"] :" if level == 0 else b"} :", a)
        block = raw[a:b].translate(None, b" \n\t\r")
        clauses = re.split(rb",(?=E\()", block)
        assert len(clauses) == recorded[level][1]
        pending = extend(row, "w")
        row = {}
        for eq in clauses:
            lhs, rhs = eq.split(b"=")
            x = pending.pop(lhs.decode(), 0)
            if x:
                for key, value in terms(rhs):
                    add(row, {key: value}, x)
        add(row, pending)
        assert digest_row(row) == recorded[level][3]
    pending = extend(row, "w")
    a = raw.index(b"MHV9septuples_list :=\n[") + len(b"MHV9septuples_list :=\n[")
    b = raw.index(b"] :", a)
    labels = raw[a:b].translate(None, b" \n\t\r").decode().split("),")
    labels = [s + ")" for s in labels[:-1]] + [labels[-1]]
    assert len(labels) == len(set(labels)) == 8028
    a = raw.index(b"MHV9septuples_values :=\n[\n") + len(b"MHV9septuples_values :=\n[\n")
    b = raw.index(b"\n]:", a)
    out = {}
    for i, label in enumerate(labels):
        c = raw.index(b",\n", a, b) if i + 1 < len(labels) else b
        x = pending.pop(label, 0)
        if x:
            for j, value in terms(raw[a:c], True):
                v = out.get(j, 0) + x * value
                if v:
                    out[j] = v
                else:
                    out.pop(j, None)
        a = c + 2
    assert not pending
    top = {i: x for i, x in out.items() if i < 1503 or 1718 <= i < 1718 + 382}
    assert digest_row(top) == recorded[6][3]
    return out, len(top)


def check():
    row, symbol_slots = upper_function()
    keys = [(16 - j, j, 0) for j in range(9)] + [(15, 0, 0), (14, 1, 1)]
    active = {"w" * 7: row}
    paths = set()
    for p, q, r in keys:
        code = "w" * p + "v" * q + "u" * r
        paths.update(code[:n] for n in range(8, len(code) + 1))
    for k in range(11, 2, -1):
        jobs = {s: (s[-1], active[s[:-1]]) for s in sorted(paths) if len(s) == 19 - k}
        active.update(advance(k, jobs))
    checks = {}
    for p, q, r in keys:
        word = "w" * p + "v" * q + "u" * r
        w = 18 - len(word)
        den = math.prod(math.factorial(z) for z in (p, q, r))
        got = {i: x / den for i, x in active[word].items()}
        want = {
            index(w, j): Q(c.numerator, c.denominator)
            for j, c in predicted((9, p, q, r), False).items()
        }
        assert got == want, (word, got, want)
        checks[word] = {str(j): str(x) for j, x in sorted(got.items())}
        if (p, q, r) == (14, 1, 1):
            # YE(2,1..3) have finite part +2*zeta(2); YE(2,4..6) have -2*zeta(2).
            factor = sum(x * (2 if j < 3 else -2) for j, x in got.items())
            assert factor == Q(1, 4**8 * math.factorial(7))
    return dict(
        archive=ZIP_SHA256,
        weight11_slots=len(row),
        symbol_slots=symbol_slots,
        full_row_hash=digest_row(row),
        rows=checks,
        coefficient_of_zeta2=str(factor),
        tau="0",
    )


if __name__ == "__main__":
    report = json.dumps(check(), indent=2) + "\n"
    record = HERE / "period9.json"
    if record.exists():
        assert record.read_text() == report
    print(report, end="")
