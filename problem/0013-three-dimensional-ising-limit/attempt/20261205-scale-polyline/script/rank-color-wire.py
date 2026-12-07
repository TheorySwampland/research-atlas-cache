# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Exact monochrome FK scans with growing dyadic triple-component wires."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-color-wire"
OUT = HERE.parent / "output" / "rank-color-wire-result.json"
FORMAT = "rank-color-wire/1"
BASELINE_FIELDS = 48
COMPARISON_FIELDS = 79


def build():
    own = HERE / "rank-color-wire.cpp"
    sampler = (HERE / "rank-corner-source.cpp").read_text().rsplit("\nint main(", 1)[0]
    sources = [own.read_bytes(), (HERE / "rank-glue.cpp").read_bytes(),
               (HERE / "rank-magnetic-extension-source.inc").read_bytes(), sampler.encode()]
    digest = sha256(b"".join(sources)).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-color-wire"
    if not binary.exists():
        (folder / "rank-color-wire-sampler.inc").write_text(sampler)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder),
                        str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def widths(side):
    return tuple(b for b in (4, 8, 16) if b <= side)


def validate(rows, side, length, comparisons):
    width = COMPARISON_FIELDS if comparisons else BASELINE_FIELDS
    if rows.shape != (length, width) or not np.isfinite(rows).all() or np.min(rows[:, :77]) < -1e-12:
        raise ValueError("invalid record")
    for i, _ in enumerate(widths(side), 1):
        pairs = rows[:, 10*i+5]
        if np.any(rows[:, 10*i+6:10*i+9] > pairs[:, None]+1e-12):
            raise ValueError("impossible wire count")
    if side == 8:
        np.testing.assert_array_equal(rows[:, 30:40], 0)
    if comparisons:
        for c in range(53, 77, 4):
            if np.any(rows[:, c:c+2] > rows[:, c+2:c+4]+1e-12):
                raise ValueError("physical-color connectivity escaped full quotient")


def run(binary, digest, side, index, length, n, tag, comparisons):
    keys = [f"{FORMAT}:L{side}:{tag}:{index}:{role}" for role in range(6)]
    seeds = [int.from_bytes(sha256(key.encode()).digest()[:8], "big") for key in keys]
    burn = 512 if side == 8 else 768
    suffix = "-compare" if comparisons else ""
    path = RAW / f"L{side}-{tag}{suffix}-{index:02}-{length}-{n}-{digest}.npz"
    if path.exists():
        with np.load(path, allow_pickle=False) as archive:
            rows = archive["rows"]
            metadata = json.loads(archive["metadata"].item())
    else:
        pending = path.with_suffix(".bin")
        start = perf_counter()
        flag = ("--comparisons",) if comparisons else ()
        subprocess.run(tuple(map(str, (binary, side, *seeds, burn, length, n, pending, *flag))), check=True)
        rows = np.fromfile(pending, dtype="=f8").reshape(length, COMPARISON_FIELDS if comparisons else BASELINE_FIELDS)
        validate(rows, side, length, comparisons)
        metadata = {"file": path.name, "seeds": seeds, "amplitudes": length, "burn": burn,
                    "paths_per_amplitude": n, "comparisons": comparisons, "wall_seconds": perf_counter()-start}
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, rows=rows, metadata=json.dumps(metadata))
        save.replace(path)
        pending.unlink()
        print(f"{path.name} {metadata['wall_seconds']:.2f}s", flush=True)
    validate(rows, side, length, comparisons)
    return rows, metadata


def ratio(x, y):
    return float(x/y) if y > 0 else None


def metrics(m, side, v, native_ref):
    factor = 4/v**2
    out = {"native_K_over_V2": factor*m[40],
           "native_identity_K_over_V2": factor*m[43],
           "native_source_ESS_fraction": ratio(m[40]**2, m[41]),
           "native_open_edge_fraction": ratio(m[45], m[47]),
           "eligible_edge_count": m[47]}
    for i, b in enumerate((0, *widths(side))):
        col = 10*i
        name = "initial" if i == 0 else f"width{b}"
        out.update({
            f"{name}_K_over_V2": factor*m[col],
            f"{name}_identity_K_over_V2": factor*m[col+3],
            f"{name}_source_ESS_fraction": ratio(m[col]**2, m[col+1]),
            f"{name}_identity_source_ESS_fraction": ratio(m[col+3]**2, m[col+4]),
            f"{name}_orbit_positive_fraction": m[col+2],
            f"{name}_open_edge_fraction": ratio(m[col+9], m[47]),
            f"{name}_share_of_native_reference": ratio(factor*m[col], native_ref),
        })
        if i:
            pairs, distant, cross_child, groups = m[col+5:col+9]
            out.update({
                f"{name}_increment_K_over_V2": factor*(m[col]-m[col-10]),
                f"{name}_cumulative_gain_K_over_V2": factor*(m[col]-m[0]),
                f"{name}_ratio_to_initial": ratio(m[col], m[0]),
                f"{name}_wire_pairs_per_path": pairs,
                f"{name}_distant_wire_pairs_per_path": distant,
                f"{name}_cross_child_wire_pairs_per_path": cross_child,
                f"{name}_nontrivial_wire_groups_per_path": groups,
            })
    if len(m) == COMPARISON_FIELDS:
        out["root_only_K_over_V2"] = factor*m[48]
        out["root_only_identity_K_over_V2"] = factor*m[51]
        out["root_only_source_ESS_fraction"] = ratio(m[48]**2, m[49])
        out["multiscale_minus_root_only_K_over_V2"] = factor*(m[10*len(widths(side))]-m[48])
        out["multiscale_over_root_only_K"] = ratio(m[10*len(widths(side))], m[48])
        out["native_spin_q_l"] = m[77]
        out["native_spin_q_2l"] = m[78]
        out["native_spin_q_2l_over_l"] = ratio(m[78], m[77])
        final = 53+4*len(widths(side))
        out["multiscale_minus_root_only_physical_color_2l_over_native_spin_l"] = ratio(m[final+1]-m[74], m[77])
        out["multiscale_minus_root_only_affine_2l_over_native_spin_l"] = ratio(m[final+3]-m[76], m[77])
        labels = ("initial", *(f"width{b}" for b in widths(side)))
        slots = [*enumerate(labels), (4, "native"), (5, "root_only")]
        for i, name in slots:
            start = 53+4*i
            for method, shift in (("physical_color", 0), ("affine", 2)):
                short, long = m[start+shift:start+shift+2]
                out[f"{name}_{method}_q_l"] = short
                out[f"{name}_{method}_q_2l"] = long
                out[f"{name}_{method}_2l_over_native_spin_l"] = ratio(long, m[77])
    return out


