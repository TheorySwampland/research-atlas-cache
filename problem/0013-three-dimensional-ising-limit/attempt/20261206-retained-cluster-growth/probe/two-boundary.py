"""Exactly sum small seed boundaries and pair the remaining old outer draws."""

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
from statistics import mean
import subprocess
from tempfile import TemporaryDirectory
from time import monotonic


HERE = Path(__file__).resolve().parent
GEO = runpy.run_path(str(HERE / "two-boundary-geometry.py"))
OUTER = runpy.run_path(str(HERE / "outer-response.py"))
FACTORS = runpy.run_path(str(HERE / "seam-fusion-factors.py"))
FUSION = OUTER["FUSION"]
BASE = OUTER["BASE"]
BETA, SEEDS = OUTER["BETA"], OUTER["SEEDS"]


def build(scratch):
    binaries = []
    for name, filename in (("local", "two-boundary-local.cpp"), ("global", "outer-response.cpp")):
        binary = scratch / name
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        HERE / filename, "-o", binary], check=True)
        binaries.append(binary)
    return binaries


def local_model(nodes, boundary, edges, masses, arms):
    port = {site: i for i, site in enumerate(boundary)}
    gate = {site: len(boundary) + i for i, site in enumerate(nodes)}
    weights = [0] * len(port) + [masses[v] for v in nodes]
    interactions = [(min(gate[a], gate[b]), max(gate[a], gate[b]), BETA * n) for a, b, n in edges]
    interactions.extend((port[s], gate[v], BETA * n) for v in nodes for s, n in arms[v])
    return weights, interactions, len(port)


def solve_local(binary, models):
    if not models:
        return []
    lines = []
    for mass, edges, ports in models:
        lines.append(f"{len(mass)} {len(edges)} {ports}\n" + " ".join(map(str, mass)) + "\n")
        lines.extend(f"{a} {b} {j} 0\n" for a, b, j in edges)
    completed = subprocess.run([binary], input="".join(lines), capture_output=True, text=True, check=True)
    rows = []
    for line in completed.stdout.splitlines():
        status, width, *terms = line.split()
        if (status, len(terms)) not in (("exact", 3), ("fallback", 0)):
            raise ValueError("malformed local thermal law")
        rows.append((int(width), tuple(map(float, terms))))
    if len(rows) != len(models):
        raise ValueError("missing local thermal law")
    return rows


def exact_pin(model):
    mass, couplings, ports = model
    output = []
    for boundary in [(1,)] if ports == 1 else [(1, 1), (1, -1)]:
        terms = []
        for inside in product((-1, 1), repeat=len(mass) - ports):
            spins = boundary + inside
            log_p = sum(j * spins[a] * spins[b] for a, b, j in couplings)
            terms.append((log_p, sum(a * b for a, b in zip(mass, spins, strict=True))))
        shift = max(p for p, _ in terms)
        z = sum(math.exp(p - shift) for p, _ in terms)
        output.append((shift + math.log(z), sum(math.exp(p - shift) * m for p, m in terms) / z))
    if ports == 1:
        return 0., output[0][1], 0.
    (log_plus, plus), (log_minus, minus) = output
    return (log_plus - log_minus) / 2, (plus + minus) / 2, (plus - minus) / 2


def check_local(binary):
    models = []
    # An asymmetric three-gate cycle whose opposite-spin mean changes sign
    # under swapping the two boundary couplings.
    for ports in (1, 2):
        for j, k in ((.8, .4), (.4, .8), (800., 801.), (12., 60.)):
            mass = [0] * ports + [2, 7, 30]
            a, b, c = range(ports, ports + 3)
            edges = [(a, b, .43), (a, c, 1.19), (b, c, .87), (0, a, j), (ports - 1, c, k)]
            models.append((mass, edges, ports))
    models.append(([0, 0, 17, 3, 11], [(0, 2, 350.), (1, 4, 351.), (2, 3, 320.),
                                          (3, 4, 318.), (2, 4, 260.)], 2))
    if math.tanh(exact_pin(models[-1])[0]) != 1:
        raise ValueError("strong local test did not reach saturated tanh")
    for model, (_, terms) in zip(models, solve_local(binary, models), strict=True):
        if not terms or any(not math.isclose(a, b, abs_tol=4e-11, rel_tol=1e-12)
                            for a, b in zip(terms, exact_pin(model), strict=True)):
            raise ValueError(f"two-boundary fixed-sign test failed: {terms=} reference={exact_pin(model)}")


