"""Formal letter identities (16.8), (18.7), and the homogeneous origin polynomial.

No point evaluation, prime reduction, or function-level completion at nine loops.
Run source.py first. All linear combinations and comparisons are over Q.
"""

from source import DATA, DIM, EIGHT, HERE, LETTERS, Q, add, index, packed, read, tables, unpack
from residue import amplitude, direction
from collections import defaultdict
import hashlib
import json
import math
import re
import zipfile

ZIP_SHA256 = "5da2b474e3e209ac4db8e6637aa746d78a7fdad429d6324c1e9b42d1fb203da4"
JSON_SHA256 = "63f18aa4e1dce6b95e387280c85ba01e65e1136ad53181fddecc186b961544c9"
D = {s: direction(s) for s in "uvw"}
D["B"] = {"mu": 1, "yv": -1, "yw": -1}  # B_u^* on w=v=0
D["S"] = {"yw": -2}  # dlog(1-v-u) on w=0
# Counts of named representatives, distinct from the ranks at levels 4 and 7.
DIM9 = [1, 6, 21, 62, 166, 400, 892, 8028]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def distinct(obj):
    row = dict(obj)
    assert len(row) == len(obj)
    return row


def extend(row, code):
    """The new letter is prepended to the suffix in the author's ordering."""
    result = {}
    for name, x in row.items():
        assert name.startswith("E(") and name.endswith(")")
        suffix = name[2:-1]
        for label, k in D[code].items():
            key = "E(" + label + ("," + suffix if suffix else "") + ")"
            assert key not in result
            result[key] = k * x
    return result


def digest_row(row):
    return sha(json.dumps(sorted((i, str(v)) for i, v in row.items())).encode("ascii"))


def upper():
    """Read only required entries of the exact relation tables, one JSON object at a time."""
    archive = DATA / "E9_exact_levels.zip"
    assert sha(archive.read_bytes()) == ZIP_SHA256
    with zipfile.ZipFile(archive) as z:
        raw = z.read("exact_levels.json")
    assert sha(raw) == JSON_SHA256
    assert raw.startswith(b'{"L":9,"K":7,"levels":{')
    start = raw.index(b'"1":{"weight"')
    before = {"E()"}
    current = {"E()": Q(-1, 2) ** 9}
    audit = []
    for k in range(1, 8):
        assert raw.startswith(('"%d":{"weight":%d,' % (k, 18 - k)).encode(), start)
        a = raw.index(b'"generators":[', start) + len(b'"generators":')
        b = raw.index(b',"relations":[', a)
        end = raw.index(b"]}", b)
        genlist = json.loads(raw[a:b])
        basis = set(genlist)
        assert len(basis) == len(genlist) == DIM9[k]
        possible = set()
        for word in before:
            for label in LETTERS:
                possible.add("E(" + label + ("," + word[2:-1] if k > 1 else "") + ")")
        assert len(possible) == len(LETTERS) * DIM9[k - 1] and basis <= possible
        if k == 7:
            assert possible == basis
            break
        pending = extend(current, "w")
        out = {key: v for key, v in pending.items() if key in basis}
        consumed = set()
        relations = re.compile(rb'\["(E\([a-z,]+\))",(\{[^}]*\})\]')
        pos = b + len(b',"relations":[')
        for match in relations.finditer(raw, pos, end):
            assert match.start() == pos
            key = match[1].decode("ascii")
            assert key not in consumed
            consumed.add(key)
            if key in pending:
                col = json.loads(match[2], object_pairs_hook=distinct)
                assert col.keys() <= basis
                add(out, {u: Q(q) for u, q in col.items()}, pending[key])
            pos = match.end()
            if pos < end:
                assert raw[pos] == ord(",")
                pos += 1
        assert pos == end and consumed == possible - basis
        audit.append([k, len(consumed), len(out), digest_row(out)])
        current = out
        before = basis
        start = end + 3
    # One extra v is needed only for the balanced triple (6,6,6).
    jobs = {"w" * 6 + c: extend(current, c) for c in "wv"}
    assert all(row.keys() <= basis for row in jobs.values())
    output = {code: {} for code in jobs}
    used = set()
    pos = raw.index(b'"values":{', end) + len(b'"values":{')
    entries = re.compile(rb'"(E\([a-z,]+\))":(\{[^}]*\})')
    for m in entries.finditer(raw, pos):
        assert m.start() == pos
        key = m[1].decode("ascii")
        assert key not in used
        used.add(key)
        rows = [(code, row[key]) for code, row in jobs.items() if key in row]
        if rows:
            v = {}
            for name, q in json.loads(m[2], object_pairs_hook=distinct).items():
                t = re.fullmatch(r"Y([EO])\(11,(\d+)\)", name)
                assert t and 1 <= int(t[2]) <= (1503 if t[1] == "E" else 382)
                j = index(11, int(t[2]) * (1 if t[1] == "E" else -1))
                assert j not in v
                v[j] = Q(q)
            for code, x in rows:
                add(output[code], v, x)
        pos = m.end()
        if raw[pos] == ord(","):
            pos += 1
    assert raw[pos:].strip() == b"}}" and used == basis
    for code, v in output.items():
        audit.append([code, len(jobs[code]), len(v), digest_row(v)])
    return output, audit


