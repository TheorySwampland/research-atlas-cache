# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Original four-window span under the corner-unglued monochrome FK law."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-color-endpoint"
OUT = HERE.parent / "output" / "rank-color-endpoint-result.json"
FORMAT = "rank-color-endpoint/1"
NAMES = ("floor_all", "color_all", "native_all", "floor_single", "color_single", "native_single")
BASELINE_FIELDS = 36
DOSE_FIELDS = 48


def source_reader():
    source = (HERE / "rank-magnetic-extension-source.inc").read_text()
    signature = "const std::vector<int>& open, const std::vector<int>& corners) const {"
    position = "        // In a connected component of the corner hypergraph"
    read_single = """
        if (single) {
            std::vector<std::array<int, 4>> tuples;
            for (const auto& row : rows) {
                std::array<int, 4> site{};
                for (int c = 0; c < 4; ++c) site[c] = label[row[c]];
                if (*std::min_element(site.begin(), site.end()) >= 0) tuples.push_back(site);
            }
            std::sort(tuples.begin(), tuples.end());
            tuples.erase(std::unique(tuples.begin(), tuples.end()), tuples.end());
            for (const auto& t : tuples) {
                for (int m = 0; m < members; ++m) {
                    if ((candidates[t[0]].window[m] | candidates[t[1]].window[m] |
                         candidates[t[2]].window[m] | candidates[t[3]].window[m]) != 15) continue;
                    (*single)[m] += corner_source::permanent(candidates[t[0]].mass[m], candidates[t[1]].mass[m],
                                                             candidates[t[2]].mass[m], candidates[t[3]].mass[m]);
                }
            }
        }

"""
    if source.count(signature) != 1 or source.count(position) != 1:
        raise ValueError("optimized source reader layout changed")
    return source.replace(signature, signature.replace(") const", ", Mass* single) const")).replace(
        position, read_single+position)


def build():
    own = HERE / "rank-color-endpoint.cpp"
    sampler = (HERE / "rank-corner-source.cpp").read_text().rsplit("\nint main(", 1)[0]
    source = source_reader()
    digest = sha256(own.read_bytes() + (HERE / "rank-glue.cpp").read_bytes() +
                    sampler.encode() + source.encode()).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-color-endpoint"
    if not binary.exists():
        (folder / "rank-color-endpoint-sampler.inc").write_text(sampler)
        (folder / "rank-color-endpoint-source.inc").write_text(source)
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder),
                        str(own), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def validate(rows, length, doses):
    width = DOSE_FIELDS if doses else BASELINE_FIELDS
    if rows.shape != (length, width) or not np.isfinite(rows).all() or np.min(rows) < -1e-12:
        raise ValueError("invalid record")
    ordered = [(0, 5), (15, 20), (15, 0), (20, 5), (25, 10), (31, 32)]
    if doses:
        ordered.extend(((5, 36), (36, 41), (32, 46), (46, 47)))
    for a, b in ordered:
        if np.any(rows[:, a] > rows[:, b]+1e-12):
            raise ValueError("nested source or bond check failed")


def run(binary, digest, side, index, length, n, tag, doses):
    keys = [f"{FORMAT}:L{side}:{tag}:{index}:{role}" for role in range(6)]
    seeds = [int.from_bytes(sha256(key.encode()).digest()[:8], "big") for key in keys]
    burn = 512 if side == 8 else 768
    suffix = "-doses" if doses else ""
    path = RAW / f"L{side}-{tag}{suffix}-{index:02}-{length}-{n}-{digest}.npz"
    if path.exists():
        with np.load(path, allow_pickle=False) as archive:
            rows = archive["rows"]
            metadata = json.loads(archive["metadata"].item())
    else:
        pending = path.with_suffix(".bin")
        start = perf_counter()
        flag = ("--doses",) if doses else ()
        subprocess.run(tuple(map(str, (binary, side, *seeds, burn, length, n, pending, *flag))), check=True)
        rows = np.fromfile(pending, dtype="=f8").reshape(length, DOSE_FIELDS if doses else BASELINE_FIELDS)
        validate(rows, length, doses)
        metadata = {"file": path.name, "seeds": seeds, "amplitudes": length, "burn": burn,
                    "draws_per_amplitude": n, "doses": doses, "wall_seconds": perf_counter()-start}
        save = path.with_suffix(".pending.npz")
        np.savez_compressed(save, rows=rows, metadata=json.dumps(metadata))
        save.replace(path)
        pending.unlink()
        print(f"{path.name} {metadata['wall_seconds']:.2f}s", flush=True)
    validate(rows, length, doses)
    return rows, metadata


def ratio(a, b):
    return float(a/b) if b > 0 else None


