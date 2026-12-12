"""Exact coefficient test of phase/pair.md (2), without a current sampler."""
from collections import Counter
from fractions import Fraction as R
from itertools import product, combinations_with_replacement
from math import factorial, prod

def evenpower(d, l):
    if d % 2:
        return 0
    if l == 0:
        return 1
    # Direct expansion of the interval density, independent of the path pairing.
    return sum(R((-1)**k, factorial(k)*factorial(l - 1 - k)*(d+2*k+1))
               for k in range(l))

def path_coefficient(links, n, marks, on_b):
    start, end = marks[:2]
    num = len(links)
    size = 1 + max(max(edge) for edge in links)
    def follow(here, left, visits):
        tally = 0
        if here == end:
            live = [v for v in range(size) if visits[v] == 0]
            d = Counter(marks[2:])
            for (a,b), m in zip(links, left):
                d[a] += m
                d[b] += m
            factor = prod(evenpower(d[a], visits[a]) for a in range(size))
            if factor:
                for eps in product([-1,1], repeat=len(live)):
                    col = dict(zip(live,eps))
                    color_weight = prod(col.get(t,1) for t in on_b)
                    edge_weight = prod(R((1 + col.get(a,1)*col.get(b,1))**m, factorial(m))
                                       for (a,b),m in zip(links,left))
                    tally += factor * color_weight * edge_weight / 2**len(live)
        for index in range(num):
            edge = links[index]
            if left[index] == 0 or here not in edge:
                continue
            other = sum(edge) - here
            left[index] -= 1
            visits[other] += 1
            tally += follow(other,left,visits)
            visits[other] -= 1
            left[index] += 1
        return tally
    return follow(start,list(n),Counter([start]))

def paired_coefficient(links, n, marks, on_b):
    # Counting second-color edge subsets directly, without the component formula.
    size = 1 + max(max(edge) for edge in links)
    half = [[] for _ in range(size)]
    edge_list = [e for e,m in zip(links,n) for _ in range(m)]
    for idx,(a,b) in enumerate(edge_list):
        half[a].append(2*idx)
        half[b].append(2*idx+1)
    for idx,loc in enumerate(marks,1):
        half[loc].append(-idx)
    if any(len(row)%2 for row in half):
        return 0
    def trace(row,tip):
        nxt = row[tip]
        hit = 0
        for s in nxt:
            if s < 0:
                hit += int(s==-2)
                continue
            c = s^1
            rest = list(row)
            rest[tip] = list(nxt)
            rest[tip].remove(s)
            goal = edge_list[c//2][c%2]
            rest[goal] = list(rest[goal])
            rest[goal].remove(c)
            hit += trace(rest,goal)
        return hit / R(len(nxt))
    half[marks[0]].remove(-1)
    match = trace(half,marks[0])
    colors = 0
    for choices in product([False,True], repeat=len(edge_list)):
        parity = Counter(on_b)
        for k,e in zip(choices,edge_list):
            if k:
                parity.update(e)
        odd = sorted(a for a,c in parity.items() if c%2)
        allowed = ([] if len(on_b)%2==0 else [marks[0]])
        colors += (odd==allowed)
    # With odd D, the color count forced by D plus the first external root gives
    # the indicator of the parity condition away from the root component.
    return match * colors / prod(factorial(k) for k in n)

def check():
    count = active = 0
    for links, order in [([(0,1),(1,2),(2,0)],4),
                         ([(0,1),(1,2),(2,3),(3,0),(0,2)],2)]:
        size = 1 + max(max(edge) for edge in links)
        for n in product(range(order+1),repeat=len(links)):
            if sum(n)>8:
                continue
            parity = Counter(v for edge,k in zip(links,n) for v in edge for _ in range(k))
            for p in [0,2,4]:
                for extra in combinations_with_replacement(range(size),p):
                    for b in range(size):
                        marks = (0,b)+extra
                        if any(x%2 for x in (parity+Counter(marks)).values()):
                            continue
                        for k in range(len(extra)+1):
                            on_b = extra[:k]
                            x = path_coefficient(links,n,marks,on_b)
                            y = paired_coefficient(links,n,marks,on_b)
                            assert x==y, (links,n,marks,on_b,x,y)
                            count += 1
                            active += (x>0)
    print(f"{count} coefficients verified, including {active} positive terms")

if __name__ == "__main__":
    check()
