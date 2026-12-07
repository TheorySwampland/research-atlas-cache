# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Keep the same CFTP draws, caching exact circuit components of width-four rows."""

from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
PATH_RUNNER = runpy.run_path(str(HERE / "rank-magnetic-probe-path.py"))


def modified_core(source):
    start = """        if (local.empty()) return 0;
        ++calls;"""
    start_after = """        if (local.empty()) return 0;
        if constexpr (words == 4) {
            active_circuits = &circuits.try_emplace(local.data(), local).first->second;
        }
        ++calls;"""
    query = """        for (int k = 0; k < static_cast<int>(local.size()); ++k) {
            if (k != skip && state[k]) rank.insert(local[k].relation);
        }
        return !rank.insert(local[skip].relation);"""
    query_after = """        if constexpr (words == 4) {
            const auto& group = active_circuits->group(skip);
            if (group.size() == 1) return leading<words>(local[skip].relation) == words*64;
            for (const int k : group) {
                if (k != skip && state[k]) rank.insert(local[k].relation);
            }
        } else {
            for (int k = 0; k < static_cast<int>(local.size()); ++k) {
                if (k != skip && state[k]) rank.insert(local[k].relation);
            }
        }
        return !rank.insert(local[skip].relation);"""
    state = """    Rank<words> rank;

    bool dependent"""
    state_after = """    Rank<words> rank;
    std::unordered_map<const LocalEdge<words>*, CoreCircuits<words>> circuits;
    const CoreCircuits<words>* active_circuits = nullptr;

    bool dependent"""
    edits = [(start, start_after), (query, query_after), (state, state_after),
             ("namespace core_experiment {", '#include "rank-magnetic-probe-circuit.inc"\n\nnamespace core_experiment {')]
    for old, new in edits:
        if source.count(old) != 1:
            raise ValueError("unexpected core library")
        source = source.replace(old, new)
    return source


def build():
    old, old_digest = PATH_RUNNER["build"]()
    old_dir = old.parent
    file = "rank-magnetic-probe-core.inc"
    core = modified_core((old_dir / file).read_text())
    own = HERE / "rank-magnetic-probe-circuit.inc"
    digest = sha256(old_digest.encode() + own.read_bytes() + core.encode()).hexdigest()[:16]
    folder = old_dir.parent / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-magnetic-probe-path"
    if not binary.exists():
        (folder / file).write_text(core)
        for name in ("rank-magnetic-probe-tree.inc", "rank-magnetic-probe-orbit.inc"):
            (folder / name).write_bytes((old_dir / name).read_bytes())
        subprocess.run(("c++", "-std=c++20", "-O3", "-I", str(HERE), "-I", str(folder),
                        str(HERE / "rank-magnetic-probe-path.cpp"), "-o", str(binary)), check=True)
    subprocess.run((str(binary), "--self-test"), check=True)
    return binary, digest


def verify():
    reference, base_digest = PATH_RUNNER["build"]()
    optimized, new_digest = build()
    destination = HERE.parent / "output" / "rank-magnetic-probe-circuit-check.json"
    old = json.loads((HERE.parent / "output" / "rank-magnetic-probe-path-result.json").read_text())
    full = old["cases"]["L16-full4"]
    archives = [full["pilot_files"][0], full["heldout_files"][0]]
    trials = []
    with TemporaryDirectory(prefix="circuit-check-", dir=PATH_RUNNER["RAW"]) as directory:
        for i, meta in enumerate(archives):
            with np.load(PATH_RUNNER["RAW"]/meta["file"], allow_pickle=False) as record:
                expected = record["rows"][:12]
            output = Path(directory) / f"chain-{i}.bin"
            start = perf_counter()
            subprocess.run(tuple(map(str, (optimized, 16, "full4", *meta["seeds"], 768, len(expected), output))),
                           check=True)
            elapsed = perf_counter()-start
            np.testing.assert_array_equal(np.fromfile(output).reshape(expected.shape), expected)
            trials.append({"reference_archive": meta["file"], "identical_rows": len(expected),
                           "columns": expected.shape[1], "optimized_wall_seconds": elapsed})
        start = perf_counter()
        single = Path(directory)/"reference.bin"
        first = archives[0]
        subprocess.run(tuple(map(str, (reference, 16, "full4", *first["seeds"], 768, 12, single))),
                       check=True)
        elapsed = perf_counter()-start
        trials[0]["reference_wall_seconds"] = elapsed
        with np.load(PATH_RUNNER["RAW"]/first["file"], allow_pickle=False) as archive:
            expected = archive["rows"][:12]
        np.testing.assert_array_equal(np.fromfile(single).reshape(expected.shape), expected)
    evidence = {
        "reference_digest": base_digest,
        "optimized_digest": new_digest,
        "method": "Fundamental circuits span all dependencies. Their connected classes give a direct sum, so the queried edge only needs the open rows in its own class. The CFTP sequence and random stream remain identical.",
        "replays": trials,
    }
    destination.write_text(json.dumps(evidence, indent=2) + "\n")
    print(json.dumps(evidence, indent=2), flush=True)


if __name__ == "__main__":
    verify()
