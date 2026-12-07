# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Matched-amplitude activation by actual Hadamard corner quotients."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-corner-source"
OUT = HERE.parent / "output" / "rank-corner-source-result.json"
FORMAT = "rank-corner-source/1"
FIELDS = 67


def build():
    own = HERE / "rank-corner-source.cpp"
    digest = sha256(own.read_bytes() + (HERE / "rank-glue.cpp").read_bytes()).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-corner-source"
    if not binary.exists():
        subprocess.run(("c++", "-std=c++20", "-O3", str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def validate(rows, length):
    if rows.shape != (length, FIELDS) or not np.isfinite(rows).all():
        raise ValueError("invalid record")
    for offset in (0, 32):
        np.testing.assert_allclose(rows[:, offset], rows[:, offset+2], rtol=0, atol=1e-12)
        np.testing.assert_allclose(rows[:, offset+1], 0, rtol=0, atol=0)
        np.testing.assert_allclose(rows[:, offset+3], 0, rtol=0, atol=0)
        np.testing.assert_allclose(rows[:, offset+4], 1, rtol=0, atol=0)


def run(binary, digest, side, index, length, batch, tag):
    keys = [f"{FORMAT}:L{side}:{tag}:{index}:{role}" for role in range(6)]
    seeds = [int.from_bytes(sha256(key.encode()).digest()[:8], "big") for key in keys]
    burn = 512 if side == 8 else 768
    path = RAW / f"L{side}-{tag}-{index:02}-{length}-{batch}-{digest}.npz"
    if path.exists():
        with np.load(path, allow_pickle=False) as archive:
            rows = archive["rows"]
            metadata = json.loads(archive["metadata"].item())
    else:
        pending = path.with_suffix(".bin")
        start = perf_counter()
        subprocess.run(tuple(map(str, (binary, side, *seeds, burn, length, batch, pending))), check=True)
        rows = np.fromfile(pending, dtype="=f8").reshape(length, FIELDS)
        validate(rows, length)
        metadata = {"file": path.name, "seeds": seeds, "amplitudes": length, "burn": burn,
                    "draws_per_color_per_production_batch": batch, "wall_seconds": perf_counter()-start}
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, rows=rows, metadata=json.dumps(metadata))
        save.replace(path)
        pending.unlink()
        print(f"{path.name} {metadata['wall_seconds']:.2f}s", flush=True)
    validate(rows, length)
    return rows, metadata


def metrics(m, native_v):
    out = {"mean_independent_color_worlds_per_amplitude": m[65], "mean_eligible_corner_count": m[66]}
    factor = 4/native_v**2
    for model, name in enumerate(("aware", "random")):
        stages = m[32*model:32*(model+1)].reshape(4, 8)
        for j, row in enumerate(stages, 1):
            out.update({
                f"{name}_k{j}_activated_K_over_V2": factor*row[0],
                f"{name}_k{j}_old_witness_K_over_V2": factor*row[1],
                f"{name}_k{j}_direct_endpoint_K_over_V2": factor*row[2],
                f"{name}_k{j}_vacuum_trigger": row[3],
                f"{name}_k{j}_mean_vacuum_Z": row[4],
                f"{name}_k{j}_mean_inverse_vacuum_Z": row[5],
                f"{name}_k{j}_telescoping_endpoint_K_over_V2": factor*stages[:j, :2].sum(),
            })
        out[f"{name}_activated_total_K_over_V2"] = factor*stages[:, 0].sum()
        out[f"{name}_old_witness_total_K_over_V2"] = factor*stages[:, 1].sum()
    out["aware_minus_random_K4_over_V2"] = (
        out["aware_k4_telescoping_endpoint_K_over_V2"]-out["random_k4_telescoping_endpoint_K_over_V2"])
    return out


def summarize(data, native_v):
    m = np.stack([rows.mean(axis=0) for rows, _ in data])
    stats = metrics(m.mean(axis=0), native_v)
    leave = np.stack([list(metrics(np.delete(m, i, axis=0).mean(axis=0), native_v).values())
                      for i in range(len(m))])
    se = np.sqrt((len(m)-1)*np.mean((leave-leave.mean(axis=0))**2, axis=0))
    return {
        "native_variance": native_v,
        "amplitudes": sum(len(rows) for rows, _ in data),
        "chains": [meta for _, meta in data],
        "maximum_one_color_exact_cftp_horizon": int(max(np.max(rows[:, 64]) for rows, _ in data)),
        "estimates": {k: {"value": float(v), "se": float(e)} for (k, v), e in zip(stats.items(), se)},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--batch", type=int, default=5)
    parser.add_argument("--tag", default="main")
    parser.add_argument("--cases", nargs="+", default=("8:6:64", "16:6:48"), help="L:chains:steps")
    args = parser.parse_args()
    binary, digest = build()
    old = json.loads((HERE.parent / "output" / "rank-direction-result.json").read_text())
    v = {item["L"]: item["estimates"]["native_V"]["value"] for item in old["cases"]}
    cases = json.loads(OUT.read_text())["cases"] if OUT.exists() else {}
    group = cases.setdefault(args.tag, {})
    for spec in args.cases:
        side, chains, steps = map(int, spec.split(":"))
        if chains < 2:
            parser.error("at least two chains are required")
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            jobs = [pool.submit(run, binary, digest, side, i, steps, args.batch, args.tag) for i in range(chains)]
            group[str(side)] = summarize([job.result() for job in jobs], v[side])
        OUT.write_text(json.dumps({
            "format": FORMAT,
            "beta": 0.221654626,
            "baseline": "Native four-replica amplitudes. At fixed amplitude leave all Hadamard corner signs independent. Draw each color on the whole torus by exact monotone q=2 FK edge heat-bath coupling from the past.",
            "original_source": "For each root tuple from an odd subset of selected corners, multiply the four color leg masses and sum over color to window assignments. Deduplicate root tuples. The windows always have their original sites and weights.",
            "corner_choice": "Choose the first source-aware corner using six independent per-color leg profiles. At each following stage use the first four training worlds and the actual earlier quotients to choose among up to eight sites with the best original profiles. Prefer unused dyadic blocks of widths 2, 4 and min(8,L/2). Random controls apply the same block rule. With fewer than four physical corners, stop after the available corners.",
            "exact_weight": "For prefix k, w=2^d where d is the dimension of the span of its true corner charges in the open bond span. In the color component quotient, count the corner subsets with zero signature to get w. The next corner doubles w exactly when its signature is in the span of earlier signatures.",
            "fixed_amplitude_normalization": "For each prefix, estimate 1/Z by R=1-(Zhat-1)*T/M. Zhat is from an independent product-law batch, M=2^(k-1), and an independent geometric waiting time T has success probability Z/M from exact weight rejection. Prefix reciprocals use independent streams conditional on amplitude and choices. This yields an unbiased fixed-amplitude reciprocal, including random negative estimates.",
            "decomposition": "Write u=E0(w_old*X_old), b=E0(w_old*I), c=E0(w_old*X_old*I). The old-witness reward is (c-u*b/Z_old)/Z_new. The new activation is E0(w_new*(X_new-X_old))/Z_new. Independent Cartesian-product batches estimate u*b by cross multiplication. No annealed vacuum denominator is used.",
            "errors": "Paired whole-chain jackknife at fixed independent native window variance. Per-color Cartesian combinations share draws. Error analysis treats whole chains as replicates.",
            "cases": cases,
        }, indent=2) + "\n")
        print(f"L{side} {args.tag} saved", flush=True)


if __name__ == "__main__":
    main()
