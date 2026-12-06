# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Root-only ferromagnetic common-sign hub and its disjoint free-octant lower model."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import product
import json
from math import fsum, sqrt
from pathlib import Path
import runpy
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "common-hub"
BINARY = RAW / "common-hub-small"
RESULT = HERE.parent / "output" / "common-hub-result.json"
FORMAT = "common-hub/1"
BETA = .221654626
CORNERS = (0, 3, 5, 6)
BOUNDARY = ("periodic", "free")
S = np.array((0., .25, .5, 1., 2.))
MATCHINGS = ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))
REPLICAS = 8
KEPT = 16384
BURN = 1024
SHAPES = {"cov": (5, 5), "weight": (len(S), 2), "two": (len(S), 4, 4), "four": (len(S),),
          "mean_plus": (len(S), 4)}
DATA_KEYS = ("actual_Z", "actual_E_w_squared", "actual_overlap_ESS_fraction",
             "full_K_star", "Gaussian_K_star", "paired_full_minus_Gaussian", "paired_full_minus_original",
             "full_F_star", "full_Wick_star", "full_star_average_mixed_two_point",
             "full_star_mean_plus_first", "full_star_mean_plus_fourth",
             "root_overlap_increment", "remaining_overlap_K",
             "complementary_two_star_native_lower")


def wick(cov):
    return fsum(cov[a, b]*cov[c, d] for a, b, c, d in MATCHINGS)


def raw_native(boundary, side, index, *, orbit=False, confirmation=False):
    if boundary == "periodic":
        directory = HERE.parent / "output" / "raw" / "ensemble" / "native" / f"L{side}"
        path = directory / f"replica-{index:02d}.npz"
    elif orbit:
        kind = "free-orbit-confirm" if confirmation else "free-orbit"
        path = HERE.parent / "output" / "raw" / "wick-path" / kind / f"L{side}" / f"wick-path-orbit-{index:02d}.npz"
    else:
        path = HERE.parent / "output" / "raw" / "wick-path" / "free" / f"L{side}" / f"wick-path-replica-{index:02d}.npz"
    with np.load(path, allow_pickle=False) as src:
        meta = json.loads(src["metadata"].item())
        if orbit:
            data = np.ascontiguousarray(src["orbit"][:, :, :5])
        else:
            total = src["block"].sum(axis=(1, 2, 3), dtype=np.int64)/side**3
            data = np.column_stack((src["mark"], total))[:, None, :]
    if (meta["L"] != side or meta["J"] != BETA or meta["replica"] != index
            or meta["mark_corners"] != list(CORNERS) or meta["kept"] != len(data)
            or meta["split"] != ("train" if index < 4 else "validation")):
        raise RuntimeError(f"invalid native raw carrier {path}")
    return data, path


def training(side, boundary):
    stats = [np.mean(raw_native(boundary, side, i)[0][:, 0, :]**2, axis=0) for i in range(4)]
    mean = np.mean(stats, axis=0)
    return {"V0_training": float(np.mean(mean[:4])), "sd_original_total_mean_training": float(np.sqrt(mean[4])),
            "training_indices": list(range(4)), "training_kept_each": 4096}