def metrics(m, native_v, native_analytic):
    factor = 4/native_v**2
    out = {"heldout_native_window_variance": m[35], "eligible_edges": m[34]}
    for k, name in enumerate(NAMES):
        x, x2, positive, identity, identity2 = m[5*k:5*k+5]
        out.update({
            f"{name}_X": x,
            f"{name}_K_over_V2": factor*x,
            f"{name}_identity_K_over_V2": factor*identity,
            f"{name}_orbit_proposal_ESS_fraction": ratio(x*x, x2),
            f"{name}_identity_proposal_ESS_fraction": ratio(identity*identity, identity2),
            f"{name}_positive_orbit_fraction": positive,
        })
    out["color_minus_floor_K_over_V2"] = factor*(m[5]-m[0])
    out["color_relative_to_floor"] = ratio(m[5], m[0])
    out["color_relative_to_native_same_chain"] = ratio(m[5], m[10])
    out["color_relative_to_native_independent_reference"] = ratio(out["color_all_K_over_V2"], native_analytic)
    for k, name in enumerate(("floor", "color", "native")):
        x, one = m[5*k], m[15+5*k]
        out[f"{name}_multiple_corner_K_over_V2"] = factor*(x-one)
        out[f"{name}_single_corner_share"] = ratio(one, x)
        out[f"{name}_open_eligible_edge_fraction"] = ratio(m[31+k], m[34])
    if len(m) == DOSE_FIELDS:
        for name, col, edges in (("dose110", 36, 46), ("dose125", 41, 47)):
            x, x2, positive, identity, identity2 = m[col:col+5]
            out.update({
                f"{name}_all_K_over_V2": factor*x,
                f"{name}_identity_K_over_V2": factor*identity,
                f"{name}_relative_to_color": ratio(x, m[5]),
                f"{name}_minus_color_K_over_V2": factor*(x-m[5]),
                f"{name}_orbit_proposal_ESS_fraction": ratio(x*x, x2),
                f"{name}_identity_proposal_ESS_fraction": ratio(identity*identity, identity2),
                f"{name}_positive_orbit_fraction": positive,
                f"{name}_open_eligible_edge_fraction": ratio(m[edges], m[34]),
            })
    return out


def summarize(data, v, k):
    m = np.stack([rows.mean(axis=0) for rows, _ in data])
    stats = metrics(m.mean(axis=0), v, k)
    leave = [metrics(np.delete(m, i, axis=0).mean(axis=0), v, k) for i in range(len(m))]
    estimates = {}
    n = sum(meta["amplitudes"]*meta["draws_per_amplitude"] for _, meta in data)
    for name, val in stats.items():
        values = [row[name] for row in leave]
        se = None
        if all(x is not None for x in values):
            a = np.array(values)
            se = float(np.sqrt((len(a)-1)*np.mean((a-a.mean())**2)))
        estimates[name] = {"value": val, "se": se}
    ess = {}
    for name in NAMES:
        fraction = stats[f"{name}_orbit_proposal_ESS_fraction"]
        ess[name] = None if fraction is None else fraction*n
    return {
        "native_variance": v, "native_K_over_V2_independent_reference": k,
        "amplitudes": sum(len(rows) for rows, _ in data), "proposals": n,
        "effective_source_proposal_count_before_serial_correlation": ess,
        "chains": [meta for _, meta in data],
        "max_exact_one_color_CFTP_horizon": int(max(np.max(rows[:, 30]) for rows, _ in data)),
        "estimates": estimates,
    }


def reference_values():
    old = json.loads((HERE.parent / "output" / "rank-direction-result.json").read_text())
    refs = {item["L"]: (item["estimates"]["native_V"]["value"],
                       item["estimates"]["independent_native_K_over_V_squared"]["value"])
            for item in old["cases"]}
    audit = json.loads((HERE.parent / "output" / "hadamard-contact-result.json").read_text())
    for item in audit["cases"]:
        if item["boundary"] != "torus":
            continue
        entries = item["estimates"]
        refs.setdefault(item["L"], (entries["native_V"]["value"], entries["native_K_over_V_squared"]["value"]))
    return refs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--proposals", type=int, default=4)
    parser.add_argument("--tag", default="heldout")
    parser.add_argument("--doses", action="store_true", help="also sample exploratory 1.10 and 1.25 FK fugacity doses")
    parser.add_argument("--cases", nargs="+", default=("8:6:128", "16:6:64"), help="L:chains:steps")
    args = parser.parse_args()
    binary, digest = build()
    refs = reference_values()
    cases = json.loads(OUT.read_text())["cases"] if OUT.exists() else {}
    group = cases.setdefault(args.tag, {})
    for spec in args.cases:
        side, chains, steps = map(int, spec.split(":"))
        if chains < 2:
            parser.error("at least two separate chains are needed")
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            jobs = [pool.submit(run, binary, digest, side, i, steps, args.proposals, args.tag, args.doses)
                    for i in range(chains)]
            group[str(side)] = summarize([job.result() for job in jobs], *refs[side])
        OUT.write_text(json.dumps({
            "format": FORMAT,
            "beta": 0.221654626,
            "conditional_law": "Given a fresh native amplitude, sample exact independent whole-torus q=2 FK bonds within each color, with their original amplitude fugacity. Keep all physical corner rows in the source read. Do not reweight the vacuum by any corner-rank factor.",
            "control": "The independent floor reads the same color-by-color latest CFTP sweep uniforms at the lower heat-bath probabilities. It is independently Bernoulli over eligible edges conditional on amplitude and is a subset of the one-color FK proposal. Native Edwards-Sokal uses the original four replica signs at that amplitude and a fresh independent eligible-bond coin.",
            "source": "Read exactly the original four-window affine span, including all 24 window-to-color assignments. Average 16 symmetry-equivalent four-window sets preserving child geometry. Report the original member separately. The single-corner subset is the union of witnesses accessible with any one physical corner row, deduplicated by color root tuple.",
            "multiple_corner_source": "All-row source minus single-row union gives source mass for which every realizing set requires at least three corner rows, by per-color parity.",
            "exploratory_doses": "The sensitivity run compares monochrome FK at t=1, 1.10 and 1.25 multiplying the physical edge fugacities at a common native amplitude. Shared per-color CFTP update tapes give pointwise bond and source inclusion across these doses. The numerical positive doses are sensitivity checks without a comparison claim to the native law.",
            "errors": "Paired whole-chain jackknife conditional on independent native V and reference values. Proposal ESS measures weight concentration before serial correlation.",
            "cases": cases,
        }, indent=2) + "\n")
        print(f"L{side} {args.tag} saved", flush=True)


if __name__ == "__main__":
    main()
