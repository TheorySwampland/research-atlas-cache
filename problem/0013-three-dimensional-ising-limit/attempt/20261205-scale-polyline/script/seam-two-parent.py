"""Enumerate the variance-preserving one- and two-parent policies on the periodic 2³ cube."""

import json
from collections import Counter
from dataclasses import dataclass
from itertools import combinations, product
from math import atanh, exp, expm1, fsum, hypot, log, sqrt, tanh


BETA = 0.22
ORDER = (3, 5, 6, 7, 1, 2, 4, 0)
WINDOW = (0, 3, 5, 6)
PAIR = tuple(combinations(WINDOW, 2))
PAIRING = ((0, 5), (1, 4), (2, 3))
ACTIVE = tuple(sum(1 << i for i in ORDER[d:]) for d in range(len(ORDER)))
CONFIG = tuple(
    tuple(c for c in range(0, 1 << len(ORDER), 2) if c & active == c)
    for active in ACTIVE
)  # Fix the last spin (site 0) by evenness.
TOLERANCE = 2e-12


@dataclass
class Kernel:
    z: int
    linear: tuple[tuple[int, float], ...]


@dataclass
class State:
    coupling: list[list[float]]
    law: dict[int, float]
    observable: tuple[dict[int, float], ...]  # Original Y², six raw pairs, raw quartet.
    kernel: tuple[Kernel, ...] = ()
    mass: float = 1.0
    report: int = 0


def spin(config: int, monomial: int) -> int:
    return 1 - 2 * ((config & monomial).bit_count() % 2)


def set_bond(coupling: list[list[float]], i: int, j: int, strength: float) -> None:
    coupling[i][j] = coupling[j][i] = strength


def gibbs_law(coupling: list[list[float]], depth: int) -> dict[int, float]:
    edges = tuple(
        ((1 << i) | (1 << j), coupling[i][j])
        for i, j in combinations(ORDER[depth:], 2)
        if coupling[i][j] != 0
    )
    weight = {
        c: exp(fsum(strength * spin(c, edge) for edge, strength in edges))
        for c in CONFIG[depth]
    }
    partition = fsum(weight.values())
    return {c: value / partition for c, value in weight.items()}


def expect(law: dict[int, float], polynomial: dict[int, float]) -> float:
    return fsum(
        weight * fsum(coef * spin(c, monomial) for monomial, coef in polynomial.items())
        for c, weight in law.items()
    )


def native() -> tuple[State, float]:
    coupling = [[0.0] * len(ORDER) for _ in ORDER]
    for i in ORDER:
        for axis in (1, 2, 4):
            set_bond(coupling, i, i ^ axis, 2 * BETA)  # two periodic bonds per pair
    law = gibbs_law(coupling, 0)
    raw_square = {0: 4.0, **{(1 << i) | (1 << j): 2.0 for i, j in PAIR}}
    variance = expect(law, raw_square)
    observable = (
        {mask: coef / variance for mask, coef in raw_square.items()},
        *({(1 << i) | (1 << j): 1.0} for i, j in PAIR),
        {sum(1 << i for i in WINDOW): 1.0},
    )
    return State(coupling, law, observable), variance


def project(polynomial: dict[int, float], kernel: Kernel) -> dict[int, float]:
    result = {}
    z_bit = 1 << kernel.z
    for mask, coef in polynomial.items():
        if mask & z_bit:
            for parent, weight in kernel.linear:
                target = mask ^ z_bit ^ (1 << parent)
                result[target] = result.get(target, 0.0) + coef * weight
        else:
            result[mask] = result.get(mask, 0.0) + coef
    return result


