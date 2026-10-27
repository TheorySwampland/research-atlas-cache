#!/usr/bin/env python3
"""Exact algebra and exponent checks for work/full-coupled-ward.md.

Only the Python standard library is used.  Each reported check executes an
assertion.  Finite-rank stress tests supplement, and do not replace, the
universal proofs in the note.  Hardy, the weighted tail and form-core theorems
are stated analytic inputs, not reported as computational checks.
"""

import argparse
from collections import Counter
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json


COUNTS = Counter()
CHECK_NAMES = []


def check(category, name, condition):
    assert condition, f"{category}: {name}"
    COUNTS[category] += 1
    CHECK_NAMES.append(f"{category}: {name}")


# Ordinary univariate polynomial algebra, with coefficient of x^k at index k.
def trim(p):
    p = [F(x) for x in p]
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return tuple(p)


def padd(*ps):
    out = [F(0)] * max(map(len, ps), default=1)
    for p in ps:
        for k, c in enumerate(p):
            out[k] += c
    return trim(out)


def pscale(p, scalar):
    return trim([F(scalar) * c for c in p])


def pmul(p, q):
    out = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return trim(out)


def pshift(p, shift):
    """Coefficients of p(x + shift)."""
    out = [F(0)] * len(p)
    for j, a in enumerate(p):
        for k in range(j + 1):
            out[k] += a * comb(j, k) * F(shift) ** (j - k)
    return trim(out)


# (12): after multiplication by 4 R^5, the two derivative squares have
# numerators R^2-1 and R+1.  The target is R(R+1).
check(
    "universal_polynomial",
    "exact radial derivative partition",
    padd((-1, 0, 1), (1, 1)) == pmul((0, 1), (1, 1)),
)

# (R+1)/(4R^4) <= 1/2 is equivalent to 2R^4-R-1 >= 0.
# Set R=1+t.  Every displayed coefficient is nonnegative for t>=0.
radial_positive = pshift((-1, -1, 0, 0, 2), 1)
check(
    "universal_polynomial",
    "radial IMS positive expansion",
    radial_positive == (F(0), F(7), F(12), F(8), F(2)),
)
check(
    "universal_polynomial",
    "radial IMS inequality on every R>=1",
    all(c >= 0 for c in radial_positive),
)
single_derivative_positive = pshift((1, 0, -1, 0, 0, 1), 1)
check(
    "universal_polynomial",
    "individual derivative bound on every R>=1",
    single_derivative_positive == (F(1), F(3), F(9), F(10), F(5), F(1))
    and all(c >= 0 for c in single_derivative_positive),
)

# For arbitrary child count, the induction increment in
# (S+n)^3 >= S^3+n^3 is 3S^2 n + 3S n^2, with positive coefficients.
check(
    "universal_polynomial",
    "universal rank cube induction",
    tuple(comb(3, j) for j in range(4)) == (1, 3, 3, 1)
    and comb(3, 1) > 0
    and comb(3, 2) > 0,
)
check(
    "universal_polynomial",
    "d>=n for all n>=2",
    pshift((-1, -1, 1), 2) == (F(1), F(3), F(1)),
)
check(
    "universal_polynomial",
    "d>=3n^2/4 for all n>=2",
    pshift((-1, 0, F(1, 4)), 2) == (F(0), F(1), F(1, 4)),
)

# Every normalization assertion below is rational.  Transcendental bounds
# used analytically are only pi>3 and sqrt(2)>1, sqrt(2)<3/2.
check("normalizations", "Yukawa coefficient squared", 32 == (4**2) * 2)
check("normalizations", "physical IMS coefficient", F(1, 2) * F(1, 2) == F(1, 4))
check(
    "normalizations",
    "weighted kinetic norm remainder fits G",
    4 * F(1, 4) + 2 * F(1, 4) <= 4,
)
check("normalizations", "local radial squared coefficient", F(150, 1536) == F(25, 256))
check("normalizations", "local radial coefficient", F(5, 16) ** 2 == F(150, 1536))
check("normalizations", "total local flux coefficient", F(1, 2) + F(5, 16) == F(13, 16))
check(
    "normalizations",
    "explicit K pays Hardy calibration",
    F(2**20, 48 * 2**14) == F(4, 3) and F(4, 3) >= 1,
)
check(
    "normalizations",
    "local Hardy rank powers cancel universally",
    F(40, 3) - (8 + 6 - F(2, 3)) == 0,
)
check(
    "normalizations",
    "radial Cauchy coefficient squared",
    F(16, 1536 * 2**20) == F(1, 256**2 * 1536),
)
check(
    "normalizations",
    "spectator coefficient has n^-12 after squaring",
    2 + 2 * F(-1, 3) - F(40, 3) == -12,
)
check(
    "normalizations",
    "spectator coefficient has epsilon^4 after squaring",
    2 - (-2) == 4,
)
check(
    "normalizations",
    "spectator coefficient denominator exceeds one",
    256 * F(4, 5) * 1 * 3 * 1 > 1,
)
check(
    "normalizations",
    "c0 rational upper bound",
    8 * F(3, 2) + F(1, 18) < 13,
)
check(
    "normalizations",
    "lambda*c0 <= epsilon^2 at every rank",
    F(4, 3) * 13 / (1536 * 9) < 1,
)
check(
    "normalizations",
    "weak charge observation energy constant",
    8 * F(2, 3) <= 6,
)
check(
    "normalizations",
    "total hard row energy factor",
    2 * F(1, 2) == 1 and 2 * (2**2) == 8,
)


