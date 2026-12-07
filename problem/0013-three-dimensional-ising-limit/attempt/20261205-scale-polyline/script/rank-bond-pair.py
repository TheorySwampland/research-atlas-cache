# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Matched two-bond ordinary and four-corner Gibbs scans of the last color."""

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
RAW = OUTPUT / "raw" / "rank-bond-pair"
OLD_RAW = OUTPUT / "raw" / "rank-wire-pool"
OUT = OUTPUT / "rank-bond-pair-result.json"
FIELDS = 36


def library(name):
    return (HERE / name).read_text().rsplit("\nint main(", 1)[0]


def build():
    own = HERE / "rank-bond-pair.cpp"
    scale = (HERE / "rank-wire-scale.cpp").read_text()
    start, stop = scale.index("class ScaleQuotient"), scale.index("// A source-free")
    quotient = "namespace wire_scale {\nusing RowSupport = std::array<int, 4>;\n"+scale[start:stop]+"}\n"
    libraries = {
        "rank-color-wire-sampler.inc": library("rank-corner-source.cpp"),
        "rank-wire-joint-path.inc": library("rank-color-wire.cpp"),
        "rank-wire-joint-quotient.inc": quotient,
        "rank-wire-pool-joint.inc": library("rank-wire-joint.cpp"),
        "rank-bond-pair-pool.inc": library("rank-wire-pool.cpp"),
    }
    payload = (own.read_bytes()+(HERE / "rank-glue.cpp").read_bytes()
               +(HERE / "rank-magnetic-extension-source.inc").read_bytes())
    digest = sha256(payload+b"".join(s.encode() for s in libraries.values())).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-bond-pair"
    if not binary.exists():
        for name, source in libraries.items():
            (folder / name).write_text(source)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder),
                        str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def validate(rows, reference, length, cap):
    if rows.shape != (length, FIELDS) or not np.isfinite(rows).all() or rows.min() < -1e-12:
        raise ValueError("invalid pair-update record")
    old = reference[:length, [98, 99, 104, 105]]
    np.testing.assert_allclose(rows[:, :4], old, atol=1e-12, rtol=1e-10)
    if np.any(rows[:, 8:12] > rows[:, 16:20]+1e-12):
        raise ValueError("paired source ordering failed")
    if np.any(rows[:, 29] > cap) or np.any(rows[:, 30] > rows[:, 29]):
        raise ValueError("inconsistent pair scan counts")
    return float(np.max(np.abs(rows[:, :4]-old)))


def replay(binary, digest, side, chain, limit, cap):
    length = min(limit, chain["amplitudes"]) if limit else chain["amplitudes"]
    key = Path(chain["reference"]).stem
    path = RAW / f"{key}-bond-pair-{length}-{cap}-{digest}.npz"
    with np.load(OLD_RAW / chain["file"], allow_pickle=False) as saved:
        reference = saved["rows"]
    if path.exists():
        with np.load(path, allow_pickle=False) as archive:
            rows = archive["rows"]
            meta = json.loads(archive["metadata"].item())
    else:
        pending = path.with_suffix(".bin")
        start = perf_counter()
        args = (binary, side, *chain["seeds"], chain["burn"], length, chain["paths_per_amplitude"], cap, pending)
        subprocess.run(tuple(map(str, args)), check=True)
        rows = np.fromfile(pending, dtype="=f8").reshape(length, FIELDS)
        error = validate(rows, reference, length, cap)
        meta = dict(chain, file=path.name, reference=chain["file"], amplitudes=length, pair_cap=cap,
                    wall_seconds=perf_counter()-start, largest_before_read_replay_error=error)
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, rows=rows, metadata=json.dumps(meta))
        save.replace(path)
        pending.unlink()
        print(f"{path.name} {meta['wall_seconds']:.2f}s", flush=True)
    validate(rows, reference, length, cap)
    return np.column_stack((rows, reference[:length, 43]+reference[:length, 44])), meta


def ratio(x, y):
    return float(x/y) if y > 0 else None


def metrics(m, v):
    scale = v*v
    out = {}
    for j, name in enumerate(("before", "ordinary", "enhanced")):
        i = 8*j
        for k, source in enumerate(("K4", "M", "identity_K4", "identity_M")):
            out[f"{name}_{source}_over_V2"] = m[i+k]/scale
            out[f"{name}_{source}_ESS_fraction"] = ratio(m[i+k]**2, m[i+k+4])
        out[f"{name}_M_over_K4"] = ratio(m[i+1], m[i])
        out[f"{name}_2M_over_native_A_plus_B"] = ratio(2*m[i+1], m[36])
    for k, source in enumerate(("K4", "M", "identity_K4", "identity_M")):
        delta = m[16+k]-m[8+k]
        out[f"enhanced_minus_ordinary_{source}_over_V2"] = delta/scale
        out[f"enhanced_minus_ordinary_relative_{source}"] = ratio(delta, m[8+k])
        out[f"ordinary_minus_before_{source}_over_V2"] = (m[8+k]-m[k])/scale
    out["enhanced_minus_ordinary_K_over_V2"] = 4*out["enhanced_minus_ordinary_K4_over_V2"]
    out["enhanced_minus_ordinary_2M_over_native_A_plus_B"] = ratio(2*(m[17]-m[9]), m[36])
    names = ("true_corner_bonds", "nonzero_delta_bonds", "delta_groups", "different_triple_pair_groups",
             "available_disjoint_pairs", "selected_pairs", "different_outcome_pairs", "added_edges",
             "enhanced_one_loop_pair", "ordinary_parallel_pair", "intervention_wall_seconds")
    out.update(zip(names, m[24:35]))
    out["fraction_selected_pairs_with_changed_outcome"] = ratio(m[30], m[29])
    return out


