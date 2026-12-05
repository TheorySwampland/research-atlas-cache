"""Independent hard Ising controls for the final scale-dependent Hamiltonians."""

import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    beta = "0.221654626"
    jobs = [(r, n, c) for r, n in ((4, 3072), (8, 2048), (16, 1280)) for c in range(6)]

    def run(job):
        r, n, chain = job
        seed = 441626000 + r*1000 + chain
        target = args.output / f"hard-R{r}-c{chain}.csv"
        if target.exists():
            with target.open() as stream:
                rows = list(csv.DictReader(stream))
            if len(rows) == n and "Wfk" in rows[0]:
                return
            raise RuntimeError(f"incomplete file {target}")
        temp = target.with_suffix(".partial")
        strengths = ",".join([beta] * (r.bit_length()-2))
        with temp.open("w") as stream:
            subprocess.run([args.binary, str(6*r), str(r), beta, strengths, "384", str(n),
                            str(seed)], check=True, stdout=stream)
        temp.replace(target)
        print(f"R={r} chain={chain} samples={n} seed={seed}", flush=True)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(run, jobs))


if __name__ == "__main__":
    main()
