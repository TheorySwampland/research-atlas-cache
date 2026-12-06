"""Integer transfer and rational two-strength certificate in the free 4^3 Ising box."""

from argparse import ArgumentParser
from collections import defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import cache
from itertools import product
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
L = 4
WINDOWS = ((1, 1, 1), (1, 3, 3), (3, 1, 3), (3, 3, 1))
PAIRING = ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))
MARKS = (0, 1, 2, 3)
STRENGTH_PAIRS = ((Fraction(1, 100), Fraction(1, 50)), (Fraction(1, 1000), Fraction(1, 500)))
UNIT = {(): Fraction(1)}


def transfer(vector, bits):
    """Apply [[3,2],[2,3]] on each interplane spin bit through tensor factors."""
    weights = vector.copy()
    for bit in range(bits):
        stride = 1 << bit
        for start in range(0, len(weights), 2 * stride):
            for left in range(start, start + stride):
                right = left + stride
                p, q = weights[left], weights[right]
                weights[left] = 3*p + 2*q
                weights[right] = 2*p + 3*q
    return weights


def _plane_weights(side):
    horizontal = sum(1 << (y*side+z) for y in range(side) for z in range(side-1))
    vertical = sum(1 << (y*side+z) for y in range(side-1) for z in range(side))
    edge_count = 2*side*(side-1)
    weights_by_disagreement = [3**(edge_count-i) * 2**i for i in range(edge_count+1)]
    return [weights_by_disagreement[((m ^ (m >> 1)) & horizontal).bit_count()
                                    + ((m ^ (m >> side)) & vertical).bit_count()]
            for m in range(1 << (side*side))]


def _multiply_plane(vector, plane):
    return [a*b for a, b in zip(vector, plane)]


def _bit_code(state, first, second):
    return ((state >> first) & 1) | (((state >> second) & 1) << 1)


def _slice_marker_codes():
    first = [y*L+z for x, y, z in WINDOWS if x == 1]
    last = [y*L+z for x, y, z in WINDOWS if x == 3]
    size = 1 << (L*L)
    return ([_bit_code(m, *first) for m in range(size)], [_bit_code(m, *last) for m in range(size)])


def clamped_partition_weights():
    plane = _plane_weights(L)
    first, last = _slice_marker_codes()
    at_second = _multiply_plane(transfer(plane, L*L), plane)
    products = {}
    for pinned in range(4):
        slab = [weight if label == pinned else 0 for label, weight in zip(first, at_second)]
        slab = _multiply_plane(transfer(slab, L*L), plane)
        slab = _multiply_plane(transfer(slab, L*L), plane)
        totals = [0]*4
        for label, weight in zip(last, slab):
            totals[label] += weight
        for label, weight in enumerate(totals):
            code = pinned | (label << 2)
            signs = tuple(2*((code >> i) & 1) - 1 for i in MARKS)
            products[signs] = weight
    if any(value <= 0 or value != products[tuple(-s for s in signs)] for signs, value in products.items()):
        raise ArithmeticError("clamped weights failed positivity or spin-reversal check")
    return products


def covariance(weights, partition):
    return [[Fraction(sum(weight * signs[i] * signs[j] for signs, weight in weights.items()), partition)
             for j in MARKS] for i in MARKS]


def _audit_transfer():
    """A separate signed transfer for the exact four-point audit."""
    plane = _plane_weights(L)
    first, last = _slice_marker_codes()
    ordinary = plane
    for _ in range(1, L):
        ordinary = _multiply_plane(transfer(ordinary, L*L), plane)
    second = _multiply_plane(transfer(plane, L*L), plane)
    pair_sign = [1, -1, -1, 1]
    signed = [weight * pair_sign[label] for label, weight in zip(first, second)]
    signed = _multiply_plane(transfer(signed, L*L), plane)
    signed = _multiply_plane(transfer(signed, L*L), plane)
    return sum(ordinary), sum(value * pair_sign[label] for label, value in zip(last, signed))


def _verify_small_transfer():
    side = 2
    bits = 4
    plane = _plane_weights(side)
    direct = [sum(weight * 3**(bits-(left ^ right).bit_count()) * 2**(left ^ right).bit_count()
                  for left, weight in enumerate(plane)) for right in range(1 << bits)]
    transferred = transfer(plane, bits)
    if direct != transferred:
        raise ArithmeticError("tensor-bit and direct two-slice transfer disagree")
    return sum(_multiply_plane(transferred, plane))


def _poly_product(first, second):
    result = defaultdict(Fraction)
    for left, a in first.items():
        for right, b in second.items():
            result[tuple(sorted(left+right))] += a*b
    return dict(result)


def _square_linear(weights, denominator):
    linear = {(i,): Fraction(value) for i, value in weights.items()}
    return {monomial: coefficient/denominator for monomial, coefficient in _poly_product(linear, linear).items()}


