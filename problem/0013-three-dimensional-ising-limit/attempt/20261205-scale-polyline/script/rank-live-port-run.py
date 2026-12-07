# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Measure two consecutive rank selections on the original four Ising windows."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "rank-live-port"
FORMAT = "rank-live-port/1"
BETA = 0.221654626
ARMS = ("live", "unmarked")
SEED_ORDER = ("native_0", "native_1", "native_2", "native_3", "threshold", "production", "selection")
NATIVE_FIELDS = (
    "live_rank", "near_rank", "unmarked_rank", "live_ports", "near_ports", "open_ports",
    "different_live_and_near_ports", "live_near_rank_disagreement", "live_unmarked_rank_disagreement",
    "live_near_bit_disagreement", "live_unmarked_bit_disagreement",
    *(f"window_{w}_live_ports" for w in range(1, 5)),
)
PAIR_FIELDS = ("p", "source_mass", "matched_mass", "x", "split")
ARM_FIELDS = (
    "start_x", "middle_x", "end_x", "reversed_end_x", "actual_fair_x", "actual_fair_middle_x",
    "actual_middle_x", "actual_end_x", "changed_leaf", "fine_changed_leaf", "root_changed_leaf",
    *(f"{phase}_{name}" for phase in ("fine", "root", "alternative_root") for name in PAIR_FIELDS),
    "fine_threshold", "root_threshold", "fine_start_rank", "root_start_rank", "fine_selected_rank",
    "root_selected_rank", "changed_witness", "final_fine_bit",
)
COLUMNS = (
    "native_x", "base_proposals",
    *(f"native_{phase}_{name}" for phase in ("fine", "root") for name in NATIVE_FIELDS),
    *(f"{mode}_{name}" for mode in ARMS for name in ARM_FIELDS),
)
IDX = {name: i for i, name in enumerate(COLUMNS)}


def build():
    digest = sha256(b"".join((HERE / name).read_bytes()
                             for name in ("rank-live-port.cpp", "rank-glue.cpp"))).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(exist_ok=True, parents=True)
    binary = folder / "rank-live-port"
    if not binary.exists():
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        str(HERE / "rank-live-port.cpp"), "-o", str(pending)], check=True)
        pending.replace(binary)
    subprocess.run([binary, "--self-test"], check=True)
    return digest, binary


def chain(binary, boundary, side, split, index, burn, kept, directions):
    key = f"{FORMAT}:{boundary}:{side}:{split}:{index}"
    seeds = [int.from_bytes(sha256(f"{key}:{role}".encode()).digest()[:8], "big")
             for role in range(len(SEED_ORDER))]
    signs = "".join("p" if h == 1 else "m" for h in directions)
    path = binary.parent / f"L{side}-{boundary}-{split}-{index:02d}-b{burn}-n{kept}-h{signs}.bin"
    if not path.exists():
        pending = path.with_suffix(".pending")
        subprocess.run([str(x) for x in (binary, side, boundary, burn, kept, pending, *directions, *seeds)],
                       check=True)
        pending.replace(path)
    data = np.fromfile(path, dtype="=f8").reshape(kept, len(COLUMNS))
    if not np.isfinite(data).all():
        raise ValueError(f"nonfinite path data in {path}")
    for mode, direction in zip(ARMS, (directions[:2], directions[2:])):
        def col(name):
            return data[:, IDX[f"{mode}_{name}"]]

        for j, (phase, before, after) in enumerate((("fine", "start_x", "middle_x"), ("root", "middle_x", "end_x"))):
            mass_difference = col(f"{phase}_source_mass")-col(f"{phase}_matched_mass")
            if not np.allclose(col(after)-col(before), direction[j]*mass_difference/2, atol=1e-13, rtol=0):
                raise ValueError(f"broken stage-{j+1} inherited witness in {path}")
        if np.any(col("start_x") < 0) or np.any(col("changed_witness") > col("changed_leaf")):
            raise ValueError(f"invalid selected state in {path}")
    print(f"L{side} {boundary} {split} chain {index:02d} complete", flush=True)
    return data, {"path": str(path.relative_to(OUTPUT)), "seeds": seeds}


