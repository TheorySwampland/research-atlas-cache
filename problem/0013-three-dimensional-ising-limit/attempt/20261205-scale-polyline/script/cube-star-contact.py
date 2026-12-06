"""Exact two-layer ferromagnetic star return on the free 4^3 native cube."""

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
from itertools import permutations
import json
import math
from pathlib import Path
import subprocess


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "cube-star-contact"
SOURCE = HERE / "cube-star-contact.cpp"
OUTPUT = HERE.parent / "output" / "cube-star-contact-result.json"
NATIVE = HERE.parent / "output" / "exact-free-wick.json"
J1 = Fraction(65, 64)
H_CANDIDATES = (Fraction(129, 128), Fraction(65, 64))
H_LIMIT = Fraction(101, 100)
MARKS = ((1, 1, 1), (1, 3, 3), (3, 1, 3), (3, 3, 1))
MATCHINGS = ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))


def _compile():
    binary = RAW / "cube-star-contact"
    if not binary.exists() or binary.stat().st_mtime < SOURCE.stat().st_mtime:
        pending = binary.with_suffix(".pending")
        argv = ["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic"]
        include = Path("/opt/homebrew/include")
        if (include / "boost" / "multiprecision" / "cpp_int.hpp").exists():
            argv += ["-I", str(include)]
        subprocess.run([*argv, str(SOURCE), "-o", str(pending)], check=True)
        pending.replace(binary)
    return binary


def _weights(binary, j, h, mode):
    revision = sha256(SOURCE.read_bytes()).hexdigest()[:10]
    params = (j.numerator, j.denominator, h.numerator, h.denominator)
    cache = RAW / ("weight-" + "-".join(map(str, params)) + f"-{mode}-{revision}.txt")
    if not cache.exists():
        pending = cache.with_suffix(".pending")
        with pending.open("w") as stream:
            subprocess.run([str(binary), *map(str, params), mode], stdout=stream, check=True)
        pending.replace(cache)
    values = tuple(map(int, cache.read_text().splitlines()))
    if len(values) != (17 if mode == "clamped" else 1) or min(values) <= 0:
        raise ArithmeticError(f"invalid integer transfer file {cache}")
    if len(values) == 17 and values[0] != sum(values[1:]):
        raise ArithmeticError(f"sign weights do not sum to the unpinned weight in {cache}")
    return values[0], values[1:]


def _scale(ratio):
    return (ratio.numerator * ratio.denominator)**32


def _fixed_signs(i):
    return tuple(2*((i >> j) & 1) - 1 for j in range(4))


def _label(i):
    return "".join("+" if sign > 0 else "-" for sign in _fixed_signs(i))


def _decimal(value, precision=21):
    with localcontext() as context:
        context.prec = precision
        return str(Decimal(value.numerator) / value.denominator)


def _outward_rational_lower(value):
    denominator = 10**10
    integer = (value.numerator * denominator - 1) // value.denominator
    candidate = Fraction(integer, denominator)
    if not 0 < candidate < value:
        raise ArithmeticError("expected a strictly positive returned lower bound")
    return candidate


def _freeze_field(binary):
    baseline, _ = _weights(binary, J1, Fraction(1), "total")
    candidates = []

    def try_strength(h):
        weight, _ = _weights(binary, J1, h, "total")
        ratio = Fraction(weight, baseline*_scale(h))
        candidates.append({"exp_2h": h, "unnormalized_integer_sum": weight,
                           "Z_j_h_over_Z_j_0": ratio, "ratio_decimal": _decimal(ratio),
                           "admissible": ratio <= H_LIMIT})
        print(f"h candidate {h}: Z(j,h)/Z(j,0)={_decimal(ratio)}", flush=True)

    for h in H_CANDIDATES:
        try_strength(h)
    if not any(row["admissible"] for row in candidates):
        for k in range(8, 17):
            try_strength(Fraction(2**k+1, 2**k))
            if candidates[-1]["admissible"]:
                break
    selected = max(row["exp_2h"] for row in candidates if row["admissible"])
    return {"exp_2j1": J1, "cap_on_Z_j_h_over_Z_j_0": H_LIMIT,
            "unnormalized_integer_Z_j_0": baseline, "candidate": candidates, "selected_exp_2h1": selected}


def _check_mark_symmetry(weights):
    for i, value in enumerate(weights):
        first, *outer = _fixed_signs(i)
        for tail in permutations(outer):
            label = sum((s == 1) << k for k, s in enumerate((first, *tail)))
            if weights[label] != value:
                raise ArithmeticError("exact three-outer-window coordinate-permutation symmetry failed")


def _moment_table(weights):
    total = sum(weights)
    signed = [tuple(_fixed_signs(i)) for i in range(16)]

    def moment(indices):
        return Fraction(sum(weight*math.prod(s[i] for i in indices) for s, weight in zip(signed, weights)), total)

    return moment


