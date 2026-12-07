# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Replay the aligned corner-return cohort and pool within each physical graph."""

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
RAW = OUTPUT / "raw" / "rank-wire-pool"
OLD_RAW = OUTPUT / "raw" / "rank-wire-joint"
OUT = OUTPUT / "rank-wire-pool-result.json"
MODELS = ("native", "full", "root_only")
COLS = 53
FIELDS = 3*COLS


def build():
    own = HERE / "rank-wire-pool.cpp"
    old = (HERE / "rank-wire-scale.cpp").read_text()
    start, stop = old.index("class ScaleQuotient"), old.index("// A source-free")
    quotient = "namespace wire_scale {\nusing RowSupport = std::array<int, 4>;\n"+old[start:stop]+"}\n"
    sampler = (HERE / "rank-corner-source.cpp").read_text().rsplit("\nint main(", 1)[0]
    path = (HERE / "rank-color-wire.cpp").read_text().rsplit("\nint main(", 1)[0]
    joint = (HERE / "rank-wire-joint.cpp").read_text().rsplit("\nint main(", 1)[0]
    libraries = {"rank-color-wire-sampler.inc": sampler, "rank-wire-joint-path.inc": path,
                 "rank-wire-joint-quotient.inc": quotient, "rank-wire-pool-joint.inc": joint}
    payload = (own.read_bytes()+(HERE / "rank-glue.cpp").read_bytes()
               +(HERE / "rank-magnetic-extension-source.inc").read_bytes())
    digest = sha256(payload+b"".join(s.encode() for s in libraries.values())).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-wire-pool"
    if not binary.exists():
        for name, source in libraries.items():
            (folder / name).write_text(source)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder),
                        str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def validate(rows, reference, length):
    if rows.shape != (length, FIELDS) or not np.isfinite(rows).all() or rows.min() < -1e-12:
        raise ValueError("invalid pooling replay")
    largest = 0.0
    for model in range(len(MODELS)):
        i, j = model*COLS, model*14
        old = reference[:length, j+np.array([0, 1, 2, 6, 7, 8])]
        new = rows[:, i:i+6]
        np.testing.assert_allclose(new, old, atol=1e-12, rtol=1e-10)
        largest = max(largest, float(np.max(np.abs(new-old))))
    return largest


def replay(binary, digest, side, chain, limit):
    length = min(limit, chain["amplitudes"]) if limit else chain["amplitudes"]
    key = Path(chain["file"]).stem
    path = RAW / f"{key}-replay-{length}-{digest}.npz"
    with np.load(OLD_RAW / chain["file"], allow_pickle=False) as saved:
        reference = saved["rows"]
    if path.exists():
        with np.load(path, allow_pickle=False) as archive:
            rows = archive["rows"]
            meta = json.loads(archive["metadata"].item())
    else:
        pending = path.with_suffix(".bin")
        start = perf_counter()
        args = (binary, side, *chain["seeds"], chain["burn"], length,
                chain["paths_per_amplitude"], chain["window_members"], pending)
        subprocess.run(tuple(map(str, args)), check=True)
        rows = np.fromfile(pending, dtype="=f8").reshape(length, FIELDS)
        error = validate(rows, reference, length)
        meta = dict(chain, file=path.name, reference=chain["file"], amplitudes=length,
                    wall_seconds=perf_counter()-start, largest_replayed_corner_mass_error=error)
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, rows=rows, metadata=json.dumps(meta))
        save.replace(path)
        pending.unlink()
        print(f"{path.name} {meta['wall_seconds']:.2f}s", flush=True)
    validate(rows, reference, length)
    return rows, meta


def ratio(a, b):
    return float(a/b) if b > 0 else None


def widths(side):
    return (1, 16, 32) if side == 32 else tuple(1 << i for i in range(side.bit_length()))


def metrics(m, v, side):
    scale = v*v
    out = {}
    for model, name in enumerate(MODELS):
        i = model*COLS
        out[f"{name}_Bu_over_V2"] = m[i]/scale
        out[f"{name}_Bv_over_V2"] = m[i+1]/scale
        for b in widths(side):
            j = i+6+6*(b.bit_length()-1)
            for kind, sub in (("pooled", 0), ("anchored", 1)):
                z = m[j+sub]
                label = f"{name}_{kind}_b{b}"
                out[f"{label}_J_over_V2"] = z/scale
                out[f"{label}_J_over_native_Bu"] = ratio(z, m[0])
                out[f"{label}_J_over_own_Bv"] = ratio(z, m[i+1])
                out[f"{label}_identity_J_over_native_Bu"] = ratio(m[j+sub+4], m[3])
                out[f"{label}_delta_from_fixed_over_native_Bu"] = ratio(z-m[i+2], m[0])
                out[f"{label}_ESS_fraction"] = ratio(z*z, m[j+sub+2])
        for k, x in enumerate(("A", "B", "K4", "M")):
            out[f"{name}_active_{x}_over_V2"] = m[i+43+k]/scale
            out[f"{name}_active_{x}_identity_over_V2"] = m[i+49+k]/scale
        out[f"{name}_active_M_over_K4"] = ratio(m[i+46], m[i+45])
        out[f"{name}_active_M_identity_over_K4"] = ratio(m[i+52], m[i+51])
        out[f"{name}_active_2M_over_native_A_plus_B"] = ratio(2*m[i+46], m[43]+m[44])
        out[f"{name}_active_K4_ESS_fraction"] = ratio(m[i+45]**2, m[i+47])
        out[f"{name}_active_M_ESS_fraction"] = ratio(m[i+46]**2, m[i+48])
        out[f"{name}_active_MK4_Cauchy_ratio"] = ratio(m[i+45]**2, m[i+46]*(m[i+43]+m[i+44]-m[i+46]))
    for b in widths(side):
        j = 6+6*(b.bit_length()-1)
        for kind, sub in (("pooled", 0), ("anchored", 1)):
            label = f"full_minus_root_{kind}_b{b}"
            out[f"{label}_over_native_Bu"] = ratio(m[COLS+j+sub]-m[2*COLS+j+sub], m[0])
            out[f"{label}_identity_over_native_Bu"] = ratio(m[COLS+j+sub+4]-m[2*COLS+j+sub+4], m[3])
    out["full_minus_root_active_M_over_V2"] = (m[COLS+46]-m[2*COLS+46])/scale
    out["full_minus_root_active_K4_over_V2"] = (m[COLS+45]-m[2*COLS+45])/scale
    out["full_minus_root_active_2M_over_native_A_plus_B"] = ratio(2*(m[COLS+46]-m[2*COLS+46]), m[43]+m[44])
    out["native_active_half_A_plus_B_over_V2"] = (m[43]+m[44])/(2*scale)
    return out


