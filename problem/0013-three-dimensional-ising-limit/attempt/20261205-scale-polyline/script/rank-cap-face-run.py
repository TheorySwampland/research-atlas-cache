# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Test one magnetic face bit of rank compensation on a full periodic box."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-cap-face"
OUTPUT = HERE.parent / "output" / "rank-cap-face-result.json"
SCALAR = runpy.run_path(str(HERE / "rank-cap-run.py"))
GLUE = SCALAR["GLUE"]
MODELS = ("native", "zero_everywhere", "zero_root", "scalar_root", "fixed_face_root", "feedback_face_root")
FACES = ((0, "x", 0), (3, "y", 1), (5, "z", 2), (6, "x", 0))
CONTRASTS = {
    "scalar_minus_zero_root": (3, 2), "fixed_minus_zero_root": (4, 2),
    "feedback_minus_zero_root": (5, 2), "fixed_minus_scalar": (4, 3),
    "feedback_minus_scalar": (5, 3), "feedback_minus_fixed": (5, 4),
}
FORMAT = "rank-cap-face/1"
WIDTH = 35


def build():
    source = HERE / "rank-cap-face.cpp"
    dependencies = (source, HERE / "rank-cap.cpp", HERE / "rank-glue.cpp")
    digest = sha256(b"".join(path.read_bytes() for path in dependencies)).hexdigest()[:14]
    binary = RAW / f"rank-cap-face-{digest}"
    if not binary.exists():
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", str(source), "-o", str(pending)],
                       check=True)
        pending.replace(binary)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary, digest


def replica(binary, digest, side, kept, burn, i):
    folder = RAW / f"L{side}"
    folder.mkdir(parents=True, exist_ok=True)
    name = f"replica-{i:02d}-{kept}-{burn}-{digest}"
    ingredients = [f"rank-cap/1:torus:{side}:{i}:{j}" for j in range(4)]
    ingredients += [f"{FORMAT}:torus:{side}:{i}:{j}" for j in range(5)]
    seeds = [int.from_bytes(sha256(item.encode()).digest()[:8], "big") for item in ingredients]
    path = folder / f"{name}.npz"
    if path.exists():
        with np.load(path, allow_pickle=False) as prior:
            data = prior["sample"]
    else:
        buffer = folder / f"{name}.pending.bin"
        subprocess.run([str(a) for a in (binary, side, *seeds, burn, kept, buffer)], check=True)
        data = np.fromfile(buffer, dtype="=f8").reshape(kept, WIDTH)
        pending = folder / f"{name}.pending.npz"
        np.savez_compressed(pending, sample=data, metadata=json.dumps({
            "seed_order": ["native0", "native1", "native2", "native3", "face_training", "tie_break",
                           "shared_root_production", "all_zero_production", "native_conditional_bonds"],
            "seeds": seeds, "source_digest": digest, "burn": burn, "kept": kept,
        }))
        pending.replace(path)
        buffer.replace(folder / f"{name}.bin")
    if data.shape != (kept, WIDTH) or not np.isfinite(data).all() or np.any(data < 0):
        raise ArithmeticError(f"unexpected rank cap face samples in {path}")
    raw = data[:, 7:21].astype(np.int64)
    chosen, hits, first, attempts = raw[:, 0], raw[:, 1:5], raw[:, 5:9], raw[:, 9:12]
    scores = hits * (4-hits)
    if np.any(chosen >= 4) or np.any(hits > 4) or np.any(first > 1) or np.any(data[:, 31:35] > 1):
        raise ArithmeticError("unexpected calibration or held-out flag")
    if np.any(scores[np.arange(kept), chosen] != scores.max(axis=1)):
        raise ArithmeticError("chosen candidate did not maximize calibration score")
    if np.any((data[:, 6] == 0) & (first.sum(axis=1) > 0)) or np.any(attempts < 1):
        raise ArithmeticError("unexpected rank overlap or attempt")
    if np.any((data[:, 6] > 0) & ((attempts[:, 0] != 1) | (data[:, 2] != data[:, 3]))):
        raise ArithmeticError("positive D root does not agree with zero root under shared proposals")
    if np.any((chosen == 0) & ((attempts[:, 1] != attempts[:, 2]) | (data[:, 4] != data[:, 5]))):
        raise ArithmeticError("identical face rules disagreed")
    return data, path


