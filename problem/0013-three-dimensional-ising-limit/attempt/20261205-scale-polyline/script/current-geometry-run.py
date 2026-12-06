# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Positive current-union and selected source-path readings on the original Ising graph."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import gzip
from hashlib import sha256
from itertools import permutations, product
import json
from math import exp, expm1, fsum, hypot, sqrt, tanh
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "current-geometry"
BINARY = RAW / "current-geometry-sampler"
REPORT = HERE.parent / "output" / "current-geometry-result.json"
BETA = .221654626
FORMAT = "current-geometry/1"
CORNERS = (0, 3, 5, 6)
AXES = (4, 2, 1)
DRAWS = {8: 8192, 16: 8192, 32: 4096}
COLUMNS = ("A12", "A34", "A12A34", "A12A34_squared", "valid_fraction", "weighted_meet",
           "weighted_parity_meet", "weighted_intersection", "weighted_disjoint_contact",
           "weighted_one_edge_bound", "weighted_all_edges_bound", "weighted_sampled_bridge",
           "weighted_shared_vertices", "weighted_contact_edges", "weighted_path_12", "weighted_path_34")
COL = {key: i for i, key in enumerate(COLUMNS)}
MATCH = ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2))


def write(path, data):
    pending = path.with_suffix(".pending")
    pending.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")
    pending.replace(path)


def exact_five_edge_check():
    """Enumerate spins, FK-conditioned parities, and union support on four sites."""
    edges = ((0, 1), (1, 2), (2, 3), (0, 3), (1, 3))
    masks = range(1 << len(edges))
    saved = {}
    for mask in masks:
        comp = list(range(4))
        odd = 0
        for i, (a, b) in enumerate(edges):
            if mask & (1 << i):
                odd ^= (1 << a) ^ (1 << b)
                comp = [comp[a] if c == comp[b] else c for c in comp]
        saved[mask] = odd, comp
    p = -expm1(-2*BETA)
    q = tanh(BETA)**2
    t = tanh(BETA)

    def parity_law(source):
        condition = [mask for mask in masks if saved[mask][0] == source]
        fk_mixture = {mask: 0. for mask in condition}
        for open_edges in masks:
            compatible = [mask for mask in condition if (mask & open_edges) == mask]
            if not compatible:
                continue
            n = open_edges.bit_count()
            weight = p**n*(1-p)**(len(edges)-n)*2**len(set(saved[open_edges][1]))/len(compatible)
            for mask in compatible:
                fk_mixture[mask] += weight
        sum_fk = fsum(fk_mixture.values())
        sum_current = fsum(t**mask.bit_count() for mask in condition)
        for mask in condition:
            current = t**mask.bit_count()/sum_current
            if abs(current-fk_mixture[mask]/sum_fk) > 1e-14:
                raise RuntimeError("FK-source conditioning does not recover exact current parity")
        return {mask: weight/sum_fk for mask, weight in fk_mixture.items()}

    states = tuple(product((-1, 1), repeat=4))
    w = np.array([exp(BETA*sum(s[a]*s[b] for a, b in edges)) for s in states])
    spins = np.array(states)
    c = (spins.T*w) @ spins / w.sum()
    direct = fsum(c[a, b]*c[x, y] for a, b, x, y in MATCH) - np.average(spins.prod(axis=1), weights=w)
    probability = 0.
    for m1, w1 in parity_law(0b0011).items():
        for m2, w2 in parity_law(0b1100).items():
            for sprinkle in masks:
                comp = saved[m1 | m2 | sprinkle][1]
                if comp[0] == comp[2]:
                    n = sprinkle.bit_count()
                    probability += w1*w2*q**n*(1-q)**(len(edges)-n)
    if abs(direct - 2*c[0, 1]*c[2, 3]*probability) > 1e-14:
        raise RuntimeError("exact direct and switched-current fourpoint computations disagree")


