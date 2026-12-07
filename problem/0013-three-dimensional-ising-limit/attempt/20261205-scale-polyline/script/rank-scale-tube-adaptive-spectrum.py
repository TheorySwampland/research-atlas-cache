# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Per-charge certificates on the original L16 homogeneous-path root rests."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "rank-scale-tube-adaptive-spectrum"
OUT = OUTPUT / "rank-scale-tube-adaptive-spectrum-result.json"
FIELDS = 17


def patch(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"unexpected source hook: {old}")
    return source.replace(old, new)


def weighted_old(source):
    source = patch(source, "class SplitLaw {",
                   "using WeightedCharges = std::map<std::vector<int>, double>;\n\nclass SplitLaw {")
    source = patch(source, "double lower(Spectrum& spectrum) const",
                   "double lower(Spectrum& spectrum, WeightedCharges* terms = nullptr) const")
    for target in ("space[u]", "labels.sum(representative,space[u])"):
        source = patch(source, f"if (mean > 0) mass += mean*spectrum.mass({target});", f"""if (mean > 0) {{
                const int charge = {target};
                const double weighted = mean*spectrum.mass(charge);
                mass += weighted;
                if (terms && weighted > 0) (*terms)[labels.signature(charge)] = weighted;
            }}""")
    source = patch(source, "const Tape& tape, bool realize = true) const",
                   "const Tape& tape, bool realize = true, WeightedCharges* terms = nullptr) const")
    return patch(source, "        if (!realize) return out;",
                 "        if (terms) law.lower(spectrum, terms);\n        if (!realize) return out;")


def weighted_tube(source):
    source = patch(source, "Spectrum& spectrum, bool share) {", """Spectrum& spectrum, bool share,
              wire_joint::Labels* labels = nullptr, span_path::WeightedCharges* terms = nullptr) {""")
    source = patch(source, "    out.rest = out.floor0 = spectrum.mass(0);",
                   "    out.rest = out.floor0 = spectrum.mass(0);\n    if (terms) (*terms)[{}] = out.rest;")
    source = patch(source, "        out.floor0 += mass*alone;",
                   "        out.floor0 += mass*alone;\n        if (terms) (*terms)[labels->signature(charge)] = mass*alone;")
    source = patch(source, "    return out;\n}\n\nstruct Result",
                   "    if (terms && out.selected) (*terms)[labels->signature(out.selected)] += out.score;\n"
                   "    return out;\n}\n\nstruct Result")
    source = patch(source, "const Tape& tape, bool realize = true) const",
                   "const Tape& tape, bool realize = true, span_path::WeightedCharges* terms = nullptr) const")
    return patch(source, "out.choice = choose(tube, spectrum, width == g.side);",
                 "out.choice = choose(tube, spectrum, width == g.side, &quotient.labels, terms);")


def build():
    adaptive = runpy.run_path(str(HERE / "rank-scale-tube-adaptive.py"))
    old_binary, old_digest = adaptive["build"]()
    includes = {p.name: p.read_text() for p in sorted(old_binary.parent.glob("*.inc"))}
    key = "rank-wire-pool-joint.inc"
    signature = "    Word fingerprint(int id) const { return hashes[id]; }"
    includes[key] = patch(includes[key], signature,
                          signature+"\n    const auto& signature(int id) const { return signatures[id]; }")
    key = "rank-scale-tube-path.inc"
    includes[key] = weighted_old(includes[key])
    key = "rank-scale-tube-adaptive-tubes.inc"
    includes[key] = weighted_tube(includes[key])
    own = HERE / "rank-scale-tube-adaptive-spectrum.cpp"
    digest = sha256(own.read_bytes()+old_digest.encode()
                    +b"".join(source.encode() for source in includes.values())).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / own.stem
    if not binary.exists():
        for name, source in includes.items():
            (folder / name).write_text(source)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder),
                        str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def validate(rows, adaptive):
    if rows.shape != (len(adaptive), FIELDS) or not np.isfinite(rows).all() or rows.min() < -1e-12:
        raise ValueError("invalid per-charge replay")
    ref = adaptive[:, [39, 55, 57, 63]]
    np.testing.assert_allclose(rows[:, [0, 1, 2, 7]], ref, atol=1e-12, rtol=1e-10)
    np.testing.assert_allclose(rows[:, 3]-rows[:, 2], rows[:, 4], atol=1e-12)
    np.testing.assert_allclose(rows[:, 3]-rows[:, 0], rows[:, 5], atol=1e-12)
    return float(max(np.max(np.abs(rows[:, [0, 1, 2, 7]]-ref)), rows[:, -1].max()))


