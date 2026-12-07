"""Compare exact thermal outer-seam responses to the archived two outer draws."""

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import gzip
from itertools import islice, product
import json
import math
import multiprocessing
from pathlib import Path
import runpy
from statistics import mean
import subprocess
from tempfile import TemporaryDirectory
from time import monotonic


HERE = Path(__file__).resolve().parent
CORE = runpy.run_path(str(HERE / "outer-core.py"))
FUSION = runpy.run_path(str(HERE / "seam-fusion.py"))
SEPARATOR = runpy.run_path(str(HERE / "separator-spin.py"))
LEGACY, BASE = (FUSION[key] for key in ("LEGACY", "BASE"))
BETA = FUSION["BETA"]
SEEDS, PORTS = FUSION["SEEDS"], FUSION["PORTS"]
ESTIMATES = (
    "warm_max", "old_shadow_max", "old_max_after_mean", "old_at_warm_anchor", "warm_at_mass_anchor",
    "old_at_mass_anchor", "difference_shadow_max", "difference_max_after_mean", "difference_warm_anchor",
    "difference_mass_anchor",
)


def encode(model):
    mass, edges, stars, seeds = (model[key] for key in ("mass", "edges", "stars", "seeds"))
    lines = [f"{len(mass)} {len(edges)} {len(stars)} {seeds}", " ".join(map(str, mass))]
    lines.extend(f"{a} {b} {j} {d}" for a, b, j, d in edges)
    for arms, copies, mass in stars:
        lines.append(f"{len(arms)} {copies} {mass} " + " ".join(f"{i} {j}" for i, j in arms))
    return "\n".join(lines) + "\n"


def warm_model(original, shadow, rep):
    model = {"seeds": SEEDS, "mass": [], "edges": [], "stars": []}
    edges, stars = model["edges"], model["stars"]
    masses = [m for parent in original["parents"] for m in parent["masses"]]
    model["mass"] = masses
    for slot, (parent, reports) in enumerate(zip(original["parents"], shadow["gates"], strict=True)):
        offset = slot * PORTS
        for (a, b), n in zip(BASE["PAIRS"], parent["direct"], strict=True):
            if n:
                edges.append((offset + a, offset + b, BETA * n, 0.))
        residual = LEGACY["residual_profile"](parent["independent"][rep], reports)
        for i, n, copies, mass in residual["pendant"]:
            stars.append(([(offset + i, BETA * n)], copies, mass))
        for contacts, copies, mass in residual["multi"]:
            arms = [(offset + i, BETA * n) for i, n in enumerate(contacts) if n]
            stars.append((arms, copies, mass))
        for size, contacts in reports:
            gate = len(masses)
            masses.append(size)
            for i, n in enumerate(contacts):
                if n:
                    edges.append((offset + i, gate, BETA * n, 0.))
    edges.extend((a, b, BETA * n, 0.) for a, b, n in shadow["outer"])
    if sorted(edge[:3] for edge in edges if edge[1] < SEEDS and edge[0] // PORTS != edge[1] // PORTS) != [
        (a, b, BETA * n) for a, b, n in original["outer"]
    ]:
        raise ValueError("the complete outer record changed the direct seed couplings")
    return model


def solve(binary, model, timeout=None):
    result = subprocess.run([binary], input=encode(model), capture_output=True, text=True, timeout=timeout)
    if result.returncode:
        raise RuntimeError(f"outer thermal response failed: {result.stderr.strip()}")
    status, width, vertices, retained, order, storage, states, *values = result.stdout.split()
    if status not in ("exact", "width", "memory") or (len(values) != model["seeds"] if status == "exact" else values):
        raise ValueError("unexpected outer solver output")
    return {"status": status, "width": int(width), "vertices": int(vertices), "retained": int(retained),
            "order": int(order), "table_bytes_bound": int(storage), "states_one_pass": int(states),
            "response": [float(value) for value in values]}


def old_model(row):
    return {"seeds": len(row["w"]), "mass": row["base"], "stars": row["factors"],
            "edges": [(*edge, bonus) for edge, bonus in zip(row["edges"], row["edge_bonus"], strict=True)]}


def exhaustive(model):
    count = len(model["mass"])
    states = []
    for s in product((-1, 1), repeat=count):
        marks = sum(a * spin for a, spin in zip(model["mass"], s, strict=True))
        density = 0.
        for a, b, j, bonus in model["edges"]:
            density += j * s[a] * s[b]
            marks -= .5 * math.expm1(-2 * j) * bonus * (s[a] + s[b])
        for arms, copies, mass in model["stars"]:
            h = sum(j * s[i] for i, j in arms)
            density += copies * math.log(math.cosh(h))
            marks += mass * math.tanh(h)
        states.append((math.exp(density), marks, s))
    norm = sum(p for p, _, _ in states)
    return [sum(p * mass * s[i] for p, mass, s in states) / norm for i in range(model["seeds"])]


