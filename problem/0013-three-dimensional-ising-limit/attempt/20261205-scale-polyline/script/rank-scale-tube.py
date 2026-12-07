# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Matched L16 physical tube updates on the archived homogeneous path."""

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
RAW = OUTPUT / "raw" / "rank-scale-tube"
ARCHIVE = OUTPUT / "raw" / "rank-span-path"
OUT = OUTPUT / "rank-scale-tube-result.json"
STAGE = 12
TUBE = 16
TUBE_BASE = 3*STAGE
TAIL = TUBE_BASE+3*TUBE
FIELDS = TAIL+6


def library(name):
    return (HERE / name).read_text().rsplit("\nint main(", 1)[0]


def build():
    own = HERE / "rank-scale-tube.cpp"
    scale = (HERE / "rank-wire-scale.cpp").read_text()
    start, stop = scale.index("class ScaleQuotient"), scale.index("// A source-free")
    quotient = "namespace wire_scale {\nusing RowSupport = std::array<int, 4>;\n"+scale[start:stop]+"}\n"
    libraries = {
        "rank-color-wire-sampler.inc": library("rank-corner-source.cpp"),
        "rank-wire-joint-path.inc": library("rank-color-wire.cpp"),
        "rank-wire-joint-quotient.inc": quotient,
        "rank-wire-pool-joint.inc": library("rank-wire-joint.cpp"),
        "rank-window-span-pool.inc": library("rank-wire-pool.cpp"),
        "rank-span-path-window.inc": library("rank-window-span.cpp"),
        "rank-scale-tube-path.inc": library("rank-span-path.cpp"),
    }
    payload = (own.read_bytes()+(HERE / "rank-glue.cpp").read_bytes()
               +(HERE / "rank-magnetic-extension-source.inc").read_bytes())
    digest = sha256(payload+b"".join(src.encode() for src in libraries.values())).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-scale-tube"
    if not binary.exists():
        for name, source in libraries.items():
            (folder / name).write_text(source)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder),
                        str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def validate(rows, old, length):
    if rows.shape != (length, FIELDS) or not np.isfinite(rows).all() or rows.min() < -1e-12:
        raise ValueError("invalid physical tube replay")
    error = 0.0
    for stage in range(3):
        new = rows[:, stage*STAGE+np.array([0, 1, 3, 8])]
        previous = old[:length, stage*18+np.array([0, 3, 2, 1])]
        np.testing.assert_allclose(new, previous, atol=1e-12, rtol=1e-10)
        error = max(error, float(np.max(np.abs(new-previous))))
    np.testing.assert_array_equal(rows[:, 1], rows[:, 2])
    np.testing.assert_array_equal(rows[:, 3], rows[:, 4])
    for i in (TUBE_BASE, TUBE_BASE+TUBE, TUBE_BASE+2*TUBE):
        if (np.any(rows[:, i+1]+1e-12 < rows[:, i]) or np.any(rows[:, i+2] < 0)
            or np.any(rows[:, i+9] > 16) or np.any(rows[:, i+12] > 65536)):
            raise ValueError("tube source, score or table enclosure failed")
    return error


def replay(binary, digest, chain, limit):
    length = min(limit, chain["amplitudes"]) if limit else chain["amplitudes"]
    key = Path(chain["file"]).stem
    path = RAW / f"{key}-tube-{length}-{digest}.npz"
    with np.load(ARCHIVE / chain["file"], allow_pickle=False) as saved:
        old = saved["rows"]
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
        error = validate(rows, old, length)
        meta = dict(chain, file=path.name, reference=chain["file"], amplitudes=length,
                    wall_seconds=perf_counter()-start, largest_A_C_archive_error=error)
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, rows=rows, metadata=json.dumps(meta))
        save.replace(path)
        pending.unlink()
        print(f"{path.name} {meta['wall_seconds']:.2f}s", flush=True)
    validate(rows, old, length)
    return rows, meta


def ratio(a, b):
    return float(a/b) if b > 0 else None