def independent_audit(boundary, side):
    folder = OUTPUT / "raw" / "overlap-domain" / boundary / f"L{side}"
    paths = sorted(folder.glob("replica-*.npz"))
    if len(paths) < 8:
        raise ValueError("independent native normalization audit is incomplete")
    means = []
    for path in paths:
        with np.load(path, allow_pickle=False) as archive:
            metadata = json.loads(archive["metadata"].item())
            if (metadata["beta"], metadata["L"], metadata["boundary"]) != (BETA, side, boundary):
                raise ValueError(f"native audit parameter mismatch in {path}")
            means.append(archive["sample"][:, :8].mean(axis=0))
    return np.stack(means), [str(path.relative_to(OUTPUT)) for path in paths]


def metric_groups(values, audit, boundary):
    native_v = audit[7]
    normalizer = 4/native_v**2
    correlations = audit[:6]
    pair_products = 3*correlations.mean()**2 if boundary == "torus" else correlations[:3] @ correlations[:2:-1]
    result = {"global": {
        "native_V": native_v,
        "native_K_over_V_squared": values[IDX["native_x"]]*normalizer,
        "original_spin_audit_K_over_V_squared": (pair_products-audit[6])/native_v**2,
        "base_proposals_for_two_arms": values[IDX["base_proposals"]],
    }}
    geometry = {}
    for phase in ("fine", "root"):
        prefix = f"native_{phase}_"
        fields = {name: values[IDX[prefix+name]] for name in NATIVE_FIELDS}
        fields["live_near_port_disagreement_fraction"] = fields["different_live_and_near_ports"]/fields["open_ports"]
        fields["live_port_fraction"] = fields["live_ports"]/fields["open_ports"]
        geometry.update({f"{phase}_{key}": value for key, value in fields.items()})
    result["same_bond_geometry"] = geometry
    for mode in ARMS:
        def col(name):
            return values[IDX[f"{mode}_{name}"]]

        start, middle, end, actual = (col(k) for k in ("start_x", "middle_x", "end_x", "actual_end_x"))
        arm = {
            "start_K_over_V_squared": start*normalizer,
            "middle_K_over_V_squared": middle*normalizer,
            "end_K_over_V_squared": end*normalizer,
            "end_minus_start_K_over_V_squared": (end-start)*normalizer,
            "end_minus_start_relative_to_start": (end-start)/start,
            "start_over_native": start/values[IDX["native_x"]],
            "end_over_native": end/values[IDX["native_x"]],
            "end_minus_reversed_both_K_over_V_squared": (end-col("reversed_end_x"))*normalizer,
            "actual_end_K_over_V_squared": actual*normalizer,
            "actual_end_minus_start_K_over_V_squared": (actual-start)*normalizer,
            "actual_end_minus_fair_K_over_V_squared": (actual-col("actual_fair_x"))*normalizer,
            "actual_end_minus_fair_relative_to_start": (actual-col("actual_fair_x"))/start,
            "actual_fair_K_over_V_squared": col("actual_fair_x")*normalizer,
            "actual_end_changes_leaf": col("changed_leaf"),
            "actual_end_changes_witness": col("changed_witness"),
        }
        for phase, x, new, actual_delta, old_rank in (
            ("fine", start, middle, col("actual_middle_x")-col("actual_fair_middle_x"), "fine_start_rank"),
            ("root", middle, end, actual-col("actual_middle_x"), "root_start_rank"),
        ):
            source = col(f"{phase}_source_mass")/x
            matched = col(f"{phase}_matched_mass")/x
            arm.update({f"{phase}_{key}": value for key, value in {
                "source_s": source,
                "witness_matched_p": matched,
                "source_minus_matched_p": source-matched,
                "unweighted_p": col(f"{phase}_p"),
                "pair_disagreement": col(f"{phase}_split"),
                "actual_changed_leaf": col(f"{phase}_changed_leaf"),
                "actual_gain_K_over_V_squared": actual_delta*normalizer,
                "gain_K_over_V_squared": (new-x)*normalizer,
                "gain_over_input": (new-x)/x,
                "threshold": col(f"{phase}_threshold"),
                "mean_base_report_rank": col(old_rank),
                "mean_selected_report_rank": col(f"{phase}_selected_rank"),
            }.items()})
        result[mode] = arm
    comparison_keys = (
        "start_K_over_V_squared", "end_K_over_V_squared", "end_minus_start_K_over_V_squared",
        "end_minus_start_relative_to_start", "actual_end_minus_fair_K_over_V_squared",
        "fine_source_minus_matched_p", "root_source_minus_matched_p",
    )
    result["live_minus_unmarked"] = {key: result["live"][key]-result["unmarked"][key] for key in comparison_keys}
    return result


