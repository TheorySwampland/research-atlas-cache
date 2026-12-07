"""Compare the split FK partitions on the original full-heat prefix."""

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import gzip
from itertools import islice, product
import json
import math
import multiprocessing
from pathlib import Path
import runpy
from statistics import mean, variance
import subprocess
from tempfile import TemporaryDirectory
from time import monotonic


HERE = Path(__file__).resolve().parent
WARM = runpy.run_path(str(HERE / "warm-partition.py"))
OUTER = WARM["OUTER"]
GEO = runpy.run_path(str(HERE / "two-boundary-geometry.py"))
DRAWS = 128
FRAMES = 2
SIZES = (64, 128, 256)
SUBSETS = (1, 2, 4)
NSEED = 64
DRAW_FIELDS = ("seed_largest", "two", "third_tail", "a1", "a2", "untouched", "two_joined",
               "h_blocks", "k_blocks", "joined_blocks", "rank", "r1", "r2", "r4")


def identity(row):
    return tuple(row[key] for key in ("side", "chain", "sample", "inner"))


def physical_region(shadow, original, inner, frozen):
    mass, arms, neighbors, _ = GEO["gate_graph"](shadow)
    regions, owner = GEO["partition"](neighbors, arms)
    attached = [r for r, (_, border, _) in enumerate(regions) if border]
    selected = max(attached, key=lambda r: (sum(mass[v] for v in regions[r][0]), -regions[r][0][0]))
    nodes, border, bundles = regions[selected]
    signature = (sum(mass[v] for v in nodes), len(nodes), list(border), NSEED + nodes[0], bundles)
    if signature != tuple(frozen[k] for k in ("gate_mass", "gates", "seed_ids", "lowest_gate", "bundles")):
        raise ValueError("largest attached gate component does not match the geometry archive")

    model = OUTER["warm_model"](original, shadow, inner)
    if model["seeds"] != NSEED or model["mass"][NSEED:] != mass:
        raise ValueError("raw gate ordering disagrees with the full thermal graph")
    attached = set(attached)
    retained = list(range(NSEED)) + [NSEED + v for v, r in enumerate(owner) if r in attached]
    labels = {v: i for i, v in enumerate(retained)}
    model["mass"] = [model["mass"][v] for v in retained]
    model["edges"] = [(labels[a], labels[b], j, d) for a, b, j, d in model["edges"] if a in labels and b in labels]
    inside = [labels[NSEED + v] for v in sorted(nodes)]
    ports = sorted(border, key=lambda v: (-model["mass"][v], v))
    return model, inside, ports


def forest_join(h, k, sites):
    """Join two restricted equivalence relations independently of the C++ forest."""
    parent = {v: v for v in sites}
    first_h, first_k = {}, {}

    def root(v):
        while parent[v] != v:
            v = parent[v]
        return v

    for v in sites:
        parent[root(v)] = root(first_h.setdefault(h[v], v))
        parent[root(v)] = root(first_k.setdefault(k[v], v))
    roots = {v: root(v) for v in sites}
    counts = (len(first_h), len(first_k), len(set(roots.values())))
    return roots, (*counts, len(sites) - counts[0] - counts[1] + counts[2])


def verify_draw(draw, seed_mass, ports):
    scalars, h, k = draw
    if any(not 0 <= x <= i or p[x] != x for p in (h, k) for i, x in enumerate(p)):
        raise ValueError("noncanonical side partition")
    pset = set(ports)
    if any(i != h[i] and (i not in pset or h[i] not in pset) for i in range(len(h))):
        raise ValueError("side H connected a seed outside its boundary")
    whole, _ = forest_join(h, k, range(len(seed_mass)))
    inside_rank = forest_join(h, k, ports)[1]
    subsets = tuple(forest_join(h, k, ports[:t])[1][-1] for t in SUBSETS)
    external, merged = Counter(), Counter()
    for v, mass in enumerate(seed_mass):
        external[k[v]] += mass
        merged[whole[v]] += mass
    touches = {k[v] for v in ports}
    ranked = sorted(touches, key=lambda v: (-external[v], v))
    a1, a2 = ([external[v] for v in ranked[:2]] + [0, 0])[:2]
    same = len(ranked) >= 2 and whole[ranked[0]] == whole[ranked[1]]
    untouched = max((n for v, n in external.items() if v not in touches), default=0)
    expected = (max(merged.values()), max(untouched, a1 + a2 * same), sum(external[v] for v in ranked[2:]),
                a1, a2, untouched, int(same), *inside_rank, *subsets)
    if expected != tuple(scalars):
        raise ValueError(f"archived partition labels do not reproduce readouts: {expected=} {scalars=}")


