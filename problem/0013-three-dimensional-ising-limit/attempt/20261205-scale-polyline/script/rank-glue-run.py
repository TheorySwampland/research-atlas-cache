# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Nested rank cuts at fixed original Hadamard amplitudes, with one-sided witnesses."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
import math
from pathlib import Path
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "rank-glue"
OUTPUT = HERE.parent / "output" / "rank-glue-result.json"
FORMAT = "rank-glue/2"
SEED_FORMAT = "rank-glue/1"
WIDTH = 28
MODELS = ("native_colored_ES", "one_rank_cut", "two_rank_cuts", "one_cut_singleton_interfaces",
          "two_cuts_singleton_interfaces", "all_bernoulli_tanh", "independent_ES_upper", "direct_signed_Hadamard_audit")
WITNESS_COLUMNS = (0, 18, 19, 1, 2, 3, 4, 5)
OPEN_COLUMNS = (6, 20, 21, 7, 8, 9, 10)
MATCHINGS = ((0, 5), (1, 4), (2, 3))


def write(path, value):
    pending = path.with_suffix(".pending")
    pending.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    pending.replace(path)


def compile_sampler():
    source = HERE / "rank-glue.cpp"
    digest = sha256(source.read_bytes()).hexdigest()[:14]
    binary = RAW / f"rank-glue-{digest}"
    if not binary.exists():
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        str(source), "-o", str(pending)], check=True)
        pending.replace(binary)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary, digest


def replica(binary, digest, side, boundary, kept, burn, k):
    folder = RAW / boundary / f"L{side}"
    folder.mkdir(exist_ok=True, parents=True)
    name = f"replica-{k:02d}-{kept}-{burn}-{digest}"
    path = folder / f"{name}.npz"
    seeds = [int.from_bytes(sha256(f"{SEED_FORMAT}:{side}:{boundary}:{k}:{i}".encode()).digest()[:8], "big")
             for i in range(5)]
    if not path.exists():
        pending = folder / f"{name}.pending.bin"
        subprocess.run([str(arg) for arg in (binary, side, boundary, *seeds, burn, kept, pending)], check=True)
        values = np.fromfile(pending, dtype="=f8").reshape(kept, WIDTH)
        raw = folder / f"{name}.bin"
        pending.replace(raw)
        file = folder / f"{name}.pending.npz"
        np.savez_compressed(file, sample=values,
                            metadata=json.dumps({"seeds": seeds, "source_digest": digest, "burn": burn, "kept": kept}))
        file.replace(path)
    else:
        with np.load(path, allow_pickle=False) as archive:
            values = archive["sample"]
    if values.shape != (kept, WIDTH) or not np.isfinite(values).all():
        raise ValueError(f"invalid output at {path}")
    if (np.min(values[:, WITNESS_COLUMNS[:-1]]) < 0 or np.any(values[:, 2] > values[:, 1]+1e-14)
            or np.any(values[:, 3] > values[:, 2]+1e-14) or np.any(values[:, 19] > values[:, 18]+1e-14)):
        raise ValueError(f"invalid pointwise monotone witness at {path}")
    return values, path


def _audit(boundary, side):
    prefix = "periodic" if boundary == "torus" else "free"
    directory = HERE.parent / "output" / "raw" / "native-sign" / prefix / f"L{side}" / "audit-pairs"
    rows = []
    for path in sorted(directory.glob("replica-*.npz")):
        with np.load(path, allow_pickle=False) as archive:
            values = archive["sample"]
        if values.ndim != 2 or values.shape[1] != 8 or not np.isfinite(values).all():
            raise ValueError(f"unexpected independent native audit at {path}")
        rows.append(values.mean(axis=0))
    if len(rows) < 4:
        raise ValueError(f"at least four independent audit means required from {directory}")
    return np.stack(rows), directory


