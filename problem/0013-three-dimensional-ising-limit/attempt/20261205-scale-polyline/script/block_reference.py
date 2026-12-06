# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Finite hierarchical block-magnetization law and exact mixed window moments."""

import argparse
from collections.abc import Mapping
from itertools import combinations_with_replacement
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
MARKED_CORNERS = (0, 3, 5, 6)
WINDOW_PAIRS = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
WICK_PAIRS = ((0, 5), (1, 4), (2, 3))
QUARTICS = (0.05, 0.15, 0.30)
LOG_LEAF = np.full(2, -math.log(2))


def _physical_sides(side):
    if not isinstance(side, int) or side < 2 or side & (side - 1):
        raise ValueError("L must be a power of two, at least 2")
    return tuple(2**j for j in range(1, side.bit_length()))


def _logsum(log_values):
    peak = np.max(log_values)
    if peak == -np.inf:
        return -np.inf
    return float(peak + np.log(np.exp(log_values - peak).sum()))


def _log_convolve(left, right):
    """Convolve nonnegative coefficients stored as logs, with log(0) = -inf.

    Array indices represent numbers of positive leaves. The shift in logsumexp
    is local to each coefficient, so later tilts can access even remote tails.
    """
    full_length = len(left) + len(right) - 1
    left_support = np.flatnonzero(np.isfinite(left))
    right_support = np.flatnonzero(np.isfinite(right))
    result = np.full(full_length, -np.inf)
    if not left_support.size or not right_support.size:
        return result
    offset = left_support[0] + right_support[0]
    left = left[left_support[0] : left_support[-1] + 1]
    right = right[right_support[0] : right_support[-1] + 1]
    size = len(left) + len(right) - 1
    values = result[offset : offset + size]
    reverse = right[::-1]
    symmetric = np.array_equal(left, reverse) or (
        np.array_equal(left, left[::-1]) and np.array_equal(right, reverse)
    )
    count = (size + 1) // 2 if symmetric else size
    for index in range(count):
        low = max(0, index - len(right) + 1)
        high = min(len(left), index + 1)
        start = len(right) - 1 - index
        values[index] = _logsum(left[low:high] + reverse[start + low : start + high])
    if symmetric:
        values[count:] = values[: size - count][::-1]
    return result


def _unmarked_powers(log_probability):
    pair = _log_convolve(log_probability, log_probability)
    quartet = _log_convolve(pair, pair)
    octet = _log_convolve(quartet, quartet)
    return pair, octet


def _tilt(log_probability, scaled_square, a, u):
    with np.errstate(over="raise", invalid="raise"):
        potential = (a - u * scaled_square) * scaled_square
        potential -= np.max(potential)
        log_weight = log_probability + potential
    normalizer = _logsum(log_weight)
    if not np.isfinite(normalizer):
        raise ArithmeticError("the tilted block has no finite normalizer")
    return log_weight - normalizer, potential - normalizer


def _fit_quadratic(log_prior, scaled_square, quartic):
    def second_moment(a):
        log_probability, _ = _tilt(log_prior, scaled_square, a, quartic)
        return float(np.exp(log_probability) @ scaled_square)

    if not scaled_square.min() < 1 < scaled_square.max():
        raise ValueError("target second moment must lie inside the block's support")
    lower, upper = -1.0, 1.0
    while second_moment(lower) >= 1:
        lower *= 2
    while second_moment(upper) <= 1:
        upper *= 2
    for _ in range(64):
        midpoint = lower + (upper - lower) / 2
        moment = second_moment(midpoint)
        if abs(moment - 1) <= 2e-13:
            return midpoint
        if moment < 1:
            lower = midpoint
        else:
            upper = midpoint
    raise ArithmeticError("could not resolve calibrated block second moment")


def _window_moments(log_child, pair, log_root_factor):
    leaves = len(log_child) - 1
    positive = np.full_like(log_child, -np.inf)
    first = leaves // 2 + 1
    child_mean = (2 * np.arange(first, leaves + 1) - leaves) / leaves
    positive[first:] = log_child[first:] + np.log(child_mean)

    one_positive = _log_convolve(_log_convolve(positive, log_child), pair)
    two_positive = _log_convolve(_log_convolve(positive, positive), pair)
    mixed_signs = _log_convolve(_log_convolve(positive, positive[::-1]), pair)

    def expectation(left, right):
        return math.exp(_logsum(_log_convolve(left, right) + log_root_factor))

    # The root is invariant under spin flip and permutations of its eight
    # children. Positive integrals are combined only after the final tilt.
    second_terms = (
        2 * expectation(one_positive, one_positive),
        -2 * expectation(one_positive, one_positive[::-1]),
    )
    fourth_terms = (
        2 * expectation(two_positive, two_positive),
        -8 * expectation(two_positive, mixed_signs),
        6 * expectation(two_positive, two_positive[::-1]),
    )
    return math.fsum(second_terms), math.fsum(fourth_terms), {
        "w2_sum_absolute_terms": math.fsum(map(abs, second_terms)),
        "w4_sum_absolute_terms": math.fsum(map(abs, fourth_terms)),
    }


