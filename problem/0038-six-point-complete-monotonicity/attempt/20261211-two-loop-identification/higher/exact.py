"""Read the authors' EZ and legacy tables as sparse rational polynomials."""

from pathlib import Path
import hashlib
import json
import math
import re
import sys
import zipfile
from functools import lru_cache
from gmpy2 import mpq as Q

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from residue import COSMIC, EIGHT, Tables, read, parse, linear

DATA = HERE.parent / "work"
SHA = {
    "EZMHVg_u11_lin.txt": "44f8203fcefa0dd52997efafce966eb3f198a9d0dd9789b4ca7571b0d512898a",
    "EZMHVg_uu1_lin.txt": "8ff48ed35f11962bb22f6a3ca53a3a73f6d2a1c936add2ffe14852aa6f369b5d",
    "EZMHVcoproducts111.txt": "b213151525b38959004b6da8e65b4d0f0b75fb76b3d6fd551f5f6613cc35d9b3",
}


def ezfile(name):
    p = DATA / name
    if p.exists():
        data = p.read_bytes()
    else:
        with zipfile.ZipFile(p.with_suffix(".zip")) as z:
            data = z.read(name)
    assert hashlib.sha256(data).hexdigest() == SHA[name]
    t = re.sub(r"#[^\n]*", "", data.decode("latin1"))
    return "".join(t.split()).replace("\\", "")


def add(u, v, a=1):
    if not a:
        return
    for i, x in v.items():
        q = u.get(i, 0) + a * x
        if q:
            u[i] = q
        else:
            u.pop(i, None)


def multiply(u, v):
    if len(u) > len(v):
        u, v = v, u
    o = {}
    for a, r in u.items():
        for b, s in v.items():
            key = tuple(sorted(a + b))
            o[key] = o.get(key, 0) + r * s
    return {k: x for k, x in o.items() if x}


@lru_cache(None)
def bern(k):
    return Q(1) if k == 0 else -sum(bern(i) * math.comb(k + 1, i) for i in range(k)) / (k + 1)


def atom(z):
    # Dixon--Liu 2308.08199v1 (10.5)
    if z.startswith("n"):
        return {(): Q((-337920, -16896, -608256, 236544, -1317888, 9934848)[int(z[1:]) - 1])}
    if z.startswith("z") and int(z[1:]) % 2 == 0:
        k = int(z[1:])
        h = k // 2
        return {("z2",) * h: abs(bern(k)) * 24**h / (2 * math.factorial(k))}
    return {(z,): Q(1)}


TOKEN = re.compile(r"h[01]+|gsq|g\d+|z\d+|Zeta\d+|n[1-6]|\d+|[-+*/^()]")
HP = re.compile(r"HPL\(\[([01,]+)\],1-u\)")


def expression(s):
    """Only ordinary arithmetic on the listed formal names. No Maple execution."""
    s = "".join(s.split())
    s = HP.sub(lambda m: "h" + m[1].replace(",", ""), s)
    s = re.sub(r"Zeta\[(\d+)\]", r"z\1", s)
    s = re.sub(r"MZV\[\{([\d,]+)\}\]", lambda m: "Zeta" + m[1].replace(",", ""), s)
    s = re.sub(r"g\[(\d+)\]", r"g\1", s).replace("Pi^6", "(216*z2^3)")
    terms = TOKEN.findall(s)
    if "".join(terms) != s:
        raise ValueError(TOKEN.sub("", s)[:150])
    pos = 0

    def factor():
        nonlocal pos
        v = terms[pos]
        pos += 1
        if v == "(":
            a = total()
            assert terms[pos] == ")"
            pos += 1
        elif v.isdigit():
            a = {(): Q(v)} if int(v) else {}
        else:
            assert re.fullmatch(r"h[01]+|gsq|g\d+|z\d+|Zeta\d+|n[1-6]", v)
            a = atom(v)
        if pos < len(terms) and terms[pos] == "^":
            m = int(terms[pos + 1])
            pos += 2
            assert 1 <= m <= 16
            b = {(): Q(1)}
            for _ in range(m):
                b = multiply(b, a)
            return b
        return a

    def total():
        nonlocal pos
        out = {}
        while True:
            sign = 1
            if terms[pos] in ("+", "-"):
                if terms[pos] == "-":
                    sign = -1
                pos += 1
            x = factor()
            while pos < len(terms) and terms[pos] in ("*", "/"):
                div = terms[pos] == "/"
                pos += 1
                y = factor()
                if div:
                    assert set(y) == {()} and y[()] > 0
                    x = {k: q / y[()] for k, q in x.items()}
                else:
                    x = multiply(x, y)
            add(out, x, sign)
            if pos == len(terms) or terms[pos] not in ("+", "-"):
                return out

    y = total()
    assert pos == len(terms)
    return y


