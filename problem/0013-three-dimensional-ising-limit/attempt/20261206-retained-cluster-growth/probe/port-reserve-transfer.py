"""Keep trace-bearing passive groups available to a second physical FK seam."""

import argparse
import gzip
from hashlib import sha256
import json
import math
from pathlib import Path
import random
import runpy
from statistics import mean


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "two-port-transfer.py"))
DATA = HERE / "data" / "port-reserve"
BETA = BASE["BETA"]
CAPS = (0, 8, 32)
SHADOWS = 2
PARENTS = 8
SEEDS = PARENTS**2
GATE_STRIDE = 32
TOTAL_SITES = SEEDS + PARENTS * GATE_STRIDE
Edge = BASE["Edge"]
add_edge = BASE["add_edge"]
anchor_scores = BASE["anchor_scores"]
reduce_parent = BASE["reduce_parent"]
reduce_root = BASE["reduce_root"]


def residual_profile(profile, reserved):
    pendants = {(i, n): [count, total] for i, n, count, total in profile["pendant"]}
    multi = {tuple(contacts): [count, total] for contacts, count, total in profile["multi"]}
    for mass, contacts in reserved:
        if mass < 1 or len(contacts) != PARENTS or min(contacts) < 0:
            raise ValueError("invalid reserved passive group")
        endpoints = [(i, n) for i, n in enumerate(contacts) if n]
        if not endpoints:
            continue
        if len(endpoints) == 1:
            counts = pendants[endpoints[0]]
        else:
            counts = multi[tuple(contacts)]
        counts[0] -= 1
        counts[1] -= mass
        if counts[0] < 0 or counts[1] < counts[0] or (not counts[0] and counts[1]):
            raise ValueError("saved gate masses disagree with their compressed passive profile")
    return {
        "pendant": [[i, n, count, total] for (i, n), (count, total) in pendants.items() if count],
        "multi": [[contacts, count, total] for contacts, (count, total) in multi.items() if count],
    }


def reserved_parent(parent, profile, reserved):
    mass, graph = reduce_parent(parent, residual_profile(profile, reserved))
    ports = []
    starting = parent["masses"]
    for size, contacts in reserved:
        top = sorted((i for i, n in enumerate(contacts) if n),
                     key=lambda i: (-contacts[i], -starting[i], i))[:2]
        ports.append((size, [(i, Edge(2 * BETA * contacts[i])) for i in top]))
    return mass, graph, ports


def validate_restoration(parent, mass, graph, ports, native_mass, native_graph):
    """Check that integrating the reserved groups back recovers the base local graph."""
    mass, graph = list(mass), graph.copy()
    for size, contacts in ports:
        BASE["reduce_group"](size, contacts, parent["masses"], mass, graph)
    if (not all(math.isclose(a, b, rel_tol=1e-12) for a, b in zip(mass, native_mass, strict=True))
            or graph.keys() != native_graph.keys()):
        raise ValueError("reintegrating gates changed the local mass or graph topology")
    for key, edge in graph.items():
        target = native_graph[key]
        if (not math.isclose(edge.strength, target.strength, rel_tol=1e-12)
                or not math.isclose(edge.bonus, target.bonus, rel_tol=1e-12, abs_tol=1e-12)):
            raise ValueError("reintegrating gates changed a local FK edge or mass bonus")


def attach_outer(graph, mass, active, outer):
    assembled = graph.copy()
    for a, b, count in outer:
        add_edge(assembled, a, b, Edge(2 * BETA * count))
    return mass, assembled, active


def gate_graph(row, reserve, inner_shadow, cap, active, full_parents, audit=False):
    masses = [0.0] * TOTAL_SITES
    graph, kept = {}, set(range(SEEDS))
    parent_gates = reserve["gates"]
    if len(parent_gates) != PARENTS or any(len(gates) > GATE_STRIDE for gates in parent_gates):
        raise ValueError("one reserve list is required for each parent, with at most 32 gates")
    for j, parent in enumerate(row["parents"]):
        reserved = parent_gates[j][:cap]
        profile = parent["independent"][inner_shadow]
        mass, edges, ports = reserved_parent(parent, profile, reserved)
        if audit:
            validate_restoration(parent, mass, edges, ports, *full_parents[j])
        offset = PARENTS * j
        masses[offset:offset + PARENTS] = mass
        for (a, b), edge in edges.items():
            graph[offset + a, offset + b] = edge
        for rank, (size, contacts) in enumerate(ports):
            gate = SEEDS + GATE_STRIDE * j + rank
            masses[gate] = size
            kept.add(gate)
            for terminal, edge in contacts:
                graph[offset + terminal, gate] = edge
    outer = [(a, b, n) for a, b, n in reserve["outer"] if a in kept and b in kept]
    return attach_outer(graph, masses, active, outer), len(kept) - SEEDS


def passive_pairs(graph, active):
    # The root contraction consumes random draws in the sorted passive-edge order.
    anchors = set(active)
    return [pair for pair in sorted(graph) if pair[0] not in anchors and pair[1] not in anchors]


def shared_uniforms(base_setup, seed):
    _, graph, active = base_setup
    rng = random.Random(seed)
    baseline = {pair: rng.random() for pair in passive_pairs(graph, active)}

    def value(pair):
        if pair in baseline:
            return baseline[pair]
        a, b = pair
        digest = sha256(f"port-reserve-transfer/1/{seed}/{a}/{b}".encode()).digest()
        return (int.from_bytes(digest[:8], "big") >> 11) * 2**(-53)

    return value


