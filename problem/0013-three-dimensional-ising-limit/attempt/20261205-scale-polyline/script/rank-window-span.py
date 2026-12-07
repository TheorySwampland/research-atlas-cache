# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Exact reserve-direction source response on saved L16 graphs."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "rank-window-span"
OLD_RAW = OUTPUT / "raw" / "rank-wire-pool"
OUT = OUTPUT / "rank-window-span-result.json"
FIELDS = 43
STAGES = {
    "base": (0, 25), "rest": (1, 26), "cut1": (2, 27), "cut2": (3, 28),
    "split0": (29, 33), "split1": (30, 34), "split2": (31, 35), "split_best": (32, 36),
}


def library(name):
    return (HERE / name).read_text().rsplit("\nint main(", 1)[0]


def build():
    own = HERE / "rank-window-span.cpp"
    scale = (HERE / "rank-wire-scale.cpp").read_text()
    start, stop = scale.index("class ScaleQuotient"), scale.index("// A source-free")
    quotient = "namespace wire_scale {\nusing RowSupport = std::array<int, 4>;\n"+scale[start:stop]+"}\n"
    libraries = {
        "rank-color-wire-sampler.inc": library("rank-corner-source.cpp"),
        "rank-wire-joint-path.inc": library("rank-color-wire.cpp"),
        "rank-wire-joint-quotient.inc": quotient,
        "rank-wire-pool-joint.inc": library("rank-wire-joint.cpp"),
        "rank-window-span-pool.inc": library("rank-wire-pool.cpp"),
    }
    payload = (own.read_bytes()+(HERE / "rank-glue.cpp").read_bytes()
               +(HERE / "rank-magnetic-extension-source.inc").read_bytes())
    digest = sha256(payload+b"".join(s.encode() for s in libraries.values())).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-window-span"
    if not binary.exists():
        for name, source in libraries.items():
            (folder / name).write_text(source)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder),
                        str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def validate(rows, reference, length):
    if rows.shape != (length, FIELDS) or not np.isfinite(rows).all() or rows.min() < -1e-12:
        raise ValueError("invalid window-span replay")
    old = reference[:length, 104]
    np.testing.assert_allclose(rows[:, 0], old, atol=1e-12, rtol=1e-10)
    np.testing.assert_allclose(rows[:, 3]-rows[:, 1], rows[:, 4]+rows[:, 5], atol=1e-12)
    for a, b in ((1, 0), (1, 2), (2, 3), (2, 30), (3, 31), (29, 32), (30, 32), (31, 32)):
        if np.any(rows[:, a] > rows[:, b]+1e-12):
            raise ValueError("span or split-coset enclosure failed")
    return float(np.max(np.abs(rows[:, 0]-old)))


def replay(binary, digest, chain, limit):
    length = min(limit, chain["amplitudes"])
    key = Path(chain["reference"]).stem
    path = RAW / f"{key}-window-span-{length}-{digest}.npz"
    with np.load(OLD_RAW / chain["file"], allow_pickle=False) as saved:
        reference = saved["rows"]
    if path.exists():
        with np.load(path, allow_pickle=False) as archive:
            rows = archive["rows"]
            meta = json.loads(archive["metadata"].item())
    else:
        pending = path.with_suffix(".bin")
        start = perf_counter()
        args = (binary, *chain["seeds"], chain["burn"], length, chain["paths_per_amplitude"], pending)
        subprocess.run(tuple(map(str, args)), check=True)
        rows = np.fromfile(pending, dtype="=f8").reshape(length, FIELDS)
        error = validate(rows, reference, length)
        meta = dict(chain, file=path.name, reference=chain["file"], amplitudes=length,
                    wall_seconds=perf_counter()-start, largest_uncut_replay_error=error)
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, rows=rows, metadata=json.dumps(meta))
        save.replace(path)
        pending.unlink()
        print(f"{path.name} {meta['wall_seconds']:.2f}s", flush=True)
    validate(rows, reference, length)
    return rows, meta


def ratio(x, y):
    return float(x/y) if y > 0 else None


