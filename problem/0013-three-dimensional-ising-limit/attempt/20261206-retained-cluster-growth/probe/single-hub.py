"""Read H-component gate masses on the frozen physical-rank draws."""

from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
import gzip
from itertools import islice, product
import json
from math import sqrt
from pathlib import Path
import runpy
from statistics import mean, stdev, variance
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "physical-rank.py"))
REGION, OUTER = BASE["REGION"], BASE["OUTER"]
FRAMES, DRAWS, SIZES = (BASE[k] for k in ("FRAMES", "DRAWS", "SIZES"))
FIELDS = ("multi_sum", "multi_max", "leader_multi_sum", "leader_multi_max", "gain",
          "seed_only_gain", "baseline", "one_winner", "multi_event", "leader_multi_event",
          "pure_multi_sum", "pure_multi_max", "pure_leader_sum", "pure_leader_max",
          "pure_multi_gain", "pure_multi_event", "pure_leader_event", "physical_k_baseline",
          "physical_pure_multi_winner", "physical_pure_multi_gain", "physical_leader_sum",
          "physical_leader_max", "physical_leader_event", "R0", "R1", "R2", "Y",
          "Y_minus_R0", "Y_minus_R1", "Y_minus_R2", "R1_minus_R0", "R2_minus_R1")


def merge_budget(external_weights, w_by_groups, physical_winner):
    groups = {1 << i for i, mass in enumerate(external_weights) if mass}
    edges = [mask for mask in w_by_groups if mask.bit_count() > 1]

    def score(selected):
        seeds = sum(external_weights[bit.bit_length()-1] for bit in groups if bit & selected)
        incident = sum(w for mask, w in w_by_groups.items() if mask & selected)
        return seeds + incident

    r0 = max(map(score, groups))
    r1 = max([r0, *map(score, edges)])
    joined = {e|f for i, e in enumerate(edges) for f in edges[:i] if e & f}
    r2 = max([r1, *map(score, joined)])
    components = groups.copy()
    for e in edges:
        merged = e
        touching = [c for c in components if c & e]
        for c in touching:
            merged |= c
            components.remove(c)
        components.add(merged)
    full = max(map(score, components))
    if abs(full-physical_winner) > 1e-6 or not r0 <= r1 <= r2 <= full+1e-6:
        raise ValueError("incidence hypergraph does not reproduce the physical winner")
    return (r0, r1, r2, physical_winner, physical_winner-r0, physical_winner-r1,
            physical_winner-r2, r1-r0, r2-r1)


