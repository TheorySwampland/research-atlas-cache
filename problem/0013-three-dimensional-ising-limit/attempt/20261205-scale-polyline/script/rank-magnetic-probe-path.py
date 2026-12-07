# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Two successive signed rank updates on a frozen fixed-amplitude child law."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import prod
import json
from pathlib import Path
import runpy
import subprocess
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-magnetic-probe-path"
OUT = HERE.parent / "output" / "rank-magnetic-probe-path-result.json"
PREVIOUS = runpy.run_path(str(HERE / "rank-magnetic-probe.py"))
FORMAT = "rank-magnetic-probe-path/1"
N_FIELDS = 21


def build():
    tree = PREVIOUS["source_with_root_ranks"]((HERE / "rank-direction.cpp").read_text())
    old = """                                   std::array<int, max_depth + 1>& sum_probe) {
        auto thresholds"""
    new = """                                   std::array<int, max_depth + 1>& sum_probe,
                                   int maximum_width_layer = max_depth) {
        auto thresholds"""
    inner = """            const int j = nodes[i].layer;
            std::array<int, 5> rank_losses{};"""
    if tree.count(old) != 1 or tree.count(inner) != 1:
        raise ValueError("unexpected rank tree library")
    tree = tree.replace(old, new).replace(
        inner, inner.replace("            std::array", "            if (j > maximum_width_layer) break;\n            std::array"))
    core = (HERE / "rank-core.cpp").read_text().rsplit("\nint main(", 1)[0]
    core = core.replace('#include "rank-core-quantile.inc"', "")
    own = HERE / "rank-magnetic-probe-path.cpp"
    orbit = (HERE / "rank-magnetic-probe.cpp").read_text().rsplit("\nint main(", 1)[0]
    parts = [own.read_bytes(), tree.encode(), core.encode(), orbit.encode(), (HERE / "rank-glue.cpp").read_bytes()]
    digest = sha256(b"".join(parts)).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-magnetic-probe-path"
    if not binary.exists():
        (folder / "rank-magnetic-probe-tree.inc").write_text(tree)
        (folder / "rank-magnetic-probe-core.inc").write_text(core)
        (folder / "rank-magnetic-probe-orbit.inc").write_text(orbit)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder), str(own),
                        "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def chain(binary, digest, L, mode, phase, index, n):
    keys = [f"{FORMAT}:L{L}:{mode}:{phase}:{index}:{role}" for role in range(6)]
    seeds = [int.from_bytes(sha256(key.encode()).digest()[:8], "big") for key in keys]
    burn = 512 if L == 8 else 768
    path = RAW / f"L{L}-{mode}-{phase}-{index:02}-{n}-{digest}.npz"
    if path.exists():
        with np.load(path, allow_pickle=False) as sample:
            rows = sample["rows"]
            meta = json.loads(sample["metadata"].item())
    else:
        temp = path.with_suffix(".bin")
        begin = perf_counter()
        subprocess.run(tuple(map(str, (binary, L, mode, *seeds, burn, n, temp))), check=True)
        rows = np.fromfile(temp).reshape(n, N_FIELDS)
        meta = {"file": path.name, "seeds": seeds, "n": n, "burn": burn, "wall_seconds": perf_counter()-begin}
        pending = path.with_suffix(".pending.npz")
        np.savez_compressed(pending, rows=rows, metadata=json.dumps(meta))
        pending.replace(path)
        temp.unlink()
        print(f"{path.name} {meta['wall_seconds']:.2f}s", flush=True)
    if rows.shape != (n, N_FIELDS) or not np.isfinite(rows).all() or np.any(rows < 0):
        raise ArithmeticError("invalid path record")
    np.testing.assert_allclose(rows[:, 1]+rows[:, 2], 2*rows[:, 0], atol=1e-12, rtol=0)
    np.testing.assert_allclose(rows[:, 3]+rows[:, 4], 2*rows[:, 1], atol=1e-12, rtol=0)
    np.testing.assert_allclose(rows[:, 5]+rows[:, 6], 2*rows[:, 2], atol=1e-12, rtol=0)
    return rows, meta


def infer_direction(pilot):
    report = np.stack([rows.mean(axis=0) for rows, _ in pilot]).mean(axis=0)
    first = int(report[2] >= report[1])
    second = int(report[4+2*first] >= report[3+2*first])
    return first, second, report


def metrics(row, first, second, v):
    m = row.mean(axis=0)
    k0, k1, k2 = 4*m[[0, 1+first, 3+2*first+second]]/v**2
    return {
        "K0_over_V2": k0, "K1_over_V2": k1, "K2_over_V2": k2,
        "K1_minus_K0_over_V2": k1-k0, "K2_minus_K1_over_V2": k2-k1,
        "K2_minus_K0_over_V2": k2-k0,
        "K1_over_K0_minus_one": k1/k0-1,
        "K2_over_K1_minus_one": k2/k1-1,
        "K2_over_K0_minus_one": k2/k0-1,
        "source_weight_ess_fraction": m[0]**2/m[7],
        "identity_weight_ess_fraction": m[9]**2/m[10],
        "positive_source_fraction": m[8],
        "first_cut": m[11], "second_cut": m[12+first],
        "first_bit_after_first": m[14+first],
        "second_bit_at_actual_input": m[16+first],
        "second_bit_switch_probability_across_two_actual_inputs": m[18+first],
    }