def _state(binary, native_z, t, j, h):
    total, weights = _weights(binary, j, h, "clamped")
    _check_mark_symmetry(weights)
    scale = 2**8*_scale(j)*_scale(h)
    z = Fraction(total, scale*native_z)
    moment = _moment_table(weights)
    m = tuple(moment((i,)) for i in range(4))
    c = [[moment((i, k)) for k in range(4)] for i in range(4)]
    f = moment((0, 1, 2, 3))
    wick = sum(c[i][j]*c[k][l] for i, j, k, l in MATCHINGS)
    k = wick-f
    hub = 2*math.prod(m)
    residual = k-hub
    b = z**4*residual
    if min(m) < 0 or residual < 0:
        raise ArithmeticError("unexpected field orientation or negative common-hub residual")
    print(f"t={t}: Z={_decimal(z)}, B={_decimal(b)}", flush=True)
    return {"t": t, "exp_2j": j, "exp_2h": h, "integer_clamped_weights_at_plus_h": {_label(i): w for i, w in enumerate(weights)},
            "integer_partition_at_plus_h": total, "integer_weight_scale_to_drop": scale,
            "Z_over_native": z, "positive_h_window_mean": m, "star_even_pair_matrix": c,
            "star_four_moment": f, "star_W": wick, "star_K": k,
            "artificial_signal_2_product_means": hub, "R": residual, "B": b,
            "Z_decimal": _decimal(z), "K_decimal": _decimal(k), "B_decimal": _decimal(b)}


def calculate(binary):
    native = json.loads(NATIVE.read_text())
    if native["coordinates"] != [list(x) for x in MARKS] or native["temperature"]["aligned_edge_weight"] != 3 or native["temperature"]["opposed_edge_weight"] != 2:
        raise ValueError("native certificate has incompatible geometry or temperature")
    native_z = native["partition_sum"]
    total, zero_weights = _weights(binary, Fraction(1), Fraction(1), "clamped")
    if total != native_z*2**8 or any(zero != 2**8*native["clamped_weights"][_label(i)] for i, zero in enumerate(zero_weights)):
        raise ArithmeticError("zero-star transfer disagrees with independent native clamped weights")
    training = _freeze_field(binary)
    h1 = training["selected_exp_2h1"]
    one = _state(binary, native_z, Fraction(1, 4), J1, h1)
    two = _state(binary, native_z, Fraction(1), J1**2, h1**2)
    selected = next(item for item in training["candidate"] if item["exp_2h"] == h1)
    if one["integer_partition_at_plus_h"] != selected["unnormalized_integer_sum"]:
        raise ArithmeticError("selected field partition disagrees across the training and clamped transfers")
    returned = (4*one["B"]-two["B"])/3
    lower = _outward_rational_lower(returned)
    # The direct target four-moment enters only in this final cross-check.
    audit = native["independent_signed_transfer_audit"]
    audit_k = Fraction(audit["K"])
    if not lower < returned <= audit_k:
        raise ArithmeticError("returned lower bound failed independent native audit")
    return {
        "format": "cube-star-contact/1", "native_boundary": "free", "side": 4,
        "native_edges": {"aligned_weight": 3, "opposed_weight": 2, "beta": "log(3/2)/2"},
        "coordinates": MARKS, "native_integer_partition": native_z,
        "construction": "The two slabs x=0,1 and x=2,3 each share four actual fine-level auxiliary spins. The common root has a fixed positive field on each original site for the clamped calculation. Root symmetrization leaves every even window moment and the partition unchanged.",
        "normalization": "Each original site meets one fine star edge and one root edge. The auxiliary signs use the flat prior. The integer scale to drop is 2^8*(A_j B_j A_h B_h)^32, with ratios exp(2j)=A_j/B_j and exp(2h)=A_h/B_h. Z is then normalized by the same native integer partition at both strengths.",
        "transfer": "Integer 4-by-4 planes connected by [[3,2],[2,3]] tensor factors. Sum over sixteen bottom auxiliary assignments per slab. Clamp the last two marks in the right slab, then join centrally and group by the first two marks in the left slab.",
        "zero_star_exact_check": "All sixteen integer weights equal 2^8 times the earlier independent native sign-clamped weights.",
        "h1_selection_uses_partition_only": training,
        "frozen_strengths": [one, two],
        "return_proof": [
            "B(t)=Z(t)^4 times the residual after subtracting 2 times the product of the four positive-root means. The reference measure stays the native cube with independent flat auxiliary signs.",
            "Under the four-copy Hadamard transform, added fine edges have nonnegative same-color coefficients and the root field acts in T only. At each unmarked fine auxiliary site all four color parities agree, so the sum of fine-edge Taylor orders is even.",
            "The three non-T colors each have one marked insertion. Since every bond supplies two degrees of one color, the site parity rule forces even total order of the root field as well. Scaling both couplings by sqrt(t) therefore gives a nonnegative integer-power series B(t).",
            "The constant term is native K, with fine and root stars absent. The combination (4B(1/4)-B(1))/3 preserves that constant, cancels degree one, and has negative multipliers on higher degrees.",
        ],
        "return_exact": returned, "return_decimal": _decimal(returned),
        "strict_rational_K_lower": lower, "strict_rational_K_lower_decimal": _decimal(lower),
        "independent_native_four_point_audit": {"source": NATIVE.name, "F": audit["F"], "K": audit["K"],
                                                "K_decimal": audit["K_decimal"]},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    result = calculate(_compile())
    pending = args.output.with_suffix(".pending")
    pending.write_text(json.dumps(result, indent=2, default=str, allow_nan=False) + "\n")
    pending.replace(args.output)
    print(f"Return {result['return_decimal']}; strict rational lower {result['strict_rational_K_lower']}", flush=True)


if __name__ == "__main__":
    main()
