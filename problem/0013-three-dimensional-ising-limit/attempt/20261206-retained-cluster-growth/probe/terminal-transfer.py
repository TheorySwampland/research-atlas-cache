"""Contract the eight active FK terminals and the mass carried by their passive neighbors."""

import argparse
import csv
from functools import lru_cache
import gzip
from itertools import combinations
import json
import math
from pathlib import Path
from statistics import mean


HERE = Path(__file__).resolve().parent
RECORDS = HERE / "data" / "star-port"
ARCHIVE = HERE.parents[1] / "20261205-scale-polyline" / "output" / "raw" / "fk-parent-fraction-deep"
PAIRS = [(i, j) for i, j in combinations(range(8), 2) if i ^ j in (1, 2, 4)]
BETA_FLOOR = math.atanh(1 / 5)
BETA_SIM = .221654626
CUTOFF = 2 ** (-.75)


@lru_cache(maxsize=65536)
def join(left, right):
    """Non-singleton blocks, represented by bit masks, of a join of two partitions."""
    blocks = list(left)
    for group in right:
        separate = []
        for current in blocks:
            if group & current:
                group |= current
            else:
                separate.append(current)
        blocks = [*separate, group]
    return tuple(sorted(blocks))


def identity():
    return {(): [1., *([0.] * 8)]}


def fold(left, right):
    """Each row contains probability and eight unnormalized first moments."""
    out = {}
    for x, v in left.items():
        for y, w in right.items():
            dest = join(x, y)
            values = out.get(dest)
            if values is None:
                values = out[dest] = [0.] * 9
            values[0] += v[0] * w[0]
            for k in range(1, 9):
                values[k] += v[0] * w[k] + v[k] * w[0]
    return out


def fold_copies(prior, atom, repetitions):
    while repetitions:
        if repetitions & 1:
            prior = fold(prior, atom)
        repetitions //= 2
        if repetitions:
            atom = fold(atom, atom)
    return prior


def direct_atom(i, j, n, beta):
    closed = math.exp(-2 * beta * n)
    return {(): [closed, *([0.] * 8)], ((1 << i) | (1 << j),): [-math.expm1(-2 * beta * n), *([0.] * 8)]}


def star_atom(contacts, mass, beta):
    neighbors = [(i, n) for i, n in enumerate(contacts) if n]
    closed = [math.exp(-2 * beta * n) for _, n in neighbors]
    opened = [-math.expm1(-2 * beta * n) for _, n in neighbors]
    empty = math.prod(closed)
    atom = {(): [2 * empty / (1 + empty), *([0.] * 8)]}
    for subset in range(1, 1 << len(neighbors)):
        chance = 1 / (1 + empty)
        block = 0
        for j, (i, _) in enumerate(neighbors):
            selected = subset & (1 << j)
            chance *= opened[j] if selected else closed[j]
            if selected:
                block |= 1 << i
        dest = (block,) if block.bit_count() > 1 else ()
        values = atom.setdefault(dest, [0.] * 9)
        values[0] += chance
        # Each attached passive mass gets exactly one terminal label.
        values[(block & -block).bit_length()] += mass * chance
    return atom


def evaluate(partitions, seeds, pendant):
    norm = bare = credited = 0.
    fixed = [0.] * 8
    for blocks, values in partitions.items():
        p = values[0]
        if not p:
            continue
        used = sum(blocks)
        groups = (*blocks, *(1 << i for i in range(8) if not used & (1 << i)))
        weight = 2 ** len(groups)
        norm += weight * p
        bare_max = marked_max = 0.
        for block in groups:
            members = [i for i in range(8) if block & (1 << i)]
            raw = sum(seeds[i] for i in members)
            marked = raw * p + sum(pendant[i] * p + values[i + 1] for i in members)
            marked_max = max(marked_max, marked)
            bare_max = max(bare_max, raw)
            for i in members:
                fixed[i] += weight * marked
        bare += weight * p * bare_max
        credited += weight * marked_max
    return bare / norm, credited / norm, max(fixed) / norm


def log_cosh(x):
    return abs(x) + math.log1p(math.exp(-2 * abs(x))) - math.log(2)


def correlations(entries):
    energies = [sum(c * s[i] * s[j] for i, j, c in entries) for s in SPINS]
    shift = max(energies)
    weights = [math.exp(e - shift) for e in energies]
    normal = sum(weights)
    g = [[1. if i == j else 0. for j in range(8)] for i in range(8)]
    for i, j in combinations(range(8), 2):
        g[i][j] = g[j][i] = max(0., sum(w * s[i] * s[j] for w, s in zip(weights, SPINS)) / normal)
    return g


