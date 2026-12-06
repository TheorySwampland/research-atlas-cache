# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Genuine free-boundary Ising snapshots with interior tetrahedral marks."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output" / "raw" / "wick-path" / "free"
BETA = 0.221654626
FORMAT = "wick-path-free/1"
CORNERS = (0, 3, 5, 6)
REPLICAS = 8
BURN = 1024
KEPT = 4096


def raw_run(binary, side, beta, seed, burn, kept, path):
    subprocess.run([str(binary), str(side), str(beta), str(seed), str(burn), str(kept), str(path)],
                   check=True)
    layout = np.dtype([("energy", "<i4"), ("mark", "<f8", (4,)),
                       ("block", "i1", (side//2,)*3)])
    draws = np.fromfile(path, dtype=layout)
    edge_count = 3*side**2*(side-1)
    if (len(draws) != kept or np.any(np.abs(draws["energy"]) > edge_count)
            or np.any((draws["energy"] - edge_count) % 2)
            or np.any(~np.isfinite(draws["mark"])) or np.any(np.abs(draws["mark"]) > 1 + 1e-12)
            or np.any(np.abs(draws["block"]) > 8) or np.any(draws["block"] % 2)):
        raise RuntimeError("free-box payload failed validation")
    return draws


def replica(binary, side, index):
    folder = OUTPUT / f"L{side}"
    folder.mkdir(exist_ok=True, parents=True)
    archive = folder / f"wick-path-replica-{index:02d}.npz"
    seed = int.from_bytes(sha256(f"{FORMAT}:{side}:{index}".encode()).digest()[:8], "big")
    metadata = {"format": FORMAT, "boundary": "free", "L": side, "J": BETA, "replica": index,
                "split": "train" if index < REPLICAS//2 else "validation",
                "seed": seed, "burn": BURN, "kept": KEPT, "mark_corners": list(CORNERS),
                "geometry": "free cube 0<=x_i<L; centers L/4+L/2 times corner bits",
                "mark": "original normalized bump weights", "block": "2^3 fine spins per dyadic block"}
    if archive.exists():
        with np.load(archive) as raw:
            if json.loads(raw["metadata"].item()) != metadata or raw["block"].shape != (KEPT,)+(side//2,)*3:
                raise RuntimeError(f"saved archive differs in {archive}")
        return archive
    with TemporaryDirectory(dir=folder) as tmp:
        temporary = Path(tmp)
        draws = raw_run(binary, side, BETA, seed, BURN, KEPT, temporary / "draws.bin")
        pending = temporary / archive.name
        np.savez_compressed(pending, metadata=json.dumps(metadata),
                            **{name: draws[name] for name in draws.dtype.names})
        pending.replace(archive)
    return archive


def orbit_replica(binary, side, index, confirm):
    kind = "free-orbit-confirm" if confirm else "free-orbit"
    kept = 32768 if confirm else KEPT
    folder = OUTPUT.parent / kind / f"L{side}"
    folder.mkdir(exist_ok=True, parents=True)
    archive = folder / f"wick-path-orbit-{index:02d}.npz"
    format_name = "wick-path-free-fk-orbit/1"
    seed_source = f"{format_name}:{side}:{index}"
    if confirm:
        seed_source += ":confirmation"
    seed = int.from_bytes(sha256(seed_source.encode()).digest()[:8], "big")
    metadata = {"format": format_name, "boundary": "free", "L": side, "J": BETA,
                "replica": index, "split": "validation", "seed": seed, "burn": BURN,
                "kept": kept, "mark_corners": list(CORNERS)}
    shape = (kept, 16, 5 + 6*(side.bit_length()-2))
    if archive.exists():
        with np.load(archive) as raw:
            if json.loads(raw["metadata"].item()) != metadata or raw["orbit"].shape != shape:
                raise RuntimeError(f"saved orbit differs in {archive}")
        return archive
    with TemporaryDirectory(dir=folder) as tmp:
        temporary = Path(tmp)
        raw = temporary / "orbit.bin"
        subprocess.run([str(binary), str(side), str(BETA), str(seed), str(BURN), str(kept),
                        str(raw), "orbit"], check=True)
        group = np.fromfile(raw, dtype="<f8").reshape(shape)
        if not np.isfinite(group).all() or np.any(np.abs(group.sum(axis=1)) > 1 + 1e-12):
            raise RuntimeError("invalid full-carrier orbit")
        for mask in range(16):
            for k in range(4):
                if not mask & (1 << k) and np.any(group[:, mask, k]):
                    raise RuntimeError("orbit group assigned to the wrong mark")
        pending = temporary / archive.name
        np.savez_compressed(pending, metadata=json.dumps(metadata), orbit=group)
        pending.replace(archive)
    return archive


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, nargs="+", choices=(8, 16, 32), default=[8, 16, 32])
    parser.add_argument("--orbit", action="store_true", help="collect independent FK gauge-orbit holdouts")
    parser.add_argument("--confirm", action="store_true", help="use longer, independent orbit holdout chains")
    args = parser.parse_args()
    if args.confirm and not args.orbit:
        parser.error("--confirm requires --orbit")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    binary = OUTPUT / "wick-path-free"
    subprocess.run(["c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
                    str(HERE / "wick-path-free.cpp"), "-o", str(binary)], check=True)
    with TemporaryDirectory(dir=OUTPUT) as tmp:
        side = 8
        draws = raw_run(binary, side, 0, 7218129, 0, 4096, Path(tmp) / "zero.bin")
        energy = draws["energy"]
        if (abs(energy.mean()) > 3 or abs(energy.var()/(3*side**2*(side-1))-1) > .1
                or abs(np.mean(draws["block"].astype(float)**2)-8) > .12):
            raise RuntimeError("free sampler independent-spin check failed")
    with ThreadPoolExecutor(2) as workers:
        indices = range(REPLICAS//2, REPLICAS) if args.orbit else range(REPLICAS)
        for side in sorted(set(args.side)):
            pairs = product((side,), indices)
            if args.orbit:
                files = workers.map(lambda pair: orbit_replica(binary, *pair, args.confirm), pairs)
            else:
                files = workers.map(lambda pair: replica(binary, *pair), pairs)
            for file in files:
                print(file.relative_to(HERE.parent / "output"), flush=True)


if __name__ == "__main__":
    main()
