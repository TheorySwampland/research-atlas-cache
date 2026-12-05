# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy", "scipy"]
# ///
"""Shared half-normal amplitudes and isolated stars on the open 2×2×2 cube.

Run with uv run four-window-radial.py > four-window-radial.csv.
The Gaussian tail bounds are analytic. The reported quadrature changes are
numerical convergence checks.
"""

import csv
from itertools import product
from math import erfc, pi, sqrt
import sys

import numpy as np
from scipy.special import ndtr, roots_legendre


BETA = 0.221654626
CUTOFF = 14.0
ORDERS = (28, 36)

# The parts are two tetrahedra. Each vertex is joined to all vertices in the
# opposite part except the antipodal one with the same index.
SIGNS = np.array(list(product((-1, 1), repeat=8))).reshape(-1, 2, 4)
BLACK, WHITE = SIGNS[:, 0], SIGNS[:, 1]
E1 = BLACK.sum(axis=1) * WHITE.sum(axis=1) - (BLACK * WHITE).sum(axis=1)
E2 = ((BLACK.sum(axis=1) ** 2 + WHITE.sum(axis=1) ** 2) - 8) // 2
ENERGY = np.column_stack((E1, E2))
PAIR = E2 / 12
BLACK_FOUR = BLACK.prod(axis=1)
WHITE_FOUR = WHITE.prod(axis=1)
FOUR = (BLACK_FOUR + WHITE_FOUR) / 2
# Each star's leaf product omits the antipodal spin. A spin is its own inverse.
STAR_SUM = (BLACK * WHITE).sum(axis=1) * (BLACK_FOUR + WHITE_FOUR)


def orbit_key(black, white):
    """Quotient by permutations of antipodal pairs, part swap, and spin flip."""
    return min(
        tuple(sorted((flip * int(a), flip * int(b)) for a, b in zip(left, right)))
        for left, right in ((black, white), (white, black))
        for flip in (-1, 1)
    )


CONFIGURATION_KEYS = [orbit_key(black, white) for black, white in zip(BLACK, WHITE)]
ORBITS = sorted(set(CONFIGURATION_KEYS))


def half_normal_grid(order, cutoff):
    points, weights = roots_legendre(order)
    radii = (1 + points) * (cutoff / 2)
    half_normal = sqrt(2 / pi) * np.exp(-radii * radii / 2)
    return radii, weights * (cutoff / 2) * half_normal


def half_normal_mgf(t):
    return 2 * np.exp(t * t / 2) * ndtr(t)


def shared_weight(black, white, z, radii, weights):
    """Condition on the black radii and integrate the white radii in closed form."""
    r1, r2, r3 = (
        black[1] * radii[:, None, None],
        black[2] * radii[None, :, None],
        black[3] * radii[None, None, :],
    )
    last_three_weight = (
        weights[:, None, None] * weights[None, :, None] * weights[None, None, :]
    )
    first_mgf = half_normal_mgf(z * white[0] * (r1 + r2 + r3))
    contributions = []
    for radius, weight in zip(radii, weights):
        r0 = radius * black[0]
        remaining_mgf = (
            half_normal_mgf(z * white[1] * (r0 + r2 + r3))
            * half_normal_mgf(z * white[2] * (r0 + r1 + r3))
            * half_normal_mgf(z * white[3] * (r0 + r1 + r2))
        )
        contributions.append(weight * np.sum(last_three_weight * first_mgf * remaining_mgf))
    return float(np.sum(contributions))


def shared_weights(z, radii, weights):
    lookup = {}
    for key in ORBITS:
        black, white = zip(*key)
        lookup[key] = shared_weight(black, white, z, radii, weights)
    return np.array([lookup[key] for key in CONFIGURATION_KEYS])


def star_weights(z, radii, weights):
    """Single-star weights indexed by the number of positive edge signs."""
    plus = half_normal_mgf(z * radii)
    minus = half_normal_mgf(-z * radii)
    return np.array([
        np.sum(weights * plus ** positive * minus ** (3 - positive))
        for positive in range(4)
    ])


def star_source(weights):
    log_weight = np.log(weights)
    return np.sum(np.array([-1, 3, -3, 1]) * log_weight) / 8


