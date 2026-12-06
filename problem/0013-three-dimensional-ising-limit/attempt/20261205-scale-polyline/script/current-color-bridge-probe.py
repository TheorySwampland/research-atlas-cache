"""Measure intersections and two-step bridges between true colored source components."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from math import fsum
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "current-geometry" / "free"
DEFAULT_OUTPUT = HERE.parent / "output" / "current-color-bridge-probe.json"
COMMON = runpy.run_path(str(HERE / "current-union-height-probe.py"))
replace_once = COMMON["replace_once"]
ratio = COMMON["ratio"]
replay = COMMON["replay"]


def build(directory):
    source = (HERE / "current-geometry-sampler.cpp").read_text()
    source = replace_once(
        source, "class Experiment {",
        "struct ColorObservation {\n"
        "    void* context;\n"
        "    void (*begin)(void*, const std::vector<int>&, const std::vector<int>&);\n"
        "    void (*mark)(void*, std::size_t);\n"
        "    void (*finish)(void*, int, int, double, bool);\n"
        "};\n\nclass Experiment {",
    )
    source = replace_once(
        source, "    Sample read(std::ostream* snapshot, int draw, int quota) {",
        "    Sample read(std::ostream* snapshot, int draw, int quota, const ColorObservation* observe = nullptr) {",
    )
    start = "        united.reset();\n"
    source = replace_once(
        source, start, "        if (observe) observe->begin(observe->context, parity1.odd, parity2.odd);\n" + start,
    )
    sprinkle = "            for (std::size_t e = gap(); e < g.edges.size(); e += gap() + 1) {\n"
    source = replace_once(
        source, sprinkle, sprinkle + "                if (observe) observe->mark(observe->context, e);\n",
    )
    after = "        const bool meet = united.root(one.first) == united.root(two.first);\n"
    source = replace_once(
        source, after, after + "        if (observe) observe->finish(observe->context, one.first, two.first, weight, meet);\n",
    )
    (directory / "current-geometry-color-observed.cpp").write_text(source)
    binary = directory / "current-color-bridge-probe"
    subprocess.run(["c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
                    "-Werror", "-I", str(directory), str(HERE / "current-color-bridge-probe.cpp"),
                    "-o", str(binary)], check=True)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary


def colored_replay(binary, path):
    meta = json.loads(path.read_text())["metadata"]
    key = f"current-color-bridge/v1:{meta['L']}:{meta['replica']}:{meta['seeds']}"
    color_seed = int.from_bytes(sha256(key.encode()).digest()[:8], "big")
    # The original replay checker passes its extra native CLI arguments verbatim.
    row = replay(binary, path, [color_seed])
    row["color_seed"] = color_seed
    return row


def summarize(chains):
    def values(key):
        return [row["weighted_sums"][key] for row in chains]

    def difference(a, b):
        return [x - y for x, y in zip(a, b)]

    total = values("total_weight")
    full = values("connected_weight")
    direct = values("direct_weight")
    common = values("common_weight")
    disjoint = difference(total, direct)
    unconnected = difference(total, full)
    disjoint_common = values("disjoint_common_weight")
    unconnected_common = values("unconnected_common_weight")
    disjoint_full = difference(full, direct)
    common_disjoint_full = difference(disjoint_common, unconnected_common)
    two_centers = values("disjoint_two_centers")
    unconnected_two_centers = values("unconnected_two_centers")
    two_vertex_routes = values("disjoint_two_vertex_routes")
    unconnected_two_vertex_routes = values("unconnected_two_vertex_routes")
    return {
        "prob_full_union_connected": ratio(full, total),
        "prob_direct_intersection": ratio(direct, total),
        "prob_direct_given_full_union_connected": ratio(direct, full),
        "prob_common_exterior_neighbor": ratio(common, total),
        "prob_common_exterior_neighbor_given_disjoint": ratio(disjoint_common, disjoint),
        "prob_common_exterior_neighbor_given_full_union_unconnected": ratio(unconnected_common, unconnected),
        "prob_common_exterior_neighbor_given_disjoint_but_full_union_connected":
            ratio(common_disjoint_full, disjoint_full),
        "prob_full_union_connected_given_disjoint_and_common": ratio(common_disjoint_full, disjoint_common),
        "mean_centers_given_disjoint": ratio(values("disjoint_centers"), disjoint),
        "mean_centers_given_disjoint_and_common": ratio(values("disjoint_centers"), disjoint_common),
        "mean_centers_given_full_union_unconnected": ratio(values("unconnected_centers"), unconnected),
        "prob_two_edge_disjoint_routes_given_disjoint": ratio(two_centers, disjoint),
        "prob_two_edge_disjoint_routes_given_disjoint_and_common": ratio(two_centers, disjoint_common),
        "prob_two_edge_disjoint_routes_given_full_union_unconnected": ratio(unconnected_two_centers, unconnected),
        "prob_two_vertex_disjoint_routes_given_disjoint": ratio(two_vertex_routes, disjoint),
        "prob_two_vertex_disjoint_routes_given_disjoint_and_common": ratio(two_vertex_routes, disjoint_common),
        "prob_two_vertex_disjoint_routes_given_full_union_unconnected": ratio(unconnected_two_vertex_routes, unconnected),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", nargs="+", type=int, choices=(8, 16, 32), default=(8, 16, 32))
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--max-replicas", type=int)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    if args.max_replicas is not None and args.max_replicas < 3:
        parser.error("at least three independent chains are required")
    report = {
        "format": "current-color-bridge-probe/1",
        "boundary": "free",
        "beta": 0.221654626,
        "window_corners": [0, 3, 5, 6],
        "source_pairing": [[1, 2], [3, 4]],
        "support": "each color keeps its own odd edges and its own Bernoulli 1-sech(beta) even support",
        "marking": "split each original union sprinkle using fresh independent marks; conditional weights q(1-q), q(1-q), q*q with q=1-sech(beta)",
        "full_union": "the original union of the two supports connects the sources",
        "common_exterior_neighbor": "a site outside both source components with a nearest neighbor in each component",
        "two_step_routes": "distinct centers give edge-disjoint routes for disjoint source components; a separate test also requires distinct endpoints",
        "weight": "A12*A34 with original retained draws",
        "se": "delete one paired original chain and recompute ratios",
        "sizes": [],
    }
    with TemporaryDirectory(prefix="current-color-bridge-probe-") as tmp, ThreadPoolExecutor(args.workers) as pool:
        binary = build(Path(tmp))
        for side in args.side:
            paths = sorted((RAW / f"L{side}").glob("*.json"))
            if args.max_replicas:
                paths = paths[:args.max_replicas]
            if len(paths) < 3:
                raise RuntimeError(f"fewer than three archived chains for L{side}")
            chains = list(pool.map(lambda path: colored_replay(binary, path), paths))
            total = fsum(chain["weighted_sums"]["total_weight"] for chain in chains)
            ess = total**2 / fsum(chain["total_weight_squared"] for chain in chains)
            report["sizes"].append({"L": side, "weight_kish_ess": ess, "chains": chains,
                                    "estimates": summarize(chains)})
            args.output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
            print(f"L{side}: {len(chains)} chains, {sum(c['positive'] for c in chains)} positive draws", flush=True)


if __name__ == "__main__":
    main()
