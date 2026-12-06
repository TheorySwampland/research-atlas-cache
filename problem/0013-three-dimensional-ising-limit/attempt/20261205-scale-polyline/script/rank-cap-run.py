# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Independent recursive rejection for a one-bit cap on redundant glue rank."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from hashlib import sha256
import json
import math
from pathlib import Path
import runpy
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-cap"
OUTPUT = HERE.parent / "output" / "rank-cap-result.json"
FORMAT = "rank-cap/1"
GLUE = runpy.run_path(str(HERE / "rank-glue-run.py"))
MODELS = ("original", "fixed_zero", "fixed_one", "feedback")
PROBES = 2
WIDTH = 47


def write(path, value):
    pending = path.with_suffix(".pending")
    pending.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    pending.replace(path)


def build():
    source = HERE / "rank-cap.cpp"
    former = HERE / "rank-glue.cpp"
    digest = sha256(source.read_bytes()+former.read_bytes()).hexdigest()[:14]
    binary = RAW / f"rank-cap-{digest}"
    if not binary.exists():
        temporary = binary.with_suffix(".pending")
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        str(source), "-o", str(temporary)], check=True)
        temporary.replace(binary)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary, digest


def replica(binary, digest, side, boundary, kept, burn, i):
    folder = RAW / boundary / f"L{side}"
    folder.mkdir(parents=True, exist_ok=True)
    name = f"replica-{i:02d}-{kept}-{burn}-{digest}"
    seeds = [int.from_bytes(sha256(f"{FORMAT}:{boundary}:{side}:{i}:{stream}".encode()).digest()[:8], "big")
             for stream in range(9)]
    path = folder / f"{name}.npz"
    if path.exists():
        with np.load(path, allow_pickle=False) as saved:
            data = saved["sample"]
    else:
        buffer = folder / f"{name}.pending.bin"
        subprocess.run([str(a) for a in (binary, side, boundary, *seeds, burn, kept, buffer)], check=True)
        data = np.fromfile(buffer, dtype="=f8").reshape(kept, WIDTH)
        buffer.replace(folder / f"{name}.bin")
        pending = folder / f"{name}.pending.npz"
        np.savez_compressed(pending, sample=data, metadata=json.dumps({
            "seeds": seeds, "seed_order": ["native0", "native1", "native2", "native3", "calibration",
                                            "adaptive_production", "fixed_zero_production", "fixed_one_production",
                                            "ordinary_bond_reference"],
            "source_digest": digest, "burn": burn, "kept": kept,
        }))
        pending.replace(path)
    if data.shape != (kept, WIDTH) or not np.isfinite(data).all() or np.any(data < 0):
        raise ValueError(f"invalid cap sample at {path}")
    if np.any(data[:, 27:36] < data[:, 36:45]) or np.any(data[:, [9, 12, 15, 18, 21, 24]] != 0):
        raise ValueError(f"invalid zero-rank leaf or rejection accounting at {path}")
    layers = side.bit_length()-1
    for j in range(1, layers):
        parents = (side // 2**(j+1))**3
        active = data[:, 9+j]
        hits = data[:, 12+j]
        if np.any(active > parents) or np.any(hits > PROBES*active) or np.any(hits < active):
            raise ArithmeticError(f"frozen cap flags disagree with calibration hits at {path}")
    return data, path


def _simple(values):
    count = len(values)
    return {"value": float(np.mean(values)), "replica_se": float(np.std(values, ddof=1)/math.sqrt(count))}


def _normalized(data, audit):
    replica_mean = np.stack([row.mean(axis=0) for row in data])

    def statistic(samples, reference):
        v = reference[7]
        endpoint = 4*samples[:4]/v**2
        native = (sum(reference[i]*reference[j] for i, j in ((0, 5), (1, 4), (2, 3)))-reference[6])/v**2
        return np.r_[v, native, endpoint, endpoint[2]-endpoint[1], endpoint[3]-endpoint[1], endpoint[2]-endpoint[3]]

    target = statistic(replica_mean.mean(axis=0), audit.mean(axis=0))
    error = np.zeros_like(target)
    for group, other, swap in ((replica_mean, audit, False), (audit, replica_mean, True)):
        deletion = []
        for k in range(len(group)):
            retained = np.delete(group, k, axis=0).mean(axis=0)
            fixed = other.mean(axis=0)
            deletion.append(statistic(fixed, retained) if swap else statistic(retained, fixed))
        deletion = np.array(deletion)
        error += (len(group)-1)*np.mean((deletion-deletion.mean(axis=0))**2, axis=0)
    names = ("reference_native_V", "independent_native_K_over_V_squared", *MODELS,
             "paired_fixed_one_minus_zero", "paired_feedback_minus_zero", "paired_fixed_one_minus_feedback")
    return {key: {"value": float(value), "replica_se": float(se)}
            for key, value, se in zip(names, target, np.sqrt(error))}


def _layer_report(rows, side):
    layers = []
    raw = np.concatenate(rows)
    mean = np.stack([x.mean(axis=0) for x in rows])
    for j in range(side.bit_length()-1):
        parents = (side//2**(j+1))**3
        report = {"j": j+1, "parent_side": 2**(j+1), "parents": parents,
                  "chosen_cap_one_fraction": _simple(mean[:, 9+j]/parents),
                  "calibration_D_positive_frequency": _simple(mean[:, 12+j]/(PROBES*parents)),
                  "calibration_mean_D": _simple(mean[:, 15+j]/(PROBES*parents)), "model": {}}
        if j == 0:
            report["calibration_D_positive_frequency"] = None
            report["calibration_mean_D"] = None
        for k, model in enumerate(MODELS[1:]):
            n = 3*k+j
            attempts = raw[:, 27+n].sum()
            accepted = raw[:, 36+n].sum()
            report["model"][model] = {
                "mean_D_on_final_configuration_per_parent": _simple(mean[:, 18+n]/parents),
                "production_proposals_including_discarded_parents": int(attempts),
                "production_accepted_calls": int(accepted),
                "production_acceptance_fraction": float(accepted/attempts),
            }
        layers.append(report)
    return layers


def toy():
    # Two disjoint four-edge interfaces with corner-product constraints. A
    # link has one redundant equality iff all four colors are open.
    full_link_under_zero = Fraction(1, 5)**4
    probabilities = ((1-full_link_under_zero)**2, 2*full_link_under_zero*(1-full_link_under_zero), full_link_under_zero**2)
    witness = probabilities[2]
    zero = witness
    cap_one = 2*witness/sum(value*2**min(k, 1) for k, value in enumerate(probabilities))
    original = 4*witness/sum(value*2**k for k, value in enumerate(probabilities))
    cap_acceptance = sum(value*Fraction(2**min(k, 1), 2) for k, value in enumerate(probabilities))
    choose = 1-probabilities[0]**PROBES
    feedback = (1-choose)*zero+choose*cap_one
    if not zero < feedback < cap_one < original:
        raise ArithmeticError("exact two-link capped-rank witness comparison failed")
    return {"fixture": "two independent corner-to-corner interfaces; each has four candidate colors and rank redundancy iff all four open",
            "witness": "both interfaces are fully open", "proposal_D_distribution": list(map(str, probabilities)),
            "cap_one_acceptance": str(cap_acceptance), "feedback_probability_k_one": str(choose),
            "witness_probability": {name: str(value) for name, value in
                                    zip(("zero", "feedback", "one", "native"), (zero, feedback, cap_one, original))}}


def magnetic_landing():
    def rank(rows):
        pivot = {}
        for row in rows:
            while row and row.bit_length() in pivot:
                row ^= pivot[row.bit_length()]
            if row:
                pivot[row.bit_length()] = row
        return len(pivot)

    def cycle(vertices):
        grouped, joined, augmented = {}, [], []
        for a, b in zip(vertices, vertices[1:]+vertices[:1]):
            a_box = tuple(t//2 for t in a)
            b_box = tuple(t//2 for t in b)
            group = a_box if a_box == b_box else "crossing"
            bit = lambda site: 1 << (16*site[0]+4*site[1]+site[2])
            row = bit(a) ^ bit(b)
            grouped.setdefault(group, []).append(row)
            joined.append(row)
            if group == (0, 0, 0) and ((a[0] == 1) != (b[0] == 1)):
                row ^= 1 << 64
            augmented.append(row)
        ordinary = rank(joined)
        return {"cycle": vertices, "D": sum(rank(rows) for rows in grouped.values())-ordinary,
                "restored_face_bit": rank(augmented)-ordinary}

    loop = cycle([(1, 0, 0), (1, 1, 0), (2, 1, 0), (2, 0, 0)])
    routing = cycle([(1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 2, 0), (1, 2, 0), (2, 2, 0), (2, 1, 0), (2, 0, 0)])
    if loop["D"] != 1 or routing["D"] != 1 or loop["restored_face_bit"] != 0 or routing["restored_face_bit"] != 1:
        raise ArithmeticError("augmented-rank face-bit fixtures were not distinguished")
    return {"functional": "Color-zero face parity at x=1 in child (0,0,0), applied only to rows contributed by that child. These toy edges use axis states of that color.",
            "same_face_square": loop, "cycle_through_two_faces": routing,
            "implementation": "Retain the row interval contributed by the selected child. Add one column containing the fixed face-coordinate functional of each row of that child, and zero for other groups. The rank increment is dim ell(N); the deleted dim(N intersect ker ell) increases as the group spans grow."}


def case(binary, digest, side, boundary, kept, burn, replicas, workers):
    audit, source = GLUE["_audit"](boundary, side)
    draws = list(workers.map(lambda k: replica(binary, digest, side, boundary, kept, burn, k), range(replicas)))
    rows, names = zip(*draws)
    raw = np.concatenate(rows)
    return {"boundary": boundary, "L": side, "kept_per_chain": kept, "burn": burn, "replicas": replicas,
            "independent_native_audit": str(source.relative_to(HERE.parent / "output")), "independent_native_audit_replicas": len(audit),
            "nonempty_exact_interface_draws": int(raw[:, 46].sum()), "largest_interface_CFTP_horizon": int(raw[:, 45].max()),
            "witness_over_native_V_squared": _normalized(rows, audit), "layer": _layer_report(rows, side),
            "positive_witness_samples": {name: int((raw[:, k] > 0).sum()) for k, name in enumerate(MODELS)},
            "mean_open_edge_fraction": {name: float(raw[:, 5+k].sum()/raw[:, 4].sum()) for k, name in enumerate(MODELS)},
            "raw": [str(path.relative_to(HERE.parent / "output")) for path in names]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", nargs="+", type=int, choices=(4, 8), default=(4, 8))
    parser.add_argument("--boundary", nargs="+", choices=("torus", "free"), default=("torus",))
    parser.add_argument("--burn", type=int, default=512)
    parser.add_argument("--kept", type=int, help="draws per replica; defaults 1024 at L4 and 512 at L8")
    parser.add_argument("--replicas", type=int, default=8)
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    options = parser.parse_args()
    if options.burn < 0 or options.replicas < 2 or (options.kept is not None and options.kept < 1):
        parser.error("need nonnegative burn-in, positive draw count, and at least two replicas")
    RAW.mkdir(parents=True, exist_ok=True)
    binary, digest = build()
    report = {
        "format": FORMAT, "beta": "0.221654626",
        "amplitudes": "four independently seeded original replicas, frozen before calibration or sampling the modified conditional geometry",
        "full_geometry": "All original eligible colored edges are assigned to their smallest dyadic parent. Child draws retain their full row-generating edge sets. Merge on a common original site/color basis with the corner fourth coordinate eliminated, then evaluate the unchanged four windows.",
        "feedback": "At each nonleaf parent, generate two independent proposals from the already frozen child laws and its exact crossing law. Set k=1 iff at least one has D>0. Complete this for every parent using an independent calibration RNG before generating the reported adaptive draw.",
        "production": "For each recursive candidate independently draw every full child conditional model and the complete crossing-group FK law. Accept with probability 2^(min(D,k)-k). A rejection restarts independent child and interface draws. Each interface component is sampled by exact monotone coupling from the past; the run aborts in case of a noncoalesced proposal.",
        "one_sidedness": "D=sum_j rank(W_j)-rank(sum_j W_j) increases when an edge is added. Conditional on the independently frozen caps, the model is the original conditional color-edge law tilted by the decreasing factor product_parents 2^(-max(D-k,0)). Positive association of the native rank law bounds its increasing four-source span witness from above.",
        "normalization": "four times the four-source indicator mass, in units of native V squared from an independent audit. The whole-replica jackknife estimates the finite-chain sampling error.",
        "tail_rule": "Widths 2 have singleton-site children with zero ranks, hence D=0 and k=0, equivalent to any fixed cap there.",
        "magnetic_bit_landing": magnetic_landing(),
        "exact_toy": toy(), "size": [],
    }
    if options.output.exists():
        earlier = json.loads(options.output.read_text())
        if earlier["format"] == FORMAT:
            report["size"] = earlier["size"]
    with ThreadPoolExecutor(max_workers=options.workers) as workers:
        for boundary in options.boundary:
            for side in options.side:
                kept = options.kept if options.kept is not None else (1024 if side == 4 else 512)
                measured = case(binary, digest, side, boundary, kept, options.burn, options.replicas, workers)
                key = lambda row: (row["boundary"], row["L"])
                report["size"] = sorted([row for row in report["size"] if key(row) != key(measured)] + [measured], key=key)
                write(options.output, report)
                print(f"{boundary} L{side}: {measured['witness_over_native_V_squared']}", flush=True)


if __name__ == "__main__":
    main()
