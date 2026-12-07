# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Magnetic rank reports with matched amplitude and an independent classifier pilot."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-magnetic-probe"
FORMAT = "rank-magnetic-probe/1"
OUT = HERE.parent / "output" / "rank-magnetic-probe-result.json"
BINS = np.arange(8)
REPORT_NAMES = ("full", "marked_children", "opposite_children")
N_FIELDS = 35


def source_with_root_ranks(source):
    source = source.rsplit("\nint main(", 1)[0]
    edits = (
        ("    int rank = 0;\n    std::array<int, max_depth",
         "    int rank = 0;\n    std::array<int, 3> probe_root_ranks{};\n    std::array<int, max_depth"),
        ("        int separate_ranks = 0;\n        for (const int child : node.children)",
         "        int separate_ranks = 0;\n        unsigned slot = 0;\n        for (const int child : node.children)"),
        ("            separate_ranks += picked.rank;",
         "            separate_ranks += picked.rank;\n"
         "            if (node.layer == depth) proposal.probe_root_ranks[std::popcount(slot)%2] += picked.rank;\n"
         "            ++slot;"),
        ("        for (const auto& component : node.components) separate_ranks += draw_interface(component, rng, proposal.edges);",
         "        const int before_seam = separate_ranks;\n"
         "        for (const auto& component : node.components) separate_ranks += draw_interface(component, rng, proposal.edges);\n"
         "        if (node.layer == depth) proposal.probe_root_ranks[2] = separate_ranks - before_seam;"),
    )
    for original, replacement in edits:
        if source.count(original) != 1:
            raise ValueError("rank tree no longer has the expected root accounting")
        source = source.replace(original, replacement)
    return source


def build():
    own = HERE / "rank-magnetic-probe.cpp"
    tree = HERE / "rank-direction.cpp"
    glue = HERE / "rank-glue.cpp"
    tree_source = source_with_root_ranks(tree.read_text())
    digest = sha256(own.read_bytes() + tree_source.encode() + glue.read_bytes()).hexdigest()[:16]
    build_dir = RAW / digest
    build_dir.mkdir(parents=True, exist_ok=True)
    binary = build_dir / "rank-magnetic-probe"
    if not binary.exists():
        (build_dir / "rank-magnetic-probe-tree.inc").write_text(tree_source)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(build_dir),
                        str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def validate(row, steps):
    if row.shape != (steps, N_FIELDS) or not np.isfinite(row).all() or np.any(row < 0):
        raise ValueError("invalid proposal record")
    np.testing.assert_allclose(row[:, 11:19].sum(axis=1), 1, rtol=0, atol=1e-12)
    np.testing.assert_allclose(row[:, 19:27].sum(axis=1), row[:, 0], rtol=0, atol=1e-12)
    np.testing.assert_allclose(row[:, 27:35].sum(axis=1), row[:, 0], rtol=0, atol=1e-12)


def run_chain(binary, digest, L, phase, index, steps, burn, proposals):
    keys = [f"{FORMAT}:L{L}:{phase}:{index}:{role}" for role in range(6)]
    seeds = [int.from_bytes(sha256(key.encode()).digest()[:8], "big") for key in keys]
    path = RAW / f"L{L}-{phase}-{index:02}-{steps}-{burn}-{proposals}-{digest}.npz"
    if path.exists():
        with np.load(path, allow_pickle=False) as archive:
            row = archive["row"]
            metadata = json.loads(archive["metadata"].item())
    else:
        pending = path.with_suffix(".bin")
        started = perf_counter()
        subprocess.run(tuple(map(str, (binary, L, *seeds, burn, steps, proposals, pending))), check=True)
        row = np.fromfile(pending, dtype="=f8").reshape(steps, N_FIELDS)
        validate(row, steps)
        metadata = {"file": path.name, "seeds": seeds, "steps": steps, "burn": burn,
                    "proposals_per_amplitude": proposals, "wall_seconds": perf_counter()-started}
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, row=row, metadata=json.dumps(metadata))
        save.replace(path)
        pending.unlink()
        print(f"{path.name} {metadata['wall_seconds']:.2f}s", flush=True)
    validate(row, steps)
    return row, metadata