def _ordered_stages(physical_sides, stages):
    if isinstance(stages, Mapping):
        stages = [stages[width] for width in physical_sides]
    if len(stages) != len(physical_sides):
        raise ValueError("supply one potential for every block side 2, 4, ..., L")
    return stages


def _block_transition(log_child, width, j, stage, calibrate):
    if stage.get("j", j) != j or stage.get("side", width) != width:
        raise ValueError(f"expected level {j} at block side {width}")
    d, u = float(stage["d"]), float(stage["u"])
    if not (math.isfinite(d) and d > 0 and math.isfinite(u)):
        raise ValueError(f"expected finite d > 0 and finite u at side {width}")
    pair, log_prior = _unmarked_powers(log_child)
    with np.errstate(over="raise", invalid="raise"):
        scaled_square = ((2 * np.arange(width**3 + 1) - width**3) / d) ** 2
    a = _fit_quadratic(log_prior, scaled_square, u) if calibrate else float(stage["a"])
    if not math.isfinite(a):
        raise ValueError(f"expected finite a at side {width}")
    log_probability, log_factor = _tilt(log_prior, scaled_square, a, u)
    probability = np.exp(log_probability)
    stats = {
        "j": j, "side": width, "a": a, "d": d, "u": u,
        "second_moment_scaled": float(probability @ scaled_square),
        "min_log_probability": float(np.min(log_probability)),
        "aligned_edge_log_probability": float(log_probability[0]),
        "probability_sum_error": abs(float(probability.sum()) - 1),
    }
    return log_probability, log_factor, pair, stats


def _reference(side, stages, *, calibrate):
    physical_sides = _physical_sides(side)
    stages = _ordered_stages(physical_sides, stages)

    log_child = LOG_LEAF
    levels = []
    for j, (width, stage) in enumerate(zip(physical_sides, stages), start=1):
        log_probability, log_factor, pair, stats = _block_transition(log_child, width, j, stage, calibrate)
        levels.append(stats)
        if width == side:
            if stats["a"] == 0 and stats["u"] == 0:
                w2, w4 = 0.0, 0.0
                rounding = {"w2_sum_absolute_terms": 0.0, "w4_sum_absolute_terms": 0.0}
            else:
                w2, w4, rounding = _window_moments(log_child, pair, log_factor)
        log_child = log_probability

    wick = 3 * w2 * w2
    return {
        "L": side, "shift": -side / 4, "marked_corners": MARKED_CORNERS,
        "C": [[None if i == j else w2 for j in range(4)] for i in range(4)],
        "F": w4, "K": wick - w4, "pair": wick,
        "w1": 0.0, "w2": w2, "w4": w4,
        "levels": levels, "rounding": rounding,
    }


def exact_reference(L, stages):
    """Evaluate frozen {d, a, u} stages, in ascending order of block side.

    Alternatively pass a mapping from physical side to stage. C holds mixed
    entries only, and K is the negative connected four-window moment.
    """
    return _reference(L, stages, calibrate=False)


def calibrate_root_variance(L, prior_levels, d, u):
    """Find the root a with E[(S/d)^2] = 1 after applying frozen lower levels."""
    physical_sides = _physical_sides(L)
    prior_levels = _ordered_stages(physical_sides[:-1], prior_levels)
    log_probability = LOG_LEAF
    for j, (width, stage) in enumerate(zip(physical_sides, prior_levels), start=1):
        log_probability, _, _, _ = _block_transition(log_probability, width, j, stage, False)
    _, _, _, stats = _block_transition(log_probability, L, len(physical_sides), {"d": d, "u": u}, True)
    return stats["a"]