def normalized(rows, audit):
    means = np.stack([row.mean(axis=0) for row in rows])

    def statistic(data, original):
        v = original[7]
        witness = 4*data[:len(MODELS)]/v**2
        audit_k = (sum(original[i]*original[j] for i, j in GLUE["MATCHINGS"])-original[6])/v**2
        return np.r_[v, audit_k, witness, [witness[a]-witness[b] for a, b in CONTRASTS.values()]]

    target = statistic(means.mean(axis=0), audit.mean(axis=0))
    variance = np.zeros_like(target)
    for group, other, swapped in ((means, audit, False), (audit, means, True)):
        deletion = []
        for i in range(len(group)):
            value = np.delete(group, i, axis=0).mean(axis=0)
            fixed = other.mean(axis=0)
            deletion.append(statistic(fixed, value) if swapped else statistic(value, fixed))
        deletion = np.array(deletion)
        variance += (len(group)-1)*np.mean((deletion-deletion.mean(axis=0))**2, axis=0)
    keys = ("native_V", "independent_native_K_over_V_squared", *MODELS, *CONTRASTS)
    return {key: {"value": float(x), "replica_se": float(s)} for key, x, s in zip(keys, target, np.sqrt(variance))}


def selected(row, start):
    return row[np.arange(len(row)), start + row[:, 7].astype(int)]


