# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output" / "raw" / "ensemble"
PREVIOUS = HERE.parent / "output"
SIDES = (8, 16, 32)
KINDS = ("native", "weak")
MARKED_CORNERS = (0, 3, 5, 6)
REPLICAS = 8
BURN = 1024
KEPT = 4096
FORMAT = "magnetic-block-ensemble/1"


def settings(kind, side, replica):
    pilot_path = PREVIOUS / "raw" / "lift" / str(side) / "pilot.json"
    if pilot_path.exists():
        pilot = json.loads(pilot_path.read_text())
        source = str(pilot_path.relative_to(HERE.parent))
    else:
        summary_path = PREVIOUS / "lift-result.json"
        pilot = json.loads(summary_path.read_text())["L"][str(side)]["pilot"]
        source = f"{summary_path.relative_to(HERE.parent)}:L.{side}.pilot"
    coupling = pilot["native_beta"] if kind == "native" else pilot["couplings"][0]
    digest = sha256(f"{FORMAT}:{kind}:{side}:{replica}".encode()).digest()
    return {
        "format": FORMAT,
        "ensemble": kind,
        "L": side,
        "J": coupling,
        "coupling_source": (
            f"{source}:"
            + ("native_beta" if kind == "native" else "couplings[0]")
        ),
        "replica": replica,
        "split": "train" if replica < REPLICAS // 2 else "validation",
        "seed": int.from_bytes(digest[:8], "big"),
        "sampler": "periodic Swendsen-Wang, mt19937_64, one sweep per kept draw",
        "burn": BURN,
        "kept": KEPT,
        "block": "integer sum of 2^3 fine spins, u=(physical+L/4) mod L, axes x,y,z",
        "mark": "original volume-normalized product bump with support |d|<L/6",
        "mark_corners": MARKED_CORNERS,
        "point": "signed fine spins at physical 0,L/2; corner order 4x+2y+z",
        "energy": "sum of fine nearest-neighbor spin products; each bond counted once",
    }


def dtype(side):
    block_side = side // 2
    return np.dtype([
        ("energy", "<i4"),
        ("mark", "<f8", (4,)),
        ("point", "i1", (8,)),
        ("block", "i1", (block_side, block_side, block_side)),
    ])


def validate(records, meta, count):
    side = meta["L"]
    if len(records) != count:
        raise ValueError(f"expected {count} samples, read {len(records)}")
    energy = records["energy"]
    if np.any(np.abs(energy) > 3 * side**3) or np.any(energy % 4):
        raise ValueError("invalid periodic energy")
    point = records["point"]
    if np.any(np.abs(point) != 1):
        raise ValueError("invalid point signs")
    mark = records["mark"]
    if np.any(~np.isfinite(mark)) or np.any(np.abs(mark) > 1 + 1e-12):
        raise ValueError("invalid normalized marks")
    block = records["block"]
    if np.any(np.abs(block) > 8) or np.any(block % 2):
        raise ValueError("invalid fine block sums")


def write_archive(path, records, meta):
    with ZipFile(path, "w", compression=ZIP_DEFLATED, compresslevel=1) as archive:
        for name in records.dtype.names:
            with archive.open(name + ".npy", "w") as entry:
                np.lib.format.write_array(entry, np.ascontiguousarray(records[name]))
        with archive.open("metadata.npy", "w") as entry:
            np.lib.format.write_array(entry, np.array(json.dumps(meta)))


def comparable(meta):
    # Samples saved before the reorganization name the coupling source under 20261205-periodic-block-flow/.
    source = meta["coupling_source"]
    for prefix in ("20261205-periodic-block-flow/", "output/"):
        if source.startswith(prefix):
            return {**meta, "coupling_source": source[len(prefix):]}
    return meta


def run_replica(binary, kind, side, replica):
    meta = settings(kind, side, replica)
    destination = OUTPUT / kind / f"L{side}" / f"replica-{replica:02d}.npz"
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.exists():
        with np.load(destination, allow_pickle=False) as saved:
            if comparable(json.loads(saved["metadata"].item())) != comparable(json.loads(json.dumps(meta))):
                raise ValueError(f"metadata mismatch in {destination}")
            if saved["block"].shape != (KEPT, side // 2, side // 2, side // 2):
                raise ValueError(f"block shape mismatch in {destination}")
        return destination
    with TemporaryDirectory(prefix=f".replica-{replica:02d}-", dir=destination.parent) as tmp:
        raw = Path(tmp) / "draws.bin"
        subprocess.run([
            str(binary), str(side), repr(meta["J"]), str(meta["seed"]),
            str(BURN), str(KEPT), str(raw),
        ], check=True)
        if raw.stat().st_size != KEPT * dtype(side).itemsize:
            raise ValueError(f"incorrect binary payload size in {raw}")
        records = np.fromfile(raw, dtype=dtype(side))
        validate(records, meta, KEPT)
        archive = Path(tmp) / destination.name
        write_archive(archive, records, meta)
        archive.replace(destination)
    return destination


def self_test(binary):
    subprocess.run([str(binary), "--self-test"], check=True)
    with TemporaryDirectory(prefix=".zero-check-", dir=OUTPUT) as tmp:
        raw = Path(tmp) / "draws.bin"
        meta = settings("native", 8, 0)
        subprocess.run([str(binary), "8", "0", str(meta["seed"]), "0", "4096", str(raw)],
                       check=True)
        draws = np.fromfile(raw, dtype=dtype(8))
        validate(draws, meta, 4096)
        block = draws["block"].astype(np.float64)
        energy = draws["energy"]
        if (
            abs(np.mean(block)) > 0.04
            or abs(np.mean(block**2) - 8) > 0.12
            or abs(np.mean(energy)) > 3
            or abs(np.var(energy) / (3 * 8**3) - 1) > 0.1
            or np.max(np.abs(np.mean(draws["point"], axis=0))) > 0.06
        ):
            raise ValueError("independent-spin check failed at J=0")


def build_sampler(binary):
    subprocess.run([
        "c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
        str(HERE / "magnetic-sampler.cpp"), "-o", str(binary),
    ], check=True)


def sample(sides):
    OUTPUT.mkdir(parents=True, exist_ok=True)
    binary = OUTPUT / "magnetic-sampler"
    build_sampler(binary)
    self_test(binary)
    for side in sides:
        with ThreadPoolExecutor(max_workers=2) as workers:
            pending = [
                workers.submit(run_replica, binary, kind, side, replica)
                for replica in range(REPLICAS) for kind in KINDS
            ]
            for task in as_completed(pending):
                print(task.result().relative_to(HERE.parent / "output"), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, choices=SIDES, nargs="+", default=SIDES)
    options = parser.parse_args()
    sample(sorted(set(options.side)))
