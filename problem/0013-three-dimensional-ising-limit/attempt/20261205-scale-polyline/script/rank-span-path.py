# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Carry physically sampled split-coset changes through the saved L16 path."""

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
RAW = OUTPUT / "raw" / "rank-span-path"
OLD_RAW = OUTPUT / "raw" / "rank-window-span"
POOL_RAW = OUTPUT / "raw" / "rank-wire-pool"
OUT = OUTPUT / "rank-span-path-result.json"
COLS = 18
TAIL = 3*COLS
FIELDS = TAIL+12


def library(name):
    return (HERE / name).read_text().rsplit("\nint main(", 1)[0]


def build():
    own = HERE / "rank-span-path.cpp"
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
    }
    payload = (own.read_bytes()+(HERE / "rank-glue.cpp").read_bytes()
               +(HERE / "rank-magnetic-extension-source.inc").read_bytes())
    digest = sha256(payload+b"".join(s.encode() for s in libraries.values())).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-span-path"
    if not binary.exists():
        for name, source in libraries.items():
            (folder / name).write_text(source)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder),
                        str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def validate(rows, old, length, plain=None, prefix=None):
    if rows.shape != (length, FIELDS) or not np.isfinite(rows).all() or rows.min() < -1e-12:
        raise ValueError("invalid split path data")
    overlap = min(len(old), length)
    baseline = old[:length, 0] if plain is None else plain[:length, 104]
    np.testing.assert_allclose(rows[:, 2*COLS], baseline, atol=1e-12, rtol=1e-10)
    np.testing.assert_allclose(rows[:overlap, TAIL], old[:overlap, 32], atol=1e-12, rtol=1e-10)
    np.testing.assert_allclose(rows[:overlap, TAIL+6], old[:overlap, 1], atol=1e-12, rtol=1e-10)
    np.testing.assert_allclose(rows[:, 0], rows[:, 1], atol=1e-12, rtol=1e-10)
    if prefix is not None:
        np.testing.assert_array_equal(rows[:len(prefix)], prefix)
    return (float(np.max(np.abs(rows[:, 2*COLS]-baseline))),
            float(np.max(np.abs(rows[:overlap, TAIL]-old[:overlap, 32]))))


def replay(binary, digest, chain, limit, archive=None, prior=None):
    length = min(limit, chain["amplitudes"]) if archive is None else archive["amplitudes"]
    key = Path(chain["file"]).stem
    path = RAW / f"{key}-path-{length}-{digest}.npz"
    with np.load(OLD_RAW / chain["file"], allow_pickle=False) as saved:
        old = saved["rows"]
    plain = prefix = None
    if archive is not None:
        with np.load(POOL_RAW / archive["file"], allow_pickle=False) as saved:
            plain = saved["rows"]
        with np.load(RAW / prior["file"], allow_pickle=False) as saved:
            prefix = saved["rows"]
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
        plain_error, split_error = validate(rows, old, length, plain, prefix)
        meta = dict(chain, file=path.name, reference=chain["file"], amplitudes=length,
                    wall_seconds=perf_counter()-start, largest_plain_replay_error=plain_error,
                    largest_split_analytic_replay_error=split_error)
        if archive is not None:
            meta.update(full_plain_reference=archive["file"], exact_split_prefix_reference=prior["file"],
                        exact_split_prefix_amplitudes=len(prefix))
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, rows=rows, metadata=json.dumps(meta))
        save.replace(path)
        pending.unlink()
        print(f"{path.name} {meta['wall_seconds']:.2f}s", flush=True)
    validate(rows, old, length, plain, prefix)
    return rows, meta


def ratio(a, b):
    return float(a/b) if b > 0 else None


