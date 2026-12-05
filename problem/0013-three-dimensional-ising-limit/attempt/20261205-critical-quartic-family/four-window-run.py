"""Run the independent cubic Ising chains. Outputs and executable live outside the repo."""

import argparse
import csv
import os
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


# (host side, window side, discarded sweeps, retained sweeps).
# Size controls share a window geometry with the main aspect-six samples.
CASES = (
    (24, 4, 512, 6144),
    (32, 8, 512, 4096),
    (48, 8, 512, 4096),
    (64, 8, 512, 2048),
    (72, 12, 512, 2048),
    (96, 16, 512, 1536),
)
BETA = "0.221654626"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--binary", required=True, type=Path)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--chains", type=int, default=8)
    parser.add_argument("--mode", choices=("main", "fk", "radial", "radial_repeat", "hyper"), default="main")
    parser.add_argument("--settings", type=Path, help="CSV of direct-ensemble settings")
    parser.add_argument("--size", nargs="*", type=int, help="optional subset of host sides")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    binary = args.binary.resolve(strict=True)
    direct = args.mode in ("hyper", "radial", "radial_repeat")
    cases = CASES
    parameters = {}
    if direct:
        if args.settings is None:
            parser.error("direct sampling requires --settings")
        with args.settings.open() as stream:
            settings = [r for r in csv.DictReader(stream) if r["model"] == args.mode]
        cases = [(int(r["L"]), int(r["R"]), int(r["burn"]), int(r["sweeps"])) for r in settings]
        parameters = {(int(r["L"]), int(r["R"])): [r[k] for k in ("strength", "K1", "K2", "K3")]
                      for r in settings}
    jobs = [(bc, length, side, burn, count, chain)
            for length, side, burn, count in cases
            if args.size is None or length in args.size
            if args.mode != "fk" or length == 6*side
            for chain in range(args.chains)
            for bc in (("f", "p") if args.mode == "main" else ("f",))]

    def run(case):
        bc, length, side, burn, count, chain = case
        name = f"{bc}-L{length}-R{side}-c{chain}"
        dest = args.output / (name + ".csv")
        seed = 2026120500000 + length*100000 + side*1000 + (100 if bc == "p" else 0) + chain
        if direct:
            seed += {"radial": 400000000, "hyper": 800000000, "radial_repeat": 1200000000}[args.mode]
        if dest.exists():
            with dest.open() as stream:
                reader = csv.reader(stream)
                required = "Eax" if direct else ("C01" if args.mode == "main" else "QtVfk")
                if required in next(reader) and sum(1 for _ in reader) == count:
                    return
            raise RuntimeError(f"incompatible output {dest}")
        temp = dest.with_suffix(".partial")
        start = time.monotonic()
        options = parameters[length, side] if direct else [bc, BETA]
        with temp.open("w") as stream:
            subprocess.run([binary, str(length), str(side), *options, str(burn), str(count),
                            str(seed)], stdout=stream, check=True)
        os.replace(temp, dest)
        print(f"{name}: {count} sweeps, seed {seed}, {time.monotonic()-start:.1f} s", flush=True)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(run, jobs))


if __name__ == "__main__":
    main()
