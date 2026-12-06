# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Pointwise four-sign upper envelopes from proper subgraphs of the native sign law."""

import argparse
from itertools import combinations
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "native-sign"
OUTPUT = HERE.parent / "output" / "sign-envelope-result.json"
PAIRS = tuple(combinations(range(4), 2))
PAIR_FIRST, PAIR_LAST = np.array(PAIRS).T
PAIR_BITS = 1 << np.arange(6)
PAIR_LABELS = tuple(f"{i}{j}" for i, j in PAIRS)
MATCHINGS = ((0, 5), (1, 4), (2, 3))
SIGN = 1 - 2 * ((np.arange(8)[:, None] >> np.arange(4)) & 1)
TAU = SIGN[:, PAIR_FIRST] * SIGN[:, PAIR_LAST]
PARITY = SIGN.prod(axis=1)
SECTORS = (TAU > 0) @ PAIR_BITS
LIVE = np.array([[(SECTORS & mask) == sign for sign in range(64)] for mask in range(64)])
RULES = ("odds", "omissions_arbitrary", "omission_signs_only", "omission_integer_caps", "omission_dyadic_caps",
         "omission_quarter_bands", "omission_sixteenth_bands")
BUDGETS = (3, 4, 5)
BEST = "adaptive_all_rules"
MARGIN = 3e-13


def _graphs():
    graphs = []
    for budget in BUDGETS:
        for present in combinations(range(6), budget):
            connected = {0}
            for _ in range(3):
                for e in present:
                    i, j = PAIRS[e]
                    if i in connected or j in connected:
                        connected.update((i, j))
            if len(connected) != 4:
                continue
            omitted = tuple(i for i in range(6) if i not in present)
            mask = sum(1 << i for i in omitted)
            subsets = tuple(subset for subset in range(1, 64) if (mask & subset) == subset)
            sectors = tuple(LIVE[mask, value] for value in np.unique(SECTORS & mask))
            corners = ((np.arange(1 << len(omitted))[:, None] >> np.arange(len(omitted))) & 1).astype(bool)
            graphs.append((present, omitted, mask, subsets, sectors, corners))
    if tuple(sum(len(graph[0]) == size for graph in graphs) for size in BUDGETS) != (16, 15, 6):
        raise ArithmeticError("unexpected graph budgets")
    return graphs


GRAPHS = _graphs()


def _parity_mean(energy, live=None):
    if live is not None:
        selected = np.where(live, energy, -np.inf)
        peak = np.max(selected, axis=1, keepdims=True)
        np.subtract(selected, peak, out=selected, where=np.isfinite(peak))
        weight = np.exp(selected)
    else:
        weight = np.exp(energy - np.max(energy, axis=1, keepdims=True))
    normalizer = weight.sum(axis=1)
    return np.divide(weight[:, PARITY > 0].sum(axis=1) - weight[:, PARITY < 0].sum(axis=1),
                     normalizer, out=np.full(len(energy), -np.inf), where=normalizer > 0)


def _rectangle(energy, signed_tau, low, high, corners):
    largest = np.full(len(energy), -np.inf)
    for corner in corners:
        step = np.where(corner[None, :], high, low)
        candidate = _parity_mean(energy + np.einsum("nke,ne->nk", signed_tau, step))
        largest = np.maximum(largest, candidate)
    return largest


def envelopes(j):
    """Return upper bounds, one per sample, budget (3, 4, 5), and scope."""
    if j.ndim != 2 or j.shape[1] != 6 or not np.isfinite(j).all():
        raise ValueError("expected finite six-edge coupling rows")
    edge_energy = j[:, None, :] * TAU[None, :, :]
    positive = (j >= 0) @ PAIR_BITS
    magnitude = np.abs(j)
    signed_tau = np.where(j[:, None, :] >= 0, TAU, -TAU)
    integer_hi = np.ceil(magnitude)
    dyadic_hi = np.exp2(np.ceil(np.log2(np.maximum(magnitude, 1/32))))
    dyadic_hi = np.where(dyadic_hi >= magnitude, dyadic_hi, 2*dyadic_hi)
    quarter_lo = np.floor(4*magnitude) / 4
    sixteenth_lo = np.floor(16*magnitude) / 16
    result = np.ones((len(j), len(BUDGETS), len(RULES)))
    no_signed_increase = np.zeros((len(j), len(BUDGETS)), dtype=bool)
    for present, omitted, _, subsets, sectors, corners in GRAPHS:
        budget = len(present) - 3
        energy = edge_energy[:, :, present].sum(axis=2)
        plus = np.logaddexp.reduce(energy[:, PARITY > 0], axis=1)
        minus = np.logaddexp.reduce(energy[:, PARITY < 0], axis=1)
        f_base = np.tanh((plus - minus) / 2)
        odds = np.tanh((plus - minus) / 2 + magnitude[:, omitted].sum(axis=1))

        unrestricted = np.full(len(j), -np.inf)
        for sector in sectors:
            unrestricted = np.maximum(unrestricted, _parity_mean(energy, sector[None, :]))

        sign_only = f_base.copy()
        for subset in subsets:
            sign_only = np.maximum(sign_only, _parity_mean(energy, LIVE[subset, positive & subset]))
        no_signed_increase[:, budget] |= sign_only <= f_base + MARGIN

        included_tau = signed_tau[:, :, omitted]
        capped = _rectangle(energy, included_tau, 0, integer_hi[:, omitted], corners)
        dyadic = _rectangle(energy, included_tau, 0, dyadic_hi[:, omitted], corners)
        quarter = quarter_lo[:, omitted]
        sixteenth = sixteenth_lo[:, omitted]
        banded = _rectangle(energy, included_tau, quarter, quarter + .25, corners)
        finer = _rectangle(energy, included_tau, sixteenth, sixteenth + .0625, corners)
        block = np.column_stack((odds, unrestricted, sign_only, capped, dyadic, banded, finer))
        result[:, budget] = np.minimum(result[:, budget], block)
    # Monotone information budgets allow keeping any connected graph up to k edges.
    result = np.minimum.accumulate(result, axis=1)
    return np.minimum(1, result + MARGIN), no_signed_increase