def metrics(m, v):
    scale = v*v
    out = {}
    for k, b in enumerate((4, 8, 16)):
        i = k*COLS
        for j, name in enumerate(("C_plain", "A_pre", "A_analytic", "A_realized")):
            out[f"w{b}_{name}_X_over_V2"] = m[i+j]/scale
            out[f"w{b}_{name}_ESS_fraction"] = ratio(m[i+j]**2, m[i+j+4])
        for label, j, l in (("A_pre_minus_C", 1, 0), ("A_realized_minus_C", 3, 0),
                            ("A_realized_minus_pre", 3, 1), ("A_analytic_minus_pre", 2, 1),
                            ("A_realized_minus_analytic", 3, 2)):
            out[f"w{b}_{label}_over_V2"] = (m[i+j]-m[i+l])/scale
        for j, name in enumerate(("added_reserve", "dropped_reserve", "A_pre_C_symmetric_difference",
                                  "A_realized_C_symmetric_difference", "active_reserve", "A_selected_dimension",
                                  "A_rest", "A_rank1_fraction", "A_rank2_fraction", "A_changed_fraction"), 8):
            out[f"w{b}_{name}"] = m[i+j] if name != "A_rest" else m[i+j]/scale
    i = 2*COLS
    out["w16_B_analytic_X_over_V2"] = m[TAIL]/scale
    out["w16_B_realized_X_over_V2"] = m[TAIL+1]/scale
    out["w16_B_analytic_ESS_fraction"] = ratio(m[TAIL]**2, m[TAIL+2])
    out["w16_B_realized_ESS_fraction"] = ratio(m[TAIL+1]**2, m[TAIL+3])
    for j, name in enumerate(("B_added_reserve", "B_dropped_reserve", "B_rest",
                             "B_selected_dimension", "A_B_symmetric_difference", "B_changed_fraction"), 4):
        out[f"w16_{name}"] = m[TAIL+j] if name != "B_rest" else m[TAIL+j]/scale
    for label, a, b in (
        ("A_realized_minus_B_realized", i+3, TAIL+1), ("A_analytic_minus_B_analytic", i+2, TAIL),
        ("B_realized_minus_C", TAIL+1, i), ("B_analytic_minus_C", TAIL, i),
        ("B_realized_minus_analytic", TAIL+1, TAIL),
    ):
        out[f"w16_{label}_over_V2"] = (m[a]-m[b])/scale
        out[f"w16_{label}_relative"] = ratio(m[a]-m[b], m[b])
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
    def paired(realized):
        j = int(realized)
        delta = np.concatenate([r[:, 2*COLS+2+j]-r[:, TAIL+j] for r, _ in data])
        positive = int(np.count_nonzero(delta > 1e-15))
        negative = int(np.count_nonzero(delta < -1e-15))
        return {
            "positive": positive, "negative": negative, "tied_within_1e_15": len(delta)-positive-negative,
            "signed_ESS": ratio(delta.sum()**2, np.square(delta).sum()),
            "absolute_ESS": ratio(np.abs(delta).sum()**2, np.square(delta).sum()),
        }

    return {
        "amplitudes": sum(len(r) for r, _ in data), "paths": paths,
        "native_variance_independent": v, "chains": [meta for _, meta in data],
        "largest_plain_replay_error": max(meta["largest_plain_replay_error"] for _, meta in data),
        "largest_split_analytic_replay_error": max(meta["largest_split_analytic_replay_error"] for _, meta in data),
        "max_exact_CFTP_horizon": int(max(np.max(r[:, TAIL+10]) for r, _ in data)),
        "effective_proposal_counts_before_serial_correlation":
            {k.removesuffix("_ESS_fraction"): val*paths if val is not None else None
             for k, val in stats.items() if k.endswith("_ESS_fraction")},
        "A_minus_B_paired_amplitude_diagnostics": paired(True),
        "A_minus_B_analytic_amplitude_diagnostics": paired(False),
        "estimates": estimates,
    }


