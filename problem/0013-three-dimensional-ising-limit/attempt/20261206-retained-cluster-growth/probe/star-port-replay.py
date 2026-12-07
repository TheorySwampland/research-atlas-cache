"""Capture the physical native root seam on exact archived free-cube prefixes."""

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
REPLAY = runpy.run_path(str(HERE / "layer-probe.py"))
DATA = HERE / "data" / "star-port"
PAIRS = tuple((i, j) for i in range(8) for j in range(i + 1, 8) if i ^ j in (1, 2, 4))
AUDIT = ("native_lower_open", "native_root_open", "native_second", *(f"native_a{i}" for i in range(1, 257)))


def build(directory, mixed=False):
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
    replace("struct Matching {", '#include "star-port-observer.inc"\n\nstruct Matching {')
    replace(
        "    using WindowObserver =",
        """    void observe_star_port(StarPortProbe& probe) {
        star_port_ = &probe;
        sweep();
        star_port_ = nullptr;
    }

    using WindowObserver =""",
    )
    replace(
        """            } else {
                for (const auto& [a, b] : edges)
                    if (open(a, b)) native_.join(a, b);
            }""",
        """            } else if (star_port_) {
                if (level) star_port_->capture(native_, edges);
                for (std::size_t index = 0; index < edges.size(); ++index) {
                    const auto [a, b] = edges[index];
                    if (!open(a, b)) continue;
                    ++native_open[level];
                    if (level) star_port_->observe_open(index);
                    native_.join(a, b);
                }
            } else {
                for (const auto& [a, b] : edges)
                    if (open(a, b)) native_.join(a, b);
            }""",
    )
    replace("        if(windows)windows(native_,edited_[1]);",
            "        if (star_port_) star_port_->finish(native_, native_open);\n"
            "        if(windows)windows(native_,edited_[1]);")
    replace("    Forest native_;", "    Forest native_;\n    StarPortProbe* star_port_ = nullptr;")
    header = directory / "instrumented-star-port.hpp"
    header.write_text(source)
    binary = directory / "star-port-replay"
    flags = ["-DFK_STAR_PORT_MIXED"] if mixed else []
    subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", *flags, "-I", directory,
                    "-I", HERE, HERE / "star-port-replay.cpp", "-o", binary], check=True)
    return binary


