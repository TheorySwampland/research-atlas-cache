"""Measure axial gaps between two components of one full random-current support union."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from math import fsum, isclose, sqrt
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "current-geometry" / "free"
DEFAULT_OUTPUT = HERE.parent / "output" / "current-union-height-probe.json"


def replace_once(text, before, after):
    if text.count(before) != 1:
        raise RuntimeError("expected exactly one insertion point in current sampler")
    return text.replace(before, after, 1)


def build(directory):
    """Add a measurement hook after the full union is formed, including sprinkling."""
    source = (HERE / "current-geometry-sampler.cpp").read_text()
    source = replace_once(
        source,
        "class Experiment {",
        "using UnionObservation = void (*)(void*, Components&, int, int, double);\n\nclass Experiment {",
    )
    source = replace_once(
        source,
        "    Sample read(std::ostream* snapshot, int draw, int quota) {",
        "    Sample read(std::ostream* snapshot, int draw, int quota,\n"
        "                UnionObservation observe_union = nullptr, void* context = nullptr) {",
    )
    after_union = "        const bool meet = united.root(one.first) == united.root(two.first);\n"
    source = replace_once(
        source, after_union, after_union
        + "        if (observe_union) observe_union(context, united, one.first, two.first, weight);\n",
    )
    (directory / "current-geometry-observed.cpp").write_text(source)
    binary = directory / "current-union-height-probe"
    subprocess.run(["c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
                    "-Werror", "-I", str(directory), str(HERE / "current-union-height-probe.cpp"),
                    "-o", str(binary)], check=True)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary


def replay(binary, path, moduli):
    old = json.loads(path.read_text())
    meta = old["metadata"]
    cmd = [binary, meta["L"], meta["boundary"], meta["beta"], *meta["seeds"], meta["burn"],
           meta["kept"], *moduli]
    proc = subprocess.run([str(item) for item in cmd], check=True, text=True, capture_output=True)
    original = []
    result = {}
    for line in proc.stdout.splitlines():
        label, *values = line.split()
        if label == "original":
            original.append([float(value) for value in values])
        else:
            value, = values
            result[label] = float(value)
    if original != old["bins"]:
        raise RuntimeError(f"binned original observations changed in {path.name}")
    scale = meta["kept"] / len(original)
    cols = {label: j for j, label in enumerate(meta["columns"])}
    sums = {label: scale * fsum(row[j] for row in original) for label, j in cols.items()}
    for a, b in (("positive", "valid_fraction"), ("total_weight", "A12A34"),
                 ("connected_weight", "weighted_meet")):
        if not isclose(result[a], sums[b], rel_tol=1e-12):
            raise RuntimeError(f"probe misses old {b} in {path.name}")
    return {"replica": meta["replica"], "kept": meta["kept"], "positive": int(result.pop("positive")),
            "connected": int(result.pop("connected")), "weighted_sums": result,
            "total_weight_squared": sums["A12A34_squared"]}


def ratio(numerator, denominator):
    n = len(numerator)
    a, b = fsum(numerator), fsum(denominator)
    if b <= 0:
        return {"mean": None, "se": None}
    if any(b - x <= 0 for x in denominator):
        return {"mean": a / b, "se": None}
    leave_one = [(a - x) / (b - y) for x, y in zip(numerator, denominator)]
    center = fsum(leave_one) / n
    return {"mean": a / b,
            "se": sqrt((n - 1) / n * fsum((value - center)**2 for value in leave_one))}


def summarize(chains, side, moduli):
    def values(key):
        return [row["weighted_sums"][key] for row in chains]

    def add(a, b):
        return [x + y for x, y in zip(a, b)]

    total = values("total_weight")
    connected = values("connected_weight")
    separate = [x - y for x, y in zip(total, connected)]
    shared = values("shared_weight")
    columns = values("shared_columns")
    adjacent = values("adjacent_weight")
    estimate = {
        "prob_real_connection": ratio(connected, total),
        "prob_shared_column_given_separate": ratio(shared, separate),
        "mean_shared_columns_given_separate": ratio(columns, separate),
        "mean_shared_columns_given_separate_with_shared": ratio(columns, shared),
        "mean_minimum_x_gap_given_separate_with_shared": ratio(values("minimum_gap"), shared),
        "mean_nearest_x_gap_of_shared_columns": ratio(values("column_gap_sum"), columns),
        "prob_adjacent_x_boundary_given_separate": ratio(adjacent, separate),
        "mean_adjacent_x_boundary_columns_given_separate": ratio(values("adjacent_columns"), separate),
        "minimum_x_gap_distribution_given_separate_with_shared": {
            str(d): ratio(values(f"minimum_gap_{d}"), shared) for d in range(1, side)
        },
        "moduli": {},
    }
    for m in moduli:
        direct = values(f"mod_{m}_direct")
        whole = values(f"mod_{m}_folded")
        modulo_columns = values(f"mod_{m}_columns")
        direct_or_real = add(connected, direct)
        folded_total = add(connected, whole)
        if any(not (-1e-12 <= d <= q + 1e-12 and q <= s + 1e-12)
               for d, q, s in zip(direct, whole, separate)):
            raise RuntimeError("modulo hit probabilities violate inclusions")
        estimate["moduli"][str(m)] = {
            "prob_direct_given_separate": ratio(direct, separate),
            "prob_folded_given_separate": ratio(whole, separate),
            "mean_qualifying_columns_given_separate": ratio(modulo_columns, separate),
            "mean_qualifying_columns_given_direct_separate": ratio(modulo_columns, direct),
            "prob_direct_or_real": ratio(direct_or_real, total),
            "prob_folded": ratio(folded_total, total),
            "prob_direct_and_still_separate": ratio(direct, total),
            "prob_folded_and_still_separate": ratio(whole, total),
            "prob_real_given_direct_or_real": ratio(connected, direct_or_real),
            "prob_real_given_folded": ratio(connected, folded_total),
        }
    return estimate


def plan(side):
    root = sqrt(side)
    nearest_power = min((1 << i for i in range(side.bit_length())), key=lambda m: abs(m - root))
    roles = {"nearest_integer_to_sqrt": round(root), "nearest_dyadic_to_sqrt": nearest_power,
             "half_side": side // 2}
    return roles, sorted(set(roles.values()))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", nargs="+", choices=(8, 16, 32), type=int, default=(8, 16, 32))
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--max-replicas", type=int)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    if args.max_replicas is not None and args.max_replicas < 3:
        parser.error("at least three independent chains are required")
    report = {
        "format": "current-union-height-probe/1",
        "boundary": "free",
        "beta": 0.221654626,
        "window_corners": [0, 3, 5, 6],
        "source_pairing": [[1, 2], [3, 4]],
        "distribution": "original full support of both source currents, parity union plus independent tanh(beta)^2 sprinkling",
        "axis": "x height, unchanged yz columns",
        "weight": "original A12*A34, ratios of weighted sums",
        "distance": "ordinary free-box distance along x; closest sites in a common column are on axial boundaries",
        "direct": "disjoint source components share a literal yz column with x heights congruent modulo m",
        "folded": "the two sources connect in the quotient of the entire same support graph under (x,y,z)->(x mod m,y,z)",
        "se": "delete one paired original chain and recompute each weighted ratio",
        "sizes": [],
    }
    with TemporaryDirectory(prefix="current-union-height-probe-") as tmp, ThreadPoolExecutor(args.workers) as pool:
        binary = build(Path(tmp))
        for side in args.side:
            roles, moduli = plan(side)
            paths = sorted((RAW / f"L{side}").glob("*.json"))
            if args.max_replicas:
                paths = paths[:args.max_replicas]
            if len(paths) < 3:
                raise RuntimeError(f"fewer than three archived chains for L{side}")
            pending = [pool.submit(replay, binary, path, moduli) for path in paths]
            chains = [job.result() for job in pending]
            total_weight = fsum(chain["weighted_sums"]["total_weight"] for chain in chains)
            effective = total_weight**2 / fsum(chain["total_weight_squared"] for chain in chains)
            report["sizes"].append({"L": side, "modulus_roles": roles, "weight_kish_ess": effective,
                                    "chains": chains, "estimates": summarize(chains, side, moduli)})
            args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
            print(f"L{side}: {len(chains)} chains, {sum(c['positive'] for c in chains)} positive draws", flush=True)


if __name__ == "__main__":
    main()