def archive_jobs(pool, binary, digest, chains, prior):
    full = json.loads((OUTPUT / "rank-wire-pool-result.json").read_text())["cases"]["replay"]["16"]["chains"]
    by_seed = {tuple(item["seeds"]): item for item in full}
    previous = {tuple(item["seeds"]): item for item in prior}
    if len(chains) != 6 or len(by_seed) != 6 or len(previous) != 6:
        raise ValueError("archive continuation expects all six existing chains")
    jobs = []
    for chain in chains:
        seed = tuple(chain["seeds"])
        archive, prefix = by_seed[seed], previous[seed]
        if archive["amplitudes"] != 48 or chain["amplitudes"] != 16 or prefix["amplitudes"] != 16:
            raise ValueError("archive continuation expects exactly 16 archived prefix and 48 total positions")
        for key in ("burn", "paths_per_amplitude"):
            if len({x[key] for x in (chain, archive, prefix)}) != 1:
                raise ValueError(f"saved {key} disagree on the same tape")
        jobs.append(pool.submit(replay, binary, digest, chain, 48, archive, prefix))
    return jobs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--limit", type=int, default=16)
    parser.add_argument("--chains", type=int)
    parser.add_argument("--tag", default="replay")
    parser.add_argument("--exhaust-archive", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.workers <= 2 or (args.chains is not None and args.chains < 2) or args.limit < 1:
        parser.error("use at most two workers, at least two replayed chains, and a positive prefix length")
    binary, digest = build()
    old = json.loads((OUTPUT / "rank-window-span-result.json").read_text())["cases"]["replay"]
    cases = json.loads(OUT.read_text())["cases"] if OUT.exists() else {}
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        if args.exhaust_archive:
            if args.chains is not None or args.limit != 16:
                parser.error("archive continuation uses all saved chains and positions")
            jobs = archive_jobs(pool, binary, digest, old["chains"], cases["replay"]["chains"])
        else:
            jobs = [pool.submit(replay, binary, digest, chain, args.limit) for chain in old["chains"][:args.chains]]
        data = [job.result() for job in jobs]
    if args.exhaust_archive:
        for start, stop, tag, note in (
            (0, 16, "archive_prefix_01_16", "Exact recheck of the previously reported prefix."),
            (16, 48, "archive_suffix_17_48", "Disjoint positions on the same six chains. Chain dependence carries across the prefix and suffix."),
            (0, 48, "archive_pooled_01_48", "Exploratory after the prefix result was examined. Delete whole chains across all 48 positions."),
        ):
            segment = [(rows[start:stop], dict(meta, amplitudes=stop-start, positions=[start+1, stop]))
                       for rows, meta in data]
            result = summarize(segment, old)
            cases[tag] = dict(result, positions=[start+1, stop], interpretation=note)
        saved = "archive prefix, suffix and pooled"
    else:
        cases[args.tag] = summarize(data, old)
        saved = args.tag
    OUT.write_text(json.dumps({
        "format": "rank-span-path/1",
        "cohort": "Saved L16 width-4,8,16 multiscale trajectories on six native amplitude chains. Replay both proposal paths per amplitude using original identity windows.",
        "branches": "C replays the ordinary multiscale graph. A resamples the fixed last-color x-reserve after widths 4,8,16 and passes the realized physical edges to the next color sweeps. B uses C until the last ordinary refresh and then applies the same split-resampling rule.",
        "coupling": "Share initial and per-color coupling-from-the-past tapes, with the baseline master stream determining where each tape starts. Separate split coins at each width give a common shared-character uniform, a coset uniform anchored at its least reserve edge, and independent physical bond uniforms. A and B share the final split tape.",
        "split": "Choose only among the same rest-only zero span, best one-direction span, and previous restricted best two-direction span by their exact one-coset source reads. Sample the normalized character, then the conditional coset signs, then compatible physical bonds. Keep the old reserve bits only for change counts after selection.",
        "source": "Analytic means the one-coset conditional lower read for a program given its rest graph. Realized means exact original full-quotient source mass on the resulting single physical graph. C and final B's analytic source reproduce the archived uncut and best split values respectively.",
        "errors": "Paired whole-chain jackknife. ESS counts use moments before serial correlation adjustment.",
        "archive_inference": "Positions 17–48 extend the fixed policy on the same chains. The pooled 1–48 analysis is exploratory after inspecting positions 1–16.",
        "cases": cases,
    }, indent=2) + "\n")
    print(f"L16 {saved} saved", flush=True)


if __name__ == "__main__":
    main()