def summarize(data, old, side):
    v = old["native_variance_independent"]
    rows = np.stack([r.mean(axis=0) for r, _ in data])
    m = rows.mean(axis=0)
    stats = metrics(m, v, side)
    leave = [metrics(np.delete(rows, i, axis=0).mean(axis=0), v, side) for i in range(len(rows))]
    estimates = {}
    for name, value in stats.items():
        values = [r[name] for r in leave]
        se = None
        if all(x is not None for x in values):
            a = np.array(values)
            se = float(np.sqrt((len(a)-1)*np.mean((a-a.mean())**2)))
        estimates[name] = {"value": value, "se": se}
    paths = sum(meta["amplitudes"]*meta["paths_per_amplitude"] for _, meta in data)
    ess = {name.removesuffix("_ESS_fraction"): frac*paths if frac is not None else None
           for name, frac in stats.items() if name.endswith("_ESS_fraction")}
    return {
        "amplitudes": sum(len(r) for r, _ in data), "paths": paths, "widths": widths(side),
        "active_orbit_members": [0, 5, 10, 15] if side == 32 else list(range(16)),
        "native_variance_independent": v,
        "largest_replayed_corner_mass_error": max(meta["largest_replayed_corner_mass_error"] for _, meta in data),
        "chains": [meta for _, meta in data],
        "read_seconds_per_amplitude_by_law": dict(zip(MODELS, m.reshape(3, COLS)[:, 42].tolist())),
        "effective_proposal_counts_before_serial_correlation": ess,
        "estimates": estimates,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--sides", nargs="+", type=int, default=[8, 16, 32])
    parser.add_argument("--limit", type=int)
    parser.add_argument("--chains", type=int)
    parser.add_argument("--tag", default="replay")
    args = parser.parse_args()
    if not 1 <= args.workers <= 2 or (args.chains is not None and args.chains < 2):
        parser.error("use one or two workers and at least two replayed chains")
    binary, digest = build()
    all_old = json.loads((OUTPUT / "rank-wire-joint-result.json").read_text())
    if "aligned u=(1,1,3,3)" not in all_old["endpoint_charge"]:
        raise ValueError("expected the aligned cohort")
    cases = json.loads(OUT.read_text())["cases"] if OUT.exists() else {}
    group = cases.setdefault(args.tag, {})
    for side in args.sides:
        old = all_old["cases"]["heldout"][str(side)]
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            jobs = [pool.submit(replay, binary, digest, side, chain, args.limit)
                    for chain in old["chains"][:args.chains]]
            group[str(side)] = summarize([job.result() for job in jobs], old, side)
        OUT.write_text(json.dumps({
            "format": "rank-wire-pool/1",
            "cohort": "Exact deterministic replay of the previously held-out aligned u=(1,1,3,3), v=(1,2,3,4) torus data. Every amplitude reproduces saved Bu, Bv, and J for native, full, and root-only graphs, for both the orbit average and the original member.",
            "corner_pool": "All four endpoints must be corners. Sum feasible u and v masses per dyadic endpoint-cell tuple, then sum their minima within each graph and each orbit member. Anchored keeps x1,x3 fixed by exactly grouping their common t label. The width L/2 already contains every original window in one cell.",
            "active_overlap": "Allow all active original endpoints with their amplitude weights. Let P(t) and Q(t) be the exact charges from windows 1,3 (colors 1,3) and 2,4 (colors 2,4). Compute A=sum P², B=sum Q², K4=sum PQ, M=sum min(P,Q)² in each graph before averaging. Pair fingerprint matches are checked against exact quotient signatures.",
            "ratios_and_errors": "All reported ratios use ensemble means and paired whole-chain jackknife. Source ESS is before serial correlation adjustment. K4 is the unscaled four-color mass, one fourth of native K after averaging.",
            "cases": cases,
        }, indent=2) + "\n")
        print(f"L{side} {args.tag} saved", flush=True)


if __name__ == "__main__":
    main()
