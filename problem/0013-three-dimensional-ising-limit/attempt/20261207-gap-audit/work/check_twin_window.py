"""Enumerate a cube for the swap identity, or summarize raw independent chains."""
import argparse
import csv
import itertools
import math
from collections import defaultdict
from functools import cache
from statistics import mean
from pathlib import Path


def exact_cube(beta=.221654626):
    # Four hard sites, two per support. The physical seam is between z=0 and 1.
    a, b = {0, 1}, {6, 7}
    edges = [(i, i ^ bit) for i in range(8) for bit in (1, 2, 4) if not i & bit]
    states = list(itertools.product((-1, 1), repeat=8))
    def boltzmann(spin, seam):
        return math.exp(beta * sum(spin[u]*spin[v] for u,v in edges
                                   if seam or u//4 == v//4))
    weights = [boltzmann(s, True) for s in states]
    cut_weights = [boltzmann(s, False) for s in states]
    hard_a = [all(s[i]==1 for i in a) for s in states]
    hard_b = [all(s[i]==1 for i in b) for s in states]
    hard = [i for i in range(len(states)) if hard_a[i] and hard_b[i]]
    z, z_h = sum(weights), sum(weights[i] for i in hard)
    prob_a = sum(v for v, ok in zip(weights,hard_a) if ok) / z
    prob_b = sum(v for v, ok in zip(weights,hard_b) if ok) / z
    gamma = math.log(z_h / (z*prob_a*prob_b))
    prob_open = -math.expm1(-4*beta)

    @cache
    def connect(enabled):
        eligible = [edges[j] for j in range(len(edges)) if enabled & (1 << j)]
        prob = 0.
        for mask in range(1 << len(eligible)):
            active = [(u,v) for j,(u,v) in enumerate(eligible) if mask & (1 << j)]
            visited = set(a)
            for _ in range(7):
                for u,v in active:
                    if u in visited or v in visited: visited.update((u,v))
            if visited.intersection(b):
                n = mask.bit_count()
                prob += prob_open**n * (1-prob_open)**(len(eligible)-n)
        return prob

    through = 0.
    for i,s in enumerate(states):
        for j in hard:
            t = states[j]
            enabled = sum(1 << q for q,(u,v) in enumerate(edges)
                          if s[u]!=t[u] and s[v]!=t[v] and s[u]==s[v])
            through += weights[i]*weights[j]*connect(enabled) / (z*z_h)
    assert abs(-math.log1p(-through)-gamma) < 1e-11
    def observable(s):
        ma, mb = (sum(s[i] for i in window)/len(window) for window in (a,b))
        return (ma+mb)**2, (ma+mb)**4, ma*mb
    obs = [observable(s) for s in states]
    v, m4, g = (sum(weight*row[i] for weight,row in zip(weights,obs))/z
                for i in range(3))
    v_cut = sum(weight * row[0] for weight,row in zip(cut_weights,obs))/sum(cut_weights)
    assert v-v_cut >= 2*g-1e-12 and 3*v*v-m4 >= 6*g*g/gamma-1e-12
    print(f"cube G={g:.9f} V={v:.9f} Vcut={v_cut:.9f} "
          f"Gamma={gamma:.9f} swap={-math.log1p(-through):.9f}")


def summarize(tables):
    groups = defaultdict(lambda: defaultdict(list))
    for path in tables:
        with Path(path).open() as source:
            for row in csv.DictReader(source,delimiter='\t'):
                groups[int(row['width'])][int(row['chain'])].append(row)
    def estimate(blocks):
        cols = ('Vsum','M4sum','Gsum','Vcutsum','crossings')
        # Equal chain weights keep chain deletion symmetric across run lengths.
        chainsums = [[sum(float(r[col]) for r in rows) / sum(int(r['sweeps']) for r in rows)
                      for col in cols] for rows in blocks]
        v,m4,g,cut,hits = map(mean,zip(*chainsums))
        gamma = -math.log1p(-hits)
        d = 3-m4/v**2
        return (g,v,3*v*v-m4,cut,(v-cut)/v,g/v,gamma,d,6*(g/v)**2/gamma)
    print("W\tsweeps\tG\tV\tU\tVcut\tdelta_over_V\tG_over_V\tGamma\td\tbound")
    for w,chains in sorted(groups.items()):
        ids = sorted(chains)
        rows = [r for c in ids for r in chains[c]]
        full = estimate([chains[c] for c in ids])
        omit = [estimate([chains[c] for c in ids if c!=j]) for j in ids]
        errors = [math.sqrt((len(ids)-1)/len(ids)*sum((z-mean(vec))**2 for z in vec))
                  for vec in zip(*omit)]
        print(w,sum(int(r['sweeps']) for r in rows),
              *(f"{x:.8g}({s:.3g})" for x,s in zip(full,errors)),sep='\t')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table",nargs='*')
    args = parser.parse_args()
    if args.table: summarize(args.table)
    else: exact_cube()
