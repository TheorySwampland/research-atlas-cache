"""Transfer two layers of degree-two FK relays, retaining their open-edge mass marks."""

import argparse
from collections import defaultdict
from dataclasses import dataclass
import gzip
from itertools import product
import json
import math
from pathlib import Path
import random
import runpy
from statistics import mean


HERE = Path(__file__).resolve().parent
REFERENCE = runpy.run_path(str(HERE / "terminal-transfer.py"))
DATA = HERE / "data" / "two-port"
BETA = REFERENCE["BETA_FLOOR"]
PAIRS = REFERENCE["PAIRS"]
SPINS = REFERENCE["SPINS"]
ROOT_TARGET = 2**(-3 / 2)


@dataclass(frozen=True)
class Edge:
    # log(1+v)=2J stays finite even when the edge odds v overflow.
    strength: float
    bonus: float = 0.0


def probability(edge):
    return -math.expm1(-edge.strength)


def parallel(previous, edge):
    if previous is None:
        return edge
    strength = previous.strength + edge.strength
    open_probability = -math.expm1(-strength)
    bonus = (probability(previous) * previous.bonus + probability(edge) * edge.bonus) / open_probability
    return Edge(strength, bonus)


def add_edge(graph, a, b, edge):
    pair = (min(a, b), max(a, b))
    graph[pair] = parallel(graph.get(pair), edge)


def degree_two(mass, first, second):
    a, b = first.strength, second.strength
    largest = max(a, b)
    x, y = math.exp(a - largest), math.exp(b - largest)
    scaled_denominator = x + y
    first_share, second_share = x / scaled_denominator, y / scaled_denominator
    inverse_denominator = math.exp(-largest) / scaled_denominator
    first_credit = first_share * probability(first) * (mass + first.bonus)
    second_credit = second_share * probability(second) * (mass + second.bonus)
    # Evaluate the positive remainder directly, before severe cancellation can occur.
    bonus = (2 * inverse_denominator * mass + (second_share + inverse_denominator) * first.bonus
             + (first_share + inverse_denominator) * second.bonus)
    strength = min(a, b) + math.log1p(math.exp(-a - b)) - math.log1p(math.exp(-abs(a - b)))
    if strength <= 0 or bonus < 0:
        raise ValueError("invalid effective FK edge after degree-two reduction")
    return first_credit, second_credit, Edge(strength, bonus)


def reduce_group(mass, links, starting_mass, carried_mass, graph, copies=1):
    chosen = sorted(links, key=lambda pair: (-pair[1].strength, -starting_mass[pair[0]], pair[0]))[:2]
    if not chosen:
        return
    a, first = chosen[0]
    if len(chosen) == 1:
        carried_mass[a] += math.tanh(first.strength / 2) * (mass + first.bonus)
        return
    b, second = chosen[1]
    a_credit, b_credit, edge = degree_two(mass, first, second)
    carried_mass[a] += a_credit
    carried_mass[b] += b_credit
    if copies > 1:
        if first.bonus or second.bonus:
            raise ValueError("aggregated physical profiles must start with unmarked edges")
        # A grouped profile sums the relay masses. Its marked moment is already the sum
        # over copies, while the effective parallel coupling uses the full multiplicity.
        strength = copies * edge.strength
        edge = Edge(strength, probability(edge) * edge.bonus / -math.expm1(-strength))
    add_edge(graph, a, b, edge)


def reduce_parent(parent, profile):
    starting = parent["masses"]
    mass = list(starting)
    graph = {(a, b): Edge(2 * BETA * n) for (a, b), n in zip(PAIRS, parent["direct"], strict=True) if n}
    for terminal, n, _, total in profile["pendant"]:
        reduce_group(total, [(terminal, Edge(2 * BETA * n))], starting, mass, graph)
    for contacts, copies, total in profile["multi"]:
        ports = [(i, Edge(2 * BETA * n)) for i, n in enumerate(contacts) if n]
        reduce_group(total, ports, starting, mass, graph, copies)
    return mass, graph


def anchor_scores(mass, graph):
    """Average the eight fixed-anchor responses with the 128 Ising sign assignments."""
    if len(mass) != 8:
        raise ValueError("anchored score requires eight terminals")
    dressed = list(mass)
    energies = []
    for (a, b), edge in graph.items():
        offered = probability(edge) * edge.bonus / 2
        dressed[a] += offered
        dressed[b] += offered
        energies.append((a, b, edge.strength / 2))
    log_weights = [sum(strength * spins[a] * spins[b] for a, b, strength in energies) for spins in SPINS]
    shift = max(log_weights)
    norm = 0.0
    response = [0.0] * 8
    for spins, log_weight in zip(SPINS, log_weights, strict=True):
        weight = math.exp(log_weight - shift)
        score = weight * sum(m * s for m, s in zip(dressed, spins, strict=True))
        norm += weight
        for i, s in enumerate(spins):
            response[i] += score * s
    return [value / norm for value in response]


