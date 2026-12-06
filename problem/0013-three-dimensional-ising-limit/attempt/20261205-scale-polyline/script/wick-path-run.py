# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Two-strength parity-projected Ising-versus-Wick certificate for four fixed windows."""

import argparse
from itertools import permutations, product
import json
from math import fsum
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "wick-path"
BETA = 0.221654626
CORNERS = (0, 3, 5, 6)
AXES = (4, 2, 1)
FAMILIES = {"axial": AXES, "face": (6, 5, 3)}
FRACTIONS = (.12, .30, .50)
TOTAL = .40
SIGNS = np.array([(1, *tail) for tail in product((1, -1), repeat=3)])
PARITY = SIGNS.prod(axis=1)
MATCHINGS = ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))
CONTRAST_START = 5
TRAIN = tuple(range(4))
HOLDOUT = tuple(range(4, 8))


def write(path, obj):
    temporary = path.with_suffix(".pending")
    temporary.write_text(json.dumps(obj, indent=2, allow_nan=False) + "\n")
    temporary.replace(path)


def contrast_features(block):
    """Follow the exact dyadic parent-sum map and retain every requested mode."""
    count, width, _, _ = block.shape
    fine_volume = (2*width)**3
    total = block.sum(axis=(1, 2, 3), dtype=np.int64)
    result = [total / fine_volume]
    labels = []
    while width >= 2:
        grid = np.indices((width,)*3, sparse=True)
        for family in FAMILIES.values():
            for mask in family:
                parity = sum(axis for axis, bit in zip(grid, AXES) if bit & mask)
                weight = np.where(parity % 2 == 0, 1, -1)
                result.append(np.einsum("nxyz,xyz->n", block, weight, dtype=np.int64) / fine_volume)
                labels.append((width, mask))
        parent = width // 2
        block = block.reshape(count, parent, 2, parent, 2, parent, 2).sum(axis=(2, 4, 6), dtype=np.int32)
        width = parent
    if not np.array_equal(block.reshape(count), total):
        raise ValueError("dyadic blocking changed the total spin")
    return np.column_stack(result), labels