def metrics(m, variance):
    scale = 4/(variance*variance)
    out = {}
    for k, b in enumerate((4, 8, 16)):
        i = k*STAGE
        for j, name in enumerate(("C_realized", "A_realized", "H_realized", "A_floor", "H_floor")):
            out[f"w{b}_{name}_w"] = m[i+j]*scale
            if j < 3:
                out[f"w{b}_{name}_ESS_fraction"] = ratio(m[i+j]**2, m[i+5+j])
        out[f"w{b}_H_minus_A_realized_w"] = (m[i+2]-m[i+1])*scale
        out[f"w{b}_H_minus_A_floor_w"] = (m[i+4]-m[i+3])*scale
        out[f"w{b}_H_before_minus_A_before_w"] = (m[i+9]-m[i+8])*scale
        out[f"w{b}_H_A_bond_difference_before"] = m[i+10]
        out[f"w{b}_H_A_bond_difference_after"] = m[i+11]
    out["w16_T_realized_w"] = m[TAIL]*scale
    out["w16_T_floor_w"] = m[TAIL+1]*scale
    out["w16_T_realized_ESS_fraction"] = ratio(m[TAIL]**2, m[TAIL+2])
    out["w16_H_T_bond_difference_after"] = m[TAIL+3]
    out["w16_T_A_bond_difference_after"] = m[TAIL+4]
    for label, a, b in (("H_minus_T_realized", 2*STAGE+2, TAIL),
                        ("T_minus_A_realized", TAIL, 2*STAGE+1),
                        ("H_minus_T_floor", 2*STAGE+4, TAIL+1),
                        ("T_minus_A_floor", TAIL+1, 2*STAGE+3)):
        out[f"w16_{label}_w"] = (m[a]-m[b])*scale
    for k, name in enumerate(("H8", "H16", "T16")):
        i = TUBE_BASE+k*TUBE
        for j, key in enumerate(("rest", "union_floor", "selected_score")):
            out[f"{name}_{key}_w"] = m[i+j]*scale
        out[f"{name}_share_score_fraction_of_tube_gain"] = ratio(m[i+2], m[i+1]+m[i+2]-m[i])
        out[f"{name}_selected_fraction"] = m[i+3]
        out[f"{name}_support_tubes_given_selection"] = ratio(m[i+4], m[i+3])
        out[f"{name}_eligible_repeated_charges"] = m[i+5]
        out[f"{name}_odd_tubes_given_selection"] = ratio(m[i+6], m[i+3])
        names = ("nonempty_tubes", "active_reserve", "max_tube_edges", "max_groups", "total_terms",
                 "max_terms", "added_bonds", "dropped_bonds", "tube_seconds")
        out.update((f"{name}_{key}", m[i+j]) for j, key in enumerate(names, 7))
    return out