def two_attachments(record, profiles, beta, dressed):
    """Physical deletion to degree two, followed by exact spin elimination."""
    mass = list(dressed)
    links = {pair: beta * n for pair, n in zip(PAIRS, record["direct"], strict=True) if n}
    for ports, copies, total in profiles:
        chosen = sorted(ports, key=lambda x: (-x[1], -record["masses"][x[0]], x[0]))[:2]
        (i, u), (j, v) = chosen
        pair = tuple(sorted((i, j)))
        links[pair] = links.get(pair, 0.) + .5 * copies * (log_cosh(u + v) - log_cosh(u - v))
        both, difference = math.tanh(u + v), math.tanh(u - v)
        mass[i] += .5 * total * (both + difference)
        mass[j] += .5 * total * (both - difference)
    matrix = correlations([(i, j, coupling) for (i, j), coupling in links.items()])
    exact = max(sum(x * y for x, y in zip(row, mass, strict=True)) for row in matrix)
    path = [[float(i == j) for j in range(8)] for i in range(8)]
    for (i, j), j_eff in links.items():
        path[i][j] = path[j][i] = math.tanh(j_eff)
    for k in range(8):
        for i in range(8):
            for j in range(8):
                path[i][j] = max(path[i][j], path[i][k] * path[k][j])
    simple = max(sum(x * y for x, y in zip(row, mass, strict=True)) for row in path)
    return exact, simple


def focused_scores(record, profile, kind, beta, pendant, core):
    seeds = [v + attached for v, attached in zip(record["masses"], pendant, strict=True)]
    sources = [row[1:] if kind == "star" else row for row in profile["multi"]]
    bonds = [(i, j, beta * n) for (i, j), n in zip(PAIRS, record["direct"], strict=True) if n]
    stars = [([(i, beta * n) for i, n in enumerate(contact) if n], copies, mass)
             for contact, copies, mass in sources]
    # A two-terminal reduction for each pair may use the same relay as a
    # different pair. GKS composes the resulting two-point lower bounds.
    strength = [[0.] * 8 for _ in range(8)]
    for i, j, coupling in bonds:
        strength[i][j] = coupling
    for ports, copies, _ in stars:
        for (i, left), (j, right) in combinations(ports, 2):
            strength[i][j] += .5 * copies * (log_cosh(left + right) - log_cosh(left - right))
    one = [[float(i == j) for j in range(8)] for i in range(8)]
    for i, j, c in bonds:
        one[i][j] = one[j][i] = math.tanh(c)
    path = [[1. if i == j else math.tanh(strength[min(i,j)][max(i,j)]) for j in range(8)] for i in range(8)]
    for k in range(8):
        for i in range(8):
            for j in range(8):
                path[i][j] = max(path[i][j], path[i][k] * path[k][j])
    def allocated(matrix):
        scores = [sum(v * x for v, x in zip(weights, seeds, strict=True)) for weights in matrix]
        for ports, _, mass in stars:
            for i, weights in enumerate(matrix):
                scores[i] += mass * max(weights[j] * math.tanh(v) for j, v in ports)
        return max(scores)

    # Fixed-spin integration provides a separate check of the connectivity
    # transform. Global spin reversal permits fixing terminal zero to +.
    signed = []
    direct_energies = []
    for spin in SPINS:
        log_w = sum(c * spin[i] * spin[j] for i, j, c in bonds)
        direct_energies.append(log_w)
        response = sum(a * s for a, s in zip(seeds, spin, strict=True))
        for ports, copies, mass in stars:
            field = sum(c * spin[i] for i, c in ports)
            log_w += copies * log_cosh(field)
            response += mass * math.tanh(field)
        signed.append((log_w, response, spin))
    shift = max(w for w, _, _ in signed)
    magnetic = [0.] * 8
    norm = 0.
    for w, response, spin in signed:
        weight = math.exp(w - shift)
        norm += weight
        for i, s in enumerate(spin):
            magnetic[i] += weight * s * response
    bare_shift = max(direct_energies)
    bare_log_z = bare_shift + math.log(sum(math.exp(e - bare_shift) for e in direct_energies))
    plus_passive = sum(count * log_cosh(sum(v for _, v in ports)) for ports, count, _ in stars)
    inverse_acceptance = math.exp(bare_log_z + plus_passive - shift - math.log(norm))
    if not 1 - 1e-8 <= inverse_acceptance <= 128 + 1e-8:
        raise ValueError("eight-spin ghost weight outside its uniform bound")
    two, two_path = two_attachments(record, stars, beta, seeds)
    return allocated(path), allocated(core), allocated(one), max(magnetic) / norm, inverse_acceptance, two, two_path


