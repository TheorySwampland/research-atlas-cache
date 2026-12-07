"""Exact rational check of the planted and cut current formulas for one rooted edit."""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product
from math import prod

N = 4
EDGES = ((0, 1), (1, 2), (2, 3), (3, 0), (0, 2))
EXP_J = (Q(5, 4), Q(6, 5), Q(7, 6), Q(4, 3), Q(8, 7))
F = (Q(1, 10), Q(3, 10), Q(2, 10), Q(4, 10))
R, Y = 0, 1

def bit(i):
    return 1 << i

def root_component(mask, start):
    vertices = bit(start)
    for _ in range(N-1):
        for i,(u,v) in enumerate(EDGES):
            uv = bit(u) | bit(v)
            if mask & bit(i) and vertices & uv:
                vertices |= uv
    return vertices

def current_support():
    # Sum multiplicities exactly as cosh(J)-1 and sinh(J).
    support = defaultdict(lambda: defaultdict(Q))
    for states in product(range(3), repeat=len(EDGES)):
        parity = 0
        mask = 0
        mass = Q(1)
        for i,((u,v),j,state) in enumerate(zip(EDGES,EXP_J,states)):
            if state:
                mask |= bit(i)
                if state == 1:
                    mass *= (j + 1/j)/2 - 1
                else:
                    mass *= (j - 1/j)/2
                    parity ^= bit(u) ^ bit(v)
        support[parity][mask] += mass
    return support

def magnetic(support, start):
    result = defaultdict(Q)
    for z, f in enumerate(F):
        for mask, value in support[bit(z)^bit(start)].items():
            result[mask] += f*value
    return result

def spin_average(removed, observable):
    numerator = denominator = Q()
    for s in product((-1,1), repeat=N):
        wt = prod(j**(s[u]*s[v]) for (u,v),j in zip(EDGES,EXP_J)
                  if not removed & (bit(u)|bit(v)))
        denominator += wt
        field = sum(f*sz for z,(f,sz) in enumerate(zip(F,s)) if not removed & bit(z))
        numerator += wt*observable(s, field)
    return numerator/denominator

def main():
    support = current_support()
    second = magnetic(support,Y)
    planted = magnetic(support,R)
    empty = support[0]
    comps = [root_component(mask,Y) for mask in range(1<<len(EDGES))]
    a = spin_average(0,lambda s,F: F*s[R])
    b = spin_average(0,lambda s,F: F*s[Y])
    m = spin_average(0,lambda s,F: s[R]*s[Y])
    v = spin_average(0,lambda s,F: F*F)
    ell = spin_average(0,lambda s,F: F*F*s[R]*s[Y]) - m*v
    d = b-m*a
    visited = defaultdict(Q)
    for rest, mass in empty.items():
        for mask, value in second.items():
            visited[comps[rest|mask]] += mass*value
    q0 = sum(v for k,v in visited.items() if k & bit(R))/sum(visited.values())
    q1 = sum(w*v for rest,w in planted.items() for mask,v in second.items()
             if comps[rest|mask] & bit(R))/(sum(planted.values())*sum(second.values()))
    assert q0 == m*a/b
    theta = (q1-q0)/(1-q0)
    assert theta == 1-ell/(2*a*d)
    avoid = {k:v for k,v in visited.items() if not k & bit(R)}
    loss = sum(w*(1-spin_average(k,lambda s,F: F*s[R])/a) for k,w in avoid.items())/sum(avoid.values())
    assert loss == theta and 0 < theta < 1
    print('baseline connection', float(q0), 'planted connection', float(q1),
          'cut relative magnetic loss', float(loss), 'exact', loss)

if __name__ == '__main__':
    main()