def read_draw(weights, external_weights, pure_arms, h, k, ports, masses, physical_winner):
    groups = defaultdict(set)
    for site in ports:
        groups[h[site]].add(k[site])
    if any(w and (h[i] != i or i not in groups) for i, w in enumerate(weights)):
        raise ValueError("H gate mass assigned to a component without a port")
    bare = Counter()
    for label, mass in zip(k, masses, strict=True):
        bare[label] += mass
    leader = min(bare, key=lambda i: (-bare[i], i))
    baseline = bare[leader]
    multi, with_leader = [], []
    winner = seed_only = baseline
    for label, external in groups.items():
        w = weights[label]
        seed_mass = sum(bare[j] for j in external)
        winner = max(winner, w + seed_mass)
        seed_only = max(seed_only, seed_mass)
        if w > 0 and len(external) >= 2:
            multi.append(w)
            if leader in external:
                with_leader.append(w)
    pure_multi, pure_leader = [], []
    pure_best = baseline
    if any(external_weights[j] < w for j, w in bare.items()) or any(
            w and i != k[i] for i, w in enumerate(external_weights)):
        raise ValueError("invalid K physical mass assignment")
    physical_leader = min(bare, key=lambda i: (-external_weights[i], i))
    physical_baseline = external_weights[physical_leader]
    physical_best = physical_baseline
    physical_leader_weights = []
    pure_by_h = Counter()
    w_by_groups = Counter()
    for w, mask in pure_arms:
        terminals = [i for i in ports if mask & (1 << i)]
        if len(terminals) != mask.bit_count() or not terminals or w <= 0:
            raise ValueError("invalid pure gate arms")
        labels = {h[i] for i in terminals}
        if len(labels) != 1:
            raise ValueError("pure gate component crosses H components")
        pure_by_h[labels.pop()] += w
        external = {k[i] for i in terminals}
        w_by_groups[sum(1 << j for j in external)] += w
        if len(external) >= 2:
            pure_multi.append(w)
            pure_best = max(pure_best, w + sum(bare[j] for j in external))
            if leader in external:
                pure_leader.append(w)
            physical_best = max(physical_best, w + sum(external_weights[j] for j in external))
            if physical_leader in external:
                physical_leader_weights.append(w)
    if any(pure_by_h[i] != w for i, w in enumerate(weights)):
        raise ValueError("pure gate components do not reconstruct every ported H component")
    return (sum(multi), max(multi, default=0), sum(with_leader), max(with_leader, default=0),
            winner-baseline, seed_only-baseline, baseline, winner, int(bool(multi)), int(bool(with_leader)),
            sum(pure_multi), max(pure_multi, default=0), sum(pure_leader), max(pure_leader, default=0),
            pure_best-baseline, int(bool(pure_multi)), int(bool(pure_leader)), physical_baseline,
            physical_best, physical_best-physical_baseline, sum(physical_leader_weights),
            max(physical_leader_weights, default=0), int(bool(physical_leader_weights)),
            *merge_budget(external_weights, w_by_groups, physical_winner))


def collect(binary, key, path, region, physical, thermal):
    side, chain = key
    output = []
    with gzip.open(path, "rt") as complete, gzip.open(OUTER["BASE"]["DATA"] / path.name, "rt") as inner:
        for sample, (a, b) in enumerate(zip(islice(complete, FRAMES), islice(inner, FRAMES), strict=True)):
            geometry, leaves = map(json.loads, (a, b))
            if any((r["side"], r["chain"], r["sample"]) != (side, chain, sample) for r in (geometry, leaves)):
                raise ValueError("geometry identity changed")
            for rep, shadow in enumerate(geometry["shadows"]):
                ident = (side, chain, sample, rep)
                r, p = region[ident], physical[ident]
                model, inside, ports = REGION["physical_region"](shadow, leaves, rep, r["geometry"])
                masses = model["mass"][:model["seeds"]]
                gate_mass = sum(model["mass"][i] for i in inside)
                order = thermal[ident]["order"]
                if (masses != r["seed_mass"] or ports != r["ports_by_seed_mass"] or
                        gate_mass != r["geometry"]["gate_mass"] or p["core_rng"] != r["rng"]):
                    raise ValueError("frozen H or seed identities changed")
                head, body = OUTER["encode"](model).split("\n", 1)
                args = [DRAWS, p["core_rng"], p["pendant_rng"], p["anchor"], order, len(ports), len(inside)]
                inputs = " ".join(map(str, args)) + " " + head + "\n"
                inputs += " ".join(map(str, ports)) + "\n" + " ".join(map(str, inside)) + "\n" + body
                run = subprocess.run([binary], input=inputs, text=True, capture_output=True)
                if run.returncode:
                    raise RuntimeError(run.stderr)
                _, *lines = run.stdout.splitlines()
                draws, hub_weights, pure_records, k_weights = [], [], [], []
                checked, max_error = 0, 0.
                for line, old, (_, h, k) in zip(lines, p["draws"], r["draws"], strict=True):
                    tokens = line.split()
                    n = len(masses)
                    if list(map(float, tokens[:4])) != old or list(map(int, tokens[4:4+2*n])) != h+k:
                        raise ValueError(f"archived realization changed at {ident}, draw {len(draws)}")
                    weights = list(map(int, tokens[4+2*n:4+3*n]))
                    external_weights = list(map(float, tokens[4+3*n:4+4*n]))
                    count, error = tokens[4+4*n:6+4*n]
                    checked += int(count)
                    max_error = max(max_error, float(error))
                    pure_values = iter(map(int, tokens[6+4*n:]))
                    pure_arms = list(zip(pure_values, pure_values, strict=True))
                    if len(weights) != n or min(weights) < 0 or sum(weights) > gate_mass:
                        raise ValueError("invalid H weights")
                    obs = read_draw(weights, external_weights, pure_arms, h, k, ports, masses, old[1])
                    if obs[FIELDS.index("one_winner")] > old[1]:
                        raise ValueError("single H candidate exceeds physical winner")
                    if obs[FIELDS.index("physical_pure_multi_winner")] > old[1] + 1e-6:
                        raise ValueError("physical two-group hub exceeds the physical winner")
                    k_weights.append([[i, w] for i, w in enumerate(external_weights) if w])
                    draws.append(obs)
                    pure_records.append(pure_arms)
                    hub_weights.append([[i, w] for i, w in enumerate(weights) if w])
                if len(draws) != DRAWS:
                    raise ValueError("incomplete archived draws")
                output.append(dict(zip(BASE["IDENTITY_FIELDS"], ident, strict=True),
                                   gate_mass=gate_mass, draws=draws, hub_weights=hub_weights, pure_arms=pure_records,
                                   k_weights=k_weights, checked_components=checked, max_closure_error=max_error))
    return output