def draw_rows(binary, model, inside, ports, order, draws, seed):
    raw = OUTER["encode"](model)
    head, rest = raw.split("\n", 1)
    prefix = f"{draws} {seed} {order} {len(ports)} {len(inside)} {head}\n"
    prefix += " ".join(map(str, ports)) + "\n" + " ".join(map(str, inside)) + "\n"
    run = subprocess.run([binary], input=prefix + rest, text=True, capture_output=True, check=False)
    if run.returncode:
        raise RuntimeError(f"split FK sampler failed: {run.stderr.strip()}")
    header, *lines = run.stdout.splitlines()
    nseed = model["seeds"]
    width, storage, attached, retained, sampling_width, *response = header.split()
    result = {"width": int(width), "table_bytes": int(storage), "retained": int(retained),
              "attached": int(attached), "sampling_width": int(sampling_width), "response": list(map(float, response))}
    if len(lines) != draws or len(response) != nseed or result["attached"] != len(model["mass"]):
        raise ValueError("split sampler returned an incomplete result")
    rows = []
    cut = len(DRAW_FIELDS)
    for line in lines:
        values = list(map(int, line.split()))
        if len(values) != cut + 2 * nseed:
            raise ValueError("split sampler returned an incomplete partition")
        draw = (values[:cut], values[cut:cut+nseed], values[cut+nseed:])
        verify_draw(draw, model["mass"][:nseed], ports)
        rows.append(draw)
    return result, rows


def check_small(binary):
    # A single H gate with three seed arms and a K edge makes exactly four
    # physical bonds. The paired open-arm event also exercises r=1.
    edges = [(0, 3, .32, 0.), (1, 3, .52, 0.), (2, 3, .71, 0.), (0, 1, .28, 0.)]
    model = {"seeds": 3, "mass": [11, 9, 8, 7], "edges": edges, "stars": []}
    result, draws = draw_rows(binary, model, [3], [0, 1, 2], 0, 8192, 904118)
    OUTER["verify_responses"](result["response"], WARM["enumerate_small"](model)[0])
    expected = Counter()
    for mask in product((0, 1), repeat=4):
        h = [0, 1, 2]
        together = [i for i in range(3) if mask[i]]
        for i in together:
            h[i] = together[0]
        k = [0, 0 if mask[3] else 1, 2]
        _, full = forest_join(h, k, range(3))
        gate_isolated = not together
        density = 2**(full[2] + gate_isolated) * math.prod(
            math.expm1(2*j) for opened, (_, _, j, _) in zip(mask, edges, strict=True) if opened)
        expected[tuple(h), tuple(k)] += density
    observed = Counter((tuple(h), tuple(k)) for _, h, k in draws)
    normalizer = sum(expected.values())
    if set(observed) - set(expected):
        raise ValueError("small sampler produced an impossible split partition")
    for key, density in expected.items():
        p = density / normalizer
        if abs(observed[key] / len(draws) - p) > 6 * math.sqrt(p * (1-p) / len(draws)):
            raise ValueError("small split partition law disagrees with physical FK enumeration")


