"""Check every seed-to-opposite score on finite deterministic open-edge patterns."""

import csv
import subprocess
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
OLD = HERE.parent.parent / "20261206-retained-cluster-growth" / "probe"
L, W = 32, 8
CORE = (L - W) // 2
POINTS = tuple(product(range(L), repeat=3))
CORE_POINTS = tuple(product(range(CORE, CORE + W), repeat=3))


def spin(frame, chain, p):
    x, y, z = p
    if frame == 0:
        return (x + y + z) % 2
    if frame == 1:
        return 0
    return ((x + chain) // 5 + (y + 2 * chain) // 3 + (z + chain) // 7) % 2


def points(low, w):
    return product(*(range(x, x + w) for x in low))


@cache
def labels(frame, chain, low, w):
    pending = set(points(low, w))
    partition = {}
    while pending:
        root = pending.pop()
        partition[root] = root
        todo = [root]
        while todo:
            p = todo.pop()
            for axis in range(3):
                for step in (-1, 1):
                    q = tuple(x + (step if i == axis else 0) for i, x in enumerate(p))
                    if q in pending and spin(frame, chain, q) == spin(frame, chain, p):
                        pending.remove(q)
                        partition[q] = root
                        todo.append(q)
    return partition


def joint(frame, a, b, low, w, core):
    la, lb = (labels(frame, c, low, w) for c in (a, b))
    return {p: (la[p], lb[p]) for p in core}


def oracle(row):
    f, a, b, d = (row[k] for k in ("sample", "left", "right", "axis"))
    U = [p for p in CORE_POINTS if p[d] < CORE + W // 4]
    V = [p for p in CORE_POINTS if p[d] >= CORE + 3 * W // 4]
    full = joint(f, a, b, (0,) * 3, L, CORE_POINTS)
    parent = joint(f, a, b, (CORE - W // 2,) * 3, 2 * W, CORE_POINTS)
    union = joint(f, a, b, (CORE - W // 4,) * 3, 3 * W // 2, CORE_POINTS)

    def square(part):
        return sum(n * n for n in Counter(part.values()).values())

    def product_by_label(part):
        lu, lv = (Counter(part[p] for p in window) for window in (U, V))
        return {label: lu[label] * lv[label] for label in set(part.values())}, lu, lv

    prods, lu, lv = product_by_label(union)
    seeds = []
    gate = {m: [0, 0, 0] for m in (1, 2, 8, 32)}
    all_sources = 0
    eligible = []
    _, full_u, full_v = product_by_label(full)
    for i, bits in enumerate(product((0, 1), repeat=3)):
        if bits[d]:
            continue
        low = tuple(CORE + W // 2 * t for t in bits)
        ui = [p for p in points(low, W // 2) if p in U]
        halo = tuple(x - W // 4 for x in low)
        part = joint(f, a, b, halo, W, ui)
        masses = Counter(part.values())
        rep = min(ui, key=lambda p: (-masses[part[p]], p))
        seeds.append((i, masses[part[rep]], CORE_POINTS.index(rep), union[rep]))
        degrees = []
        for c in (a, b):
            roots = labels(f, c, halo, W)
            dd = Counter()
            for q, label in roots.items():
                for ax in range(3):
                    for step in (-1, 1):
                        z = tuple(v + (step if j == ax else 0) for j, v in enumerate(q))
                        if z not in roots:
                            dd[label] += 1
            assert sum(dd.values()) == 6 * W * W
            degrees.append(dd)
        for label, n in masses.items():
            q = min(q for q in ui if part[q] == label)
            d_min = min(degrees[j][label[j]] for j in (0, 1))
            all_sources += 1
            for m, weight in gate.items():
                if d_min >= m:
                    weight[0] += n * lv[union[q]]
                    weight[1] += n * full_v[full[q]]
                    weight[2] += 1
            if d_min >= 8:
                eligible.append((n, CORE_POINTS.index(q), lv[union[q]]))
    fixed = min(range(4), key=lambda i: (-seeds[i][1], seeds[i][2]))
    marked = {p for _, _, _, p in seeds}
    scores = [x * lv[p] for _, x, _, p in seeds]
    expected = {
        "S": square(full),
        "H": square(union),
        "K2": max(Counter(union.values()).values()) ** 2,
        "T0": sum(product_by_label(full)[0].values()),
        "Tparent": sum(product_by_label(parent)[0].values()),
        "T": sum(prods.values()),
        "Tmax": max(prods.values()),
        "Tseed": sum(prods[p] for p in marked),
        "Tpicked": max(prods[p] for p in marked),
        "Tsum": sum(scores),
        "Toracle": max(scores),
        "Tfixed": scores[fixed],
        "Tfixed_complete": prods[seeds[fixed][3]],
        "nonseedmax": max((v for p, v in prods.items() if p not in marked), default=0),
        "fixed": fixed,
    }
    expected["Nall"] = all_sources
    for m, (weight, weight_full, count) in gate.items():
        expected.update({f"G{m}": weight, f"Gfull{m}": weight_full, f"N{m}": count})
    x8, p8, y8 = min(eligible, key=lambda t: (-t[0], t[1])) if eligible else (0, -1, 0)
    expected.update({"Gfix8": x8 * y8, "xfix8": x8, "Vfix8": y8, "repfix8": p8})
    for k, (i, x, p, label) in enumerate(seeds):
        expected.update(
            {
                f"child{k}": i,
                f"x{k}": x,
                f"rep{k}": p,
                f"U{k}": lu[label],
                f"V{k}": lv[label],
            }
        )
    if not all(row[k] == n for k, n in expected.items()):
        raise ValueError([(k, n, row[k]) for k, n in expected.items() if row[k] != n])


def main():
    with TemporaryDirectory(prefix="check-", dir=HERE) as tmp:
        p = Path(tmp)
        bulk, distant = p / "bulk", p / "distant"
        for src, binary in (
            (OLD / "bulk-overlap.cpp", bulk),
            (HERE / "seed-opposite.cpp", distant),
        ):
            subprocess.run(["c++", "-std=c++20", "-O3", src, "-o", binary], check=True)
        files = []
        for c in range(4):
            src, label = p / f"spin-{c}.bin", p / f"label-{c}.bin"
            src.write_bytes(bytes(spin(f, c, q) for f in range(3) for q in POINTS))
            subprocess.run(
                [bulk, "sample", str(L), "3", "400", src, label],
                text=True,
                input="1\n2\n3\n",
                check=True,
            )
            files.extend((src, label))
        out = p / "rows.csv"
        subprocess.run(
            [distant, str(L), "3", "400", out, *files],
            text=True,
            input="".join(f"{i}\n" * 4 for i in (1, 2, 3)),
            check=True,
        )
        with out.open() as f:
            rows = [{k: int(v) for k, v in r.items()} for r in csv.DictReader(f)]
        assert len(rows) == 54
        for row in rows:
            oracle(row)
    print(
        "All 54 seed-to-opposite and boundary-gate records agree with independent flood-fill enumeration."
    )


if __name__ == "__main__":
    main()
