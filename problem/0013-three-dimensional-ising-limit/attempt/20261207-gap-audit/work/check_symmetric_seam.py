"""Exact replica projection and chain jackknife for the one-window probe."""
from fractions import Fraction
from itertools import product
from math import sqrt
from pathlib import Path
from statistics import mean
import sys

from check_sewn_scale import activation, n, partial, rest, root, join


def check_trace():
    # Source masses have common denominator 9, which cancels in this test.
    mass = (1, 3, 0, 2, 3)
    exact = [0, 0, 0, 0]
    normalizer = 0
    for mask in range(1 << len(partial)):
        initial, base_weight = activation(root, partial, mask)
        anchors = {initial[u]: u for u in range(n)}
        pushed = [0]*n
        floating = {}
        for u, f in enumerate(mass):
            group = initial[n+u]
            if group in anchors:
                pushed[anchors[group]] += f
            else:
                floating[group] = floating.get(group, 0) + f
        for choice in range(1 << len(rest)):
            full, weight = activation(initial, rest, choice)
            weight *= base_weight * 2**len(set(full))
            normalizer += weight
            masses = {c: [0, 0] for c in full}
            for i, f in enumerate(mass):
                masses[full[i]][0] += f
                masses[full[i+n]][1] += f
            cross = sum(a*b for a,b in masses.values())
            projected = sum(mass[i]*pushed[j] for i,j in product(range(n), repeat=2)
                            if full[i] == full[j])
            assert cross == projected
            pure_second = sum(b*b for key, (_,b) in masses.items() if key not in full[:n])
            assert sum(v*v for v in floating.values()) == pure_second
            same = sum(a*a for a,b in masses.values())
            mixed = sum((a-b)**2 for key,(a,b) in masses.items() if key in full[:n] and key in full[n:])
            for j, value in enumerate((same,cross,pure_second,mixed)):
                exact[j] += weight*value
    same, cross, pure, mixed = [Fraction(v, normalizer) for v in exact]
    assert same-cross == pure+mixed/2
    print("Exact cross-layer projection and pure-component identity verified on every FK record.")


def check_original():
    # Two disconnected dimers, e^(2J)=2, f=1/4 at all four sites.
    # Enumerate both physical spins, CMR bonds, and the full ordinary FK layer.
    count = 4
    edges = [(0, 1), (2, 3)]
    vertices = tuple(range(count))
    total = [Fraction() for _ in range(6)]
    for a in product((-1, 1), repeat=count):
        for b in product((-1, 1), repeat=count):
            base = 2**sum((a[u]==a[v])+(b[u]==b[v]) for u,v in edges)
            blue_edges = [(u,v,Fraction(3,4)) for u,v in edges if a[u]==a[v] and b[u]==b[v]]
            fk_edges = [(u,v,Fraction(1,2)) for u,v in edges if b[u]==b[v]]
            for flags in product((0,1), repeat=len(blue_edges)+len(fk_edges)):
                blue = ordinary = vertices
                w = base
                for j, (bit, (u,v,p)) in enumerate(zip(flags,blue_edges+fk_edges)):
                    if bit:
                        if j < len(blue_edges): blue=join(blue,u,v)
                        else: ordinary=join(ordinary,u,v)
                    w *= p if bit else 1-p
                components = lambda state: [{i for i in vertices if state[i]==k} for k in set(state)]
                active = [(k,Fraction(len(k),count)**2) for k in components(blue)]
                S = sum(x for _,x in active)
                raw = S*S-sum(x*x for _,x in active)
                magnetization = Fraction(sum(a),count)
                separated = soft = 0
                for k,x in active:
                    for c in components(ordinary):
                        if k & c: continue
                        touch = [(u,v) for i,j in edges for u,v in ((i,j),(j,i)) if u in k and v in c]
                        pair = x*Fraction(len(c),count)**2
                        if not touch: separated+=pair
                        eligible=sum(a[u]*b[u]!=a[v]*b[v] for u,v in touch)
                        soft+=pair*Fraction(1,2)**eligible
                for j,x in enumerate((1,S,raw,separated,soft,magnetization**4)):
                    total[j]+=w*x
    z,g,raw,far,soft,m4=total
    r,far,soft=[v*z/g**2 for v in (raw,far,soft)]
    p0=(m4*z/g**2-1)/2
    assert r==Fraction(19,32) and 2*r-far==Fraction(11,16)
    assert p0<=2*r-soft<=2*r-far<1<2*r
    print("Two dimers verified exactly. r =",r,"P0 =",p0,"contact upper =",2*r-soft,
          "remote upper =",2*r-far)

def native_statistics(rows):
    def values(samples):
        legs=[r[4]/r[3] for r in samples]
        den=mean(a*b for i,a in enumerate(legs) for j,b in enumerate(legs) if i!=j)
        r,p0,far,contact=[mean(row[i]/row[3] for row in samples)/den for i in (5,6,7,8)]
        return [r,p0,2*r-far,2*r-contact,far,contact]
    report(rows,values,["r","direct P0","remote upper","contact upper","remote credit","contact credit"])


def clearance_statistics(rows):
    def values(samples):
        legs=[r[4]/r[3] for r in samples]
        den=mean(a*b for i,a in enumerate(legs) for j,b in enumerate(legs) if i!=j)
        return [mean((2*row[5]-row[i])/row[3] for row in samples)/den
                for i in (6,8,9,10,11,12)]
    report(rows,values,["all pairs d>=2","Palm d>=2","Palm d>=W/32",
                        "Palm d>=W/16","Palm d>=W/8","Palm d>=W/4"])


def statistics(rows):
    def values(samples):
        s = [row[4]/row[3] for row in samples]
        den = mean(a*b for i,a in enumerate(s) for j,b in enumerate(s) if i!=j)
        r, native, same, cross, edited, projected, free, averaged, blind, far = [
            mean(row[i]/row[3] for row in samples)/den for i in range(5,15)]
        return [r, native, same+cross, free, edited, projected, edited+projected,
                2*edited-free, 2*r-free, 2*r-averaged, 2*r-blind, 2*r-far]
    report(rows,values,["r","direct P0","true projected P0","pure credit","edited same",
                        "edited cross","joint upper","credited edited","credited physical",
                        "integrated credit test","all touch cost test","distance >=2 test"])


def report(rows,values,labels):
    full = values(rows)
    deleted = [values(rows[:i]+rows[i+1:]) for i in range(len(rows))]
    for label, center, resampled in zip(labels, full, zip(*deleted)):
        se = sqrt((len(rows)-1)/len(rows)*sum((v-mean(resampled))**2 for v in resampled))
        print(f"  {label:20} {center:.5f} ({se:.5f})")


if __name__ == "__main__":
    check_trace()
    check_original()
    if len(sys.argv)>1:
        rows = [list(map(float, line.split())) for line in Path(sys.argv[1]).read_text().splitlines()
                if line.strip() and not line.startswith("#")]
        for width in sorted({int(row[0]) for row in rows}):
            print(width)
            group=[row for row in rows if row[0]==width]
            if len(group[0])==11: native_statistics(group)
            elif len(group[0])==13: clearance_statistics(group)
            else: statistics(group)
