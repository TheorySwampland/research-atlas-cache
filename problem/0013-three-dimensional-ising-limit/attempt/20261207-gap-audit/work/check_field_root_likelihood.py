"""Exact signed root likelihood and fixed red/blue four-port polarization on a free square."""

from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product

from check_four_point_port import FULL, ROOT, SITE, SUPPORTS, VACUUM_Z, defect, root_law, spin_moment, spin_weight


@lru_cache(None)
def tilted(domain, field, exp_h):
    states = spin_weight(domain)
    weights = [w * exp_h ** sum(field[x] * v for x, v in spin.items()) for w, spin in states]
    total = sum(weights)
    mgf = total / sum(w for w, _ in states)
    return mgf, [(w / total, spin) for w, (_, spin) in zip(weights, states)]


def covariance(field, exp_h, left, right):
    _, states = tilted(FULL, field, exp_h)
    x = [sum(left[i] * spin[i] for i in SITE) for _, spin in states]
    y = [sum(right[i] * spin[i] for i in SITE) for _, spin in states]
    ex = sum(w * a for (w, _), a in zip(states, x))
    ey = sum(w * b for (w, _), b in zip(states, y))
    return sum(w * a * b for (w, _), a, b in zip(states, x, y)) - ex * ey


def root_weights(roots, field, exp_h):
    host = tilted(FULL, field, exp_h)[0]
    return {k: (tilted(FULL ^ k, field, exp_h)[0] / host) ** 2 for k in roots}


def signed_events():
    source = (1, 1, 1, 1)
    variance = sum(spin_moment((a, b)) for a, b in product(SITE, repeat=2))
    fourth = sum(defect(*pins) for pins in product(SITE, repeat=4))
    law = defaultdict(Q)
    for a, b in product(SITE, repeat=2):
        for k, mass in root_law(a, b, 0, 0, True).items():
            law[k] += mass / variance
    assert sum(law.values()) == 1
    cases = 0
    worst = Q(0)
    for base in (Q(9, 8), Q(5, 4)):
        h_lower = 1 - 1 / base
        for fields in product((-1, 0, 1), repeat=4):
            if not any(fields):
                continue
            h_k = root_weights(law, fields, base)
            normalization = sum(law[k] * w for k, w in h_k.items())
            assert normalization == covariance(fields, base, source, source) / variance
            for k, prob in law.items():
                error = abs(h_k[k] / normalization - 1)
                # log(e/prob) = 1 + sum_{j>=1}(1-prob)^j/j .
                log_lower = 1 + sum((1 - prob) ** j / j for j in range(1, 9))
                ratio_sq = error**2 / (fourth * h_lower**4 * log_lower**2)
                worst = max(worst, ratio_sq)
                assert ratio_sq <= 1
                cases += 1
    print(f"Signed-field relative-event certificates: {cases}, all rational; worst squared ratio < {int(100000 * worst) + 1}/100000.")


def polarization():
    left, right = (1, 0, 0, 0), (0, 1, 0, 0)
    red = SUPPORTS[3]
    blue = SUPPORTS[12]
    weights = {s: Q(w, sum(red.values())) for s, w in red.items()}
    blue_norm = sum(blue.values())
    hit = {s: Q(sum(w for m, w in blue.items() if ROOT[s | m][0] & 4), blue_norm) for s in red}
    mean_hit = sum(weights[s] * hit[s] for s in red)
    g_blue = spin_moment((2, 3))
    coefficient = 16 * g_blue**2 * sum(w * (hit[s] - mean_hit)**2 for s, w in weights.items())
    assert coefficient > 0
    base = Q(65, 64)
    densities = []
    derivatives = []
    for sign in (1, -1):
        field = (0, 0, 1, sign)
        h_k = root_weights(range(1, FULL + 1), field, base)
        second = {}
        for k in h_k:
            # The h^2 coefficient of (M_D/M_H)^2, computed by independent spin sums.
            second[k] = sum(
                field[i] * field[j] * (spin_moment((i, j), FULL ^ k) - spin_moment((i, j)))
                for i, j in product(SITE, repeat=2)
            )
        unnormalized = {}
        slopes = {}
        for s in red:
            unnormalized[s] = sum(Q(w, VACUUM_Z) * h_k[ROOT[s | m][0]] for m, w in SUPPORTS[0].items())
            slopes[s] = sum(Q(w, VACUUM_Z) * second[ROOT[s | m][0]] for m, w in SUPPORTS[0].items())
        norm = sum(weights[s] * unnormalized[s] for s in red)
        assert norm == covariance(field, base, left, right) / spin_moment((0, 1))
        avg = sum(weights[s] * slopes[s] for s in red)
        densities.append({s: unnormalized[s] / norm for s in red})
        derivatives.append({s: slopes[s] - avg for s in red})
    for s in red:
        assert derivatives[0][s] - derivatives[1][s] == -4 * g_blue * (hit[s] - mean_hit)
    contrast = sum(weights[s] * (densities[0][s] - densities[1][s])**2 for s in red)
    low = contrast / (coefficient * (base - 1)**4)
    high = contrast / (coefficient * (1 - 1/base)**4)
    assert Q(9, 10) < low <= high < Q(11, 10)
    print(f"Polarization: {len(red)} fixed-red supports; Taylor contrast coefficient {coefficient}.")
    print(f"At h=log(65/64) the exact squared-contrast / leading term lies in ({int(1000*low)}/1000,{int(1000*high)+1}/1000).")


if __name__ == "__main__":
    signed_events()
    polarization()
