"""Check the halo union and labeled moment counts with an independent finite flood fill."""

import runpy
import subprocess
from collections import Counter
from functools import cache
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

DRIVER=runpy.run_path(str(Path(__file__).with_name("overlap-collar.py")))
L,W=32,8
S=W//2
CORE=(L-W)//2
PHYSICAL=tuple(product(range(L),repeat=3))
CORE_POINTS=tuple(product(range(CORE,CORE+W),repeat=3))
core_site={p:i for i,p in enumerate(CORE_POINTS)}
CHILD_LOW=tuple(tuple(CORE+S*b for b in bits) for bits in product((0,1),repeat=3))
CHILD_BOX=tuple((low,S) for low in CHILD_LOW)
CHILD_HALO=tuple((tuple(x-S//2 for x in low),W) for low in CHILD_LOW)
PARENT_BOX=((CORE-S,)*3,2*W)
UNION_BOX=((CORE-S//2,)*3,3*W//2)


def points(box):
    low,w=box
    return product(*(range(x,x+w) for x in low))


def neighbors(p):
    for axis in range(3):
        for step in (-1,1):
            yield tuple(x+(step if i==axis else 0) for i,x in enumerate(p))


def edges(box):
    members=set(points(box))
    return {(p,q) for p in members for q in neighbors(p) if p<q and q in members}


@cache
def spins(frame,c):
    if frame==0:
        return {p:sum(p)%2 for p in PHYSICAL}
    if frame==1:
        return dict.fromkeys(PHYSICAL,0)
    return {(x,y,z):int(((x+c)//3+y//5+(z+c)//7)%2==0) for x,y,z in PHYSICAL}


@cache
def labels(frame,c,box):
    field=spins(frame,c)
    pending=set(points(box))
    roots={}
    while pending:
        p=pending.pop()
        roots[p]=p
        todo=[p]
        while todo:
            q=todo.pop()
            for nxt in neighbors(q):
                if nxt in pending and field[nxt]==field[q]:
                    pending.remove(nxt)
                    roots[nxt]=p
                    todo.append(nxt)
    return roots


def joint(frame,a,b,box,core):
    left,right=(labels(frame,c,box) for c in (a,b))
    return {p:(left[p],right[p]) for p in points(core)}


def check(row):
    frame,a,b=(row[k] for k in ("sample","left","right"))
    expected={}
    chosen={}
    for c,boxes in (("free",CHILD_BOX),("halo",CHILD_HALO)):
        child_joints=[joint(frame,a,b,halo,child) for halo,child in zip(boxes,CHILD_BOX)]
        chosen[c]=[]
        h=0
        for i,part in enumerate(child_joints):
            counts=Counter(part.values())
            p=min(part,key=lambda p:(-counts[part[p]],p))
            n=counts[part[p]]
            chosen[c].append((p,n))
            expected[f"{c}_child{i}"]=n
            expected[f"{c}_rep{i}"]=core_site[p]
            h+=sum(m*m for m in counts.values())
        expected[f"{c}_child_square_sum"]=h
    for p,box in (("union",UNION_BOX),("parent",PARENT_BOX)):
        part=joint(frame,a,b,box,((CORE,)*3,W))
        counts=Counter(part.values())
        expected[f"{p}_max_square"]=max(counts.values())**2
        expected[f"{p}_square"]=sum(x*x for x in counts.values())
        expected[f"{p}_within"]=sum(sum(x*x for x in Counter(part[q] for q in points(child)).values()) for child in CHILD_BOX)
        for c,leaders in chosen.items():
            selected=Counter()
            for i,(rep,n) in enumerate(leaders):
                expected[f"{p}_{c}_anchor{i}"]=counts[part[rep]]
                selected[part[rep]]+=n
            expected[f"{p}_{c}_y1_square"]=max(selected.values())**2
            expected[f"{p}_{c}_oracle1_square"]=max(counts[label] for label in selected)**2
    assert all(expected[k]==row[k] for k in expected), [(k,v,row[k]) for k,v in expected.items() if v!=row[k]]


def main():
    assert set.union(*(edges(b) for b in CHILD_HALO))==edges(UNION_BOX)
    with TemporaryDirectory(prefix="overlap-collar-check-") as tmp:
        directory=Path(tmp)
        binary=DRIVER["build"](directory)
        native=DRIVER["BULK"]["build"](directory)
        files=[]
        for c in range(4):
            spin=directory/f"spins-{c}.bin"
            labels_path=directory/f"labels-{c}.bin"
            with spin.open("wb") as stream:
                for frame in range(3):
                    field=spins(frame,c)
                    stream.write(bytes(field[p] for p in PHYSICAL))
            subprocess.run([native,"sample",str(L),"3","400",spin,labels_path],input="1\n2\n3\n",text=True,check=True)
            files.extend((spin,labels_path))
        out=directory/"rows.csv"
        seeds="".join(f"{i}\n"*4 for i in (1,2,3))
        subprocess.run([binary,str(L),"3","400",out,*files],text=True,input=seeds,check=True)
        with out.open() as stream:
            rows=DRIVER["decode"](stream,L)
        assert len(rows)==18
        for row in rows:
            check(row)
    print("child halo edge union and all 18 finite moment records match independent calculations")


if __name__=="__main__":
    main()
