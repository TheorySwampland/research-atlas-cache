"""Check the signed four-window comparison by exact enumeration on a 3 x 2 x 2 cubic box."""
from fractions import Fraction
from itertools import product
from math import prod

SHAPE = (3, 2, 2)
POINTS = list(product(*[range(length) for length in SHAPE]))
EDGES = [(i, j) for i, x in enumerate(POINTS) for j, y in enumerate(POINTS[:i])
         if sum(abs(a-b) for a,b in zip(x,y)) == 1]
WINDOW = [POINTS.index(p) for p in ((0,0,0),(0,1,1),(2,0,1),(2,1,0))]
PAIRS = [(a, b) for a in range(4) for b in range(a+1,4)]
PARTITION = ((0,5),(1,4),(2,3))
SPINS = list(product((-1,1), repeat=len(POINTS)))
# Products of integer Boltzmann factors (10 + m sigma_u sigma_v) represent tanh(J)=m/10.
EDGE_ENERGY = [[s[a]*s[b] for a,b in EDGES] for s in SPINS]
MOMENTS = [[s[WINDOW[a]]*s[WINDOW[b]] for a,b in PAIRS] + [prod(s[i] for i in WINDOW)] for s in SPINS]


def moments(coupling):
    norm = 0
    sums = [0]*7
    for energies, obs in zip(EDGE_ENERGY,MOMENTS):
        w = prod(10 + c*sp for c,sp in zip(coupling,energies))
        norm += w
        for i,m in enumerate(obs):
            sums[i] += w*m
    means = [Fraction(m,norm) for m in sums]
    wick = sum(means[i]*means[j] for i,j in PARTITION)
    return wick, wick-means[-1]


def check_covariance(coupling):
    from functools import lru_cache
    weights = [prod(10 + c*sp for c, sp in zip(coupling, energies)) for energies in EDGE_ENERGY]
    norm = sum(weights)

    @lru_cache(maxsize=None)
    def moment(sites):
        return Fraction(sum(w * prod(s[i] for i in sites) for w, s in zip(weights, SPINS)), norm)

    def expect(sites):
        return moment(tuple(sorted(i for i in set(sites) if sites.count(i) % 2)))

    for external in (WINDOW[:2], WINDOW, [*WINDOW, WINDOW[1], 6]):
        for u, v in EDGES:
            cov = expect([*external, u, v]) - expect(external) * expect([u, v])
            bound = sum(expect([u, a]) * expect([v, *external[:i], *external[i+1:]])
                        for i, a in enumerate(external))
            assert 0 <= cov <= bound


def main():
    base = [2]*len(EDGES)
    edge_ids = [0,5,11,19]
    w0,k0 = moments(base)
    memo = {tuple(base):(w0,k0)}
    def read(j):
        key = tuple(j)
        if key not in memo:
            memo[key] = moments(key)
        return memo[key]
    for signs in product((-1,1), repeat=len(edge_ids)):
        signed = base.copy()
        for edge,s in zip(edge_ids,signs):
            signed[edge] += s
        wh,kh = read(signed)
        wp,kp = read([max(a,b) for a,b in zip(base,signed)])
        wm,km = read([min(a,b) for a,b in zip(base,signed)])
        assert km <= min(k0,kh) <= max(k0,kh) <= kp
        assert abs(kh-k0) <= wp-wm
        assert k0 >= kh - min(wp-w0,wh-wm)
    check_covariance(signed)
    print("Verified 16 signed profiles and the mixed-moment bond bound for 2, 4 and 6 labeled sources.")


if __name__ == "__main__":
    main()