def advance(k, jobs):
    """Expand a linear form on YE, YO as a linear form on the next shorter words."""
    a = packed(k)
    h = math.lcm(*set(d for l, i, j, x, d in unpack(a)))
    matrix = [[[] for _ in range(DIM[k])] for _ in LETTERS]
    ans = {}
    for key, (code, row) in jobs.items():
        den = math.lcm(*(int(x.denominator) for x in row.values()))
        cols = [0] * DIM[k - 1]
        ans[key] = (cols, den * h)
        for i, x in row.items():
            n = int(x.numerator) * (den // int(x.denominator))
            for label, z in D[code].items():
                matrix[LETTERS.index(label)][i].append((cols, n * z))
    for l, i, j, x, d in unpack(a):
        entries = matrix[l][i]
        if entries:
            r = x * (h // d)
            for cols, n in entries:
                cols[j] += n * r
    return {
        key: {j: Q(n, den) for j, n in enumerate(cols) if n} for key, (cols, den) in ans.items()
    }


def checks(L):
    """Return the exact target for each uncompressed letter operator word."""
    d = 2 * L
    fac = math.factorial
    if L == 9:
        for p in range(d + 1):
            for q in range(p + 1):
                r = d - p - q
                if 0 <= r <= q:
                    half = (p // 2, q // 2, r // 2)
                    expect = (
                        Q(1, 4**L * math.prod(fac(i) for i in half))
                        if not (p % 2 or q % 2 or r % 2)
                        else Q(0)
                    )
                    yield "w" * p + "v" * q + "u" * r, fac(p) * fac(q) * fac(r), expect
    for j in range(L):
        p = d - 2 - j
        a, b = p // 2, j // 2
        c = Q(1, 4 ** (a + b) * fac(a) * fac(b))
        yield "w" * p + "v" * j + "Bu", fac(p) * fac(j), c / (4 if j % 2 else 2)
    yield "w" * (d - 3) + "Svu", fac(d - 3), Q(1, 2 * 4 ** (L - 2) * fac(L - 2))
    yield "w" * (d - 4) + "vBuu", -2 * fac(d - 4), Q(1, 32 * 4 ** (L - 3) * fac(L - 3))


def proof():
    degree11, history = upper()
    active = {(9, x): v for x, v in degree11.items()}
    instructions = defaultdict(dict)
    targets = {}
    for L in range(3, 10):
        skip = max(2 * L - 11, 0)
        if L < 9:
            z = amplitude(tables(), L, False, read(EIGHT, DATA) if L == 8 else None)
            active[L, "w" * skip] = {
                index(2 * L - skip, j): Q(x.numerator, x.denominator) for j, x in z.items()
            }
        for word, divisor, value in checks(L):
            assert len(word) == 2 * L and (L, word[:skip]) in active
            assert (L, word) not in targets
            targets[L, word] = (divisor, value)
            for i in range(skip, len(word)):
                instructions[2 * L - i][L, word[: i + 1]] = word[i]
    assert sum(L == 9 for L, word in targets) == 37 + 10 + 1
    for k in range(11, 0, -1):
        tasks = {(L, w): (c, active[L, w[:-1]]) for (L, w), c in instructions[k].items()}
        active.update(advance(k, tasks))
    result = {}
    for (L, word), (d, value) in sorted(targets.items()):
        col = active[L, word]
        assert col.keys() <= {0}
        actual = col.get(0, Q(0)) / d
        assert actual == value, (L, word, actual, value)
        result.setdefault(str(L), {})[word] = str(actual)
    return dict(input_sha256=ZIP_SHA256, levels=history, identities=result)


if __name__ == "__main__":
    report = json.dumps(proof(), indent=2) + "\n"
    ledger = HERE / "symbol9.json"
    if ledger.exists():
        assert report == ledger.read_text()
    print(report, end="")