class Components:
    def __init__(self, count):
        self.parent = list(range(count))

    def root(self, site):
        while self.parent[site] != site:
            self.parent[site] = self.parent[self.parent[site]]
            site = self.parent[site]
        return site

    def join(self, a, b):
        a, b = self.root(a), self.root(b)
        self.parent[max(a, b)] = min(a, b)


def reduce_root(mass, graph, active, uniform):
    active_set = set(active)
    components = Components(len(mass))
    opened = []
    for (a, b), edge in sorted(graph.items()):
        if a not in active_set and b not in active_set and uniform() < math.tanh(edge.strength / 2):
            components.join(a, b)
            opened.append((a, edge.bonus))
    passive_mass = defaultdict(float)
    for site, size in enumerate(mass):
        if site not in active_set:
            passive_mass[components.root(site)] += size
    for site, bonus in opened:
        passive_mass[components.root(site)] += bonus

    residual = defaultdict(dict)
    carried_edges = {}
    for (a, b), edge in graph.items():
        if a in active_set and b in active_set:
            add_edge(carried_edges, a, b, edge)
        elif a in active_set or b in active_set:
            terminal, passive = (a, b) if a in active_set else (b, a)
            contacts = residual[components.root(passive)]
            contacts[terminal] = parallel(contacts.get(terminal), edge)
    carried_mass = list(mass)
    for group, contacts in sorted(residual.items()):
        reduce_group(passive_mass[group], contacts.items(), mass, carried_mass, carried_edges)
    indices = {site: i for i, site in enumerate(active)}
    packed = {(indices[a], indices[b]): edge for (a, b), edge in carried_edges.items()}
    return [carried_mass[i] for i in active], packed


def enumerate_anchors(mass, graph, fixed):
    """Small-graph FK reference, with some edge states optionally forced."""
    free = [pair for pair in graph if pair not in fixed]
    norm = 0.0
    response = [0.0] * len(mass)
    for states in product((False, True), repeat=len(free)):
        state = dict(zip(free, states, strict=True)) | fixed
        components = Components(len(mass))
        independent_weight = 1.0
        for (a, b), edge in graph.items():
            if (a, b) not in fixed:
                independent_weight *= probability(edge) if state[a, b] else math.exp(-edge.strength)
            if state[a, b]:
                components.join(a, b)
        totals = defaultdict(float)
        for i, size in enumerate(mass):
            totals[components.root(i)] += size
        for (a, b), is_open in state.items():
            if is_open:
                totals[components.root(a)] += graph[a, b].bonus
        weight = independent_weight * 2**len(totals)
        norm += weight
        for i in range(len(mass)):
            response[i] += weight * totals[components.root(i)]
    return [value / norm for value in response]


def check_carry():
    mass = [3.0, 5.0, 7.0, 11.0, 13.0, 17.0]
    graph = {(0, 1): Edge(0.7, 0.8), (0, 2): Edge(0.8, 1.1), (1, 3): Edge(0.3, 2.3),
             (0, 4): Edge(0.5, 3.2), (2, 3): Edge(1.2, 8.2), (2, 4): Edge(1.6, 12.1),
             (3, 4): Edge(0.4, 6.1), (1, 5): Edge(1.4, 0.4)}
    for draws in ((0.0, 0.0, 0.0), (0.0, 0.99999, 0.0)):
        fixed = {(2, 3): True, (2, 4): not draws[1], (3, 4): True}
        wanted = enumerate_anchors(mass, graph, fixed)
        kept_mass, kept_edges = reduce_root(mass, graph, [0, 1], iter(draws).__next__)
        fk = enumerate_anchors(kept_mass, kept_edges, {})
        spin = anchor_scores(kept_mass + [0.0] * 6, kept_edges)
        for i in (0, 1):
            if not all(math.isclose(wanted[i], other[i], rel_tol=2e-13) for other in (fk, spin)):
                raise ValueError("degree-two reduction changed an exhaustive anchored FK moment")
    first, second, edge = degree_two(10., Edge(1000., 3.), Edge(1200., 7.))
    if not (0 <= first < 1e-80 and second == 17 and edge == Edge(1000., 3.)):
        raise ValueError("large-odds reduction did not preserve the smaller edge's mass")


