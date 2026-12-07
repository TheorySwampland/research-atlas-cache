# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Compare total and source-active overlap ranks with matched amplitudes."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-active-kernel"
OUT = HERE.parent / "output" / "rank-active-kernel-result.json"
FORMAT = "rank-active-kernel/1"
FIELDS = 37
NAMES = ("full", "connected", "blocks")


def build():
    magnetic = runpy.run_path(str(HERE / "rank-magnetic-probe.py"))
    tree_source = magnetic["source_with_root_ranks"]((HERE / "rank-direction.cpp").read_text())
    old_include = '#include "rank-core-quantile.inc"'
    core = (HERE / "rank-core.cpp").read_text().rsplit("\nint main(", 1)[0].replace(old_include, "")
    orbit = (HERE / "rank-magnetic-probe.cpp").read_text().rsplit("\nint main(", 1)[0]
    libraries = {"rank-magnetic-probe-tree.inc": tree_source, "rank-active-kernel-core.inc": core,
                 "rank-active-kernel-orbit.inc": orbit}
    own = HERE / "rank-active-kernel.cpp"
    files = [own.read_bytes(), (HERE / "rank-glue.cpp").read_bytes()]
    digest = sha256(b"".join(files + [source.encode() for source in libraries.values()])).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-active-kernel"
    if not binary.exists():
        for name, source in libraries.items():
            (folder / name).write_text(source)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder),
                        str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def validate(rows, steps):
    if rows.shape != (steps, FIELDS) or not np.isfinite(rows).all():
        raise ValueError("invalid record")
    np.testing.assert_allclose(rows[:, 5]-rows[:, 11], rows[:, 23], atol=1e-11, rtol=0)
    np.testing.assert_allclose(rows[:, 5]-rows[:, 17], rows[:, 27], atol=1e-11, rtol=0)
    np.testing.assert_allclose(rows[:, 6]-rows[:, 12], rows[:, 24]+2*rows[:, 25], atol=1e-10, rtol=0)
    np.testing.assert_allclose(rows[:, 6]-rows[:, 18], rows[:, 28]+2*rows[:, 29], atol=1e-10, rtol=0)
    if not (np.all(rows[:, 35] >= rows[:, 23]) and np.all(rows[:, 36] >= rows[:, 27])):
        raise ValueError("all-eligible inactive rank must bound the proposal mean")


def run(binary, digest, side, mode, windows, screen, phase, index, steps, proposals):
    keys = [f"{FORMAT}:L{side}:{mode}:{windows}:{phase}:{index}:{role}" for role in range(6)]
    seeds = [int.from_bytes(sha256(key.encode()).digest()[:8], "big") for key in keys]
    burn = 512 if side == 8 else 768
    path = RAW / f"L{side}-{mode}-{windows}-{screen}-{phase}-{index:02}-{steps}-{proposals}-{digest}.npz"
    if path.exists():
        with np.load(path, allow_pickle=False) as archive:
            rows = archive["rows"]
            metadata = json.loads(archive["metadata"].item())
    else:
        pending = path.with_suffix(".bin")
        started = perf_counter()
        subprocess.run(tuple(map(str, (binary, side, mode, windows, screen, *seeds, burn, steps, proposals, pending))),
                       check=True)
        rows = np.fromfile(pending, dtype="=f8").reshape(steps, FIELDS)
        validate(rows, steps)
        metadata = {"file": path.name, "seeds": seeds, "steps": steps, "burn": burn,
                    "proposals_per_amplitude": proposals, "wall_seconds": perf_counter()-started}
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, rows=rows, metadata=json.dumps(metadata))
        save.replace(path)
        pending.unlink()
        print(f"{path.name} {metadata['wall_seconds']:.2f}s", flush=True)
    validate(rows, steps)
    return rows, metadata


def ratio(x, y):
    return float(x/y) if y else None


def metrics(m, signs, native_v):
    out = {"magnetic_mass": m[0], "K_over_V2": 4*m[0]/native_v**2,
           "identity_magnetic_mass": m[2],
           "positive_source_fraction": m[4],
           "effective_source_proposal_fraction": ratio(m[0]**2, m[1]),
           "identity_effective_proposal_fraction": ratio(m[2]**2, m[3]),
           "eligible_edge_count": m[33]}
    for k, name in enumerate(NAMES):
        col = 5+6*k
        a, b = ratio(m[col+3], m[0]), ratio(m[col+4], m[0])
        gap = None if a is None else a-b
        out.update({
            f"{name}_rank_mean": m[col],
            f"{name}_mean_fixed_amplitude_rank_variance": m[col+1],
            f"{name}_unweighted_bit_probability": m[col+2],
            f"{name}_source_bit_probability": a,
            f"{name}_matched_vacuum_bit_probability": b,
            f"{name}_source_minus_matched_vacuum": gap,
            f"{name}_pilot_oriented_gap": None if gap is None else signs[k]*gap,
            f"{name}_pilot_oriented_linear_gain_in_K_units":
                signs[k]*2*(m[col+3]-m[col+4])/native_v**2,
            f"{name}_median_cut_mean": m[col+5],
        })
        if k == 0:
            continue
        rem = 23+4*(k-1)
        out.update({
            f"{name}_removed_rank_mean": m[rem],
            f"{name}_removed_mean_fixed_amplitude_rank_variance": m[rem+1],
            f"{name}_removed_rank_fraction": ratio(m[rem], m[5]),
            f"{name}_removed_fixed_amplitude_rank_variance_fraction": ratio(m[rem+1], m[6]),
            f"{name}_conditional_active_inactive_rank_covariance": m[rem+2],
            f"{name}_conditional_source_inactive_rank_covariance": m[rem+3],
            f"{name}_eligible_edges_kept_fraction": m[30+k],
            f"{name}_pilot_oriented_gap_minus_full":
                None if gap is None else signs[k]*gap-out["full_pilot_oriented_gap"],
        })
    return out


