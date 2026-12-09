"""Independently delete each chosen root's actual cut edges and flood-fill passive targets."""

import csv
import math
import runpy
import subprocess
from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
DRIVER = runpy.run_path(str(HERE / "passive-target.py"))
OLD_CHECK = runpy.run_path(str(HERE / "seed-opposite-check.py"))
L, W, CORE = OLD_CHECK["L"], OLD_CHECK["W"], OLD_CHECK["CORE"]
POINTS = OLD_CHECK["POINTS"]
CORE_POINTS = OLD_CHECK["CORE_POINTS"]
BETA = 0.221654626
LOW = CORE - W // 4
P = frozenset(product(range(LOW, LOW + 3 * W // 2), repeat=3))


def spin(frame, chain, p):
    if frame != 3:
        return OLD_CHECK["spin"](frame, chain, p)
    # A thin root reaching a limited part of the cut. The right-hand tip
    # can agree or disagree with the left, depending on the replica.
    x, y, z = p
    if y == z == CORE + 2 and CORE <= x < CORE + 3 * W // 4:
        return 0
    if y == z == CORE + 2 and CORE + 3 * W // 4 <= x < CORE + W:
        return chain % 2
    return sum(p) % 2


def neighbor(p, d, step):
    return tuple(q + (step if i == d else 0) for i, q in enumerate(p))


def flood(frame, chain, vertices, blocked=frozenset()):
    pending = set(vertices)
    roots = {}
    while pending:
        root = pending.pop()
        roots[root] = root
        todo = [root]
        while todo:
            p = todo.pop()
            for d in range(3):
                for step in (-1, 1):
                    q = neighbor(p, d, step)
                    edge = (min(p, q), max(p, q))
                    if (
                        q in pending
                        and edge not in blocked
                        and spin(frame, chain, p) == spin(frame, chain, q)
                    ):
                        pending.remove(q)
                        todo.append(q)
                        roots[q] = root
    return roots


@cache
def full(frame, chain):
    return flood(frame, chain, P)


@cache
def left(frame, chain, d):
    return flood(frame, chain, (p for p in P if p[d] < CORE + 3 * W // 4))


def seed(frame, a, b, d):
    choices = []
    for bits in product((0, 1), repeat=3):
        if bits[d]:
            continue
        lo = tuple(CORE + t * W // 2 for t in bits)
        child = tuple(product(*(range(x, x + W // 2) for x in lo)))
        source = [p for p in child if p[d] < CORE + W // 4]
        halo = tuple(product(*(range(x - W // 4, x + 3 * W // 4) for x in lo)))
        ra, rb = (flood(frame, c, halo) for c in (a, b))
        labels = {p: (ra[p], rb[p]) for p in source}
        counts = Counter(labels.values())
        p = min(source, key=lambda p: (-counts[labels[p]], p))
        if frame == 3 and d == 0:
            probe = (CORE, CORE + 2, CORE + 2)
            if probe in source:
                return counts[labels[probe]], probe
        choices.append((counts[labels[p]], p))
    return min(choices, key=lambda t: (-t[0], t[1]))


@cache
def passive(frame, c, d, root):
    roots = left(frame, c, d)
    A = roots[root]
    cut = frozenset(
        (p, neighbor(p, d, 1))
        for p, label in roots.items()
        if label == A and p[d] == CORE + 3 * W // 4 - 1
    )
    labels = flood(frame, c, P, cut)
    deg = Counter(labels[q] for p, q in cut)
    return {p: deg[labels[p]] for p in CORE_POINTS if p[d] >= CORE + 3 * W // 4}


def direct(frame, a, b, d):
    x, r = seed(frame, a, b, d)
    rep = CORE_POINTS.index(r)
    ra, rb = (full(frame, c) for c in (a, b))
    V = [p for p in CORE_POINTS if p[d] >= CORE + 3 * W // 4]
    n = sum(ra[p] == ra[r] and rb[p] == rb[r] for p in V)
    ta, tb = (passive(frame, c, d, r) for c in (a, b))
    common = [p for p in V if ta[p] and tb[p]]
    return {
        "sample": frame,
        "left": a,
        "right": b,
        "w": W,
        "axis": d,
        "x": x,
        "rep": rep,
        "actual": n * x,
        "target": len(common) * x,
        "target_sites": len(common),
        "d1sum": sum(ta[p] for p in common),
        "d2sum": sum(tb[p] for p in common),
        "lower": x
        * sum(math.tanh(BETA * ta[p]) * math.tanh(BETA * tb[p]) for p in common),
        "upper": x
        * sum(
            math.expm1(-2 * BETA * ta[p]) * math.expm1(-2 * BETA * tb[p])
            for p in common
        ),
    }


def main():
    frames = 4
    with TemporaryDirectory(prefix="passive-check-", dir=HERE) as tmp:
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
            src, label = directory / f"spin-{c}.bin", directory / f"label-{c}.bin"
            src.write_bytes(bytes(spin(f, c, q) for f in range(frames) for q in POINTS))
            subprocess.run(
                [native, "sample", str(L), str(frames), "400", src, label],
                text=True,
                input="\n".join(str(f + 1) for f in range(frames)) + "\n",
                check=True,
            )
            files.extend((src, label))
        commands, expected = [], []
        for f in range(frames):
            commands.extend([str(f + 1)] * 4)
            for d in range(3):
                for a, b in combinations(range(4), 2):
                    r = direct(f, a, b, d)
                    commands.append(f"{r['x']} {r['rep']} {r['actual'] // r['x']}")
                    expected.append(r)
        out = directory / "rows.csv"
        # All equal-spin fixture bonds are open; use the original beta
        # only in the score formula to test nontrivial multiplicity weights.
        subprocess.run(
            [binary, str(L), str(frames), "400", str(BETA), out, *files],
            text=True,
            input="\n".join(commands) + "\n",
            check=True,
        )
        with out.open() as stream:
            rows = list(csv.DictReader(stream))
        assert len(rows) == len(expected) == 72
        assert any(
            0 < r["lower"] < r["target"] and r["target"] > r["actual"] for r in expected
        )
        for r, e in zip(rows, expected):
            for k, v in e.items():
                if k in ("lower", "upper"):
                    assert math.isclose(float(r[k]), v, rel_tol=1e-11, abs_tol=1e-8), (
                        k,
                        r[k],
                        v,
                    )
                else:
                    assert int(r[k]) == v, (k, r[k], v)
    print(
        "All 72 passive target records match independent deletion and flood-fill, including weighted multiplicities."
    )


if __name__ == "__main__":
    main()
