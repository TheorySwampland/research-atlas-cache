# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Measure two successive hard neutral glues on the same original windows."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-port-glue"
OUT = HERE.parent / "output" / "rank-port-glue-result.json"
FORMAT = "rank-port-glue/1"
FIELDS = 36


def build():
    magnetic = runpy.run_path(str(HERE / "rank-magnetic-probe.py"))
    tree = magnetic["source_with_root_ranks"]((HERE / "rank-direction.cpp").read_text())
    core = (HERE / "rank-core.cpp").read_text().rsplit("\nint main(", 1)[0]
    core = core.replace('#include "rank-core-quantile.inc"', "")
    orbit = (HERE / "rank-magnetic-probe.cpp").read_text().rsplit("\nint main(", 1)[0]
    active = (HERE / "rank-active-kernel.cpp").read_text().rsplit("\nint main(", 1)[0]
    libraries = {"rank-magnetic-probe-tree.inc": tree, "rank-active-kernel-core.inc": core,
                 "rank-active-kernel-orbit.inc": orbit, "rank-port-glue-native.inc": active}
    own = HERE / "rank-port-glue.cpp"
    files = [own.read_bytes(), (HERE / "rank-glue.cpp").read_bytes()]
    digest = sha256(b"".join(files + [source.encode() for source in libraries.values()])).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-port-glue"
    if not binary.exists():
        for name, source in libraries.items():
            (folder / name).write_text(source)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder),
                        str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def validate(rows, length):
    if rows.shape != (length, FIELDS) or not np.isfinite(rows).all():
        raise ValueError("invalid proposal record")
    np.testing.assert_allclose(rows[:, 18]+rows[:, 19], rows[:, 8], rtol=0, atol=1e-12)


def run(binary, digest, index, length, batch, tag):
    keys = [f"{FORMAT}:L8:{tag}:{index}:{role}" for role in range(6)]
    seeds = [int.from_bytes(sha256(key.encode()).digest()[:8], "big") for key in keys]
    burn = 512
    path = RAW / f"L8-{tag}-{index:02}-{length}-{batch}-{digest}.npz"
    if path.exists():
        with np.load(path, allow_pickle=False) as archive:
            rows = archive["rows"]
            metadata = json.loads(archive["metadata"].item())
    else:
        pending = path.with_suffix(".bin")
        begin = perf_counter()
        subprocess.run(tuple(map(str, (binary, *seeds, burn, length, batch, pending))), check=True)
        rows = np.fromfile(pending, dtype="=f8").reshape(length, FIELDS)
        validate(rows, length)
        metadata = {"file": path.name, "seeds": seeds, "amplitudes": length, "burn": burn,
                    "proposals_per_law_per_amplitude": batch, "wall_seconds": perf_counter()-begin}
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, rows=rows, metadata=json.dumps(metadata))
        save.replace(path)
        pending.unlink()
        print(f"{path.name} {metadata['wall_seconds']:.2f}s", flush=True)
    validate(rows, length)
    return rows, metadata


def ratio(a, b):
    return float(a/b) if b else None


def metrics(m, v):
    factor = 4/v**2
    out = {f"K{k}_over_V2": factor*m[6*k] for k in range(3)}
    out["K1_minus_K0_over_V2"] = factor*(m[6]-m[0])
    out["K2_minus_K1_over_V2"] = factor*(m[12]-m[6])
    out["K2_minus_K0_over_V2"] = factor*(m[12]-m[0])
    for k in range(2):
        i, gate = 6*k, 22+7*k
        x, x2, p, source, matched, positive = m[i:i+6]
        eligible = m[gate]
        out.update({
            f"stage{k+1}_positive_source_fraction": positive,
            f"stage{k+1}_source_weight_effective_fraction": ratio(x*x, x2),
            f"stage{k+1}_eligible_gate_fraction": eligible,
            f"stage{k+1}_gate_open_sides_probability_bound": ratio(m[gate+1], eligible),
            f"stage{k+1}_gate_distance_to_window": ratio(m[gate+2]+1-eligible, eligible),
            f"stage{k+1}_gate_corner_count": ratio(m[gate+3]+1-eligible, eligible),
            f"stage{k+1}_gate_trigger_probability": p,
            f"stage{k+1}_source_trigger_probability": ratio(source, x),
            f"stage{k+1}_matched_vacuum_trigger_probability": ratio(matched, x),
            f"stage{k+1}_source_minus_matched_vacuum": ratio(source-matched, x),
            f"stage{k+1}_conditional_covariance_in_K_units": factor*(source-matched),
        })
    out["stage2_pure_alias_fraction"] = m[18]
    out["stage2_prequotient_trigger_fraction_on_first_law"] = m[19]
    out["baseline_draws_per_amplitude"] = m[20]
    return out