def trial(boundary, side, index, kept, quota):
    folder = RAW / boundary / f"L{side}"
    folder.mkdir(parents=True, exist_ok=True)
    destination = folder / f"current-geometry-{kept}-replica-{index:02d}.json"
    dump_name = folder / f"current-geometry-{kept}-replica-{index:02d}-paths.jsonl.gz"
    seeds = [int.from_bytes(sha256(f"{FORMAT}:{boundary}:{side}:{index}:{role}".encode()).digest()[:8], "big")
             for role in ("FK-12", "FK-34", "current")]
    metadata = {"format": FORMAT, "boundary": boundary, "L": side, "beta": BETA,
                "replica": index, "seeds": seeds, "burn": 1024, "kept": kept,
                "snapshot_quota_per_meet_state": quota, "columns": COLUMNS}
    if destination.exists():
        data = json.loads(destination.read_text())
        if data["metadata"] != json.loads(json.dumps(metadata)) or (quota and not dump_name.exists()):
            raise RuntimeError(f"inconsistent cached draw at {destination}")
        return np.array(data["bins"])
    with TemporaryDirectory(dir=folder) as temp:
        dump = Path(temp) / "paths.jsonl"
        cmd = [str(BINARY), str(side), boundary, str(BETA), *(str(seed) for seed in seeds),
               str(metadata["burn"]), str(kept)]
        if quota:
            cmd.extend((str(dump), str(quota)))
        process = subprocess.run(cmd, capture_output=True, text=True)
        if process.returncode:
            raise RuntimeError(process.stderr)
        bins = np.array([[float(x) for x in line.split()] for line in process.stdout.splitlines()])
        if bins.shape != (16, len(COLUMNS)) or not np.isfinite(bins).all() or np.any(bins < 0):
            raise RuntimeError("invalid native geometry output")
        intersection = bins[:, COL["weighted_intersection"]]
        parity = bins[:, COL["weighted_parity_meet"]]
        union = bins[:, COL["weighted_meet"]]
        realized = bins[:, COL["weighted_sampled_bridge"]]
        if np.any(intersection > parity) or np.any(parity > union) or np.any(realized > union):
            raise RuntimeError("subset relations of geometric events failed")
        if quota:
            if dump.stat().st_size == 0:
                raise RuntimeError("no valid weighted source pair was saved")
            pending = Path(temp) / dump_name.name
            with gzip.GzipFile(pending, "wb", mtime=0) as stream:
                stream.write(dump.read_bytes())
            pending.replace(dump_name)
        write(destination, {"metadata": metadata, "bins": bins.tolist()})
    return bins


def pooled_covariance(boundary, c):
    matrices = []
    for perm in permutations(range(3)):
        for flip in (CORNERS if boundary == "periodic" else (0,)):
            order = []
            for corner in CORNERS:
                mark = sum(AXES[d] for d, source in enumerate(perm) if corner & AXES[source])
                order.append(CORNERS.index(mark ^ flip))
            matrices.append(c[np.ix_(order, order)])
    return np.mean(matrices, axis=0)


def baseline(boundary, side, confirm=False):
    """Independent previous native replicas; F is carried strictly as audit."""
    matrices, fourth, paths, kept = [], [], [], []
    for i in range(4, 8):
        if boundary == "periodic":
            path = HERE.parent / "output" / "raw" / "ensemble" / "native" / f"L{side}" / f"replica-{i:02d}.npz"
            with np.load(path, allow_pickle=False) as file:
                meta = json.loads(file["metadata"].item())
                values = file["mark"]
            c = values.T @ values / len(values)
            f = np.prod(values, axis=1).mean()
        else:
            dataset = "free-orbit-confirm" if side == 8 or confirm else "free-orbit"
            path = HERE.parent / "output" / "raw" / "wick-path" / dataset / f"L{side}" / f"wick-path-orbit-{i:02d}.npz"
            with np.load(path, allow_pickle=False) as file:
                meta = json.loads(file["metadata"].item())
                group = file["orbit"][:, :, :4]
            conditional_c = np.einsum("nga,ngb->nab", group, group)
            c = conditional_c.mean(axis=0)
            special = sum(conditional_c[:, a, b]*conditional_c[:, x, y] for a, b, x, y in MATCH)
            f = (special - 2*np.prod(group, axis=2).sum(axis=1)).mean()
        if (meta["L"] != side or meta["J"] != BETA or meta["mark_corners"] != list(CORNERS)
                or meta["split"] != "validation"):
            raise ValueError(f"wrong independent baseline file {path}")
        matrices.append(pooled_covariance(boundary, c))
        fourth.append(f)
        paths.append(str(path.relative_to(HERE.parent / "output")))
        kept.append(meta["kept"])
    return np.array(matrices), np.array(fourth), paths, kept