def singleton(contacts, mass):
    combined = Counter()
    for i, n in contacts:
        combined[i] += n
    couplings = [BETA * n for _, n in sorted(combined.items())]
    if len(couplings) == 1:
        return 0., mass * math.tanh(couplings[0]), 0.
    a, b = couplings
    parallel, opposite = math.log1p(math.exp(-2 * (a + b))), math.log1p(math.exp(-2 * abs(a - b)))
    j = min(a, b) + (parallel - opposite) / 2
    plus, minus = mass * math.tanh(a + b), mass * math.tanh(a - b)
    return j, (plus + minus) / 2, (plus - minus) / 2


def local_laws(binary, regions, owner, bundles, mass, arms):
    direct, queued, models = [], [], []
    edges = defaultdict(list)
    for a, b, n in bundles:
        region = owner[a]
        if 0 < len(regions[region][1]) <= 2:
            edges[region].append((a, b, n))
    for region, (nodes, boundary, _) in enumerate(regions):
        if not 0 < len(boundary) <= 2:
            continue
        if len(nodes) == 1:
            direct.append((boundary, singleton(arms[nodes[0]], mass[nodes[0]])))
        else:
            queued.append(boundary)
            models.append(local_model(nodes, boundary, edges[region], mass, arms))
    carried = [0.] * SEEDS
    pairs = []
    unresolved = []
    widths = Counter()
    saturated = 0

    def consume(boundary, law):
        nonlocal saturated
        coupling, first, second = law
        carried[boundary[0]] += first
        if len(boundary) == 2:
            carried[boundary[1]] += second
            if coupling <= 0:
                raise ValueError("a folded pair has nonpositive coupling")
            pairs.append((*boundary, coupling))
            saturated += math.tanh(coupling) == 1

    for boundary, law in direct:
        consume(boundary, law)
    for boundary, model, (width, law) in zip(queued, models, solve_local(binary, models), strict=True):
        widths[width] += 1
        if law:
            consume(boundary, law)
        else:
            unresolved.append((boundary, model))
    return carried, pairs, unresolved, {
        "singletons": len(direct), "larger_widths": dict(widths), "retained_local": len(unresolved),
        "rounded_one_t": saturated, "negative_net_endpoint_credits": sum(weight < 0 for weight in carried),
    }


def independent_stars(stars, keep, mass, arms, edges, labels, ident, inner, replica):
    components = BASE["Components"](len(mass))
    for a, b, n in edges:
        if keep[a] and FUSION["uniform"](labels[a], labels[b], ident, inner, replica) < math.tanh(BETA * n):
            components.join(a, b)
    sizes = Counter()
    attached = defaultdict(Counter)
    for v, group_mass in enumerate(mass):
        if keep[v]:
            r = components.root(v)
            sizes[r] += group_mass
            for seed, n in arms[v]:
                attached[r][seed] += n
    result = stars.copy()
    for root, contacts in attached.items():
        FACTORS["add_star"](result, contacts.items(), 1, sizes[root])
    return result


def assembled(base, direct, stars, folds=None):
    local = direct.copy()
    if folds is None:
        corrections, pairs, unresolved = [0.] * SEEDS, [], []
    else:
        corrections, pairs, unresolved = folds
    for a, b, j in pairs:
        BASE["add_edge"](local, a, b, BASE["Edge"](2 * j))
    corrected = [a + b for a, b in zip(base, corrections, strict=True)]
    _, edges, factors, mass, bonuses = FACTORS["reduce"](corrected, local, stars)
    model = {"seeds": SEEDS, "mass": mass, "stars": factors,
             "edges": [(*edge, bonus) for edge, bonus in zip(edges, bonuses, strict=True)]}
    for border, (local_mass, local_edges, ports) in unresolved:
        ids = [*border, *range(len(mass), len(mass) + len(local_mass) - ports)]
        mass.extend(local_mass[ports:])
        model["edges"].extend((min(ids[a], ids[b]), max(ids[a], ids[b]), j, 0.) for a, b, j in local_edges)
    return model


