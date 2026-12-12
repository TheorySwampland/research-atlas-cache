"""Exact line and first-normal HPL functions, shells of equal weight."""

from head import *
import time


def step(system, k):
    keys, m, den = system
    a = packed(k)
    n, h = DIM[k], DIM[k - 1]
    assert m.ncols() == n
    rows = [1] * n
    for l, i, j, r, d in unpack(a):
        rows[i] = math.lcm(rows[i], d)
    multiple = math.lcm(*rows)
    scale = [multiple // t for t in rows]
    straight = [i for i, (L, w) in enumerate(keys) if "0" in choices(w)]
    special = [i for i, (L, w) in enumerate(keys) if "L" in choices(w)]
    left = fmpz_mat(len(straight), n)
    for j, c in enumerate(scale):
        for i, r in enumerate(straight):
            x = m[r, j]
            if x:
                left[i, j] = x * c
    extra = [
        [(i, int(m[r, j]) * scale[j]) for i, r in enumerate(special) if m[r, j]] for j in range(n)
    ]
    tails = [[[0] * h for r in special] for _ in "LBG"]
    M0 = fmpz_mat(n, h)
    M1 = fmpz_mat(n, h)
    field = [
        (
            OPS["0"].get(q, 0),
            OPS["1"].get(q, 0),
            [(i, OPS[c][q]) for i, c in enumerate("LBG") if q in OPS[c]],
        )
        for q in LETTERS
    ]
    for l, i, j, r, d in unpack(a):
        val = r * (rows[i] // d)
        u, v, t = field[l]
        if u:
            M0[i, j] += u * val
        if v:
            M1[i, j] += v * val
        if t:
            for p, x in extra[i]:
                y = x * val
                for f, c in t:
                    tails[f][p][j] += c * y
    del a
    labels = [keys[r] for r in straight]
    nxt = [([(L, w + x) for L, w in labels], left * mx, 1) for x, mx in [("0", M0), ("1", M1)]]
    del M0, M1, left
    for r, x in enumerate("LBG"):
        tag = [(keys[i][0], keys[i][1] + x) for i in special]
        nxt.append((tag, fmpz_mat(tails[r]), 1))
    names, values, _ = concat(nxt)
    return names, *compact(values, multiple * den)


def observe(system, k):
    names, m, d = system
    b = corner(k)
    if not b:
        return {}
    cols = sorted({c for row in b.values() for c in row})
    op, ratio = matrix([b.get(i, {}) for i in range(DIM[k])], cols)
    r = m * op
    out = {}
    for i, name in enumerate(names):
        values = {c: Q(int(r[i, j]), d * ratio) for j, c in enumerate(cols) if r[i, j]}
        if values:
            out[name] = values
    return out


def collect(out, values):
    for (l, c), v in values.items():
        if not v:
            continue
        assert all(weight(k) == 2 * l - len(c) for k in v)
        t = c.lstrip("L")
        assert not c or t
        if t.startswith(("B", "G")):
            word = t[1:]
            slot = t[0]
            assert word or slot == "B"
        else:
            assert c == t
            word = t
            slot = "C"
        assert not word or word[-1] == "1", (l, c, v)
        row = out[l, slot].setdefault(word, {})
        add(row, v)


def raw():
    t = time.process_time()
    out = defaultdict(dict)
    out[0, "C"][""] = {(): Q(1)}
    z, values = header()
    collect(out, values)
    print("header", time.process_time() - t, flush=True)
    for k in range(11, -1, -1):
        if k > 0 and k % 2 == 0:
            z = concat([z, old(k // 2)])
        v = observe(z, k)
        collect(out, v)
        print(
            "layer",
            k,
            "rows",
            len(z[0]),
            "nonzero",
            len(v),
            "den bits",
            z[2].bit_length(),
            "cpu",
            round(time.process_time() - t, 2),
            flush=True,
        )
        del v
        if k > 0:
            z = step(z, k)
    return out


def physical(raw):
    rho, oldrho, chi = convention()
    cosmic = {}
    f = {}
    for t in "CBG":
        for i in range(9):
            row = {}
            for j in [0] if i == 8 else range(i + 1):
                if not chi[j]:
                    continue
                for w, col in raw[i - j, t].items():
                    add(row.setdefault(w, {}), multiply(chi[j], col))
            cosmic[i, t] = row
            ans = {}
            for j in range(i + 1):
                if not rho[j]:
                    continue
                for w, col in cosmic[i - j, t].items():
                    add(ans.setdefault(w, {}), multiply(rho[j], col), Q(-1, 2) ** i)
            f[i, t] = {w: v for w, v in ans.items() if v}
    return f


def encode(y):
    return [
        [w, [["*".join(z), str(r)] for z, r in sorted(v.items())]] for w, v in sorted(y.items())
    ]


def decode(v):
    return {w: {tuple(z.split("*")) if z else (): Q(r) for z, r in terms} for w, terms in v}


def reconcile(x):
    """Compare before replacing precisely one constant. No shifts of derivatives."""
    c = ezline("u11")
    rawdiff = expression("4480*z8*z3^2-13440*z6*z3*z5+9600*z4*z5^2")
    assert rawdiff == expression("384*z4*(2*z2*z3-5*z5)^2")
    err = x[7, "C"][""].copy()
    add(err, c[7][""], -1)
    assert err == {w: q / 128 for w, q in rawdiff.items()}
    add(x[7, "C"][""], rawdiff, Q(-1, 128))
    for i in range(9):
        assert c[i] == x[i, "C"], i
    source = json.loads((HERE.parent / "fifth" / "line.json").read_text())[1]
    for p, slot in enumerate("GB"):
        v = {}
        for h, w, z, q in source:
            if h == p:
                k = tuple(
                    sorted("Zeta53" if s == "z53" else "Zeta73" if s == "z73" else s for s in z)
                )
                v.setdefault(w, {})[k] = Q(q)
        assert v == x[5, slot], slot


def digest(data):
    return hashlib.sha256(data).hexdigest()


def output(x):
    return json.dumps(
        {str(l) + s: encode(v) for (l, s), v in sorted(x.items())}, separators=(",", ":")
    ).encode("ascii")


BEFORE = "ec711487ab708a1fbfd0723d3cced5995900e8bbf8c0d3e7068365fea36f11b7"


def ledger(x):
    assert digest(output(x)) == BEFORE
    reconcile(x)
    text = output(x)
    audit = dict(
        raw_sha256=BEFORE,
        corrected_sha256=digest(text),
        signed_c7_table_minus_v2="3*z4*(2*z2*z3-5*z5)^2",
        u11_matches_after_correction=list(range(1, 9)),
        first_normal_matches_fifth=True,
        rows={},
    )
    for i in range(1, 9):
        audit["rows"][i] = {}
        for t in "CBG":
            data = x[i, t]
            encoded = json.dumps(encode(data), separators=(",", ":")).encode("ascii")
            audit["rows"][i][t] = {
                "words": len(data),
                "terms": sum(len(a) for a in data.values()),
                "sha256": digest(encoded),
            }
    return text, json.dumps(audit, indent=2) + "\n"


if __name__ == "__main__":
    x = physical(raw())
    text, report = ledger(x)
    assert report == (HERE / "ledger.json").read_text()
    dst = DATA / "normal-corrected.json"
    if dst.exists():
        assert text == dst.read_bytes()
    else:
        dst.write_bytes(text)
    print("corrected expressions", digest(text))