def _b1():
    return _square_linear({i: 1 for i in MARKS}, 32)


def _b2():
    first = _square_linear({0: 1, 1: 1}, 16)
    second = _square_linear({2: 1, 3: 1}, 16)
    return {**first, **second}


def _gaussian(c):
    @cache
    def wick(monomial):
        if not monomial:
            return Fraction(1)
        return sum(c[monomial[0]][monomial[k]] * wick(monomial[1:k] + monomial[k+1:])
                   for k in range(1, len(monomial)))

    return wick


def _factor(polynomial, u):
    return {**UNIT, **{monomial: u*coefficient for monomial, coefficient in polynomial.items()}}


def _gaussian_partition(wick, u, epsilon, delta):
    a = _square_linear({0: 1, 1: epsilon}, 2)
    b = _square_linear({2: 1, 3: delta}, 2)
    total = UNIT
    for polynomial in (a, b, _b1(), _b2()):
        total = _poly_product(total, _factor(polynomial, u))
    return sum(coefficient * wick(monomial) for monomial, coefficient in total.items())


def _background_values(marks):
    x1, x2, x3, x4 = marks
    return Fraction(sum(marks)**2, 32), Fraction((x1+x2)**2 + (x3+x4)**2, 16)


def _ising_partition(weights, partition, u, epsilon, delta):
    result = Fraction(0)
    for marks, weight in weights.items():
        x1, x2, x3, x4 = marks
        a = Fraction((x1+epsilon*x2)**2, 2)
        b = Fraction((x3+delta*x4)**2, 2)
        b1, b2 = _background_values(marks)
        result += weight * (1+u*a) * (1+u*b) * (1+u*b1) * (1+u*b2)
    return result / partition


def _tail_without_four_point(wick):
    tail = _poly_product({MARKS: Fraction(1)}, _poly_product(_b1(), _b2()))
    parity_coefficients = defaultdict(Fraction)
    gaussian = Fraction(0)
    native_wick_replacement = Fraction(0)
    for monomial, coefficient in sorted(tail.items()):
        parity = tuple(i for i in MARKS if monomial.count(i) % 2)
        parity_coefficients[parity] += coefficient
        pairable_tail = wick(monomial)
        parity_wick = wick(parity)
        if coefficient < 0 or pairable_tail < parity_wick:
            raise ArithmeticError("fixed equal-label Gaussian pairings were not a nonnegative subset")
        gaussian += coefficient * pairable_tail
        native_wick_replacement += coefficient * parity_wick
    return parity_coefficients, gaussian, native_wick_replacement


def _at_strength(weights, partition, wick, u):
    gaussian, ising = {}, {}
    for eps, delta in product((-1, 1), repeat=2):
        gaussian[eps, delta] = _gaussian_partition(wick, u, eps, delta)
        ising[eps, delta] = _ising_partition(weights, partition, u, eps, delta)
        if gaussian[eps, delta] <= 0 or ising[eps, delta] <= 0:
            raise ArithmeticError("nonpositive perturbed partition")

    def alternating(values):
        return sum(eps*delta*value for (eps, delta), value in values.items()) / 4

    g, i = alternating(gaussian), alternating(ising)
    return {"u": u, "ising_partition": {_key(k): v for k, v in ising.items()},
            "gaussian_partition": {_key(k): v for k, v in gaussian.items()},
            "ising_alternating_average": i, "gaussian_alternating_average": g, "H": (g-i)/u**2}


def _key(signs):
    return "".join("+" if sign > 0 else "-" for sign in signs)


def _decimal(x, digits=18):
    with localcontext() as context:
        context.prec = digits
        return str(Decimal(x.numerator) / Decimal(x.denominator))


def _temperature():
    with localcontext() as context:
        context.prec = 22
        beta = (Decimal(3) / 2).ln() / 2
        return {"beta_exact": "atanh(1/5) = log(3/2)/2", "beta_decimal": str(beta),
                "temperature_exact_k_B_one": "2/log(3/2)", "temperature_decimal_k_B_one": str(1/beta),
                "aligned_edge_weight": 3, "opposed_edge_weight": 2,
                "physical_edge_count": 3*(L-1)*L*L}


def _pretty_lower(value):
    denominator = 10**8
    while value * denominator <= 1:
        denominator *= 10
    numerator = value.numerator * denominator // value.denominator
    if Fraction(numerator, denominator) == value:
        numerator -= 1
    lower = Fraction(numerator, denominator)
    assert 0 < lower < value
    return lower