def _summarize(samples, audit):
    measurement = np.stack([row.mean(axis=0) for row in samples])

    def estimate(a, b):
        v = b[7]
        k_audit = (sum(b[i]*b[j] for i, j in MATCHINGS)-b[6])/v**2
        lower = 4*a[list(WITNESS_COLUMNS)]/v**2
        return np.r_[v, k_audit, lower, lower[1]-lower[2], lower[3]-lower[4], lower[2]-lower[5],
                     lower[0]-lower[1], lower[1]-lower[3]]

    result = estimate(measurement.mean(axis=0), audit.mean(axis=0))
    variance = np.zeros_like(result)
    for independent, fixed, flip in ((measurement, audit, False), (audit, measurement, True)):
        deleted = []
        for k in range(len(independent)):
            subset = np.delete(independent, k, axis=0).mean(axis=0)
            other = fixed.mean(axis=0)
            deleted.append(estimate(other, subset) if flip else estimate(subset, other))
        deleted = np.asarray(deleted)
        variance += (len(deleted)-1)*np.mean((deleted-deleted.mean(axis=0))**2, axis=0)
    labels = ("native_V", "independent_native_K_over_V_squared", *MODELS,
              "paired_one_cut_minus_two_cuts", "paired_one_singleton_minus_two_singletons", "paired_two_cuts_minus_tanh",
              "paired_native_minus_one_cut", "paired_one_cut_minus_one_singleton")
    estimates = {label: {"value": float(value), "replica_se": float(se)}
                 for label, value, se in zip(labels, result, np.sqrt(variance))}
    all_rows = np.concatenate(samples)
    cftp = {}
    for label, offset in (("side_L_over_2_interior", 12), ("side_L_over_4_interior", 15),
                          ("first_interface_components", 22), ("second_interface_components", 25)):
        edges, failures, past = all_rows[:, offset:offset+3].T
        cftp[label] = {"nonempty_groups": int(edges.sum()), "noncoalesced_groups": int(failures.sum()),
                       "max_backward_sweeps": int(past.max()),
                       "coalesced_every_nonempty_group": bool(np.all(failures == 0))}
    return {
        "normalized_conditional_witness": estimates,
        "native_audit_replicas": len(audit),
        "samples_with_positive_witness": {model: int((all_rows[:, column] > 0).sum())
                                          for model, column in zip(MODELS[:-1], WITNESS_COLUMNS)},
        "available_edge_open_fraction": {model: float(all_rows[:, column].sum()/all_rows[:, 11].sum())
                                         for model, column in zip(MODELS[:-1], OPEN_COLUMNS)},
        "conditional_sampler": cftp,
    }


def _exact_two_corner():
    signs = [s for s in product((-1, 1), repeat=4) if math.prod(s) == 1]
    p0, p1, w = Fraction(1, 5), Fraction(1, 3), Fraction(1, 2)
    full, independent, probe = [], [], []
    for mask in range(16):
        compatible = [(a, b) for a, b in product(signs, repeat=2)
                      if all(a[c] == b[c] for c in range(4) if mask >> c & 1)]
        k = mask.bit_count()
        dim_cost = min(k, 3)
        if len(compatible) != 64 // 2**dim_cost:
            raise ArithmeticError("edge rank cost is not the exact count of compatible corner signs")
        value = Fraction(sum(a[0]*a[1]*b[2]*b[3] for a, b in compatible), len(compatible))
        if value not in (0, 1):
            raise ArithmeticError("small-corner witness must be an exact indicator")
        probe.append(value)
        full.append(w**k/2**dim_cost)
        independent.append(p0**k*(1-p0)**(4-k))
    reference = sum(value*mass for value, mass in zip(probe, full))/sum(full)
    cut = sum(value*mass for value, mass in zip(probe, independent))
    low = [Fraction(1)] + [Fraction(0)]*15
    sweep_results = []
    for _ in range(4):
        for c in range(4):
            following = [Fraction(0)]*16
            bit = 1 << c
            for mask in range(16):
                base = mask & ~bit
                p = p1 if base.bit_count() == 3 else p0
                following[base] += low[mask]*(1-p)
                following[base | bit] += low[mask]*p
            low = following
        sweep_results.append(sum(value*mass for value, mass in zip(probe, low)))
    if not cut <= sweep_results[0] or not sweep_results == sorted(sweep_results) or not sweep_results[-1] <= reference:
        raise ArithmeticError("small-corner lower-coupling relation failed")
    return {"fixture": "two positive-product corners, four parallel color candidates, aligned native ratio 3/2",
            "probe": "color 0,1 at left times color 2,3 at right", "edge_connected_probability_if_dependent": str(p1),
            "edge_connected_probability_if_independent": str(p0), "full_native_witness": str(reference),
            "singleton_cut_witness": str(cut), "from_empty_sweeps_1_to_4_witness": list(map(str, sweep_results))}


