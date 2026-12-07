# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Bounded L16 three-width test with a prepaid width-four crossing bit."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import runpy
import subprocess
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-magnetic-probe-three"
PLAN = HERE.parent / "output" / "rank-magnetic-probe-three-plan.json"
FROZEN = HERE.parent / "output" / "rank-magnetic-probe-three-thresholds.json"
OUT = HERE.parent / "output" / "rank-magnetic-probe-three-result.json"
ENGINE = runpy.run_path(str(HERE / "rank-magnetic-probe-circuit.py"))
PHASE = "three-width-prepaid-full4/1"
PILOT_CHAINS = 4
PILOT_STEPS = 24
CHAINS = 12
STEPS = 80
BURN = 768
T95 = 2.200985160082949


def plan():
    source = HERE.parent / "output" / "rank-magnetic-probe-confirm-plan.json"
    previous = json.loads(source.read_text())
    result = {
        "phase": PHASE,
        "geometry": "L16 periodic cubic lattice, original four weighted magnetic windows",
        "beta": 0.221654626,
        "baseline": "Independent exact native rank laws in width-four cores with the independent upper seam groups and no width-eight or width-sixteen joining factor. At fixed amplitude downweight the width-four report bit by a factor two using exact rejection.",
        "width4_report": "Count (core, direction, color) triples with an open monochromatic component touching both opposite faces of that width-four core in that direction. A single threshold turns the whole-grid count into one bit.",
        "width8_report": "Sum the redundant ranks of all width-eight gluing blocks.",
        "width16_report": "Total redundant rank of the root.",
        "pilot": "One independent cohort of four chains of 24 amplitudes per width. Choose the floored upper median of the width-four report from the unpenalized prior, width-eight report from the actual first selector, and width-sixteen report from the actual second selector.",
        "signs": [1, 1, 1],
        "orientation": "The upward width-four sign uses association under the independent exact core prior and the unchanged conditional source means given the penalized bit. Widths eight and sixteen keep the upward signs from the previous independent full4 pilot.",
        "burn": BURN,
        "heldout_chains": CHAINS,
        "heldout_amplitudes_per_chain": STEPS,
        "production_baseline_draws_per_amplitude": 8,
        "primary": "Paired K3 minus K2, divided by the same frozen original variance squared.",
        "secondary": "Paired K3 minus K0 plus all individual updates and absolute endpoints.",
        "native_variance": previous["native_variance_value"],
        "interval": "Whole-chain delete-one jackknife SE and two-sided Student t intervals with 11 degrees of freedom.",
        "stopping": "One bounded cohort of 12 fresh fixed chains. Analyze once all 960 holdout amplitudes are complete.",
    }
    if PLAN.exists():
        if json.loads(PLAN.read_text()) != result:
            raise ArithmeticError("fixed design changed")
    else:
        PLAN.write_text(json.dumps(result, indent=2) + "\n")
    return result


def build():
    binary, prior_digest = ENGINE["build"]()
    directory = binary.parent
    source = HERE / "rank-magnetic-probe-three.cpp"
    digest = sha256(source.read_bytes() + prior_digest.encode()).hexdigest()[:16]
    build_folder = RAW / digest
    build_folder.mkdir(parents=True, exist_ok=True)
    target = build_folder / "rank-magnetic-probe-three"
    if not target.exists():
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(directory),
                        str(source), "-o", str(target)), check=True)
    subprocess.run((str(target), "--self-test"), check=True)
    return target, digest


def chain(binary, digest, phase, index, n, thresholds):
    keys = [f"{PHASE}:{phase}:{index}:{role}" for role in range(5)]
    seeds = [int.from_bytes(sha256(key.encode()).digest()[:8], "big") for key in keys]
    token = "-".join(map(str, thresholds))
    path = RAW / f"L16-phase{phase}-chain{index:02}-{n}-{token}-{digest}.npz"
    meta = {"file": path.name, "seeds": seeds, "thresholds": list(thresholds), "n": n, "phase": phase}
    if path.exists():
        with np.load(path, allow_pickle=False) as archive:
            rows = archive["record"]
            old = json.loads(archive["metadata"].item())
        if any(meta[key] != old[key] for key in meta):
            raise ValueError("cached sample metadata changed")
        meta = old
    else:
        scratch = path.with_suffix(".bin")
        start = perf_counter()
        subprocess.run(tuple(map(str, (binary, phase, *seeds, *thresholds, BURN, n, scratch))), check=True)
        rows = np.fromfile(scratch).reshape(n, 14)
        meta["wall_seconds"] = perf_counter()-start
        pending = path.with_suffix(".pending.npz")
        np.savez_compressed(pending, record=rows, metadata=json.dumps(meta))
        pending.replace(path)
        scratch.unlink()
        print(f"{path.name} {meta['wall_seconds']:.2f}s", flush=True)
    if rows.shape != (n, 14) or not np.isfinite(rows).all() or np.any(rows < 0):
        raise ValueError("invalid three-width record")
    if phase == 3 and np.any(rows[:, 11] < 8):
        raise ValueError("source records are missing baseline draws")
    return rows, meta


def cohort(binary, digest, phase, threshold, workers):
    num = PILOT_CHAINS if phase < 3 else CHAINS
    n = PILOT_STEPS if phase < 3 else STEPS
    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = [pool.submit(chain, binary, digest, phase, j, n, tuple(threshold)) for j in range(num)]
        return [job.result() for job in jobs]