def native_moments(group, transforms, pool):
    active = np.any(group != 0, axis=2)
    counts = active.sum(axis=1)
    work = np.take_along_axis(group, np.argsort(~active, axis=1)[..., None], axis=1)
    result = {key: np.zeros(shape) for key, shape in SHAPES.items()}
    flat = group.reshape(-1, 5)
    result["cov"] = pool(flat.T @ flat / len(group), transforms)
    for k in np.unique(counts):
        rows = work[counts == k, :k]
        flips = np.array([(1, *sgn) for sgn in product((1, -1), repeat=k-1)]) if k else np.zeros((1, 0))
        count = len(flips)
        chunk = max(1, 8192//count)
        for start in range(0, len(rows), chunk):
            sample = (flips @ rows[start:start+chunk]).reshape(-1, 5)
            x, y = sample[:, :4], sample[:, 4]
            argument = y[:, None]*S[None, :]
            weight = np.cosh(argument)
            denominator = count*len(group)
            result["weight"][:, 0] += weight.sum(axis=0)/denominator
            result["weight"][:, 1] += (weight**2).sum(axis=0)/denominator
            result["two"] += np.einsum("ns,ni,nj->sij", weight, x, x)/denominator
            result["four"] += (np.prod(x, axis=1) @ weight)/denominator
            result["mean_plus"] += (np.sinh(argument).T @ x)/denominator
    for i in range(len(S)):
        result["two"][i] = pool(np.pad(result["two"][i], [(0, 1), (0, 1)]), transforms)[:4, :4]
        result["mean_plus"][i] = np.mean([result["mean_plus"][i][order[:4]] for order, _ in transforms], axis=0)
    return result


def octant_replica(side, fields, index):
    n = side//2
    path = RAW / f"common-hub-L{side}-octant-replica-{index:02d}.json"
    seed = int.from_bytes(sha256(f"common-hub-octant:{side}:{index}".encode()).digest()[:8], "big")
    metadata = {"boundary": "free", "side": n, "beta": BETA, "fields": fields, "seed": seed,
                "kept": KEPT, "burn": BURN, "window_center": n//2, "window_support_half_width": n/3}
    if path.exists():
        old = json.loads(path.read_text())
        if old["metadata"] != metadata:
            raise RuntimeError(f"existing small-box panel has different source settings in {path}")
        return np.array(old["bins"])
    proc = subprocess.run([str(BINARY), str(n), str(BETA), str(seed), str(BURN), str(KEPT),
                           *(str(field) for field in fields)], capture_output=True, text=True)
    if proc.returncode:
        raise RuntimeError(proc.stderr)
    bins = np.array([[float(x) for x in line.split()] for line in proc.stdout.splitlines()])
    if bins.shape != (16, 3+2*len(fields)) or not np.isfinite(bins).all():
        raise RuntimeError("invalid small-box conditional FK response")
    temporary = path.with_suffix(".pending")
    temporary.write_text(json.dumps({"metadata": metadata, "bins": bins.tolist()}, indent=2)+"\n")
    temporary.replace(path)
    return bins


def self_test():
    fields = np.array([0., .01, .03])
    output = subprocess.run([str(BINARY), "4", "0", "981327", "0", "16", *(str(h) for h in fields)],
                            capture_output=True, text=True, check=True).stdout
    actual = np.array([[float(x) for x in line.split()] for line in output.splitlines()])
    z = np.cosh(fields)**64
    expected = np.column_stack((z, z*np.tanh(fields))).reshape(-1)
    np.testing.assert_allclose(actual[:, :2], np.broadcast_to([1, 64], (16, 2)), atol=2e-14, rtol=0)
    np.testing.assert_allclose(actual[:, 3:], np.broadcast_to(expected, (16, len(expected))), atol=2e-14, rtol=0)


def average(replicas):
    return {key: np.mean([row[key] for row in replicas], axis=0) for key in SHAPES}


def omitted(replicas):
    return [replicas[:i]+replicas[i+1:] for i in range(len(replicas))]


def jackknife(rows):
    values = np.stack(rows)
    return np.sqrt((len(values)-1)*np.mean((values-values.mean(axis=0))**2, axis=0))


def estimate(value, error):
    return {"value": float(value), "replica_se": float(error)}


def full_result(native, norm):
    z, w2 = native["weight"].T
    normalized_v = np.trace(native["cov"][:4, :4])/4
    V0 = normalized_v*norm["V0_training"]
    ciy = native["cov"][:4, 4]/sqrt(normalized_v)
    c = native["two"]/(z[:, None, None]*normalized_v)
    wick_full = np.array([wick(row) for row in c])
    full_f = native["four"]/(z*normalized_v**2)
    full = wick_full-full_f
    gaussian = 2*S**4*np.prod(ciy)
    means = native["mean_plus"]/(z[:, None]*sqrt(normalized_v))
    average_pair = c[:, np.triu_indices(4, 1)[0], np.triu_indices(4, 1)[1]].mean(axis=1)
    root_increment = 2*np.prod(means, axis=1)
    delta = c-c[0]
    return_lower = delta[:,0,1]*delta[:,2,3]+delta[:,0,2]*delta[:,1,3]-full
    table = np.column_stack((z, w2, z*z/w2, full, gaussian, full-gaussian, full-full[0],
                             full_f, wick_full, average_pair, means[:, 0], means[:, 3],
                             root_increment, full-root_increment, return_lower))
    return V0, ciy, table, c


def tree_result(octant, native, side, boundary, norm):
    V0, ciy, full, _ = full_result(native, norm)
    nfields = len(S)-1
    offset = 3 + 2*BOUNDARY.index(boundary)*nfields
    tree_weight, weighted_mean = octant[offset:offset+2*nfields].reshape(nfields, 2).T
    mean = weighted_mean/(tree_weight*sqrt(V0))
    K = 2*mean**4
    C = mean**2
    gaussian = full[1:, DATA_KEYS.index("Gaussian_K_star")]
    actual = full[1:, DATA_KEYS.index("full_K_star")]
    susceptibility = octant[0]/(side**3*norm["sd_original_total_mean_training"]*sqrt(V0))
    return np.column_stack((tree_weight, tree_weight**8, mean, C, K, K/gaussian, K/actual, K-gaussian, actual-K,
                            np.full(nfields,susceptibility), np.full(nfields,susceptibility/ciy.mean())))


def summarize(side, boundary, native, octant_rows, norm, helpers):
    full = average(native)
    V0, covariance, table, pair_matrices = full_result(full, norm)
    drop = [full_result(average(left), norm) for left in omitted(native)]
    v_se = jackknife([r[0] for r in drop])
    cov_se = jackknife([r[1] for r in drop])
    table_se = jackknife([r[2] for r in drop])
    comparisons = ((.25, .5), (.25, 1.), (.5, 1.), (.5, 2.), (1., 2.))

    def contact_intervals(data):
        z = data[:, DATA_KEYS.index("actual_Z")]
        moment = z**4*data[:, DATA_KEYS.index("remaining_overlap_K")]
        rows = []
        for s1, s2 in comparisons:
            i, j = list(S).index(s1), list(S).index(s2)
            ratio = (s1/s2)**2
            rows.append(((moment[i]-ratio*moment[j])/(1-ratio), moment[i], moment[j]))
        return np.array(rows)

    contact = contact_intervals(table)
    contact_se = jackknife([contact_intervals(row[2]) for row in drop])
    returned = [{"s1": pair[0], "s2": pair[1],
                 **{key: estimate(contact[i,j], contact_se[i,j])
                    for j, key in enumerate(("native_lower", "first_B", "second_B"))}}
                for i, pair in enumerate(comparisons)]
    octant = np.mean(octant_rows, axis=0)
    trees = tree_result(octant, full, side, boundary, norm)
    from_native = jackknife([tree_result(octant, average(left), side, boundary, norm)
                             for left in omitted(native)])
    from_octant = jackknife([tree_result(np.mean(left, axis=0), full, side, boundary, norm)
                             for left in omitted(octant_rows)])
    tree_se = np.hypot(from_native, from_octant)
    tree_keys = ("octant_Z", "whole_tree_Z", "terminal_m_in_original_window_units", "tree_mixed_two_point",
                 "K_tree", "K_tree_over_Gaussian", "K_tree_over_full", "tree_minus_Gaussian",
                 "full_minus_tree", "cut_initial_CiY_lower", "cut_initial_CiY_over_mean_native_CiY")
    results = []
    for i, s in enumerate(S):
        row = {"s": float(s), **{key: estimate(table[i,j], table_se[i,j])
                                for j, key in enumerate(DATA_KEYS)},
               "star_window_covariance": pair_matrices[i].tolist()}
        if i:
            row["tree"] = {k: estimate(trees[i-1,j], tree_se[i-1,j]) for j,k in enumerate(tree_keys)}
        results.append(row)
    return {"original_window_V0": estimate(V0, v_se),
            "original_K_audit": results[0]["full_K_star"],
            "CiY_in_reported_original_window_units": [estimate(c,e) for c,e in zip(covariance,cov_se)],
            "original_variance_Y_in_training_total_units": estimate(full["cov"][4,4],
                                                                     jackknife([average(v)["cov"][4,4] for v in omitted(native)])),
            "cut_original_cross_octant_two_point": 0.,
            "octant_M_S_2pt": estimate(octant[0], jackknife([np.mean(v,axis=0)[0] for v in omitted(octant_rows)])),
            "octant_M_variance": estimate(octant[2], jackknife([np.mean(v,axis=0)[2] for v in omitted(octant_rows)])),
            "strength": results, "physical_contact_return": returned}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", nargs="+", type=int, choices=(8,16,32), default=[8,16,32])
    args = parser.parse_args()
    helpers = runpy.run_path(str(HERE/"wick-path-run.py"))
    RAW.mkdir(parents=True, exist_ok=True)
    source = HERE/"common-hub-small.cpp"
    if not BINARY.exists() or BINARY.stat().st_mtime < source.stat().st_mtime:
        subprocess.run(["c++","-O3","-DNDEBUG","-std=c++20","-Wall","-Wextra","-Wpedantic",
                        str(source),"-o",str(BINARY)], check=True)
    self_test()
    report = {"format": FORMAT, "scope": "one ferromagnetic common sign added only at the root",
              "physical_source": "cosh(sY); conditional on plus hub spin the field has uniform positive sign",
              "Gaussian_K": "2*s^4*product(Cov(X_i,Y)), X_i in original window units",
              "tree": "delete all edges between the eight top octants. Tree K=2*m^4, m equals the marked free octant plus-field mean",
              "standard_errors": "replica delete-one, paired across star and Gaussian; independent native and octant uncertainties combined",
              "size": json.loads(RESULT.read_text())["size"] if RESULT.exists() else []}
    with ThreadPoolExecutor(2) as pool:
        for side in sorted(set(args.side)):
            norms = {boundary: training(side,boundary) for boundary in BOUNDARY}
            fields = [float(s)/(side**3*norms[boundary]["sd_original_total_mean_training"])
                      for boundary in BOUNDARY for s in S[1:]]
            jobs = [pool.submit(octant_replica,side,fields,i) for i in range(REPLICAS)]
            rows = [job.result().mean(axis=0) for job in jobs]
            for boundary in BOUNDARY:
                norm = norms[boundary]
                scale = np.array([sqrt(norm["V0_training"])]*4+[norm["sd_original_total_mean_training"]])
                transforms = list(helpers["symmetry_transforms"](boundary, []))
                panel, sources, lengths = [], [], []
                for i in range(4,8):
                    group,path = raw_native(boundary,side,i,orbit=boundary=="free",
                                            confirmation=boundary=="free" and side in (8,16))
                    panel.append(native_moments(group/scale,transforms,helpers["pool_moment"]))
                    sources.append(str(path.relative_to(HERE.parent / "output")))
                    lengths.append(len(group))
                data = {"L": side, "boundary": boundary, **norm, "independent_native_files": sources,
                        "independent_native_kept_each": lengths, "small_octant_side": side//2,
                        "small_octant_replicas": REPLICAS, "small_octant_kept_each": KEPT,
                        "octant_physical_positive_fields": fields[BOUNDARY.index(boundary)*4:(BOUNDARY.index(boundary)+1)*4],
                        **summarize(side,boundary,panel,rows,norm,helpers)}
                report["size"] = sorted([r for r in report["size"] if (r["L"],r["boundary"]) != (side,boundary)]
                                        +[data], key=lambda r:(r["L"],r["boundary"]))
                helpers["write"](RESULT,report)
                for row in data["strength"][1:]:
                    print(f"{boundary} L{side} s={row['s']:g} K={row['full_K_star']['value']:.6g} "
                          f"Gaussian={row['Gaussian_K_star']['value']:.6g} "
                          f"tree={row['tree']['K_tree']['value']:.6g} "
                          f"paired difference={row['paired_full_minus_Gaussian']}",flush=True)


if __name__ == "__main__":
    main()
