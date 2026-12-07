"""Collect paired two-layer native seed geometry from four archived free chains."""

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
MIXED = runpy.run_path(str(HERE / "star-port-mixed.py"))
ROOT_PROBE = MIXED["PROBE"]
REPLAY = MIXED["REPLAY"]
DATA = HERE / "data" / "two-port"


def build(directory, reserve=False):
    source = REPLAY["SOURCE"].read_text()

    def replace(marker, replacement):
        nonlocal source
        if source.count(marker) != 1:
            raise ValueError(f"unexpected instrumentation site {marker!r}")
        source = source.replace(marker, replacement, 1)

    replace(
        "    void join(int a, int b) {",
        """    int root_read_only(int i) const {
        while (tree_[i] >= 0) i = tree_[i];
        return i;
    }

    void join(int a, int b) {""",
    )
    replace("struct Matching {", '#include "two-port-record.inc"\n\nstruct Matching {')
    replace(
        "    using WindowObserver =",
        """    void observe_two_port(TwoPortProbe& probe) {
        two_port_ = &probe;
        sweep();
        two_port_ = nullptr;
    }

    using WindowObserver =""",
    )
    replace(
        """            } else {
                for (const auto& [a, b] : edges)
                    if (open(a, b)) native_.join(a, b);
            }""",
        """            } else if (two_port_) {
                const bool inner = jlevel + 2 == layers_.size();
                if (inner) two_port_->before_parent(native_, edges);
                if (level) two_port_->before_root(edges);
                for (const auto& [a, b] : edges) {
                    if (!open(a, b)) continue;
                    ++native_open[level];
                    native_.join(a, b);
                }
                if (inner) two_port_->after_parent(native_);
            } else {
                for (const auto& [a, b] : edges)
                    if (open(a, b)) native_.join(a, b);
            }""",
    )
    replace("        if(windows)windows(native_,edited_[1]);",
            "        if (two_port_) two_port_->finish(native_, native_open);\n"
            "        if(windows)windows(native_,edited_[1]);")
    replace("    Forest native_;", "    Forest native_;\n    TwoPortProbe* two_port_ = nullptr;")
    (directory / "instrumented-two-port.hpp").write_text(source)
    stem = "port-reserve-record" if reserve else "two-port-record"
    binary = directory / stem
    subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
                    "-I", HERE, HERE / f"{stem}.cpp", "-o", binary], check=True)
    return binary