def case(binary, digest, side, kept, burn, replicas, workers):
    audit, audit_source = GLUE["_audit"]("torus", side)
    rows, paths = zip(*workers.map(lambda i: replica(binary, digest, side, kept, burn, i), range(replicas)))
    data = np.concatenate(rows)

    def per_replica(stat):
        return SCALAR["_simple"]([np.mean(stat(row)) for row in rows])

    cases = []
    for j, (child, axis, color) in enumerate(FACES):
        cases.append({
            "index": j, "child": child, "axis": axis, "local_face": "high", "free_corner_coordinate": color,
            "chosen_frequency": per_replica(lambda r: r[:, 7] == j),
            "training_I_one": per_replica(lambda r: r[:, 8+j]/4),
            "first_heldout_I_one": per_replica(lambda r: r[:, 12+j]),
            "heldout_I_switch_same_amplitude": per_replica(lambda r: r[:, 12+j] != r[:, 31+j]),
        })
    return {
        "L": side, "boundary": "torus", "replicas": replicas, "kept_per_chain": kept, "burn": burn,
        "source_digest": digest, "audit_replicas": len(audit), "audit_input": str(audit_source.relative_to(HERE.parent / "output")),
        "root": {
            "first_heldout_D_positive": per_replica(lambda r: r[:, 6] > 0),
            "first_heldout_D_mean": per_replica(lambda r: r[:, 6]),
            "first_heldout_D_min": int(data[:, 6].min()),
            "training_D_positive": per_replica(lambda r: r[:, 30]/4),
            "scalar_first_attempt_acceptance": per_replica(lambda r: r[:, 16] == 1),
            "fixed_face_first_attempt_acceptance": per_replica(lambda r: r[:, 17] == 1),
            "feedback_face_first_attempt_acceptance": per_replica(lambda r: r[:, 18] == 1),
            "fixed_face_final_I_one": per_replica(lambda r: r[:, 19]),
            "feedback_face_final_I_one": per_replica(lambda r: r[:, 20]),
            "feedback_face_training_I_one": per_replica(lambda r: selected(r, 8)/4),
            "feedback_face_first_heldout_I_one": per_replica(lambda r: selected(r, 12)),
            "feedback_face_heldout_I_switch_same_amplitude": per_replica(lambda r: selected(r, 12) != selected(r, 31)),
            "feedback_face_changed_accepted_graph_index_vs_fixed": per_replica(lambda r: r[:, 17] != r[:, 18]),
            "fixed_face_changed_accepted_graph_index_vs_scalar": per_replica(lambda r: r[:, 17] != r[:, 16]),
            "feedback_face_changed_accepted_graph_index_vs_scalar": per_replica(lambda r: r[:, 18] != r[:, 16]),
            "candidate": cases,
        },
        "witness_over_native_V_squared": normalized(rows, audit),
        "positive_witness_draws": dict(zip(MODELS, map(int, (data[:, :len(MODELS)] > 0).sum(axis=0)))),
        "mean_open_edge_fraction": dict(zip(MODELS, map(float, data[:, 24:30].sum(axis=0)/data[:, 23].sum()))),
        "largest_exact_interface_horizon": int(data[:, 21].max()),
        "nonempty_exact_interface_draws": int(data[:, 22].sum()),
        "raw": [str(path.relative_to(HERE.parent / "output")) for path in paths],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", nargs="+", type=int, choices=(4, 8), default=(8, 4))
    parser.add_argument("--burn", type=int, default=512)
    parser.add_argument("--kept", type=int, help="draws per replica; defaults 2048 at L8 and 1024 at L4")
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
        "comparison": "All models share four independently seeded native spin chains at every retained amplitude. All root-only variants inherit the same scalar cap-one child model, and the unchanged crossing group is independently sampled by its complete exact FK law. The all-zero comparison also turns off descendant caps. Root-only variants share a production proposal/coin queue for paired error estimates.",
        "fixed_face": "Candidate zero is frozen before any data. On the high face of its marked child, ell is parity of the chosen free sign coordinate over sites, restricted to generators supplied by that child. At corners the fourth sign is eliminated, so the functional on a color-three edge follows the free-coordinate substitution.",
        "feedback": "For each fixed native amplitude, draw four independent no-source proposals from the inherited children and original interface. Choose the face maximizing h times (4-h), where h is the number of hits ell(N) nonzero. Independently break ties uniformly. A separate production stream then generates the reported draws. The first two production proposals are always recorded regardless of acceptance for the same-amplitude switch diagnostic.",
        "one_sidedness": "If N is the kernel of summed group rows, I=dim ell(N) is the augmented rank increment. The face rejection probability accepts with probability 2^(I-1). D-I=dim(N intersect ker ell) increases as group spans grow. Descendant penalties are also increasing; conditioning on the independently frozen face, the modified law is the original tilted by a decreasing factor. Native positive association therefore provides a one-sided comparison of conditional expectations of the increasing four-window witness.",
        "normalization": "Four times the original four-window indicator mass divided by the square of the original variance from an independent pair audit. Errors are whole-replica jackknife estimates with a separate variance contribution from that audit. The numerical results have finite-chain and sampling error.",
        "validation": "1024 deterministic randomized small GF(2) matrices compared bundled face-subspace diagnostics against every individually augmented rank. Every production and calibration augmented rank calculation also checks full ordinary rank against the underlying tree.",
        "size": [],
    }
    if options.output.exists():
        earlier = json.loads(options.output.read_text())
        if earlier["format"] == FORMAT:
            report["size"] = earlier["size"]
    with ThreadPoolExecutor(max_workers=options.workers) as workers:
        for side in options.side:
            kept = options.kept if options.kept is not None else (2048 if side == 8 else 1024)
            measured = case(binary, digest, side, kept, options.burn, options.replicas, workers)
            report["size"] = sorted([row for row in report["size"] if row["L"] != side] + [measured], key=lambda r: r["L"])
            SCALAR["write"](options.output, report)
            print(f"L{side}: {measured['witness_over_native_V_squared']}", flush=True)


if __name__ == "__main__":
    main()
