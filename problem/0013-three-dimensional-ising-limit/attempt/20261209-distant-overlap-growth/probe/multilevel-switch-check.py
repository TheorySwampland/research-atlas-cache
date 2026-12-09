"""Flood-fill shifted finite boxes and independently match selected labels across three levels."""

import csv
import runpy
import subprocess
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
DRIVER = runpy.run_path(str(HERE / "multilevel-switch.py"))
L, W = 64, 16
LOW = (L - W) // 2
POINTS = tuple(product(range(L), repeat=3))


def spin(frame, chain, p):
    x, y, z = p
    if frame == 0:
        return (x + y + z) % 2
    if frame == 1:
        return 0
    return ((x + chain) // 5 + (y + chain) // 3 + (z + 2 * chain) // 7) % 2


def points(lo, w):
    return product(*(range(x, x + w) for x in lo))


@cache
def labels(frame, chain, lo, w):
    pending = set(points(lo, w))
    roots = {}
    while pending:
        root = pending.pop()
        roots[root] = root
        todo = [root]
        while todo:
            p = todo.pop()
            for d in range(3):
                for step in (-1, 1):
                    q = tuple(v + (step if a == d else 0) for a, v in enumerate(p))
                    if q in pending and spin(frame, chain, p) == spin(frame, chain, q):
                        pending.remove(q)
                        roots[q] = root
                        todo.append(q)
    return roots


def subcells(lo, w):
    return [
        tuple(x + w // 2 * bit for x, bit in zip(lo, bits))
        for bits in product((0, 1), repeat=3)
    ]


@cache
def completed(frame, a, b, lo, w):
    low = tuple(x - w // 4 for x in lo)
    ra, rb = (labels(frame, c, low, 3 * w // 2) for c in (a, b))
    return {p: (ra[p], rb[p]) for p in points(lo, w)}


def select(frame, a, b, d, lo, w):
    choices = []
    for child in subcells(lo, w):
        if child[d] != lo[d]:
            continue
        source = [p for p in points(child, w // 2) if p[d] < lo[d] + w // 4]
        lower = tuple(x - w // 4 for x in child)
        la, lb = (labels(frame, c, lower, w) for c in (a, b))
        joint = {p: (la[p], lb[p]) for p in source}
        counts = Counter(joint.values())
        rep = min(source, key=lambda p: (-counts[joint[p]], p))
        choices.append((counts[joint[rep]], rep))
    x, rep = min(choices, key=lambda t: (-t[0], t[1]))
    part = completed(frame, a, b, lo, w)
    v = sum(
        label == part[rep] and p[d] >= lo[d] + 3 * w // 4 for p, label in part.items()
    )
    return x, rep, v


def direct(frame, a, b, d):
    z = [0, 0, 0]
    lost = [0, 0, 0]
    paid = [0, 0, 0]
    kept = [0, 0, 0]

    def visit(lo, w, depth):
        x, r, v = select(frame, a, b, d, lo, w)
        value = x * v
        z[depth] += value
        if depth < 2:
            part = completed(frame, a, b, lo, w)
            for child in subcells(lo, w):
                child_r, child_paid = visit(child, w // 2, depth + 1)
                if part[child_r] == part[r]:
                    value += child_paid
                    kept[depth] += 1
                else:
                    lost[depth] += child_paid
        paid[depth] += value
        return r, value

    lo = (LOW,) * 3
    r, value = visit(lo, W, 0)
    x, rep, v = select(frame, a, b, d, lo, W)
    assert r == rep and value == sum(z) - sum(lost)
    physical = list(points(lo, W)).index(r)
    result = {
        "sample": frame,
        "left": a,
        "right": b,
        "w": W,
        "axis": d,
        "x": x,
        "rep": physical,
        "v": v,
        "sumZ": sum(z),
        "sumLost": sum(lost),
        "paid_root": value,
        "Zroot": x * v,
        "inherited": value - x * v,
    }
    for i in range(3):
        result |= {
            f"z{i}": z[i],
            f"lost{i}": lost[i],
            f"paid{i}": paid[i],
            f"kept{i}": kept[i],
        }
    return result


def main():
    frames = 3
    with TemporaryDirectory(prefix="multilevel-check-", dir=HERE) as tmp:
        directory = Path(tmp)
        binary = DRIVER["build"](directory)
        native = directory / "bulk"
        subprocess.run(
            [
                "c++",
                "-std=c++20",
                "-O3",
                DRIVER["OLD"] / "bulk-overlap.cpp",
                "-o",
                native,
            ],
            check=True,
        )
        files = []
        for c in range(4):
            src, label = directory / f"spin-{c}.bin", directory / f"labels-{c}.bin"
            src.write_bytes(bytes(spin(f, c, p) for f in range(frames) for p in POINTS))
            subprocess.run(
                [native, "sample", str(L), str(frames), "400", src, label],
                text=True,
                input="1\n2\n3\n",
                check=True,
            )
            files.extend((src, label))
        out = directory / "rows.csv"
        seeds = "".join(f"{i}\n" * 4 for i in (1, 2, 3))
        subprocess.run(
            [binary, str(L), str(frames), "400", out, *files],
            text=True,
            input=seeds,
            check=True,
        )
        with out.open() as stream:
            rows = [{k: int(v) for k, v in r.items()} for r in csv.DictReader(stream)]
        assert len(rows) == 54
        assert any(r["sumLost"] > 0 for r in rows)
        assert any(r["paid_root"] > 0 and r["sumLost"] == 0 for r in rows)
        for r in rows:
            expected = direct(r["sample"], r["left"], r["right"], r["axis"])
            assert r == expected, [
                (k, r[k], expected[k]) for k in r if r[k] != expected[k]
            ]
    print("All 54 three-level finite records agree with direct shifted-box flood fill.")


if __name__ == "__main__":
    main()
