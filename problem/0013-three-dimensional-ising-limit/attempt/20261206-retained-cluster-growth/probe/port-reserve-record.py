"""Record outgoing passive groups for the archived two-layer seed geometry."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import gzip
from itertools import islice
import json
from pathlib import Path
import runpy
import shutil
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
TWO = runpy.run_path(str(HERE / "two-port-record.py"))
REPLAY = TWO["REPLAY"]
DATA = HERE / "data" / "port-reserve"
CAPACITY = 32


def terminal_parent(terminal, gates):
    if 0 <= terminal < 64:
        return terminal // 8
    parent, rank = divmod(terminal - 64, CAPACITY)
    if not 0 <= parent < 8 or rank >= len(gates[parent]):
        raise ValueError("outer contact refers to an unknown retained gate")
    return parent


def verify_shadow(shadow, prior, rep, side):
    child = side // 4
    gates = shadow["gates"]
    if len(gates) != 8:
        raise ValueError("wrong number of retained-gate parent lists")
    for parent, selected in enumerate(gates):
        original = prior["parents"][parent]
        seeds = sum(original["masses"])
        if (len(selected) > CAPACITY or sum(mass for mass, _ in selected) + seeds > (2 * child)**3
                or any(a[0] < b[0] for a, b in zip(selected, selected[1:]))):
            raise ValueError("retained gates violate cap, mass bound, or rank order")
        background = original["independent"][rep]
        profiles = {tuple(contact): (frequency, total) for contact, frequency, total in background["multi"]}
        for terminal, n, frequency, total in background["pendant"]:
            contact = tuple(n if i == terminal else 0 for i in range(8))
            profiles[contact] = frequency, total

        gate_counts, gate_masses = Counter(), Counter()
        unconnected_mass = 0
        for mass, contact in selected:
            if (mass <= 0 or len(contact) != 8 or any(not 0 <= n <= 3 * child**2 for n in contact)):
                raise ValueError("invalid retained gate mass or incidence profile")
            if any(contact):
                profile = tuple(contact)
                gate_counts[profile] += 1
                gate_masses[profile] += mass
            else:
                unconnected_mass += mass
        for profile, count in gate_counts.items():
            total_count, total_mass = profiles.get(profile, (0, 0))
            kept_mass = gate_masses[profile]
            if count > total_count or total_mass - kept_mass < total_count - count:
                raise ValueError("positive-degree gates do not belong to the original inner background")
            if count == total_count and kept_mass != total_mass:
                raise ValueError("complete profile's gate masses differ from original inner background")
        if unconnected_mass + seeds + sum(mass for _, mass in profiles.values()) > (2 * child)**3:
            raise ValueError("degree-zero gates overlap original stage-one masses")

    seen = set()
    area_by_face = Counter()
    seed_only = []
    for a, b, count in shadow["outer"]:
        first_parent, second_parent = terminal_parent(a, gates), terminal_parent(b, gates)
        if (a >= b or first_parent ^ second_parent not in (1, 2, 4)
                or not 1 <= count <= (2 * child)**2 or (a, b) in seen):
            raise ValueError("invalid retained outer contact pair")
        seen.add((a, b))
        area_by_face[tuple(sorted((first_parent, second_parent)))] += count
        if b < 64:
            seed_only.append([a, b, count])
    if max(area_by_face.values(), default=0) > (2 * child)**2:
        raise ValueError("retained outer contacts exceed the physical face area")
    if sorted(seed_only) != sorted(prior["outer"]):
        raise ValueError("cap-zero outer contacts differ from the original seed-only contacts")


def verify(records, replay, audit, side, replica, kept):
    TWO["verify"](replay, audit, side, replica, kept)
    archive = TWO["DATA"] / f"free-{side}-{replica}.jsonl.gz"
    with records.open() as collected, replay.open() as generated, gzip.open(archive, "rt") as archived:
        count = 0
        rows = zip(collected, generated, islice(archived, kept), strict=True)
        for count, (line, regenerated, prior) in enumerate(rows, 1):
            where = f"L={side} chain={replica} sample={count - 1}"
            if regenerated != prior:
                raise ValueError(f"original two-layer geometry changed at {where}")
            record = json.loads(line)
            if (record["side"], record["chain"], record["sample"]) != (side, replica, count - 1):
                raise ValueError(f"retained gate replay identity mismatch at {where}")
            if len(record["shadows"]) != 2:
                raise ValueError(f"wrong number of shadow repetitions at {where}")
            old = json.loads(prior)
            for rep, shadow in enumerate(record["shadows"]):
                try:
                    verify_shadow(shadow, old, rep, side)
                except ValueError as error:
                    raise ValueError(f"{error} at {where} shadow={rep}") from error
        if count != kept:
            raise ValueError(f"incomplete retained gate replay at L={side} chain={replica}")


def collect(binary, side, replica, kept):
    metadata = REPLAY["sample_metadata"](side, replica)
    seed = REPLAY["seed"](f"native-two-layer-passive-shadow/1/{side}/{replica}")
    name = f"free-{side}-{replica}.jsonl.gz"
    with TemporaryDirectory(prefix=f"port-reserve-{side}-{replica}-") as temporary:
        directory = Path(temporary)
        records, replay, audit = directory / "records.jsonl", directory / "two-port.jsonl", directory / "audit.csv"
        subprocess.run([binary, str(side), str(replica), str(metadata["seed"]), str(seed), str(metadata["burn"]),
                        str(kept), replay, audit, records], check=True)
        verify(records, replay, audit, side, replica, kept)
        zipped = directory / name
        with records.open("rb") as source, zipped.open("wb") as output:
            with gzip.GzipFile(filename="", fileobj=output, mode="wb", mtime=0) as compressed:
                shutil.copyfileobj(source, compressed)
        shutil.move(zipped, DATA / name)
    print(f"L={side} chain={replica}: verified {kept} retained-gate records against the original two-layer replay",
          flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", nargs="+", type=int, choices=(64, 128), default=(64, 128))
    parser.add_argument("--chain", nargs="+", type=int, choices=range(4), default=range(4))
    parser.add_argument("--kept", type=int, choices=range(1, 33), default=32)
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    DATA.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="port-reserve-record-build-") as temporary:
        binary = TWO["build"](Path(temporary), reserve=True)
        with ThreadPoolExecutor(max_workers=args.jobs) as executor:
            jobs = [executor.submit(collect, binary, side, replica, args.kept)
                    for side in args.size for replica in args.chain]
            for job in jobs:
                job.result()


if __name__ == "__main__":
    main()
