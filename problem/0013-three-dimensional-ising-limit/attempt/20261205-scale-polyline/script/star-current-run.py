# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Finite return bounds on an actual multiscale ferromagnetic binary-star path."""

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
import json
import math
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "star-current"
OUTPUT = HERE.parent / "output" / "star-current-result.json"
SCALE = runpy.run_path(str(HERE / "signed-scale-run.py"))
TRAIN = SCALE["TRAIN"]
HOLDOUT = SCALE["HOLDOUT"]
MATCHINGS = SCALE["MATCHINGS"]
LEFT, RIGHT = SCALE["PAIR_LEFT"], SCALE["PAIR_RIGHT"]
WH = SCALE["WH"]
TEMPERATURES = (.25, .5, 1.)
PAIRED_TIMES = ((.25, .5), (.25, 1.), (.5, 1.))


@dataclass
class Replica:
    marks: np.ndarray
    parent_square: np.ndarray
    uniform: np.ndarray
    axis: tuple[np.ndarray, ...]
    face: tuple[np.ndarray, ...]
    source: str


def _histogram(values, bins):
    offsets = bins*np.arange(len(values), dtype=np.int64)
    labels = values // 2 + offsets[:, None]
    return np.bincount(labels.ravel(), minlength=bins*len(values)).reshape(len(values), bins)