def response_from_other_clusters(rows):
    # Same merger budget as the one-hub score, now every incident passive cluster contributes.
    first, single = map(FIELDS.index, ("R1", "physical_pure_multi_winner"))
    scale = rows[0]["side"]**2.25
    chains = defaultdict(list)
    cond = 0.
    for row in rows:
        values = [(d[first]-d[single])/scale for d in row["draws"]]
        if min(values) < -1e-9:
            raise ValueError("incident mass decreased the one-hub readout")
        chains[row["chain"]].append(mean(values))
        cond += variance(values)/len(values)
    scores = [mean(chains[i]) for i in range(4)]
    return {"mean": mean(scores), "chain_se": stdev(scores)/2,
            "conditional_se": sqrt(cond)/len(rows)}


def summarize(rows):
    side = rows[0]["side"]
    result = {}
    for c, field in enumerate(FIELDS):
        normalizers = {"probability": lambda r: 1} if field.endswith("_event") else {
            "per_L9over4": lambda r: side**2.25, "per_H": lambda r: r["gate_mass"]}
        result[field] = {}
        for key, norm in normalizers.items():
            chains = defaultdict(list)
            within = 0.
            for r in rows:
                values = [d[c]/norm(r) for d in r["draws"]]
                chains[r["chain"]].append(mean(values))
                within += variance(values)/len(values)
            scores = [mean(chains[i]) for i in range(4)]
            result[field][key] = {"mean": mean(scores), "chain_se": stdev(scores)/2,
                                  "conditional_se": sqrt(within)/len(rows)}
    result["R1_minus_single_hub"] = response_from_other_clusters(rows)
    return result


