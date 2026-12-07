"""Exact spin sums, up to floating-point error, on a 2 x 2 x 4 free prism."""

from itertools import product
import numpy as np


def check(beta):
    sites = list(product(range(4), range(2), range(2)))
    index = {site: i for i, site in enumerate(sites)}
    edge = [
        (a, b)
        for i, a in enumerate(sites)
        for b in sites[i + 1 :]
        if sum(abs(x - y) for x, y in zip(a, b)) == 1
    ]
    roots = {(1, 0, 0), (2, 0, 0)}
    base = [(a, b) for a, b in edge if a not in roots and b not in roots]
    left = [e for e in edge if e not in base and (1, 0, 0) in e and (2, 0, 0) not in e]
    groups = [left, [e for e in edge if e not in base and e not in left]]
    spins = (1 - 2 * ((np.arange(1 << len(sites))[:, None] >> np.arange(len(sites))) & 1)).astype(np.int8)
    energy = lambda edges: sum(spins[:, index[a]] * spins[:, index[b]] for a, b in edges)
    cap = [i for i, s in enumerate(sites) if s[0] in (0, 3)]
    hard = (spins[:, cap] == 1).all(axis=1)
    windows = [spins[:, [i for i, s in enumerate(sites) if s[0] == z]].sum(axis=1) for z in (0, 3)]
    windows += [sum(windows)]

    def report(edges):
        weight = np.exp(beta * energy(edges))
        weight /= weight.sum()
        variance = np.array([np.dot(weight, f**2) for f in windows])
        deficit = 3 * variance**2 - np.array([np.dot(weight, f**4) for f in windows])
        return np.dot(weight, hard), variance, deficit

    domains = [base, base + left, edge]
    rows = [report(d) for d in domains]
    cost = np.log(rows[-1][0] / rows[0][0])
    var_bound = 0
    four_bound = 0
    continuous_var_bound = 0
    for stage in range(1, len(rows)):
        prev, new = rows[stage - 1], rows[stage]
        log_ratios = np.log(new[1] / prev[1])
        raw_four = 1.5 * (new[1] - prev[1]) ** 2 / new[2]
        var_bound += np.max(log_ratios)
        four_bound += np.max(raw_four)
        continuous_var_bound += np.max(log_ratios) / np.e
        assert np.log(new[0] / prev[0]) + 1e-12 >= max(np.max(raw_four), np.max(log_ratios) / np.e)
    fixed = np.max(np.log(rows[-1][1] / rows[0][1]))
    print(f"{beta:.5f} {cost:.8f} {four_bound:.8f} {continuous_var_bound:.8f} {fixed / np.e:.8f}")
    assert var_bound > fixed
    assert cost >= max(four_bound, continuous_var_bound)
    for j, group in enumerate(groups):
        seen = domains[j].copy()
        for e in group:
            prob, var, _ = report(seen)
            weight = np.exp(beta * energy(seen))
            weight /= weight.sum()
            key = energy([e])
            free_energy = np.dot(key, weight)
            wall_energy = np.dot(key * hard, weight) / prob
            cov = np.array([np.dot(key * f**2, weight) - free_energy * v for f, v in zip(windows, var)])
            assert np.all(wall_energy - free_energy + 1e-12 >= cov / (np.e * var))
            seen.append(e)


if __name__ == "__main__":
    print("beta hard_pressure fourth_bound var_bound fixed_var_bound")
    for beta in (0.18, 0.221654626, 0.36):
        check(beta)