# Free noncommutative polynomial algebra for the exact Ward identities.
def nc_add(*ps):
    out = {}
    for p in ps:
        for word, coefficient in p.items():
            out[word] = out.get(word, F(0)) + coefficient
    return {w: c for w, c in out.items() if c}


def nc_scale(p, scalar):
    return {w: F(scalar) * c for w, c in p.items() if F(scalar) * c}


def nc_mul(*ps):
    out = {(): F(1)}
    for p in ps:
        product = {}
        for u, a in out.items():
            for v, b in p.items():
                word = u + v
                product[word] = product.get(word, F(0)) + a * b
        out = {w: c for w, c in product.items() if c}
    return out


def nc_comm(p, q):
    return nc_add(nc_mul(p, q), nc_scale(nc_mul(q, p), -1))


def nc_anti(p, q):
    return nc_add(nc_mul(p, q), nc_mul(q, p))


def nc_adjoint(p):
    # All generator symbols and rational coefficients here are self-adjoint.
    return {tuple(reversed(w)): c for w, c in p.items()}


def commute_Z_B(p):
    """Normal order adjacent B,Z using only BZ=ZB."""
    out = {}
    for word, coefficient in p.items():
        letters = list(word)
        changed = True
        while changed:
            changed = False
            for j in range(len(letters) - 1):
                if letters[j : j + 2] == ["B", "Z"]:
                    letters[j : j + 2] = ["Z", "B"]
                    changed = True
        word = tuple(letters)
        out[word] = out.get(word, F(0)) + coefficient
    return {w: c for w, c in out.items() if c}


H, B, Z, C, Y = ({(s,): F(1)} for s in ("H", "B", "Z", "C", "Y"))
ward_derivative_difference = nc_add(
    nc_scale(nc_comm(H, nc_mul(Z, B)), 2),
    nc_scale(nc_anti(Z, nc_comm(H, B)), -1),
    nc_scale(nc_anti(nc_comm(H, Z), B), -1),
)
check(
    "noncommutative_algebra",
    "symmetric full Ward decomposition modulo ZB=BZ",
    commute_Z_B(ward_derivative_difference) == {},
)
projection_F = nc_add(
    nc_mul(nc_comm(H, C), Y, C),
    nc_mul(C, Y, nc_comm(H, C)),
)
compressed_difference = nc_add(
    nc_mul(C, nc_comm(H, Y), C),
    nc_scale(nc_comm(H, nc_mul(C, Y, C)), -1),
    projection_F,
)
check(
    "noncommutative_algebra",
    "hard compression and positive iF sign",
    compressed_difference == {},
)
check(
    "noncommutative_algebra",
    "projection correction is anti-self-adjoint before multiplication by i",
    nc_add(nc_adjoint(projection_F), projection_F) == {},
)