def frame_scores(row, reserve):
    identity = tuple(row[key] for key in ("side", "chain", "sample"))
    if identity != tuple(reserve[key] for key in ("side", "chain", "sample")) or len(reserve["shadows"]) != SHADOWS:
        raise ValueError("two-port and reserve rows or shadow sets do not align")
    scores = {cap: [] for cap in CAPS}
    counts = {cap: [] for cap in CAPS[1:]}
    for inner_shadow, paths in enumerate(reserve["shadows"]):
        outer = paths["outer"]
        gates = paths["gates"]
        assigned = set(range(SEEDS))
        for parent, groups in enumerate(gates):
            if any(a[0] < b[0] for a, b in zip(groups, groups[1:])):
                raise ValueError(f"reserved groups are not in decreasing mass at {identity=}")
            offset = SEEDS + GATE_STRIDE * parent
            assigned.update(range(offset, offset + len(groups)))
        if any(not (a < b and a in assigned and b in assigned and n > 0) for a, b, n in outer):
            raise ValueError(f"invalid exterior gate edge at {identity=}")
        if sorted(entry for entry in outer if entry[1] < SEEDS) != sorted(row["outer"]):
            raise ValueError(f"seed-only physical edges disagree at {identity=}")
        masses, active, graph, full_parents = [], [], {}, []
        for j, parent in enumerate(row["parents"]):
            mass, edges = reduce_parent(parent, parent["independent"][inner_shadow])
            anchors = anchor_scores(mass, edges)
            offset = PARENTS * j
            active.append(offset + max(range(PARENTS), key=anchors.__getitem__))
            masses.extend(mass)
            full_parents.append((mass, edges))
            for (a, b), edge in edges.items():
                graph[offset + a, offset + b] = edge
        setups = {0: attach_outer(graph, masses, active, row["outer"])}
        for cap in CAPS[1:]:
            setup, retained = gate_graph(row, paths, inner_shadow, cap, active, full_parents,
                                         audit=cap == CAPS[-1] and row["sample"] < 2)
            setups[cap] = setup
            counts[cap].append(retained)
        for shadow in range(SHADOWS):
            seed = f"two-port-transfer/1/{identity}/{inner_shadow}/{shadow}"
            uniform = shared_uniforms(setups[0], seed)
            for cap, (mass, links, anchors) in setups.items():
                draws = (uniform(pair) for pair in passive_pairs(links, anchors))
                final = reduce_root(mass, links, anchors, draws.__next__)
                scores[cap].append(max(anchor_scores(*final)))
    means = {cap: mean(samples) for cap, samples in scores.items()}
    baseline = BASE["frame_score"](row, SHADOWS)["score"]
    if means[0] != baseline:
        raise ValueError(f"cap zero changed the original terminal score at {identity=}")
    return means, {cap: mean(values) for cap, values in counts.items()}


def analyze(side):
    chain_scores = {cap: [] for cap in CAPS}
    chain_counts = {cap: [] for cap in CAPS[1:]}
    for chain in range(4):
        reference = BASE["DATA"] / f"free-{side}-{chain}.jsonl.gz"
        new = DATA / reference.name
        frames = []
        with gzip.open(reference, "rt") as a, gzip.open(new, "rt") as b:
            for sample, (base_line, reserve_line) in enumerate(zip(a, b, strict=True)):
                base = json.loads(base_line)
                if (base["side"], base["chain"], base["sample"]) != (side, chain, sample):
                    raise ValueError(f"unexpected replay frame {sample} in {reference}")
                frames.append(frame_scores(base, json.loads(reserve_line)))
        if len(frames) != 32:
            raise ValueError(f"expected 32 original frames in {new}")
        for cap in CAPS:
            chain_scores[cap].append(mean(score[cap] for score, _ in frames))
        for cap in CAPS[1:]:
            chain_counts[cap].append(mean(count[cap] for _, count in frames))
    reference = BASE["REFERENCE"]
    estimate = reference["estimate"]
    norm = side**2.25
    ratio_base = [64 * reference["free_child"](side // 4, i) for i in range(4)] if side == 128 else None
    out = {}
    for cap, values in chain_scores.items():
        result = {"score_normalized": estimate([v / norm for v in values]), "chain_means": values}
        if ratio_base:
            result["score_over_64_free_grandchildren"] = estimate(values, ratio_base, independent=True)
        if cap:
            result["gates_per_parent"] = estimate([count / PARENTS for count in chain_counts[cap]])
            change = [a - b for a, b in zip(values, chain_scores[0], strict=True)]
            result["change_vs_0_normalized"] = estimate([v / norm for v in change])
        if cap == CAPS[-1]:
            change = [a - b for a, b in zip(values, chain_scores[CAPS[1]], strict=True)]
            result["change_vs_8_normalized"] = estimate([v / norm for v in change])
        out[cap] = result
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=(64, 128), default=[64, 128])
    parser.add_argument("--output", type=Path, default=HERE / "port-reserve-transfer-result.json")
    args = parser.parse_args()
    report = {"beta": BETA, "target_rate": BASE["ROOT_TARGET"], "inner_shadows": SHADOWS,
              "outer_shadows": SHADOWS, "sizes": {}}
    for side in args.sides:
        values = analyze(side)
        report["sizes"][side] = values
        print(f"L={side}: cap0 matched 128 paired original scores", flush=True)
        for cap, item in values.items():
            print(f"cap {cap}: {item['score_normalized']}; "
                  f"ratio={item.get('score_over_64_free_grandchildren')}", flush=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