def octants(site, side):
    x, remainder = divmod(site, side**2)
    y, z = divmod(remainder, side)
    outer = 4 * bool(x & (side // 2)) + 2 * bool(y & (side // 2)) + bool(z & (side // 2))
    inner = 4 * bool(x & (side // 4)) + 2 * bool(y & (side // 4)) + bool(z & (side // 4))
    return outer, inner


def verify_row(record, root, prior, side, replica, sample):
    where = f"L={side} chain={replica} sample={sample}"
    if any((row["side"], row["chain"], row["sample"]) != (side, replica, sample) for row in (record, root)):
        raise ValueError(f"two-layer replay identity mismatch at {where}")
    native = record["native"]
    if (native["parent_maxima"] != root["masses"] or native["root_largest"] != int(prior["native_a1"])
            or native["root_open"] != int(prior["native_root_open"])):
        raise ValueError(f"two-layer physical maxima or root count mismatch at {where}")
    child = side // 4
    parents = record["parents"]
    if len(parents) != 8:
        raise ValueError(f"wrong number of inner parents at {where}")
    for parent, (geometry, native_max) in enumerate(zip(parents, native["parent_maxima"], strict=True)):
        masses, sites, direct = (geometry[key] for key in ("masses", "active_sites", "direct"))
        if (len(masses) != 8 or any(not 1 <= mass <= child**3 for mass in masses)
                or not max(masses) <= native_max <= (2 * child)**3
                or len(sites) != 8 or any(not 0 <= site < side**3 or octants(site, side) != (parent, slot)
                                        for slot, site in enumerate(sites))
                or len(direct) != 12 or any(not 0 <= n <= child**2 for n in direct)):
            raise ValueError(f"invalid inner seeds or direct faces at {where}, {parent=}")
        direct_by_seed = [0] * 8
        for (i, j), n in zip(ROOT_PROBE["PAIRS"], direct, strict=True):
            direct_by_seed[i] += n
            direct_by_seed[j] += n
        if len(geometry["independent"]) != 2:
            raise ValueError(f"wrong number of inner backgrounds at {where}, {parent=}")
        seen = None
        for background in geometry["independent"]:
            counts, _, mass = MIXED["profile_totals"](background["multi"], background["pendant"], child**2)
            if (mass + sum(masses) > (2 * child)**3
                    or any(a + b > 3 * child**2 for a, b in zip(counts, direct_by_seed, strict=True))
                    or (seen is not None and counts != seen)):
                raise ValueError(f"inner shadow changed incident contacts or duplicated mass at {where}, {parent=}")
            seen = counts

    faces = set()
    for a, b, count in record["outer"]:
        first_parent, first_slot = divmod(a, 8)
        second_parent, second_slot = divmod(b, 8)
        axis = first_parent ^ second_parent
        if (not 0 <= a < b < 64 or axis not in (1, 2, 4) or first_slot ^ second_slot != axis
                or not first_slot & axis or not 1 <= count <= child**2 or (a, b) in faces):
            raise ValueError(f"invalid original-seed outer contact at {where}")
        faces.add((a, b))


def verify(records, audit, side, replica, kept):
    archive = REPLAY["OLD_DATA"] / f"free-{side}-{replica}.csv"
    root = ROOT_PROBE["DATA"] / f"free-{side}-{replica}.jsonl.gz"
    with (records.open() as result, audit.open(newline="") as native,
          archive.open(newline="") as source, gzip.open(root, "rt") as reference):
        rows = zip(result, csv.reader(native), islice(csv.DictReader(source), kept), islice(reference, kept), strict=True)
        count = 0
        for count, (line, measured, prior, root_line) in enumerate(rows, 1):
            if measured != [prior[key] for key in ROOT_PROBE["AUDIT"]]:
                raise ValueError(f"native archive mismatch at L={side} chain={replica} sample={count - 1}")
            verify_row(json.loads(line), json.loads(root_line), prior, side, replica, count - 1)
        if count != kept:
            raise ValueError(f"incomplete two-layer native replay at L={side} chain={replica}")


def collect(binary, side, replica, kept):
    metadata = REPLAY["sample_metadata"](side, replica)
    seed = REPLAY["seed"](f"native-two-layer-passive-shadow/1/{side}/{replica}")
    name = f"free-{side}-{replica}.jsonl.gz"
    with TemporaryDirectory(prefix=f"two-port-{side}-{replica}-") as temporary:
        directory = Path(temporary)
        records, audit, zipped = directory / "records.jsonl", directory / "audit.csv", directory / name
        subprocess.run([binary, str(side), str(replica), str(metadata["seed"]), str(seed), str(metadata["burn"]),
                        str(kept), records, audit], check=True)
        verify(records, audit, side, replica, kept)
        with records.open("rb") as source, zipped.open("wb") as output:
            with gzip.GzipFile(filename="", fileobj=output, mode="wb", mtime=0) as compressed:
                shutil.copyfileobj(source, compressed)
        shutil.move(zipped, DATA / name)
    print(f"L={side} chain={replica}: verified {kept} paired native and two-layer rows", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", nargs="+", type=int, choices=(64, 128), default=(64, 128))
    parser.add_argument("--chain", nargs="+", type=int, choices=range(4), default=range(4))
    parser.add_argument("--kept", type=int, choices=range(1, 33), default=32)
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    DATA.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="two-port-record-build-") as temporary:
        binary = build(Path(temporary))
        with ThreadPoolExecutor(max_workers=args.jobs) as executor:
            jobs = [executor.submit(collect, binary, side, replica, args.kept)
                    for side in args.size for replica in args.chain]
            for job in jobs:
                job.result()


if __name__ == "__main__":
    main()
