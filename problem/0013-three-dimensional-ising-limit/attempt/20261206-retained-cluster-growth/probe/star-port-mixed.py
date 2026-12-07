"""Replay native root seams with independent and local-cycle passive FK backgrounds."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
from itertools import islice
import json
from pathlib import Path
import runpy
import shutil
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
PROBE = runpy.run_path(str(HERE / "star-port-replay.py"))
REPLAY = PROBE["REPLAY"]
DATA = PROBE["DATA"]
REPETITIONS = 4


def profile_totals(multi, pendants, area, allow_repeated_multi=False):
    terminal_contacts = [0] * 8
    component_count = mass = 0
    seen = set()
    for profile, frequency, mass_sum in multi:
        key = tuple(profile)
        if (len(profile) != 8 or (key in seen and not allow_repeated_multi) or sum(n > 0 for n in profile) < 2
                or any(not 0 <= n <= 3 * area for n in profile) or not 1 <= frequency <= mass_sum):
            raise ValueError("invalid multi-terminal profile")
        seen.add(key)
        for i, n in enumerate(profile):
            terminal_contacts[i] += n * frequency
        component_count += frequency
        mass += mass_sum
    seen.clear()
    for terminal, count, frequency, mass_sum in pendants:
        key = terminal, count
        if (not 0 <= terminal < 8 or not 1 <= count <= 3 * area
                or key in seen or not 1 <= frequency <= mass_sum):
            raise ValueError("invalid pendant profile")
        seen.add(key)
        terminal_contacts[terminal] += count * frequency
        component_count += frequency
        mass += mass_sum
    return terminal_contacts, component_count, mass


def verify(records, audit, side, replica, seed, kept, base):
    archive = REPLAY["OLD_DATA"] / f"free-{side}-{replica}.csv"
    area = (side // 2)**2
    open_base = gzip.open if base.suffix == ".gz" else open
    with (records.open() as rec, audit.open(newline="") as native,
          archive.open(newline="") as source, open_base(base, "rt") as paired):
        rows = zip(rec, csv.reader(native), islice(csv.DictReader(source), kept), islice(paired, kept), strict=True)
        count = 0
        for count, (line, measured, prior, base_line) in enumerate(rows, 1):
            where = f"L={side} chain={replica} sample={count - 1}"
            if measured != [prior[key] for key in PROBE["AUDIT"]]:
                raise ValueError(f"native archive mismatch at {where}")
            mixed, base_record = json.loads(line), json.loads(base_line)
            if any((row["side"], row["chain"], row["sample"]) != (side, replica, count - 1)
                   for row in (mixed, base_record)) or mixed["shadow_seed"] != str(seed):
                raise ValueError(f"mixed replay identity mismatch at {where}")
            multi = (item[1:] for item in base_record["passive"])
            base_contacts, base_count, base_mass = profile_totals(
                multi, base_record["pendant"], area, allow_repeated_multi=True,
            )
            if not 0 <= 4 * mixed["cycle_blocks"] <= mixed["passive_bundles"] <= 12 * area:
                raise ValueError(f"invalid passive bundle or cycle count at {where}")
            if any(len(mixed[key]) != REPETITIONS for key in ("independent", "cycle", "cycle_overrides")):
                raise ValueError(f"wrong number of shadow repetitions at {where}")
            for lower, upper, overrides in zip(mixed["independent"], mixed["cycle"],
                                               mixed["cycle_overrides"], strict=True):
                if not 0 <= overrides <= mixed["cycle_blocks"] or (overrides == 0 and lower != upper):
                    raise ValueError(f"invalid cycle override count at {where}")
                lower_contacts, lower_count, lower_mass = profile_totals(lower["multi"], lower["pendant"], area)
                upper_contacts, upper_count, upper_mass = profile_totals(upper["multi"], upper["pendant"], area)
                if (lower_contacts != base_contacts or upper_contacts != base_contacts
                        or not upper_count <= lower_count <= base_count
                        or not base_mass <= lower_mass <= upper_mass <= side**3 - sum(base_record["masses"])):
                    raise ValueError(f"passive contraction lost contacts or duplicated mass at {where}")
        if count != kept:
            raise ValueError(f"incomplete native shadow replay at L={side} chain={replica}")


def publish(records, zipped):
    with records.open("rb") as source, zipped.open("wb") as output:
        with gzip.GzipFile(filename="", fileobj=output, mode="wb", mtime=0) as compressed:
            shutil.copyfileobj(source, compressed)
    shutil.move(zipped, DATA / zipped.name)


def collect(binary, side, replica, kept, with_base):
    metadata = REPLAY["sample_metadata"](side, replica)
    seed = REPLAY["seed"](f"native-root-passive-shadow/1/{side}/{replica}")
    name = f"mixed-{side}-{replica}.jsonl.gz"
    base_name = f"free-{side}-{replica}.jsonl.gz"
    with TemporaryDirectory(prefix=f"star-port-mixed-{side}-{replica}-") as temporary:
        directory = Path(temporary)
        records, audit = directory / "records.jsonl", directory / "audit.csv"
        base = directory / "base.jsonl" if with_base else DATA / base_name
        extra = [base] if with_base else []
        subprocess.run([binary, str(side), str(replica), str(metadata["seed"]), str(metadata["burn"]),
                        str(kept), records, audit, str(seed), *extra], check=True)
        verify(records, audit, side, replica, seed, kept, base)
        if with_base:
            PROBE["verify"](base, audit, side, replica, kept)
            publish(base, directory / base_name)
        publish(records, directory / name)
    print(f"L={side} chain={replica}: verified {kept} native rows and {REPETITIONS} paired shadow repetitions",
          flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", nargs="+", type=int, choices=REPLAY["ALL_SIZES"], default=[32, 64, 128])
    parser.add_argument("--chain", nargs="+", type=int, choices=range(4), default=range(4))
    parser.add_argument("--kept", type=int, default=32)
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--with-base", action="store_true", help="write the paired physical records in the same replay")
    args = parser.parse_args()
    if not 1 <= args.kept <= min(REPLAY["ALL_SIZES"][side][1] for side in args.size):
        parser.error("--kept must fit every requested archived prefix")
    DATA.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="star-port-mixed-build-") as temporary:
        binary = PROBE["build"](Path(temporary), mixed=True)
        with ThreadPoolExecutor(max_workers=args.jobs) as executor:
            jobs = [executor.submit(collect, binary, side, replica, args.kept, args.with_base)
                    for side in args.size for replica in args.chain]
            for job in jobs:
                job.result()


if __name__ == "__main__":
    main()
