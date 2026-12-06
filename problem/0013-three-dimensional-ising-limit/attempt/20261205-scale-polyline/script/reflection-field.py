# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Single binary auxiliary spin on the final reflected half-box difference."""

import argparse
from itertools import product
import json
from math import fsum, sqrt
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
S = np.array((0., .5, 1., 2., 3.))
H = np.array((.0125, .025, .05))
TAU = np.array((1, -1))
EPS = np.array(list(product((1, -1), repeat=4)))
PARITY = EPS.prod(axis=1)
EXTRAPOLATE = np.array((64., -20., 1.))/45
WINDOW_REFLECTION = np.array((0, 2, 1, 3))
EPS_REFLECTION = ((1-EPS[:, WINDOW_REFLECTION])//2) @ np.array((8, 4, 2, 1))
FULL_REFLECTION = np.r_[WINDOW_REFLECTION, 4]
FULL_REFLECTION_SIGNS = np.array((1, 1, 1, 1, -1))
SHAPES = {"weights": (len(S), 2), "weighted_two_point": (len(S), 4, 4),
          "weighted_four_audit": (len(S),), "stable_H": (len(S), len(H)),
          "positive_field_ratios": (len(S), len(H), 2, 16), "original_covariance": (5, 5)}
METRICS = ("Z", "E_w_squared", "overlap_ESS_fraction", "Wick", "F_from_fields", "K_from_fields",
           "paired_delta_K", "F_direct_audit", "field_F_minus_direct_audit",
           "F_from_positive_partition_ratios", "C14_in_fixed_positive_field", "V1_in_fixed_positive_field",
           "V4_in_fixed_positive_field", "paired_C14_drop", "paired_V1_drop", "paired_V4_drop")


def wick(cov):
    return fsum(cov[a, b]*cov[c, d] for a, b, c, d in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)))


def pool_reflection(cov):
    reflected = cov[np.ix_(FULL_REFLECTION, FULL_REFLECTION)]*np.outer(
        FULL_REFLECTION_SIGNS, FULL_REFLECTION_SIGNS)
    return .5*(cov + reflected)