def split(data, prefix="h"):
    out = {}
    for k, v in data.items():
        key = [x for x in k if x.startswith(prefix)]
        assert len(key) <= 1
        a = key[0][len(prefix) :] if key else ""
        t = tuple(x for x in k if not x.startswith(prefix))
        assert t not in out.setdefault(a, {})
        out[a][t] = v
    return out


def series(s):
    out = [{} for _ in range(9)]
    for key, q in expression(s).items():
        out[key.count("gsq")][tuple(x for x in key if x != "gsq")] = q
    return out


def geteq(s, name):
    delim = name + ":="
    if delim not in s:
        raise KeyError(name)
    return s.split(delim, 1)[1].split(":", 1)[0]


@lru_cache(None)
def convention():
    s = ezfile("EZMHVcoproducts111.txt")
    rho, old, chi = [series(geteq(s, t)) for t in ("rho", "rho_OLD", "XtoZgfactor")]
    for k in range(8):
        h = {}
        for j in range(k + 1):
            add(h, multiply(rho[j], chi[k - j]))
        assert h == old[k]
    return rho, old, chi


def weight(key):
    def wt(a):
        if a[0] == "h":
            return len(a) - 1
        if a[0] == "z":
            return int(a[1:])
        if a.startswith("Zeta"):
            v = a[4:]
            return (10 + sum(map(int, v[1:]))) if v.startswith("1") else sum(map(int, v))
        raise ValueError(a)

    return sum(map(wt, key))


def ezline(tag):
    """Unnormalized in g^2 until all corrections from rho have been added."""
    s = ezfile(f"EZMHVg_{tag}_lin.txt")
    corner = ezfile("EZMHVcoproducts111.txt")
    rho = convention()[0]
    f = [{(): Q(1)}]
    for i in range(1, 9):
        h = expression(geteq(s, f"EZMHVg_{tag}_omu[{i}]"))
        assert all(weight(k) == 2 * i for k in h)
        assert split(h).get("", {}) == expression(geteq(corner, f"EZMHVg{i}_111"))
        f.append(h)
    out = []
    for i in range(9):
        c = {}
        for j in range(i + 1):
            add(c, multiply(f[i - j], rho[j]), Q(-1, 2) ** i)
        v = split(c)
        assert all(not w or w.endswith("1") for w in v)
        out.append(v)
    return out


if __name__ == "__main__":
    for tag in ["u11", "uu1"]:
        g = ezline(tag)
        print(tag, [len(x) for x in g], flush=True)
        if tag == "u11":
            test = json.loads((HERE.parent / "fifth" / "line.json").read_text())[0]
            c = {}
            for i, w, z, q in test:
                assert i == 0
                c.setdefault(w, {})[
                    tuple(
                        sorted("Zeta53" if x == "z53" else "Zeta73" if x == "z73" else x for x in z)
                    )
                ] = Q(q)
            assert c == g[5]
            print("fifth line agrees", flush=True)
