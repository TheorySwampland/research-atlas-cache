# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Train local signed dyadic actions and return their four-window partition signal."""

import argparse
import csv
from decimal import Decimal, localcontext
from fractions import Fraction
from functools import cache
from itertools import combinations, product
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "signed-scale"
OUTPUT = HERE.parent / "output" / "signed-scale-run.json"
PREVIOUS = HERE.parent / "output"
CORNERS = [0, 3, 5, 6]
BETA = 0.221654626
TRAIN = tuple(range(4))
HOLDOUT = tuple(range(4, 8))
TOTAL = Fraction(1, 5)
H = Fraction(1, 4)
NODE_COUNTS = (8, 9, 10, 11, 12, 14, 16, 18, 20)
S = 3.6
TARGET = 1e-4
SERIES_TERMS = 48
LONG = np.longdouble
PAIRS = tuple(combinations(range(4), 2))
PAIR_LEFT, PAIR_RIGHT = np.array(PAIRS).T
MATCHINGS = ((0, 5), (1, 4), (2, 3))
PROBE_SIGNS = tuple(product((-1, 1), repeat=2))
PARITY = np.array([eps*delta for eps, delta in PROBE_SIGNS], dtype=LONG)
WH = np.array([[(-1)**((k & mask).bit_count()) for k in range(8)] for mask in (0, 4, 2, 1, 6, 5, 3)])


def write(path, record):
    pending = path.with_suffix(".pending")
    pending.write_text(json.dumps(record, indent=2, allow_nan=False) + "\n")
    pending.replace(path)


def integer_features(block):
    """Sum exact squared raw parent counts and all six local Walsh contrasts."""
    depth = block.shape[1].bit_length()
    matrix = np.empty((len(block), depth, 3), dtype=np.int64)
    for start in range(0, len(block), 128):
        end = min(start + 128, len(block))
        child = block[start:end].astype(np.int32)
        first = np.square(child, dtype=np.int64).sum(axis=(1, 2, 3))
        matrix[start:end, 0] = first[:, None]
        for j in range(1, depth):
            parents = child.shape[1] // 2
            groups = (child.reshape(len(child), parents, 2, parents, 2, parents, 2)
                      .transpose(0, 1, 3, 5, 2, 4, 6).reshape(len(child), -1, 8))
            modes = np.einsum("nqc,kc->nqk", groups, WH, dtype=np.int64)
            if np.any(np.square(modes, dtype=np.int64).sum(axis=2) > 8*np.square(groups, dtype=np.int64).sum(axis=2)):
                raise ArithmeticError("parent Walsh modes exceed the Parseval bound")
            squares = np.square(modes, dtype=np.int64).sum(axis=1)
            matrix[start:end, j] = np.column_stack((squares[:, 0], squares[:, 1:4].sum(axis=1),
                                                    squares[:, 4:7].sum(axis=1)))
            child = modes[:, :, 0].reshape(len(child), parents, parents, parents).astype(np.int32)
        np.testing.assert_array_equal(child.reshape(-1), block[start:end].sum(axis=(1, 2, 3), dtype=np.int64))
    return matrix