def eliminate(state: State, depth: int, neighbors: list[int], audit: dict) -> State:
    z = ORDER[depth]
    coupling = [row[:] for row in state.coupling]
    arms = tuple((i, coupling[z][i]) for i in neighbors)
    for i, _ in arms:
        set_bond(coupling, z, i, 0.0)
    linear = tuple((i, tanh(strength)) for i, strength in arms)
    if len(arms) == 2:
        (x, jx), (y, jy) = arms
        fill = atanh(tanh(jx) * tanh(jy))
        set_bond(coupling, x, y, coupling[x][y] + fill)
        same, opposite = tanh(jx + jy), tanh(jx - jy)
        linear = ((x, (same + opposite) / 2), (y, (same - opposite) / 2))
    kernel = Kernel(z, linear)

    # Sum out z directly to cross-check the filled Gibbs graph. Sources travel
    # through the same conditional kernel, with repeated spins canceled by XOR.
    law = {c: state.law[c] + state.law[c | (1 << z)] for c in CONFIG[depth + 1]}
    gibbs = gibbs_law(coupling, depth + 1)
    audit["active_law"] = max(audit["active_law"], max(abs(law[c] - gibbs[c]) for c in law))
    observable = tuple(project(poly, kernel) for poly in state.observable)
    return State(coupling, law, observable, state.kernel + (kernel,), state.mass, state.report)


def endpoint(coupling: float, a: float, b: float) -> tuple[float, tuple[float, ...]]:
    # Same tilt as seam-balance-arm.cpp, with deletion of the arm with -a.
    a_fraction, b_fraction = a / (a + b), b / (a + b)
    e = exp(-4 * coupling)
    gap = -expm1(-4 * coupling)
    norm = hypot(b_fraction * gap, 2 * sqrt(e) * a_fraction)
    distance = gap / ((a + b) * (a_fraction * (1 + e) + norm))
    r = 4 * e * a_fraction / (b_fraction * gap + 2 * e * a_fraction + norm)
    return distance, (
        b_fraction * (2 - r) + a_fraction * r,
        2 - r,
        r,
        a_fraction * (2 - r) + b_fraction * r,
    )


