# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Exact finite counterexamples and small-graph search for polarity edge comparison."""

import argparse
from fractions import Fraction
from itertools import combinations, product
import json
import math
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output" / "polarity-edge-result.json"
COUPLINGS = (.03, .2, .5, 1., 2., 3., 4.)
NORMS = (.05, .5, 1., 2., 2.25, 2.5, 2.65, 2.7, 2.85, 3.)
SEED = 2026120509
COV_FLOOR = 5e-11
VIOLATION = 2e-8


def _log_interval(x, terms=24):
    """Rational log bounds using the atanh series and a geometric tail."""
    if not x > 0:
        raise ValueError("positive rational required")
    if x < 1:
        lo, hi = _log_interval(1/x, terms)
        return -hi, -lo
    y = (x-1)/(x+1)
    lo = 2 * sum(y**(2*k+1)/(2*k+1) for k in range(terms))
    hi = lo + 2*y**(2*terms+1)/((2*terms+1)*(1-y*y))
    return lo, hi


def _outward(value, upper, denominator=10**21):
    scaled = value * denominator
    integer = -(-scaled.numerator // scaled.denominator) if upper else scaled.numerator // scaled.denominator
    return Fraction(integer, denominator)


def _rational_graph(n, edges, f, g, field_ratio, probe=None):
    field_ratio = Fraction(field_ratio)
    z0 = zp = zm = cross = variance = Fraction(0)
    edge_mean = edge_cross = edge_plus = edge_minus = Fraction(0)
    for spin in product((-1, 1), repeat=n):
        w = math.prod(Fraction(ratio) if spin[i] == spin[j] else 1 for i, j, ratio in edges)
        lhs = sum(x*s for x, s in zip(f, spin))
        rhs = sum(x*s for x, s in zip(g, spin))
        plus = w*field_ratio**(lhs+rhs)
        minus = w*field_ratio**(lhs-rhs)
        z0 += w
        zp += plus
        zm += minus
        cross += w*lhs*rhs
        variance += w*(lhs+rhs)**2
        if probe is not None:
            tau = spin[probe[0]]*spin[probe[1]]
            edge_mean += w*tau
            edge_cross += w*tau*lhs*rhs
            edge_plus += plus*tau
            edge_minus += minus*tau
    result = {"Z0": z0, "Z_plus": zp, "Z_minus": zm, "cross": cross/z0, "variance_sum": variance/z0}
    if probe is not None:
        result.update({"edge_covariance": edge_cross/z0 - edge_mean*cross/z0**2,
                       "edge_derivative": (edge_plus/zp-edge_minus/zm)/2})
    return result


def _deleted_witness(full, reduced, f, g, ratio, deletion):
    h = _rational_graph(len(f), full, f, g, ratio)
    n = len(f)-1 if deletion == "vertex" else len(f)
    d = _rational_graph(n, reduced, f[:n], g[:n], ratio)
    change = h["cross"]-d["cross"]
    log_argument = h["Z_plus"]*d["Z_minus"]/(h["Z_minus"]*d["Z_plus"])
    l_lower, l_upper = _log_interval(log_argument)
    s_lower, s_upper = _log_interval(ratio)
    upper = _outward(s_upper**2*change, True)
    lower = _outward(l_lower/2, False)
    separation = lower-upper
    if separation <= 0:
        raise ArithmeticError(f"finite {deletion} inequality was not strictly violated")
    return {"deletion": deletion, "f": f, "g": g, "s_is_log_of": ratio, "H_edges": full, "D_edges": reduced,
            "H": h, "D": d, "normalized_strength_approx": math.log(float(ratio))*math.sqrt(float(h["variance_sum"])),
            "cross_change": change, "polarity_log_ratio_argument": log_argument,
            "polarity_change_lower": lower, "polarity_change_upper": _outward(l_upper/2, True),
            "s_squared_times_cross_change_upper": upper, "strict_gap_lower": separation,
            "certified_ratio_lower": lower/upper}


def _derivative_witness(edges, probe, f, g, ratio):
    result = _rational_graph(len(f), edges, f, g, ratio, probe)
    _, s_upper = _log_interval(ratio)
    covariance = result["edge_covariance"]
    bound = _outward(s_upper**2 * covariance, True)
    if not 0 < bound < result["edge_derivative"]:
        raise ArithmeticError("rational edge witness did not separate the derivative inequality")
    return {"graph": edges, "probe": probe, "f": f, "g": g, "s_is_log_of": ratio, **result,
            "normalized_strength_approx": math.log(float(ratio))*math.sqrt(float(result["variance_sum"])),
            "s_squared_covariance_upper": bound, "certified_ratio_lower": result["edge_derivative"]/bound}


def exact_witnesses():
    ratio = Fraction(9, 2)
    d = ((0, 1, 401), (1, 2, 401))
    h = (*d, (0, 2, 2))
    vertex_added = (*d, (0, 3, 3), (2, 3, 3))
    one = _deleted_witness(h, d, (1, 0, 0), (0, 0, 1), ratio, "edge")
    two = _deleted_witness(vertex_added, d, (1, 0, 0, 0), (0, 0, 1, 0), ratio, "vertex")
    diagonal = _deleted_witness(vertex_added, (*d, (2, 3, 3)), (1, 0, 0, 0), (0, 0, 1, 0), ratio, "edge")
    strong_path = ((0, 1, 40001), (1, 2, 40001))
    lower_strength = _deleted_witness((*strong_path, (0, 2, 2)), strong_path, (1, 0, 0), (0, 0, 1),
                                      Fraction(77, 20), "edge")
    leaf = (*d, (1, 3, Fraction(101, 100)))
    leaf_with_triangle = (*leaf, (0, 2, 2))
    wide_disjoint = _deleted_witness(leaf_with_triangle, leaf, (10, 0, 0, 1), (0, 0, 10, 0),
                                     Fraction(29, 25), "edge")
    wide_overlap = _deleted_witness(leaf_with_triangle, leaf, (10, 0, 0, 1), (0, 0, 10, 1),
                                    Fraction(29, 25), "edge")
    # For singleton windows compare an elementary uniform derivative bound over
    # [rho_D,rho_H], independent of direct partition log subtraction.
    p = ((ratio*ratio-1)/(ratio*ratio+1))**2
    if one["D"]["cross"] != Fraction(200, 201)**2:
        raise ArithmeticError("path correlation does not match its two-edge product")
    derivative_floor = p/(1-p*p*one["D"]["cross"]**2)
    s_upper_elementary = Fraction(151, 100)
    exp_lower = sum(s_upper_elementary**k/math.factorial(k) for k in range(13))
    if not exp_lower > ratio or not derivative_floor > s_upper_elementary**2:
        raise ArithmeticError("single-window exact derivative-floor certificate did not close")
    return {"edge_derivative": _derivative_witness(((0, 1, 401),), (0, 1), (1, 0), (0, 1), ratio),
            "finite_edge_deletion": one, "finite_vertex_deletion": two,
            "finite_edge_deletion_nonadjacent_points": diagonal,
            "finite_edge_deletion_at_normalized_strength_below_2_7": lower_strength,
            "finite_edge_deletion_wide_disjoint": wide_disjoint, "finite_edge_deletion_wide_overlap": wide_overlap,
            "singleton_derivative_certificate": {"p_tanh_squared": p, "rho_D": one["D"]["cross"],
                                                "derivative_floor": derivative_floor,
                                                "s_squared_strict_upper": s_upper_elementary**2}}


def _connected(n, edges):
    reached = {0}
    for _ in range(n-1):
        for i, j in edges:
            if i in reached or j in reached:
                reached.update((i, j))
    return len(reached) == n


def _all_graphs(n):
    edges = tuple(combinations(range(n), 2))
    for m in range(n-1, len(edges)+1):
        for selected in combinations(edges, m):
            if _connected(n, selected):
                yield selected


def _windows(n, rng):
    f, g, kind = [], [], []

    def append(x, y, label):
        f.append(x)
        g.append(y)
        kind.append(label)

    point = np.eye(n, dtype=int)
    for i, j in combinations(range(n), 2):
        append(point[i], point[j], "point")
        append(point[i], 8*point[j], "point_asymmetric")
    for i in range(n):
        append(point[i], point[i], "point_overlap")
    for labels in product((0, 1, 2), repeat=n):
        left, right = np.equal(labels, 1), np.equal(labels, 2)
        if left.sum() and right.sum() and left.sum()+right.sum() >= 3 and labels.index(1) < labels.index(2):
            append(left.astype(int), right.astype(int), "wide_disjoint_binary")
    for label in ("weighted_disjoint", "weighted_overlap"):
        for _ in range(24):
            left = rng.choice([0, 1, 2, 4, 8, 16], size=n)
            right = rng.choice([0, 1, 2, 4, 8, 16], size=n)
            if label == "weighted_disjoint":
                selector = rng.integers(0, 2, size=n)
                left *= selector
                right *= (1-selector)
            if left.any() and right.any() and (label == "weighted_disjoint" or np.any(left*right)):
                append(left, right, label)
    return np.stack(f), np.stack(g), kind


def _spin(n):
    return 1 - 2*((np.arange(1 << (n-1))[:, None] >> np.arange(n)) & 1)


def _graph_scan(records, n, edges, j, spin, f, g, kind, coupling_kind):
    left, right = np.array(edges).T
    tau = spin[:, left]*spin[:, right]
    edge_positive = (tau+1)/2
    edge_negative = 1-edge_positive
    field_f, field_g = f @ spin.T, g @ spin.T
    field_product = field_f*field_g
    energy = j @ tau.T
    weights = np.exp(energy-energy.max())
    weights /= weights.sum()
    p_plus, p_minus = weights @ edge_positive, weights @ edge_negative
    c_plus = (field_product*weights) @ edge_positive
    c_minus = (field_product*weights) @ edge_negative
    covariance = 2*(c_plus*p_minus-c_minus*p_plus)
    usable = covariance > COV_FLOOR
    normalized_s = np.sqrt((field_f+field_g)**2 @ weights)
    labels = np.array(kind, dtype="U24")
    field_sizes = (f+g).max(axis=1)
    edge_set = set(edges)
    singles = np.flatnonzero(labels == "point")
    for k in singles:
        i, h = np.flatnonzero(f[k])[0], np.flatnonzero(g[k])[0]
        labels[k] = "point_adjacent" if (i, h) in edge_set else "point_nonadjacent"
    graph_type = "tree" if len(edges) == n-1 else "cyclic"
    for norm in NORMS:
        s = norm/normalized_s
        plus = np.cosh(s[:, None]*(field_f+field_g))*weights
        minus = np.cosh(s[:, None]*(field_f-field_g))*weights
        pp, pn = plus @ edge_positive, plus @ edge_negative
        mp, mn = minus @ edge_positive, minus @ edge_negative
        derivative = (pp*mn-pn*mp)/(plus.sum(axis=1)*minus.sum(axis=1))[:, None]
        ratio = np.divide(derivative, s[:, None]**2*covariance, out=np.full_like(covariance, np.nan), where=usable)
        for label in np.unique(labels):
            key = (coupling_kind, graph_type, label, norm)
            rows = np.flatnonzero(labels == label)
            data = ratio[rows]
            good = np.isfinite(data)
            record = records.setdefault(key, {"usable": 0, "below_covariance_floor": 0, "violations": 0,
                                             "negative_derivative_below_minus_1e_minus_11": 0,
                                             "below_floor_positive_gap_over_1e_minus_11": 0,
                                             "maximum_ratio": None, "minimum_ratio": None})
            record["usable"] += int(good.sum())
            record["below_covariance_floor"] += int(data.size-good.sum())
            record["violations"] += int(np.count_nonzero(data > 1 + VIOLATION))
            record["negative_derivative_below_minus_1e_minus_11"] += int(np.count_nonzero(derivative[rows] < -1e-11))
            gap = derivative[rows] - s[rows, None]**2*covariance[rows]
            record["below_floor_positive_gap_over_1e_minus_11"] += int(np.count_nonzero((~good) & (gap > 1e-11)))
            if good.any():
                maximum = float(np.nanmax(data))
                minimum = float(np.nanmin(data))
                if record["minimum_ratio"] is None or minimum < record["minimum_ratio"]:
                    record["minimum_ratio"] = minimum
                if record["maximum_ratio"] is None or maximum > record["maximum_ratio"]:
                    i, e = np.unravel_index(np.nanargmax(data), data.shape)
                    window = rows[i]
                    record["maximum_ratio"] = maximum
                    record["witness"] = {"n": n, "edges": edges, "couplings": j.tolist(), "probe": edges[e],
                                         "f": f[window].tolist(), "g": g[window].tolist(), "s": float(s[window]),
                                         "max_window_coefficient": int(field_sizes[window]),
                                         "edge_covariance": float(covariance[window, e]),
                                         "edge_derivative": float(derivative[window, e])}


def scan(max_vertices, heterogeneous):
    rng = np.random.default_rng(SEED)
    records = {}
    inventory = {}
    arrays = {n: (_spin(n), *_windows(n, rng)) for n in range(2, max(max_vertices, 7)+1)}
    for n in range(2, max_vertices+1):
        count = 0
        for edges in _all_graphs(n):
            for coupling in COUPLINGS:
                _graph_scan(records, n, edges, np.full(len(edges), coupling), *arrays[n], "uniform")
            count += 1
        inventory[n] = count
    for draw in range(heterogeneous):
        n = 3 + draw % 5
        order = rng.permutation(n)
        edge_set = {tuple(sorted((int(order[k]), int(order[rng.integers(k)])))) for k in range(1, n)}
        if draw % 2:
            for edge in combinations(range(n), 2):
                if rng.random() < .45:
                    edge_set.add(edge)
        edges = tuple(sorted(edge_set))
        j = np.exp(rng.uniform(math.log(.015), math.log(4.5), size=len(edges)))
        _graph_scan(records, n, edges, j, *arrays[n], "heterogeneous")
    return {
        "scan": {"connected_uniform_graph_count_by_vertices": inventory, "uniform_couplings": COUPLINGS,
                 "heterogeneous_graphs": heterogeneous, "normalized_strength_sqrt_var": NORMS,
                 "seed": SEED, "covariance_floor": COV_FLOOR, "violation_ratio_tolerance": VIOLATION},
        "groups": [{"coupling": key[0], "topology": key[1], "window": key[2], "normalized_strength": key[3], **row}
                   for key, row in sorted(records.items())],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--max-vertices", type=int, choices=(2, 3, 4, 5), default=5)
    parser.add_argument("--heterogeneous", type=int, default=240)
    args = parser.parse_args()
    result = {"format": "polarity-edge/1",
              "edge_ratio_convention": "aligned/opposed Boltzmann weight ratio exp(2J)",
              "special_case": "Singleton windows with x=sa,y=sb and p=tanh(x)tanh(y) have L=atanh(p*rho). The exact relative derivative is p/[x*y*(1-p²rho²)]. Thus p/(1-p²rho_H²)<=x*y guarantees the comparison for every subgraph of this H retaining both sites. The universally valid singleton bound replaces x*y by p/(1-p²rho_H²).",
              "singleton_sufficient_conditions": [
                  "For z>=0, tanh(z)<=z/sqrt(1+2*z²/3). For z²<3 this follows from sinh(z)²<=z²/(1-z²/3), by bounding the successive coefficient ratios of (cosh(2z)-1)/2 by 1/3. For z²>=3 the claimed tanh upper bound is at least one.",
                  "Set u=x²,v=y² and B=(1+2u/3)(1+2v/3). Then p/(xy*(1-p²rho²))<=sqrt(B)/(B-rho²uv). Since sqrt(B)<=1+(u+v)/3, it suffices that (rho²-4/9)*uv<=(u+v)/3.",
                  "The latter holds at every singleton strength when rho<=2/3. If R²=u+v+2rho*sqrt(uv), then uv/(u+v)<=R²/[4(1+rho)]. For rho>2/3, the sufficient bound R²<=4(1+rho)/[3(rho²-4/9)] is weakest at rho=1, where the right side is 24/5. Use rho=rho_H for a uniform bound on the whole deletion interval.",
              ],
              **exact_witnesses(), **scan(args.max_vertices, args.heterogeneous)}
    temporary = args.output.with_suffix(".pending")
    temporary.write_text(json.dumps(result, indent=2, default=str, allow_nan=False) + "\n")
    temporary.replace(args.output)


if __name__ == "__main__":
    main()
