"""Exact enumeration of a layered circuit and independent-current batch summary."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import numpy as np


def exact_circuit():
    # 0 is A, 5 is B. The gate (1,2) stays inside the first layer and is deleted.
    edges=[(0,5),(0,1),(0,1),(0,2),(1,5),(1,5),(1,3),(1,3),(2,3),(3,5),(3,5),(2,4),(4,5),(1,2)]
    p=F(1,4); q=lambda m:1-(1-p)**m
    steps=[[0],[1,2],[3,4]]
    count=lambda x,y:edges.count((x,y))
    values=[F(0)]*3
    for config in product((0,1),repeat=len(edges)):
        w=p**sum(config)*(1-p)**(len(edges)-sum(config))
        chosen=set(e for e,k in zip(edges,config) if k)
        active={0}
        for j,layer in enumerate(steps):
            if any((v,5) in chosen for v in active):
                for k in range(j,3): values[k]+=w
                break
            active={u for v,u in chosen if v in active and j+1<len(steps) and u in steps[j+1]}
    a={v:q(count(0,v)) for v in steps[1]}
    b={v:q(count(v,5)) for v in steps[1]}
    short=1-(1-q(count(0,5)))*np.prod([1-a[v]*b[v] for v in steps[1]])
    assert values[0]==q(1) and values[1]==short
    changed={v:a[v]*(1-b[v])/(1-a[v]*b[v]) for v in steps[1]}
    # Modified model chooses a nonempty forward subset, then contracts it.
    # Multiplying by that history's native nonempty probability at every step
    # cancels the denominator separately on each possible output.
    def transmit(wires,continuation):
        survival=1-np.prod([1-z for z in wires.values()])
        if not survival:return F(0)
        edited=F(0)
        for mask in product((0,1),repeat=len(wires)):
            if not any(mask): continue
            live=[v for v,h in zip(wires,mask) if h]
            prob=np.prod([t if h else 1-t for h,t in zip(mask,wires.values())])/survival
            edited+=prob*continuation(live)
        return survival*edited
    def rest(vs):
        prob={z:q(sum(count(v,z) for v in vs)) for z in [3,4]}
        return transmit(prob,lambda us:q(sum(count(v,5) for v in us)))
    paid=short+(1-short)*transmit(changed,rest)
    assert values[2]==paid>short
    print("one, two, all directed repairs on 2^14 configurations:",*values)


def summarize(a):
    h,h2=a[:,5:7].sum(axis=0)
    bare,one,two,forward,d1,d2,dlong=a[:,7:14].sum(axis=0)
    return np.array([h*h/h2,bare/h,1-dlong/h,one/h,two/h,forward/h,
                     (forward-two)/h,forward/(h-bare),(bare+forward)/h])


def report():
    p=Path(__file__).resolve().parents[1]/"output"/"graded-gate-batch.tsv"
    data=np.loadtxt(p)
    baseline=np.loadtxt(p.with_name("odd-meeting-batch.tsv"))
    old={(int(row[0]),int(row[1]),int(row[2])):row for row in baseline}
    for row in data[data[:,0]>=8]:
        native=old[tuple(map(int,row[:3]))]
        assert row[3]==native[3] and np.array_equal(row[5:7],native[5:7])
    for w in sorted(set(data[:,0])):
        a=data[data[:,0]==w]; v=summarize(a); es=[]
        for groups in (a[:,1],np.arange(len(a))):
            by=np.array([summarize(a[groups!=j]) for j in np.unique(groups)])
            es.append(np.sqrt(len(by)-1)*by.std(axis=0))
        err=np.maximum(*es)
        print(int(w)," ".join(f"{x:.6f}({y:.6f})" for x,y in zip(v,err)))


    spatial=np.loadtxt(p.with_name("graded-spatial-batch.tsv"))
    for r in spatial:
        n=old[tuple(map(int,r[:3]))]
        assert np.array_equal(r[5:7],n[5:7])
        assert abs(r[17]-n[10])<1e-13
        tolerance=1e-12*max(1,r[5])
        assert r[17]<=r[7]+tolerance and r[7]+r[10]<=r[5]+tolerance
        assert max(r[14],r[15],r[17])<=r[16]+tolerance
        assert r[16]<=r[5]+tolerance and 0<=r[18]<=r[5]+tolerance
        # The chord bound for a uniform plane, with the measured threshold t=2.
        p_bond=np.tanh(.221654626)**2
        plane_count=int(r[0])//4
        assert (1-(1-p_bond**2)**plane_count)*r[18]<=r[16]+tolerance
    for w in sorted(set(spatial[:,0])):
        a=spatial[spatial[:,0]==w]
        def prob(rows):
            s=rows.sum(axis=0)
            return np.r_[s[7],s[5]-s[13],s[7]+s[10],s[14:17],s[16]-s[17],s[18]]/s[5]
        es=[]
        for g in [a[:,1],np.arange(len(a))]:
            v=np.array([prob(a[g!=j]) for j in np.unique(g)])
            es.append(v.std(0)*np.sqrt(len(v)-1))
        print("middle",int(w)," ".join(f"{x:.6f}({e:.6f})" for x,e in zip(prob(a),np.maximum(*es))))


if __name__=="__main__":
    exact_circuit()
    report()
