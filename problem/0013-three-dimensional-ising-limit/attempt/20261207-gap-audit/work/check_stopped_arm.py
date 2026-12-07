"""Exact inverse multiplicity after one or two adaptive odd-trail queries."""
from collections import Counter
from fractions import Fraction
from itertools import product

a = (0,1,2,3)
edges = ((0,4),(1,4),(2,4),(3,4),(0,1))
units = (0,1,2,3,4,1,0,2,2)
D = {0,1,2,4}
incident = [[e for e,(s,t) in enumerate(edges) if v in (s,t)] for v in range(5)]

def reach(n, start, colors, killed):
    reached = {start}
    queue = [start]
    for v in queue:
        for e in incident[v]:
            if e in killed or not any(n[e][c] for c in colors):
                continue
            w = sum(edges[e])-v
            if w not in reached:
                queue.append(w)
                reached.add(w)
    return reached

def step(n, v, c, killed):
    for e in incident[v]:
        if e not in killed:
            killed.add(e)
            if n[e][c] % 2:
                return sum(edges[e])-v
    return None

def trace(n, j, k, l, mode):
    killed = [set(), set()]
    pos, color = [a[0],a[k]], [0,k]
    if mode == 2:
        trail = [{v} for v in pos]
        run = [True,True]
        hit = pos[0] == pos[1] and pos[0] in D
        turn = 0
        while not hit and any(run):
            if run[turn]:
                w = step(n,pos[turn],color[turn],killed[turn])
                if w is None:
                    run[turn] = False
                else:
                    pos[turn] = w
                    trail[turn].add(w)
                    hit = w in D and w in trail[1-turn]
            turn = 1-turn
    else:
        target = reach(n,a[l],(k,l),set())
        if mode == 1:
            target &= D
        v = a[0]
        while v is not None and v not in target:
            v = step(n,v,0,killed[0])
        hit = v is not None
    if not hit:
        return set()
    return D & reach(n,a[j],(0,j),killed[0]) & reach(n,a[l],(k,l),killed[1])

def defect(x,y):
    return (1 << x) ^ (1 << y)

def main():
    origin = {tuple(defect(a[i],x) for i in range(4)):x for x in D}
    roles = [(1,2,3),(2,1,3),(3,1,2)]
    paired = []
    for j,k,l in roles:
        s = [0]*4
        s[0] = defect(a[0],a[j])
        s[k] = defect(a[k],a[l])
        paired.append(tuple(s))
    before, after = Counter(), Counter()
    for assignment in product(range(4),repeat=len(units)):
        bd = [0]*4
        for c,e in zip(assignment,units):
            bd[c] ^= defect(*edges[e])
        bd = tuple(bd)
        if bd not in origin and bd not in paired:
            continue
        n = [[0]*4 for _ in edges]
        for c,e in zip(assignment,units):
            n[e][c] += 1
        successes = 0
        for p,(j,k,l) in enumerate(roles):
            if bd not in origin and bd != paired[p]:
                continue
            for mode in range(3):
                eligible = trace(n,j,k,l,mode)
                if bd in origin and origin[bd] in eligible:
                    before[p,mode] += Fraction(1,len(eligible))
                    successes += int(mode==0)
                if bd == paired[p] and eligible:
                    after[p,mode] += 1
        if bd in origin:
            assert successes >= 2
    assert len(before)==9 and before==after
    print('262144 labeled assignments, 3 pairings x 3 stopped searches; exact numerator counts',dict(after))

if __name__ == '__main__':
    main()
