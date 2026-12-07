# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Adaptive physical reserve replay on the saved L16 torus paths."""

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
RAW = OUTPUT / "raw" / "rank-scale-tube-adaptive"
ARCHIVE = OUTPUT / "raw" / "rank-scale-tube"
OUT = OUTPUT / "rank-scale-tube-adaptive-result.json"
STAGE = 18
ROOT = 2*STAGE
TAIL = 3*STAGE
FIELDS = TAIL+15
H = FIELDS
OLD_STAGE = 12
OLD_TAIL = 84


def library(name):
    return (HERE / name).read_text().rsplit("\nint main(", 1)[0]


def insert_preparation_only(source, signature, before_draw):
    for needle in (signature, before_draw):
        if source.count(needle) != 1:
            raise ValueError(f"ambiguous preparation hook: {needle}")
    return source.replace(signature, signature.replace(") const", ", bool realize = true) const")).replace(
        before_draw, "        if (!realize) return out;\n"+before_draw)


def build():
    own = HERE / "rank-scale-tube-adaptive.cpp"
    scale = (HERE / "rank-wire-scale.cpp").read_text()
    start, stop = scale.index("class ScaleQuotient"), scale.index("// A source-free")
    quotient = "namespace wire_scale {\nusing RowSupport = std::array<int, 4>;\n"+scale[start:stop]+"}\n"
    old = insert_preparation_only(
        library("rank-span-path.cpp"),
        "const std::vector<int>& corners, const Tape& tape) const {",
        "        const auto legal = law.compatible(direction, tape);",
    )
    tubes = insert_preparation_only(
        library("rank-scale-tube.cpp"),
        "int width, const Tape& tape) const {",
        "        std::vector<bool> parity(n);",
    )
    libraries = {
        "rank-color-wire-sampler.inc": library("rank-corner-source.cpp"),
        "rank-wire-joint-path.inc": library("rank-color-wire.cpp"),
        "rank-wire-joint-quotient.inc": quotient,
        "rank-wire-pool-joint.inc": library("rank-wire-joint.cpp"),
        "rank-window-span-pool.inc": library("rank-wire-pool.cpp"),
        "rank-span-path-window.inc": library("rank-window-span.cpp"),
        "rank-scale-tube-path.inc": old,
        "rank-scale-tube-adaptive-tubes.inc": tubes,
    }
    payload = (own.read_bytes()+(HERE / "rank-glue.cpp").read_bytes()
               +(HERE / "rank-magnetic-extension-source.inc").read_bytes())
    digest = sha256(payload+b"".join(src.encode() for src in libraries.values())).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-scale-tube-adaptive"
    if not binary.exists():
        for name, source in libraries.items():
            (folder / name).write_text(source)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder),
                        str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def validate(rows, old, length):
    if rows.shape != (length, FIELDS) or not np.isfinite(rows).all() or rows.min() < -1e-12:
        raise ValueError("invalid adaptive replay")
    errors = []
    for stage in range(3):
        new = rows[:, stage*STAGE+np.array([0, 1, 3, 5])]
        previous = old[:, stage*OLD_STAGE+np.array([0, 1, 3, 8])]
        np.testing.assert_allclose(new, previous, atol=1e-12, rtol=1e-10)
        errors.append(float(np.max(np.abs(new-previous))))
        i = stage*STAGE
        if np.any(rows[:, i+4]+1e-12 < np.maximum(rows[:, i+7], rows[:, i+8])):
            raise ValueError("average selected floor fell below a candidate")
        if np.any(rows[:, i+9]+rows[:, i+10] > 1+1e-12):
            raise ValueError("invalid strict selection and tie fractions")
    np.testing.assert_array_equal(rows[:, 1], rows[:, 2])
    np.testing.assert_array_equal(rows[:, 3], rows[:, 4])
    np.testing.assert_allclose(rows[:, STAGE+8], old[:, OLD_STAGE+4], atol=1e-12, rtol=1e-10)
    np.testing.assert_allclose(rows[:, TAIL:TAIL+3], old[:, OLD_TAIL:OLD_TAIL+3], atol=1e-12, rtol=1e-10)
    errors.append(float(np.max(np.abs(rows[:, TAIL:TAIL+3]-old[:, OLD_TAIL:OLD_TAIL+3]))))
    np.testing.assert_allclose(rows[:, TAIL+3]-rows[:, ROOT+3], rows[:, TAIL+5], atol=1e-12)
    if np.any(rows[:, TAIL+3]+1e-12 < rows[:, TAIL+1]):
        raise ValueError("average common-root max fell below the tube floor")
    return max(errors)