def summarize(pilot, heldout, native_v):
    p = np.stack([rows.mean(axis=0) for rows, _ in pilot]).mean(axis=0)
    signs = [1 if p[8+6*k] >= p[9+6*k] else -1 for k in range(len(NAMES))]
    rows = np.stack([rows.mean(axis=0) for rows, _ in heldout])
    stats = metrics(rows.mean(axis=0), signs, native_v)
    cut = [metrics(np.delete(rows, i, axis=0).mean(axis=0), signs, native_v) for i in range(len(rows))]
    values = {}
    for key, val in stats.items():
        leave = [d[key] for d in cut]
        se = None
        if all(x is not None for x in leave):
            a = np.array(leave)
            se = float(np.sqrt((len(a)-1)*np.mean((a-a.mean())**2)))
        values[key] = {"value": val, "se": se}
    return {
        "pilot_proposal_mass": float(p[0]),
        "pilot_directions": dict(zip(NAMES, signs)),
        "pilot_files": [meta for _, meta in pilot],
        "heldout_files": [meta for _, meta in heldout],
        "heldout_amplitudes": sum(len(draws) for draws, _ in heldout),
        "native_variance_value": native_v,
        "maximum_exact_cftp_horizon": int(max(np.max(r[:, 34]) for r, _ in [*pilot, *heldout])),
        "certified_zero_removable_root_rank_amplitudes":
            {name: int(sum(np.count_nonzero(draws[:, col] == 0) for draws, _ in heldout))
             for name, col in (("connected", 35), ("fine", 36))},
        "maximum_removable_root_rank_over_all_eligible_edges":
            {name: int(max(np.max(draws[:, col]) for draws, _ in heldout))
             for name, col in (("connected", 35), ("fine", 36))},
        "estimates": values,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--proposals", type=int, default=6)
    parser.add_argument("--tag", default="main")
    parser.add_argument("--windows", choices=("identity", "orbit"), default="identity")
    parser.add_argument("--screen", choices=("blocks", "matroid"), default="matroid")
    parser.add_argument("--cases", nargs="+", default=("8:native:48:96:3:8", "16:cut:32:64:3:8"),
                        help="L:mode:pilot steps:held-out steps:pilot chains:held-out chains")
    args = parser.parse_args()
    binary, digest = build()
    reference = json.loads((HERE.parent / "output" / "rank-direction-result.json").read_text())
    v = {item["L"]: item["estimates"]["native_V"]["value"] for item in reference["cases"]}
    all_cases = json.loads(OUT.read_text())["cases"] if OUT.exists() else {}
    cases = all_cases.setdefault(args.tag, {})
    for spec in args.cases:
        l, mode, work, hold, nwork, nhold = spec.split(":")
        side = int(l)
        with ThreadPoolExecutor(max_workers=args.workers) as executor:
            def jobs(phase, count, length):
                return [executor.submit(run, binary, digest, side, mode, args.windows, args.screen,
                                        phase, i, int(length), args.proposals)
                        for i in range(int(count))]

            a = jobs(f"pilot-{args.tag}", nwork, work)
            b = jobs(f"heldout-{args.tag}", nhold, hold)
            case = summarize([job.result() for job in a], [job.result() for job in b], v[side])
            case["windows"] = args.windows
            case["fine_filter"] = args.screen
            cases[f"L{side}-{mode}"] = case
        OUT.write_text(json.dumps({
            "format": FORMAT,
            "beta": 0.221654626,
            "baseline": "Original four-replica amplitudes. Exact native rank law on each width-four core in native mode or width-two core in cut mode, with independent exact rank-law seam factors above the core width. No earlier rank thresholds.",
            "reports": "Full root rank, rank on components of the possible graph touching any window tap, and a finer rank reported under the field name blocks. With fine_filter=blocks the screen merges biconnected incidence blocks coupled by even-split rows after up to two coloop deletions. With fine_filter=matroid it uses the exact row-matroid components of bonds, corners and virtual taps. Earlier cases use the blocks screen.",
            "window": "Exact source sum for the original four windows. The older pilot and orbit mode average 16 reflected or half-period shifted original sets, protecting taps of all 16 members at once.",
            "calibration": "Separate median per report from five independent draws at the same amplitude, floored at 1. Pilot chains freeze one sign per report.",
            "vacuum": "Use all ordered distinct proposal pairs at fixed amplitude and thresholds. The first graph supplies the source weight. The second supplies the matched vacuum bit. Divide all source and matched vacuum moments by the same mean source weight.",
            "variance": "First compute unbiased sample variance and covariance within each fixed-amplitude batch. Then average over native amplitudes. The removed variance fraction compares these expected conditional variances.",
            "rank_certificate": "Where present, the removable root overlap on all eligible bonds is an upper bound for every open subgraph of those bonds. A zero bound certifies equality for all open subgraphs at that sampled amplitude.",
            "errors": "Paired held-out whole-chain jackknife conditional on the pilot signs and fixed native V. Zero source samples render ratio estimates undefined.",
            "cases": all_cases,
        }, indent=2) + "\n")
        print(f"L{side} {mode} saved", flush=True)


if __name__ == "__main__":
    main()