def compute():
    enumeration_check = _verify_small_transfer()
    weights = clamped_partition_weights()
    partition = sum(weights.values())
    c = covariance(weights, partition)
    if any(c[i][i] != 1 or min(c[i]) < 0 for i in MARKS):
        raise ArithmeticError("Gaussian comparison requires nonnegative covariance and unit variances")
    wick = _gaussian(c)
    pairing = sum(c[i][j]*c[k][l] for i, j, k, l in PAIRING)
    if wick(MARKS) != pairing:
        raise ArithmeticError("Wick moment disagrees with its three pairings")
    parity, gaussian_tail, replaced_tail = _tail_without_four_point(wick)
    alpha = parity[MARKS]
    slack = gaussian_tail - replaced_tail
    background_ranges = [[min(values), max(values)] for values in zip(*map(_background_values, weights))]
    if any(not 0 <= lower < upper for lower, upper in background_ranges):
        raise ArithmeticError("backgrounds must vary across the clamped ensemble")
    certificates = []
    for u1, u2 in STRENGTH_PAIRS:
        observations = [_at_strength(weights, partition, wick, u) for u in (u1, u2)]
        h1, h2 = (row["H"] for row in observations)
        r = (u2*h1 - u1*h2) / (u2-u1)
        factor = 1 - u1*u2*alpha
        if not 0 < factor <= 1 or slack < 0 or r <= 0:
            raise ArithmeticError("two-strength positivity certificate did not close")
        lower = _pretty_lower(r)
        certificates.append({"strength": observations, "extrapolant_R": r, "R_decimal": _decimal(r),
                             "rigorous_rational_lower": lower, "rigorous_rational_lower_decimal": _decimal(lower),
                             "positive_K_coefficient": factor})

    audit_partition, audit_four_sum = _audit_transfer()
    if audit_partition != partition:
        raise ArithmeticError("clamped partition sum disagrees with independent unpinned transfer")
    four = Fraction(audit_four_sum, audit_partition)
    four_projection = sum(weight * signs[0] * signs[1] * signs[2] * signs[3] for signs, weight in weights.items())
    if audit_four_sum != four_projection:
        raise ArithmeticError("signed-transfer four-point disagrees with clamped projection")
    k = pairing - four
    for row in certificates:
        u1, u2 = (observation["u"] for observation in row["strength"])
        r = row["extrapolant_R"]
        if not 0 < r < k or r != row["positive_K_coefficient"]*k - u1*u2*slack:
            raise ArithmeticError("independent four-point audit failed the exact extrapolation identity")
    return {
        "model": "Zero-field nearest-neighbor Ising on the free 4^3 cube. The positive factors act on the four original single-site windows.",
        "temperature": _temperature(),
        "coordinates": WINDOWS, "clamped_weights": {_key(s): weights[s] for s in sorted(weights)},
        "partition_sum": partition, "covariance": c, "Wick_four_moment": pairing,
        "background": ["B1=(X1+X2+X3+X4)^2/32", "B2=((X1+X2)^2+(X3+X4)^2)/16"],
        "background_range_on_native_window_configurations": background_ranges,
        "marked_factor": ["1+u(X1+epsilon X2)^2/2", "1+u(X3+delta X4)^2/2"],
        "normalization": "each partition is the expectation of the positive product relative to its own unperturbed Ising or covariance-matched Gaussian law",
        "proof": [
            "The alternating average cancels the parts even in epsilon or delta, leaving u^2 E[P (1+uB1)(1+uB2)] with P=X1X2X3X4.",
            "For H=Gaussian alternating average minus Ising, divided by u^2, H(u)=K+uD1+u^2D2, so R=K-u1*u2*D2.",
            "In Ising, replace Xi^2 by one in P B1 B2. Let alpha be the nonnegative coefficient of P. Replacing E[P] by Wick leaves an expression Q in constants and two-point moments.",
            "For each monomial the Gaussian Wick sum contains the subfamily that contracts duplicate labels together, then pairs the remaining labels; every covariance is nonnegative. Hence the Gaussian tail is at least Q.",
            "Writing S=Gaussian tail-Q gives D2=S+alpha*K and R=(1-u1*u2*alpha)K-u1*u2*S. The extrapolant and covariance certify K>=R through R>0, S>=0, and 0<1-u1*u2*alpha<=1.",
        ],
        "tail_check_using_only_covariance": {"parity_coefficients": {"".join(str(i+1) for i in row): value
                                                                       for row, value in sorted(parity.items())},
                                             "alpha": alpha, "gaussian_tail": gaussian_tail,
                                             "Q_with_native_four_replaced_by_Wick": replaced_tail,
                                             "S": slack, "S_decimal": _decimal(slack)},
        "certificate": certificates,
        "independent_signed_transfer_audit": {"unnormalized_signed_four_sum": audit_four_sum, "F": four, "K": k,
                                               "K_decimal": _decimal(k), "strictly_above_both_extrapolants": True},
        "two_slice_tensor_check": {"free_2_cubed_partition_sum": enumeration_check},
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE.parent / "output" / "exact-free-wick.json")
    options = parser.parse_args()
    report = compute()
    pending = options.output.with_suffix(".pending")
    pending.write_text(json.dumps(report, default=str, indent=2) + "\n")
    pending.replace(options.output)


if __name__ == "__main__":
    main()