def solve_global(binary, models):
    text = "".join(OUTER["encode"](model) for model in models)
    output = subprocess.run([binary], input=text, capture_output=True, text=True, check=True)
    rows = []
    for line in output.stdout.splitlines():
        status, width, _, _, _, bytes_, _, *response = line.split()
        if status != "exact" or len(response) != SEEDS:
            raise ValueError(f"mixed response solver unavailable: {status=} {width=} {bytes_=}")
        rows.append((int(width), list(map(float, response))))
    if len(rows) != len(models):
        raise ValueError("missing mixed seed response")
    return rows


def old_rows(path, side, chain, kept):
    seen = {}
    with gzip.open(path, "rt") as stream:
        for line in stream:
            row = json.loads(line)
            if (row["side"], row["chain"]) == (side, chain) and row["sample"] < kept:
                key = row["sample"], row["inner"]
                if key in seen or len(row["old_responses"]) != 2:
                    raise ValueError("malformed old anchor archive")
                seen[key] = row
    if set(seen) != set(product(range(kept), range(2))):
        raise ValueError("old anchor archive is missing the paired prefix")
    return seen


def run_chain(binaries, side, chain, path, kept):
    start = monotonic()
    archive = HERE / ("outer-response-hybrid-rows.jsonl.gz" if side == 256 else "outer-response-expanded-rows.jsonl.gz")
    old = old_rows(archive, side, chain, kept)
    inner_path = BASE["DATA"] / path.name
    models, audits, rows = [], [], []
    with gzip.open(path, "rt") as complete, gzip.open(inner_path, "rt") as original:
        for sample, (full_line, old_line) in enumerate(zip(islice(complete, kept), islice(original, kept), strict=True)):
            outer, inner = map(json.loads, (full_line, old_line))
            ident = side, chain, sample
            if any((rec["side"], rec["chain"], rec["sample"]) != ident for rec in (outer, inner)):
                raise ValueError("unpaired complete and inner record")
            base = [m for parent in inner["parents"] for m in parent["masses"]]
            for rep, shadow in enumerate(outer["shadows"]):
                prior = old[sample, rep]
                mass, arms, graph, edges = GEO["gate_graph"](shadow)
                regions, owner = GEO["partition"](graph, arms)
                credits, pairs, unresolved, diagnostics = local_laws(
                    binaries[0], regions, owner, edges, mass, arms,
                )
                direct, local_stars = FACTORS["local_background"](inner, shadow, rep, None)
                labels = [FUSION["stable_gate"](parent, rank) for parent, groups in enumerate(shadow["gates"])
                          for rank in range(len(groups))]
                keep = [len(regions[r][1]) >= 3 for r in owner]
                if sample == 0:
                    audit_keep = [bool(regions[r][1]) for r in owner]
                for replica in range(2):
                    stars = independent_stars(local_stars, keep, mass, arms, edges, labels, ident, rep, replica)
                    models.append(assembled(base, direct, stars, (credits, pairs, unresolved)))
                    if sample == 0:
                        audit_stars = independent_stars(
                            local_stars, audit_keep, mass, arms, edges, labels, ident, rep, replica,
                        )
                        audits.append((assembled(base, direct, audit_stars), prior["old_responses"][replica]))
                rows.append({"side": side, "chain": chain, "sample": sample, "inner": rep,
                             "mass_anchor": max(range(SEEDS), key=base.__getitem__),
                             "full_anchor": prior.get("warm_anchor"), "full_response": prior.get("response"),
                             "old_responses": prior["old_responses"], **diagnostics})
            if (sample + 1) % 8 == 0:
                print(f"L={side} chain={chain} frame={sample + 1}/{kept} local laws", flush=True)
    if len(rows) != 2 * kept:
        raise ValueError("mixed response prefix is incomplete")
    outputs = solve_global(binaries[1], models + [model for model, _ in audits])
    for row, pair in zip(rows, zip(outputs[:len(models):2], outputs[1:len(models):2], strict=True), strict=True):
        row["width"] = max(item[0] for item in pair)
        row["responses"] = [item[1] for item in pair]
    audit_error = max((OUTER["verify_responses"](new, old) for (_, new), (_, old) in
                       zip(outputs[len(models):], audits, strict=True)), default=0)
    print(f"L={side} chain={chain}: {len(rows)} paired laws, {monotonic() - start:.1f}s", flush=True)
    return rows, audit_error