def _strict_finite_witness(side):
    # Pick one explicit physical route in each non-anchor color. The desired
    # four original signs are fixed on their union by the single-site energy bound.
    corner = (0, 3, 5, 6)
    centers = [tuple(side//4 + side//2*(c >> (2-k) & 1) for k in range(3)) for c in corner]
    anchor = centers[0]
    visited = {anchor}
    edge_count = 0
    routes = []
    for center in centers:
        current = list(center)
        route = [center]
        visited.add(center)
        for k in range(3):
            while current[k] != anchor[k]:
                current[k] += 1 if current[k] < anchor[k] else -1
                route.append(tuple(current))
                visited.add(tuple(current))
                edge_count += 1
        routes.append(route)
    # Rationally bracket exp(2 beta) in (3/2, 8/5).
    x = 2*Fraction(221654626, 10**9)
    below = sum(x**k/math.factorial(k) for k in range(21))
    above = below + x**21/math.factorial(21)/(1-x/22)
    if not Fraction(3, 2) < below <= above < Fraction(8, 5):
        raise ArithmeticError("elementary beta bracket did not close")
    single = 1/(1+Fraction(8, 5)**6)
    one_center_mass = Fraction(1, (2*((side-1)//6)+1)**3)
    lower = 4*single**(4*len(visited))*Fraction(1, 5)**edge_count*one_center_mass**4
    with localcontext() as ctx:
        ctx.prec = 13
        decimal = str(Decimal(lower.numerator)/lower.denominator)
    return {"anchor": anchor, "colored_routes": routes, "constrained_sites": len(visited), "path_edges": edge_count,
            "positive_raw_K_lower_bound": str(lower), "decimal": decimal,
            "proof": "Force one fixed four-replica corner pattern on the route union. Each required original spin has conditional probability at least 1/(1+(8/5)^6). Open the route edges in the independent tangent lower law; each has probability above 1/5. The corner row at the anchor then identifies the four original window centers on one shared basis. The normalization for each center weight is bounded by its window support size."}


def run_case(binary, digest, side, boundary, kept, burn, replicas, workers):
    audit, source = _audit(boundary, side)
    draws = list(workers.map(lambda k: replica(binary, digest, side, boundary, kept, burn, k), range(replicas)))
    samples, path = zip(*draws)
    result = _summarize(samples, audit)
    return {"L": side, "boundary": boundary, "replicas": replicas, "kept_per_chain": kept, "burn": burn,
            "native_audit_source": str(source.relative_to(HERE.parent / "output")), "raw": [str(p.relative_to(HERE.parent / "output")) for p in path],
            **result}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, nargs="+", choices=(4, 8), default=(4, 8))
    parser.add_argument("--boundary", nargs="+", choices=("torus", "free"), default=("torus", "free"))
    parser.add_argument("--replicas", type=int, default=8)
    parser.add_argument("--kept", type=int, default=1024)
    parser.add_argument("--burn", type=int, default=512)
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    if args.replicas < 2 or args.kept < 1 or args.burn < 0:
        parser.error("need at least two chains, positive kept length, and nonnegative burn-in")
    RAW.mkdir(parents=True, exist_ok=True)
    binary, digest = compile_sampler()
    report = {
        "format": FORMAT,
        "beta": "0.221654626",
        "sampling": "four new independent native spin chains; freeze the full sitewise Hadamard amplitudes on every draw",
        "geometry": "all corner sites first impose their four-color product row. Every cut law is merged on the same original site-color basis and the original four window weights are kept",
        "conditional_rank": "Local quotient eliminates the fourth coordinate at each corner. A closed edge opens with odds exp(2J*r_u*r_v)-1 if its equality row is in the existing span, and half those odds otherwise",
        "rank_interpolation": "With rank r(S) measured in the quotient by all corner rows, the grouped endpoints have edge weights product(w_e) times 2^(-sum_g r(S_g)), while the original endpoint has 2^(-r(S)). Interpolate the rank exponents as (1-theta)*sum_g r(S_g)+theta*r(S).",
        "one_cut": "independent side L/2 child laws and a separate complete crossing-edge rank law. Its spatial components have at most eight sites and are sampled independently",
        "two_cuts": "split each child once more into independent side L/4 interiors and a ranked second-layer interface, while keeping the first-interface components. At L=4 the lower interface is the original side-two cube law, so these two full rank cuts coincide",
        "singleton_interfaces": "split every crossing group further into individual edges at tanh(J*r_u*r_v). For L=4 the two-cut singleton variant is exactly the all-edge independent lower law",
        "order_proof": "Rank increment for an edge can only decrease when the row set grows or its group grows. The common monotone edge heat bath puts the nested cut laws above independent tanh and below the native conditional law. Coupling from the past returns each local law on coalescence; the empty-end state at the cap remains a lower coupling. Original compatible ES bonds give the reference native witness. Opening all eligible edges with the ES probability is an upper reference for that witness.",
        "coalescence_cap_sweeps": 32,
        "witness": "The conditional sign product is exactly the span indicator on the merged geometry. Compute the exact indicator with binary signatures, and average the 24 color assignments. Multiply by four for the original K identity, and divide by independent native V squared",
        "uncertainty": "Independent native audit and simulation strata use whole-replica jackknife; inequalities hold for stationary amplitude expectations, while tabulated values are finite-chain estimates.",
        "exact_small_graph": _exact_two_corner(), "strict_positive_finite_witness": {str(l): _strict_finite_witness(l) for l in (4, 8)},
        "size": [],
    }
    if args.output.exists():
        existing = json.loads(args.output.read_text())
        if existing["format"] == report["format"]:
            report["size"] = existing["size"]
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        for boundary in args.boundary:
            for side in args.side:
                result = run_case(binary, digest, side, boundary, args.kept, args.burn, args.replicas, workers)
                key = lambda row: (row["boundary"], row["L"])
                report["size"] = sorted([row for row in report["size"] if key(row) != key(result)] + [result], key=key)
                write(args.output, report)
                selected = {name: result["normalized_conditional_witness"][name] for name in MODELS[:6]}
                print(f"{boundary} L{side}: {selected}; {result['conditional_sampler']}", flush=True)


if __name__ == "__main__":
    main()