def summarize(data, old):
    variance = old["native_variance_independent"]
    means = np.stack([r.mean(axis=0) for r, _ in data])
    stats = metrics(means.mean(axis=0), variance)
    leave = [metrics(np.delete(means, i, axis=0).mean(axis=0), variance) for i in range(len(means))]
    estimates = {}
    for name, val in stats.items():
        a = [r[name] for r in leave]
        se = None
        if all(x is not None for x in a):
            a = np.array(a)
            se = float(np.sqrt((len(a)-1)*np.mean((a-a.mean())**2)))
        estimates[name] = {"value": val, "se": se}
    paths = sum(meta["amplitudes"]*meta["paths_per_amplitude"] for _, meta in data)
    amplitude_rows = np.concatenate([r for r, _ in data])
    def paired(columns):
        out = {}
        for name, a, b in columns:
            d = amplitude_rows[:, a]-amplitude_rows[:, b]
            pos, neg = int(np.count_nonzero(d > 1e-15)), int(np.count_nonzero(d < -1e-15))
            out[name] = {"positive": pos, "negative": neg, "tied": len(d)-pos-neg,
                         "signed_ESS": ratio(d.sum()**2, np.square(d).sum()),
                         "absolute_ESS": ratio(np.abs(d).sum()**2, np.square(d).sum())}
        return out

    pairs = paired((("H_minus_A", 2*STAGE+2, 2*STAGE+1),
                    ("H_minus_T", 2*STAGE+2, TAIL), ("T_minus_A", TAIL, 2*STAGE+1)))
    floor_pairs = paired((("H_minus_A", 2*STAGE+4, 2*STAGE+3),
                          ("H_minus_T", 2*STAGE+4, TAIL+1), ("T_minus_A", TAIL+1, 2*STAGE+3)))
    floor_ess = {}
    for name, index in (("w8_A_floor", STAGE+3), ("w8_H_floor", STAGE+4),
                        ("w16_A_floor", 2*STAGE+3), ("w16_H_floor", 2*STAGE+4), ("w16_T_floor", TAIL+1)):
        x = amplitude_rows[:, index]
        floor_ess[name] = ratio(x.sum()**2, np.square(x).sum())
    largest = {}
    for k, name in enumerate(("H8", "H16", "T16")):
        i = TUBE_BASE+k*TUBE
        largest[name] = float(max(np.max(r[:, i+12]) for r, _ in data))
    return {
        "amplitudes": sum(len(r) for r, _ in data), "paths": paths,
        "native_variance_independent": variance, "chains": [meta for _, meta in data],
        "largest_A_C_archive_error": max(meta["largest_A_C_archive_error"] for _, meta in data),
        "max_exact_CFTP_horizon": int(max(np.max(r[:, TAIL+5]) for r, _ in data)),
        "largest_amplitude_average_of_per_path_max_tube_terms": largest,
        "effective_proposal_counts_before_serial_correlation":
            {k.removesuffix("_ESS_fraction"): val*paths if val is not None else None
             for k, val in stats.items() if k.endswith("_ESS_fraction")},
        "floor_effective_amplitude_counts_before_serial_correlation": floor_ess,
        "paired_amplitude_diagnostics": pairs,
        "paired_floor_amplitude_diagnostics": floor_pairs,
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
    old = json.loads((OUTPUT / "rank-span-path-result.json").read_text())["cases"]["archive_pooled_01_48"]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        jobs = [pool.submit(replay, binary, digest, chain, args.limit) for chain in old["chains"][:args.chains]]
        result = summarize([job.result() for job in jobs], old)
    cases = json.loads(OUT.read_text())["cases"] if OUT.exists() else {}
    cases[args.tag] = result
    OUT.write_text(json.dumps({
        "format": "rank-scale-tube/1",
        "cohort": "Archived L16 periodic amplitudes, both physical paths per amplitude and original identity windows. The timing subset is a prefix of these same tapes. The homogeneous A and plain C replay is validated at all three widths.",
        "branches": "H equals homogeneous A through width 4. At width 8 H resamples aligned 8×2×2 physical x-tubes with local charge parity zero. At width 16 H resamples 16×2×2 tubes sharing one selected charge when available. The root-only tube branch T follows A through width 8 and uses the same root tube rule. Each usual four-color refresh starts from the branch's reached physical graphs. A, H and T change physical FK interactions on the same geometry. The current same-column construction uses a different current law.",
        "predeclared_selector": "On the rest graph, score nonzero charges supported by at least two root tubes using F_d times the shared tanh response minus the independent-tube direct union response. Choose the highest strictly positive score, ties by stable charge label. Leave local parity zero at width 8 and when every root score is zero.",
        "analytic_floor": "The direct-union floor allocates each physical charge once using one-tube availability. Add the positive selected shared-charge excess at the root. Floor is a conditional lower read for the sampled physical tube law. Realized w uses the full exact physical source after opening reserve bonds.",
        "physical_sampler": "Combine identical charges only inside each tube using tanh of the sum of their couplings. At the root condition independent tube charge bits to even XOR, then sample each tube high-temperature mask at its required charge. Expand grouped parity to all physical edges by suffix parity weights. Open selected odd edges and fill even edges independently with tanh J. Zero-column loops open with probability 1−exp(−2J).",
        "tapes": "Ordinary CFTP tapes follow the archived plain C master. Old A receives the archived split tapes. Independent tube tapes are keyed by physical tube and reserve edge; H and T share the root tape.",
        "normalization": "w=4X/V² with archived independent native V. Paired whole-chain jackknife. Signed and absolute ESS for contrasts use amplitude means and precede serial-correlation adjustment.",
        "cases": cases,
    }, indent=2) + "\n")
    print(f"L16 {args.tag} saved", flush=True)


if __name__ == "__main__":
    main()