def metrics(m, v):
    scale = v*v
    loss = m[0]-m[1]
    out = {"removed_X_over_V2": loss/scale, "removed_fraction_of_uncut": ratio(loss, m[0])}
    for name, (x, x2) in STAGES.items():
        out[f"{name}_X_over_V2"] = m[x]/scale
        out[f"{name}_X"] = m[x]
        out[f"{name}_ESS_fraction"] = ratio(m[x]**2, m[x2])
        if name in ("base", "rest"):
            continue
        added, net = m[x]-m[1], m[x]-m[0]
        out[f"{name}_restored_X_over_V2"] = added/scale
        out[f"{name}_restored_fraction_of_removed"] = ratio(added, loss)
        out[f"{name}_net_X_over_V2"] = net/scale
        out[f"{name}_net_fraction_of_uncut"] = ratio(net, m[0])
    for a, b in (("cut2", "cut1"), ("split1", "split0"), ("split2", "split0"),
                 ("split2", "split1"), ("split_best", "split0"), ("split2", "cut2")):
        gain = m[STAGES[a][0]]-m[STAGES[b][0]]
        out[f"{a}_minus_{b}_over_V2"] = gain/scale
        out[f"{a}_minus_{b}_over_removed"] = ratio(gain, loss)
    for j, name in enumerate(("direct", "indirect", "c_total", "c_indirect"), 4):
        out[f"cut2_{name}_over_V2"] = m[j]/scale
        out[f"cut2_{name}_fraction_of_gain"] = ratio(m[j], m[3]-m[1])
    out.update(zip((
        "active_reserve_bonds", "zero_direction_bonds", "nonzero_physical_directions",
        "largest_physical_group_bonds", "cut1_retained_nonzero_bonds", "cut2_retained_nonzero_bonds",
        "candidate_pairs", "distinct_evaluated_spans", "cut2_dim2_fraction", "cut2_c_physical_fraction",
        "saved_open_reserve_bonds", "individual_directions_with_positive_source",
        "rest_only_search_and_split_seconds", "missing_targets_with_a_physical_pair",
        "cut2_positive_c_indirect_fraction", "cut2_beats_cut1_fraction",
    ), m[8:24]))
    out.update(zip(("split_best_dim0_fraction", "split_best_from_cut1_fraction",
                    "split_best_from_cut2_fraction", "split0_populated_cosets",
                    "split1_populated_cosets", "split2_populated_cosets"), m[37:43]))
    return out


def summarize(data, old):
    v = old["native_variance_independent"]
    rows = np.stack([r.mean(axis=0) for r, _ in data])
    stats = metrics(rows.mean(axis=0), v)
    leave = [metrics(np.delete(rows, i, axis=0).mean(axis=0), v) for i in range(len(rows))]
    estimates = {}
    for name, value in stats.items():
        a = [r[name] for r in leave]
        se = None
        if all(x is not None for x in a):
            z = np.array(a)
            se = float(np.sqrt((len(z)-1)*np.mean((z-z.mean())**2)))
        estimates[name] = {"value": value, "se": se}
    paths = sum(q["amplitudes"]*q["paths_per_amplitude"] for _, q in data)
    return {
        "amplitudes": sum(len(r) for r, _ in data), "paths": paths,
        "native_variance_independent": v,
        "chains": [meta for _, meta in data],
        "largest_uncut_replay_error": max(q["largest_uncut_replay_error"] for _, q in data),
        "max_exact_CFTP_horizon": int(max(np.max(r[:, 24]) for r, _ in data)),
        "effective_proposal_counts_before_serial_correlation":
            {name: stats[f"{name}_ESS_fraction"]*paths for name in STAGES
             if stats[f"{name}_ESS_fraction"] is not None},
        "estimates": estimates,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--limit", type=int, default=16)
    parser.add_argument("--chains", type=int)
    parser.add_argument("--tag", default="replay")
    args = parser.parse_args()
    if not 1 <= args.workers <= 2 or (args.chains is not None and args.chains < 2) or args.limit < 1:
        parser.error("use at most two workers, at least two replayed chains, and a positive prefix length")
    binary, digest = build()
    old = json.loads((OUTPUT / "rank-wire-pool-result.json").read_text())["cases"]["replay"]["16"]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        jobs = [pool.submit(replay, binary, digest, chain, args.limit) for chain in old["chains"][:args.chains]]
        result = summarize([job.result() for job in jobs], old)
    cases = json.loads(OUT.read_text())["cases"] if OUT.exists() else {}
    cases[args.tag] = result
    OUT.write_text(json.dumps({
        "format": "rank-window-span/1",
        "cohort": "Replay the saved full wired L16 paths and original native amplitude tape. Use identity original windows throughout. Match the uncut all-active K4 against the archived original-window read at every amplitude.",
        "reserve": "All active last-color positive-x bonds with tail x=0 modulo 4. Hold every other actual bond open bit, amplitude and window fixed. Build exact quotient labels and amplitude-weighted source spectra on the rest. Program selection uses only these rest data and all eligible reserve couplings.",
        "cut_span": "Retain physical groups within the chosen subspace. Optimize the one-direction formula over every nonzero physical direction. The two-dimensional search includes all pairings of the union of the top twelve one-direction responses and twelve physical strengths, plus the best three physical pairs for each absent nonzero target from the six largest entries of each source spectrum. The target-pair score is the sum of the two one-direction responses plus theta_a theta_b H(a+b). Include the one-direction optimum as a fallback.",
        "split_cosets": "Keep every reserved physical group. Given U, write each populated nonzero coset using its own independent sign and a shared sign on U. Sum the normalized weights exactly over the shared signs. Read charges lying inside U or one populated coset. Try U=0 and the two frozen cut-span choices, plus their best rest-only value.",
        "ratios": "All reported fractional comparisons are ratios of ensemble means. Normalize X by independently frozen native V squared. Error estimates are paired leave-one-chain-out jackknife.",
        "cases": cases,
    }, indent=2) + "\n")
    print(f"L16 {args.tag} saved", flush=True)


if __name__ == "__main__":
    main()