def replay(binary, digest, chain, limit):
    length = min(limit, chain["amplitudes"]) if limit else chain["amplitudes"]
    key = Path(chain["file"]).stem
    path = RAW / f"{key}-adaptive-{length}-{digest}.npz"
    with np.load(ARCHIVE / chain["file"], allow_pickle=False) as saved:
        old = saved["rows"][:length]
    if path.exists():
        with np.load(path, allow_pickle=False) as saved:
            rows = saved["rows"]
            meta = json.loads(saved["metadata"].item())
    else:
        pending = path.with_suffix(".bin")
        start = perf_counter()
        args = (binary, *chain["seeds"], chain["burn"], length, chain["paths_per_amplitude"], pending)
        subprocess.run(tuple(map(str, args)), check=True)
        rows = np.fromfile(pending, dtype="=f8").reshape(length, FIELDS)
        error = validate(rows, old, length)
        meta = dict(chain, file=path.name, reference=chain["file"], amplitudes=length,
                    wall_seconds=perf_counter()-start, largest_A_C_T_archive_error=error)
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, rows=rows, metadata=json.dumps(meta))
        save.replace(path)
        pending.unlink()
        print(f"chain {key.split('-')[2]}: {meta['wall_seconds']:.2f}s", flush=True)
    validate(rows, old, length)
    return np.column_stack((rows, old[:, 2*OLD_STAGE+np.array([2, 4, 7])])), meta


def ratio(a, b):
    return float(a/b) if b > 0 else None


def metrics(m, variance):
    scale = 4/(variance*variance)
    out = {}
    for k, b in enumerate((4, 8, 16)):
        i = k*STAGE
        columns = ("C_realized", "A_realized", "D_realized", "A_floor", "D_floor",
                   "A_incoming", "D_incoming", "D_old_candidate", "D_tube_candidate")
        out.update((f"w{b}_{name}_w", m[i+j]*scale) for j, name in enumerate(columns))
        out[f"w{b}_D_minus_A_realized_w"] = (m[i+2]-m[i+1])*scale
        out[f"w{b}_D_minus_A_floor_w"] = (m[i+4]-m[i+3])*scale
        out[f"w{b}_D_local_gain_over_old_w"] = (m[i+4]-m[i+7])*scale
        out[f"w{b}_D_floor_minus_incoming_w"] = (m[i+4]-m[i+6])*scale
        if b > 4:
            out[f"w{b}_D_select_tube_fraction"] = m[i+9]
            out[f"w{b}_D_select_old_fraction"] = 1-m[i+9]
            out[f"w{b}_D_tie_fraction"] = m[i+10]
        out[f"w{b}_D_A_bond_difference_before"] = m[i+11]
        out[f"w{b}_D_A_bond_difference_after"] = m[i+12]
        out[f"w{b}_D_reserve_bonds_added"] = m[i+13]
        out[f"w{b}_D_reserve_bonds_dropped"] = m[i+14]
        out[f"w{b}_D_realized_ESS_fraction"] = ratio(m[i+2]**2, m[i+16])
        out[f"w{b}_D_floor_ESS_fraction"] = ratio(m[i+4]**2, m[i+17])
    for name, i in (("T", TAIL), ("H", H)):
        out[f"w16_{name}_realized_w"] = m[i]*scale
        out[f"w16_{name}_floor_w"] = m[i+1]*scale
        out[f"w16_{name}_realized_ESS_fraction"] = ratio(m[i]**2, m[i+2])
        out[f"w16_D_minus_{name}_realized_w"] = (m[ROOT+2]-m[i])*scale
        out[f"w16_D_minus_{name}_floor_w"] = (m[ROOT+4]-m[i+1])*scale
    out["w16_A_realized_ESS_fraction"] = ratio(m[ROOT+1]**2, m[TAIL+11])
    out["w16_A_floor_ESS_fraction"] = ratio(m[ROOT+3]**2, m[TAIL+12])
    out["w16_D_minus_C_realized_w"] = (m[ROOT+2]-m[ROOT])*scale
    out["w16_D_T_bond_difference_after"] = m[TAIL+10]
    for name, i in (("old", ROOT+3), ("tube", TAIL+1), ("max", TAIL+3), ("max_minus_old", TAIL+5),
                    ("rest", TAIL+9), ("incoming", ROOT+5), ("tube_selected_max", TAIL+13)):
        out[f"common_root_{name}_w"] = m[i]*scale
    out["common_root_select_tube_fraction"] = m[TAIL+7]
    out["common_root_select_old_fraction"] = 1-m[TAIL+7]
    out["common_root_tie_fraction"] = m[TAIL+8]
    out["common_root_max_relative_gain_over_old"] = ratio(m[TAIL+5], m[ROOT+3])
    out["common_root_max_minus_incoming_w"] = (m[TAIL+3]-m[ROOT+5])*scale
    out["common_root_old_minus_incoming_w"] = (m[ROOT+3]-m[ROOT+5])*scale
    out["common_root_max_minus_rest_w"] = (m[TAIL+3]-m[TAIL+9])*scale
    out["common_root_reserve_budget_w"] = (m[ROOT+5]-m[TAIL+9])*scale
    out["common_root_reserve_budget_capture_fraction"] = ratio(m[TAIL+3]-m[TAIL+9], m[ROOT+5]-m[TAIL+9])
    out["common_root_max_ESS_fraction"] = ratio(m[TAIL+3]**2, m[TAIL+4])
    out["common_root_max_minus_old_ESS_fraction"] = ratio(m[TAIL+5]**2, m[TAIL+6])
    out["common_root_net_capture_ESS_fraction"] = ratio((m[TAIL+3]-m[ROOT+5])**2, m[TAIL+14])
    return out


