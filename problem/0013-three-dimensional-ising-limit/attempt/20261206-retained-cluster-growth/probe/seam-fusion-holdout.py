"""Export the frozen two-layer seam-fusion readouts on the four L=256 prefixes."""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from contextlib import contextmanager
import gzip
from io import StringIO, TextIOWrapper
from itertools import islice
import json
import multiprocessing
from pathlib import Path
import resource
import runpy
import statistics
import subprocess
import tempfile
from time import monotonic


HERE = Path(__file__).resolve().parent
FACTORS = runpy.run_path(str(HERE / "seam-fusion-factors.py"))
FUSION = FACTORS["FUSION"]
BASE = FUSION["BASE"]
LEGACY = FUSION["LEGACY"]
REFERENCE = FUSION["REFERENCE"]
MODES = FUSION["MODES"]
SIDE, KEPT = 256, 32
PAIRS = 28
MANIFEST = HERE / "seam-fusion-holdout-256.json"


@contextmanager
def compressed_partial(path):
    with (path.with_suffix(".partial").open("wb") as target,
          gzip.GzipFile(filename="", fileobj=target, mode="wb", mtime=0) as compressed,
          TextIOWrapper(compressed, encoding="ascii") as text):
        yield text


def run_chain(binary, complete_dir, chain, denominators):
    filename = f"free-{SIDE}-{chain}.jsonl.gz"
    sources = BASE["DATA"] / filename, LEGACY["DATA"] / filename, complete_dir / filename
    graph_path, factor_path = FACTORS["TOP2"] / filename, FACTORS["DATA"] / filename
    missing = [str(path) for path in sources if not path.is_file()]
    if missing:
        raise FileNotFoundError(f"Missing L=256 inputs {missing}. Regenerate with probe/port-complete-record.py --size 256.")
    start = monotonic()
    print(f"L=256 chain={chain}: exporting both frozen graph forms", flush=True)
    rows = []
    counts = {mode: {key: Counter() for key in ("arities", "copies", "mass")} for mode in MODES}
    with (gzip.open(sources[0], "rt") as prior, gzip.open(sources[1], "rt") as capped,
          gzip.open(sources[2], "rt") as complete, compressed_partial(graph_path) as exported_graph,
          compressed_partial(factor_path) as exported_factors,
          subprocess.Popen([binary, str(PAIRS)], stdin=subprocess.PIPE, stdout=subprocess.PIPE) as engine):
        sources_at_depth = (islice(source, KEPT) for source in (prior, capped, complete))
        for sample, inputs in enumerate(zip(*sources_at_depth, strict=True)):
            original, old, full = map(json.loads, inputs)
            if (original["side"], original["chain"], original["sample"]) != (SIDE, chain, sample):
                raise ValueError(f"unexpected archived holdout ID in {filename} at sample {sample}")
            graph_buffer = StringIO()
            report = FUSION["frame"](engine, original, old, full, graph_buffer, statistics.mean(denominators))
            graph_buffer.seek(0)
            FACTORS["write_frame"](original, old, full, graph_buffer, exported_factors, counts)
            if graph_buffer.read(1):
                raise ValueError(f"an unmatched capped holdout graph remains in {filename} at sample {sample}")
            exported_graph.write(graph_buffer.getvalue())
            rows.append(report)
            if (sample + 1) % 8 == 0:
                print(f"L=256 chain={chain}: {sample + 1}/{KEPT} frames checked", flush=True)
        if len(rows) != KEPT:
            raise ValueError(f"incomplete matched holdout prefix in {filename}")
        engine.stdin.close()
        if engine.wait():
            raise ValueError(f"seam-fusion scoring failed with exit status {engine.returncode}")
    for path in (graph_path, factor_path):
        path.with_suffix(".partial").replace(path)
    seconds = monotonic() - start
    memory = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(f"L=256 chain={chain}: published 320 capped and 320 uncapped rows after {seconds:.1f} s", flush=True)
    return {
        "chain": chain, "frames": KEPT, "rows_per_file": 320, "seconds": seconds, "python_peak_bytes": memory,
        "graphs": {"file": str(graph_path.relative_to(HERE)), "gzip_bytes": graph_path.stat().st_size},
        "factors": {"file": str(factor_path.relative_to(HERE)), "gzip_bytes": factor_path.stat().st_size},
        "uncapped_profiles": counts,
        "scores": {
            mode: {key: statistics.mean(row[mode][key] for row in rows) for key in rows[0][mode]}
            for mode in MODES
        },
    }


def write_manifest(data):
    draft = MANIFEST.with_suffix(".partial")
    draft.write_text(json.dumps(data, indent=2) + "\n")
    draft.replace(MANIFEST)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--complete", type=Path, help="directory with verified complete L=256 inputs")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    if args.workers < 1:
        parser.error("worker count must be positive")
    if args.complete is None:
        record = json.loads((HERE / "port-complete-record-holdout-manifest.json").read_text())
        args.complete = HERE / record["directory"]
    FACTORS["TOP2"].mkdir(parents=True, exist_ok=True)
    FACTORS["DATA"].mkdir(parents=True, exist_ok=True)
    denominators = [64 * REFERENCE["free_child"](SIDE // 4, i) for i in range(4)]
    payload = {
        "side": SIDE, "kept_per_chain": KEPT, "beta": FUSION["BETA"], "inner_shadows": 2,
        "outer_shadows_per_inner": 2, "free_denominator_chain_means": denominators,
        "complete_directory": str(args.complete), "chains": [],
    }
    with tempfile.TemporaryDirectory(prefix="seam-fusion-holdout-") as scratch:
        binary = Path(scratch) / "measure"
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                        HERE / "seam-fusion.cpp", "-o", binary], check=True)
        with ProcessPoolExecutor(args.workers, mp_context=multiprocessing.get_context("fork")) as pool:
            pending = [pool.submit(run_chain, binary, args.complete, chain, denominators) for chain in range(4)]
            for future in as_completed(pending):
                payload["chains"].append(future.result())
                payload["chains"].sort(key=lambda chain: chain["chain"])
                write_manifest(payload)
    payload["fused_all_block_ratio"] = REFERENCE["estimate"](
        [chain["scores"]["fused-all"]["block_exact"] for chain in payload["chains"]],
        denominators, independent=True,
    )
    write_manifest(payload)


if __name__ == "__main__":
    main()