def energy_moments(log_weight, k):
    exponent = log_weight + np.sum(ENERGY * k, axis=1)
    weight = np.exp(exponent - exponent.max())
    probability = weight / weight.sum()
    mean = np.sum(ENERGY * probability[:, None], axis=0)
    centered = ENERGY - mean
    covariance = np.einsum("i,ij,ik->jk", probability, centered, centered)
    return probability, mean, covariance


def fit(log_weight, target):
    k = np.array([BETA, 0.0])
    for _ in range(20):
        probability, mean, covariance = energy_moments(log_weight, k)
        residual = target - mean
        if np.max(np.abs(residual)) < 2e-13:
            return k, probability, np.max(np.abs(residual))
        k += np.linalg.solve(covariance, residual)
    raise RuntimeError("Cube energy matching failed to converge")


def observable(probability):
    pair = np.sum(probability * PAIR)
    four = np.sum(probability * FOUR)
    return pair, four, 3 * pair * pair - four


def tail_bound(z, cutoff, model):
    if model == "shared":
        # Dominate every signed edge matrix by the unsigned adjacency norm 3.
        # The density bound is that of eight broader half-normal variables.
        # Apply the union bound to the four black radii beyond the cutoff.
        gap = 1 - 3 * abs(z)
        return 4 * gap ** -4 * erfc(cutoff * sqrt(gap / 2))
    # The isolated-star adjacency has norm sqrt(3). Truncate only its center.
    gap = 1 - sqrt(3) * abs(z)
    return gap ** -2 * erfc(cutoff * sqrt(gap / 2))


def compare(z, cutoff, orders):
    baseline, target, _ = energy_moments(np.zeros(len(SIGNS)), np.array([BETA, 0.0]))
    pair0, four0, deficit0 = observable(baseline)
    if abs(deficit0 - 0.0077322278787264132) > 2e-15:
        raise RuntimeError("Hard cube baseline disagrees with direct enumeration")

    previous = {}
    rows = {}
    for order_index, order in enumerate(orders):
        radii, weights = half_normal_grid(order, cutoff)
        shared = shared_weights(z, radii, weights)
        star = star_weights(z, radii, weights)
        h = star_source(star)
        # Summing the isolated log weights gives twice their center–leaf and
        # leaf–leaf pair coefficients on E1 and E2, respectively. The fit
        # absorbs those pair terms and keeps h times the sum of all eight stars.
        for model, integrated, log_weight in (
            ("shared", shared, np.log(shared)),
            ("isolated-star", star, h * STAR_SUM),
        ):
            k, probability, fit_residual = fit(log_weight, target)
            pair, four, deficit = observable(probability)
            if abs(pair - pair0) > 2e-14:
                raise RuntimeError("Face-diagonal matching must preserve the tetrahedral pair")
            delta = deficit - deficit0
            weight_change, deficit_change = np.nan, np.nan
            if model in previous:
                old_weight, old_delta = previous[model]
                weight_change = np.max(np.abs(integrated - old_weight))
                deficit_change = abs(delta - old_delta)
            previous[model] = integrated, delta
            rows[model] = {
                "z": z,
                "beta": BETA,
                "model": model,
                "order": order,
                "check_order": orders[order_index - 1] if order_index else None,
                "cutoff": cutoff,
                "isolated_star_h": h,
                "C0": pair0,
                "W0": four0,
                "d0": deficit0,
                "k1": k[0],
                "k2": k[1],
                "C": pair,
                "W": four,
                "d": deficit,
                "delta_d": delta,
                "match_residual_max": fit_residual,
                "weight_order_change_max": weight_change,
                "delta_d_order_change": deficit_change,
                "weight_tail_bound": tail_bound(z, cutoff, model),
            }
    return list(rows.values())


def main():
    rows = [
        row for z in (1 / 12, 1 / 6)
        for row in compare(z, CUTOFF, ORDERS)
    ]
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0], lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({
            key: f"{value:.15g}" if isinstance(value, (float, np.floating)) else value
            for key, value in row.items()
        })


if __name__ == "__main__":
    main()
