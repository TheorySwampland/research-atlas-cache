# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Generate free-box cluster data for the magnetic response across actual octants."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output" / "raw" / "split-seam"
BETA = .221654626


def sample(task):
    binary, side, replica, burn, kept, mode = task
    namespace = {"tile-orbit": "split-seam-v1", "face-report": "split-face-v1",
                 "tree-report": "split-tree-v1", "total-orbit": "split-total-v1", "small-cell": "split-mean-v1"}[mode]
    seed = int.from_bytes(sha256(f"{namespace}/{side}/{replica}".encode()).digest()[:8], "big")
    meta = {"format": f"split-seam-{mode}/1", "side": side, "replica": replica,
            "beta": BETA, "seed": seed, "burn": burn, "kept": kept, "boundary": "free"}
    prefix = {"tile-orbit": "free", "face-report": "face", "tree-report": "tree", "total-orbit": "total", "small-cell": "mean"}[mode]
    target = OUT / f"{prefix}-{side}-{replica}.npz"
    if target.exists():
        with np.load(target) as data:
            if json.loads(data["metadata"].item()) != meta:
                raise ValueError(f"cached {target} has different run parameters")
        return
    with TemporaryDirectory(dir=OUT) as tmp:
        raw = Path(tmp) / "samples.bin"
        subprocess.run([binary, str(side), str(BETA), str(seed), str(burn), str(kept), raw, mode], check=True)
        values = np.fromfile(raw, dtype={"small-cell": "<f8", "tree-report": "<i2"}.get(mode, "<i4"))
        new = Path(tmp) / "samples.npz"
        if mode == "tile-orbit":
            samples = values.reshape(kept, 8, 64)
            total = samples.sum(axis=1)
            if np.any((total - (side//4)**3) % 2) or np.any(np.abs(samples).sum(axis=1) > (side//4)**3):
                raise ValueError("inconsistent FK contributions to tile magnetization")
            np.savez_compressed(new, orbit=samples.astype(np.int16), metadata=json.dumps(meta))
        elif mode == "small-cell":
            assert values.shape == (kept,) and np.all(np.abs(values)<=side**3)
            np.savez_compressed(new, mean=values, metadata=json.dumps(meta))
        elif mode == "total-orbit":
            samples = values.reshape(kept,8)
            assert np.all(np.abs(samples).sum(axis=1)<=side**3)
            assert not np.any(samples.sum(axis=1)%2)
            np.savez_compressed(new, mass=samples, metadata=json.dumps(meta))
        elif mode == "tree-report":
            samples = values.reshape(kept, 1022+512)
            assert np.all(np.abs(samples[:, 1022:]) <= (side//8)**3)
            assert np.all(samples[:, 0] == samples[:, 1])
            np.savez_compressed(new, boundary=samples[:, :1022], leaves=samples[:, 1022:],
                                metadata=json.dumps(meta))
        else:
            samples = values.reshape(kept, 3, 18)
            total = samples[:, :, :2].sum(axis=2)
            assert np.all(total == total[:, :1])
            assert np.all(np.abs(samples[:, :, 2:]) <= (side//4)**2)
            np.savez_compressed(new, face=samples, metadata=json.dumps(meta))
        new.replace(target)
        print("completed", side, replica, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sides", type=int, nargs="+", default=[64, 32, 16, 8])
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--mode", choices=("tile-orbit", "face-report", "tree-report", "total-orbit", "small-cell"), default="tile-orbit")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    binary = OUT / f"{args.mode}-sampler"
    subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic",
                    HERE / "wick-path-free.cpp", "-o", binary], check=True)
    if args.mode == "small-cell":
        tasks = [(binary, side, i, 1024, 8192, args.mode) for side in args.sides for i in range(4)]
    elif args.mode == "total-orbit":
        tasks = [(binary, side, i, 1024, 2048 if side == 128 else 8192, args.mode)
                 for side in args.sides for i in range(4)]
    elif args.mode == "tree-report":
        tasks = [(binary, side, i, 1024, 2048 if side == 128 else 4096, args.mode)
                 for side in args.sides for i in range(4 if side == 128 else 8)]
    elif args.mode == "face-report":
        tasks = [(binary, side, i, 1024, 8192 if side == 64 else 16384, args.mode)
                 for side in args.sides for i in range(8)]
    else:
        tasks = [(binary, side, i, 1024, 4096 if side == 64 else 8192, args.mode)
                 for side in args.sides for i in range(4)]
    with ThreadPoolExecutor(args.workers) as pool:
        list(pool.map(sample, tasks))