def load_replica(boundary, side, replica):
    if boundary == "periodic":
        path = HERE.parent / "output" / "raw" / "ensemble" / "native" / f"L{side}" / f"replica-{replica:02d}.npz"
    else:
        path = RAW / "free" / f"L{side}" / f"wick-path-replica-{replica:02d}.npz"
    with np.load(path, allow_pickle=False) as source:
        metadata = json.loads(source["metadata"].item())
        mark, block = source["mark"], source["block"]
    if (metadata["L"] != side or metadata["J"] != BETA or metadata["replica"] != replica
            or metadata["mark_corners"] != list(CORNERS) or metadata["kept"] != len(mark)
            or metadata["split"] != ("train" if replica in TRAIN else "validation")
            or block.shape != (len(mark),)+(side//2,)*3):
        raise ValueError(f"unexpected native replica {path}")
    if (boundary == "periodic" and metadata.get("ensemble") != "native"
            or boundary == "free" and metadata.get("boundary") != "free"):
        raise ValueError(f"wrong Ising action in {path}")
    feature, labels = contrast_features(block)
    return np.column_stack((mark, feature)), labels


def bits(mask):
    return tuple(int(bool(mask & bit)) for bit in AXES)


def permute_mask(mask, axis_permutation):
    bit = bits(mask)
    return sum(AXES[i]*bit[axis_permutation[i]] for i in range(3))


def symmetry_transforms(boundary, labels):
    """Marks and mode carriers transform as signed permutations."""
    labels = list(labels)
    halves = CORNERS if boundary == "periodic" else (0,)
    for axis_permutation in permutations(range(3)):
        inverse = tuple(axis_permutation.index(i) for i in range(3))
        for half in halves:
            mark = [0]*4
            for original, corner in enumerate(CORNERS):
                mark[CORNERS.index(permute_mask(corner, axis_permutation) ^ half)] = original
            index = mark + [4]
            sign = [1]*5
            for width, mask in labels:
                predecessor = permute_mask(mask, inverse)
                index.append(CONTRAST_START + labels.index((width, predecessor)))
                phase = (width//2)*((half & mask).bit_count())
                sign.append((-1)**phase)
            yield np.array(index), np.array(sign)


def covariance(draws, transforms):
    # The exact spin-flip symmetry fixes every mean at zero.
    moment = (draws.T @ draws) / len(draws)
    return pool_moment(moment, transforms)


def pool_moment(moment, transforms):
    pooled = [moment[np.ix_(index, index)] * np.outer(sign, sign) for index, sign in transforms]
    return np.mean(pooled, axis=0)


def load_orbit(side, replica, columns, confirm):
    kind = "free-orbit-confirm" if confirm else "free-orbit"
    path = RAW / kind / f"L{side}" / f"wick-path-orbit-{replica:02d}.npz"
    with np.load(path, allow_pickle=False) as source:
        metadata = json.loads(source["metadata"].item())
        orbit = source["orbit"]
    if (metadata["format"] != "wick-path-free-fk-orbit/1" or metadata["L"] != side
            or metadata["J"] != BETA or metadata["replica"] != replica
            or metadata["mark_corners"] != list(CORNERS) or metadata["split"] != "validation"
            or orbit.shape != (metadata["kept"], 16, columns)):
        raise ValueError(f"invalid FK orbit file {path}")
    return orbit


def orbit_covariance(group, transforms):
    features = group.reshape(-1, group.shape[-1])
    return pool_moment(features.T @ features / len(group), transforms)


def relative_ess(weight):
    return np.mean(weight, axis=0)**2 / np.mean(weight**2, axis=0)


def plan(train, labels, total):
    grids = sorted({width for width, _ in labels}, reverse=True)
    if total == 0:
        return [], np.array([]), []
    level_strength = total / len(grids)
    xsum = train[:, :4].sum(axis=1)
    pilot_g = .30 / (np.mean(xsum**2) + total*np.mean(train[:, 4]**2))
    prior = np.zeros(len(train))
    choices = []
    columns = [4]
    weights = [total]
    for width in grids:
        weight = np.exp(pilot_g*prior)
        diagnostics = {}
        candidate = {}
        for family, masks in FAMILIES.items():
            col = [CONTRAST_START + labels.index((width, mask)) for mask in masks]
            candidate[family] = col
            square = (train[:, col]**2).mean(axis=1)
            diagnostics[family] = float(np.average(square, weights=weight))
        chosen = max(diagnostics, key=diagnostics.get)
        col = candidate[chosen]
        columns.extend(col)
        weights.extend([level_strength/3]*3)
        prior += .5*level_strength*(train[:, 4]**2 + (train[:, col]**2).mean(axis=1))
        choices.append({"grid_side": width, "physical_block_side": (2*grids[0])//width,
                        "lambda": level_strength, "pilot_g": pilot_g, "family": chosen,
                        "prior_tilt_mean_contrast_second_moment": diagnostics,
                        "prior_tilt_ESS_fraction": float(relative_ess(weight)), "columns": col})
    return columns, np.sqrt(weights), choices


def gaussian_eigenvalues(cov, scales):
    count = len(scales)
    values = []
    for sign in SIGNS:
        matrix = np.zeros((count+1, count+1))
        matrix[0, 0] = sign @ cov[:4, :4] @ sign
        cross = (sign @ cov[:4, 4:])*scales
        matrix[0, 1:] = matrix[1:, 0] = cross
        matrix[1:, 1:] = cov[4:, 4:] * np.outer(scales, scales)
        eigen = np.linalg.eigvalsh(matrix)
        if eigen.min() < -1e-9:
            raise ValueError("Gaussian feature covariance lost positive semidefiniteness")
        values.append(eigen.clip(min=0))
    return np.array(values)


def exp_remainder(x):
    return np.where(np.abs(x)<1e-4, x*x*(.5+x*(1/6+x/24)), np.expm1(x)-x)


def log_remainder(x):
    return np.where(np.abs(x)<1e-4, x*x*(.5+x*(1/3+x/4)), -np.log1p(-x)-x)


def gaussian_mgf(eigenvalues, g):
    x = g*eigenvalues
    if x.max() >= 1:
        raise ValueError("Gaussian determinant evaluated past a training/validation pole")
    log_mgf = -.5*np.log1p(-x).sum(axis=1)
    remainder = exp_remainder(log_mgf) + .5*log_remainder(x).sum(axis=1)
    return np.exp(log_mgf), remainder


def stage_path(normalized, choices, strength, mark_square):
    """Exact Boltzmann factors on the original configurations and all dyadic prefixes."""
    count = len(normalized)
    prior = np.zeros((count, 1))
    previous_weight = np.ones((count, 1))
    stages = []
    for item in [*choices, None]:
        if item is None:
            increment = mark_square
            label = "marked-root"
        else:
            square = (normalized[:, item["columns"]]**2).mean(axis=1)
            increment = .5*item["lambda"]*(normalized[:, [4]]**2 + square[:, None])
            label = f"grid-{item['grid_side']}"
        prior = prior + increment
        cumulative = np.exp(strength*prior)
        increment_weight = np.exp(strength*increment)
        step_mean = cumulative.mean(axis=0) / previous_weight.mean(axis=0)
        step_second = (previous_weight*increment_weight**2).mean(axis=0) / previous_weight.mean(axis=0)

        def signs(value):
            return np.broadcast_to(value, (len(SIGNS),)).tolist()

        stages.append({"stage": label, "Z_Ising": signs(cumulative.mean(axis=0)),
                       "conditional_partition_ratio": signs(step_mean),
                       "cumulative_ESS_fraction": signs(relative_ess(cumulative)),
                       "incremental_ESS_fraction_in_previous_ensemble": signs(step_mean**2/step_second),
                       "maximum_weight_share": signs(cumulative.max(axis=0)/cumulative.sum(axis=0))})
        previous_weight = cumulative
    return stages


def score(normalized, choices):
    background = np.zeros(len(normalized))
    for stage in choices:
        d2 = (normalized[:, stage["columns"]]**2).mean(axis=1)
        background += .5*stage["lambda"]*(normalized[:, 4]**2+d2)
    mark_square = .5*(normalized[:, :4] @ SIGNS.T)**2
    q = background[:, None]+mark_square
    return q, mark_square


def prepare_ising(normalized, choices, strengths):
    q, mark_square = score(normalized, choices)
    remainders = np.array([exp_remainder(g*q).mean(axis=0) for g in strengths])
    return remainders, mark_square


def orbit_remainders(group, choices, strengths):
    # The FK colors are uniform on every orbit of simultaneous mask-type flips.
    # All scores are even under the global flip, so fix the first group sign.
    columns = list(range(5)) if choices else list(range(4))
    columns.extend(i for stage in choices for i in stage["columns"])
    nonzero = np.any(group[:, :, columns] != 0, axis=2)
    counts = nonzero.sum(axis=1)
    moved = np.take_along_axis(group, np.argsort(~nonzero, axis=1)[..., None], axis=1)
    result = np.zeros((len(strengths), len(SIGNS)))
    for count in np.unique(counts):
        if not count:
            continue
        rows = moved[counts == count, :count, :]
        flips = np.array([(1, *tail) for tail in product((1, -1), repeat=count-1)])
        chunk = max(1, 4096 // len(flips))
        for start in range(0, len(rows), chunk):
            configs = (flips @ rows[start:start+chunk]).reshape(-1, group.shape[-1])
            q, _ = score(configs, choices)
            for i, g in enumerate(strengths):
                result[i] += exp_remainder(g*q).sum(axis=0)/len(flips)
    return result/len(group)


def wick(cov):
    return fsum(cov[a, b]*cov[c, d] for a, b, c, d in MATCHINGS)


def certificate(cov, scales, mean_ising_rem, strengths):
    g1, g2 = strengths
    eigen = gaussian_eigenvalues(cov, scales)
    gaussian = np.array([gaussian_mgf(eigen, g)[1] for g in strengths])
    delta = np.array([fsum((row*PARITY).tolist())/len(PARITY) for row in gaussian-mean_ising_rem])
    ratio = g1/g2
    denominator = 3*g1**2
    lower = (delta[0]-ratio**3*delta[1])/(denominator*(1-ratio))
    upper = delta[0]/denominator
    # The action uses the frozen training normalization; convert to held-out V.
    v_ratio = np.mean(np.diag(cov)[:4])
    return np.array([lower/v_ratio**2, upper/v_ratio**2, delta[0], delta[1]])


def delete_one(values, transform):
    stack = np.array(values)
    replicas = len(stack)
    full = stack.mean(axis=0)
    removed = [(replicas*full-row)/(replicas-1) for row in stack]
    estimates = np.stack([transform(item) for item in removed])
    se = np.sqrt((replicas-1)*np.mean((estimates-estimates.mean(axis=0))**2, axis=0))
    return transform(full), se


def synopsis(value, se):
    return {"value": float(value), "replica_se": float(se)}


def evaluate(train, holdout, hold_cov, transforms, labels, total, orbit=None):
    feature_columns, scales, choices = plan(np.concatenate(train, axis=0), labels, total)
    selected = [*range(4), *feature_columns]
    ctrain = np.mean([covariance(rep, transforms) for rep in train], axis=0)
    ctrain = ctrain[np.ix_(selected, selected)]
    matrices = [cov[np.ix_(selected, selected)] for cov in hold_cov]
    train_eigen = gaussian_eigenvalues(ctrain, scales)
    pole = 1 / train_eigen[0].max()
    heldout = np.concatenate(holdout, axis=0)
    mean_cov = np.mean(matrices, axis=0)
    test_eigen = gaussian_eigenvalues(mean_cov, scales)
    rows = []
    strength_pairs = [(fraction*pole/2, fraction*pole) for fraction in FRACTIONS]
    if orbit is None:
        conditional = None
    else:
        all_strengths = tuple(g for pair in strength_pairs for g in pair)
        conditional = [orbit_remainders(group, choices, all_strengths) for group in orbit]
    for i, (fraction, strengths) in enumerate(zip(FRACTIONS, strength_pairs)):
        g2 = strengths[1]
        if conditional is None:
            remainders = [prepare_ising(replica, choices, strengths)[0] for replica in holdout]
        else:
            remainders = [replica[2*i:2*i+2] for replica in conditional]
        shape = mean_cov.shape

        def transform(flat):
            matrix = flat[:np.prod(shape)].reshape(shape)
            ising = flat[np.prod(shape):].reshape(2, len(SIGNS))
            return certificate(matrix, scales, ising, strengths)

        data = [np.concatenate((matrix.ravel(), rem.ravel())) for matrix, rem in zip(matrices, remainders)]
        center, error = delete_one(data, transform)
        _, mark_square = prepare_ising(heldout, choices, strengths)
        stages = [stage_path(heldout, choices, g, mark_square) for g in strengths]
        row = {"fraction_of_training_all_plus_pole": fraction, "g1": strengths[0], "g2": g2,
               "K_lower_over_V_squared": synopsis(center[0], error[0]),
               "K_upper_over_V_squared": synopsis(center[1], error[1]),
               "Delta_g1": synopsis(center[2], error[2]), "Delta_g2": synopsis(center[3], error[3]),
               "Z_Gaussian": [gaussian_mgf(test_eigen, g)[0].tolist() for g in strengths],
               "path_diagnostics": {"g1": stages[0], "g2": stages[1]},
               "minimum_cumulative_ESS_fraction": min(np.min(item["cumulative_ESS_fraction"])
                                                       for stage in stages for item in stage)}
        if orbit is not None:
            linear = .5*np.array(strengths)[:, None]*test_eigen.sum(axis=1)[None, :]
            row["Z_Ising_orbit_conditional"] = (1 + linear + np.mean(remainders, axis=0)).tolist()
        rows.append(row)
    return {"lambda_total": total, "training_schedule": choices, "training_all_plus_pole": float(pole),
            "training_max_eigenvalue_by_sign": train_eigen.max(axis=1).tolist(),
            "validation_max_eigenvalue_by_sign": test_eigen.max(axis=1).tolist(),
            "validation": rows}


def direct_audit(holdout, covariances, orbit=None):
    if orbit is None:
        fourth = [np.prod(rep[:, :4], axis=1).mean() for rep in holdout]
    else:
        fourth = []
        for group in orbit:
            mark = group[:, :, :4]
            pairs = np.einsum("nja,njb->nab", mark, mark)
            wick_by_graph = sum(pairs[:, a, b]*pairs[:, c, d] for a, b, c, d in MATCHINGS)
            fourth.append((wick_by_graph - 2*np.prod(mark, axis=2).sum(axis=1)).mean())
    data = [np.r_[cov[:4, :4].ravel(), value] for cov, value in zip(covariances, fourth)]

    def transform(flat):
        cov = flat[:16].reshape(4, 4)
        v = np.mean(np.diag(cov))
        predicted = wick(cov)
        f = flat[16]
        return np.array([(predicted-f)/v**2, predicted/v**2, f/v**2])

    center, se = delete_one(data, transform)
    return {key: synopsis(value, error) for key, value, error in
            zip(("K_over_V_squared", "Wick_over_V_squared", "F_over_V_squared"), center, se)}


def run_side(boundary, side, condition_orbits, confirm):
    draws = [load_replica(boundary, side, i) for i in (*TRAIN, *HOLDOUT)]
    labels = draws[0][1]
    if any(row[1] != labels for row in draws):
        raise ValueError("inconsistent block-contrast labels")
    transforms = list(symmetry_transforms(boundary, labels))
    raw = [row[0] for row in draws]
    train = raw[:len(TRAIN)]
    heldout = raw[len(TRAIN):]
    second = np.mean([np.mean(rep**2, axis=0) for rep in train], axis=0)
    variance = np.mean(second[:4])
    sd_total_mean = np.sqrt(second[4])
    scale = np.array([np.sqrt(variance)]*4+[sd_total_mean]*(len(second)-4))
    train, holdout = [rep/scale for rep in train], [rep/scale for rep in heldout]
    orbit = None
    if condition_orbits:
        orbit = [load_orbit(side, i, len(scale), confirm)/scale for i in HOLDOUT]
        holdout = [group.sum(axis=1) for group in orbit]
        hold_cov = [orbit_covariance(group, transforms) for group in orbit]
    else:
        hold_cov = [covariance(rep, transforms) for rep in holdout]
    design = evaluate(train, holdout, hold_cov, transforms, labels, TOTAL, orbit)
    control = evaluate(train, holdout, hold_cov, transforms, labels, 0., orbit)
    audit = direct_audit(holdout, hold_cov, orbit)
    v_ratio = np.mean(np.diag(np.mean(hold_cov, axis=0))[:4])
    cov4 = np.mean(hold_cov, axis=0)[:4, :4]
    return {"boundary": boundary, "L": side, "beta": BETA,
            "training_window_variance": float(variance), "training_SD_total_mean": float(sd_total_mean),
            "validation_window_variance": float(v_ratio*variance),
            "validation_window_covariance_in_native_units": (cov4/v_ratio).tolist(),
            "training_replicas": list(TRAIN), "validation_replicas": list(HOLDOUT),
            "training_kept_each": len(train[0]), "validation_kept_each": len(holdout[0]),
            "spatial_covariance_symmetries": len(transforms),
            "holdout_estimator": "exact FK gauge orbit" if condition_orbits else "raw spin signs",
            "adaptive_background": design, "zero_background": control, "direct_fourpoint_audit": audit}


def self_test():
    # A single shared Ising sign gives K=2, while the corresponding Gaussian
    # reduces to a one-dimensional normal with rank-one covariance.
    repeated = np.ones((64, 4))
    eigen = gaussian_eigenvalues(np.ones((4, 4)), np.array([]))
    at_zero, remainder_zero = gaussian_mgf(eigen, 0.)
    np.testing.assert_allclose(at_zero, 1, atol=0)
    np.testing.assert_allclose(remainder_zero, 0, atol=0)
    for pair in ((.0001, .0002), (.01, .02)):
        ising, _ = prepare_ising(repeated, [], pair)
        lower, upper, *_ = certificate(np.ones((4, 4)), np.array([]), ising, pair)
        if not lower <= 2 <= upper:
            raise ValueError("rank-one exact Ising screen violated two-strength interval")
    # Dyadic mode from an axial checker configuration and a true parent sum.
    x = np.arange(4)
    block = np.broadcast_to(np.where(x[None, :, None, None] % 2 == 0, 8, -8), (1, 4, 4, 4))
    features, labels = contrast_features(block)
    np.testing.assert_allclose(features[0, 1+labels.index((4, 4))], 1, atol=0)
    np.testing.assert_allclose(features[0, 1+labels.index((2, 4))], 0, atol=0)
    group = np.zeros((2, 4, 5))
    group[0, :3] = np.array([[.1, .2, 0, .3, .4], [0, .1, .3, 0, .2], [.2, 0, .3, .4, .5]])
    group[1, 0] = (.2, .05, .15, .4, .1)
    all_flips = np.array(list(product((1, -1), repeat=4)))
    direct = (all_flips @ group).reshape(-1, 5)
    strengths = (.02, .04)
    np.testing.assert_allclose(orbit_remainders(group, [], strengths),
                               prepare_ising(direct, [], strengths)[0], atol=1e-17, rtol=0)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, nargs="+", choices=(8, 16, 32), default=[8, 16, 32])
    parser.add_argument("--boundary", nargs="+", choices=("free", "periodic"), default=["periodic", "free"])
    parser.add_argument("--orbit", action="store_true", help="use the independent free-box FK gauge orbits")
    parser.add_argument("--confirm", action="store_true", help="read the independent longer orbit holdout")
    args = parser.parse_args()
    self_test()
    if args.orbit and args.boundary != ["free"]:
        parser.error("FK gauge-orbit holdout is available only for --boundary free")
    if args.confirm and not args.orbit:
        parser.error("--confirm requires --orbit")
    identifier = "-orbit-confirm" if args.confirm else "-orbit" if args.orbit else ""
    output = HERE.parent / "output" / f"wick-path{identifier}-result.json"
    report = json.loads(output.read_text()) if output.exists() else {
        "format": "wick-path/1", "signs": SIGNS.tolist(), "sign_parity": PARITY.tolist(),
        "strength_fractions": list(FRACTIONS),
        "error": "Whole-replica jackknife on paired held-out Ising MGFs and Gaussian covariance; trained action and strengths frozen.",
        "status": "Finite Monte Carlo plug-in evaluation; mathematical interval requires exact original covariance and partition ratios.",
        "size": []}
    for boundary in args.boundary:
        for side in sorted(set(args.side)):
            result = run_side(boundary, side, args.orbit, args.confirm)
            report["size"] = sorted([row for row in report["size"] if (row["boundary"], row["L"]) != (boundary, side)]
                                    +[result], key=lambda row: (row["boundary"], row["L"]))
            write(output, report)
            estimates = [row["K_lower_over_V_squared"] for row in result["adaptive_background"]["validation"]]
            print(f"{boundary} L{side}: lower bounds {estimates}; "
                  f"direct audit {result['direct_fourpoint_audit']['K_over_V_squared']}", flush=True)


if __name__ == "__main__":
    main()
