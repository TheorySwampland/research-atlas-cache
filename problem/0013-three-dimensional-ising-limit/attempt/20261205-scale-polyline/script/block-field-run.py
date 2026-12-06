# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Recover a four-window response of the last-scale binary star from ordinary fields."""

import argparse
from itertools import product
import json
from math import exp, fsum, sqrt
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
LAMBDA = .20
T = 1.
STRENGTHS = np.array((.0125, .025, .05, .10, .20))
FIELD = sqrt(T*LAMBDA/3)
EPS = np.array(list(product((1, -1), repeat=4)))
TAU = np.array(list(product((1, -1), repeat=3)))
PARITY = EPS.prod(axis=1)
WICK = ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))
MOMENT_SHAPES = {
    "star_weight": (2,),
    "weighted_two_point": (2, 4, 4),
    "audit_weighted_four_point": (2,),
    "weighted_sinh_readout": (2, len(STRENGTHS)),
    "positive_field_ratios_zero": (len(STRENGTHS), 16),
    "positive_field_ratios_star": (len(STRENGTHS), 8, 16),
    "positive_auxiliary_ratios_at_zero": (8,),
}


def wick(c):
    return fsum(c[i, j]*c[k, l] for i, j, k, l in WICK)


def orbit_moments(group, pool_moment, transforms):
    """Average even observables over all FK type flips, modulo the global flip."""
    active = np.any(group != 0, axis=2)
    counts = active.sum(axis=1)
    compact = np.take_along_axis(group, np.argsort(~active, axis=1)[..., None], axis=1)
    count = len(group)
    moment = {key: np.zeros(shape) for key, shape in MOMENT_SHAPES.items()}
    for degree in np.unique(counts):
        rows = compact[counts == degree, :degree]
        flips = np.array([(1, *s) for s in product((1, -1), repeat=degree-1)]) if degree else np.zeros((1, 0))
        multiplicity = len(flips)
        chunk = max(1, 8192 // multiplicity)
        for start in range(0, len(rows), chunk):
            configs = (flips @ rows[start:start+chunk]).reshape(-1, 7)
            x, d = configs[:, :4], configs[:, 4:]
            aux_field = FIELD*(d @ TAU.T)
            aux_weights = np.exp(aux_field)
            star = np.cosh(FIELD*d).prod(axis=1)
            weights = np.column_stack((np.ones(len(x)), star))
            f = np.prod(x, axis=1)
            measure = multiplicity*count
            moment["star_weight"] += weights.sum(axis=0)/measure
            moment["weighted_two_point"] += np.einsum("na,ni,nj->aij", weights, x, x)/measure
            moment["audit_weighted_four_point"] += (f @ weights)/measure
            moment["positive_auxiliary_ratios_at_zero"] += aux_weights.sum(axis=0)/measure
            signed = x @ EPS.T
            for i, h in enumerate(STRENGTHS):
                stable = np.prod(np.sinh(h*x)/h, axis=1)
                ordinary = np.exp(h*signed)
                moment["weighted_sinh_readout"][:, i] += (stable @ weights)/measure
                moment["positive_field_ratios_zero"][i] += ordinary.sum(axis=0)/measure
                moment["positive_field_ratios_star"][i] += (aux_weights.T @ ordinary)/measure
    # Restore the missing global spin flip to each strictly ordinary field ratio.
    n = moment["positive_field_ratios_zero"]
    p = moment["positive_field_ratios_star"]
    j = moment["positive_auxiliary_ratios_at_zero"]
    moment["positive_field_ratios_zero"] = .5*(n+n[:, ::-1])
    moment["positive_field_ratios_star"] = .5*(p+p[:, ::-1, ::-1])
    moment["positive_auxiliary_ratios_at_zero"] = .5*(j+j[::-1])
    moment["two_point_base"] = pool_moment(
        group.reshape(-1, 7).T @ group.reshape(-1, 7) / count, transforms)
    for kind in range(2):
        second = moment["weighted_two_point"][kind]
        moment["weighted_two_point"][kind] = pool_moment(
            np.pad(second, [(0, 3), (0, 3)]), transforms)[:4, :4]
    return moment


def gaussian_moments(cov):
    carrier = np.column_stack((np.zeros(8), np.full(8, FIELD)))
    x_cov = cov[:4, :4]
    external_d = carrier.T[..., None]*TAU[None, ...]
    shift = external_d @ cov[4:, :4]
    aux_ratio = np.exp(.5*np.einsum("azi,ij,azj->az", external_d, cov[4:, 4:], external_d))
    z = aux_ratio.mean(axis=1)
    c = z[:, None, None]*x_cov+np.einsum("az,azi,azj->aij", aux_ratio, shift, shift)/8
    fourth = np.prod(shift, axis=2) + wick(x_cov)
    for i in range(4):
        for j in range(i+1, 4):
            k, l = [a for a in range(4) if a not in (i, j)]
            fourth += shift[:, :, i]*shift[:, :, j]*x_cov[k, l]
    pos = []
    stable = np.zeros((2, len(STRENGTHS)))
    orbit_indices = np.arange(16)
    for i, h in enumerate(STRENGTHS):
        means = h*(shift @ EPS.T)
        mark_term = .5*h*h*np.einsum("ni,ij,nj->n", EPS, x_cov, EPS)
        pos.append(aux_ratio[..., None]*np.exp(means+mark_term))
        coeff = np.zeros((2, 8, 16))
        coeff[..., 0] = aux_ratio*np.exp(.5*h*h*np.trace(x_cov))
        factors = [(1 << k, h*shift[:, :, k]) for k in range(4)]
        factors += [((1 << k) | (1 << l), h*h*x_cov[k, l])
                    for k in range(4) for l in range(k + 1, 4)]
        # Multiplication in the sign characters gives the parity coefficient
        # without subtracting any order-one partition ratios.
        for mask, value in factors:
            c_beta, s_beta = np.cosh(value), np.sinh(value)
            coeff = (coeff*np.expand_dims(c_beta, axis=-1)
                     + coeff[..., orbit_indices ^ mask]*np.expand_dims(s_beta, axis=-1))
        stable[:, i] = coeff[..., 15].mean(axis=1)/h**4
    pos = np.array(pos)
    return {"star_weight": z, "weighted_two_point": c,
            "audit_weighted_four_point": (aux_ratio*fourth).mean(axis=1),
            "weighted_sinh_readout": stable,
            "positive_field_ratios_zero": pos[:, 0].mean(axis=1),
            "positive_field_ratios_star": pos[:, 1],
            "positive_auxiliary_ratios_at_zero": aux_ratio[1], "two_point_base": cov}


def average(replicas):
    return {name: np.mean([r[name] for r in replicas], axis=0) for name in replicas[0]}


def ratio_readouts(moments):
    positive = np.stack((moments["positive_field_ratios_zero"],
                         moments["positive_field_ratios_star"].mean(axis=1)))
    return np.array([[fsum((PARITY*row).tolist())/(16*h**4) for h, row in zip(STRENGTHS, variant)]
                     for variant in positive])


def apply_readout(moments):
    original = moments["two_point_base"]
    variance = np.diag(original)[:4].mean()
    unit = variance**2
    v = {"base_window_variance_in_training_units": variance,
         "base_Wick": wick(original[:4, :4])/unit}
    numerator = moments["weighted_sinh_readout"]/unit
    from_ratios = ratio_readouts(moments)/unit
    all_models = []
    for i, kind in enumerate(("no_star", "star")):
        z = moments["star_weight"][i]
        c = moments["weighted_two_point"][i]/(z*variance)
        f = moments["audit_weighted_four_point"][i]/(z*unit)
        w = wick(c)
        record = {f"{kind}.Z": z, f"{kind}.Wick": w,
                  f"{kind}.direct_F_audit": f, f"{kind}.direct_K_audit": w-f}
        for k, h in enumerate(STRENGTHS):
            H = numerator[i, k]
            field_f = H/z
            record[f"{kind}.field_{h}.weighted_H"] = H
            record[f"{kind}.field_{h}.from_positive_partition_ratios_H"] = from_ratios[i, k]
            record[f"{kind}.field_{h}.F"] = field_f
            record[f"{kind}.field_{h}.K"] = w-field_f
            record[f"{kind}.field_{h}.F_minus_direct_audit"] = field_f-f
        for k in (0, 1):
            lower, middle, upper = numerator[i, k:k+3]
            H = (64*lower - 20*middle + upper)/45
            lower_ratio, middle_ratio, upper_ratio = from_ratios[i, k:k+3]
            H_from_ratios = (64*lower_ratio - 20*middle_ratio + upper_ratio)/45
            f_extrapolated = H/z
            source = f"{kind}.richardson_max_{STRENGTHS[k+2]}"
            record[source+".weighted_H"] = H
            record[source+".F_from_positive_partition_ratios"] = H_from_ratios/z
            record[source+".F"] = f_extrapolated
            record[source+".K"] = w-f_extrapolated
            record[source+".F_minus_direct_audit"] = f_extrapolated-f
        v.update(record)
        all_models.append(c.tolist())
    return v, all_models


def summarize(replicas, gaussian=False):
    def calculate(selected):
        mean = average(selected)
        return gaussian_moments(mean["two_point_base"]) if gaussian else mean

    full = calculate(replicas)
    center, covariance = apply_readout(full)
    deleted = [apply_readout(calculate(replicas[:i]+replicas[i+1:]))[0] for i in range(len(replicas))]
    errors = {}
    for key in center:
        leaves = np.array([row[key] for row in deleted])
        error = sqrt((len(leaves)-1)*np.mean((leaves-leaves.mean())**2))
        errors[key] = {"value": float(center[key]), "replica_se": float(error)}
    check = np.abs(ratio_readouts(full)-full["weighted_sinh_readout"])
    if check.max() > 1e-7:
        raise ValueError(f"positive partition ratio parity instability: {check.max():g}")
    if not np.isclose(full["star_weight"][1], np.mean(full["positive_auxiliary_ratios_at_zero"]), atol=1e-12):
        raise ValueError("binary star ratio does not equal mean positive ordinary-field ratio")
    return {"moments": errors, "weighted_covariance_in_reported_units": covariance,
            "base_covariance_in_training_units": full["two_point_base"].tolist(),
            "maximum_absolute_H_ratio_roundoff": float(check.max()),
            "positive_partition_ratios": {
                "no_star": full["positive_field_ratios_zero"].tolist(),
                "auxiliary_at_zero_window_field": full["positive_auxiliary_ratios_at_zero"].tolist(),
                "star": full["positive_field_ratios_star"].tolist()}}


def run_side(side, helpers):
    previous = helpers["load_replica"]
    training = [previous("free", side, i) for i in helpers["TRAIN"]]
    labels = training[0][1]
    indices = [*range(4), *(5+labels.index((2, mask)) for mask in (4, 2, 1))]
    moments = np.mean([np.mean(values**2, axis=0) for values, _ in training], axis=0)
    train_variance = np.mean(moments[:4])
    sd_total = sqrt(moments[4])
    normalization = np.array([sqrt(train_variance)]*4+[sd_total]*3)

    def analyze(group_list):
        transforms = [(np.r_[order[:4], order[5:]], np.r_[sign[:4], sign[5:]])
                      for order, sign in helpers["symmetry_transforms"]("free", [(2, m) for m in (4, 2, 1)])]
        transforms = [(np.where(order >= 5, order-1, order), sign) for order, sign in transforms]
        pool = helpers["pool_moment"]
        return [orbit_moments(group/normalization, pool, transforms) for group in group_list]

    def collect_orbits(confirm):
        return [helpers["load_orbit"](side, i, len(moments), confirm)[:, :, indices]
                for i in helpers["HOLDOUT"]]

    train_replicas = analyze([values[:, None, indices] for values, _ in training])
    raw_holdout = collect_orbits(False)
    heldout = analyze(raw_holdout)
    result = {"L": side, "boundary": "free", "training_V": float(train_variance),
              "training_SD_total_mean": sd_total, "training_kept_each": len(training[0][0]),
              "training_replicas": list(helpers["TRAIN"]), "holdout_replicas": list(helpers["HOLDOUT"]),
              "holdout_kept_each": len(raw_holdout[0]),
              "train_raw_signs": summarize(train_replicas),
              "holdout_FK_orbit": summarize(heldout),
              "Gaussian_with_holdout_covariance": summarize(heldout, gaussian=True)}
    if side == 8:
        confirm = collect_orbits(True)
        confirmation = analyze(confirm)
        result["confirm_kept_each"] = len(confirm[0])
        result["confirm_FK_orbit"] = summarize(confirmation)
        result["Gaussian_with_confirm_covariance"] = summarize(confirmation, gaussian=True)
    return result


def self_test():
    covariance = np.eye(7)
    covariance[:4, :4] = .8*np.eye(4)+.2
    g = gaussian_moments(covariance)
    np.testing.assert_allclose(g["weighted_two_point"][1]/g["star_weight"][1], covariance[:4, :4],
                               rtol=0, atol=1e-15)
    np.testing.assert_allclose(g["weighted_sinh_readout"][0],
                               g["weighted_sinh_readout"][1]/g["star_weight"][1], rtol=0, atol=1e-15)
    np.testing.assert_allclose(ratio_readouts(g), g["weighted_sinh_readout"], rtol=0, atol=1e-7)
    independent = orbit_moments(np.eye(7)[None, :, :], lambda matrix, _: matrix, [])
    np.testing.assert_allclose(independent["star_weight"], [1, np.cosh(FIELD)**3], rtol=0, atol=1e-14)
    np.testing.assert_allclose(independent["weighted_sinh_readout"], 0, rtol=0, atol=1e-15)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, nargs="+", choices=(8, 16, 32), default=[8, 16, 32])
    args = parser.parse_args()
    self_test()
    helpers = runpy.run_path(str(HERE / "wick-path-run.py"))
    f = HERE.parent / "output" / "block-field-run.json"
    existing = json.loads(f.read_text()) if f.exists() else {"size": []}
    result = {
        "format": "last-scale-binary-field/1", "scope": "last 2^3 grid only",
        "lambda": LAMBDA, "t": T, "field_amplitude_coefficient": FIELD,
        "original_window_source_strengths_in_frozen_training_units": STRENGTHS.tolist(),
        "window_signs": EPS.tolist(), "auxiliary_signs": TAU.tolist(),
        "field_ratio_order": "h, then tau for star, then epsilon; ordinary free Ising partition ratios",
        "readout": "The alternating sum of positive ordinary partition ratios is H. "
                   "The product-of-sinh implementation evaluates the same signed sum stably before averaging. "
                   "The direct four-point moments are excluded from reconstruction and used only for audit.",
        "richardson_error_in_exact_original_units": {
            str(h): h**6*(1-T*LAMBDA)**(-.5)*exp(5)/(45*(5*(1-T*LAMBDA)/8)**5) for h in (.05, .10)},
        "size": existing["size"]}
    for side in sorted(set(args.side)):
        entry = run_side(side, helpers)
        result["size"] = sorted([r for r in result["size"] if r["L"] != side]+[entry], key=lambda r: r["L"])
        helpers["write"](f, result)
        holdout = entry.get("confirm_FK_orbit", entry["holdout_FK_orbit"])["moments"]
        print(f"L{side}: star Z={holdout['star.Z']}, original Wick={holdout['base_Wick']}, "
              f"field F={holdout['star.richardson_max_0.05.F']}, "
              f"field K={holdout['star.richardson_max_0.05.K']}, "
              f"star audit F={holdout['star.direct_F_audit']}", flush=True)


if __name__ == "__main__":
    main()
