"""Exact original-current check on every two-trace report of a six-site ladder."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, prod

from check_spine_corridor import Q, RHO

EDGES = [(0, 1), (2, 3), (4, 5), (0, 2), (2, 4), (1, 3), (3, 5)]
FULL = (1 << len(EDGES))-1
N = 6
ADJ = [[(i, a ^ b ^ v) for i, (a, b) in enumerate(EDGES) if a == v or b == v]
       for v in range(N)]


def explore(odd, a, b):
    v, retired, path = a, 0, 1 << a
    while v != b:
        for e, z in ADJ[v]:
            bit = 1 << e
            if retired & bit:
                continue
            retired |= bit
            if odd & bit:
                v = z
                path |= 1 << z
                break
        else:
            raise AssertionError('unfinished odd trail')
    return path, retired


def cluster(mask, a):
    vertices = 1 << a
    for _ in range(N):
        for e, (u, v) in enumerate(EDGES):
            both = (1 << u) | (1 << v)
            if mask & (1 << e) and vertices & both:
                vertices |= both
    return vertices


REACH = [[cluster(s, v) for v in range(N)] for s in range(FULL+1)]


def main():
    parity = defaultdict(list)
    for odd in range(FULL+1):
        boundary = 0
        for e, (u, v) in enumerate(EDGES):
            if odd >> e & 1:
                boundary ^= (1 << u) | (1 << v)
        parity[boundary].append(odd)

    def spin(domain, a, b):
        def part(odd_vertices):
            return sum(F(9, 41)**p.bit_count() for p in parity[odd_vertices] if p & ~domain == 0)
        return part((1 << a) ^ (1 << b))/part(0)

    def group(a, b):
        result = defaultdict(lambda:defaultdict(int))
        for p in parity[(1 << a) ^ (1 << b)]:
            report = explore(p, a, b)
            for s in range(FULL+1):
                if p & ~s == 0:
                    # Weights (empty,positive-even,odd)=(40,1,9) at e^J=5/4.
                    result[report][s] += 9**p.bit_count()*40**(len(EDGES)-s.bit_count())
        return result

    zero = group(0, 0)[1, 0]
    z0 = sum(zero.values())
    def augmented(s, a):
        return [sum(w for vac, w in zero.items() if REACH[s | vac][a] >> y & 1)
                for y in range(N)]

    red, blue = group(0, 4), group(1, 5)
    cached = [[augmented(s, a) for s in range(FULL+1)] for a in (0, 1)]
    for label, groups in enumerate((red, blue)):
        for (path, retired), values in groups.items():
            h = FULL ^ retired
            for y in range(N):
                if path >> y & 1:
                    continue
                phi = F(sum(w*cached[label][s][y] for s, w in values.items()),sum(values.values())*z0)
                flux = F()
                for e, (u, v) in enumerate(EDGES):
                    inside = [x for x in (u, v) if path >> x & 1]
                    if len(inside) != 1:
                        continue
                    w = inside[0]; z = u ^ v ^ w
                    flux += F(2,9)*spin(FULL, y, w)*spin(h, y, z)
                    if h >> e & 1:
                        flux += F(2,9)*spin(h, y, w)*spin(FULL, y, z)
                    else:
                        flux += RHO*spin(h, y, z)*spin(FULL, y, z)
                assert phi <= flux

    total_hits = total_mass = strict = reports = 0
    sections = [3 << (2*j) for j in range(3)]
    for (rp, _), rs in red.items():
        for (bp, _), bs in blue.items():
            cond_mass = sum(rs.values())*sum(bs.values())
            meet = sum(a*b for s, a in rs.items() for t, b in bs.items() if REACH[s|t][0]&2)
            lower = 1-prod(0 if rp & bp & sec else 1-Q for sec in sections)
            assert F(meet,cond_mass) >= lower
            n_tilt = [0]*4
            for s, a in rs.items():
                for t, b in bs.items():
                    bare = REACH[s][0] & REACH[t][1]
                    shared = sum(bool(bare & sec) for sec in sections)
                    n_tilt[shared] += a*b*sum(x*y for x, y in zip(cached[0][s], cached[1][t]))
            total = sum(n_tilt)
            assert F(total,cond_mass*z0*z0) >= sum(1 if rp & bp & sec else Q for sec in sections)
            for cut in range(4):
                tail = sum(F(comb(3,j))*Q**j*(1-Q)**(3-j) for j in range(cut,4))
                assert F(sum(n_tilt[cut:]),total) >= tail
            strict += (F(meet,cond_mass) > lower)
            reports += 1
            total_hits += meet
            total_mass += total
    za = sum(sum(d.values()) for d in red.values())
    zb = sum(sum(d.values()) for d in blue.values())
    u = spin(FULL,0,4)*spin(FULL,1,5)+spin(FULL,0,1)*spin(FULL,4,5)+spin(FULL,0,5)*spin(FULL,4,1)
    four = sum(F(9,41)**p.bit_count() for p in parity[51])/sum(F(9,41)**p.bit_count() for p in parity[0])
    u -= four
    t = sum(prod(spin(FULL,a,y) for a in (0,1,4,5)) for y in range(N))
    assert F(total_mass,z0**4)==t and F(2*total_hits,z0**2)==u
    print(f'{reports} paired trace reports, {strict} strict bare-connection bounds')
    print(f'{reports*4} planted bare-overlap tail inequalities; single-trace flux checked at all exterior sites')
    print(f'P(C)={F(total_hits,za*zb)}, u/T={u/t}')


if __name__ == '__main__':
    main()
