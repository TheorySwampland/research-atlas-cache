# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Paired physical wire scans at widths 4, 8, 16, and 32 on the L32 torus."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-wire-scale"
OUT = HERE.parent / "output" / "rank-wire-scale-result.json"
FORMAT = "rank-wire-scale/1"
FIELDS = 124
COLS = 17
STATES = ("initial", "width4", "width8", "width16", "width32", "root_only", "native")


def replace_once(source, before, after):
    if source.count(before) != 1:
        raise ValueError("shared source reader layout changed")
    return source.replace(before, after)


def source_reader(old):
    src = old.replace("namespace magnetic_extension", "namespace scale_readout")
    before = """            for (const int u : edge) {
                active[u] = true;
                joint.join(edge[0], u);
            }
            rows.push_back(edge);
        }

        std::vector<int> label"""
    after = """            rows.push_back(edge);
        }
        std::vector<bool> protect(4*n);
        for (int site = 0; site < n; ++site) {
            if (at[site].empty()) continue;
            for (int c = 0; c < 4; ++c) if (r[site][c]) protect[color.root(c*n+site)] = true;
        }
        wire_scale::peel(rows, protect);
        for (const auto& edge : rows) for (const int u : edge) {
            active[u] = true;
            joint.join(edge[0], u);
        }

        std::vector<int> label"""
    src = replace_once(src, before, after)
    before = """        Relations rel(4*n);
        for (const auto& edge : rows) {
            const int label = group[joint.root(edge[0])];
            if (label >= 0 && useful[label]) rel.add(Sparse(edge.begin(), edge.end()));
        }
        std::vector<unsigned> support"""
    after = """        std::vector<wire_scale::RowSupport> useful_rows;
        for (const auto& edge : rows) {
            const int label = group[joint.root(edge[0])];
            if (label >= 0 && useful[label]) useful_rows.push_back(edge);
        }
        wire_scale::ScaleQuotient rel(4*n, useful_rows);
        std::vector<unsigned> support"""
    src = replace_once(src, before, after)
    src = replace_once(src, "            pair_sum(candidates, item, answer);",
                       "            mark_signature_classes(candidates, item, support);\n"
                       "            pair_sum(candidates, item, answer);")
    src = replace_once(src, "        Word hash = 0;", "        Word hash = 0;\n"
                       "        std::array<Word, 16> pair_key{};\n"
                       "        std::array<unsigned, 4> only{};\n"
                       "        unsigned occupied = 0;")
    start = src.index("    static bool pair_possible")
    end = src.rindex("};\n\n} // namespace scale_readout")
    return src[:start]+(HERE / "rank-wire-scale-pair.inc").read_text()+src[end:]


def build():
    own = HERE / "rank-wire-scale.cpp"
    sampler = (HERE / "rank-corner-source.cpp").read_text().rsplit("\nint main(", 1)[0]
    path = (HERE / "rank-color-wire.cpp").read_text().rsplit("\nint main(", 1)[0]
    original = (HERE / "rank-magnetic-extension-source.inc").read_text()
    source = source_reader(original)
    libraries = {"rank-color-wire-sampler.inc": sampler, "rank-wire-scale-path.inc": path,
                 "rank-wire-scale-source.inc": source}
    payload = own.read_bytes()+(HERE / "rank-glue.cpp").read_bytes()+original.encode()
    digest = sha256(payload+b"".join(s.encode() for s in libraries.values())).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-wire-scale"
    if not binary.exists():
        for name, value in libraries.items():
            (folder / name).write_text(value)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder),
                        str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def validate(rows, length):
    if rows.shape != (length, FIELDS) or not np.isfinite(rows).all() or np.min(rows[:, :119]) < -1e-12:
        raise ValueError("invalid proposal data")
    for i in range(len(STATES)):
        c = COLS*i
        if np.any(rows[:, c+5:c+7] > rows[:, c+7:c+9]+1e-12):
            raise ValueError("ordinary connection escaped affine quotient")