def verify_responses(seen, expected):
    error = max(abs(a - b) for a, b in zip(seen, expected, strict=True))
    if any(not math.isclose(a, b, rel_tol=5e-10, abs_tol=1e-9) for a, b in zip(seen, expected, strict=True)):
        raise ValueError(f"exact thermal response validation discrepancy {error}")
    return error


def check_small(binary):
    model = {"seeds": 3, "mass": [4., 6., 8., 11., 15., 2., 3.],
             "edges": [(0, 3, .42, 5.), (0, 4, .2, 0.), (1, 3, .75, 0.), (1, 4, .82, 0.),
                       (2, 4, .98, 0.), (3, 4, .63, 0.), (5, 6, 7., 0.)],
             "stars": [([(0, .7), (1, .4), (4, 1.4)], 2, 9.5), ([(2, .27)], 3, 5.)]}
    answer = solve(binary, model)
    if answer["status"] != "exact" or answer["retained"] != 5:
        raise ValueError("small exact response or seed-free peel check failed")
    verify_responses(answer["response"], exhaustive(model))


def metrics(warm, old, mass_seed):
    average = [mean(pair) for pair in zip(*old, strict=True)]
    best = max(range(len(warm)), key=warm.__getitem__)
    vals = {"warm_max": warm[best], "old_shadow_max": mean(max(row) for row in old),
            "old_max_after_mean": max(average), "old_at_warm_anchor": average[best],
            "warm_at_mass_anchor": warm[mass_seed], "old_at_mass_anchor": average[mass_seed],
            "warm_anchor": best, "bare_mass_anchor": mass_seed}
    vals["difference_shadow_max"] = vals["warm_max"] - vals["old_shadow_max"]
    vals["difference_max_after_mean"] = vals["warm_max"] - vals["old_max_after_mean"]
    vals["difference_warm_anchor"] = vals["warm_max"] - vals["old_at_warm_anchor"]
    vals["difference_mass_anchor"] = vals["warm_at_mass_anchor"] - vals["old_at_mass_anchor"]
    return vals


def run_chain(binary, old_binary, side, chain, complete_path, frames, timeout):
    name = f"free-{side}-{chain}.jsonl.gz"
    beginning = monotonic()
    old_by_frame = {}
    start_seen = set()
    with gzip.open(HERE / "seam-fusion-factors" / name, "rt") as source:
        for line in source:
            row = json.loads(line)
            if row["sample"] >= frames:
                break
            if row["variant"] != "fused-all":
                continue
            ident = (row["sample"], row["inner"], row["outer"])
            if (row["side"], row["chain"]) != (side, chain) or ident in start_seen:
                raise ValueError(f"bad archived two-draw ID at {side=} {chain=}")
            start_seen.add(ident)
            old_by_frame[ident] = row
    expected = set(product(range(frames), range(2), range(2)))
    if start_seen != expected:
        raise ValueError("the old two-draw prefix is incomplete")
    ordered = [old_by_frame[key] for key in sorted(expected)]
    precalculated = SEPARATOR["solve"](old_binary, [SEPARATOR["encode"](row, 0, 0) for row in ordered])
    legacy = {}
    check_error = 0.
    for key, row, fields in zip(sorted(expected), ordered, precalculated, strict=True):
        expected_response = fields[1:65]
        got = solve(binary, old_model(row), timeout)
        check_error = max(check_error, verify_responses(got["response"], expected_response))
        legacy[key] = expected_response

    output = []
    with (gzip.open(complete_path, "rt") as complete,
          gzip.open(BASE["DATA"] / name, "rt") as inner):
        for sample, (one, two) in enumerate(zip(islice(complete, frames), islice(inner, frames), strict=True)):
            outer, original = map(json.loads, (one, two))
            if any((r["side"], r["chain"], r["sample"]) != (side, chain, sample) for r in (outer, original)):
                raise ValueError(f"unaligned full outgoing geometry at {side=} {chain=} {sample=}")
            for rep, shadow in enumerate(outer["shadows"]):
                start = monotonic()
                model = warm_model(original, shadow, rep)
                old = [legacy[sample, rep, outer] for outer in range(2)]
                try:
                    solved = solve(binary, model, timeout)
                except subprocess.TimeoutExpired:
                    solved = {"status": "timeout", "response": [], "vertices": len(model["mass"])}
                out = {"side": side, "chain": chain, "sample": sample, "inner": rep, "seconds": monotonic() - start,
                       "old_responses": old, **solved}
                if solved["status"] == "exact":
                    seed = max(range(SEEDS), key=model["mass"].__getitem__)
                    out.update(metrics(solved["response"], old, seed))
                output.append(out)
                if sample < 2 or (sample + 1) % 8 == 0 or out["status"] != "exact":
                    print(f"L={side} chain={chain} frame={sample}/{rep} {out['status']} width={out.get('width')} "
                          f"{out['seconds']:.2f}s warm={out.get('warm_max')} fixed_delta={out.get('difference_warm_anchor')}",
                          flush=True)
    if len(output) != 2 * frames:
        raise ValueError("full outgoing prefix is incomplete")
    print(f"L={side} chain={chain} total {monotonic() - beginning:.1f}s", flush=True)
    return output, check_error


