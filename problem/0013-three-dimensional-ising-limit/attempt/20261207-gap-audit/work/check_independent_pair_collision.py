"""Fixed-red conditional identity and three independent original currents."""

from fractions import Fraction as Q
from itertools import product
from math import lcm

from check_root_magnetic_loss import FULL, VERTICES, WINDOW, component, current_records, spin_moments


def main():
    moments = spin_moments(FULL)
    variance = moments[1]
    d = (3 * variance**2 - moments[2]) / variance**2
    sixth = (moments[3] - 15 * moments[2] * variance + 30 * variance**3) / variance**3
    loss = {root: 1 - spin_moments(FULL - root)[1] / variance
            for root in {frozenset(v for v in VERTICES if mask & (1 << v)) for mask in range(1, 8)}}
    records = current_records(FULL)
    vacuum = [(edges, w) for boundary, edges, w in records if not boundary]
    vacuum_total = sum(w for _, w in vacuum)
    sources = [(a, b, edges, WINDOW[a] * WINDOW[b] * w)
               for a, b in product(VERTICES, repeat=2)
               for boundary, edges, w in records if boundary == {a} ^ {b}]
    denominator = lcm(*(w.denominator for _, _, _, w in sources))
    weights = [int(w * denominator) for _, _, _, w in sources]
    total = sum(weights)
    connect = []
    rates = []
    for a, _, first, _ in sources:
        row = []
        for c, _, second, _ in sources:
            row.append(int(c in component(a, first | second)))
        connect.append(row)
        direct = Q(sum(w * found for w, found in zip(weights, row)), total)
        deleted = sum(w * loss[component(a, first | blue)] for blue, w in vacuum) / vacuum_total
        assert direct == deleted
        rates.append(direct)

    average = sum(w * p for w, p in zip(weights, rates)) / total
    square = sum(w * p**2 for w, p in zip(weights, rates)) / total
    assert average == d / 2 and square <= sixth / 12
    joint = 0
    counts = [0] * 4
    for i, wi in enumerate(weights):
        for j, wj in enumerate(weights):
            for k, wk in enumerate(weights):
                sample = wi * wj * wk
                a, b, c = connect[i][j], connect[i][k], connect[j][k]
                joint += sample * a * b
                counts[a + b + c] += sample
    assert Q(joint, total**3) == square
    mean_z = sum(Q(n * w, total**3) for n, w in enumerate(counts))
    var_z = sum(Q(n**2 * w, total**3) for n, w in enumerate(counts)) - mean_z**2
    assert mean_z == 3 * d / 2
    assert var_z == 3 * average * (1 - average) + 6 * (square - average**2)
    assert var_z <= mean_z + 6 * sixth / 12
    print(f"Fixed-red cases: {len(sources)}, all exact (ordered marks, zero/odd/positive-even edges)")
    print(f"Three-current configurations: {len(sources)**3}")
    print(f"P(C12) = {average}")
    print(f"P(C12 and C13) = {square}")
    print(f"kappa_6/12 = {sixth / 12}")
    print(f"Var(Z_3) = {var_z}")


if __name__ == "__main__":
    main()
