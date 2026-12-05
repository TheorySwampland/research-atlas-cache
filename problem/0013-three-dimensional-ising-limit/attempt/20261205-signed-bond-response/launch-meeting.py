#!/usr/bin/env python3
"""Generate the independent signed-bond meeting and spin samples."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import subprocess
import tempfile
from time import monotonic


HERE = Path(__file__).resolve().parent
FK_INCLUDE = HERE.parents[4] / "Topic/ising-model-cache/research/critical-3d-ising-current-numerics/work"
MEETING = (768, 64, 32, 12)
SPIN = (768, 1536)
REPLICATES = {"pilot": 5, "holdout": 12}
HEADERS = {
    "meeting": ["block1", "block2", "weight", "meet"] + [f"{kind}{i}" for kind in "oe" for i in range(6)],
    "spin": ["sweep"] + [f"s{i}" for i in range(6)],
}


def validate_structure(path, mode):
    """Check completeness while keeping the holdout observations blinded."""
    expected_header = ",".join(HEADERS[mode])
    expected_rows = MEETING[1] * MEETING[3] if mode == "meeting" else SPIN[1]
    with path.open() as stream:
        if stream.readline().rstrip("\n") != expected_header:
            raise ValueError(f"Unexpected CSV header in {path}")
        rows = 0
        for rows, line in enumerate(stream, start=1):
            if not line.endswith("\n") or line.count(",") != len(HEADERS[mode]) - 1:
                raise ValueError(f"Invalid CSV row {rows} in {path}")
        if rows != expected_rows:
            raise ValueError(f"Expected {expected_rows} rows, found {rows} in {path}")


def sample(binary, raw, seed_base, stage, mode, replica):
    start = monotonic()
    directory = raw / mode
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"{stage}-{replica:02d}.csv"
    if path.exists():
        validate_structure(path, mode)
        return path, "existing"
    stage_offset = 0 if stage == "pilot" else 1_000_000
    mode_offset = 0 if mode == "meeting" else 100_000
    seed = seed_base + stage_offset + mode_offset + 100 * replica
    design = MEETING if mode == "meeting" else SPIN
    command = [str(binary), mode, *map(str, design), str(seed)]
    with tempfile.NamedTemporaryFile(mode="w", dir=directory, suffix=".part", delete=False) as stream:
        partial = Path(stream.name)
        try:
            subprocess.run(command, stdout=stream, check=True)
            stream.close()
            validate_structure(partial, mode)
            partial.replace(path)
        finally:
            partial.unlink(missing_ok=True)
    return path, f"{monotonic() - start:.1f} s"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=REPLICATES)
    parser.add_argument("--corridor", action="store_true", help="sample the diagonal corridor bond groups")
    parser.add_argument("--workers", type=int, choices=range(1, 4), default=3)
    parser.add_argument("--fk-include", type=Path, default=FK_INCLUDE)
    parser.add_argument("--compiler", default="clang++")
    args = parser.parse_args()
    raw = HERE / "raw"
    seed_base = 4_752_000_000
    binary_name = "meeting-sample"
    flags = []
    if args.corridor:
        raw = raw / "corridor"
        seed_base = 4_762_000_000
        binary_name += "-corridor"
        flags.append("-DSIGNED_CORRIDOR")
    with tempfile.TemporaryDirectory(prefix="signed-bond-meeting-") as directory:
        binary = Path(directory) / binary_name
        subprocess.run(
            [args.compiler, "-std=c++17", "-O3", "-DNDEBUG", *flags, "-I", str(args.fk_include),
             str(HERE / "meeting-sample.cpp"), "-o", str(binary)],
            check=True,
        )
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            jobs = [pool.submit(sample, binary, raw, seed_base, args.stage, mode, replica)
                    for replica in range(1, REPLICATES[args.stage] + 1) for mode in HEADERS]
            for job in as_completed(jobs):
                path, status = job.result()
                print(f"{path.relative_to(HERE)} {status}", flush=True)


if __name__ == "__main__":
    main()