def estimates(means, audit, boundary):
    average, native = means.mean(axis=0), audit.mean(axis=0)
    point = metric_groups(average, native, boundary)
    errors = {group: np.zeros(len(entries)) for group, entries in point.items()}
    for samples, is_measurement in ((means, True), (audit, False)):
        n = len(samples)
        deletions = (samples.sum(axis=0)-samples)/(n-1)
        results = [metric_groups(row, native, boundary) if is_measurement else metric_groups(average, row, boundary)
                   for row in deletions]
        for group, values in errors.items():
            deleted = np.asarray([tuple(result[group].values()) for result in results])
            values[:] += (n-1)*deleted.var(axis=0)
    return {
        group: {key: {"value": float(value), "chain_se": float(error)}
                for (key, value), error in zip(point[group].items(), np.sqrt(errors[group]))}
        for group in point
    }


def orientation(training):
    average = training.mean(axis=0)
    directions = []
    evidence = {}
    for mode in ARMS:
        def gap(values, phase):
            return (values[IDX[f"{mode}_{phase}_source_mass"]]-values[IDX[f"{mode}_{phase}_matched_mass"]]
                    )/values[IDX[f"{mode}_{phase}_x"]]

        fine = gap(average, "fine")
        fine_sign = 1 if fine >= 0 else -1
        matching_root = "root" if fine_sign == 1 else "alternative_root"
        root = gap(average, matching_root)
        root_sign = 1 if root >= 0 else -1
        directions.extend((fine_sign, root_sign))
        evidence[mode] = {"signs": [fine_sign, root_sign], "s_minus_matched_p": [float(fine), float(root)]}
    return directions, evidence


def effective_witness_counts(samples):
    data = np.concatenate(samples)
    readouts = ("native_x", *(f"{mode}_{phase}_x" for mode in ARMS for phase in ("start", "end", "actual_end")))
    result = {}
    for key in readouts:
        x = data[:, IDX[key]]
        result[key] = {"positive": int(np.count_nonzero(x)),
                       "weight_effective_size_before_chain_correction": float(x.sum()**2/(x @ x))}
    return result