def summarize(data, side, v, native_ref):
    rows = np.stack([r.mean(axis=0) for r, _ in data])
    stats = metrics(rows.mean(axis=0), side, v, native_ref)
    leave = [metrics(np.delete(rows, i, axis=0).mean(axis=0), side, v, native_ref) for i in range(len(rows))]
    estimates = {}
    for name, value in stats.items():
        lst = [r[name] for r in leave]
        se = None
        if all(x is not None for x in lst):
            a = np.array(lst)
            se = float(np.sqrt((len(a)-1)*np.mean((a-a.mean())**2)))
        estimates[name] = {"value": value, "se": se}
    paths = sum(meta["amplitudes"]*meta["paths_per_amplitude"] for _, meta in data)
    ess = {}
    for name in ("native", "initial", *(f"width{b}" for b in widths(side))):
        q = stats[f"{name}_source_ESS_fraction"]
        ess[name] = None if q is None else paths*q
    if "root_only_source_ESS_fraction" in stats:
        q = stats["root_only_source_ESS_fraction"]
        ess["root_only"] = None if q is None else paths*q
    return {
        "widths": widths(side),
        "amplitudes": sum(len(r) for r, _ in data),
        "paths": paths,
        "native_variance": v, "native_K_over_V2_independent_reference": native_ref,
        "chains": [meta for _, meta in data],
        "max_exact_CFTP_horizon": int(max(np.max(r[:, 46]) for r, _ in data)),
        "source_effective_path_count_before_serial_correlation": ess,
        "estimates": estimates,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--proposals", type=int, default=2)
    parser.add_argument("--tag", default="heldout")
    parser.add_argument("--comparisons", action="store_true", help="paired root-only path and axial two-point read")
    parser.add_argument("--cases", nargs="+", default=("8:6:64", "16:6:32"), help="L:chains:steps")
    args = parser.parse_args()
    binary, digest = build()
    old = json.loads((HERE.parent / "output" / "rank-direction-result.json").read_text())
    refs = {item["L"]: (item["estimates"]["native_V"]["value"],
                       item["estimates"]["independent_native_K_over_V_squared"]["value"])
            for item in old["cases"]}
    cases = json.loads(OUT.read_text())["cases"] if OUT.exists() else {}
    group = cases.setdefault(args.tag, {})
    for spec in args.cases:
        side, chains, steps = map(int, spec.split(":"))
        if chains < 2:
            parser.error("need at least two independent chains")
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            jobs = [pool.submit(run, binary, digest, side, i, steps, args.proposals, args.tag, args.comparisons)
                    for i in range(chains)]
            group[str(side)] = summarize([job.result() for job in jobs], side, *refs[side])
        OUT.write_text(json.dumps({
            "format": FORMAT,
            "beta": 0.221654626,
            "initial": "At a genuine native amplitude, draw all four colors independently by exact whole-torus ordinary q=2 bond CFTP at their original fugacities.",
            "update": "For a refreshed color, wire corner pairs in the same b-box when their physical components in the other three colors agree. Sample the target color by exact q=2 bond CFTP on the resulting quotient with the same physical edge fugacities. The fixed color order is 0, 1, 2, 3. Virtual wires are discarded after each update.",
            "scale": "After each complete color sweep, pass the four realized physical open graphs to the next sweep. Widths increase from 4 to L, with one scan per width. Reached laws increase in stochastic order. The paired path uses fresh random updates between sweeps.",
            "source": "Read all physical corner rows in the exact affine source space. Use the same original four windows and 16 equivalent orbit members as in the endpoint audit. Fresh native conditionally sign-compatible bonds use the same amplitude sample.",
            "wire_count": "Within each nontrivial class, pair each additional site to its smallest site. Distant means torus graph distance greater than one. Cross-child means the pair spans distinct b/2 boxes. Wire counts sum over the four color updates in a sweep.",
            "root_only": "Branch from the same initial physical open graph and omit all pre-root sweeps. Share the four final-sweep random tapes with the multiscale path, while constructing triple IDs from each path's own realized physical graphs.",
            "axial_pairs": "At distances l=L/8 and 2l=L/4 on the finite torus, average positive axes, translations, and colors. Weight each physical monochrome connection or full corner-affine same-color membership by the two original amplitudes. Native spin q averages the same translation and axis choices over original replicas. Report modified q(2l) divided by native spin q(l).",
            "errors": "Whole-chain paired jackknife with fixed independent native V. ESS based on concentration of exact per-path source mass, prior to serial correlation adjustment.",
            "cases": cases,
        }, indent=2) + "\n")
        print(f"L{side} {args.tag} saved", flush=True)


if __name__ == "__main__":
    main()
