"""Secondary L=256 check of the frozen 32-reserve return and last-star policies."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import gzip
from hashlib import file_digest, sha256
import json
import math
import multiprocessing
from pathlib import Path
import runpy
from statistics import mean
import subprocess
from tempfile import TemporaryDirectory
from time import perf_counter


HERE = Path(__file__).resolve().parent
TERMINAL = runpy.run_path(str(HERE / "port-return-terminal.py"))
RETURN = TERMINAL["RETURN"]
CHOICE = TERMINAL["CHOICE"]
LEGACY = TERMINAL["LEGACY"]
BASE = TERMINAL["BASE"]
SIDE = 256
CAP = 32
DRAWS = 256
BETA = TERMINAL["BETA"]
ESTIMATE = BASE["REFERENCE"]["estimate"]


def files(manifest_path):
    manifest = json.loads(manifest_path.read_text())
    entries = sorted(manifest["chains"], key=lambda meta: meta["chain"])
    if [(e["side"], e["chain"], e["samples"]) for e in entries] != [(SIDE, i, 32) for i in range(4)]:
        raise ValueError("the holdout manifest must list exactly the four 32-frame L=256 chains")
    paths = []
    for info in entries:
        stages = [(HERE / manifest["directory"], info),
                  (HERE / manifest["two_port_directory"], info["two_port"]),
                  (HERE / manifest["cap32_directory"], info["cap32"])]
        chain = []
        for folder, data in stages:
            path = folder / data["file"]
            if not path.is_file():
                raise FileNotFoundError(f"missing archived holdout input {path}")
            if path.stat().st_size != data["gzip_bytes"]:
                raise ValueError(f"wrong archived holdout length for {path}")
            with path.open("rb") as source:
                if file_digest(source, "sha256").hexdigest() != data["sha256"]:
                    raise ValueError(f"SHA-256 mismatch for {path}")
            chain.append(path)
        paths.append(chain)
    return paths


def uniform_stream(links, active, labels, downstream):
    return (downstream((labels[a], labels[b])) for a, b in LEGACY["passive_pairs"](links, active))


def fixed_score(setup, labels, downstream):
    mass, graph, active = setup
    draws = uniform_stream(graph, active, labels, downstream)
    return max(BASE["anchor_scores"](*BASE["reduce_root"](mass, graph, active, draws.__next__)))


def frame(out, row, cap32, complete, run_active):
    identity = tuple(row[k] for k in ("side", "chain", "sample"))
    for record in (cap32, complete):
        if tuple(record[k] for k in ("side", "chain", "sample")) != identity or len(record["shadows"]) != 2:
            raise ValueError(f"archived streams do not align at {identity}")
    scores = {key: [] for key in ("forward", "leaf", "two")}
    if run_active:
        scores["active32"] = []
    audit, active_seconds = [], 0.0
    for inner, (old, full) in enumerate(zip(cap32["shadows"], complete["shadows"], strict=True)):
        gates, parent_of, outer = CHOICE["unpack_geometry"](full, old)
        full_parents, active = [], []
        for j, parent in enumerate(row["parents"]):
            reduced = BASE["reduce_parent"](parent, parent["independent"][inner])
            full_parents.append(reduced)
            anchors = BASE["anchor_scores"](*reduced)
            active.append(8 * j + max(range(8), key=anchors.__getitem__))

        no_reserves = [set() for _ in gates]
        seed_graph, _, _ = CHOICE["prepare"](row, inner, full_parents, no_reserves, [{} for _ in gates],
                                             row["outer"], active)
        downstream = [LEGACY["shared_uniforms"](seed_graph, f"two-port-transfer/1/{identity}/{inner}/{draw}")
                      for draw in range(2)]
        forward, count = LEGACY["gate_graph"](row, old, inner, CAP, active, full_parents, audit=row["sample"] == 0)
        if count != 8 * CAP:
            raise ValueError(f"expected a full 32-reserve set in all parents at {identity}")
        for uniform in downstream:
            scores["forward"].append(fixed_score(forward, range(len(forward[0])), uniform))

        if run_active:
            start = perf_counter()
            reserve = CHOICE["encounter_reserve"](row["parents"], active, gates, parent_of, outer)
            selected, indices, _ = CHOICE["prepare"](row, inner, full_parents, reserve, gates, outer, active)
            for uniform in downstream:
                scores["active32"].append(fixed_score(selected, indices, uniform))
            active_seconds += perf_counter() - start

        openings = {n: math.tanh(BETA * n) for n in {n for _, _, n in outer}}
        base, omitted = RETURN["prepare"](row, inner, gates, outer, CAP)
        labels = base[2]
        for draw in range(2):
            seed_label = f"port-return/1/background/{identity}/{inner}/{draw}"
            returns = RETURN["background"](omitted, openings, seed_label)
            leaf = RETURN["fold_returns"](base, returns, 1)
            two = RETURN["fold_returns"](base, returns, 2)
            for last, uniform in enumerate(downstream):
                scores["leaf"].append(fixed_score((*leaf, active), labels, uniform))
                expected = fixed_score((*two, active), labels, uniform)
                scores["two"].append(expected)
                rng = f"port-return-terminal/1/{identity}/{inner}/{draw}/{last}/{CAP}"
                seed = int.from_bytes(sha256(rng.encode()).digest()[:8], "big")
                draws = uniform_stream(two[1], active, labels, uniform)
                exposed = TERMINAL["expose_last"](*two, active, draws.__next__)
                TERMINAL["write_graph"](out, seed, exposed)
                audit.append(None)
                if row["sample"] == 0:
                    TERMINAL["write_graph"](out, seed, TERMINAL["two_terminal_view"](exposed))
                    audit.append(expected)
    return {key: mean(samples) for key, samples in scores.items()}, audit, active_seconds


def collect(chain, paths, scratch, binary, run_active):
    start = perf_counter()
    graphs, output = scratch / f"graphs-{chain}.txt", scratch / f"scores-{chain}.txt"
    scores, audit, choice_time = [], [], 0.0
    with (gzip.open(paths[0], "rt") as real, gzip.open(paths[1], "rt") as original,
          gzip.open(paths[2], "rt") as cap, graphs.open("w") as target):
        for sample, (a, b, c) in enumerate(zip(original, cap, real, strict=True)):
            row = json.loads(a)
            if (row["side"], row["chain"], row["sample"]) != (SIDE, chain, sample):
                raise ValueError(f"unexpected archived row at chain {chain}, frame {sample}")
            values, checks, extra = frame(target, row, json.loads(b), json.loads(c), run_active)
            scores.append(values)
            audit.extend(checks)
            choice_time += extra
    if len(scores) != 32:
        raise ValueError(f"wrong frame count in chain {chain}")
    with graphs.open() as source, output.open("w") as target:
        subprocess.run([binary, str(DRAWS)], stdin=source, stdout=target, check=True)
    readout = []
    with output.open() as source:
        for expected, line in zip(audit, source, strict=True):
            fixed, winner, variance = map(float, line.split())
            if expected is None:
                readout.append((fixed, winner, variance))
            elif not math.isclose(fixed, expected, rel_tol=5e-12):
                raise ValueError(f"old two-arm score mismatch in holdout chain {chain}")
    if len(readout) != 256:
        raise ValueError(f"wrong terminal graph count in holdout chain {chain}")
    print(f"L={SIDE}, chain {chain}, {perf_counter()-start:.1f}s total, {choice_time:.1f}s contact priority",
          flush=True)
    result = {key: mean(sample[key] for sample in scores) for key in scores[0]}
    result.update(anchor=mean(item[0] for item in readout), winner=mean(item[1] for item in readout),
                  mc_variance=math.fsum(item[2] for item in readout) / len(readout)**2)
    return result


def summarize(chains):
    child = [BASE["REFERENCE"]["free_child"](SIDE // 4, c) for c in range(4)]
    denominator = [64 * m for m in child]
    normalization = SIDE**2.25
    results = {}
    for method in chains[0]:
        if method == "mc_variance":
            continue
        values = [record[method] for record in chains]
        result = {"normalized": ESTIMATE([v / normalization for v in values]),
                  "over_64_free_grandchildren": ESTIMATE(values, denominator, independent=True),
                  "chain_means": values}
        if method != "forward":
            result["minus_forward_normalized"] = ESTIMATE([(v - r["forward"]) / normalization
                                                            for v, r in zip(values, chains, strict=True)])
        wanted_baseline = {"two": "leaf", "anchor": "two", "winner": "anchor"}.get(method)
        if wanted_baseline is not None:
            result[f"minus_{wanted_baseline}_normalized"] = ESTIMATE(
                [(v - r[wanted_baseline]) / normalization for v, r in zip(values, chains, strict=True)])
        if method == "winner":
            mc = math.sqrt(math.fsum(record["mc_variance"] for record in chains)) / 4
            result.update(mc_se_normalized=mc / normalization, mc_se_ratio=mc / mean(denominator))
        results[method] = result
    return {"status": "secondary holdout size", "side": SIDE, "cap": CAP, "beta": BETA, "samples_per_chain": 32,
            "iid_draws_per_graph": DRAWS, "target_rate": BASE["ROOT_TARGET"], "free_child_chain_means": child,
            "scores": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=HERE / "port-complete-record-holdout-manifest.json")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--skip-active", action="store_true", help="skip the old contact-priority comparison")
    parser.add_argument("--output", type=Path, default=HERE / "port-return-holdout-result.json")
    args = parser.parse_args()
    if not 1 <= args.workers <= 4:
        parser.error("--workers must be between 1 and 4")
    try:
        paths = files(args.manifest)
    except (FileNotFoundError, KeyError, ValueError) as error:
        parser.error(str(error))
    with TemporaryDirectory(prefix="port-return-holdout-") as temporary:
        scratch = Path(temporary)
        binary = scratch / "terminal"
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        HERE / "port-return-terminal.cpp", "-o", binary], check=True)
        TERMINAL["check_solver"](binary, scratch)
        tasks = [(i, path, scratch, binary, not args.skip_active) for i, path in enumerate(paths)]
        if args.workers == 1:
            chains = [collect(*task) for task in tasks]
        else:
            with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
                chains = list(pool.map(collect, *zip(*tasks, strict=True)))
    result = summarize(chains)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    for key, score in result["scores"].items():
        print(key, score["normalized"], score["over_64_free_grandchildren"])


if __name__ == "__main__":
    main()
