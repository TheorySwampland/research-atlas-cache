# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Exact corner-only four-window feasibility for aligned u=(1,1,3,3)."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-wire-joint"
OUT = HERE.parent / "output" / "rank-wire-joint-result.json"
FORMAT = "rank-wire-joint/1"
MODELS = ("native", "full", "root_only")
COLS = 14
FIELDS = 45


def build():
    own = HERE / "rank-wire-joint.cpp"
    sampler = (HERE / "rank-corner-source.cpp").read_text().rsplit("\nint main(", 1)[0]
    path = (HERE / "rank-color-wire.cpp").read_text().rsplit("\nint main(", 1)[0]
    old = (HERE / "rank-wire-scale.cpp").read_text()
    start, stop = old.index("class ScaleQuotient"), old.index("// A source-free")
    quotient = "namespace wire_scale {\nusing RowSupport = std::array<int, 4>;\n"+old[start:stop]+"}\n"
    libraries = {"rank-color-wire-sampler.inc": sampler, "rank-wire-joint-path.inc": path,
                 "rank-wire-joint-quotient.inc": quotient}
    payload = (own.read_bytes() + (HERE / "rank-glue.cpp").read_bytes()
               + (HERE / "rank-magnetic-extension-source.inc").read_bytes())
    digest = sha256(payload+b"".join(s.encode() for s in libraries.values())).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-wire-joint"
    if not binary.exists():
        for name, vale in libraries.items():
            (folder / name).write_text(vale)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder),
                        str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def validate(rows, length):
    if rows.shape != (length, FIELDS) or not np.isfinite(rows).all() or rows.min() < -1e-12:
        raise ValueError("invalid four-window record")
    for model in range(len(MODELS)):
        j = model*COLS
        if np.any(rows[:, j+2] > np.min(rows[:, j:j+2], axis=1)+1e-12):
            raise ValueError("joint endpoint mass exceeded a single charge")
        if np.any(rows[:, j+8] > np.min(rows[:, j+6:j+8], axis=1)+1e-12):
            raise ValueError("original-window joint endpoint mass exceeded a single charge")


def run(binary, digest, side, index, length, n, orbit, tag):
    keys = [f"{FORMAT}:L{side}:{tag}:{index}:{role}" for role in range(6)]
    seeds = [int.from_bytes(sha256(key.encode()).digest()[:8], "big") for key in keys]
    burn = 512 if side == 8 else 768
    path = RAW / f"L{side}-{tag}-{index:02}-{length}-{n}-{orbit}-{digest}.npz"
    if path.exists():
        with np.load(path, allow_pickle=False) as archive:
            rows = archive["rows"]
            metadata = json.loads(archive["metadata"].item())
    else:
        pending = path.with_suffix(".bin")
        start = perf_counter()
        subprocess.run(tuple(map(str, (binary, side, *seeds, burn, length, n, orbit, pending))), check=True)
        rows = np.fromfile(pending, dtype="=f8").reshape(length, FIELDS)
        validate(rows, length)
        metadata = {"file": path.name, "seeds": seeds, "amplitudes": length, "burn": burn,
                    "paths_per_amplitude": n, "window_members": orbit, "wall_seconds": perf_counter()-start}
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, rows=rows, metadata=json.dumps(metadata))
        save.replace(path)
        pending.unlink()
        print(f"{path.name} {metadata['wall_seconds']:.2f}s", flush=True)
    validate(rows, length)
    return rows, metadata


def ratio(x, y):
    return float(x/y) if y > 0 else None


def metrics(m, v):
    scale = v**2
    out = {
        "holdout_native_variance": m[42], "native_eligible_corner_count": m[44],
        "native_Bu_over_unrestricted_u": ratio(m[0], m[10]),
        "native_Bv_over_unrestricted_v": ratio(m[1], m[11]),
        "native_unrestricted_u_over_V2": m[10]/scale,
        "native_unrestricted_v_over_V2": m[11]/scale,
        "native_unrestricted_K_over_V2": 4*m[11]/scale,
        "native_W_over_V2_from_unrestricted_charges": (m[10]+m[11])/scale,
    }
    for i, model in enumerate(MODELS):
        j = COLS*i
        for k, name in enumerate(("Bu", "Bv", "J")):
            out[f"{model}_{name}"] = m[j+k]
            out[f"{model}_{name}_over_V2"] = m[j+k]/scale
            out[f"{model}_{name}_identity_over_V2"] = m[j+k+6]/scale
            out[f"{model}_{name}_ESS_fraction"] = ratio(m[j+k]**2, m[j+k+3])
        out[f"{model}_J_over_own_Bv"] = ratio(m[j+2], m[j+1])
        out[f"{model}_J_over_native_Bu"] = ratio(m[j+2], m[0])
        out[f"{model}_J_over_native_Bu_identity"] = ratio(m[j+8], m[6])
        out[f"{model}_J_over_native_J"] = ratio(m[j+2], m[2])
        out[f"{model}_positive_J_fraction"] = m[j+9]
        out[f"{model}_corner_endpoint_mass"] = m[j+13]
        out[f"{model}_read_seconds"] = m[j+12]
    out["full_minus_root_J_over_V2"] = (m[16]-m[30])/scale
    out["full_minus_root_J_over_native_Bu"] = ratio(m[16]-m[30], m[0])
    out["full_minus_root_J_identity_over_native_Bu"] = ratio(m[22]-m[36], m[6])
    return out


