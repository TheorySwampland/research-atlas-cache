"""Check individual winners, one-sided sums, and Cartesian products on finite labels."""

from array import array
from collections import Counter
from itertools import product
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
DRIVER=runpy.run_path(str(HERE/"overlap-window.py"))
POINTS=tuple(product(range(8),repeat=3))


def fixture(frame,chain,scope):
    if frame==0:
        return list(range(len(POINTS)))
    if frame==1:
        return [0 for _ in POINTS]
    modulus=6 if scope=="cropped" else 3
    return [(x+2*y+(chain+1)*z)%modulus for x,y,z in POINTS]


def windows(axis):
    return ([i for i,p in enumerate(POINTS) if p[axis]<2],
            [i for i,p in enumerate(POINTS) if p[axis]>=6])


def direct_single(labels,axis):
    U,V=windows(axis)
    a,b=(Counter(labels[i] for i in subset) for subset in (U,V))
    score={label:a[label]*b[label] for label in set(labels)}
    first=max(range(len(labels)),key=lambda i:(score[labels[i]],-i))
    winner=labels[first]
    return {"R":sum(score.values()),"T":sum(q*q for q in score.values()),
            "H_U":sum(n*n for n in a.values()),"H_V":sum(n*n for n in b.values()),
            "X":score[winner],"winning_a":a[winner],"winning_b":b[winner],"label":winner,"first":first}


def direct_pair(left,right,axis):
    U,V=windows(axis)
    labels=list(zip(left,right))
    u,v=(Counter(labels[i] for i in window) for window in (U,V))
    w=Counter(labels)
    X,Y=(direct_single(part,axis)["label"] for part in (left,right))
    products={q:u[q]*v[q] for q in w}
    return {"square":sum(n*n for n in w.values()),
            "selected":u[X,Y]*v[X,Y],"best":max(products.values()),"total":sum(products.values()),
            "selected_a":u[X,Y],"selected_b":v[X,Y],
            "selected_left":sum(n for (a,b),n in products.items() if a==X),
            "selected_right":sum(n for (a,b),n in products.items() if b==Y)}


def main():
    with TemporaryDirectory(prefix="overlap-window-check-") as tmp:
        directory=Path(tmp)
        binary=DRIVER["build"](directory)
        cart=directory/"cartesian"
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic",
                        HERE/"overlap-window-cartesian.cpp","-o",cart],check=True)
        files=[]
        for chain in range(4):
            path=directory/f"labels-{chain}.bin"
            with path.open("wb") as stream:
                for frame in range(3):
                    for scope in DRIVER["SCOPES"]:
                        array("I",fixture(frame,chain,scope)).tofile(stream)
            files.append(path)
        single,pair,cartesian=(directory/f"{name}.csv" for name in ("single","pair","cartesian"))
        subprocess.run([binary,"16","3",single,pair,*files],check=True)
        with single.open() as stream:
            singles=DRIVER["decode"](stream,(*DRIVER["SINGLE_ID"],*DRIVER["SINGLE"]),16)
        with pair.open() as stream:
            pairs=DRIVER["decode"](stream,(*DRIVER["PAIR_ID"],*DRIVER["PAIR"]),16)
        assert len(singles)==72 and len(pairs)==108
        for r in singles:
            expected=direct_single(fixture(r["sample"],r["chain"],r["scope"]),r["axis"])
            assert all(r[k]==v for k,v in expected.items())
        for r in pairs:
            left,right=(fixture(r["sample"],r[k],r["scope"]) for k in ("left","right"))
            expected=direct_pair(left,right,r["axis"])
            assert all(r[k]==v for k,v in expected.items())
        chosen={(r["sample"],r["chain"],r["scope"],r["axis"]):r["label"] for r in singles}
        seeds="".join(f"{chosen[i,c,g,a]}\n" for i in range(3) for c in range(4)
                      for g in DRIVER["SCOPES"] for a in range(3))
        subprocess.run([cart,"16","3",cartesian,*files],input=seeds,text=True,check=True)
        with cartesian.open() as stream:
            matrix=DRIVER["decode"](stream,(*DRIVER["CARTESIAN_ID"],*DRIVER["CARTESIAN"]),16)
        assert len(matrix)==60
        for r in matrix:
            def selected(i,j):
                return direct_pair(fixture(i,r["left"],r["scope"]),fixture(j,r["right"],r["scope"]),r["axis"])["selected"]
            assert r["selected_sum"]==sum(selected(i,j) for i,j in product(range(3),repeat=2))
            assert r["aligned_sum"]==sum(selected(i,i) for i in range(3))
    print("72 single, 108 aligned, and 60 Cartesian finite records match direct enumeration")


if __name__=="__main__":
    main()
