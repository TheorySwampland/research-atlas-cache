# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Test a root rank compensation after quotienting available unit plaquettes."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-local"
OUTPUT = HERE.parent / "output" / "rank-local-result.json"
SCALAR = runpy.run_path(str(HERE / "rank-cap-run.py"))
GLUE = SCALAR["GLUE"]
FORMAT = "rank-local/1"
WIDTH = 29
MODELS = ("native", "zero_root", "scalar_root", "plaquette_quotient_positive", "plaquette_quotient_median")
CONTRASTS = {"scalar_minus_zero_root": (2, 1), "quotient_positive_minus_zero_root": (3, 1),
             "quotient_median_minus_zero_root": (4, 1), "quotient_median_minus_positive": (4, 3)}


def build():
    source = HERE / "rank-local.cpp"
    dependencies = (source, HERE / "rank-cap.cpp", HERE / "rank-glue.cpp")
    digest = sha256(b"".join(path.read_bytes() for path in dependencies)).hexdigest()[:14]
    binary = RAW / f"rank-local-{digest}"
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
    ingredients += [f"{FORMAT}:torus:{side}:{i}:{j}" for j in range(3)]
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
            "seed_order": ["native0", "native1", "native2", "native3", "training", "root_proposals", "native_bonds"],
            "seeds": seeds, "source_digest": digest, "burn": burn, "kept": kept,
        }))
        pending.replace(path)
        buffer.replace(folder / f"{name}.bin")
    if data.shape != (kept, WIDTH) or not np.isfinite(data).all() or np.any(data < 0):
        raise ArithmeticError(f"invalid sample in {path}")
    if np.any(data[:, 5] > data[:, 6]) or np.any(data[:, 7] != np.maximum(1, np.median(data[:, 23:28], axis=1))):
        raise ArithmeticError("unexpected local-basis rank or training threshold")
    for full, rem in ((8, 9), (10, 11), (15, 16), (17, 18), (19, 20)):
        if np.any(data[:, rem] > data[:, full]) or np.any(data[:, full]-data[:, rem] > data[:, 5]):
            raise ArithmeticError("unexpected overlap decomposition")
    for k, active in enumerate((data[:, 8] > 0, data[:, 9] > 0, data[:, 9] >= data[:, 7])):
        if np.any(active & ((data[:, 12+k] != 1) | (data[:, 2+k] != data[:, 1]))):
            raise ArithmeticError("an active first proposal was rejected")
    return data, path


def summarize(target, deletions, names):
    var = sum((len(samples)-1)*np.mean((samples-samples.mean(axis=0))**2, axis=0) for samples in deletions)
    return {key: {"value": float(x), "replica_se": float(s)} for key, x, s in zip(names, target, np.sqrt(var))}


def normalized(rows, audit):
    means = np.stack([row.mean(axis=0) for row in rows])

    def statistic(data, original):
        v = original[7]
        witness = 4*data[:len(MODELS)]/v**2
        audit_k = (sum(original[i]*original[j] for i, j in GLUE["MATCHINGS"])-original[6])/v**2
        return np.r_[v, audit_k, witness, [witness[a]-witness[b] for a, b in CONTRASTS.values()]]

    target = statistic(means.mean(axis=0), audit.mean(axis=0))
    deletions = [np.array([statistic(np.delete(means, i, axis=0).mean(axis=0), audit.mean(axis=0)) for i in range(len(means))]),
                 np.array([statistic(means.mean(axis=0), np.delete(audit, i, axis=0).mean(axis=0)) for i in range(len(audit))])]
    return summarize(target, deletions, ("native_V", "independent_native_K_over_V_squared", *MODELS, *CONTRASTS))


def marked_comparison(rows):
    names = ("D", "Drem", "D_minus_Drem", "local_space_rank", "D_positive", "Drem_positive", "Drem_at_least_training_median")

    def collect(row):
        full, rem = row[:, 8], row[:, 9]
        factors = np.stack((full, rem, full-rem, row[:, 5], full > 0, rem > 0, rem >= row[:, 7]), axis=1)
        weight = row[:, 1]
        return np.r_[len(row), weight.sum(), factors.sum(axis=0), weight @ factors]

    stats = np.stack([collect(row) for row in rows])
    unmarked = len(names)+2

    def statistic(sums):
        n, w = sums[:2]
        if w <= 0:
            raise ArithmeticError("no positive four-window witness for marked statistics")
        plain = sums[2:unmarked]/n
        marked = sums[unmarked:]/w
        return np.r_[plain, marked, marked-plain]

    keys = tuple(f"{k}_{name}" for k in ("unmarked", "marked", "marked_minus_unmarked") for name in names)
    value = statistic(stats.sum(axis=0))
    deleted = np.array([statistic(np.delete(stats, i, axis=0).sum(axis=0)) for i in range(len(stats))])
    return summarize(value, [deleted], keys)