def consecutive_growth(rows, native):
    # The 64-cube chains provide both the first numerator and the second native denominator.
    responses = {}
    for side in (64, 256):
        for chain in range(4):
            group = [r for r in rows if r["side"] == side and r["chain"] == chain]
            for key in ("R2", "Y"):
                index = FIELDS.index(key)
                score = mean(mean(draw[index] for draw in r["draws"]) for r in group)
                responses[side, chain, key] = score / side**2.25

    def estimates(omit_size=None, omit_chain=None):
        def keep(size):
            return [i for i in range(4) if (size, i) != (omit_size, omit_chain)]

        def child_target(size):
            field = "largest" if size == 16 else "native_full"
            return mean(native[str(size)][i][field] for i in keep(size)) / size**2.25

        denominator = child_target(16) * child_target(64)
        def product_for(key):
            first = mean(responses[64, i, key] for i in keep(64))
            second = mean(responses[256, i, key] for i in keep(256))
            return first * second / denominator

        limited, complete = product_for("R2"), product_for("Y")
        return {"R2": limited, "Y": complete, "Y_minus_R2": complete-limited}

    whole = estimates()
    variance_by_key = dict.fromkeys(whole, 0.)
    for side in (16, 64, 256):
        leave_one_out = [estimates(side, i) for i in range(4)]
        for key in whole:
            values = [x[key] for x in leave_one_out]
            variance_by_key[key] += 0.75 * sum((x-mean(values))**2 for x in values)
    return {key: {"mean": value, "chain_se": sqrt(variance_by_key[key])} for key, value in whole.items()}


def main():
    region, physical, thermal = [BASE["rows_by_identity"](name+"-rows.jsonl.gz")
                                  for name in ("region-rank", "physical-rank", "outer-response")]
    expected = set(product(SIZES, range(4), range(FRAMES), range(2)))
    if any(set(x) != expected for x in (region, physical, thermal)):
        raise ValueError("archived geometry sets disagree")
    paths = OUTER["CORE"]["files"]()
    with TemporaryDirectory(prefix="single-hub-") as temp:
        source = Path(temp)/"single-hub.cpp"
        binary = Path(temp)/"single-hub"
        subprocess.run(["patch", "-s", "-o", str(source), str(HERE/"physical-rank.cpp"),
                        str(HERE/"single-hub.patch")], check=True)
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        "-I", str(HERE), str(source), "-o", str(binary)], check=True)
        with ThreadPoolExecutor(3) as pool:
            jobs = [pool.submit(collect, binary, key, paths[key], region, physical, thermal)
                    for key in product(SIZES, range(4))]
            rows = [r for job in jobs for r in job.result()]
    if len(rows) != len(expected) or {REGION["identity"](r) for r in rows} != expected:
        raise ValueError("incomplete output")
    summary = {"fields": FIELDS, "draws_per_geometry": DRAWS, "geometries": len(rows),
               "sizes": {s: summarize([r for r in rows if r["side"] == s]) for s in SIZES}}
    native = json.loads((HERE/"warm-aligned-result.json").read_text())["chain_data"]
    summary["consecutive_16_64_256"] = consecutive_growth(rows, native)
    for side, result in summary["sizes"].items():
        child = side//4
        field = "largest" if child == 16 else "native_full"
        targets = [r[field]/child**2.25 for r in native[str(child)]]
        target, target_se = mean(targets), stdev(targets)/2
        obs = result["physical_pure_multi_winner"]["per_L9over4"]
        result["fourfold_comparison"] = {"native_child_per_s9over4": target, "native_chain_se": target_se,
                                         "difference": obs["mean"]-target,
                                         "independent_chain_se": sqrt(obs["chain_se"]**2+target_se**2)}
        for key in ("R0", "R1", "R2", "Y"):
            x = result[key]["per_L9over4"]
            result["fourfold_comparison"][key] = {"difference": x["mean"]-target,
                                                 "independent_chain_se": sqrt(x["chain_se"]**2+target_se**2)}
    summary["checked_components"] = sum(r["checked_components"] for r in rows)
    summary["max_closure_error"] = max(r["max_closure_error"] for r in rows)
    with (HERE/"single-hub-rows.jsonl.gz").open("wb") as target:
        with gzip.GzipFile(filename="", mode="wb", fileobj=target, mtime=0) as out:
            for row in rows:
                out.write((json.dumps(row, separators=(",", ":"))+"\n").encode("utf-8"))
    (HERE/"single-hub-result.json").write_text(json.dumps(summary, indent=2)+"\n")


if __name__ == "__main__":
    main()