def get_replica(boundary, side, replica):
    if boundary == "periodic":
        source = HERE.parent / "output" / "raw" / "ensemble" / "native" / f"L{side}" / f"replica-{replica:02d}.npz"
    else:
        source = HERE.parent / "output" / "raw" / "wick-path" / "free" / f"L{side}" / f"wick-path-replica-{replica:02d}.npz"
    cache = RAW / f"{boundary}-L{side}-replica-{replica:02d}.npz"
    with np.load(source, allow_pickle=False) as data:
        metadata = json.loads(data["metadata"].item())
        marks = data["mark"]
        if (metadata["L"] != side or metadata["J"] != BETA or metadata["replica"] != replica
                or metadata["mark_corners"] != CORNERS or len(marks) != metadata["kept"]
                or metadata["split"] != ("train" if replica in TRAIN else "validation")):
            raise ValueError(f"unexpected native snapshot format in {source}")
        if (boundary == "periodic" and metadata.get("ensemble") != "native"
                or boundary == "free" and metadata.get("boundary") != "free"):
            raise ValueError(f"wrong native boundary label in {source}")
        if cache.exists() and cache.stat().st_mtime >= source.stat().st_mtime:
            with np.load(cache, allow_pickle=False) as saved:
                features = saved["feature"]
        else:
            block = data["block"]
            if block.shape != (len(marks), side//2, side//2, side//2):
                raise ValueError(f"invalid dyadic array in {source}")
            features = integer_features(block)
            pending = cache.with_name(cache.name + ".pending.npz")
            np.savez_compressed(pending, feature=features)
            pending.replace(cache)
    if features.shape != (len(marks), side.bit_length()-1, 3) or marks.shape != (len(marks), 4):
        raise ArithmeticError(f"cached features or native marks have wrong shape in {source}")
    if not np.isfinite(marks).all() or np.any(np.abs(marks) > 1+1e-12):
        raise ValueError(f"invalid original normalized windows in {source}")
    return marks.astype(LONG), features, str(source.relative_to(HERE.parent / "output"))


def ess(weights):
    flattened = np.asarray(weights).reshape(-1)
    total = np.sum(flattened)
    score = total**2 / np.sum(flattened**2)
    return {"ess": float(score), "fraction": float(score / len(flattened)),
            "largest_weight_fraction": float(np.max(flattened) / total)}


def replica_mean_se(values):
    return {"value": float(values.mean()), "replica_se": float(values.std(ddof=1) / np.sqrt(len(values)))}


def layer_shares(depth, allocation):
    allocation = allocation.removeprefix("torus-cap-")
    if allocation == "equal":
        return [TOTAL / depth]*depth
    with localcontext() as context:
        context.prec = 45
        root_two = Decimal(2).sqrt()
        raw = [int((Decimal(10)**12 * root_two**(j-depth)).to_integral_value()) for j in range(1, depth+1)]
    shares = [TOTAL * Fraction(x, sum(raw)) for x in raw]
    if sum(shares) != TOTAL:
        raise ArithmeticError("geometric shares must have the exact total budget")
    return shares


def freeze(training_features, side, allocation):
    depth = side.bit_length()-1
    inherited = np.zeros(training_features.shape[:2], dtype=LONG)
    root_moment = training_features[:, :, -1, 0]
    root_variance = Fraction(int(root_moment.sum(dtype=np.int64)), root_moment.size * side**6)
    frozen = []
    support_pieces = []
    lambda_sup = Fraction(0)
    for j, lam in enumerate(layer_shares(depth, allocation)):
        volume = 8**(j+1)
        parent_count = (side**3)//volume
        group = training_features[:, :, j]
        n = group.shape[0]*group.shape[1]*parent_count
        v = Fraction(int(group[:, :, 0].sum(dtype=np.int64)), n)
        if v <= 0:
            raise ArithmeticError("native training parent second moment is zero")
        cap_fields = {}
        if allocation.startswith("torus-cap-"):
            if root_variance <= 0:
                raise ArithmeticError("native training whole-torus second moment is zero")
            # Round the square root down so the exact frozen coupling is rational.
            cap_squared = min(Fraction(1), Fraction(2**(j+1), side) * v / (volume**2 * root_variance))
            precision = 10**12
            cap = Fraction(math.isqrt(cap_squared.numerator * precision**2 // cap_squared.denominator), precision)
            cap_fields = {"uncapped_layer_share": str(lam), "torus_feedback_cap": str(cap),
                          "training_root_variance": str(root_variance)}
            lam *= cap
        original = group[:, :, 0].mean(axis=1) / parent_count
        weights = np.exp(inherited - inherited.max())
        scores = {}
        if j:
            for name, k in (("axis", 1), ("face", 2)):
                scores[name] = float(np.sum(weights*group[:, :, k]) / (3*parent_count*weights.sum()))
            direction = max(scores, key=scores.get)
        else:
            direction = "uniform"
        mode = ("uniform", "axis", "face").index(direction)
        multiplicity = 1 if j == 0 else 3
        coefficient = lam / (2*v*parent_count*multiplicity)
        between = ((1, 1, 1) if mode == 0 else ((Fraction(1, 3), Fraction(-1, 3), -1) if mode == 1
                                               else (Fraction(-1, 3), Fraction(-1, 3), 1)))
        inherited += group[:, :, mode] * (LONG(coefficient.numerator) / coefficient.denominator)
        support_pieces.append(lam * volume**2 / (2*v*multiplicity))
        lambda_sup += lam * volume**2/v
        frozen.append({
            **cap_fields,
            "j": j+1, "side": 2**(j+1), "parent_count": parent_count, "spins_per_parent": volume,
            "lambda": str(lam), "direction": direction, "v_train_exact": str(v),
            "v_train": replica_mean_se(original),
            "inherited_axis_and_face_mean_D_squared": scores,
            "increment_per_squared_mode_per_parent_exact": str(coefficient),
            "pair_sign_factor_by_child_hamming_distance": list(map(str, between)),
            "coarse_child_mean_pair_coefficients_exact":
                [str(lam * (volume//8)**2 * factor / (v*parent_count)) for factor in between],
            "train_inherited_importance": ess(weights), "train_after_importance": ess(np.exp(inherited-inherited.max())),
        })
    largest = max(range(1, depth), key=lambda j: support_pieces[j])
    support = support_pieces[0] + support_pieces[largest]
    witness_size = side//2
    selected = frozen[largest]["direction"]
    x, y, _ = np.indices((witness_size,)*3, sparse=True)
    child_width = 2**(largest-1)
    parity = x//child_width if selected == "axis" else x//child_width+y//child_width
    cell = np.broadcast_to(8*(1-2*(parity % 2)), (1,)+(witness_size,)*3)
    features = integer_features(cell)[0]
    exact_witness = sum(Fraction(row["increment_per_squared_mode_per_parent_exact"])
                        * int(features[j, ("uniform", "axis", "face").index(row["direction"])])
                        for j, row in enumerate(frozen))
    if exact_witness != support:
        raise ArithmeticError("pure Walsh configuration did not saturate the telescoped support bound")
    return frozen, support, lambda_sup, largest+1


def evaluate_action(features, frozen):
    running = np.zeros(features.shape[:2], dtype=LONG)
    layer_results = []
    live_lambda = np.zeros(features.shape[0], dtype=LONG)
    for j, stage in enumerate(frozen):
        before = np.exp(running)
        mode = ("uniform", "axis", "face").index(stage["direction"])
        factor = Fraction(stage["increment_per_squared_mode_per_parent_exact"])
        increment = (LONG(factor.numerator) / factor.denominator) * features[:, :, j, mode]
        running += increment
        after = np.exp(running)
        v = features[:, :, j, 0].mean(axis=1) / stage["parent_count"]
        native_ratio = v / stage["v_train"]["value"]
        live_lambda += float(Fraction(stage["lambda"])) * native_ratio
        layer_results.append({"j": j+1, "v_native_holdout": replica_mean_se(v),
                              "relative_native_v": replica_mean_se(native_ratio),
                              "native_increment_mean": float(increment.mean()),
                              "native_increment_standard_deviation": float(increment.std()),
                              "native_cumulative_standard_deviation": float(running.std()),
                              "physical_partition_ratio": replica_mean_se(after.mean(axis=1)),
                              "physical_increment_partition_ratio": replica_mean_se(after.mean(axis=1) / before.mean(axis=1)),
                              "holdout_after_importance": ess(after)})
    return running, layer_results, replica_mean_se(live_lambda)


def marginal_total_variation(features, frozen, full_action):
    """Distance between the actual microscopic Gibbs laws, estimated from native draws."""
    rows = []
    terminal = np.exp(full_action)
    coarse_action = np.zeros_like(full_action)
    for retained in range(len(frozen)+1):
        coarse = np.exp(coarse_action)

        def distance(selection):
            w = terminal[selection]
            v = coarse[selection]
            return float(np.mean(np.abs(w/w.mean()-v/v.mean())) / 2)

        indices = np.arange(len(features))
        full = distance(indices)
        deletions = np.array([distance(indices[indices != k]) for k in indices])
        se = math.sqrt(len(indices)-1) * deletions.std()
        rows.append({"retained_coarsest_layers": retained, "distance": full, "replica_se": float(se)})
        if retained < len(frozen):
            j = len(frozen)-1-retained
            stage = frozen[j]
            mode = ("uniform", "axis", "face").index(stage["direction"])
            coefficient = Fraction(stage["increment_per_squared_mode_per_parent_exact"])
            coarse_action += (LONG(coefficient.numerator) / coefficient.denominator) * features[:, :, j, mode]
    if rows[-1]["distance"] > 1e-12:
        raise ArithmeticError("retaining all layers must reproduce the same Gibbs law")
    return rows


@cache
def nodes_and_weights(n):
    nodes = tuple(Fraction(float(.625 - .375*math.cos(math.pi*k/(n-1)))) for k in range(n))
    weights = tuple(math.prod(-other / (node-other) for k, other in enumerate(nodes) if i != k)
                    for i, node in enumerate(nodes))
    if sum(weights) != 1 or any(sum(w*x**r for w, x in zip(weights, nodes)) for r in range(1, n)):
        raise ArithmeticError("Chebyshev interpolation weights do not reproduce constants and powers")
    return nodes, weights


def _complete_symmetric(nodes, terms):
    h = np.zeros(terms, dtype=LONG)
    h[0] = 1
    for node in nodes:
        value = LONG(node.numerator) / node.denominator
        for k in range(1, terms):
            h[k] += value * h[k-1]
    return h


def stable_kernel(q, nodes):
    n = len(nodes)
    # Divided differences of x^m are complete homogeneous symmetric sums.
    # The zero node contributes no extra monomials. Terms after 48 are bounded separately.
    h = _complete_symmetric(nodes, SERIES_TERMS)
    correction = np.zeros(q.shape, dtype=LONG)
    for r in range(SERIES_TERMS-1, -1, -1):
        correction = correction*q + h[r] / LONG(math.factorial(n+r))
    node_product = math.prod(nodes)
    scale = LONG(node_product.numerator) / node_product.denominator
    return 1 - (-1)**n * scale * q**n * correction


def support_bound(nodes, sup_q):
    n = len(nodes)
    exponential_upper = 3 ** math.ceil(sup_q)
    prefix = math.prod(nodes) * sup_q**n / math.factorial(n)
    remainder = prefix * exponential_upper
    ratio = sup_q / (SERIES_TERMS+1)
    if ratio >= 1:
        raise ArithmeticError("series truncation bound is not available on this frozen support")
    kernel_tail = prefix * sup_q**SERIES_TERMS / math.factorial(SERIES_TERMS) / (1-ratio)
    return remainder, kernel_tail


def lambda_bound(nodes, value, s=S):
    if s <= 1 or s*value >= 1:
        return None
    return (3 * (1-s*value)**(-2.5) * float(math.prod(nodes))) / (s-1)**len(nodes)


def physical_observations(marks, v_train):
    x = marks / np.sqrt(v_train)
    h = LONG(H.numerator) / H.denominator
    return np.stack([(1+h*(x[:, :, 0]+eps*x[:, :, 1])**2/2)
                      * (1+h*(x[:, :, 2]+delta*x[:, :, 3])**2/2)
                     for eps, delta in PROBE_SIGNS], axis=2)


def four_from_partitions(partitions):
    return np.sum(partitions * PARITY, axis=-1) / (4*float(H)**2)


def _replica_statistics(pair, square, extrapolated, v_train):
    def estimates(c, v, fourth):
        wick = sum(c[i]*c[j] for i, j in MATCHINGS) / v**2
        f = fourth*v_train**2/v**2
        return np.array([v, wick, f, wick-f], dtype=LONG)

    center = estimates(pair.mean(axis=0), square.mean(), extrapolated.mean())
    deleted = np.stack([estimates(np.delete(pair, k, axis=0).mean(axis=0), np.delete(square, k).mean(),
                                    np.delete(extrapolated, k).mean()) for k in range(len(pair))])
    error = np.sqrt((len(pair)-1) * ((deleted - deleted.mean(axis=0))**2).mean(axis=0))
    return {name: {"value": float(value), "replica_se": float(se)}
            for name, value, se in zip(("native_V", "W_over_native_V_squared", "returned_F_over_native_V_squared",
                                        "returned_K_over_native_V_squared"), center, error)}


def endpoint_diagnostic(marks, q, v_train):
    weight = np.exp(q)
    physical = physical_observations(marks, v_train)
    partition = (weight[:, :, None]*physical).mean(axis=1)
    f = four_from_partitions(partition)*v_train**2
    pair = marks[:, :, PAIR_LEFT]*marks[:, :, PAIR_RIGHT]
    c = (weight[:, :, None]*pair).mean(axis=1)
    v = (marks**2).mean(axis=2)
    v_current = (weight*v).mean(axis=1)
    reference_nodes = nodes_and_weights(16)[0]
    reference_weight = stable_kernel(q, reference_nodes)
    returned = four_from_partitions((reference_weight[:, :, None]*physical).mean(axis=1))*v_train**2
    combined = np.column_stack((weight.mean(axis=1), c, f, v_current, v.mean(axis=1), pair.mean(axis=1), returned))

    def transform(row):
        z = row[0]
        pairs = row[1:7]/z
        fourth, current_v, native_v = row[7]/z, row[8]/z, row[9]
        k = sum(pairs[i]*pairs[j] for i, j in MATCHINGS)-fourth
        original_pairs = row[10:16]
        returned_k = sum(original_pairs[i]*original_pairs[j] for i, j in MATCHINGS) - row[16]
        return np.array([z, current_v, k/native_v**2, k/current_v**2, (k-returned_k)/native_v**2], dtype=LONG)

    center = transform(combined.mean(axis=0))
    deleted = np.stack([transform(np.delete(combined, i, axis=0).mean(axis=0)) for i in range(len(combined))])
    se = np.sqrt((len(combined)-1)*((deleted-deleted.mean(axis=0))**2).mean(axis=0))
    return {key: {"value": float(value), "replica_se": float(error)} for key, value, error in zip(
        ("Z_t1", "V_t1", "K_t1_over_native_V_squared", "K_t1_over_V_t1_squared",
         "paired_K_t1_minus_returned_K_over_native_V_squared"), center, se)}


def diagnostics(marks, q, v_train, sup_q, lambda_estimate, lambda_sup):
    physical = physical_observations(marks, v_train)
    pair = (marks[:, :, PAIR_LEFT] * marks[:, :, PAIR_RIGHT]).mean(axis=1)
    square = (marks**2).mean(axis=(1, 2))
    all_summary, all_detail = [], []
    for n in NODE_COUNTS:
        nodes, weights = nodes_and_weights(n)
        coefficients = np.array([LONG(x.numerator) / x.denominator for x in weights])
        stable = stable_kernel(q, nodes)
        extrapolated = (physical * stable[:, :, None]).mean(axis=1)
        estimated = _replica_statistics(pair, square, four_from_partitions(extrapolated), v_train)
        v = estimated["native_V"]["value"]
        proof, tail = support_bound(nodes, sup_q)
        proof_norm = float(proof) / v**2
        theoretical = lambda_bound(nodes, lambda_estimate)
        deterministic_lambda = lambda_bound(nodes, float(lambda_sup))
        rows = []
        per_node = []
        for node in nodes:
            t = LONG(node.numerator) / node.denominator
            base = np.exp(t*q)
            weighted = physical * base[:, :, None]
            partition = weighted.mean(axis=1)
            per_node.append(partition)
            rows.append({"t_binary_rational": str(node), "t": float(node),
                         "partition_vs_original": list(map(float, partition.mean(axis=0))),
                         "partition_replica_se": list(map(float, partition.std(axis=0, ddof=1) / 2)),
                         "F_X_t_unnormalized": replica_mean_se(four_from_partitions(partition)),
                         "background_partition_ratio": replica_mean_se(base.mean(axis=1)),
                         "background_importance": ess(base),
                         "physical_probe_min_ess_fraction": min(ess(weighted[:, :, k])["fraction"] for k in range(4))})
        literal = np.sum(np.stack(per_node) * coefficients[:, None, None], axis=0)
        norm = float(sum(map(abs, weights)))
        error = float(np.max(np.abs(four_from_partitions(literal) - four_from_partitions(extrapolated))))
        lower = estimated["returned_K_over_native_V_squared"]["value"] - proof_norm
        summary = {
            "node_count": n, "Lagrange_weight_l1_norm": norm,
            "source_input_abs_error_budget_for_1e_minus_4": TARGET / norm,
            "analytic_remainder_estimated_Lambda": theoretical,
            "analytic_remainder_deterministic_Lambda": deterministic_lambda,
            "deterministic_support_remainder_raw_exact": str(proof),
            "deterministic_support_remainder_raw": float(proof),
            "deterministic_support_remainder_in_estimated_native_units": proof_norm,
            "stable_series_tail_upper_bound_raw": float(tail),
            "literal_minus_stable_four_input_max_abs_in_training_units": error,
            "sampled_K_lower_using_deterministic_remainder": lower,
            **estimated,
        }
        all_summary.append(summary)
        all_detail.append({"node_count": n, "weights": list(map(float, coefficients)), "node": rows,
                           "stable_extrapolated_partition_vs_original": list(map(float, extrapolated.mean(axis=0)))})
    return all_summary, all_detail


def independent_audit(boundary, side):
    if boundary == "periodic":
        source = PREVIOUS / "replica-mean.tsv"
        with source.open() as stream:
            rows = np.array([[float(r[key]) for key in ("C", "F4", "V")]
                             for r in csv.DictReader(stream, delimiter="\t")
                             if int(r["L"]) == side and r["group"] == "native"])
        wick = lambda data: 3*data[0]**2
        f_idx, v_idx = 1, 2
        name = "independent previous periodic native replicas"
    else:
        subgroup = "free-orbit-confirm" if side == 8 else "free-orbit"
        folder = HERE.parent / "output" / "raw" / "wick-path" / subgroup / f"L{side}"
        values = []
        for replica in HOLDOUT:
            with np.load(folder / f"wick-path-orbit-{replica:02d}.npz", allow_pickle=False) as data:
                g = data["orbit"][:, :, :4]
            pair = (g[:, :, PAIR_LEFT] * g[:, :, PAIR_RIGHT]).sum(axis=1)
            f = sum(pair[:, i]*pair[:, j] for i, j in MATCHINGS) - 2*np.prod(g, axis=2).sum(axis=1)
            v = (g**2).sum(axis=1).mean(axis=1)
            values.append(np.r_[pair.mean(axis=0), f.mean(), v.mean()])
        rows = np.asarray(values)
        wick = lambda data: sum(data[i]*data[j] for i, j in MATCHINGS)
        f_idx, v_idx = 6, 7
        name = "independent free-bond FK orbit native audit"
    if len(rows) < 4:
        raise ValueError("independent audit expected at least four chains")

    def transform(data):
        mean = data.mean(axis=0)
        w = wick(mean)
        return np.array([mean[v_idx], mean[f_idx] / mean[v_idx]**2, (w-mean[f_idx]) / mean[v_idx]**2])

    point = transform(rows)
    deleted = np.array([transform(np.delete(rows, k, axis=0)) for k in range(len(rows))])
    spread = np.sqrt((len(rows)-1)*((deleted-deleted.mean(axis=0))**2).mean(axis=0))
    return {"source": name, "replicas": len(rows), **{
        name: {"value": float(value), "replica_se": float(error)}
        for name, value, error in zip(("V", "F_over_V_squared", "K_over_V_squared"), point, spread)}}


def verify_rank_one():
    marks = np.ones((1, 2, 4), dtype=LONG)
    marks[:, 1] *= -1
    physical = physical_observations(marks, 1)
    np.testing.assert_array_equal(four_from_partitions(physical), np.ones((1, 2)))
    q = np.full((1, 2), LONG("0.7"))
    largest = 0.
    for n in NODE_COUNTS:
        nodes, weights = nodes_and_weights(n)
        with localcontext() as context:
            context.prec = 85
            d = lambda x: Decimal(x.numerator) / x.denominator
            oracle = sum(d(w)*(d(x)*Decimal("0.7")).exp() for x, w in zip(nodes, weights))
        calculated = four_from_partitions((physical * stable_kernel(q, nodes)[:, :, None]).mean(axis=1))[0]
        error = abs(calculated-LONG(str(oracle)))
        largest = max(largest, float(error))
        if abs(float(oracle)-1) > float(support_bound(nodes, Fraction(7, 10))[0]) + 5e-16:
            raise ArithmeticError("rank-one constant benchmark exceeds deterministic support remainder")
    if largest > 5e-15:
        raise ArithmeticError("stable physical-node return differs from rank-one decimal oracle")
    for channel, expected in ((4, 1), (6, 2)):
        coarse = np.array([8*(-1)**((corner & channel).bit_count()) for corner in range(8)]).reshape(1, 2, 2, 2)
        features = integer_features(coarse)
        np.testing.assert_array_equal(features[0, 0], [512, 512, 512])
        np.testing.assert_array_equal(features[0, 1], [0, 4096*(expected == 1), 4096*(expected == 2)])
    return {"constant_rank_one_Q": "7/10", "expected_unperturbed_four": 1,
            "max_abs_stable_vs_85digit_node_oracle": largest, "one_axis_and_face_Walsh_exact_integer_checks": True}


def run(boundary, side, allocation, training, holdout):
    mark_train, features_train, source_train = zip(*training)
    mark_hold, features_hold, source_hold = zip(*holdout)
    v_train = float(np.mean(np.stack(mark_train)**2))
    frozen, sup_q, lambda_sup, witness_layer = freeze(np.stack(features_train), side, allocation)
    q, heldout_layers, empirical_lambda = evaluate_action(np.stack(features_hold), frozen)
    if np.any(q < 0) or np.max(q) > float(sup_q) + 1e-12:
        raise ArithmeticError("physical sampled action exceeds deterministic Walsh support")
    summaries, raw_nodes = diagnostics(np.stack(mark_hold), q, v_train, sup_q, empirical_lambda["value"], lambda_sup)
    write(RAW / f"{boundary}-L{side}-{allocation}-node.json", {"action": frozen, "nodes": raw_nodes})

    def first_below(key):
        return next((row["node_count"] for row in summaries if row[key] is not None and row[key] < TARGET), None)

    return {"boundary": boundary, "L": side, "allocation": allocation, "beta": BETA, "train_source": source_train,
            "holdout_source": source_hold, "draws_per_replica": len(mark_hold[0]), "v_train_for_window_probes": v_train,
            "layer": frozen, "holdout_layer": heldout_layers, "estimated_Lambda": empirical_lambda,
            "deterministic_Lambda_upper": str(lambda_sup), "deterministic_Q_max_exact": str(sup_q),
            "Q_max_pure_Walsh_witness_layer": witness_layer,
            "observed_Q_range": [float(np.min(q)), float(np.max(q))], "observed_Q_mean": float(q.mean()),
            "observed_Q_standard_deviation": float(q.std()), "holdout_terminal_importance": ess(np.exp(q)),
            "microscopic_total_variation_at_t1": marginal_total_variation(np.stack(features_hold), frozen, q),
            "changed_model_diagnostic_at_t1": endpoint_diagnostic(np.stack(mark_hold), q, v_train),
            "smallest_nodes_for_analytic_remainder_1e_minus_4": first_below("analytic_remainder_estimated_Lambda"),
            "smallest_nodes_for_deterministic_remainder_1e_minus_4": first_below("deterministic_support_remainder_in_estimated_native_units"),
            "probe_sign_order": PROBE_SIGNS, "grid_summary": summaries, "independent_native_audit": independent_audit(boundary, side)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", nargs="+", type=int, choices=(8, 16, 32), default=(8, 16, 32))
    parser.add_argument("--boundary", nargs="+", choices=("periodic", "free"), default=("periodic", "free"))
    allocation_choices = ("equal", "geometric", "torus-cap-equal", "torus-cap-geometric")
    parser.add_argument("--allocation", nargs="+", choices=allocation_choices, default=allocation_choices)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    options = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    report = {
        "format": "signed-local-scale-return/2",
        "path": "keep all native bonds and add the first uniform parent term and the subsequent frozen local signed Walsh terms before each exact dyadic merge",
        "budget": {"total_lambda": str(TOTAL), "shares": ["equal across all dyadic layers",
                     "geometric weights 2^(-(depth-j)/2), rounded to 12 places before exact rational normalization"], "train_selection_t": 1,
                   "independent_train_replica": TRAIN, "independent_holdout_replica": HOLDOUT},
        "contrast": "D=sum_c Walsh(c)*S_c; equivalently half the parent volume times the difference of the normalized means of its two halves",
        "physical_measurement": "four positive partition ratios relative to the unperturbed law, with h=1/4 and original training-normalized windows; alternating projection divided by h² gives unnormalized F_X(t)",
        "return": "Chebyshev–Lobatto nodes in [1/4,1]. Compute each positive physical ratio at every node, and evaluate the same Lagrange functional via the stable per-draw exponential divided difference",
        "strict_remainder": "The raw remainder uses |product of the four raw windows|<=1 and exp(Q_max)<=3^ceil(Q_max). Parseval telescopes from the first layer's mean square to later contrast differences. The exact support maximum is attained by one pure Walsh configuration. The Lambda theorem with holdout variances uses an estimated parameter.",
        "scope": "The perturbative budget adds local terms to the native action. All original bond deletions used for a separately exactly soluble endpoint lie outside this budget.",
        "error": "four-replica jackknife conditional on frozen training action; deterministic interpolation error concerns the exact population functional and is separate from Monte Carlo error",
        "s_for_analytic_bound": S, "working_long_floating_precision_bits": int(np.finfo(LONG).nmant+1),
        "numerical_check": verify_rank_one(), "size": [],
    }
    if options.output.exists():
        previous = json.loads(options.output.read_text())
        if previous["format"] == report["format"]:
            report["size"] = previous["size"]
    for boundary in options.boundary:
        for side in sorted(set(options.side)):
            training = [get_replica(boundary, side, k) for k in TRAIN]
            holdout = [get_replica(boundary, side, k) for k in HOLDOUT]
            for allocation in options.allocation:
                if allocation.startswith("torus-cap-") and boundary != "periodic":
                    continue
                result = run(boundary, side, allocation, training, holdout)
                key = lambda row: (row["boundary"], row["L"], row["allocation"])
                report["size"] = sorted([row for row in report["size"] if key(row) != key(result)] + [result], key=key)
                write(options.output, report)
                primary = next(row for row in result["grid_summary"] if row["node_count"] == 16)
                print(f"{boundary} L{side} {allocation} {[row['direction'] for row in result['layer']]} "
                      f"K {primary['returned_K_over_native_V_squared']}, "
                      f"ESS {result['holdout_terminal_importance']['fraction']:.4f}", flush=True)


if __name__ == "__main__":
    main()
