"""Integer-unit checks for the pair-report fiber and the Ising corridor example."""
from collections import Counter, defaultdict
from itertools import product
from math import atanh, ceil, log, prod


def check_fiber(masses):
    edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    units = [edge for edge, mass in enumerate(masses) for _ in range(mass)]
    counts = defaultdict(Counter)
    for labels in product(range(4), repeat=len(units)):
        colors = [[0] * 4 for _ in range(4)]
        defects = [1 << vertex for vertex in range(4)]
        for edge, color in zip(units, labels):
            colors[edge][color] += 1
            u, v = edges[edge]
            defects[color] ^= (1 << u) | (1 << v)
        if len(set(defects)) != 1 or defects[0].bit_count() != 1:
            continue
        report = tuple((n[0] + n[1], n[0] + n[2]) for n in colors)
        counts[report][defects[0].bit_length() - 1] += 1
    for report, actual in counts.items():
        defect, mobile = 1, [set() for _ in range(4)]
        for mass, (u, v), (first, second) in zip(masses, edges, report):
            lower = max(0, first + second - mass)
            upper = min(first, second)
            if lower < upper:
                mobile[u].add(v)
                mobile[v].add(u)
            if lower % 2:
                defect ^= (1 << u) | (1 << v)
        unseen, odd = set(range(4)), []
        while unseen:
            component = {unseen.pop()}
            stack = list(component)
            while stack:
                fresh = mobile[stack.pop()] & unseen
                unseen -= fresh
                component.update(fresh)
                stack.extend(fresh)
            if sum((defect >> u) & 1 for u in component) % 2:
                odd.append(component)
        assert odd == [set(actual)]
    nonuniform = sum(len(set(v.values())) > 1 for v in counts.values())
    multiple = sum(len(v) > 1 for v in counts.values())
    print('fiber', masses, 'distinct reports', len(counts), 'multiple', multiple,
          'nonuniform', nonuniform, 'colorings', sum(sum(q.values()) for q in counts.values()))
    return nonuniform


def corridor(s):
    length = 16 ** s
    leaves = 64 ** s
    twigs = length**2
    t = 0.5
    m = length // 2
    k = ceil(log(length) / atanh(0.25))
    q = ((1 - 0.25) / (1 + 0.25)) ** k
    # Avoid catastrophic cancellation in the effective long-segment correlation.
    arm = ((1 - q) / (1 + q)) ** length
    b = 2.0 ** (-6 * s)
    # Two branch vertices joined by one effective long segment; each branch
    # has two terminal hubs on long segments with the same correlation.
    mean2 = mean4 = total = 0
    for left, right, *hub in product((-1, 1), repeat=6):
        weight = (1 + arm * left * right)
        weight *= prod(1 + arm * parent * spin for parent, spin in zip(
            (left, left, right, right), hub))
        total += weight
        mean2 += sum(hub) ** 2 * weight
        mean4 += sum(hub) ** 4 * weight
    assert abs(total - 64) < 1e-10
    mean2 /= total
    mean4 /= total
    kappa_hub = mean4 - 3 * mean2 ** 2
    var = 4 * leaves * (1 - b ** 2) + (leaves * b) ** 2 * mean2
    kappa = (4 * leaves * (-2 + 8*b**2-6*b**4) + (leaves*b)**4*kappa_hub
             - 8*leaves**2*b**2*(1-b**2)*mean2)
    # A second conditional cumulant step attaches the n one-edge leaf clones.
    topvar = 4*leaves**2*(1-t*t)+(leaves*t)**2*var
    topkappa = (4*leaves**2*(-2+8*t*t-6*t**4)+(leaves*t)**4*kappa
                -8*leaves**2*t*t*(1-t*t)*var)
    g = topvar / (4*leaves**2)**2
    nominal = m*(1+twigs*t**4)
    t5 = 24 * nominal * (t*b)**4 * arm**6 / 4**4
    print(f'{length} {k} {m} {length**3*g**2:.10g} {t5/g**2:.10g} '
          f'{t5/(length**3*g**4):.10g} {2*t5/(nominal*g**2):.10g} {-topkappa/topvar**2:.10g}')


if __name__ == '__main__':
    assert sum(check_fiber(masses) for masses in ((2, 1, 2, 1), (4, 1, 2, 1))) > 0
    print('L k m L3G2 T5/G2 T5/(L3G4) separated_deficit full_deficit')
    for s in range(1, 6):
        corridor(s)