def run(binary, digest, index, length, n, burn, tag):
    keys = [f"{FORMAT}:L32:{tag}:{index}:{role}" for role in range(6)]
    seeds = [int.from_bytes(sha256(key.encode()).digest()[:8], "big") for key in keys]
    path = RAW / f"L32-{tag}-{index:02}-{length}-{n}-{burn}-{digest}.npz"
    if path.exists():
        with np.load(path, allow_pickle=False) as archive:
            rows = archive["rows"]
            metadata = json.loads(archive["metadata"].item())
    else:
        pending = path.with_suffix(".bin")
        start = perf_counter()
        subprocess.run(tuple(map(str, (binary, *seeds, burn, length, n, pending))), check=True)
        rows = np.fromfile(pending, dtype="=f8").reshape(length, FIELDS)
        validate(rows, length)
        metadata = {"file": path.name, "seeds": seeds, "amplitudes": length, "burn": burn,
                    "paths_per_amplitude": n, "wall_seconds": perf_counter()-start}
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, rows=rows, metadata=json.dumps(metadata))
        save.replace(path)
        pending.unlink()
        print(f"{path.name} {metadata['wall_seconds']:.2f}s", flush=True)
    validate(rows, length)
    return rows, metadata


def ratio(x, y):
    return float(x/y) if y > 0 else None


def metrics(m, v, native_ref):
    factor = 4/v**2
    out = {"native_spin_q_l": m[119], "native_spin_q_2l": m[120],
           "native_spin_q_2l_over_l": ratio(m[120], m[119]),
           "holdout_native_window_variance": m[121], "eligible_edges": m[123]}
    for i, name in enumerate(STATES):
        c = COLS*i
        out.update({
            f"{name}_mean_X": m[c],
            f"{name}_K_over_V2": factor*m[c],
            f"{name}_identity_K_over_V2": factor*m[c+3],
            f"{name}_source_ESS_fraction": ratio(m[c]**2, m[c+1]),
            f"{name}_identity_source_ESS_fraction": ratio(m[c+3]**2, m[c+4]),
            f"{name}_positive_source_fraction": m[c+2],
            f"{name}_share_of_native_reference": ratio(factor*m[c], native_ref),
            f"{name}_wire_pairs": m[c+9],
            f"{name}_distant_pairs": m[c+10],
            f"{name}_cross_child_pairs": m[c+11],
            f"{name}_wire_groups": m[c+12],
            f"{name}_open_edge_fraction": ratio(m[c+13], m[123]),
        })
        for tag, offset in (("monochrome", 5), ("affine", 7)):
            short, long = m[c+offset:c+offset+2]
            out[f"{name}_{tag}_q_l"] = short
            out[f"{name}_{tag}_q_2l"] = long
            out[f"{name}_{tag}_q_2l_over_native_spin_l"] = ratio(long, m[119])
            out[f"{name}_{tag}_q_2l_over_same_l"] = ratio(long, short)
    for a, b in ((1, 0), (2, 1), (3, 2), (4, 3), (4, 5), (4, 0), (5, 0)):
        label = f"{STATES[a]}_minus_{STATES[b]}"
        ca, cb = COLS*a, COLS*b
        out[f"{label}_K_over_V2"] = factor*(m[ca]-m[cb])
        out[f"{label}_identity_K_over_V2"] = factor*(m[ca+3]-m[cb+3])
        out[f"{label}_relative_K"] = ratio(m[ca]-m[cb], m[cb])
        for tag, i in (("monochrome", 6), ("affine", 8)):
            out[f"{label}_{tag}_q_2l_over_native_spin_l"] = ratio(m[ca+i]-m[cb+i], m[119])
            a_ratio, b_ratio = ratio(m[ca+i], m[ca+i-1]), ratio(m[cb+i], m[cb+i-1])
            out[f"{label}_{tag}_q_2l_over_same_l"] = None if a_ratio is None or b_ratio is None else a_ratio-b_ratio
    return out


