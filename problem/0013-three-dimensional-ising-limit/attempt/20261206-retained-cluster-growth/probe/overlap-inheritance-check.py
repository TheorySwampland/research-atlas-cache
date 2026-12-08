"""Check child ranking and parent aggregation against a direct finite flood fill."""

import runpy
import subprocess
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
from tempfile import TemporaryDirectory

DRIVER = runpy.run_path(str(Path(__file__).with_name("overlap-inheritance.py")))
L = 16
ALL = set(product(range(L), repeat=3))
WIN = sorted(p for p in ALL if all(4 <= x < 12 for x in p))


def child(p):
    x, y, z = p
    return 4*(x >= 8)+2*(y >= 8)+(z >= 8)


def field(frame, chain):
    if frame == 0:
        return {p: sum(p) % 2 for p in ALL}
    if frame == 1:
        return dict.fromkeys(ALL, 0)
    return {(x,y,z): int(((x+chain)//3 + y//4 + (z+chain)//5) % 2 == 0) for x,y,z in ALL}


def labels(spins, region, seams):
    unseen = set(region)
    roots = {}
    for seed in sorted(region):
        if seed not in unseen:
            continue
        unseen.remove(seed)
        stack = [seed]
        roots[seed] = seed
        while stack:
            p = stack.pop()
            for axis in range(3):
                for step in (-1,1):
                    q = tuple(x+(step if i == axis else 0) for i,x in enumerate(p))
                    if q in unseen and spins[p] == spins[q] and (seams or child(p) == child(q)):
                        roots[q] = seed
                        unseen.remove(q)
                        stack.append(q)
    return roots


def triples(groups):
    return sum(6*a*b*c for children in groups for a,b,c in combinations(children,3))


def parent_hist(labels, sources):
    counts = defaultdict(lambda: [0]*8)
    for first, amount in sources:
        counts[labels[0][first],labels[1][first]][child(first)] += amount
    return counts


def reference(left, right):
    isolated = [labels(spins, WIN, False) for spins in (left,right)]
    native = [labels(spins, WIN, True) for spins in (left,right)]
    full = [labels(spins, ALL, True) for spins in (left,right)]
    candidates = defaultdict(list)
    for p in WIN:
        candidates[isolated[0][p],isolated[1][p]].append(p)
    ranks = [[] for _ in range(8)]
    for points in candidates.values():
        ranks[child(points[0])].append((points[0],len(points)))
    for group in ranks:
        group.sort(key=lambda pair: (-pair[1],pair[0]))
    result = {f"child{i}_max": group[0][1] for i,group in enumerate(ranks)}
    result["baseline"] = sum(group[0][1]**2 for group in ranks)
    for scope,parent in zip(DRIVER["SCOPES"], (native,native,full)):
        groups = parent_hist(parent, ((p,1) for p in WIN))
        sizes = [sum(values) for values in groups.values()]
        result |= {f"{scope}_{name}": value for name,value in zip(DRIVER["PARENT"],
            (max(sizes)**2,sum(n*n for n in sizes),sum(v*v for values in groups.values() for v in values),
             triples(groups.values())))}
        def complete(p):
            return sum(groups[parent[0][p],parent[1][p]])
        for i, group in enumerate(ranks):
            result[f"{scope}_anchor{i}_mass"] = complete(group[0][0])
        for k in (1,4):
            result[f"{scope}_oracle{k}_square"] = max(complete(p) for group in ranks for p, _ in group[:k])**2
        for k in DRIVER["RANKS"]:
            marked = [candidate for group in ranks for candidate in group[:k]]
            counts = parent_hist(parent, marked)
            by_cluster = defaultdict(list)
            for point, mass in marked:
                by_cluster[parent[0][point],parent[1][point]].append((point,mass))
            winning = min(by_cluster, key=lambda root: (-sum(counts[root]), min(by_cluster[root])))
            result |= {f"{scope}_{name}{k}": value for name,value in zip(DRIVER["PICKED"],
                (sum(counts[winning])**2, sum(m*m for _,m in by_cluster[winning]),
                 sum(v > 0 for v in counts[winning]), triples(counts.values())))}
    return result


def main():
    with TemporaryDirectory(prefix="overlap-inheritance-check-") as tmp:
        directory = Path(tmp)
        binary = DRIVER["build"](directory)
        native = DRIVER["BULK"]["build"](directory)
        files = []
        for chain in range(4):
            spins, partitions = (directory/f"{name}-{chain}.bin" for name in ("spins","labels"))
            with spins.open("wb") as stream:
                for frame in range(3):
                    sample = field(frame,chain)
                    stream.write(bytes(sample[p] for p in sorted(ALL)))
            # At this beta every equal-spin edge is open, so a direct flood fill applies.
            subprocess.run([native,"sample",str(L),"3","400",spins,partitions],input="1\n2\n3\n",text=True,check=True)
            files.extend((spins,partitions))
        raw = directory/"finite.csv"
        seeds = "".join(f"{frame}\n"*4 for frame in (1,2,3))
        subprocess.run([binary,str(L),"3","400",raw,*files],input=seeds,text=True,check=True)
        with raw.open() as stream:
            rows = DRIVER["decode"](stream,L)
        assert len(rows) == 18
        for row in rows:
            frame,left,right = (row[k] for k in ("sample","left","right"))
            for name, expected in reference(field(frame,left),field(frame,right)).items():
                assert row[name] == expected, (frame,left,right,name,row[name],expected)
    print("18 finite rank records match direct flood fill")


if __name__ == "__main__":
    main()