def summarize(data, old):
    v = old["native_variance_independent"]
    rows = np.stack([r.mean(axis=0) for r, _ in data])
    m = rows.mean(axis=0)
    stats = metrics(m, v)
    leave = [metrics(np.delete(rows, i, axis=0).mean(axis=0), v) for i in range(len(rows))]
    estimates = {}
    for name, val in stats.items():
        a = [r[name] for r in leave]
        se = None
        if all(x is not None for x in a):
            a = np.array(a)
            se = float(np.sqrt((len(a)-1)*np.mean((a-a.mean())**2)))
        estimates[name] = {"value": val, "se": se}
    paths = sum(meta["amplitudes"]*meta["paths_per_amplitude"] for _, meta in data)
    k_gain = np.concatenate([r[:, 16]-r[:, 8] for r, _ in data])
    m_gain = np.concatenate([r[:, 17]-r[:, 9] for r, _ in data])
    return {
        "amplitudes": sum(len(r) for r, _ in data), "paths": paths,
        "native_variance_independent": v, "chains": [meta for _, meta in data],
        "largest_before_read_replay_error": max(meta["largest_before_read_replay_error"] for _, meta in data),
        "max_exact_CFTP_horizon": int(max(np.max(r[:, 35]) for r, _ in data)),
        "effective_proposal_counts_before_serial_correlation":
            {k.removesuffix("_ESS_fraction"): val*paths if val is not None else None
             for k, val in stats.items() if k.endswith("_ESS_fraction")},
        "positive_paired_K4_amplitudes": int(np.count_nonzero(k_gain > 1e-15)),
        "positive_paired_M_amplitudes": int(np.count_nonzero(m_gain > 1e-15)),
        "paired_K4_amplitude_ESS_before_serial_correlation": ratio(k_gain.sum()**2, np.square(k_gain).sum()),
        "paired_M_amplitude_ESS_before_serial_correlation": ratio(m_gain.sum()**2, np.square(m_gain).sum()),
        "estimates": estimates,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--sides", nargs="+", type=int, default=[16, 8])
    parser.add_argument("--limit", type=int)
    parser.add_argument("--chains", type=int)
    parser.add_argument("--cap", type=int, default=64)
    parser.add_argument("--tag", default="replay")
    args = parser.parse_args()
    if not 1 <= args.workers <= 2 or (args.chains is not None and args.chains < 2) or args.cap < 1:
        parser.error("use at most two workers, at least two replayed chains, and a positive cap")
    binary, digest = build()
    reference = json.loads((OUTPUT / "rank-wire-pool-result.json").read_text())["cases"]["replay"]
    cases = json.loads(OUT.read_text())["cases"] if OUT.exists() else {}
    group = cases.setdefault(args.tag, {})
    for side in args.sides:
        old = reference[str(side)]
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            jobs = [pool.submit(replay, binary, digest, side, chain, args.limit, args.cap)
                    for chain in old["chains"][:args.chains]]
            group[str(side)] = summarize([job.result() for job in jobs], old)
        OUT.write_text(json.dumps({
            "format": "rank-bond-pair/1",
            "cohort": "Replay native amplitudes and physical paths from the stored aligned L8 and L16 torus holdout. Before intervention, check all-active K4 and M against the saved full multiscale replay before using the data.",
            "pairs": "In last color 3, group actual true-corner edges by identical nonzero three-color component-difference lists. Within a group, pair disjoint edges from distinct unordered triple-pair classes. Selection and cap order use only frozen physical three-color components, amplitudes, and geometric edge IDs.",
            "update": "After the ordinary final-width monochrome refresh, freeze the other three physical graphs and all last-color pair wires. In each branch use the reached last-color physical graph outside the selected pair. The ordinary branch uses quotient ranks of the two edges. The enhanced branch adds their equality for that local Gibbs update. Both branches sample the exact four states using shared uniforms, selecting e's marginal then f's conditional.",
            "source": "Exact all-active original amplitude-weighted K4=sum PQ and M=sum min(P,Q)^2. Use all 16 geometry-equivalent members of the saved window orbit. Native A+B is read from the same saved amplitude tapes.",
            "errors": "Leave one independent native chain out with matched paths. ESS measures weight concentration before serial adjustment.",
            "cases": cases,
        }, indent=2) + "\n")
        print(f"L{side} {args.tag} saved", flush=True)


if __name__ == "__main__":
    main()