def estimate(rows, classifiers, native_v):
    moments = rows.mean(axis=0)
    x = moments[0]
    values = {
        "magnetic_mass": x,
        "magnetic_mass_identity_windows": moments[3],
        "four_window_K_over_native_variance_squared": 4*x/native_v**2,
        "orbit_positive_fraction": moments[2],
        "identity_positive_fraction": moments[5],
        "orbit_source_ess_fraction": x**2/moments[1] if moments[1] > 0 else 0,
        "identity_source_ess_fraction": moments[3]**2/moments[4] if moments[4] > 0 else 0,
        "mean_unmarked_duplicate_rank": moments[10],
    }
    if x <= 0:
        return values
    source = moments[19:27]/x
    vacuum = moments[27:35]/x
    original_vacuum = moments[11:19]
    for name, mask in classifiers.items():
        a, b, unconditional = source[mask].sum(), vacuum[mask].sum(), original_vacuum[mask].sum()
        values.update({
            f"{name}_source_probability": a,
            f"{name}_vacuum_probability_at_matched_amplitude": b,
            f"{name}_vacuum_probability_without_amplitude_bias": unconditional,
            f"{name}_source_minus_matched_vacuum": a-b,
            f"{name}_source_minus_unmatched_vacuum": a-unconditional,
            f"{name}_up_linear_relative_gain": (a-b)/2,
            f"{name}_up_linear_absolute_gain_in_K_units": 2*x*(a-b)/native_v**2,
            f"{name}_estimated_binary_signed_gain_bound": (a-b)**2/((1+b)*(2-b)),
        })
    gap = source-vacuum
    values["joint_minus_pilot_oriented_full_gap"] = float(gap[classifiers["joint_pilot_classifier"]].sum()
                                                         - gap[classifiers["full_pilot_orientation"]].sum())
    values["marked_minus_opposite_gap"] = float(gap[classifiers["marked_children"]].sum()
                                                - gap[classifiers["opposite_children"]].sum())
    # Reweight the vacuum full-bit marginal to the source full-bit marginal.
    # This asks whether window reports redistribute mass inside each full-bit stratum.
    within_full = np.zeros_like(gap)
    for level in range(2):
        in_stratum = (BINS & 1) == level
        b = vacuum[in_stratum]
        a = source[in_stratum]
        if b.sum() > 0:
            within_full[in_stratum] = a - b*(a.sum()/b.sum())
    values["window_redistribution_after_full_rank_gap"] = float(
        within_full[classifiers["joint_within_full_classifier"]].sum())
    for k in BINS:
        values[f"report_{k}_source_probability"] = source[k]
        values[f"report_{k}_vacuum_probability_at_matched_amplitude"] = vacuum[k]
        values[f"report_{k}_vacuum_probability_without_amplitude_bias"] = original_vacuum[k]
        values[f"report_{k}_source_minus_matched_vacuum"] = source[k]-vacuum[k]
    return values