def summarize(data, native_v):
    m = np.stack([rows.mean(axis=0) for rows, _ in data])
    stats = metrics(m.mean(axis=0), native_v)
    leave = [metrics(np.delete(m, i, axis=0).mean(axis=0), native_v) for i in range(len(m))]
    estimates = {}
    for key, val in stats.items():
        values = [r[key] for r in leave]
        se = None
        if all(x is not None for x in values):
            a = np.array(values)
            se = float(np.sqrt((len(a)-1)*np.mean((a-a.mean())**2)))
        estimates[key] = {"value": val, "se": se}
    return {
        "L": 8,
        "native_variance": native_v,
        "amplitudes": sum(len(rows) for rows, _ in data),
        "chains": [meta for _, meta in data],
        "maximum_exact_cftp_horizon": int(max(np.max(rows[:, 21]) for rows, _ in data)),
        "estimates": estimates,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--chains", type=int, default=6)
    parser.add_argument("--steps", type=int, default=48)
    parser.add_argument("--batch", type=int, default=6)
    parser.add_argument("--tag", default="main")
    args = parser.parse_args()
    if args.chains < 2:
        parser.error("at least two chains are needed for the jackknife")
    binary, digest = build()
    old = json.loads((HERE.parent / "output" / "rank-direction-result.json").read_text())
    v = next(item["estimates"]["native_V"]["value"] for item in old["cases"] if item["L"] == 8)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        jobs = [pool.submit(run, binary, digest, i, args.steps, args.batch, args.tag) for i in range(args.chains)]
        result = summarize([job.result() for job in jobs], v)
    cases = json.loads(OUT.read_text())["cases"] if OUT.exists() else {}
    cases[args.tag] = result
    OUT.write_text(json.dumps({
        "format": FORMAT,
        "beta": 0.221654626,
        "baseline": "Use genuine native amplitudes from four independent zero-source chains. Conditional on amplitude, use independent exact original width-four child laws and exact seam component laws. Four original window labels and supports stay fixed.",
        "gate_selection": "Find eligible same-color unit plaquettes that cross exactly one dyadic seam and have at least two corner sites. Score is sqrt(product of independent lower edge probabilities) times (1+0.15*corner count) divided by (1+distance to the nearest original window site)^2. The first chooses the best score. The second excludes equal charge and doubles its geometry score for sharing a side. Ties use lattice order. Uses only native amplitude and window geometry.",
        "charges": "Each gate is the tuple of its plaquette-side sums in the direct sum of the eight child spaces and seam component spaces. Corner signs use the original quotient at each copy of each site. The original physical projection of each tuple is zero.",
        "quotients": "The first bit tests whether the first charge is spanned. The second, only evaluated on samples accepted by the first glue, tests whether the second charge or its sum with the first is spanned. Equivalently compare their reduced signatures or test the second for zero.",
        "exact_rejection": "Each quotient changes the weight by 1+I. Starting with an infinite baseline proposal stream, make first-glue accepts with probability (1+I1)/2 and then second-glue accepts with probability (1+I2)/2. Read the first n draws from each stream. Batch means retain the two fixed-amplitude normalizations exactly.",
        "matched": "Each matched-vacuum numerator averages ordered distinct pairs of draws from one stage at the same amplitude. The first supplies the exact physical four-window source mass X and the second the stage bit. Ratio denominators are the same E[X]. Covariance estimates omit the per-amplitude divisor 1+p; actual hard K increments come from rejection.",
        "errors": "Paired whole-chain jackknife at fixed independent native V. The deterministic gate geometry was frozen before all chains.",
        "cases": cases,
    }, indent=2) + "\n")
    print(f"L8 {args.tag} saved", flush=True)


if __name__ == "__main__":
    main()