def summary(rows, side):
    separator = OUTER["SEPARATOR"]
    stats = {"side": side, "shadows": len(rows), "width_max": max(r["width"] for r in rows),
             "singletons": sum(r["singletons"] for r in rows), "retained_local": sum(r["retained_local"] for r in rows),
             "rounded_one_t": sum(r["rounded_one_t"] for r in rows),
             "negative_net_endpoint_credits": sum(r["negative_net_endpoint_credits"] for r in rows),
             "larger_widths": dict(sum((Counter(r["larger_widths"]) for r in rows), Counter()))}
    for name in ("mass_anchor", "full_anchor"):
        group = [r for r in rows if r[name] is not None]
        measures = defaultdict(list)
        counts = [sum(r["chain"] == chain for r in group) for chain in range(4)]
        if min(counts) == 0:
            continue
        for chain in range(4):
            values = defaultdict(list)
            for row in group:
                if row["chain"] != chain:
                    continue
                i = row[name]
                old = mean(v[i] for v in row["old_responses"])
                partial = mean(v[i] for v in row["responses"])
                for key, value in (("old", old), ("partial", partial), ("paired_increment", partial - old)):
                    values[key].append(value)
                if name == "full_anchor":
                    full = row["full_response"][i]
                    values["full"].append(full)
                    values["full_increment"].append(full - old)
                    values["remaining_increment"].append(full - partial)
            for key, value in values.items():
                measures[key].append(mean(value))
        normalized = {"per_L9over4": {key: separator["estimate"](value, [side**2.25] * 4, paired=True)
                                      for key, value in measures.items()}}
        if side >= 128:
            denom = [64 * separator["full_native"](side // 4, chain) for chain in range(4)]
            normalized["per_64_free_grandchildren"] = {
                key: separator["estimate"](value, denom, paired=False) for key, value in measures.items()
            }
        stats[name] = {"shadows_by_chain": counts, "raw_chain_means": dict(measures), **normalized}
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=(64, 128, 256), default=(64, 128, 256))
    parser.add_argument("--kept", type=int, choices=range(1, 33), default=32)
    parser.add_argument("--holdout-kept", type=int, choices=range(1, 33), default=8)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--output", type=Path, default=HERE / "two-boundary-result")
    args = parser.parse_args()
    start = monotonic()
    paths = GEO["CORE"]["files"]()
    all_rows, residuals = [], []
    with TemporaryDirectory(prefix="two-boundary-build-") as scratch:
        binaries = build(Path(scratch))
        check_local(binaries[0])
        with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
            jobs = [pool.submit(run_chain, binaries, side, chain, paths[side, chain],
                                args.holdout_kept if side == 256 else args.kept)
                    for side in args.sides for chain in range(4)]
            for job in as_completed(jobs):
                rows, audit_error = job.result()
                all_rows.extend(rows)
                residuals.append(audit_error)
    all_rows.sort(key=lambda row: (row["side"], row["chain"], row["sample"], row["inner"]))
    payload = {"seconds": monotonic() - start, "max_old_vector_error": max(residuals),
               "per_size": {side: summary([row for row in all_rows if row["side"] == side], side) for side in args.sides}}
    args.output.with_suffix(".json").write_text(json.dumps(payload, indent=2) + "\n")
    with args.output.with_suffix(".jsonl.gz").open("wb") as data:
        with gzip.GzipFile(filename="", fileobj=data, mode="wb", mtime=0) as output:
            for row in all_rows:
                output.write((json.dumps(row, separators=(",", ":")) + "\n").encode())
    print(json.dumps(payload))


if __name__ == "__main__":
    main()