def orbit_measure(group):
    mark = group.reshape(-1, 5)
    n = len(group)
    total = {key: np.zeros(shape) for key, shape in SHAPES.items()}
    total["original_covariance"] = pool_reflection(mark.T @ mark / n)
    active = np.any(group != 0, axis=2)
    counts = active.sum(axis=1)
    packed = np.take_along_axis(group, np.argsort(~active, axis=1)[..., None], axis=1)
    for k in np.unique(counts):
        signs = np.array([(1, *tail) for tail in product((1, -1), repeat=k-1)]) if k else np.zeros((1, 0))
        rows = packed[counts == k, :k]
        multiplicity = len(signs)
        chunk = max(1, 8192//multiplicity)
        for start in range(0, len(rows), chunk):
            state = (signs @ rows[start:start+chunk]).reshape(-1, 5)
            x, d = state[:, :4], state[:, 4]
            auxiliary = (d[:, None]*S[None, :])
            weight = np.cosh(auxiliary)
            denominator = n*multiplicity
            total["weights"][:, 0] += weight.sum(axis=0)/denominator
            total["weights"][:, 1] += (weight**2).sum(axis=0)/denominator
            total["weighted_two_point"] += np.einsum("ns,ni,nj->sij", weight, x, x)/denominator
            total["weighted_four_audit"] += (np.prod(x, axis=1) @ weight)/denominator
            aux_ratio = np.exp(auxiliary[:, :, None]*TAU[None, None, :]).reshape(-1, 2*len(S))
            mark_field = x @ EPS.T
            for i, h in enumerate(H):
                stable = np.prod(np.sinh(h*x)/h, axis=1)
                total["stable_H"][:, i] += (stable @ weight)/denominator
                ordinary = np.exp(h*mark_field)
                total["positive_field_ratios"][:, i] += (
                    (aux_ratio.T @ ordinary).reshape(-1, 2, 16)/denominator)
    # The orbit representation fixes the overall orientation. Restore it to
    # each ordinary-field ratio; the other observables are already even.
    r = total["positive_field_ratios"]
    r = .5*(r+r[:, :, ::-1, ::-1])
    total["positive_field_ratios"] = .5*(r+r[:, :, ::-1, :][..., EPS_REFLECTION])
    c = total["weighted_two_point"]
    total["weighted_two_point"] = .5*(c+c[:, WINDOW_REFLECTION][:, :, WINDOW_REFLECTION])
    return total


def unpack(flat):
    split = {}
    cursor = 0
    for key, shape in SHAPES.items():
        width = int(np.prod(shape))
        split[key] = flat[cursor:cursor+width].reshape(shape)
        cursor += width
    return split


def pack(measure):
    return np.concatenate([measure[key].reshape(-1) for key in SHAPES])


def projection(field_ratios):
    aux_mean = field_ratios.mean(axis=2)
    return np.array([[fsum((row*PARITY).tolist())/(16*h**4) for h, row in zip(H, field)]
                     for field in aux_mean])


def from_moments(measure):
    z = measure["weights"][:, 0]
    w2 = measure["weights"][:, 1]
    variance = np.diag(measure["original_covariance"])[:4].mean()
    unit = variance**2
    modified_two = measure["weighted_two_point"]/(z[:, None, None]*variance)
    W = np.array([wick(cov) for cov in modified_two])
    audit_F = measure["weighted_four_audit"]/(z*unit)
    field_F = (measure["stable_H"] @ EXTRAPOLATE)/(z*unit)
    positive_F = (projection(measure["positive_field_ratios"]) @ EXTRAPOLATE)/(z*unit)
    K = W-field_F
    # Reflection combined with global flip preserves +sD but flips X1 and X4.
    # Their means are exactly zero, and the star moments agree with fixed +sD.
    c14, v1, v4 = modified_two[:, 0, 3], modified_two[:, 0, 0], modified_two[:, 3, 3]
    return np.column_stack((z, w2, z*z/w2, W, field_F, K, K-K[0],
                            audit_F, field_F-audit_F, positive_F, c14, v1, v4,
                            c14[0]-c14, v1[0]-v1, v4[0]-v4))


def summarize(groups, jackknife):
    packed = np.stack([pack(orbit_measure(group)) for group in groups])
    pooled = unpack(packed.mean(axis=0))
    value, se = jackknife(packed, lambda x: from_moments(unpack(x)))
    positive = pooled["positive_field_ratios"]
    raw_H = projection(positive)
    discrepancy = np.abs(raw_H-pooled["stable_H"]).max()
    cov = pooled["original_covariance"]
    d = cov[:4, 4]
    if d[0] != 0 or d[3] != 0 or d[1] != -d[2]:
        raise ValueError("x/y reflection failed")
    if discrepancy > 5e-8*positive.max():
        raise ValueError("ordinary-field parity check lost unacceptable precision")
    output = []
    for i, s in enumerate(S):
        row = {key: {"value": float(value[i, j]), "replica_se": float(se[i, j])}
               for j, key in enumerate(METRICS)}
        row.update(s=float(s), gaussian_Z=float(np.exp(.5*s*s*cov[4, 4])),
                   gaussian_K=float(2*np.prod(s*d)),
                   gaussian_C14_drop=0., gaussian_V1_drop=0., gaussian_V4_drop=0.)
        output.append(row)
    return {"strength": output, "positive_partition_ratios": positive.tolist(),
            "weighted_H_in_training_units": pooled["stable_H"].tolist(),
            "maximum_absolute_H_partition_ratio_roundoff": float(discrepancy),
            "base_covariance_in_training_units": cov.tolist()}


def one_side(side, helpers):
    train = [helpers["load_replica"]("free", side, i) for i in helpers["TRAIN"]]
    labels = train[0][1]
    cols = [*range(4), 5+labels.index((2, 4)), 5+labels.index((2, 2))]
    var_train = np.mean([np.mean(draws*draws, axis=0) for draws, _ in train], axis=0)
    v = float(np.mean(var_train[:4]))
    sd = sqrt(var_train[4])

    def groups(confirm):
        group = [helpers["load_orbit"](side, i, len(var_train), confirm)[:, :, cols]
                 for i in helpers["HOLDOUT"]]
        for row in group:
            row[:, :, :4] /= sqrt(v)
            row[:, :, 4] = (row[:, :, 4]-row[:, :, 5])/(2*sd)
        return [row[:, :, :5] for row in group]

    base = groups(False)
    data = {"L": side, "beta": .221654626, "boundary": "free", "training_window_variance": v,
            "training_SD_total_mean": sd, "training_replicas": list(helpers["TRAIN"]),
            "validation_replicas": list(helpers["HOLDOUT"]), "validation_kept_each": len(base[0]),
            "validation": summarize(base, helpers["delete_one"])}
    if side == 8:
        confirm = groups(True)
        data["confirmation_kept_each"] = len(confirm[0])
        data["confirmation"] = summarize(confirm, helpers["delete_one"])
    primary = data.get("confirmation", data["validation"])
    for row in primary["strength"]:
        drops = [row[f"paired_{key}_drop"] for key in ("C14", "V1", "V4")]
        drop_display = [f"{d['value']:.6g} +/- {d['replica_se']:.3g}" for d in drops]
        print(f"L{side} s={row['s']:g} Z={row['Z']['value']:.6g} "
              f"K={row['K_from_fields']['value']:.6g} "
              f"DeltaK={row['paired_delta_K']['value']:+.6g} +/- {row['paired_delta_K']['replica_se']:.4g} "
              f"ESS={row['overlap_ESS_fraction']['value']:.5g}; "
              f"two-point drops {drop_display}", flush=True)
    return data


def self_test():
    independent = orbit_measure(np.eye(5)[None, :, :])
    np.testing.assert_allclose(independent["weights"][:, 0], np.cosh(S), atol=1e-14)
    np.testing.assert_allclose(independent["stable_H"], 0., atol=1e-14)
    np.testing.assert_allclose(independent["stable_H"], projection(independent["positive_field_ratios"]),
                               atol=1e-7, rtol=0)
    # Endpoints are fixed and the middle windows interchange under x/y swap.
    c = np.arange(25).reshape(5, 5)
    pooled = pool_reflection(c)
    np.testing.assert_array_equal(pooled[[0, 3], 4], [0., 0.])
    assert pooled[1, 4] == -pooled[2, 4]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, choices=(8, 16, 32), nargs="+", default=[8, 16, 32])
    args = parser.parse_args()
    self_test()
    helpers = runpy.run_path(str(HERE / "wick-path-run.py"))
    filename = HERE.parent / "output" / "reflection-field.json"
    old = json.loads(filename.read_text()) if filename.exists() else {"size": []}
    result = {"format": "last-scale-reflection-field/1", "scope": "single auxiliary Ising spin on last 2^3 grid",
              "direction": "D=(D_x-D_y)/2, half-box magnetization contrasts divided by original total mean SD",
              "prior_to_field": "unmodified nearest-neighbor Ising model with free boundaries",
              "weighted_symmetry": "global flip and x/y swap; no other spatial pooling",
              "strengths": S.tolist(), "h_in_frozen_training_units": H.tolist(),
              "window_signs": EPS.tolist(), "auxiliary_sign": TAU.tolist(),
              "positive_ratio_table_axes": "s, h, auxiliary sign, window sign",
              "overlap_formula": "E[w]^2 / E[w^2], averaging both weight moments over the FK sign orbit",
              "gaussian_null": "Cov(X_1,D)=Cov(X_4,D)=0 exactly after reflection; the shift cumulant contribution vanishes",
              "fixed_field": "For X1 and X4, reflection followed by global flip proves zero fixed-field means. "
                             "The weighted even moments equal fixed +sD covariances. Drop is s=0 minus s.",
              "validation_error": "whole-replica jackknife, including paired subtraction of the s=0 readout",
              "size": old["size"]}
    for side in sorted(set(args.side)):
        row = one_side(side, helpers)
        result["size"] = sorted([r for r in result["size"] if r["L"] != side]+[row], key=lambda r: r["L"])
        helpers["write"](filename, result)


if __name__ == "__main__":
    main()