def case(binary, digest, side, kept, burn, replicas, workers):
    audit, audit_source = GLUE["_audit"]("torus", side)
    rows, paths = zip(*workers.map(lambda i: replica(binary, digest, side, kept, burn, i), range(replicas)))
    data = np.concatenate(rows)

    def per_replica(stat):
        return SCALAR["_simple"]([np.mean(stat(row)) for row in rows])

    def production(j, threshold):
        return {
            "first_attempt_acceptance": per_replica(lambda r: r[:, 12+j] == 1),
            "accepted_mean_D": per_replica(lambda r: r[:, 15+2*j]),
            "accepted_mean_Drem": per_replica(lambda r: r[:, 16+2*j]),
            "accepted_active": per_replica(lambda r: threshold(r, 15+2*j)),
        }

    return {
        "L": side, "boundary": "torus", "replicas": replicas, "kept_per_chain": kept, "burn": burn,
        "source_digest": digest, "audit_replicas": len(audit), "audit_input": str(audit_source.relative_to(HERE.parent / "output")),
        "root": {
            "eligible_cross_child_plaquettes": per_replica(lambda r: r[:, 6]),
            "dim_Lloc": per_replica(lambda r: r[:, 5]),
            "first_D_min": int(data[:, 8].min()),
            "first_Drem_min": int(data[:, 9].min()),
            "training_median_threshold": per_replica(lambda r: r[:, 7]),
            "training_median_threshold_histogram": {str(k): int((data[:, 7] == k).sum()) for k in np.unique(data[:, 7]).astype(int)},
            "training_D_mean": per_replica(lambda r: r[:, 28]/5),
            "training_Drem_mean": per_replica(lambda r: r[:, 23:28]),
            "scalar_switch_at_same_amplitude": per_replica(lambda r: (r[:, 8] > 0) != (r[:, 10] > 0)),
            "quotient_positive_switch_at_same_amplitude": per_replica(lambda r: (r[:, 9] > 0) != (r[:, 11] > 0)),
            "quotient_median_switch_at_same_amplitude": per_replica(lambda r: (r[:, 9] >= r[:, 7]) != (r[:, 11] >= r[:, 7])),
            "median_changed_accepted_graph_index_vs_positive": per_replica(lambda r: r[:, 14] != r[:, 13]),
            "scalar": production(0, lambda r, col: r[:, col] > 0),
            "positive": production(1, lambda r, col: r[:, col+1] > 0),
            "median": production(2, lambda r, col: r[:, col+1] >= r[:, 7]),
        },
        "marked_versus_unmarked_first_proposal": marked_comparison(rows),
        "witness_over_native_V_squared": normalized(rows, audit),
        "positive_witness_draws": dict(zip(MODELS, map(int, (data[:, :len(MODELS)] > 0).sum(axis=0)))),
        "largest_exact_interface_horizon": int(data[:, 21].max()),
        "nonempty_exact_interface_draws": int(data[:, 22].sum()),
        "raw": [str(path.relative_to(HERE.parent / "output")) for path in paths],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", nargs="+", type=int, choices=(4, 8), default=(8, 4))
    parser.add_argument("--burn", type=int, default=512)
    parser.add_argument("--kept", type=int, help="draws per replica; defaults 1536 at L8 and 1024 at L4")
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
        "comparison": "All variants share four native spin replicas at each retained amplitude. Zero root, scalar root, and both quotient variants inherit the same scalar cap-one descendants and the same original root crossing law. They share the root proposal/coin queue for paired differences.",
        "fixed_subspace": "A lifted root edge uses independent coordinates for the child groups and for the root crossing group. At each site the local fourth corner coordinate is eliminated. For each unit plaquette meeting more than one child, and each color nonzero at every corner, add its four-edge lifted tuple to Lloc. Periodic plaquettes are included. Some available plaquette tuples are zero or dependent.",
        "residual": "Drem=rank(Wop+Lloc)-rank(Lloc)-rank(Wsum). Every quotient rank checks 0 <= Drem <= D. The unit threshold restores 2^(Drem>0). The adaptive threshold m=max(1,median of five independent no-source Drem proposals) is frozen at fixed amplitude and restores 2^(Drem>=m). Production accepts with probability 2^(I-1).",
        "one_sidedness": "The discarded exponent is dim(N intersect Lloc)+Drem-1[Drem>=m] for each frozen positive integer m. Both terms increase with added edges, so the conditional modified law is the original law tilted by a decreasing factor. Native positive association bounds the increasing four-window span witness from above.",
        "marked_comparison": "The first held-out root proposal is used twice. Its unmarked statistics use unit weight. The marked statistics use its nonnegative original four-window witness as a weight. This describes the geometry contributing to the source signal and plays no role in calibration.",
        "normalization": "Four times the original four-window indicator mass in units of native variance squared, with the variance from an independent pair audit. All quoted errors use whole-replica jackknife; numerical values have finite-chain and sampling error.",
        "validation": "On the periodic four-cube with a single available color, removing the final edge of a seam square gives no overlap, closing it gives D=1 and Drem=0, and a winding loop gives D=Drem=1. Every generated plaquette is checked to sum to zero in the common site basis.",
        "size": [],
    }
    if options.output.exists():
        earlier = json.loads(options.output.read_text())
        if earlier["format"] == FORMAT:
            report["size"] = earlier["size"]
    with ThreadPoolExecutor(max_workers=options.workers) as workers:
        for side in options.side:
            kept = options.kept if options.kept is not None else (1536 if side == 8 else 1024)
            measured = case(binary, digest, side, kept, options.burn, options.replicas, workers)
            report["size"] = sorted([row for row in report["size"] if row["L"] != side] + [measured], key=lambda r: r["L"])
            SCALAR["write"](options.output, report)
            print(f"L{side}: {measured['witness_over_native_V_squared']}", flush=True)


if __name__ == "__main__":
    main()