def replay(binary, digest, chain):
    length = chain["amplitudes"]
    key = Path(chain["file"]).stem
    path = RAW / f'{key.split("-")[2]}-{length}-{digest}.npz'
    with np.load(OUTPUT / "raw" / "rank-scale-tube-adaptive" / chain["file"], allow_pickle=False) as saved:
        adaptive = saved["rows"]
    if path.exists():
        with np.load(path, allow_pickle=False) as saved:
            rows = saved["rows"]
    else:
        pending = path.with_suffix(".bin")
        args = (binary, *chain["seeds"], chain["burn"], length, chain["paths_per_amplitude"], pending)
        subprocess.run(tuple(map(str, args)), check=True)
        rows = np.fromfile(pending, dtype="=f8").reshape(length, FIELDS)
        validate(rows, adaptive)
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, rows=rows, metadata=json.dumps(chain))
        save.replace(path)
        pending.unlink()
        print(f"{path.name} verified", flush=True)
    return rows, {**chain, "file": path.name, "largest_archive_error": validate(rows, adaptive)}


def ratio(a, b):
    return float(a/b) if b > 0 else None


def measures(m, variance, paths):
    scale = 4/variance**2
    names = ("old", "tube", "whole_floor_max", "per_charge_max", "per_charge_gain_over_whole_max",
             "per_charge_gain_over_old", "per_charge_gain_over_tube", "rest")
    result = {name+"_w": m[i]*scale for i, name in enumerate(names)}
    result["relative_gain_over_whole_max"] = ratio(m[4], m[2])
    result["relative_gain_over_old"] = ratio(m[5], m[0])
    for i, j, name in ((3, 8, "per_charge_max"), (4, 9, "per_charge_gain_over_whole_max"),
                       (5, 10, "per_charge_gain_over_old")):
        result[name+"_ESS"] = ratio(paths*m[i]**2, m[j])
    result["old_winning_charges"] = m[11]
    result["tube_winning_charges"] = m[12]
    result["charge_support_overlap"] = m[13]
    result["both_win_some_charge_fraction"] = m[14]
    result["tube_wins_some_charge_fraction"] = m[15]
    return result


def summarize(data, archive):
    paths = sum(c["amplitudes"]*c["paths_per_amplitude"] for _, c in data)
    v = archive["native_variance_independent"]
    means = np.stack([rows.mean(axis=0) for rows, _ in data])
    full = measures(means.mean(axis=0), v, paths)
    leave = [measures(np.delete(means, i, axis=0).mean(axis=0), v, paths) for i in range(len(means))]
    estimates = {}
    for key, value in full.items():
        a = [m[key] for m in leave]
        se = None
        if all(x is not None for x in a):
            a = np.asarray(a)
            se = float(np.sqrt((len(a)-1)*np.mean((a-a.mean())**2)))
        estimates[key] = {"value": value, "se": se}
    rows = np.concatenate([rows for rows, _ in data])
    return {
        "amplitudes": len(rows), "paths": paths, "native_variance_independent": v,
        "chains": [c for _, c in data], "estimates": estimates,
        "amplitudes_with_positive_per_charge_gain_over_whole_max": int(np.count_nonzero(rows[:, 4] > 1e-15)),
        "amplitudes_with_positive_per_charge_gain_over_old": int(np.count_nonzero(rows[:, 5] > 1e-15)),
        "largest_archive_error": max(c["largest_archive_error"] for _, c in data),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()
    if not 1 <= args.workers <= 2:
        parser.error("use at most two workers")
    archive = json.loads((OUTPUT / "rank-scale-tube-adaptive-result.json").read_text())["cases"]["replay"]
    binary, digest = build()
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        jobs = [pool.submit(replay, binary, digest, c) for c in archive["chains"]]
        result = summarize([job.result() for job in jobs], archive)
    OUT.write_text(json.dumps({
        "format": "rank-scale-tube-adaptive-spectrum/1",
        "scope": "All saved L16 periodic A-prefix root rest graphs, with the same old split and shared tube programs. No extra random graph draw.",
        "reading": "Resolve each original source deficit as the full reduced physical F2 signature. Compare the two certified contributions for each deficit, counting its window weight only once. Keep the originally selected shared tube direction. The per-charge sum is a lower certificate on the common physical conditional and is not a sample from the physically realized adaptive branch.",
        "normalization": "w=4X/V². Paired leave-one-chain-out SE. ESS uses per-path source squares prior to serial-correlation adjustment.",
        "result": result,
    }, indent=2)+"\n")
    print("L16 per-charge root replay saved", flush=True)


if __name__ == "__main__":
    main()