def summary(rows, side, frames):
    select = [r for r in rows if r["sample"] < frames]
    exact = [r for r in select if r["status"] == "exact"]
    missed = [{key: r[key] for key in ("chain", "sample", "inner", "status", "width") if key in r}
              for r in select if r["status"] != "exact"]
    stats = {"available": len(exact), "expected": 8 * frames, "unresolved": missed}
    if exact:
        stats["exact_width"] = [min(r["width"] for r in exact), max(r["width"] for r in exact)]
        stats["table_bytes_bound_max"] = max(r["table_bytes_bound"] for r in exact)
    if len(exact) == 8 * frames:
        chains = {name: [mean(r[name] for r in exact if r["chain"] == c) for c in range(4)] for name in ESTIMATES}
        norm = [side**2.25] * 4
        stats["raw_chain_means"] = chains
        stats["per_L9over4"] = {key: SEPARATOR["estimate"](values, norm, paired=True) for key, values in chains.items()}
        if side >= 128:
            denominator = [64 * SEPARATOR["full_native"](side // 4, chain) for chain in range(4)]
            stats["per_64_free_grandchildren"] = {
                key: SEPARATOR["estimate"](values, denominator, paired=False) for key, values in chains.items()
            }
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=(64, 128, 256), default=(64, 128, 256))
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--frames", type=int, choices=(1, 2, 32), default=2)
    parser.add_argument("--timeout", type=float, default=180.)
    args = parser.parse_args()
    if args.workers < 1 or args.timeout <= 0 or len(set(args.sides)) != len(args.sides):
        parser.error("use positive resource parameters and distinct sides")
    if args.frames > 2 and 256 in args.sides:
        parser.error("the expansion covers L=64 and 128 only")
    start = monotonic()
    paths = CORE["files"]()
    output, errors = [], []
    with TemporaryDirectory(prefix="true-outer-response-") as scratch:
        binary = Path(scratch) / "outer"
        old_binary = Path(scratch) / "inner"
        for out, source in ((binary, "outer-response.cpp"), (old_binary, "separator-spin.cpp")):
            subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", HERE / source,
                            "-o", out], check=True)
        check_small(binary)
        with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
            jobs = [pool.submit(run_chain, binary, old_binary, side, chain, paths[side, chain],
                                args.frames, args.timeout) for side in args.sides for chain in range(4)]
            for future in as_completed(jobs):
                computed, old_error = future.result()
                output.extend(computed)
                errors.append(old_error)
    output.sort(key=lambda r: tuple(r[k] for k in ("side", "chain", "sample", "inner")))
    report = {"frames_per_chain": args.frames, "timeout": args.timeout, "seconds": monotonic() - start,
              "max_old_vector_check_error": max(errors), "sizes": {}}
    prefix_lengths = sorted({1, min(args.frames, 2), args.frames})
    for side in args.sides:
        rows = [r for r in output if r["side"] == side]
        report["sizes"][side] = {f"prefix_{n}": summary(rows, side, n) for n in prefix_lengths}
    stem = "outer-response-expanded" if args.frames > 2 else "outer-response"
    (HERE / f"{stem}-result.json").write_text(json.dumps(report, indent=2) + "\n")
    with ((HERE / f"{stem}-rows.jsonl.gz").open("wb") as out,
          gzip.GzipFile(filename="", fileobj=out, mode="wb", mtime=0) as file):
        for row in output:
            file.write((json.dumps(row, separators=(",", ":")) + "\n").encode())


if __name__ == "__main__":
    main()