def site_octant(site, side):
    x, remainder = divmod(site, side**2)
    y, z = divmod(remainder, side)
    return 4 * (x >= side // 2) + 2 * (y >= side // 2) + (z >= side // 2)


def direct_mass(masses, opened):
    blocks = [i for i in range(8)]
    for (a, b), count in zip(PAIRS, opened, strict=True):
        if count:
            first, second = blocks[a], blocks[b]
            blocks = [first if label == second else label for label in blocks]
    return max(sum(mass for mass, label in zip(masses, blocks, strict=True) if label == block)
               for block in set(blocks))


def verify_row(record, side, replica, sample, old):
    where = f"L={side} chain={replica} sample={sample}"
    demand = (side // 2)**2
    volume = side**3
    if (record["side"], record["chain"], record["sample"]) != (side, replica, sample):
        raise ValueError(f"unexpected replay identity at {where}")
    masses, sites = record["masses"], record["active_sites"]
    if len(masses) != 8 or any(not 1 <= mass <= volume // 8 for mass in masses):
        raise ValueError(f"invalid native octant masses at {where}")
    if len(sites) != 8 or any(not 0 <= site < volume or site_octant(site, side) != i
                             for i, site in enumerate(sites)):
        raise ValueError(f"invalid native active sites at {where}")
    direct, opened = record["direct"], record["direct_open"]
    if len(direct) != len(PAIRS) or any(not 0 <= a <= b <= demand
                                      for a, b in zip(opened, direct, strict=True)):
        raise ValueError(f"invalid direct seam counts at {where}")
    contacts = sum(direct)
    terminal_contacts = [0] * 8
    passive_mass = 0
    seen_profiles = set()
    for octant, counts, frequency, mass in record["passive"]:
        profile = octant, tuple(counts)
        if (not 0 <= octant < 8 or len(counts) != 8 or profile in seen_profiles
                or not 2 <= sum(n > 0 for n in counts) <= 3
                or any(n < 0 or n > demand or (n and i ^ octant not in (1, 2, 4))
                       for i, n in enumerate(counts))
                or not 1 <= frequency <= mass):
            raise ValueError(f"invalid multi-terminal profile at {where}")
        seen_profiles.add(profile)
        contacts += frequency * sum(counts)
        for i, n in enumerate(counts):
            terminal_contacts[i] += frequency * n
        passive_mass += mass
    seen_pendants = set()
    for terminal, count, frequency, mass in record["pendant"]:
        if (not 0 <= terminal < 8 or not 1 <= count <= demand
                or not 1 <= frequency <= mass or (terminal, count) in seen_pendants):
            raise ValueError(f"invalid pendant profile at {where}")
        seen_pendants.add((terminal, count))
        contacts += frequency * count
        terminal_contacts[terminal] += frequency * count
        passive_mass += mass
    if contacts > 12 * demand or sum(masses) + passive_mass > volume:
        raise ValueError(f"contact or passive mass duplicated at {where}")

    background = record["background"]
    background_contacts = [0] * 8
    background_mass = 0
    seen_profiles.clear()
    for counts, frequency, mass in background["multi"]:
        profile = tuple(counts)
        if (len(counts) != 8 or profile in seen_profiles or sum(n > 0 for n in counts) < 2
                or any(not 0 <= n <= 3 * demand for n in counts) or not 1 <= frequency <= mass):
            raise ValueError(f"invalid multi-terminal background profile at {where}")
        seen_profiles.add(profile)
        for i, n in enumerate(counts):
            background_contacts[i] += frequency * n
        background_mass += mass
    seen_pendants.clear()
    for terminal, count, frequency, mass in background["pendant"]:
        if (not 0 <= terminal < 8 or not 1 <= count <= 3 * demand
                or not 1 <= frequency <= mass or (terminal, count) in seen_pendants):
            raise ValueError(f"invalid background pendant profile at {where}")
        seen_pendants.add((terminal, count))
        background_contacts[terminal] += frequency * count
        background_mass += mass
    if background_contacts != terminal_contacts or not passive_mass <= background_mass <= volume - sum(masses):
        raise ValueError(f"contraction changed raw incident contacts or duplicated mass at {where}")

    open_direct = record["native_open_direct"]
    open_star = record["native_open_star"]
    open_all = record["native_open_all"]
    open_star_mass = record["native_open_star_mass"]
    open_background_mass = record["native_open_background_mass"]
    final = record["native_final_largest"]
    if (sum(opened) > record["native_open_root"] or record["native_open_root"] != int(old["native_root_open"])
            or final != int(old["native_a1"]) or open_direct != direct_mass(masses, opened)
            or not max(masses) <= open_direct <= open_star <= open_all <= min(sum(masses), final)
            or not open_star <= open_star_mass <= min(final, sum(masses) + passive_mass)
            or not max(open_all, open_star_mass) <= open_background_mass <= final):
        raise ValueError(f"invalid physical-bond controls at {where}")


def verify(stats, audit, side, replica, kept):
    archive = REPLAY["OLD_DATA"] / f"free-{side}-{replica}.csv"
    with stats.open() as records, audit.open(newline="") as native, archive.open(newline="") as source:
        prefix = islice(csv.DictReader(source), kept)
        rows = zip(records, csv.reader(native), prefix, strict=True)
        count = 0
        for count, (record, measured, prior) in enumerate(rows, 1):
            if measured != [prior[key] for key in AUDIT]:
                raise ValueError(f"native archive mismatch at L={side} chain={replica} sample={count - 1}")
            verify_row(json.loads(record), side, replica, count - 1, prior)
        if count != kept:
            raise ValueError(f"incomplete native replay at L={side} chain={replica}")


def collect(binary, side, replica, kept):
    metadata = REPLAY["sample_metadata"](side, replica)
    stem = f"free-{side}-{replica}"
    name = f"{stem}.jsonl.gz"
    with TemporaryDirectory(prefix=f"star-port-{stem}-") as temporary:
        directory = Path(temporary)
        stats, audit, zipped = directory / "records.jsonl", directory / "audit.csv", directory / name
        subprocess.run([binary, str(side), str(replica), str(metadata["seed"]), str(metadata["burn"]),
                        str(kept), stats, audit], check=True)
        verify(stats, audit, side, replica, kept)
        with stats.open("rb") as source, zipped.open("wb") as output:
            with gzip.GzipFile(filename="", fileobj=output, mode="wb", mtime=0) as compressed:
                shutil.copyfileobj(source, compressed)
        shutil.move(zipped, DATA / name)
    print(f"L={side} chain={replica}: verified and wrote {kept} native root seam records", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", nargs="+", type=int, choices=REPLAY["ALL_SIZES"], default=[32, 64, 128])
    parser.add_argument("--chain", nargs="+", type=int, choices=range(4), default=range(4))
    parser.add_argument("--kept", type=int, default=32)
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    if not 1 <= args.kept <= min(REPLAY["ALL_SIZES"][side][1] for side in args.size):
        parser.error("--kept must fit every requested archived prefix")
    DATA.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="star-port-build-") as temporary:
        binary = build(Path(temporary))
        with ThreadPoolExecutor(max_workers=args.jobs) as executor:
            jobs = [executor.submit(collect, binary, side, replica, args.kept)
                    for side in args.size for replica in args.chain]
            for job in jobs:
                job.result()


if __name__ == "__main__":
    main()