def readouts(draws):
    scores = [row[0] for row in draws]
    by_key = dict(zip(DRAW_FIELDS, zip(*scores, strict=True), strict=True))
    seed, two, r = (by_key[k] for k in ("seed_largest", "two", "rank"))
    gap = [a-b for a, b in zip(seed, two, strict=True)]
    values = {k: mean(by_key[k]) for k in ("seed_largest", "two", "third_tail", "rank")}
    has_gap = [x > 0 for x in gap]
    has_rank = [i > 0 for i in r]
    values.update(gap=mean(gap), prob_gap=mean(has_gap), prob_rank=mean(has_rank),
                  rank_counts=dict(Counter(r)), full_minus_ext=0)
    mc_var = {k: variance(x) / len(x) for k, x in
              (("seed_largest", seed), ("gap", gap), ("two", two), ("third_tail", by_key["third_tail"]),
               ("rank", r), ("prob_gap", has_gap), ("prob_rank", has_rank))}
    for t in (0, *SUBSETS):
        target = by_key[f"r{t}"] if t else [0] * len(scores)
        delta = [a-b for a, b in zip(r, target, strict=True)]
        w = [math.ldexp(1., -d) for d in delta]
        z = mean(w)
        weighted = [m * x for m, x in zip(seed, w, strict=True)]
        m_weighted = mean(weighted)
        projected = m_weighted / z
        # Conditional Monte Carlo variance for the ratio uses its first-order
        # linearization, with the seed contrast paired on the same draws.
        lin = [(m - projected) * x / z for m, x in zip(seed, w, strict=True)]
        w2 = mean(x*x for x in w)
        invw = mean(math.ldexp(1., d) for d in delta)
        values[f"t{t}"] = {"e_weight": z, "e_weight2": w2, "e_seed_weight": m_weighted,
                           "e_inv_weight": invw, "projected_seed": projected,
                           "ess_warm_to_projected": z*z/w2,
                           "ess_projected_to_warm": 1/(z*invw),
                           "seed_contrast": mean(seed) - projected,
                           "project_mc_var": variance(lin) / len(lin),
                           "contrast_mc_var": variance(m-x for m, x in zip(seed, lin, strict=True)) / len(lin)}
    values["mc_var"] = mc_var
    return values


def collect(binary, path, side, chain, archive, frozen):
    start = monotonic()
    output = []
    with (gzip.open(path, "rt") as physical, gzip.open(OUTER["BASE"]["DATA"] / path.name, "rt") as inside):
        for sample, (a, b) in enumerate(zip(islice(physical, FRAMES), islice(inside, FRAMES), strict=True)):
            complete, original = map(json.loads, (a, b))
            if any(tuple(record[k] for k in ("side", "chain", "sample")) != (side, chain, sample)
                   for record in (complete, original)):
                raise ValueError("native archives do not share the same sample identities")
            for rep, shadow in enumerate(complete["shadows"]):
                ident = (side, chain, sample, rep)
                reference = archive[ident]
                model, selected, ports = physical_region(shadow, original, rep, frozen[ident])
                seed = WARM["seed_for"](f"region-rank/1/{ident}")
                result, draws = draw_rows(binary, model, selected, ports, reference["order"], DRAWS, seed)
                error = WARM["verify_warm"](result, reference)
                result.pop("response")
                output.append({**dict(zip(("side", "chain", "sample", "inner"), ident, strict=True)),
                               "geometry": frozen[ident], "ports_by_seed_mass": ports,
                               "seed_mass": model["mass"][:NSEED], "rng": seed, "anchor_max_error": error,
                               "sampler": result, "readouts": readouts(draws), "draws": draws})
    if len(output) != FRAMES * 2:
        raise ValueError("incomplete chain prefix")
    print(f"L={side} chain={chain}: {len(output)} full FK geometries in {monotonic() - start:.2f} s", flush=True)
    return output


