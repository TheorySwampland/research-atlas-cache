"""Exact fixed-red six-point remainder and red/blue empty batches on the free triangle."""

from collections import defaultdict
from fractions import Fraction as Q
from itertools import product

from check_root_magnetic_loss import FULL, VERTICES, WINDOW, component, current_records, spin_moments


def main():
    records = current_records(FULL)
    vacuum = [(edges, w) for sources, edges, w in records if not sources]
    vac_total = sum(w for _, w in vacuum)
    grouped = defaultdict(Q)
    for a, b in product(VERTICES, repeat=2):
        for boundary, edges, w in records:
            if boundary == {a} ^ {b}:
                grouped[a, frozenset(edges)] += w * WINDOW[a] * WINDOW[b]
    total = sum(grouped.values())
    states = list(grouped)
    weight = [grouped[z] / total for z in states]
    host = spin_moments(FULL)
    variance = host[1]
    d = 3 - host[2] / variance**2
    sixth = host[3] / variance**3 - 15 * host[2] / variance**2 + 30
    deleted = {}
    for mask in range(1, 8):
        root = frozenset(z for z in VERTICES if mask & (1 << z))
        moments = spin_moments(FULL - root)
        deleted[root] = (1 - moments[1] / variance, (3 * moments[1]**2 - moments[2]) / variance**2)
    ep2 = Q(0)
    residual = Q(0)
    posterior = Q(0)
    failures = []
    rates = []
    for wi, (a, red) in zip(weight, states):
        compatible = sum(1 << j for j, (c, blue) in enumerate(states) if c not in component(a, red | blue))
        failures.append(compatible)
        rate = sum(w for j, w in enumerate(weight) if not compatible & (1 << j))
        rates.append(rate)
        ep2 += wi * rate**2
        conditional_var = Q(0)
        for blue, wv in vacuum:
            loss, fourth = deleted[component(a, red | blue)]
            conditional_var += (wv / vac_total) * (loss - rate)**2
            residual += wi * (wv / vac_total) * (d - fourth) / 6
        posterior += wi * conditional_var
    assert ep2 == sixth / 12 - residual - posterior
    assert min(residual, posterior) >= 0
    # A red record intersects the currently admissible subset of blue states.
    full_mask = (1 << len(states)) - 1
    mask_law = {full_mask: Q(1)}
    empty = {}
    for r in range(1, 6):
        new = defaultdict(Q)
        for mask, prob in mask_law.items():
            for allowed, wi in zip(failures, weight):
                new[mask & allowed] += prob * wi
        mask_law = new
        for b in range(1, 6):
            actual = sum(prob * sum(w for j, w in enumerate(weight) if mask & (1 << j))**b
                         for mask, prob in mask_law.items())
            lower = sum(w * (1 - p)**r for w, p in zip(weight, rates))**b
            assert lower <= actual
            empty[r, b] = actual
    assert all(value == empty[b, r] for (r, b), value in empty.items())
    print(f"{len(states)} native red states; exact six-point remainder and all 25 void inequalities verified.")
    print(f"2x2 all-empty probability = {empty[2, 2]}")
    print(f"Native two-hit probability = {ep2}")


if __name__ == "__main__":
    main()