def run(options, digest, binary):
    def split(pool, name, kept, replicas, directions):
        work = (pool.submit(chain, binary, options.boundary, options.side, name, i, options.burn, kept, directions)
                for i in range(replicas))
        return [item.result() for item in list(work)]

    audit, audit_paths = independent_audit(options.boundary, options.side)
    with ThreadPoolExecutor(max_workers=options.workers) as pool:
        pilot = split(pool, "pilot", options.pilot_kept, options.pilot_chains, [1]*4)
        directions, evidence = orientation(np.stack([data.mean(axis=0) for data, _ in pilot]))
        print(f"frozen pilot directions: {json.dumps(evidence)}", flush=True)
        heldout = split(pool, "heldout", options.kept, options.chains, directions)
    raw, source = zip(*heldout)
    means = np.stack([data.mean(axis=0) for data in raw])
    estimated = estimates(means, audit, options.boundary)
    show = ("fine_source_minus_matched_p", "root_source_minus_matched_p", "end_minus_start_K_over_V_squared",
            "actual_end_minus_fair_K_over_V_squared")
    return {
        "format": FORMAT, "source_digest": digest, "L": options.side, "boundary": options.boundary, "beta": BETA,
        "parent_widths": [options.side//2, options.side],
        "layout": {"dtype": "native-endian IEEE 754 binary64", "columns": COLUMNS, "seed_order": SEED_ORDER},
        "report": "At each join and color record the original windows reachable inside each child at the endpoints of every open seam coordinate. Mark a coordinate if either endpoint reaches a window. The rule acts identically in each color, preserving the source's 24-assignment symmetry. Sum the projected rank of the graphical cycle space over all colors and parents at each level by subtracting the nullity after removing marked seam coordinates. The unmarked arm projects onto all seam coordinates. The static near diagnostic marks within L/8 of any window center in both tangential axes.",
        "law": "At fixed native replica spins, draw independent compatible Edwards–Sokal bonds. Five independent native-proposal ranks give frozen median thresholds for each arm and layer, clamped below at one. Accept starting proposals with weight 2^(-I1-I2). At each level choose from two iid proposals with probability 3/4 for the pilot-favored bit when they differ. The final law on four accepted leaves has two successive conditional pair tilts and retains the fine draw used at the root. Both arms share native spin and bond streams and selection uniforms.",
        "native_comparison": "At fixed spins and frozen thresholds, adding edges can only enlarge the live mark set and the underlying cycle space, so both projected rank bits are increasing. The tilt 1+h*(I-p)/2 grows by a factor at most two on a 0-to-1 bit flip. After combining it with the initial one-bit deficit, each factor in the density relative to the compatible-bond product law remains decreasing. The increasing four-window witness is therefore bounded above by the native witness. The starting density is at least one quarter of the native bond density.",
        "matched_gap": "The witness-weighted same-proposal and swapped-proposal trigger masses, divided by the current witness mean, give s and matched p. At the root average over both fine selection coins under the reached law. The coin-integrated relative gain at each step is h*(s-p)/2.",
        "training": {"kept_per_chain": options.pilot_kept, "raw": [item for _, item in pilot], "direction": evidence},
        "heldout": {"kept_per_chain": options.kept, "burn": options.burn, "raw": source,
                    "witness_counts": effective_witness_counts(raw)},
        "uncertainty": "Delete a whole independent matched chain in both arms, then independently delete each native variance audit chain. Combine the two jackknife variances. Standard errors condition on frozen orientation pilots.",
        "native_audit_raw": audit_paths,
        "estimates": estimated,
        "per_chain": [{mode: {key: float(metric[mode][key]) for key in show} for mode in ARMS}
                      for metric in (metric_groups(row, audit.mean(axis=0), options.boundary) for row in means)],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, choices=(8, 16, 32), default=16)
    parser.add_argument("--boundary", choices=("torus", "free"), default="torus")
    parser.add_argument("--burn", type=int, default=384)
    parser.add_argument("--pilot-chains", type=int, default=4)
    parser.add_argument("--pilot-kept", type=int, default=256)
    parser.add_argument("--chains", type=int, default=10)
    parser.add_argument("--kept", type=int, default=448)
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    parser.add_argument("--output", type=Path, default=OUTPUT / "rank-live-port-result.json")
    options = parser.parse_args()
    if min(options.kept, options.pilot_kept, options.pilot_chains) < 1 or options.chains < 2 or options.burn < 0:
        parser.error("invalid chain budget")
    digest, binary = build()
    report = run(options, digest, binary)
    pending = options.output.with_suffix(".pending")
    pending.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
    pending.replace(options.output)


if __name__ == "__main__":
    main()