def tilt(
    state: State, z: int, x: int, y: int, factor: tuple[float, ...], rho: float
) -> State:
    pp, pm, mp, mm = (log(weight) for weight in factor)
    dx = (pp + pm - mp - mm) / 4
    dy = (pp - pm + mp - mm) / 4
    fill = (pp - pm - mp + mm) / 4
    assert abs(state.coupling[z][y] + dy) < TOLERANCE and fill >= -TOLERANCE
    coupling = [row[:] for row in state.coupling]
    set_bond(coupling, z, x, coupling[z][x] + dx)
    set_bond(coupling, z, y, 0.0)
    set_bond(coupling, x, y, coupling[x][y] + max(0.0, fill))
    arm_x, arm_y = (1 << z) | (1 << x), (1 << z) | (1 << y)
    weight = {
        c: probability * factor[(1 - spin(c, arm_x)) + (1 - spin(c, arm_y)) // 2]
        for c, probability in state.law.items()
    }
    normalization = fsum(weight.values())
    law = {c: value / normalization for c, value in weight.items()}
    return State(
        coupling, law, state.observable, state.kernel, state.mass * rho * normalization,
        state.report + 1,
    )


def reduce(state: State, depth: int, limit: int, audit: dict):
    z = ORDER[depth]
    neighbors = [i for i in range(len(ORDER)) if state.coupling[z][i] > 0]
    if len(neighbors) <= limit:
        yield eliminate(state, depth, neighbors, audit)
        return

    # The original strongest and weakest responsive arms, in site order on ties.
    neighbors.sort(key=lambda i: state.coupling[z][i], reverse=True)
    square = state.observable[0]
    mean = expect(state.law, square)
    weighted_centered = {
        c: weight * (fsum(coef * spin(c, mask) for mask, coef in square.items()) - mean)
        for c, weight in state.law.items()
    }
    cov = {
        i: fsum(value * spin(c, (1 << z) | (1 << i)) for c, value in weighted_centered.items())
        for i in neighbors
    }
    if len(square) > 1:
        neighbors = [i for i in neighbors if cov[i] > 1e-12]
        if len(neighbors) < 2:
            raise ValueError("the fixed cube probe requires two resolved responses")
        x, y = neighbors[0], neighbors[-1]
        scale = max(cov[x], cov[y])
        a, b = cov[x] / scale, cov[y] / scale
    else:
        x, y = neighbors[0], neighbors[-1]
        a = b = 1.0
    plus, factor_plus = endpoint(state.coupling[z][y], a, b)
    minus, factor_minus = endpoint(state.coupling[z][x], b, a)
    rho = minus / (plus + minus)
    positive = tilt(state, z, x, y, factor_plus, rho)
    negative = tilt(state, z, y, x, factor_minus, 1 - rho)
    audit["variance"] = max(
        audit["variance"], abs(expect(positive.law, square) - 1),
        abs(expect(negative.law, square) - 1),
    )
    left, right = (
        [expect(child.law, polynomial) for polynomial in state.observable[1:7]]
        for child in (positive, negative)
    )
    diff = [a - b for a, b in zip(left, right)]
    relative_weight = positive.mass * negative.mass / state.mass
    for idx, (ij, kl) in enumerate(PAIRING):
        audit["split_raw_covariance"][idx] += relative_weight * diff[ij] * diff[kl]
    yield from reduce(positive, depth, limit, audit)
    yield from reduce(negative, depth, limit, audit)


def restore(state: State) -> dict[int, float]:
    law = state.law
    for kernel in reversed(state.kernel):
        upstream = {}
        for c, weight in law.items():
            mean = fsum(coef * spin(c, 1 << i) for i, coef in kernel.linear)
            upstream[c] = weight * (1 + mean) / 2
            upstream[c | (1 << kernel.z)] = weight * (1 - mean) / 2
        law = upstream
    return law


def measure(law: dict[int, float], root: State, variance: float) -> dict:
    two = [expect(law, poly) / variance for poly in root.observable[1:7]]
    four = expect(law, root.observable[-1]) / variance**2
    fourth_y = fsum(
        weight * fsum(spin(c, 1 << i) for i in WINDOW) ** 4
        for c, weight in law.items()
    ) / variance**2
    pairing = [two[i] * two[j] for i, j in PAIRING]

    # F=X1+X2, G=X3+X4. The cross-window endpoint law is two by two.
    corr = ((two[1], two[2]), (two[3], two[4]))
    m = fsum(value for row in corr for value in row)
    joint = [[value / m for value in row] for row in corr]
    row = [fsum(values) for values in joint]
    col = [fsum(values) for values in zip(*joint)]
    mutual = fsum(joint[i][j] * log(joint[i][j] / (row[i] * col[j]))
                  for i, j in product(range(2), repeat=2))
    overlap = fsum(
        min(joint[i][j] * joint[k][l], joint[i][l] * joint[k][j])
        for i, j, k, l in product(range(2), repeat=4)
    )
    return {
        "two": two,
        "four": four,
        "pairing": pairing,
        "k_distinct": fsum(pairing) - four,
        "variance": expect(law, root.observable[0]),
        "K_Y": 3 - fourth_y,
        "m_FG": m,
        "I": mutual,
        "O": overlap,
        "k_FFGG": 4 * (pairing[0] - four) + 2 * m**2,
        "2m2O": 2 * m**2 * overlap,
    }


def policy(root: State, original: dict, variance: float, limit: int) -> dict:
    audit = {"active_law": 0.0, "variance": 0.0, "split_raw_covariance": [0.0] * 3}
    live = [root]
    layer = []
    for depth, z in enumerate(ORDER[:-1]):
        live = [child for state in live for child in reduce(state, depth, limit, audit)]
        layer.append({
            "z": z,
            "branches": len(live),
            "E_report": fsum(state.mass * state.report for state in live),
        })

    restored = [restore(state) for state in live]
    statistics = [measure(law, root, variance) for law in restored]
    mass = fsum(state.mass for state in live)
    mixed_law = {
        c: fsum(state.mass * law[c] for state, law in zip(live, restored))
        for c in root.law
    }
    mass_by_report = Counter()
    projection_error = 0.0
    for state, law in zip(live, restored):
        mass_by_report[state.report] += state.mass
        projection_error = max(projection_error, *(
            abs(expect(state.law, projected) - expect(law, source))
            for projected, source in zip(state.observable, root.observable)
        ))

    def average(key: str) -> float:
        return fsum(state.mass * reading[key] for state, reading in zip(live, statistics))

    mean_two = [
        fsum(state.mass * reading["two"][i] for state, reading in zip(live, statistics))
        for i in range(len(PAIR))
    ]
    covariance = [
        fsum(state.mass * reading["pairing"][idx] for state, reading in zip(live, statistics))
        - mean_two[i] * mean_two[j]
        for idx, (i, j) in enumerate(PAIRING)
    ]
    def pairing_variance(sign: int) -> float:
        return 0.25 * fsum(
            state.mass * (
                reading["two"][i] - mean_two[i] + sign * (reading["two"][j] - mean_two[j])
            ) ** 2
            for i, j in PAIRING
            for state, reading in zip(live, statistics)
        )

    b, b_plus = pairing_variance(-1), pairing_variance(1)
    k = average("k_distinct")

    def pair_average(key: str) -> float:
        return fsum(
            state.mass * reading["m_FG"] * reading[key]
            for state, reading in zip(live, statistics)
        ) / original["m_FG"]

    summary = {
        "max_parent": limit,
        "layer": layer,
        "terminal_branches": len(live),
        "E_report": fsum(state.mass * state.report for state in live),
        "report_mass": dict(sorted(mass_by_report.items())),
        "E_two": mean_two,
        "E_four": average("four"),
        "E_variance": average("variance"),
        "E_K_Y": average("K_Y"),
        "E_k_distinct": k,
        "min_k_distinct": min(reading["k_distinct"] for reading in statistics),
        "pairing_covariance": covariance,
        "B": b,
        "B_plus": b_plus,
        "E_k_plus_B": k + b,
        "E_k_plus_B_minus_B_plus": k + b - b_plus,
        "24_times_E_k_plus_B_over_K_I_Y": 24 * (k + b) / original["K_Y"],
        "E_m_FG": average("m_FG"),
        "E_star_I": pair_average("I"),
        "E_star_O": pair_average("O"),
        "E_k_FFGG": average("k_FFGG"),
        "2E_m2O": average("2m2O"),
        "max_abs_k_FFGG_minus_2m2O": max(
            abs(reading["k_FFGG"] - reading["2m2O"]) for reading in statistics
        ),
        "audit": {
            "mass": abs(mass - 1),
            "max_mixed_law": max(abs(mixed_law[c] - root.law[c]) for c in mixed_law),
            "max_active_law": audit["active_law"],
            "max_projected_vs_restored_moment": projection_error,
            "max_split_variance": audit["variance"],
            "max_terminal_variance": max(abs(reading["variance"] - 1) for reading in statistics),
            "K_Y_mixture": abs(average("K_Y") - original["K_Y"]),
            "k_distinct_mixture": abs(k + b - b_plus - original["k_distinct"]),
            "pairing_variance_vs_covariance": abs(b - b_plus + fsum(covariance)),
            "max_covariance_vs_split_sum": max(
                abs(cov - split / variance**2)
                for cov, split in zip(covariance, audit["split_raw_covariance"])
            ),
        },
    }
    assert max(summary["audit"].values()) < TOLERANCE
    assert summary["min_k_distinct"] >= -TOLERANCE
    return summary


def main() -> None:
    root, variance = native()
    original = measure(root.law, root, variance)
    summary = {
        "box": [2, 2, 2],
        "beta": BETA,
        "order": ORDER,
        "window": WINDOW,
        "pair_order_in_sites": PAIR,
        "native_raw_variance": variance,
        "original": original,
        "policy": [policy(root, original, variance, limit) for limit in (1, 2)],
    }
    print(json.dumps(summary, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