def summarize(data, old):
    variance = old["native_variance_independent"]
    means = np.stack([r.mean(axis=0) for r, _ in data])
    stats = metrics(means.mean(axis=0), variance)
    leave = [metrics(np.delete(means, i, axis=0).mean(axis=0), variance) for i in range(len(means))]
    estimates = {}
    for key, value in stats.items():
        a = [r[key] for r in leave]
        se = None
        if all(x is not None for x in a):
            a = np.array(a)
            se = float(np.sqrt((len(a)-1)*np.mean((a-a.mean())**2)))
        estimates[key] = {"value": value, "se": se}
    paths = sum(meta["amplitudes"]*meta["paths_per_amplitude"] for _, meta in data)
    rows = np.concatenate([r for r, _ in data])
    contrasts = {
        "D_minus_A_realized": rows[:, ROOT+2]-rows[:, ROOT+1],
        "D_minus_T_realized": rows[:, ROOT+2]-rows[:, TAIL],
        "D_minus_H_realized": rows[:, ROOT+2]-rows[:, H],
        "D_minus_C_realized": rows[:, ROOT+2]-rows[:, ROOT],
        "D_minus_A_floor": rows[:, ROOT+4]-rows[:, ROOT+3],
        "D_minus_T_floor": rows[:, ROOT+4]-rows[:, TAIL+1],
        "D_minus_H_floor": rows[:, ROOT+4]-rows[:, H+1],
        "common_root_max_minus_old": rows[:, TAIL+5],
        "common_root_net_capture": rows[:, TAIL+3]-rows[:, ROOT+5],
    }
    paired = {}
    for key, d in contrasts.items():
        pos, neg = int(np.count_nonzero(d > 1e-15)), int(np.count_nonzero(d < -1e-15))
        paired[key] = {"positive": pos, "negative": neg, "tied": len(d)-pos-neg,
                       "signed_ESS": ratio(d.sum()**2, np.square(d).sum()),
                       "absolute_ESS": ratio(np.abs(d).sum()**2, np.square(d).sum())}
    return {
        "amplitudes": len(rows), "paths": paths, "native_variance_independent": variance,
        "chains": [meta for _, meta in data],
        "largest_A_C_T_archive_error": max(meta["largest_A_C_T_archive_error"] for _, meta in data),
        "effective_path_counts_before_serial_correlation":
            {key.removesuffix("_ESS_fraction"): value*paths if value is not None else None
             for key, value in stats.items() if key.endswith("_ESS_fraction")},
        "paired_amplitude_diagnostics": paired,
        "estimates": estimates,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--limit", type=int)
    parser.add_argument("--chains", type=int)
    parser.add_argument("--tag", default="replay")
    args = parser.parse_args()
    if not 1 <= args.workers <= 2 or (args.chains is not None and args.chains < 2) or (args.limit or 48) < 1:
        parser.error("use at most two workers and a positive saved prefix on at least two chains")
    binary, digest = build()
    old = json.loads((OUTPUT / "rank-scale-tube-result.json").read_text())["cases"]["replay"]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        jobs = [pool.submit(replay, binary, digest, chain, args.limit) for chain in old["chains"][:args.chains]]
        result = summarize([job.result() for job in jobs], old)
    cases = json.loads(OUT.read_text())["cases"] if OUT.exists() else {}
    cases[args.tag] = result
    OUT.write_text(json.dumps({
        "format": "rank-scale-tube-adaptive/1",
        "cohort": "Same saved six L16 periodic chains, 48 amplitudes per chain and two paths each. Both the policy and archive scope are frozen before replay. Original identity windows and all active endpoints.",
        "policy": "D equals A through width 4. At widths 8 and 16 form the same rest graph from the physically reached state. Evaluate both analytic conditional floors before sampling. Select the width-specific tube law only for a strict larger floor. The old split wins ties. Resample all real reserve edges in the chosen law and carry them forward.",
        "common_root": "On the untouched A prefix, evaluate the graphwise maximum of old and root tube floors before averaging over the path, amplitude or chain. Net capture subtracts the incoming physical source. Reserve capture fraction divides the increase over the rest graph by the incoming increase over that graph.",
        "controls": "A, C and T are replayed on their original tapes and checked against the saved archive. H is carried from that archive unchanged. D uses the same initial path, same per-color ordinary tapes and original reserve tapes. The final selected floor is a conditional lower read of that same physical law.",
        "normalization": "w=4X/V² with archived independent native V. Paired whole-chain jackknife. Effective counts are pre-serial diagnostics, with path squares for absolute sources and amplitude means for paired contrast signs.",
        "cases": cases,
    }, indent=2)+"\n")
    print(f"L16 adaptive {args.tag} saved", flush=True)


if __name__ == "__main__":
    main()
