"""One-sided parity gates on every five-site FK configuration and paired batch data."""
from itertools import combinations
from pathlib import Path
import numpy as np
from check_cycle_gate import component,parts,parity


def audit():
    n=5; x,y=0,4; edges=list(combinations(range(n),2))
    even=[m for m in range(1<<len(edges)) if parity(edges,m)==0]
    source=[m for m in range(1<<len(edges)) if parity(edges,m)==(1<<x)^(1<<y)]
    cases=improved=0
    for graph in range(1<<len(edges)):
        law=[m for m in source if m&graph==m]
        if not law:continue
        for a in range(0,16,2):
            via=lambda m,deleted:bool(component(edges,m,x,deleted)&(1<<y))
            if not via(graph,a):continue
            b=(1<<x)|(1<<y)
            for v in range(1,n-1):
                if not a&(1<<v) and not via(graph,a|(1<<v)):b|=1<<v
            ga=gb=bridges=contacts=0
            for i,(u,v) in enumerate(edges):
                bit=1<<i
                if not graph&bit:continue
                ends=(1<<u)|(1<<v)
                if not ends&a:
                    ga|=bit
                    if not via(graph^bit,a):bridges|=bit
                if not ends&b:gb|=bit
                if ends&a and ends&b:contacts|=bit
            def nullity(m):return m.bit_count()-n+parts(edges,m,n)
            gates=bridges|contacts
            rank=gates.bit_count()+parts(edges,graph,n)-parts(edges,graph&~gates,n)
            mixed=nullity(graph)-nullity(ga)-nullity(gb)+nullity(ga&gb)
            assert mixed>=rank
            ref=next(m for m in law if ga&m==m)
            allowed={ref^e^f for e in even if e&ga==e for f in even if f&gb==f}
            coord={m for m in law if m&gates==bridges}
            avoiding={m for m in law if not component(edges,m,x)&a}
            assert avoiding<=allowed<=coord
            assert len(allowed)*(1<<mixed)==len(coord)*(1<<rank)==len(law)
            cases+=1;improved+=mixed>rank
    assert improved>0
    print(f"{cases} connected punctured graphs and targets, mixed rank strictly larger in {improved}")


def statistics(rows):
    s=np.sum(rows,axis=0)
    return s[[7,8,14,15,16,17,11]]/s[5]


def measurement():
    out=Path(__file__).resolve().parents[1]/"output"
    data=np.loadtxt(out/"contact-gate-batch.tsv")
    prior=np.loadtxt(out/"cycle-gate-batch.tsv",skiprows=1)
    original={tuple(row[:5]):row for row in prior}
    for row in data:
        old=original[tuple(row[:5])]
        assert np.array_equal(row[[5,6,7,11]],old[[5,6,10,15]])
        assert row[7]<=row[8]+1e-13 and row[8]<=row[14]+1e-13
        assert row[12]<=row[11]+1e-13
        assert np.allclose([row[8]-row[7],row[14]-row[7],row[14]-row[8]],row[[9,15,16]])
    for w in sorted(set(data[:,0])):
        a=data[data[:,0]==w];v=statistics(a);errors=[]
        for groups in (a[:,1],np.arange(len(a))):
            k=np.array([statistics(a[groups!=i]) for i in np.unique(groups)])
            errors.append(k.std(axis=0)*np.sqrt(len(k)-1))
        print(int(w)," ".join(f"{x:.6f}({e:.6f})" for x,e in zip(v,np.maximum(*errors))))


if __name__=="__main__":
    audit()
    measurement()
