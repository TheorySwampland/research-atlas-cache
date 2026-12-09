"""Independently enumerate physical endpoint pairs and minimum seam-traversal counts."""

import csv
import runpy
import subprocess
from collections import Counter, defaultdict, deque
from functools import cache
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
DRIVER = runpy.run_path(str(HERE / "all-source-middle.py"))
L, W = 32, 8
CENTER, PWIDTH, PLOW = L // 2, 3 * W // 2, L // 2 - 3 * W // 4
CORE = tuple(product(range(CENTER - W // 2, CENTER + W // 2), repeat=3))
H = tuple(product(range(L), repeat=3))
P = tuple(product(range(PLOW, PLOW + PWIDTH), repeat=3))
FULL_POINTS = set(CORE) | {p for p in P if CENTER - 1 in p}


def serpentine(n):
    route = {(3, 2, 2), (3, 1, 2), (4, 1, 2), (5, 1, 2), (6, 1, 2)}
    for k in range(n - 1):
        y = 2 * k + 1
        x, xcut = (7, 6) if k % 2 == 0 else (4, 5)
        route.update({(x, y + t, 2) for t in range(3)})
        route.update({(5, y + 2, 2), (6, y + 2, 2), (xcut, y + 2, 2)})
    y = 2 * n - 1
    route.update({(x, y, 2) for x in range(6, 10)})
    return {tuple(q + PLOW for q in p) for p in route}


ROUTES = (serpentine(3), serpentine(5))


def port_route(chain, dead_branch=False):
    y = 4 + chain
    route = {(x, y, 5) for x in range(3, 9)}
    route.update((x, v, 5) for x in (3, 8) for v in range(min(y, 5), max(y, 5) + 1))
    if dead_branch and chain == 0:
        # This left-plane site has a CLOSED seam edge but belongs to the
        # entire crossing P-cluster. It blocks the other copy's chosen port.
        route.add((5, 5, 5))
    return {tuple(q + PLOW for q in p) for p in route}


PORT_ROUTES = {
    (c, dead): port_route(c, dead) for c in range(4) for dead in (False, True)
}
OUTSIDE_ROUTE = PORT_ROUTES[0, False] | {
    tuple(q + PLOW for q in p)
    for p in (
        [(3, 4, z) for z in range(-1, 6)]
        + [(5, 6, z) for z in range(-1, 6)]
        + [(x, 4, -1) for x in range(3, 6)]
        + [(5, y, -1) for y in range(4, 7)]
    )
}


def spin(frame, chain, p):
    if frame == 0:
        return sum(p) % 2
    if frame == 1:
        return 0
    if frame in (2, 3):
        return int(p not in ROUTES[frame - 2])
    if frame in (5, 6):
        return int(p not in PORT_ROUTES[chain, frame == 6])
    if frame == 7:
        return int(
            p not in (OUTSIDE_ROUTE if chain == 0 else PORT_ROUTES[chain, False])
        )
    x, y, z = p
    return ((x + chain) // 3 + (y + 2 * chain) // 4 + z // 5) % 2


def neighbors(p):
    for d in range(3):
        for sign in (-1, 1):
            yield tuple(q + (sign if a == d else 0) for a, q in enumerate(p))


def graph(frame, chain, points):
    values = {p: spin(frame, chain, p) for p in points}
    return {
        p: [q for q in neighbors(p) if values.get(q, -1) == s]
        for p, s in values.items()
    }


def labels(g, axis=None):
    pending = set(g)
    roots = {}
    while pending:
        r = pending.pop()
        roots[r] = r
        todo = [r]
        while todo:
            x = todo.pop()
            for y in g[x]:
                if y in pending and (
                    axis is None or (x[axis] < CENTER) == (y[axis] < CENTER)
                ):
                    pending.remove(y)
                    roots[y] = r
                    todo.append(y)
    return roots


@cache
def full(frame, chain):
    roots = labels(graph(frame, chain, H))
    return {p: roots[p] for p in FULL_POINTS}


@cache
def section(frame, chain, axis):
    g = graph(frame, chain, P)
    half = labels(g, axis)
    addresses = defaultdict(list)
    for x in P:
        if x[axis] != CENTER - 1:
            continue
        for y in g[x]:
            if y[axis] == CENTER:
                addresses[half[x], half[y]].append(x)
    # On sites themselves, internal edges cost zero and seam edges cost one;
    # an independent 0-1 BFS computes the exact minimum crossing number.
    distances = {}
    for root in {half[x] for x in CORE if x[axis] < CENTER - W // 4}:
        d = {root: 0}
        q = deque([root])
        while q:
            x = q.popleft()
            for y in g[x]:
                c = int((x[axis] < CENTER) != (y[axis] < CENTER))
                next_distance = d[x] + c
                if next_distance < d.get(y, 10**6):
                    d[y] = next_distance
                    (q.append if c else q.appendleft)(y)
        distances[root] = d
    return half, addresses, distances, labels(g)


@cache
def filtered(frame, chain, opposite, axis, label, d, scope="P"):
    """Flood fill the physical graph after removing exactly the forbidden seam edges."""
    g = graph(frame, chain, P)
    opposite_labels = (
        section(frame, opposite, axis)[3] if scope == "P" else full(frame, opposite)
    )
    footprint = [z for z in P if z[axis] == CENTER - 1 and opposite_labels[z] == label]
    forbidden = {
        x
        for x in P
        if x[axis] == CENTER - 1
        and any(
            max(abs(z[t] - x[t]) for t in range(3) if t != axis) <= d for z in footprint
        )
    }
    clean = {
        x: [
            y
            for y in adj
            if (x[axis] < CENTER) == (y[axis] < CENTER)
            or (x if x[axis] < CENTER else y) not in forbidden
        ]
        for x, adj in g.items()
    }
    return labels(clean)


def separated(addresses, axis):
    return any(
        max(abs(x[d] - y[d]) for d in range(3) if d != axis) >= W // 4
        for x in addresses
        for y in addresses
    )


def direct(frame, a, b, axis):
    ha, hb = full(frame, a), full(frame, b)
    S = sum(n**2 for n in Counter((ha[p], hb[p]) for p in CORE).values())
    left, right = (section(frame, c, axis) for c in (a, b))
    T_P = T1 = T3 = M1 = multi_one = multi_both = sep_one = sep_both = 0
    avoided = [0] * 6
    for x in CORE:
        if x[axis] >= CENTER - W // 4:
            continue
        da, db = left[2][left[0][x]], right[2][right[0][x]]
        parts = None
        for y in CORE:
            if y[axis] < CENTER + W // 4:
                continue
            if y not in da or y not in db:
                continue
            T_P += 1
            T3 += da[y] <= 3 and db[y] <= 3
            if parts is None:
                parts = [
                    (
                        filtered(
                            frame,
                            a,
                            b,
                            axis,
                            (right[3] if scope == "P" else hb)[x],
                            d,
                            scope,
                        ),
                        filtered(
                            frame,
                            b,
                            a,
                            axis,
                            (left[3] if scope == "P" else ha)[x],
                            d,
                            scope,
                        ),
                    )
                    for scope in ("P", "H")
                    for d in range(3)
                ]
            for d, (fa, fb) in enumerate(parts):
                avoided[d] += fa[x] == fa[y] and fb[x] == fb[y]
            if da[y] != 1 or db[y] != 1:
                continue
            T1 += 1
            ea = left[1][left[0][x], left[0][y]]
            eb = right[1][right[0][x], right[0][y]]
            M1 += len(ea) * len(eb)
            multi_one += len(ea) >= 2 or len(eb) >= 2
            multi_both += len(ea) >= 2 and len(eb) >= 2
            sa, sb = separated(ea, axis), separated(eb, axis)
            sep_one += sa or sb
            sep_both += sa and sb
    avoidP0, avoidP1, avoidP2, avoidHhi0, avoidHhi1, avoidHhi2 = avoided
    avoidHlo0, avoidHlo1, avoidHlo2 = avoided[3:]
    avoidH0, avoidH1, avoidH2 = avoided[3:]
    return locals()


def main():
    frames = 8
    with TemporaryDirectory(prefix="middle-check-", dir=HERE) as tmp:
        directory = Path(tmp)
        binary = DRIVER["build"](directory)
        exporter = DRIVER["build_plane_exporter"](directory)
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
        planes = []
        for c in range(4):
            src, label = directory / f"spin-{c}.bin", directory / f"labels-{c}.bin"
            src.write_bytes(bytes(spin(f, c, p) for f in range(frames) for p in H))
            subprocess.run(
                [native, "sample", str(L), str(frames), "400", src, label],
                text=True,
                input="".join(f"{i}\n" for i in range(1, frames + 1)),
                check=True,
            )
            files.extend((src, label))
            plane = directory / f"plane-{c}.bin"
            subprocess.run(
                [exporter, str(L), str(frames), "400", src, label, plane],
                text=True,
                input="".join(f"{i}\n" for i in range(1, frames + 1)),
                check=True,
            )
            assert plane.stat().st_size == frames * 3 * PWIDTH**2 * 4
            planes.append(plane)
        out = directory / "rows.csv"
        subprocess.run(
            [binary, str(L), str(frames), "400", out, *files, *planes],
            text=True,
            input="".join(f"{i}\n" * 4 for i in range(1, frames + 1)),
            check=True,
        )
        with out.open() as stream:
            rows = [{k: int(v) for k, v in r.items()} for r in csv.DictReader(stream)]
        assert len(rows) == frames * 6 * 3
        assert any(r["T3"] > r["T1"] for r in rows if r["sample"] == 2)
        assert any(r["T_P"] > r["T3"] for r in rows if r["sample"] == 3)
        assert any(r["T1"] > 0 and r["sep_both"] == r["T1"] for r in rows)
        ports = [r for r in rows if r["sample"] == 5 and r["axis"] == 0]
        assert any(r["avoidP2"] > 0 for r in ports)
        assert any(r["avoidP0"] > r["avoidP1"] for r in ports)
        assert any(r["avoidP1"] > r["avoidP2"] for r in ports)
        # Two copies share this U,V endpoint pair. The first copy's closed
        # port at y=5 lies in its full P-cluster and blocks copy 1 at d=0.
        x, y = (tuple(u + PLOW for u in t) for t in ((3, 5, 5), (8, 5, 5)))
        whole = section(6, 0, 0)[3]
        closed = tuple(u + PLOW for u in (5, 5, 5))
        assert whole[x] == whole[y] == whole[closed]
        assert (CENTER, closed[1], closed[2]) not in graph(6, 0, P)[closed]
        blocked = filtered(6, 1, 0, 0, whole[x], 0)
        assert blocked[x] != blocked[y]
        # A disconnected branch in P connects to copy 0's crossing cluster
        # only outside P, so an otherwise P-allowed port is blocked by H.
        extra = tuple(u + PLOW for u in (5, 6, 5))
        parent_labels, host_labels = section(7, 0, 0)[3], full(7, 0)
        assert parent_labels[x] != parent_labels[extra]
        assert host_labels[x] == host_labels[extra]
        pa = filtered(7, 2, 0, 0, parent_labels[x], 0, "P")
        ha = filtered(7, 2, 0, 0, host_labels[x], 0, "H")
        assert pa[x] == pa[y] and ha[x] != ha[y]
        assert any(r["avoidP0"] > r["avoidHhi0"] for r in rows if r["sample"] == 7)
        for r in rows:
            want = direct(r["sample"], r["left"], r["right"], r["axis"])
            for k in DRIVER["COUNTS"]:
                assert r[k] == want[k], (r, k, want[k])
    print(
        f"All {len(rows)} finite records match direct site-graph and crossing-address enumeration."
    )


if __name__ == "__main__":
    main()