def summarize(pilot, heldout, v):
    first, second, pilot_moment = infer_direction(pilot)
    row = np.stack([draws.mean(axis=0) for draws, _ in heldout])
    a = metrics(row, first, second, v)
    delete = np.array([list(metrics(np.delete(row, i, axis=0), first, second, v).values())
                       for i in range(len(row))])
    error = np.sqrt((len(row)-1)*np.mean((delete-delete.mean(axis=0))**2, axis=0))
    return {
        "heldout_amplitudes": sum(len(draws) for draws, _ in heldout),
        "native_variance_value": v,
        "pilot_files": [meta for _, meta in pilot],
        "heldout_files": [meta for _, meta in heldout],
        "maximum_exact_cftp_horizon": int(max(np.max(draws[:, 20]) for draws, _ in [*pilot, *heldout])),
        "pilot_stage_signs": [2*first-1, 2*second-1],
        "pilot_raw_means_for_base_stage1_down_up_stage2_dd_du_ud_uu": pilot_moment[:7].tolist(),
        "estimates": {name: {"value": float(value), "se": float(se)}
                      for (name, value), se in zip(a.items(), error)},
    }


def exact_tournament():
    p0 = tuple(Fraction(k, 10) for k in range(1, 5))
    x = (1, 3, 5, 9)
    bits1 = (0, 0, 1, 1)
    bits2 = (0, 1, 0, 1)

    def shift(p, bits, sign):
        mean_bit = sum(w*i for w, i in zip(p, bits))
        return tuple(w*(1 + sign*(i-mean_bit)/2) for w, i in zip(p, bits))

    p1 = shift(p0, bits1, 1)
    p2 = shift(p1, bits2, -1)
    raw = Fraction(0)
    for a, b, c, d in product(range(4), repeat=4):
        q = Fraction(1, 2) + Fraction(bits1[a]-bits1[b], 4)
        r = Fraction(1, 2) + Fraction(bits1[c]-bits1[d], 4)
        leaves = prod(p0[i] for i in (a, b, c, d))
        for i, u in ((a, q), (b, 1-q)):
            for j, w in ((c, r), (d, 1-r)):
                keep = Fraction(1, 2) - Fraction(bits2[i]-bits2[j], 4)
                raw += leaves*u*w*(keep*x[i] + (1-keep)*x[j])
    means = [sum(w*v for w, v in zip(law, x)) for law in (p0, p1, p2)]
    if raw != means[2]:
        raise ArithmeticError("exact tournament disagrees with successive normalized densities")
    return {"K0": str(means[0]), "K1": str(means[1]), "K2": str(means[2]),
            "K2_from_coin_enumeration": str(raw), "orientation": [1, -1]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--cases", nargs="+", default=("16:capped:48:128:4:12", "8:capped:64:256:4:12"),
                        help="L:mode:pilot steps:held-out steps:pilot chains:held-out chains")
    args = parser.parse_args()
    binary, digest = build()
    old = json.loads((HERE.parent / "output" / "rank-direction-result.json").read_text())
    v = {c["L"]: c["estimates"]["native_V"]["value"] for c in old["cases"]}
    cases = json.loads(OUT.read_text())["cases"] if OUT.exists() else {}
    for spec in args.cases:
        side, mode, pilot_steps, heldout_steps, npilot, nholdout = spec.split(":")
        L = int(side)
        with ThreadPoolExecutor(max_workers=args.workers) as workers:
            jobs = [workers.submit(chain, binary, digest, L, mode, "pilot", i, int(pilot_steps))
                    for i in range(int(npilot))]
            pilot = [job.result() for job in jobs]
            first, second, train = infer_direction(pilot)
            print(f"L{L} {mode} pilot signs {2*first-1:+d}, {2*second-1:+d}; means {train[:7]}", flush=True)
            jobs = [workers.submit(chain, binary, digest, L, mode, "heldout", i, int(heldout_steps))
                    for i in range(int(nholdout))]
            case = summarize(pilot, [job.result() for job in jobs], v[L])
        cases[f"L{L}-{mode}"] = case
        OUT.write_text(json.dumps({
            "format": FORMAT,
            "baseline": "Zero rank compensation at the last two levels. Capped mode uses exact width-2 boxes with any smaller eligible median-threshold compensation inherited. Full4 mode uses the exact original fixed-amplitude rank law inside each width-4 core.",
            "stage_one": "One bit for the sum of D over all width-L/2 boxes, with the median threshold calibrated from independent baseline proposals at this amplitude.",
            "stage_two": "One bit for the original root D, with the median threshold independently calibrated from exact stage-one selections applied to new baseline proposal pairs.",
            "orientation": "Choose signs from separate pilot amplitude chains, first by stage-one mean gain, then by stage-two mean gain conditional on the chosen first sign. Both signs stay frozen for all held-out chains.",
            "endpoint": "Four iid baseline graphs given the same amplitude and frozen thresholds. Pair them, use the first bit in each pair to select one graph with biased probability 1/2 + epsilon*(I_A-I_B)/4, then use the second bit to select one of the two resulting graphs. All three coins and three order-equivalent pairings are averaged exactly.",
            "domination": "The first bit can change only when the width-L/2 total overlap dimension changes, and the second only when the root overlap dimension changes. An added edge can first become redundant at only one nested gluing width. A changed bit modifies its normalized selector density by at most a factor two, paid by the distinct original rank increment at that width.",
            "source": "Exact sum over the four original window sites and color assignments, averaged over a 16-member symmetry orbit. Both reports are invariant under this orbit.",
            "normalization": "Same independent original window variance V from rank-direction-result.json at fixed beta 0.221654626.",
            "errors": "Whole-chain held-out jackknife, conditional on frozen signs and variance factor. The two absolute stage differences are evaluated on the same four-proposal batch.",
            "exact_four_state_example": exact_tournament(),
            "cases": cases,
        }, indent=2) + "\n")
        print(f"L{L} {mode} result saved", flush=True)


if __name__ == "__main__":
    main()