def verify():
    rng = np.random.default_rng(2026120506)
    j = rng.uniform(-5., 5., (4096, 6))
    j[:32] = .25 * np.round(4*j[:32])
    j[32:64, 2:4] = 0
    upper, _ = envelopes(j)
    exact = _parity_mean(np.einsum("ne,ke->nk", j, TAU))
    slack = upper - exact[:, None, None]
    if slack.min() < -1e-12:
        raise ArithmeticError("subgraph envelope falls below synthetic full-graph parity moment")
    # For each missing edge, check the single-coordinate linear-fractional law.
    errors = []
    for e, complement in (*MATCHINGS, *((b, a) for a, b in MATCHINGS)):
        keep = tuple(i for i in range(6) if i != e)
        energy = np.einsum("ne,ke->nk", j[:, keep], TAU[:, keep])
        weight = np.exp(energy - np.max(energy, axis=1, keepdims=True))
        weight /= weight.sum(axis=1, keepdims=True)
        f = (weight * PARITY).sum(axis=1)
        edge = (weight * TAU[:, e]).sum(axis=1)
        partner = (weight * TAU[:, complement]).sum(axis=1)
        t = np.tanh(j[:, e])
        formula = f + t * (partner - f*edge) / (1 + t*edge)
        errors.append(float(np.abs(formula-exact).max()))
    if max(errors) > 5e-12:
        raise ArithmeticError("one-edge sector formula disagrees with direct synthetic enumeration")
    return {"synthetic_full_graphs": len(j), "minimum_upper_slack_by_budget_and_rule": slack.min(axis=0).tolist(),
            "max_abs_error_single_edge_identity": max(errors)}


def _archives(folder, indices, width):
    paths = [folder / f"replica-{i:02d}.npz" for i in indices]
    missing = [path.name for path in paths if not path.exists()]
    if missing:
        raise FileNotFoundError(f"{folder}: missing {', '.join(missing)}")
    for path in paths:
        with np.load(path, allow_pickle=False) as archive:
            data = archive["sample"]
        if data.ndim != 2 or data.shape[1] != width or not len(data):
            raise ValueError(f"unexpected sample shape in {path}")
        yield data


def _conditional_replica(sample):
    amp = sample[:, :4]
    if not np.isfinite(amp).all() or np.any(amp < 0) or np.any(amp > 1 + 1e-12):
        raise ValueError("invalid oriented window amplitude")
    # Only amplitude, the pair moments and coupling columns are read.
    original_pairs = amp[:, PAIR_FIRST] * amp[:, PAIR_LAST] * sample[:, 4:10]
    upper, no_signed_increase = envelopes(sample[:, 14:20])
    combined = upper.min(axis=2, keepdims=True)
    upper = np.concatenate((upper, combined), axis=2)
    envelope = (amp.prod(axis=1)[:, None, None] * upper).mean(axis=0)
    return original_pairs.mean(axis=0), envelope, no_signed_increase.mean(axis=0)


def _wick(c):
    return sum(c[i] * c[j] for i, j in MATCHINGS)


def _jackknife(condition, audit, statistic):
    full = statistic(condition.mean(axis=0), audit.mean(axis=0))
    variance = np.zeros_like(full)
    for independent, fixed, flip in ((condition, audit, False), (audit, condition, True)):
        n = len(independent)
        total = independent.sum(axis=0)
        mean_fixed = fixed.mean(axis=0)
        deleted = np.array([statistic(mean_fixed, (total - row) / (n - 1)) if flip
                            else statistic((total - row) / (n - 1), mean_fixed) for row in independent])
        variance += (n - 1) * np.mean((deleted - deleted.mean(axis=0))**2, axis=0)
    return full, np.sqrt(variance)


def _estimates(cond, audit):
    v0 = audit[7]
    audit_wick = _wick(audit[:6])
    paired_wick = _wick(cond[:6])
    env = cond[6:]
    return np.concatenate((np.array([v0, audit_wick, paired_wick, audit[6], (audit_wick - audit[6]) / v0**2]),
                           env, (audit_wick - env) / v0**2, (paired_wick - env) / v0**2))


