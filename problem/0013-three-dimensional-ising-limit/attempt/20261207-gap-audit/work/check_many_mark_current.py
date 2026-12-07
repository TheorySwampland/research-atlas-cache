"""Exact spin and two-current enumerations, including repeated labelled marks."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import comb, factorial, prod

# Edges carry tanh(J)=numerator/denominator.
EDGES = [(0, 1, 1, 3), (1, 2, 2, 5), (2, 3, 1, 2), (3, 0, 1, 4)]
SITE_WEIGHTS = (1, 2, 1, 3)


def spin_moments(maximum):
    sums = [0] * (maximum + 1)
    for spin in product((-1, 1), repeat=len(SITE_WEIGHTS)):
        weight = prod(q + a * spin[v] * spin[w] for v, w, a, q in EDGES)
        magnetization = sum(f * s for f, s in zip(SITE_WEIGHTS, spin))
        for n in range(maximum + 1):
            sums[n] += weight * magnetization**n
    return [Fraction(x, sums[0]) for x in sums]


def current_weights():
    weights = defaultdict(Counter)
    for reports in product(range(5), repeat=len(EDGES)):
        red = blue = 0
        weight = 1
        components = list(range(len(SITE_WEIGHTS)))
        for report, (v, w, a, q) in zip(reports, EDGES):
            # closed even/even; occupied even/even; odd/even; even/odd; odd/odd
            weight *= (q*q-a*a, a*a, a*q, a*q, a*a)[report]
            boundary = (1 << v) | (1 << w)
            if report in (2, 4):
                red ^= boundary
            if report in (3, 4):
                blue ^= boundary
            if report:
                old, new = components[w], components[v]
                components = [new if c == old else c for c in components]
        if blue == 0:
            weights[red][tuple(components)] += weight
    return weights


def enumerate_marks(k, weights):
    sums = Counter()
    for n0 in range(2*k+1):
        for n1 in range(2*k-n0+1):
            for n2 in range(2*k-n0-n1+1):
                counts = (n0, n1, n2, 2*k-n0-n1-n2)
                source = sum((n % 2) << i for i, n in enumerate(counts))
                label_weight = factorial(2*k) // prod(factorial(n) for n in counts)
                label_weight *= prod(f**n for f, n in zip(SITE_WEIGHTS, counts))
                for graph, mass in weights[source].items():
                    occupancies = Counter()
                    for component, n in zip(graph, counts):
                        if n:
                            occupancies[component] += n
                    assert all(n % 2 == 0 for n in occupancies.values())
                    loss = k-len(occupancies)
                    pairs = sum((n//2)*(n//2-1) for n in occupancies.values())
                    weight = mass * label_weight
                    sums['weight'] += weight
                    sums['energy'] += pairs * weight
                    sums['exponential'] += 2**loss * weight
                    sums['merged'] += int(loss > 0) * weight
    return {key: Fraction(value, sums['weight']) for key, value in sums.items()}


def main():
    moments = spin_moments(12)
    weights = current_weights()
    defect = 3 - moments[4]/moments[2]**2
    print('k\tP(some four marks)\tE(sum j(j-1))\tE(2^L)')
    for k in range(2, 7):
        data = enumerate_marks(k, weights)
        pair_ratio = (2*k-1)*moments[2]*moments[2*k-2]/moments[2*k]
        assert data['energy'] == Fraction(k, 2)*(pair_ratio-1)
        split = sum(comb(2*k, 2*i)*moments[2*i]*moments[2*k-2*i]
                    for i in range(k+1))
        assert data['exponential'] == split/(2**k*moments[2*k])
        if k == 2:
            assert data['merged'] == defect/(2*(3-defect))
        print(k, *(f"{float(data[key]):.9f}" for key in
                    ('merged', 'energy', 'exponential')), sep='\t')


if __name__ == '__main__':
    main()