def estimate(records, v):
    m = records.mean(axis=0)
    k = 4*m[:4]/v**2
    return {
        **{f"K{j}_over_V2": k[j] for j in range(4)},
        **{f"K{j}_minus_K{j-1}_over_V2": k[j]-k[j-1] for j in range(1, 4)},
        "K3_minus_K0_over_V2": k[3]-k[0],
        "K3_over_K2_minus_one": k[3]/k[2]-1,
        "K3_over_K0_minus_one": k[3]/k[0]-1,
        **{f"matched_magnetic_gap_width{1 << (j+1)}": 2*(k[j]/k[j-1]-1) for j in range(1,4)},
        "source_weight_ess_fraction": m[0]**2/m[4],
        "identity_weight_ess_fraction": m[6]**2/m[7],
        "positive_source_proposal_fraction": m[5],
        "vacuum_bit_width4": m[8],
        "vacuum_bit_width8_at_K1": m[9],
        "vacuum_bit_width16_at_K2": m[10],
        "mean_original_graph_draws_for_eight_baseline_proposals": m[11],
    }


def exact_octet_example():
    # Four positive and four zero graph weights, with the same bit at every stage.
    # Enumerate each physical octet bracket independently of the production DP.
    bit = tuple(map(Fraction, (0, 0, 0, 0, 1, 1, 1, 1)))

    def select(p, q):
        return 3*(p+q)/4 - p*q/2

    def quartet(q):
        a, b, c, d = q
        return [select(select(bit[i], bit[j]), select(bit[k], bit[l]))
                for i, j, k, l in ((a,b,c,d), (a,c,b,d), (a,d,b,c))]

    first = sum(select(bit[i], bit[j]) for i, j in combinations(range(8), 2))/28
    second, third = Fraction(0), Fraction(0)
    brackets = 0
    for subset in combinations(range(8), 4):
        values = quartet(subset)
        second += sum(values)/210
        if 0 in subset:
            complement = [i for i in range(8) if i not in subset]
            for a in values:
                for b in quartet(complement):
                    third += select(a,b)/315
                    brackets += 1
    exact = (Fraction(1,2), first, second, third)
    if exact != tuple(map(Fraction, ("1/2", "9/14", "217/280", "1563/1792"))) or brackets != 315:
        raise ArithmeticError("exact octet bracket check failed")
    return {"K0_K1_K2_K3": list(map(str, exact)), "brackets": brackets}


def summarize(design, frozen, sample):
    avg = np.stack([r.mean(axis=0) for r, _ in sample])
    v = design["native_variance"]
    e = estimate(avg, v)
    delete = np.array([list(estimate(np.delete(avg, i, axis=0), v).values()) for i in range(len(avg))])
    se = np.sqrt((len(avg)-1)*np.mean((delete-delete.mean(axis=0))**2, axis=0))
    return {
        "design": design,
        "frozen_threshold_training": frozen,
        "heldout_amplitudes": sum(len(r) for r, _ in sample),
        "exact_octet_example": exact_octet_example(),
        "matched_magnetic_gap": "At each reached law the positive selector has exact relative gain E_nu(s-p)/2. The reported gap is twice the paired relative gain on the same amplitude and carries the whole-chain jackknife uncertainty.",
        "raw_heldout": [m for _, m in sample],
        "baseline_proposal_weight_ESS": 8*CHAINS*STEPS*e["source_weight_ess_fraction"],
        "baseline_chain_weight_ESS": float(avg[:, 0].sum()**2/(avg[:, 0]**2).sum()),
        "max_exact_cftp_horizon": int(max(r[:, 12].max() for r, _ in sample)),
        "estimates": {kind: {"value": float(value), "se": float(error),
                              **({"ci95": [float(value-T95*error), float(value+T95*error)]}
                                 if kind.startswith(("K", "matched_magnetic_gap_")) else {})}
                      for (kind, value), error in zip(e.items(), se)},
        "selection": "Eight independent baseline draws at matching amplitude. One upward two-proposal selector at each trained width. Average all coins, all three pairings of each quartet, and all 35 two-quartet splits, preserving the exact endpoint.",
        "comparison": "The prepaid penalty preserves at least half the original full4 starting source mass at each amplitude. Its first selector can consume only that penalty. The width-eight and width-sixteen triggers consume different omitted rank increments; an edge first becomes redundant at only one nested width.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, choices=range(1,5), default=4)
    args = parser.parse_args()
    design = plan()
    binary, digest = build()
    cuts = [0,0,0]
    pilots = []
    for j in range(3):
        sample = cohort(binary, digest, j, cuts, args.workers)
        reports = np.sort(np.concatenate([rows[:, 13] for rows, _ in sample]))
        cuts[j] = max(1, int(reports[len(reports)//2]))
        pilots.append({"width": 1 << (j+2), "threshold": cuts[j], "raw": [meta for _, meta in sample]})
        print(f"Frozen width {1 << (j+2)} trigger threshold {cuts[j]} from {len(reports)} pilot amplitudes", flush=True)
    frozen = {"thresholds_at_widths_4_8_16": cuts, "pilot": pilots}
    if FROZEN.exists() and json.loads(FROZEN.read_text()) != frozen:
        raise ArithmeticError("frozen pilot thresholds changed")
    FROZEN.write_text(json.dumps(frozen, indent=2) + "\n")
    heldout = cohort(binary, digest, 3, cuts, args.workers)
    seed_sets = [meta["seeds"] for p in pilots for meta in p["raw"]] + [meta["seeds"] for _, meta in heldout]
    seeds = [s for seq in seed_sets for s in seq]
    if len(set(seeds)) != len(seeds):
        raise ArithmeticError("pilot and held-out streams overlap")
    result = summarize(design, frozen, heldout)
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result["estimates"], indent=2), flush=True)


if __name__ == "__main__":
    main()