# Ten genuinely executed rank checks per n; the count is recorded by check().
for n in range(2, 1025):
    d = n * n - 1
    beta = F(8 * (n - 1), 9 * n - 8)
    prefix = f"n={n}: "
    check("rank_stress", prefix + "beta lower bound", beta >= F(4, 5))
    check("rank_stress", prefix + "beta strict upper bound", beta < F(8, 9))
    check(
        "rank_stress",
        prefix + "exact lower-bound gap",
        beta - F(4, 5) == F(4 * (n - 2), 5 * (9 * n - 8)),
    )
    check("rank_stress", prefix + "dimension lower bound", F(d) >= F(3 * n * n, 4))
    check("rank_stress", prefix + "d>=n", d >= n)
    check("rank_stress", prefix + "alpha<=2/3 by cubing", F(8, d**3 * n) <= F(8, 27))
    check("rank_stress", prefix + "n alpha<=2 by cubing", F(8 * n * n, d**3) <= 8)
    check("rank_stress", prefix + "n^-6<=1/64", F(1, n**6) <= F(1, 64))
    check(
        "rank_stress",
        prefix + "explicit Hardy width calibration",
        2**20 * n**6 >= 48 * 2**14 * d**3,
    )
    check(
        "rank_stress",
        prefix + "lambda*c0 bound by cubing a rational majorant",
        13**3 * n**5 <= (1536 * 9) ** 3 * d**3,
    )


e_eps, e_q = F(-4), F(-1, 2)
e_E0, e_Ehard, e_Bd, e_normsum = F(-1), F(-1), F(-2), F(1)
e_G = max(1 + e_E0, e_Bd, F(3, 2) + e_normsum)
e_H = max(e_Ehard, e_normsum)
e_radical = (e_G + e_H) / 2
check("mass_window_exponents", "row G exponent", e_G == F(5, 2))
check("mass_window_exponents", "row H exponent", e_H == 1)
check("mass_window_exponents", "row Cauchy exponent", e_radical == F(7, 4))
check(
    "mass_window_exponents",
    "local Ward relative exponent",
    e_eps + 1 - e_q == F(-5, 2),
)
check(
    "mass_window_exponents",
    "common-radius Ward relative exponent",
    2 * e_eps + e_radical - e_q == F(-23, 4),
)
check(
    "mass_window_exponents",
    "curvature relative exponent",
    2 * e_eps + 1 - e_q == F(-13, 2),
)
check(
    "mass_window_exponents",
    "symmetrized charge relative exponent",
    e_eps + (e_Ehard + 1) / 2 - e_q == F(-7, 2),
)
check(
    "mass_window_exponents",
    "hard Hamiltonian correction relative exponent",
    -3 + 1 - e_q == F(-3, 2),
)
check(
    "mass_window_exponents",
    "existing gate source error stays below original floor",
    e_eps + F(1, 2) == F(-7, 2)
    and e_eps + F(1, 2) < F(-13, 4),
)

report = {
    "status": "passed",
    "scope": "Exact algebra and constants for work/full-coupled-ward.md; analytic inputs are listed separately.",
    "named_non_rank_checks": sum(v for k, v in COUNTS.items() if k != "rank_stress"),
    "total_executed_assertions": sum(COUNTS.values()),
    "assertions_by_category": dict(COUNTS),
    "rank_stress": {
        "first_rank": 2,
        "last_rank": 1024,
        "rank_count": 1023,
        "assertions_per_rank": 10,
        "actual_executed_assertions": COUNTS["rank_stress"],
    },
    "universal_algebra_scope": [
        "Radial derivative and positivity identities are polynomial identities.",
        "The cube-rank bound uses a positive induction increment at arbitrary child count.",
        "Ward compression is verified in free noncommutative algebra.",
        "The analytic proof, not the finite rank loop, gives the all-rank theorem.",
    ],
    "analytic_inputs_not_computationally_certified": [
        "Original physical self-adjoint forms and compact physical cores.",
        "Published weighted inertia-tail and explicit Hardy endpoint.",
        "Published compact-response identity, norm bounds and original source budget.",
        "Gauge-invariant locally Lipschitz multiplier and form-closure limits.",
    ],
    "mass_window_relative_exponents_at_epsilon_N_minus_4": {
        "local_Ward": "-5/2",
        "common_radius_Ward": "-23/4",
        "removed_curvature": "-13/2",
        "symmetrized_charge": "-7/2",
        "hard_Hamiltonian_correction": "-3/2",
    },
    "symbolic_and_rate_check_names": [
        name for name in CHECK_NAMES if not name.startswith("rank_stress:")
    ],
}

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, default=Path(__file__).with_suffix(".json"))
args = parser.parse_args()
args.output.parent.mkdir(parents=True, exist_ok=True)
args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps({
    "status": report["status"],
    "named_non_rank_checks": report["named_non_rank_checks"],
    "total_executed_assertions": report["total_executed_assertions"],
    "assertions_by_category": report["assertions_by_category"],
    "report": str(args.output),
}, indent=2))