SPINS = [(1, *(1 if mask & (1 << i) else -1 for i in range(7))) for mask in range(128)]


def passive_read(record, direct, kind, profile, beta, core):
    seeds = record["masses"]
    pendant = [0.] * 8
    hub = [float(v) for v in seeds]
    for (i, j), n in zip(PAIRS, record["direct"], strict=True):
        t = math.tanh(beta * n)
        hub[i] += seeds[j] * t
        hub[j] += seeds[i] * t
    for i, n, _, mass_sum in profile["pendant"]:
        supplied = mass_sum * math.tanh(beta * n)
        pendant[i] += supplied
        hub[i] += supplied
    groups = {}
    for row in profile["multi"]:
        group, (contacts, count, total) = (row[0], row[1:]) if kind == "star" else (None, row)
        if group is None:
            group = tuple(i for i, n in enumerate(contacts) if n)
        kernel = star_atom(contacts, total / count, beta)
        groups[group] = fold_copies(groups.get(group, identity()), kernel, count)
        for i, n in enumerate(contacts):
            if n:
                hub[i] += total * math.tanh(beta * n)
    if kind == "star" and any(len(rows) > 5 for rows in groups.values()):
        raise ValueError("octant factor exceeds its five possible partitions")
    joint = direct
    for kernel in groups.values():
        joint = fold(joint, kernel)
    bare, credited, connected = evaluate(joint, seeds, pendant)
    simple = max(hub)
    path, single, adjacent, spin_sum, inverse, two, two_path = focused_scores(record, profile, kind, beta, pendant, core)
    eps = 1e-9 * sum(seeds)
    if (credited + eps < max(bare, connected) or connected + eps < max(path, single, two)
            or min(path, single) + eps < adjacent or adjacent + eps < simple
            or two + eps < two_path or abs(connected - spin_sum) > eps):
        raise ValueError("terminal charge bounds are inconsistent")
    return {"bare": bare, "credit": credited, "anchored": connected, "path_anchor": path,
            "single_attachment": single, "adjacent_attachment": adjacent, "one_step_anchor": simple,
            "ghost_inverse": inverse, "two_attachment": two, "two_attachment_path": two_path}


def read_record(record, beta, extra=None):
    direct = identity()
    for (i, j), n in zip(PAIRS, record["direct"], strict=True):
        if n:
            direct = fold(direct, direct_atom(i, j, n, beta))
    bare, _, _ = evaluate(direct, record["masses"], [0.] * 8)
    core = correlations([(i, j, beta * n) for (i, j), n in zip(PAIRS, record["direct"], strict=True) if n])
    out = {"direct": bare, "offered": sum(record["masses"]), "native": record["native_final_largest"]}
    profiles = {"star": [{"pendant": record["pendant"], "multi": record["passive"]}],
                "background": [record["background"]]}
    if extra:
        profiles.update({name: extra[name] for name in ("independent", "cycle") if name in extra})
    for name, draws in profiles.items():
        observations = [passive_read(record, direct, name, profile, beta, core) for profile in draws]
        for key in observations[0]:
            out[f"{name}_{key}"] = mean(r[key] for r in observations)
        if out[f"{name}_bare"] + 1e-8 < bare:
            raise ValueError("ferromagnetic relays lowered active connectivity")
    if extra:
        out["cycle_minus_independent"] = out["cycle_credit"] - out["independent_credit"]
        out["background_minus_independent"] = out["background_credit"] - out["independent_credit"]
        out["independent_attachments_loss"] = out["independent_anchored"] - out["independent_two_attachment"]
        out["independent_credit_minus_two"] = out["independent_credit"] - out["independent_two_attachment"]
    return out


def error(replicates):
    average = mean(replicates)
    return (len(replicates) - 1) / len(replicates) * sum((v - average)**2 for v in replicates)


def estimate(values, denominators=None, independent=False):
    if denominators is None:
        denominators = [1.] * 4
    point = mean(values) / mean(denominators)
    nums = [mean(values[:i] + values[i+1:]) for i in range(4)]
    dens = [mean(denominators[:i] + denominators[i+1:]) for i in range(4)]
    if independent:
        variance = error([x / mean(denominators) for x in nums]) + error([mean(values) / d for d in dens])
    else:
        variance = error([x / d for x, d in zip(nums, dens, strict=True)])
    return {"mean": point, "se": math.sqrt(variance)}