def summarize(pilot, heldout, native_v):
    pilot_rows = np.stack([row.mean(axis=0) for row, _ in pilot])
    heldout_rows = np.stack([row.mean(axis=0) for row, _ in heldout])
    delta = pilot_rows.mean(axis=0)[19:27] - pilot_rows.mean(axis=0)[27:35]
    classifiers = {name: (BINS & (1 << bit)) != 0 for bit, name in enumerate(REPORT_NAMES)}
    classifiers["window_report_pilot_classifier"] = (delta.reshape(4, 2).sum(axis=1)>0)[BINS//2]
    classifiers["joint_pilot_classifier"] = delta > 0
    classifiers["full_pilot_orientation"] = (BINS & 1) == int(delta[1::2].sum() > 0)
    pilot_moment = pilot_rows.mean(axis=0)
    residual = np.zeros(len(BINS))
    for level in range(2):
        in_stratum = (BINS & 1) == level
        a = pilot_moment[19:27][in_stratum]
        b = pilot_moment[27:35][in_stratum]
        if b.sum() > 0:
            residual[in_stratum] = a - b*(a.sum()/b.sum())
    classifiers["joint_within_full_classifier"] = residual > 0
    estimates = estimate(heldout_rows, classifiers, native_v)
    delete = np.array([list(estimate(np.delete(heldout_rows, i, axis=0), classifiers, native_v).values())
                       for i in range(len(heldout_rows))])
    se = np.sqrt((len(delete)-1)*np.mean((delete-delete.mean(axis=0))**2, axis=0))
    return {
        "pilot_classifier_bins": {name: BINS[mask].tolist() for name, mask in classifiers.items()},
        "pilot_files": [meta for _, meta in pilot],
        "heldout_files": [meta for _, meta in heldout],
        "pilot_magnetic_mass": float(pilot_rows[:, 0].mean()),
        "heldout_amplitudes": sum(len(row) for row, _ in heldout),
        "native_variance_value": native_v,
        "maximum_exact_local_cftp_horizon": int(max(row[:, 6].max() for row, _ in [*pilot, *heldout])),
        "estimates": {name: {"value": float(value), "se": float(error)}
                      for (name, value), error in zip(estimates.items(), se)},
    }


def exact_two_amplitudes():
    # Both amplitudes have positive conditional covariance. The population
    # vacuum bit frequency, with original amplitude weights, reverses the sign.
    cases = [(Fraction(1, 4), (9, 11)), (Fraction(3, 4), (1, 3))]
    base = Fraction(0)
    source = Fraction(0)
    matched = Fraction(0)
    endpoint = Fraction(0)
    for p, x in cases:
        weight = (1-p, p)
        mean_x = sum(w*v for w, v in zip(weight, x))
        base += mean_x/2
        source += p*x[1]/2
        matched += p*mean_x/2
        for i in range(2):
            for j in range(2):
                first = Fraction(1, 2) + Fraction(i-j, 4)
                endpoint += weight[i]*weight[j]*(first*x[i] + (1-first)*x[j])/2
    relative_gain = endpoint/base - 1
    if relative_gain != (source-matched)/(2*base) or relative_gain != Fraction(1, 32):
        raise ArithmeticError("two-proposal endpoint fails exact check")
    return {
        "base": str(base),
        "source_bit_frequency": str(source/base),
        "matched_vacuum_bit_frequency": str(matched/base),
        "unmatched_vacuum_bit_frequency": str(sum(p for p, _ in cases)/2),
        "relative_gain_by_exact_pair_enumeration": str(relative_gain),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--cases", nargs="+", default=("8:256:512:4:12", "16:64:128:4:12"),
                        help="L:pilot steps:held-out steps:pilot chains:held-out chains")
    parser.add_argument("--proposals", type=int, default=4)
    parser.add_argument("--tag", default="main")
    parser.add_argument("--pilot-proposals", type=int)
    args = parser.parse_args()
    binary, digest = build()
    reference = json.loads((HERE.parent / "output" / "rank-direction-result.json").read_text())
    native_v = {case["L"]: case["estimates"]["native_V"]["value"] for case in reference["cases"]}
    sweep = {}
    if OUT.exists():
        previous = json.loads(OUT.read_text())
        sweep = previous["sweep"] if "sweep" in previous else {"survey": previous["cases"]}
    cases = sweep.setdefault(args.tag, {})
    for spec in args.cases:
        L, pilot_steps, heldout_steps, n_pilot, n_heldout = map(int, spec.split(":"))
        burn = 512 if L == 8 else 768
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            pilot_jobs = [pool.submit(run_chain, binary, digest, L, "pilot", i, pilot_steps, burn,
                                      args.pilot_proposals or args.proposals)
                          for i in range(n_pilot)]
            jobs = [pool.submit(run_chain, binary, digest, L, f"heldout-{args.tag}", i, heldout_steps, burn, args.proposals)
                    for i in range(n_heldout)]
            pilot = [job.result() for job in pilot_jobs]
            estimate_case = summarize(pilot, [job.result() for job in jobs], native_v[L])
        cases[str(L)] = estimate_case
        OUT.write_text(json.dumps({
            "format": FORMAT,
            "beta": 0.221654626,
            "baseline": "Exact rank law within width-two boxes, independent local seam laws and positive median threshold bits at non-root widths four and eight. Zero compensation at root.",
            "reports": "Three median thresholds calibrated independently of production and applied to full root overlap rank and overlap kernels on the seam plus the four marked or complementary whole children. Bin code is full + 2*marked + 4*complementary.",
            "window_symmetry": "Exact sum over source sites and color permutations, averaged over eight within-child global reflections and the half-period shift along x. The shift exchanges marked and complementary report bits.",
            "vacuum": "Average all ordered distinct proposal pairs at fixed native amplitude and frozen calibration. First proposal supplies X, second supplies report. Report and X use the same symmetry member.",
            "errors": "Held-out whole-chain jackknife conditional on independent pilot classifiers. Gain bound entries are nonlinear point estimates; squared noise does not supply a confidence bound.",
            "native_variance": "Use independent values from rank-direction-result.json; reported K/V^2 error treats V as fixed.",
            "linear_endpoint": "Given two independent proposals, select the first with probability 1/2 + epsilon*(I1-I2)/4. Exact relative gain is epsilon*(a-b)/2 for the fixed classifier on the unchanged baseline proposal law.",
            "exact_two_amplitude_check": exact_two_amplitudes(),
            "sweep": sweep,
        }, indent=2) + "\n")
        print(f"L{L} result saved", flush=True)


if __name__ == "__main__":
    main()