def _record(value, se):
    return {"estimate": float(value), "replica_se": float(se)}


def _stationary_replica_bound(condition_rows, audit_rows, outcomes):
    # Bounded replica averages are independent across chains. All moments are
    # in [-1,1]. Bonferroni covers both boundaries, both sizes and all scopes.
    # The target is the true law only with stationary replica means.
    per_tail = .05 / (4 * (6 + outcomes))
    radius_pairs = math.sqrt(2 * math.log(1 / per_tail) / len(audit_rows))
    radius_envelopes = math.sqrt(2 * math.log(1 / per_tail) / len(condition_rows))
    pairs = np.maximum(0, audit_rows[:, :6].mean(axis=0) - radius_pairs)
    ceilings = np.minimum(1, condition_rows[:, 6:].mean(axis=0) + radius_envelopes)
    return _wick(pairs) - ceilings


def diagnose(boundary, side, predict_indices, audit_indices):
    path = RAW / boundary / f"L{side}"
    predicted = [_conditional_replica(x) for x in _archives(path / "predict", predict_indices, 28)]
    pairs, scores, signs = zip(*predicted)
    audit = np.stack([x.mean(axis=0) for x in _archives(path / "audit-pairs", audit_indices, 8)])
    condition = np.column_stack((pairs, np.array(scores).reshape(len(scores), -1)))
    value, se = _jackknife(condition, audit, _estimates)
    n = (len(value) - 5) // 3
    confidence = _stationary_replica_bound(condition, audit, n)
    names = ("native_V", "independent_native_W", "paired_conditional_native_W", "direct_audit_F",
             "direct_audit_K_over_V_squared")
    moments = {name: _record(value[i], se[i]) for i, name in enumerate(names)}
    budgets = []
    for k, budget in enumerate(BUDGETS):
        choices = {}
        for r, name in enumerate((*RULES, BEST)):
            offset = k * (len(RULES) + 1) + r
            i = 5 + offset
            choices[name] = {
                "F_upper": _record(value[i], se[i]),
                "K_lower_over_V_squared": _record(value[i+n], se[i+n]),
                "paired_K_lower_over_V_squared": _record(value[i+2*n], se[i+2*n]),
                "simultaneous_raw_K_lower_if_stationary": float(confidence[offset]),
            }
        budgets.append({"max_kept_edges": budget, "scope": choices,
                        "fraction_some_exact_size_subgraph_is_sign_upper_without_an_increase":
                            float(np.mean(signs, axis=0)[k])})
    return {"boundary": boundary, "L": side, "predict_replicas": list(predict_indices),
            "audit_replicas": list(audit_indices), "moment": moments, "budget": budgets}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--boundary", nargs="+", choices=("free", "periodic"), default=("free", "periodic"))
    parser.add_argument("--side", nargs="+", type=int, choices=(4, 8), default=(4, 8))
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    report = {
        "format": "sign-envelope/2",
        "sign_law": "four gauge-oriented even octant signs, with nonnegative original window amplitudes",
        "scope": {
            "odds": "sum of absolute omitted couplings controls the conditional parity odds",
            "omissions_arbitrary": "maximum over feasible equality sectors of every omitted edge, valid for all omitted signs and magnitudes",
            "omission_signs_only": "maximum over feasible corners with each omitted strength zero or saturated at its known sign",
            "omission_integer_caps": "known signs and integer-ceiling absolute coupling caps only; evaluate all interval corners",
            "omission_dyadic_caps": "known signs and power-of-two absolute coupling caps, with 1/32 the smallest cap",
            "omission_quarter_bands": "known signs and quarter-unit absolute coupling intervals only; evaluate all interval corners",
            "omission_sixteenth_bands": "known signs and sixteenth-unit absolute coupling intervals only; evaluate all interval corners",
            BEST: "pointwise minimum over all fixed valid scopes and proper connected subgraphs in the budget",
        },
        "lower_formula": "native two-point Wick term minus the averaged amplitude product times the pointwise upper envelope",
        "direct_audit": "independent native two-point data determine the primary Wick term; native direct F only supplies the audit K",
        "uncertainty": "replica jackknife SE describe sampling; conservative simultaneous Hoeffding lower bounds assume stationary independent replica averages, with no claim of a certified burn-in",
        "verification": verify(), "size": [],
    }
    if args.output.exists():
        previous = json.loads(args.output.read_text())
        if previous["format"] == report["format"]:
            report["size"] = previous["size"]
    for boundary in sorted(set(args.boundary)):
        for side in sorted(set(args.side)):
            result = diagnose(boundary, side, range(8, 16), range(12))
            report["size"] = sorted([x for x in report["size"] if (x["boundary"], x["L"]) != (boundary, side)] + [result],
                                    key=lambda row: (row["boundary"], row["L"]))
            pending = args.output.with_suffix(".pending")
            pending.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
            pending.replace(args.output)
            print(f"{boundary} L{side}", [row["scope"][BEST]["K_lower_over_V_squared"] for row in result["budget"]], flush=True)


if __name__ == "__main__":
    main()