def _native_replica(side, replica):
    path = HERE.parent / "output" / "raw" / "ensemble" / "native" / f"L{side}" / f"replica-{replica:02}.npz"
    with np.load(path, allow_pickle=False) as data:
        metadata = json.loads(data["metadata"].item())
        block = data["block"]
        marks = data["mark"] if replica >= 4 else None
    if metadata["L"] != side or metadata["replica"] != replica or metadata["ensemble"] != "native":
        raise ValueError(f"unexpected native metadata in {path}")
    if block.shape != (metadata["kept"], side // 2, side // 2, side // 2):
        raise ValueError(f"unexpected block shape in {path}")

    if replica < 4:
        second_moments = []
        for width in _physical_sides(side):
            second_moments.append(float(np.mean(np.square(block, dtype=np.int64))))
            if width < side:
                parent = side // width // 2
                block = block.reshape(-1, parent, 2, parent, 2, parent, 2).sum(
                    axis=(2, 4, 6), dtype=np.int32
                )
        return metadata, second_moments

    if marks.shape != (metadata["kept"], 4) or metadata["mark_corners"] != list(MARKED_CORNERS):
        raise ValueError(f"unexpected window definition in {path}")
    pairs = [float(np.mean(marks[:, i] * marks[:, j])) for i, j in WINDOW_PAIRS]
    return metadata, [float(np.mean(marks**2)), float(np.mean(marks.prod(axis=1))), *pairs]


def _native_summary(values):
    variance, fourth, *pairs = map(float, values)
    c = math.fsum(pairs) / len(pairs)
    wick = math.fsum(pairs[i] * pairs[j] for i, j in WICK_PAIRS)
    return {"V": variance, "C": c, "F": fourth, "pair": wick, "K": wick - fourth}


def compare_native(reference, native):
    """Normalize exact mixed moments by held-out native reference values."""
    c, f, k = (reference[key] for key in ("w2", "F", "K"))
    unit = native["V"] ** 2
    return {
        "C_over_native_C": c / native["C"],
        "C_over_native_V": c / native["V"],
        "F_over_native_V_squared": f / unit,
        "K_over_native_V_squared": k / unit,
        "pair_over_native_pair": reference["pair"] / native["pair"],
        "K_over_C_squared": k / c**2 if c else None,
    }


def pilot(side):
    replicas = [_native_replica(side, replica) for replica in range(8)]
    metadata = [meta for meta, _ in replicas]
    if len({(meta["J"], meta["kept"]) for meta in metadata}) != 1:
        raise ValueError(f"inconsistent native sampling metadata at L={side}")
    second_moments = np.mean([moments for _, moments in replicas[:4]], axis=0)
    native_samples = np.array([moments for _, moments in replicas[4:]])
    native = _native_summary(native_samples.mean(axis=0))
    deleted = [_native_summary(np.delete(native_samples, i, axis=0).mean(axis=0)) for i in range(4)]
    errors = {
        field: math.sqrt(3) * float(np.std([row[field] for row in deleted])) for field in native
    }

    designs = []
    for quartic in QUARTICS:
        stages = [{"d": math.sqrt(second), "u": quartic} for second in second_moments]
        result = _reference(side, stages, calibrate=True)
        c, f, k = (result[key] for key in ("w2", "F", "K"))
        designs.append({
            "u": quartic, "levels": result["levels"], "C": c, "F": f, "K": k,
            **compare_native(result, native), "rounding": result["rounding"],
        })
    return {
        "L": side, "beta": metadata[0]["J"], "native_kept_per_replica": metadata[0]["kept"],
        "native_training_block_second_moment": second_moments.tolist(),
        "native_validation": {key: {"estimate": value, "se": errors[key]} for key, value in native.items()},
        "native_validation_K_over_V_squared": native["K"] / native["V"] ** 2,
        "design": designs,
    }


def _enumerate_l4(stages):
    # Enumerate all 256 leaf assignments in a 2^3 block, then every multiset
    # of eight possible block sums with its ordered-arrangement multiplicity.
    d, a, u = (stages[0][key] for key in ("d", "a", "u"))
    weights = np.zeros(9)
    for state in range(256):
        count = state.bit_count()
        x = (2 * count - 8) / d
        weights[count] += math.exp(a * x**2 - u * x**4)
    log_weights = np.log(weights)
    d, a, u = (stages[1][key] for key in ("d", "a", "u"))
    rows = []
    for counts in combinations_with_replacement(range(9), 8):
        x = (2 * sum(counts) - 64) / d
        multiplicity = math.factorial(8)
        for count in np.bincount(counts):
            multiplicity //= math.factorial(int(count))
        log_weight = math.log(multiplicity) + sum(log_weights[i] for i in counts) + a * x**2 - u * x**4
        elementary = [1., 0., 0., 0., 0.]
        for count in counts:
            mark = (count - 4) / 4
            for degree in range(4, 0, -1):
                elementary[degree] += mark * elementary[degree - 1]
        rows.append((log_weight, elementary[2] / math.comb(8, 2), elementary[4] / math.comb(8, 4)))
    log_weight, second, fourth = np.array(rows).T
    weight = np.exp(log_weight - _logsum(log_weight))
    return np.array([weight @ second, weight @ fourth])


def verify():
    enumeration = []
    for stages in (
        [{"d": 4., "a": .6, "u": .15}, {"d": 16., "a": .8, "u": .07}],
        [{"d": 4., "a": -.8, "u": .07}, {"d": 16., "a": -.6, "u": .20}],
        [{"d": 4., "a": .0, "u": .0}, {"d": 64., "a": 90., "u": .00}],
    ):
        result = exact_reference(4, stages)
        reducer = np.array([result["w2"], result["w4"]])
        direct = _enumerate_l4(stages)
        np.testing.assert_allclose(reducer, direct, rtol=2e-12, atol=2e-14)
        enumeration.append({"levels": stages, "max_abs_error": float(np.max(np.abs(reducer - direct)))})

    # At zero potential the 8^3-leaf aligned edge has probability 2^-512.
    # A later positive quadratic promotes those coefficients into the bulk.
    side = 8
    leaves = side**3
    stages = [{"d": float(width**3), "a": 0., "u": 0.} for width in _physical_sides(side)]
    untilted = exact_reference(side, stages)
    assert untilted["w2"] == untilted["w4"] == 0
    edges = untilted["levels"][-1]["aligned_edge_log_probability"]
    np.testing.assert_allclose(edges, -leaves * math.log(2), rtol=0, atol=1e-12)
    stages[-1]["a"] = 580.
    lifted = exact_reference(side, stages)
    counts = np.arange(leaves + 1)
    total = 2 * counts - leaves
    log_prior = np.array([math.log(math.comb(leaves, int(k))) for k in counts]) - leaves * math.log(2)
    log_weight = log_prior + 580 * (total / leaves) ** 2
    exact_log_prob = log_weight - _logsum(log_weight)
    probability = np.exp(exact_log_prob)
    second = (total**2 - leaves) / (leaves * (leaves - 1))
    fourth = (
        total**4 - (6 * leaves - 8) * total**2 + 3 * leaves * (leaves - 2)
    ) / math.prod(leaves - i for i in range(4))
    tail_checked = np.array([lifted["w2"], lifted["w4"], lifted["levels"][-1]["aligned_edge_log_probability"]])
    tail_exact = np.array([probability @ second, probability @ fourth, exact_log_prob[0]])
    np.testing.assert_allclose(tail_checked, tail_exact, rtol=2e-12, atol=2e-13)
    return {
        "direct_L4_enumeration": enumeration,
        "strong_L8_tail_tilt": {
            "aligned_log_probability_before": edges,
            "aligned_log_probability_after": float(tail_exact[-1]),
            "max_abs_error": float(np.max(np.abs(tail_checked - tail_exact))),
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, nargs="+", default=(8, 16, 32))
    parser.add_argument("--output", type=Path)
    parser.add_argument("--native-report", type=Path, help="pilot report with held-out native moments")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--verify", action="store_true")
    mode.add_argument("--schedule", type=Path, nargs="+")
    options = parser.parse_args()
    if options.verify:
        report = verify()
    elif options.schedule:
        native_by_size = {}
        if options.native_report:
            native_report = json.loads(options.native_report.read_text())
            native_by_size = {
                row["L"]: {key: value["estimate"] for key, value in row["native_validation"].items()}
                for row in native_report["size"]
            }
        results = []
        for path in options.schedule:
            schedule = json.loads(path.read_text())
            result = exact_reference(schedule["L"], schedule["levels"])
            if result["L"] in native_by_size:
                result["vs_native"] = compare_native(result, native_by_size[result["L"]])
            results.append(result)
        report = results[0] if len(results) == 1 else {"size": results}
    else:
        report = {
            "reference": "independent binary leaves with one quadratic-quartic potential for every dyadic block",
            "calibration": "replicas 0–3 determine d^2 = native block second moment; a sets the reference scaled second moment to 1 at each stage",
            "comparison": "replicas 4–7 estimate native window quantities, with delete-one-replica jackknife standard errors",
            "validation": verify(),
            "size": [pilot(side) for side in sorted(set(options.side))],
        }
    payload = json.dumps(report, indent=2, allow_nan=False) + "\n"
    if options.output:
        options.output.write_text(payload)
    else:
        print(payload, end="")