def check_parent_reference():
    checked = 0
    for side in (32, 64, 128, 256):
        for chain in range(4):
            filename = REFERENCE["RECORDS"] / f"free-{side}-{chain}.jsonl.gz"
            if not filename.exists():
                continue
            with gzip.open(filename, "rt") as source:
                for _, line in zip(range(2), source):
                    record = json.loads(line)
                    profile = record["background"]
                    expected_mass = list(record["masses"])
                    for terminal, n, _, total in profile["pendant"]:
                        expected_mass[terminal] += total * math.tanh(BETA * n)
                    profiles = [([(i, BETA * n) for i, n in enumerate(contacts) if n], copies, total)
                                for contacts, copies, total in profile["multi"]]
                    expected, _ = REFERENCE["two_attachments"](record, profiles, BETA, expected_mass)
                    seen = max(anchor_scores(*reduce_parent(record, profile)))
                    if not math.isclose(seen, expected, rel_tol=5e-12):
                        raise ValueError(f"single-layer anchored score disagrees with physical reference at {side=} {chain=}")
                    checked += 1
    if not checked:
        raise ValueError("no archived physical single-layer records for the independent check")
    return checked


def frame_score(row, outer_shadows):
    identity = tuple(row[key] for key in ("side", "chain", "sample"))
    if len(row["parents"]) != 8 or any(len(p["independent"]) != 2 for p in row["parents"]):
        raise ValueError(f"incomplete eight-parent shadow profiles at {identity=}")
    scores, parent_scores = [], []
    offered = sum(sum(parent["masses"]) for parent in row["parents"])
    outer = row["outer"]
    for inner_shadow in range(2):
        masses, active, graph = [], [], {}
        for j, parent in enumerate(row["parents"]):
            base, edges = reduce_parent(parent, parent["independent"][inner_shadow])
            anchors = anchor_scores(base, edges)
            chosen = max(range(8), key=anchors.__getitem__)
            parent_scores.append(anchors[chosen])
            offset = 8 * j
            active.append(offset + chosen)
            masses.extend(base)
            for (a, b), edge in edges.items():
                graph[offset + a, offset + b] = edge
        for a, b, count in outer:
            if not 0 <= a < b < 64 or a // 8 == b // 8 or count < 1:
                raise ValueError(f"invalid exterior terminal edge at {identity=}")
            add_edge(graph, a, b, Edge(2 * BETA * count))
        for shadow in range(outer_shadows):
            rng = random.Random(f"two-port-transfer/1/{identity}/{inner_shadow}/{shadow}")
            final_mass, final_graph = reduce_root(masses, graph, active, rng.random)
            scores.append(max(anchor_scores(final_mass, final_graph)))
    return {"score": mean(scores), "inner_score": mean(parent_scores),
            "offered_native_seeds": offered,
            "native_root": row["native"]["root_largest"],
            "native_parent": mean(row["native"]["parent_maxima"])}


def analyze_side(side, outer_shadows):
    chains = []
    for chain in range(4):
        filename = DATA / f"free-{side}-{chain}.jsonl.gz"
        outcomes = []
        with gzip.open(filename, "rt") as source:
            for sample, line in enumerate(source):
                row = json.loads(line)
                if (row["side"], row["chain"], row["sample"]) != (side, chain, sample):
                    raise ValueError(f"row mismatch in {filename}, sample {sample}")
                outcomes.append(frame_score(row, outer_shadows))
        if len(outcomes) != 32:
            raise ValueError(f"expected the first 32 frames in {filename}")
        chains.append({key: mean(outcome[key] for outcome in outcomes) for key in outcomes[0]})
    estimate = REFERENCE["estimate"]
    ratio_fields = ("score", "offered_native_seeds", "native_root")
    result = {key: estimate([chain[key] / side**2.25 for chain in chains]) for key in ratio_fields}
    for key in ("inner_score", "native_parent"):
        result[key] = estimate([chain[key] / (side / 2)**2.25 for chain in chains])
    if side == 128:
        native_child = [REFERENCE["free_child"](side // 4, chain) for chain in range(4)]
        result["native_free_grandchild_mass"] = estimate(native_child)
        result["score_over_64_free_grandchildren"] = estimate(
            [chain["score"] for chain in chains], [64 * mass for mass in native_child], independent=True,
        )
    result["chain_means"] = chains
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, choices=(64, 128), default=[64, 128])
    parser.add_argument("--outer-shadows", type=int, choices=(1, 2), default=2)
    parser.add_argument("--validate-only", action="store_true")
    parser.add_argument("--output", type=Path, default=HERE / "two-port-transfer-result.json")
    args = parser.parse_args()
    check_carry()
    checked = check_parent_reference()
    print(f"carry checked against full FK enumeration; {checked} physical single-layer scores checked", flush=True)
    if args.validate_only:
        return
    report = {"beta": BETA, "target_rate": ROOT_TARGET, "inner_shadows": 2,
              "outer_shadows": args.outer_shadows, "single_layer_checks": checked, "sizes": {}}
    for side in args.sides:
        result = analyze_side(side, args.outer_shadows)
        report["sizes"][side] = result
        print(f"L={side}: {result['score']}; ratio={result.get('score_over_64_free_grandchildren')}", flush=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
