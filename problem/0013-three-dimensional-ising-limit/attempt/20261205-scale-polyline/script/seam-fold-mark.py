"""Poisson two-mark connectivity events on both colors of the reflected FK box."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import fmean, pstdev
import subprocess
import time

OUTPUT = Path(__file__).resolve().parent.parent / "output"
RAW = OUTPUT / "raw" / "seam-fold-mark"
LEGACY = OUTPUT / "raw" / "seam-fold-clip"
PROTOCOL = {32: (256, 3), 64: (256, 3), 128: (128, 3), 256: (64, 1)}
RATES = (("half", 0.5), ("one", 1.0), ("two", 2.0))
BASE_FIELDS = ("report", "axis", "x", "y", "s2", "d2")


def read_csv(path):
    with path.open() as stream:
        return [{key: float(value) for key, value in row.items()} for row in csv.DictReader(stream)]


def collect(side, index, kept, axes, scale, allow_run):
    seed = int.from_bytes(sha256(f"fold-clip/v1/{side}/{index}".encode()).digest()[:8], "big")
    path = RAW / f"{side}-{index}-{kept}-{axes}.csv"
    if not path.exists():
        if not allow_run:
            raise FileNotFoundError(path)
        subprocess.run([RAW / "sample", str(side), str(seed), str(kept),
                        "ordered" if index % 2 else "random", str(axes), path,
                        "--marks", str(math.sqrt(scale * side**5))], check=True)
    legacy = LEGACY / path.name
    rows = read_csv(path)
    reference = read_csv(legacy)
    if len(rows) != kept * axes or len(reference) != len(rows):
        raise ValueError(f"invalid replay length in {path}")
    for row, old in zip(rows, reference):
        if any(row[key] != old[key] for key in BASE_FIELDS):
            raise ValueError(f"reference replay mismatch in {path}")
        for color in ("plus", "minus"):
            second = row["x" if color == "plus" else "y"] / scale
            last = 0.0
            for tag, rate in RATES:
                probability = row[f"{color}_{tag}"]
                if not last <= probability <= min(1., rate**2 * second / 2) + 1e-10:
                    raise ValueError(f"invalid collision probability in {path}")
                last = probability
    provenance = dict(file=str(path.relative_to(OUTPUT)), paired=str(legacy.relative_to(OUTPUT)),
                      seed=seed, sha256=sha256(path.read_bytes()).hexdigest(),
                      paired_sha256=sha256(legacy.read_bytes()).hexdigest())
    return rows, provenance


def summarize(chains, scale):
    native = fmean(fmean(row["x"] for row in rows) for rows in chains)
    result = dict(native_variance_unit=native, frozen_to_native=scale/native)

    def statistics(x, y):
        marginal = [(fmean(row[x] for row in chain), fmean(row[y] for row in chain))
                    for chain in chains]
        joint = fmean(fmean(row[x]*row[y] for row in chain) for chain in chains)
        independent = fmean(a*d for i, (a, b) in enumerate(marginal)
                            for j, (c, d) in enumerate(marginal) if i != j)
        return (fmean(a for a, b in marginal), fmean(b for a, b in marginal),
                joint, independent, independent-joint)

    result["raw_fold_lower"] = statistics("x", "y")[4] / native**2
    for tag, rate in RATES:
        plus, minus, joint, independent, gap = statistics(f"plus_{tag}", f"minus_{tag}")
        result.update({f"{tag}_plus": plus, f"{tag}_minus": minus, f"{tag}_joint": joint,
                       f"{tag}_independent": independent, f"{tag}_gap": gap,
                       f"{tag}_minus_response": gap/(1-plus),
                       f"{tag}_lower": 4*(scale/native)**2*gap/rate**4})
    return result


def study(side, workers, allow_run):
    kept, axes = PROTOCOL[side]
    source = OUTPUT / f"seam-fold-clip-{side}-8-{kept}.json"
    scale = json.loads(source.read_text())["threshold_in_external_variance_units"]
    start = time.monotonic()
    with ThreadPoolExecutor(workers) as pool:
        data = list(pool.map(lambda i: collect(side,i,kept,axes,scale,allow_run), range(8)))
    groups = [group for group, _ in data]
    central = summarize(groups,scale)
    leaves = [summarize(groups[:i]+groups[i+1:],scale) for i in range(len(groups))]
    se = {key: math.sqrt(len(groups)-1)*pstdev(group[key] for group in leaves) for key in central}
    mid = kept*axes//2
    result = dict(side=side, rates=[rate for _, rate in RATES], primary_rate=1., kept=kept,
                  axes=axes, burn=1024, stride=8, frozen_reference=str(source.relative_to(OUTPUT)),
                  variance_unit_exponent=5, replayed_fields=BASE_FIELDS,
                  calibration_variance_in_l5=scale, central=central, chain_se=se,
                  halves=[summarize([g[:mid] for g in groups],scale),
                          summarize([g[mid:] for g in groups],scale)],
                  records=[record for _, record in data])
    (OUTPUT/f"seam-fold-mark-{side}-8-{kept}.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(side, round(time.monotonic()-start,1), [(key,round(central[key],6),round(se[key],6))
          for key in ("one_joint","one_independent","one_gap","one_lower","raw_fold_lower")],flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sides",nargs="+",type=int,choices=tuple(PROTOCOL),default=list(PROTOCOL))
    parser.add_argument("--jobs",type=int,default=4)
    parser.add_argument("--collect",action="store_true")
    args = parser.parse_args()
    if args.jobs < 1:
        parser.error("jobs must be positive")
    RAW.mkdir(parents=True,exist_ok=True)
    for side in args.sides:
        study(side,args.jobs,args.collect)