def _is_histogram(side, j):
    if j == 1:
        return True
    parent_count = (side//(2**j))**3
    return 8**j//4 + 1 <= 6*parent_count


def _allocate(side, j, count):
    if j == 1:
        return np.empty((count, 5), dtype=np.uint16)
    if _is_histogram(side, j):
        return np.empty((count, 8**j//4+1), dtype=np.uint16)
    return np.empty((count, 6*(side//(2**j))**3), dtype=np.int16)


def _pack_layer(a, start, end, half, hist):
    absolute = np.abs(half).reshape(end-start, -1)
    if np.any(absolute % 2):
        raise ArithmeticError("even half-block volume must have even spin sums")
    a[start:end] = _histogram(absolute, a.shape[1]) if hist else absolute


def _extract(block):
    count, initial, _, _ = block.shape
    side = 2*initial
    depth = initial.bit_length()
    parent_square = np.empty((count, depth), dtype=np.int64)
    uniform = _allocate(side, 1, count)
    axis = tuple(_allocate(side, j, count) for j in range(2, depth+1))
    face = tuple(_allocate(side, j, count) for j in range(2, depth+1))
    for start in range(0, count, 128):
        end = min(count, start+128)
        child = block[start:end].astype(np.int32)
        parent_square[start:end, 0] = np.square(child, dtype=np.int64).sum(axis=(1, 2, 3))
        _pack_layer(uniform, start, end, child, True)
        for j in range(2, depth+1):
            parents = child.shape[1]//2
            groups = (child.reshape(len(child), parents, 2, parents, 2, parents, 2)
                      .transpose(0, 1, 3, 5, 2, 4, 6).reshape(len(child), -1, 8))
            modes = np.einsum("nqc,kc->nqk", groups, WH, dtype=np.int64)
            parent = modes[:, :, 0]
            parent_square[start:end, j-1] = (parent**2).sum(axis=1)
            for arrays, contrasts in ((axis, modes[:, :, 1:4]), (face, modes[:, :, 4:7])):
                half = np.stack(((parent[:, :, None]+contrasts)//2, (parent[:, :, None]-contrasts)//2), axis=3)
                if not np.array_equal(np.sum(half, axis=3), np.broadcast_to(parent[:, :, None], contrasts.shape)):
                    raise ArithmeticError("half-block split failed to recover parent sums")
                _pack_layer(arrays[j-2], start, end, half, _is_histogram(side, j))
            child = parent.reshape(len(child), parents, parents, parents).astype(np.int32)
    return parent_square, uniform, axis, face


def replica(boundary, side, k):
    source = (HERE.parent / "output" / "raw" / "ensemble" / "native" / f"L{side}" / f"replica-{k:02d}.npz" if boundary == "periodic"
              else HERE.parent / "output" / "raw" / "wick-path" / "free" / f"L{side}" / f"wick-path-replica-{k:02d}.npz")
    path = RAW / f"{boundary}-L{side}-replica-{k:02d}.npz"
    with np.load(source, allow_pickle=False) as data:
        metadata = json.loads(data["metadata"].item())
        marks = data["mark"]
        if (metadata["L"] != side or metadata["J"] != SCALE["BETA"] or metadata["replica"] != k
                or metadata["mark_corners"] != SCALE["CORNERS"] or metadata["kept"] != len(marks)
                or metadata["split"] != ("train" if k in TRAIN else "validation")):
            raise ValueError(f"unexpected native data in {source}")
        if not path.exists() or path.stat().st_mtime < source.stat().st_mtime:
            squares, uniform, axis, face = _extract(data["block"])
            interim = path.with_suffix(".pending.npz")
            np.savez_compressed(interim, squares=squares, uniform=uniform,
                                **{f"axis{j}": value for j, value in enumerate(axis)},
                                **{f"face{j}": value for j, value in enumerate(face)})
            interim.replace(path)
    with np.load(path, allow_pickle=False) as saved:
        squares, uniform = saved["squares"], saved["uniform"]
        levels = range(squares.shape[1]-1)
        return Replica(marks, squares, uniform, tuple(saved[f"axis{j}"] for j in levels),
                       tuple(saved[f"face{j}"] for j in levels), str(source.relative_to(HERE.parent / "output")))


def _select(sample, j, family):
    if j == 1:
        return sample.uniform
    return (sample.axis if family == "axis" else sample.face)[j-2]


def _apply_lookup(pack, lookup, histogram):
    if histogram:
        return np.einsum("nk,k->n", pack, lookup, dtype=lookup.dtype)
    return lookup[pack//2].sum(axis=1)


def _spin_lookup(j):
    maximum = 8 if j == 1 else 8**j//2
    return np.arange(0, maximum+1, 2, dtype=np.int64)


def _star_square(samples, side, j, family):
    grid = _spin_lookup(j)
    return np.stack([_apply_lookup(_select(rep, j, family), grid**2, _is_histogram(side, j)) for rep in samples])


def _log_cosh(x):
    # All physical x are bounded here, but use the large-argument identity as well.
    safe = np.minimum(x, 1.)
    return np.where(x < 1, np.log1p(2*np.sinh(safe/2)**2), x+np.log1p(np.exp(-2*x))-math.log(2))


def action_layer(samples, side, stage, t):
    j, a = stage["j"], float(Fraction(stage["a"]))
    s = _spin_lookup(j).astype(np.float64)
    x = np.sqrt(t*a) * s
    weights = _log_cosh(x)
    derivative = (x*np.tanh(x)/(2*t)) if t else a*s*s/2
    pack = [_select(rep, j, stage["family"]) for rep in samples]
    hist = _is_histogram(side, j)
    return (np.stack([_apply_lookup(item, weights, hist) for item in pack]),
            np.stack([_apply_lookup(item, derivative, hist) for item in pack]))


def freeze(samples, side, total, allocation):
    depth = side.bit_length()-1
    shares = [value*total/Fraction(1, 5) for value in SCALE["layer_shares"](depth, allocation)]
    logw = np.zeros((len(samples), len(samples[0].marks)))
    selected = []
    for j, budget in enumerate(shares, start=1):
        weights = np.exp(logw-logw.max())
        parent = np.stack([row.parent_square[:, j-1] for row in samples])
        parent_count = (side//(2**j))**3
        scores = {}
        family = "uniform"
        if j > 1:
            candidates = {family: _star_square(samples, side, j, family) for family in ("axis", "face")}
            scores = {family: float(np.sum(weights*(2*half/3-parent)) / (weights.sum()*parent_count))
                      for family, half in candidates.items()}
            family = max(scores, key=scores.get)
            summed = candidates[family]
        else:
            summed = parent
        native_sum = Fraction(int(summed.sum()), summed.size)
        if native_sum <= 0:
            raise ArithmeticError("star variance budget has no nonzero carrier")
        a = budget/native_sum
        stage = {"j": j, "parent_side": 2**j, "parent_count": parent_count,
                 "stars_per_parent": 1 if j == 1 else 6, "native_spins_per_star": 8 if j == 1 else 8**j//2,
                 "family": family, "lambda": str(budget), "a": str(a), "native_training_star_square_sum": str(native_sum),
                 "g_per_original_incident_spin_at_t1": math.sqrt(float(a)),
                 "train_weighted_native_D_squared_by_family": scores,
                 "train_inherited_ess": SCALE["ess"](weights)}
        log_step, _ = action_layer(samples, side, stage, 1.)
        logw += log_step
        stage["train_after_ess"] = SCALE["ess"](np.exp(logw-logw.max()))
        selected.append(stage)
    return selected


def _moments(weight, score, marks, physical, v_train):
    pair = marks[:, :, LEFT]*marks[:, :, RIGHT]
    variance = (marks**2).mean(axis=2)
    raw_v0 = variance.mean(axis=1)

    def unnormalized(mass):
        four = SCALE["four_from_partitions"]((mass[:, :, None]*physical).mean(axis=1))*v_train**2
        return np.column_stack((mass.mean(axis=1), (mass[:, :, None]*pair).mean(axis=1), four,
                                (mass*variance).mean(axis=1)))

    return np.column_stack((unnormalized(weight), unnormalized(weight*score), raw_v0))


def _project(row):
    z, c, f, v = row[0], row[1:7], row[7], row[8]
    zp, cp, fp = row[9], row[10:16], row[16]
    v0 = row[18]
    n = sum(c[i]*c[j] for i, j in MATCHINGS)-z*f
    np_ = sum(c[i]*cp[j]+cp[i]*c[j] for i, j in MATCHINGS)-zp*f-z*fp
    return z, n/v0**2, np_/v0**2, n/z**2/v0**2, n/v**2, v/z, zp/z


def _summarize(matrix):
    metrics = ("Z_ratio", "A", "A_prime", "K_t_over_native_V_squared", "K_t_over_own_V_squared", "V_t", "score_mean_t")

    def quantities(rows):
        projections = np.array([_project(row) for row in rows])
        at = {t: projections[k, 1] for k, t in enumerate(TEMPERATURES)}
        returns = [(at[t1] - (t1/t2)*at[t2]) / (1-t1/t2) for t1, t2 in PAIRED_TIMES]
        return np.r_[projections.ravel(), returns, at[1.]-projections[-1, 2]]

    point = quantities(matrix.mean(axis=0))
    deletion = np.array([quantities(np.delete(matrix, k, axis=0).mean(axis=0)) for k in range(len(matrix))])
    spread = np.sqrt((len(matrix)-1)*np.mean((deletion-deletion.mean(axis=0))**2, axis=0))

    def value(i):
        return {"value": float(point[i]), "replica_se": float(spread[i])}

    nodes = [{"t": t, **{name: value(k*len(metrics)+i) for i, name in enumerate(metrics)}}
             for k, t in enumerate(TEMPERATURES)]
    offset = len(metrics)*len(TEMPERATURES)
    bounds = {f"t{t1:g}_t{t2:g}": value(offset+i) for i, (t1, t2) in enumerate(PAIRED_TIMES)}
    bounds["A1_minus_A_prime1"] = value(len(point)-1)
    return nodes, bounds


def measure(samples, side, stages, v_train):
    marks = np.stack([row.marks for row in samples])
    physical = SCALE["physical_observations"](marks, v_train)
    rows = []
    layer = []
    for t in TEMPERATURES:
        logw = np.zeros(marks.shape[:2])
        score = np.zeros_like(logw)
        for stage in stages:
            log_increment, score_increment = action_layer(samples, side, stage, t)
            logw += log_increment
            score += score_increment
            if t == 1:
                layer.append({"j": stage["j"], "native_log_increment_mean": float(log_increment.mean()),
                              "native_log_increment_sd": float(log_increment.std()),
                              "holdout_cumulative_Z": SCALE["replica_mean_se"](np.exp(logw).mean(axis=1)),
                              "holdout_cumulative_ess": SCALE["ess"](np.exp(logw))})
        weight = np.exp(logw)
        rows.append(_moments(weight, score, marks, physical, v_train))
    readout, bounds = _summarize(np.stack(rows, axis=1))
    return readout, bounds, layer, float((marks**2).mean()), float(logw.std())


def _poly_product(a, b, order):
    c = [Fraction(0)]*(order+1)
    for i, x in enumerate(a):
        for j, y in enumerate(b[:order-i+1]):
            c[i+j] += x*y
    return c


def exact_tiny():
    states = tuple(product((-1, 1), repeat=4))
    auxiliary = tuple(product((-1, 1), repeat=3))
    edges = ((0, 1), (1, 2), (2, 3))
    stars = ((0, 1, 2, 3), (0, 2), (1, 3))
    marks = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
    native = [2**sum(spin[i] == spin[j] for i, j in edges) for spin in states]
    native_z = sum(native)
    q = Fraction(17, 16)

    def all_moments(weight):
        obs = lambda indices: sum(w*math.prod(spin[i] for i in indices) for spin, w in zip(states, weight)) / native_z
        return [obs(()), *(obs(pair) for pair in marks), obs((0, 1, 2, 3))]

    def a_from_primitives(x, xp):
        z, c, f = x[0], x[1:7], x[7]
        zp, cp, fp = xp[0], xp[1:7], xp[7]
        return (sum(c[i]*c[j] for i, j in MATCHINGS)-z*f,
                sum(c[i]*cp[j]+cp[i]*c[j] for i, j in MATCHINGS)-zp*f-z*fp)

    exact = []
    normalization_audit = []
    for power in (0, 1, 2):
        w_true, derivative_true = [], []
        max_difference = Fraction(0)
        for spin, weight in zip(states, native):
            s = [sum(spin[i] for i in star) for star in stars]
            exponents = [sum(sign*total for sign, total in zip(aux, s)) for aux in auxiliary]
            direct = sum(q**(power*e) for e in exponents)/len(auxiliary)
            direct_derivative = sum(e*q**(power*e) for e in exponents)/len(auxiliary)
            cosh = [(q**(power*h)+q**(-power*h))/2 for h in s]
            sinh = [(q**(power*h)-q**(-power*h))/2 for h in s]
            trace = math.prod(cosh)
            dtrace = sum(s[k]*sinh[k]*math.prod(v for i, v in enumerate(cosh) if i != k) for k in range(len(s)))
            max_difference = max(max_difference, abs(direct-trace), abs(direct_derivative-dtrace))
            w_true.append(weight*trace)
            derivative_true.append(weight*dtrace)
        if max_difference:
            raise ArithmeticError("enumerated auxiliary moments disagree with the normalized cosh trace")
        x = all_moments(w_true)
        xp = all_moments(derivative_true)
        a, derivative_in_log = a_from_primitives(x, xp)
        exact.append((x[0], a, derivative_in_log))
        normalization_audit.append({"g_multiple_of_log_ratio": power, "Z_ratio": x[0], "A": a,
                                    "max_auxiliary_trace_and_derivative_discrepancy": max_difference})

    # Power series in u=g², which is t times a positive constant.
    order = 8
    series = [[Fraction(0)]*(order+1) for _ in range(8)]
    for spin, weight in zip(states, native):
        w = [Fraction(1)] + [Fraction(0)]*order
        for star in stars:
            s = sum(spin[i] for i in star)
            local = [Fraction(s**(2*k), math.factorial(2*k)) for k in range(order+1)]
            w = _poly_product(w, local, order)
        for i, subset in enumerate(((), *marks, (0, 1, 2, 3))):
            sign = math.prod(spin[k] for k in subset)
            for k in range(order+1):
                series[i][k] += Fraction(weight*sign, native_z)*w[k]
    tails = [-value for value in _poly_product(series[0], series[7], order)]
    for i, j in MATCHINGS:
        wick = _poly_product(series[i+1], series[j+1], order)
        tails = [a+b for a, b in zip(wick, tails)]
    z0, base, _ = exact[0]
    _, quarter, _ = exact[1]
    _, full, derivative_in_log = exact[2]
    two_strength = (quarter-full/4)*Fraction(4, 3)
    # g(t)=2 log(q) sqrt(t), so dg/dt at t=1 equals log(q).
    log_lower, log_upper = Fraction(1, 17), Fraction(1, 16)
    one_strength_lower = full-derivative_in_log*(log_upper if derivative_in_log >= 0 else log_lower)
    simple_lower = Fraction(2287, 100000)
    if (z0 != 1 or tails[0] != base or min(tails) < 0 or not 0 < simple_lower < two_strength <= base
            or not 0 < one_strength_lower <= base):
        raise ArithmeticError("small-graph coefficient, zero-current, or return test failed")
    reference_marks = np.array(states, dtype=float)[None, :, :]
    s = np.array([[sum(spin[i] for i in star) for star in stars] for spin in states])
    g = 2*math.log(float(q))
    weight = np.array(native)*len(states)/native_z * np.cosh(g*s).prod(axis=1)
    score = ((g*s/2)*np.tanh(g*s)).sum(axis=1)
    physical = SCALE["physical_observations"](reference_marks, 1.)
    measured = _project(_moments(weight[None, :], score[None, :], reference_marks, physical, 1.)[0])
    check = max(abs(measured[1]-float(full)), abs(measured[2]-float(derivative_in_log)*math.log(float(q))))
    if check > 3e-14:
        raise ArithmeticError("physical probe or score evaluation disagrees with exact star trace")
    return {"native_graph": "4 marked spins on a free path, aligned edge weight 2 and opposite edge weight 1",
            "base_beta": "log(2)/2", "native_edges": edges, "auxiliary_neighbors": stars,
            "exp_g_at_t_quarter": q, "g_at_t_one": "2 log(17/16)",
            "native_partition_weight": native_z, "native_K_equals_A0": base, "trace_audit": normalization_audit,
            "coefficient_in_g_squared": tails, "n0_cutoff_A0_over_A1": base/full,
            "two_strength_K_lower": two_strength, "two_strength_K_lower_decimal": float(two_strength),
            "simple_strict_rational_lower": simple_lower,
            "A_prime1_coefficient_of_log_17_over_16": derivative_in_log,
            "one_strength_K_lower_using_log_sandwich": one_strength_lower,
            "numerical_physical_probe_and_derivative_max_abs_error": float(check)}


def run(boundary, side, training, holdout, total, allocation):
    beta = SCALE["BETA"]
    v_train = float((np.stack([row.marks for row in training])**2).mean())
    stages = freeze(training, side, total, allocation)
    readout, bounds, transfer, v_hold, logw_sd = measure(holdout, side, stages, v_train)
    audit = SCALE["independent_audit"](boundary, side)
    audit_k_in_holdout_units = audit["K_over_V_squared"]["value"]*(audit["V"]["value"]/v_hold)**2
    a1 = readout[-1]["A"]
    share = audit_k_in_holdout_units / a1["value"] if a1["value"] > 0 else None
    return {"boundary": boundary, "L": side, "allocation": allocation, "total_lambda": str(total), "beta": beta,
            "training_replicas": TRAIN, "holdout_replicas": HOLDOUT, "draws_per_chain": len(holdout[0].marks),
            "training_window_V": v_train, "holdout_window_V": v_hold,
            "path": stages, "t1_log_weight_sd": logw_sd, "holdout_layer": transfer, "node": readout,
            "return_K_lower_estimate": bounds, "independent_native_audit": audit,
            "extinction_share_using_independent_audit_K0": share,
            "extinction_share_diagnostic": {
                "A1_separated_from_zero_by_two_replica_se": a1["value"] > 2*a1["replica_se"],
                "plug_in_share_in_unit_interval": share is not None and 0 <= share <= 1,
            },
            "source": [row.source for row in (*training, *holdout)]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--boundary", nargs="+", choices=("periodic", "free"), default=("periodic", "free"))
    parser.add_argument("--side", nargs="+", type=int, choices=(8, 16, 32), default=(8, 16, 32))
    parser.add_argument("--allocation", nargs="+", choices=("equal", "geometric"), default=("equal", "geometric"))
    parser.add_argument("--lambda", type=Fraction, nargs="+", dest="budgets", default=(Fraction(1, 5), Fraction(4, 5)))
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    if any(value <= 0 for value in args.budgets):
        parser.error("every total star budget must be positive")
    RAW.mkdir(parents=True, exist_ok=True)
    report = {
        "format": "star-current/1",
        "construction": "zero-field ferromagnetic Ising with independent flat prior auxiliary signs; first-level one whole-parent star and later three orientations with two complementary half-parent stars each",
        "native_graph": "all original nearest-neighbor bonds retained. Each star has equal positive couplings sqrt(t*a) to the original spins in its members, then the auxiliary sign can be integrated to cosh(sqrt(t*a)*S)",
        "budget": "per level a times the native training mean of the sum of squared star sums equals lambda_j exactly",
        "direction": "maximize the inherited, t=1 reweighted mean of three squared signed half differences, with all preceding stars kept",
        "return": "A(t)=Zratio(t)^2 K_t/V_0^2. Nonnegative switching coefficients give [A(t1)-rA(t2)]/(1-r), r=t1/t2, and A(1)-A'(1) as exact-model lower formulas",
        "derivative": "d_t log cosh(sqrt(t*a)*S)=sqrt(t*a)*S*tanh(sqrt(t*a)*S)/(2*t), the conditional auxiliary-spin derivative; apply it to all unnormalized sources and partition",
        "observation": "positive t four-window moments use the parity contrast of four positive marked probe partition ratios. Native four-point readings come from independent audit ensembles; the free native audit uses existing FK orbits",
        "error": "finite-box plug-in estimates with whole-replica jackknife conditional on the frozen training action",
        "tiny_exact": exact_tiny(), "size": [],
    }
    if args.output.exists():
        prior = json.loads(args.output.read_text())
        if prior["format"] == report["format"]:
            report["size"] = prior["size"]
    for boundary in args.boundary:
        for side in sorted(set(args.side)):
            training = [replica(boundary, side, k) for k in TRAIN]
            holdout = [replica(boundary, side, k) for k in HOLDOUT]
            for allocation, total in product(args.allocation, sorted(set(args.budgets))):
                result = run(boundary, side, training, holdout, total, allocation)
                key = lambda record: (record["boundary"], record["L"], record["allocation"], Fraction(record["total_lambda"]))
                report["size"] = sorted([row for row in report["size"] if key(row) != key(result)] + [result], key=key)
                pending = args.output.with_suffix(".pending")
                pending.write_text(json.dumps(report, indent=2, default=str, allow_nan=False) + "\n")
                pending.replace(args.output)
                b = result["return_K_lower_estimate"]["A1_minus_A_prime1"]
                print(f"{boundary} L{side} {allocation} λ={total} derivative return {b['value']:.7g}±{b['replica_se']:.3g}", flush=True)


if __name__ == "__main__":
    main()