def summarize(data, v, native_k):
    rows = np.stack([r.mean(axis=0) for r, _ in data])
    m = rows.mean(axis=0)
    stats = metrics(m, v)
    leave = [metrics(np.delete(rows, i, axis=0).mean(axis=0), v) for i in range(len(rows))]
    estimates = {}
    paths = sum(meta["amplitudes"]*meta["paths_per_amplitude"] for _, meta in data)
    for name, value in stats.items():
        values = [r[name] for r in leave]
        se = None
        if all(x is not None for x in values):
            a = np.array(values)
            se = float(np.sqrt((len(a)-1)*np.mean((a-a.mean())**2)))
        estimates[name] = {"value": value, "se": se}
    differences = np.concatenate([r[:, 16]-r[:, 30] for r, _ in data])
    ess = {f"{s}_{x}": (value*paths if (value := stats[f"{s}_{x}_ESS_fraction"]) is not None else None)
           for s in MODELS for x in ("Bu", "Bv", "J")}
    return {
        "amplitudes": sum(len(r) for r, _ in data), "paths": paths,
        "native_variance_independent": v, "native_K_over_V2_independent": native_k,
        "chains": [meta for _, meta in data],
        "max_exact_CFTP_horizon": int(max(np.max(r[:, 43]) for r, _ in data)),
        "effective_proposal_counts_before_serial_correlation": ess,
        "paired_J_absolute_amplitude_ESS": ratio(np.abs(differences).sum()**2, np.square(differences).sum()),
        "estimates": estimates,
    }


def original_reference():
    d = json.loads((HERE.parent / "output" / "rank-direction-result.json").read_text())
    out = {c["L"]: (c["estimates"]["native_V"]["value"],
                    c["estimates"]["independent_native_K_over_V_squared"]["value"]) for c in d["cases"]}
    audit = json.loads((HERE.parent / "output" / "hadamard-contact-result.json").read_text())
    c = next(r for r in audit["cases"] if r["L"] == 32 and r["boundary"] == "torus")
    out[32] = c["estimates"]["native_V"]["value"], c["estimates"]["native_K_over_V_squared"]["value"]
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--orbit", type=int, default=16)
    parser.add_argument("--proposals", type=int, default=2)
    parser.add_argument("--tag", default="heldout")
    parser.add_argument("--cases", nargs="+", default=("8:6:96", "16:6:48"), help="L:chains:steps")
    args = parser.parse_args()
    if not 1 <= args.workers <= 2:
        parser.error("use one or two workers")
    binary, digest = build()
    references = original_reference()
    previous = json.loads(OUT.read_text()) if OUT.exists() else {}
    cases = previous.get("cases", {})
    if "u=(1,1,2,2)" in previous.get("endpoint_charge", "") and "pilot" in cases:
        cases["unaligned_pilot"] = cases.pop("pilot")
    for side, old_case in cases.get("unaligned_pilot", {}).items():
        old_case["native_variance_independent"] = references[int(side)][0]
    group = cases.setdefault(args.tag, {})
    for spec in args.cases:
        side, chains, steps = map(int, spec.split(":"))
        if chains < 2:
            parser.error("at least two independent chains required")
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            jobs = [pool.submit(run, binary, digest, side, i, steps, args.proposals, args.orbit, args.tag)
                    for i in range(chains)]
            group[str(side)] = summarize([job.result() for job in jobs], *references[side])
        OUT.write_text(json.dumps({
            "format": FORMAT,
            "beta": 0.221654626,
            "endpoint_charge": "The original four specified windows use aligned u=(1,1,3,3) and v=(1,2,3,4). This assignment was selected by the exact corner-row identity before examining any aligned estimates. All endpoints must be true corners of amplitude one. The archived unaligned_pilot used u=(1,1,2,2).",
            "reader": "Reduce each endpoint in the full physical corner quotient after collapsing open monochrome components. On true corners, v+u is the same color composite at x2 and x4. J is exact u feasibility with equality of those two composite labels. Check each hash match by exact quotient signatures and validate against the general two-charge read.",
            "graphs": "Native sign-compatible edges are redrawn at the same original amplitudes as the two exact wired paths. The full path starts from independent monochrome FK and scans widths 4 through L. Root-only omits earlier sweeps and shares the initial graph and final per-color random tapes.",
            "one_attempt": "The exact native one-attempt return rate of the fully wired auxiliary is E_native[J]/E_native[Bu]. The two modification rates use their own joint numerators and the same unmodified denominator.",
            "calibration": "On the native graphs also read unrestricted u and v with their original amplitudes. Their ensemble means equal W-K/4 and K/4 for the specified pairing. Fix independent native V for all normalized masses.",
            "errors": "Paired whole-chain jackknife. All ratios are ratios of ensemble means. Source ESS measures weight concentration before serial correlation.",
            "cases": cases,
        }, indent=2) + "\n")
        print(f"L{side} {args.tag} saved", flush=True)


if __name__ == "__main__":
    main()