@lru_cache(maxsize=None)
def free_child(side, chain):
    with (ARCHIVE / f"free-{side}-{chain}.csv").open(newline="") as stream:
        rows = csv.reader(stream)
        column = next(rows).index("native_a1")
        return mean(int(row[column]) for row in rows)


def analyze_side(side, mixed):
    gathered = {"floor": [], "simulation": []}
    for chain in range(4):
        with gzip.open(RECORDS / f"free-{side}-{chain}.jsonl.gz", "rt") as src:
            rows = list(map(json.loads, src))
        extras = [None] * len(rows)
        if mixed:
            with gzip.open(RECORDS / f"mixed-{side}-{chain}.jsonl.gz", "rt") as src:
                extras = list(map(json.loads, src))
        for k, (r, e) in enumerate(zip(rows, extras, strict=True)):
            if (r["side"], r["chain"], r["sample"]) != (side, chain, k) or (e and e["sample"] != k):
                raise ValueError("wrong sample alignment")
        if len(rows) != 32:
            raise ValueError("wrong length of archive prefix")
        for tag, beta in (("floor", BETA_FLOOR), ("simulation", BETA_SIM)):
            decoded = [read_record(r, beta, e) for r, e in zip(rows, extras, strict=True)]
            gathered[tag].append({key: mean(r[key] for r in decoded) for key in decoded[0]})
    parent_ref = [8 * free_child(side // 2, c) for c in range(4)] if side >= 64 else None
    result = {}
    for tag, chains in gathered.items():
        offered = [row["offered"] for row in chains]
        report = {}
        for key in chains[0]:
            values = [row[key] for row in chains]
            if key.endswith("_ghost_inverse"):
                report[key] = {"value": estimate(values)}
                continue
            report[key] = {"per_L9over4": estimate([v / side**2.25 for v in values]),
                           "per_offered": estimate(values, offered)}
            report[key]["per_native"] = estimate(values, [c["native"] for c in chains])
            if parent_ref:
                report[key]["per_8_free_child"] = estimate(values, parent_ref, independent=True)
        result[tag] = report
    if mixed:
        reference = [free_child(side, c) for c in range(4)]
        prefix = [r["native"] for r in gathered["floor"]]
        score = [r["independent_two_attachment"] for r in gathered["floor"]]
        calibrated = [full + z - sub for full, z, sub in zip(reference, score, prefix, strict=True)]
        result["matched_native"] = {"full_parent_by_chain": reference, "prefix_parent_by_chain": prefix,
                                    "score_by_chain": score, "calibrated_by_chain": calibrated}
        if parent_ref:
            result["matched_native"]["calibrated_rate"] = estimate(calibrated, parent_ref, independent=True)
    return result


def three_doublings(sizes):
    sides = (32, 64, 128, 256)
    def geometric(field, omitted_size=None, omitted_chain=None):
        def average(side, key):
            vals = sizes[side]["matched_native"][key]
            return mean(v for i, v in enumerate(vals) if side != omitted_size or i != omitted_chain)
        return math.prod(average(s, field) / (8 * average(s // 2, "full_parent_by_chain"))
                         for s in sides[1:]) ** (1 / 3)
    result = {}
    for field in ("score_by_chain", "calibrated_by_chain"):
        result[field] = {"mean": geometric(field), "se": math.sqrt(sum(
            error([geometric(field, side, c) for c in range(4)]) for side in sides))}
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides", nargs="+", type=int, default=[32, 64, 128, 256])
    parser.add_argument("--mixed", action="store_true")
    parser.add_argument("--output", type=Path, default=HERE / "terminal-transfer-result.json")
    args = parser.parse_args()
    result = {"beta_sampling": BETA_SIM, "beta_lower": BETA_FLOOR, "target_rate": CUTOFF, "sizes": {}}
    for side in args.sides:
        r = analyze_side(side, args.mixed)
        result["sizes"][side] = r
        print(f"L={side}", {k: round(v["per_L9over4"]["mean"], 4) for k, v in r["floor"].items()
                            if k.endswith("_credit") or k in ("direct", "native")}, flush=True)
    if args.mixed and set(args.sides) == {32, 64, 128, 256}:
        result["three_doublings"] = three_doublings(result["sizes"])
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")


if __name__ == "__main__":
    main()