def centered_jackknife(values):
    values = np.asarray(values)
    return np.sqrt((len(values)-1)*np.mean((values-values.mean(axis=0))**2, axis=0))


def omitted(replicas):
    return [(len(replicas)*replicas.mean(axis=0)-replica)/(len(replicas)-1) for replica in replicas]


def estimate(value, error):
    return {"value": float(value), "replica_se": float(error)}


SIGNALS = {
    "K_full_union": "weighted_meet",
    "K_parity_union_only": "weighted_parity_meet",
    "K_path_intersection": "weighted_intersection",
    "K_intersect_or_one_sprinkle_edge": "weighted_one_edge_bound",
    "K_intersect_or_any_sprinkle_edge": "weighted_all_edges_bound",
    "K_sampled_bridge_check": "weighted_sampled_bridge",
}


def summarize(geometry, native_c, native_f):
    mean = geometry.mean(axis=0)
    c = native_c.mean(axis=0)
    V = np.trace(c)/4
    v_rep = np.trace(native_c, axis1=1, axis2=2)/4
    V_error = centered_jackknife(omitted(v_rep))
    get = lambda name: mean[COL[name]]
    mean_error = centered_jackknife(omitted(geometry))
    signals = {}
    geom_only_errors = {}
    for title, key in SIGNALS.items():
        center = 2*get(key)/V**2
        geom_error = 2*mean_error[COL[key]]/V**2
        v_error = centered_jackknife([2*get(key)/v**2 for v in omitted(v_rep)])
        signals[title] = estimate(center, hypot(geom_error, v_error))
        geom_only_errors[title] = float(geom_error)

    def diagnostic(row):
        A = row[COL["A12A34"]]
        val = {name.removeprefix("weighted_"): row[COL[name]]/A for name in COLUMNS
               if name.startswith("weighted_")}
        val["mass_product_ESS_fraction"] = A**2/row[COL["A12A34_squared"]]
        val["mean_shared_nodes_given_path_intersection"] = (
            row[COL["weighted_shared_vertices"]]/row[COL["weighted_intersection"]]
            if row[COL["weighted_intersection"]] > 0 else 0.)
        val["mean_contacts_given_disjoint_path_contact"] = (
            row[COL["weighted_contact_edges"]]/row[COL["weighted_disjoint_contact"]]
            if row[COL["weighted_disjoint_contact"]] > 0 else 0.)
        val["path_intersection_fraction_of_full_signal"] = (
            row[COL["weighted_intersection"]]/row[COL["weighted_meet"]]
            if row[COL["weighted_meet"]] > 0 else 0.)
        return val

    center = diagnostic(mean)
    jack = [diagnostic(row) for row in omitted(geometry)]
    weights = {k: estimate(v, centered_jackknife([r[k] for r in jack])) for k, v in center.items()}
    a = [estimate(get(key), mean_error[COL[key]]) for key in ("A12", "A34")]
    two = [estimate(c[i, j], centered_jackknife(omitted(native_c[:, i, j]))) for i, j in ((0, 1), (2, 3))]

    def audit(cov, four):
        wick = fsum(cov[a, b]*cov[x, y] for a, b, x, y in MATCH)
        v = np.trace(cov)/4
        return (wick-four)/v**2

    direct = audit(c, native_f.mean())
    direct_se = centered_jackknife([audit(cm, fm) for cm, fm in zip(omitted(native_c), omitted(native_f))])
    diff = signals["K_full_union"]["value"]-direct
    mc_var = geom_only_errors["K_full_union"]**2
    independent_diff = [2*get("weighted_meet")/(np.trace(cm)/4)**2-audit(cm, fm)
                        for cm, fm in zip(omitted(native_c), omitted(native_f))]
    return {"native_V": estimate(V, V_error), "K_over_native_V_squared": signals,
            "geometry_only_replica_se": geom_only_errors,
            "weighted_geometry_conditioning_on_source_pair": weights, "current_source_masses": a,
            "mass_product": estimate(get("A12A34"), mean_error[COL["A12A34"]]),
            "fraction_draws_with_both_mass_positive": estimate(get("valid_fraction"), mean_error[COL["valid_fraction"]]),
            "independent_native_two_point": two,
            "independent_native_covariance": c.tolist(),
            "direct_native_fourpoint_audit_only": estimate(direct, direct_se),
            "full_union_minus_direct_audit": estimate(diff, sqrt(mc_var+centered_jackknife(independent_diff)**2))}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", nargs="+", type=int, choices=DRAWS, default=[8, 16, 32])
    parser.add_argument("--boundary", nargs="+", choices=("periodic", "free"), default=["periodic", "free"])
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    parser.add_argument("--replicas", type=int, default=8)
    parser.add_argument("--kept", type=int, help="override retained paired sweeps per chain")
    parser.add_argument("--snapshots", type=int, default=4, help="per meet state for replica zero")
    parser.add_argument("--confirm-audit", action="store_true",
                        help="retain an additional independent long free-box audit")
    args = parser.parse_args()
    if args.replicas < 3 or (args.kept and (args.kept < 16 or args.kept % 16)) or args.snapshots < 0:
        parser.error("invalid replica, kept, or snapshot count")
    exact_five_edge_check()
    RAW.mkdir(parents=True, exist_ok=True)
    source = HERE / "current-geometry-sampler.cpp"
    if not BINARY.exists() or BINARY.stat().st_mtime < source.stat().st_mtime:
        subprocess.run(["c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
                        str(source), "-o", str(BINARY)], check=True)
    subprocess.run([str(BINARY), "--self-test"], check=True)

    report = {"format": FORMAT, "beta": BETA, "sprinkle_probability": tanh(BETA)**2,
              "window_corners": list(CORNERS), "pairing": [[1, 2], [3, 4]],
              "geometry": "site ID (x*L+y)*L+z, edges in site order x/y/z positive step, "
                          "periodic wrap only for periodic; windows at L/4+(L/2)*corner",
              "snapshot_selection": "first valid quota separately with and without union connection, replica zero",
              "errors": "whole-chain delete-one; independent original V uncertainty added in quadrature",
              "direct_audit": "separate native replicas, never used in the current estimator",
              "size": json.loads(REPORT.read_text())["size"] if REPORT.exists() else []}
    with ThreadPoolExecutor(args.workers) as pool:
        for side in sorted(set(args.side)):
            for boundary in args.boundary:
                kept = args.kept or DRAWS[side]
                jobs = [pool.submit(trial, boundary, side, i, kept, args.snapshots if i == 0 else 0)
                        for i in range(args.replicas)]
                replicas = np.stack([job.result().mean(axis=0) for job in jobs])
                c, f, paths, sizes = baseline(boundary, side)
                result = summarize(replicas, c, f)
                row = {"L": side, "boundary": boundary, "paired_chains": args.replicas,
                       "paired_sweeps_each": kept, "independent_baseline_source": paths,
                       "independent_baseline_kept_each": sizes, **result}
                if args.confirm_audit and boundary == "free" and side != 8:
                    cc, ff, confirm_paths, confirm_sizes = baseline(boundary, side, confirm=True)
                    confirm = summarize(replicas, cc, ff)
                    row["additional_independent_long_audit"] = {
                        name: confirm[name] for name in ("native_V", "independent_native_two_point",
                                                        "direct_native_fourpoint_audit_only",
                                                        "full_union_minus_direct_audit")}
                    row["additional_independent_long_audit"].update(
                        source=confirm_paths, kept_each=confirm_sizes,
                        full_union_over_audit_V_squared=confirm["K_over_native_V_squared"]["K_full_union"])
                report["size"] = sorted([r for r in report["size"] if (r["L"], r["boundary"]) != (side, boundary)]
                                        + [row], key=lambda r: (r["L"], r["boundary"]))
                write(REPORT, report)
                signal = result["K_over_native_V_squared"]
                print(f"{boundary} L{side} union {signal['K_full_union']} "
                      f"intersection/all contacts {signal['K_intersect_or_any_sprinkle_edge']} "
                      f"audit {result['direct_native_fourpoint_audit_only']}", flush=True)


if __name__ == "__main__":
    main()
