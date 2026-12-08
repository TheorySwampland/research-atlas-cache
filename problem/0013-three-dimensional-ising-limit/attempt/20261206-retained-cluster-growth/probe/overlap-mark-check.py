"""Check the mark observer against explicit occupied-subset enumeration."""

import csv
import math
import runpy
import subprocess
from array import array
from collections import defaultdict
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

DRIVER = runpy.run_path(str(Path(__file__).with_name("overlap-mark.py")))
WIDTH = 8
POSITIONS = tuple(product(range(WIDTH), repeat=3))


def fixture(frame, chain, scope):
    if frame == 0:
        return list(range(len(POSITIONS)))
    if frame == 1:
        return [0 for _ in POSITIONS]
    return [((x+2*y+(chain+1)*z) % 6) if scope == "cropped" else ((x+2*y+(chain+1)*z) % 3)
            for x, y, z in POSITIONS]


def any_hit(hits):
    return -math.expm1(math.fsum(math.log1p(-hit) for hit in hits))


def enumerate_marks(a, b, rate):
    cells = defaultdict(list)
    for position, left, right in zip(POSITIONS, a, b):
        cells[left, right].append(position)
    square = within = cube = far_second = 0
    powers, all_hits, all_repeats = [], [], []
    far_hits = [[], [], []]
    for positions in cells.values():
        m = len(positions)
        powers.append(m*m)
        square += m*m
        cube += m*m*m
        children = defaultdict(int)
        for point in positions:
            children[tuple(x >= WIDTH//2 for x in point)] += 1
        within += sum(n*n for n in children.values())
        q = [-math.expm1(-rate*n) for n in children.values()]
        hit = repeats = 0.
        for occupied in product((False, True), repeat=len(q)):
            k = sum(occupied)
            if k >= 2:
                probability = math.prod(p if flag else 1-p for p, flag in zip(q, occupied))
                hit += probability
                repeats += (k-1)*probability
        all_hits.append(hit)
        all_repeats.append(repeats)
        for axis, hits in enumerate(far_hits):
            low = sum(p[axis] < WIDTH//4 for p in positions)
            high = sum(p[axis] >= 3*WIDTH//4 for p in positions)
            hits.append(math.expm1(-rate*low)*math.expm1(-rate*high))
            far_second += low*high
    powers.sort(reverse=True)
    return {
        "square": square, "within": within, "cross": square-within, "cube": cube,
        "top1_square": powers[0], "top4_square": sum(powers[:4]), "square_squared": square**2,
        "ed_all": math.fsum(all_repeats), "p_all": any_hit(all_hits),
        "ed_far": sum(math.fsum(hits) for hits in far_hits)/3,
        "p_far": sum(any_hit(hits) for hits in far_hits)/3,
        "far_second": far_second/3,
    }


def main():
    with TemporaryDirectory(prefix="overlap-mark-check-") as temp:
        directory = Path(temp)
        binary = DRIVER["build"](directory)
        labels = []
        for chain in range(4):
            path = directory / f"labels-{chain}.bin"
            with path.open("wb") as stream:
                for frame in range(3):
                    for scope in DRIVER["SCOPES"]:
                        array("I", fixture(frame, chain, scope)).tofile(stream)
            labels.append(path)
        raw = directory / "check.csv"
        subprocess.run([binary, "16", "3", raw, *labels], check=True)
        with raw.open() as stream:
            rows = DRIVER["decode"](stream, 16)
        assert len(rows) == 36
        for row in rows:
            frame, a, b, scope = (row[k] for k in ("sample", "left", "right", "scope"))
            left, right = fixture(frame, a, scope), fixture(frame, b, scope)
            exact = enumerate_marks(left, right, WIDTH**-2)
            for key in (*DRIVER["COUNTS"], "square_squared"):
                assert row[key] == exact[key], (frame, scope, key, row[key], exact[key])
            for key in DRIVER["MARKS"]:
                assert math.isclose(row[key], exact[key], rel_tol=2e-13, abs_tol=2e-15), (
                    frame, scope, key, row[key], exact[key]
                )
            t = 1e-8
            dilute = enumerate_marks(left, right, t)
            for k, target in (("p_all", exact["cross"]/2), ("ed_all", exact["cross"]/2),
                              ("p_far", exact["far_second"]), ("ed_far", exact["far_second"])):
                assert math.isclose(dilute[k]/t**2, target, rel_tol=6e-6), (frame, scope, k)
    print("36 records match independent occupied-subset enumeration and dilute limits")


if __name__ == "__main__":
    main()