def summarize(data, v, native_ref):
    rows = np.stack([r.mean(axis=0) for r, _ in data])
    m = rows.mean(axis=0)
    stats = metrics(m, v, native_ref)
    leave = [metrics(np.delete(rows, i, axis=0).mean(axis=0), v, native_ref) for i in range(len(rows))]
    estimates = {}
    paths = sum(meta["amplitudes"]*meta["paths_per_amplitude"] for _, meta in data)
    for name, value in stats.items():
        lst = [r[name] for r in leave]
        se = None
        if all(x is not None for x in lst):
            a = np.array(lst)
            se = float(np.sqrt((len(a)-1)*np.mean((a-a.mean())**2)))
        estimates[name] = {"value": value, "se": se}
    timings = m[:119].reshape(len(STATES), COLS)[:, 14:17]
    ess = {}
    for name in STATES:
        q = stats[f"{name}_source_ESS_fraction"]
        ess[name] = None if q is None else paths*q
    paired = {}
    for i, j in ((4, 3), (4, 5)):
        by_chain = [r[:, COLS*i]-r[:, COLS*j] for r, _ in data]
        differences = np.concatenate(by_chain)
        absolute = np.abs(differences)
        numerator, second = absolute.sum(), np.square(differences).sum()
        paired[f"{STATES[i]}_minus_{STATES[j]}"] = {
            "absolute_amplitude_ESS_before_serial_correlation": ratio(numerator*numerator, second),
            "signed_amplitude_ESS_before_serial_correlation": ratio(differences.sum()**2, second),
            "positive_amplitudes": int(np.count_nonzero(differences > 0)),
            "negative_amplitudes": int(np.count_nonzero(differences < 0)),
            "largest_chain_share_of_absolute_difference":
                ratio(max(np.abs(r).sum() for r in by_chain), numerator),
        }
    return {
        "L": 32, "widths": [4, 8, 16, 32],
        "amplitudes": sum(len(r) for r, _ in data), "paths": paths,
        "native_variance_independent": v, "native_K_over_V2_independent": native_ref,
        "chains": [meta for _, meta in data],
        "max_exact_CFTP_horizon": int(max(np.max(r[:, 122]) for r, _ in data)),
        "timing_seconds_per_amplitude": {name: dict(zip(("sample", "four_source", "axial"), values))
                                        for name, values in zip(STATES, timings)},
        "source_effective_path_count_before_serial_correlation": ess,
        "paired_four_source_diagnostics": paired,
        "estimates": estimates,
    }


def reference():
    audit = json.loads((HERE.parent / "output" / "hadamard-contact-result.json").read_text())
    row = next(r for r in audit["cases"] if r["L"] == 32 and r["boundary"] == "torus")
    e = row["estimates"]
    return e["native_V"]["value"], e["native_K_over_V_squared"]["value"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--chains", type=int, default=12)
    parser.add_argument("--steps", type=int, default=16)
    parser.add_argument("--proposals", type=int, default=1)
    parser.add_argument("--burn", type=int, default=768)
    parser.add_argument("--tag", default="heldout")
    args = parser.parse_args()
    if args.chains < 2 or not 1 <= args.workers <= 4:
        parser.error("need at least two separate chains and at most four workers")
    binary, digest = build()
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        jobs = [pool.submit(run, binary, digest, i, args.steps, args.proposals, args.burn, args.tag)
                for i in range(args.chains)]
        result = summarize([job.result() for job in jobs], *reference())
    cases = json.loads(OUT.read_text())["cases"] if OUT.exists() else {}
    cases[args.tag] = result
    OUT.write_text(json.dumps({
        "format": FORMAT,
        "beta": 0.221654626,
        "law": "Start with independent exact monochrome q=2 FK at genuine native amplitudes. At each width 4, 8, 16 and 32 refresh colors 0 through 3. Two corners wire a refreshed color when they share a width-b box and the three other physical monochrome components. Sample by exact bond CFTP on that quotient. Carry only physical open edges forward.",
        "control": "The root-only branch shares the entire initial graph and the final per-color random tapes. The final update rule is identical on both branches, with wires chosen from that branch's reached physical graphs.",
        "four_source": "Exact orbit sum with the original member stored separately. Peel corner rows incident to unprotected degree-one roots. Aggregate equal affine signatures within each color. Index pairs by required agreement on coordinates shared by exactly two colors. Verify matched pairs with exact reduced signatures.",
        "axial": "Compute exact physical-color connectivity and full corner-affine same-color membership at displacements 4 and 8, averaged over colors, positions and positive axes, with the two original amplitudes as weights. Every fingerprint match is checked by exact signatures. Primary ratios divide modified q(8) by native original spin q(4). Secondary ratios divide ensemble means from the same path at the two distances.",
        "normalization": "Fixed independent native variance and K/V^2 reference from the width-32 torus Hadamard audit. Fresh native spin variance and native same-amplitude ES source and two-point measurements serve as calibrations.",
        "errors": "Paired whole-chain jackknife. Source path ESS measures weight concentration before serial correlation.",
        "cases": cases,
    }, indent=2) + "\n")
    print(f"L32 {args.tag} saved", flush=True)


if __name__ == "__main__":
    main()
