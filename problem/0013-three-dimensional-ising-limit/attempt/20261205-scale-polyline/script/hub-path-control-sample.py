# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Independent native free FK orbit confirmation for the root-path control."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output" / "raw" / "hub-path-control"
BETA = .221654626
FORMAT = "hub-path-root-orbit/1"
BURN = 1024
KEPT = 16384


def sample(binary, side, i):
    final = OUTPUT / f"hub-path-control-free-L{side}-orbit-{i:02d}.npz"
    seed = int.from_bytes(sha256(f"{FORMAT}:{side}:{i}".encode()).digest()[:8], "big")
    meta = {"format": FORMAT, "boundary": "free", "L": side, "J": BETA, "replica": i,
            "seed": seed, "burn": BURN, "kept": KEPT, "mark_corners": [0,3,5,6]}
    if final.exists():
        with np.load(final, allow_pickle=False) as f:
            if json.loads(f["metadata"].item()) != meta or f["orbit"].shape != (KEPT,16,5):
                raise ValueError(f"cached orbit does not match {final}")
        return final
    with TemporaryDirectory(dir=OUTPUT) as temp:
        temporary = Path(temp)
        binary_output = temporary/"full-orbit.bin"
        subprocess.run([str(binary),str(side),str(BETA),str(seed),str(BURN),str(KEPT),
                        str(binary_output),"orbit"], check=True)
        source_shape = (KEPT,16,5+6*(side.bit_length()-2))
        source = np.fromfile(binary_output,dtype="<f8").reshape(source_shape)
        retained = np.ascontiguousarray(source[:,:,:5])
        if not np.isfinite(retained).all() or np.any(np.abs(retained.sum(axis=1))>1+1e-12):
            raise RuntimeError("invalid original marks or total magnetization")
        path = temporary/final.name
        np.savez_compressed(path,orbit=retained,metadata=json.dumps(meta))
        path.replace(final)
    return final


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, choices=(8,16,32), default=32)
    args = parser.parse_args()
    OUTPUT.mkdir(parents=True,exist_ok=True)
    binary = OUTPUT/"hub-path-control-free-sampler"
    source = HERE/"wick-path-free.cpp"
    if not binary.exists() or binary.stat().st_mtime<source.stat().st_mtime:
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic",str(source),
                        "-o",str(binary)],check=True)
    with ThreadPoolExecutor(2) as executor:
        for path in executor.map(lambda i: sample(binary,args.side,i),range(4,8)):
            print(path.relative_to(HERE.parent / "output"),flush=True)


if __name__ == "__main__":
    main()