def summarize(side, rows):
    by_chain = [[r["readouts"] for r in rows if r["chain"] == chain] for chain in range(4)]
    if any(len(x) != 2 * FRAMES for x in by_chain):
        raise ValueError("four complete original chains are required")

    def estimate(key, scale=1., denominator=None, mc_variance=None):
        chains = [mean(map(key, chain)) for chain in by_chain]
        denom = [mean(map(denominator, chain)) for chain in by_chain] if denominator else [scale] * 4
        out = OUTER["SEPARATOR"]["estimate"](chains, denom, True)
        out["chain_mean"] = chains
        if mc_variance:
            individual = [mc_variance(v) for chain in by_chain for v in chain]
            out["conditional_mc_se"] = math.sqrt(sum(individual)) / (len(individual) * scale)
        return out

    scale = side**2.25
    mass_metrics = ("seed_largest", "two", "gap", "third_tail", "full_minus_ext")
    measures = {k: estimate(lambda r: r[k], scale, mc_variance=lambda r: r["mc_var"].get(k, 0))
                for k in mass_metrics}
    measures.update({k: estimate(lambda r: r[k], mc_variance=lambda r: r["mc_var"].get(k, 0))
                     for k in ("rank", "prob_rank", "prob_gap")})
    for k in ("gap", "third_tail"):
        measures[k + "_fraction_of_seed"] = estimate(lambda r: r[k], denominator=lambda r: r["seed_largest"])
    for t in (0, *SUBSETS):
        part = f"t{t}"
        measures[part] = {k: estimate(lambda r: r[part][k]) for k in
                          ("e_weight", "e_weight2", "ess_warm_to_projected", "ess_projected_to_warm")}
        for key, mc in (("projected_seed", "project_mc_var"), ("seed_contrast", "contrast_mc_var")):
            measures[part][key] = estimate(lambda r: r[part][key], scale, mc_variance=lambda r: r[part][mc])
    hist = Counter()
    for row in rows:
        hist.update(row["readouts"]["rank_counts"])
    return {"graphs": len(rows), "draws": len(rows) * DRAWS, "rank_counts": dict(sorted(hist.items())),
            "min_ports": min(len(r["ports_by_seed_mass"]) for r in rows),
            "max_ports": max(len(r["ports_by_seed_mass"]) for r in rows),
            "width_max": max(r["sampler"]["width"] for r in rows),
            "sampling_width_max": max(r["sampler"]["sampling_width"] for r in rows),
            "anchor_max_error": max(r["anchor_max_error"] for r in rows), "measures": measures}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    if args.workers < 1:
        parser.error("--workers must be positive")
    paths = OUTER["CORE"]["files"]()
    with gzip.open(HERE / "outer-response-rows.jsonl.gz", "rt") as source:
        archive = {identity(r): r for r in map(json.loads, source)}
    frozen = {identity(r): r for r in json.loads((HERE / "two-boundary-geometry.json").read_text())[
        "largest_attached_per_graph"]}
    expected = set(product(SIZES, range(4), range(FRAMES), range(2)))
    if set(archive) != expected or not expected <= set(frozen) or any(r["status"] != "exact" for r in archive.values()):
        raise ValueError("the frozen full-heat geometry prefix is incomplete")
    by_size = defaultdict(list)
    with TemporaryDirectory(prefix="region-rank-") as scratch:
        tmp = Path(scratch)
        binary = tmp / "rank"
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        HERE / "region-rank.cpp", "-o", binary], check=True)
        check_small(binary)
        with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
            futures = [pool.submit(collect, binary, paths[side, chain], side, chain, archive, frozen)
                       for side in SIZES for chain in range(4)]
            for future in as_completed(futures):
                values = future.result()
                side = values[0]["side"]
                by_size[side].extend(values)
                if len(by_size[side]) == 8 * FRAMES:
                    measures = summarize(side, by_size[side])["measures"]
                    print(f"L={side}: paired loss {measures['gap']['mean']:.6f} "
                          f"± {measures['gap']['se']:.6f} per L^2.25", flush=True)
    all_rows = sorted((r for rows in by_size.values() for r in rows), key=identity)
    if len(all_rows) != len(expected) or {identity(r) for r in all_rows} != expected:
        raise ValueError("there is no complete common prefix")
    with gzip.open(HERE / "region-rank-rows.jsonl.gz", "wt", compresslevel=6) as out:
        for row in all_rows:
            out.write(json.dumps(row, separators=(",", ":")) + "\n")
    summary = {"frames_per_chain": FRAMES, "draws_per_geometry": DRAWS, "draw_fields": DRAW_FIELDS,
               "mass_convention": "physics seed masses only, assigned once to K",
               "draw_format": ["draw_fields", "H_seed_labels", "K_seed_labels"],
               "summary": {str(side): summarize(side, by_size[side]) for side in SIZES}}
    (HERE / "region-rank-result.json").write_text(json.dumps(summary, indent=2) + "\n")


if __name__ == "__main__":
    main()
