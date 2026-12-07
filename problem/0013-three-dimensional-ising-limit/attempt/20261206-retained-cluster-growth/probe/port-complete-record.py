"""Capture and audit the complete outgoing graph on archived two-layer sweeps."""

import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import gzip
import hashlib
from itertools import islice
import json
from pathlib import Path
import runpy
import shutil
import subprocess
from tempfile import TemporaryDirectory, mkdtemp
from time import monotonic


HERE = Path(__file__).resolve().parent
RESERVE = runpy.run_path(str(HERE / "port-reserve-record.py"))
TWO = RESERVE["TWO"]
REPLAY = RESERVE["REPLAY"]
DATA = HERE / "data" / "port-complete"
MANIFEST = HERE / "port-complete-record-manifest.json"
HOLDOUT_MANIFEST = HERE / "port-complete-record-holdout-manifest.json"
SIZE_LIMIT = 50_000_000
RESERVE_CAP = RESERVE["CAPACITY"]


def replace_once(source, marker, replacement):
    if source.count(marker) != 1:
        raise ValueError(f"unexpected complete replay instrumentation site {marker!r}")
    return source.replace(marker, replacement, 1)


def build(directory, holdout=False):
    # Share the original two-layer chain, shadow draws, and boundary scanner.
    TWO["build"](directory, reserve=True)
    header = directory / "instrumented-two-port.hpp"
    header.write_text(replace_once(header.read_text(), '#include "two-port-record.inc"',
                                   '#include "port-complete-record-two-port.inc"'))
    probe = (HERE / "two-port-record.inc").read_text()
    probe = replace_once(
        probe, '#include "port-reserve-record.inc"', '#include "port-complete-record-observer.inc"',
    )
    observer = (HERE / "port-reserve-record.inc").read_text()
    observer = replace_once(observer, "    static constexpr int capacity = 32;\n", "")
    observer = replace_once(
        observer, """        const auto kept = std::min<std::size_t>(capacity, candidates.size());
        std::partial_sort(candidates.begin(), candidates.begin() + kept, candidates.end(), order);""",
        """        const auto kept = candidates.size();
        std::sort(candidates.begin(), candidates.end(), order);
        int offset = 64;
        for (int earlier = 0; earlier < parent; ++earlier)
            offset += gates_[rep][earlier].size();""",
    )
    observer = replace_once(observer, "64 + capacity * parent + rank", "offset + static_cast<int>(rank)")
    observer = replace_once(observer, "std::vector<std::int16_t>", "std::vector<int>")
    observer = replace_once(
        observer, "                if (first >= 0 && second >= 0) ++contacts[{std::min(first, second), std::max(first, second)}];",
        """                if (first < 0 || second < 0)
                    throw std::runtime_error("the complete outgoing graph lost a physical seam endpoint");
                ++contacts[{std::min(first, second), std::max(first, second)}];""",
    )
    source = HERE / "port-reserve-record.cpp"
    if holdout:
        probe = probe.replace("PortReserveProbe", "PortDualProbe")
        observer = '#include "port-reserve-record.inc"\n\n' + observer.replace("PortReserveProbe", "PortCompleteProbe")
        observer += """
class PortDualProbe {
public:
    PortDualProbe(int side, std::ostream& out, std::ostream& cap)
        : complete_(side, out), capped_(side, cap) {}

    template<class Locate>
    void begin_parent(int parent, Locate passive_at) {
        capped_.begin_parent(parent, passive_at);
        complete_.begin_parent(parent, passive_at);
    }

    void start_site_scan(std::size_t passives) {
        capped_.start_site_scan(passives);
        complete_.start_site_scan(passives);
    }

    void observe_site(int passive, int site) {
        capped_.observe_site(passive, site);
        complete_.observe_site(passive, site);
    }

    void capture(int parent, int rep, const std::vector<StarPortPassive>& passives, const Forest& background) {
        capped_.capture(parent, rep, passives, background);
        complete_.capture(parent, rep, passives, background);
    }

    void outer(const std::vector<Bond>& seam, const std::vector<std::int8_t>& terminals) {
        capped_.outer(seam, terminals);
        complete_.outer(seam, terminals);
    }

    void write(int side, int chain, int sample) {
        capped_.write(side, chain, sample);
        complete_.write(side, chain, sample);
    }

private:
    PortCompleteProbe complete_;
    PortReserveProbe capped_;
};
"""
        source = holdout_source(directory, source)
    (directory / "port-complete-record-two-port.inc").write_text(probe)
    (directory / "port-complete-record-observer.inc").write_text(observer)
    binary = directory / "port-complete-record"
    subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", directory,
                    "-I", HERE, source, "-o", binary], check=True)
    return binary


def holdout_source(directory, source):
    body = source.read_text()
    body = replace_once(body, "argc != 10", "argc != 11")
    body = replace_once(body, "two-port audit port-reserve", "two-port audit port-complete cap32")
    body = replace_once(body, "(side != 64 && side != 128)", "(side != 256)")
    body = replace_once(
        body, "reserve_output(argv[9]);",
        "reserve_output(argv[9]), cap_output(argv[10]);",
    )
    body = replace_once(
        body, "        PortReserveProbe reserve(side, reserve_output);",
        """        cap_output.exceptions(std::ios::failbit | std::ios::badbit);
        PortDualProbe reserve(side, reserve_output, cap_output);""",
    )
    body = replace_once(
        body, "        for (int i = 0; i < burn; ++i) chain.sweep();",
        """        for (int i = 1; i <= burn; ++i) {
            chain.sweep();
            if (i % 96 == 0 || i == burn)
                std::cerr << "L=256 chain=" + std::to_string(replica) + " burn " + std::to_string(i) + "\\n";
        }""",
    )
    body = replace_once(
        body, "        for (int i = 0; i < kept; ++i) chain.observe_two_port(observer);",
        """        for (int i = 1; i <= kept; ++i) {
            chain.observe_two_port(observer);
            if (i % 8 == 0 || i == kept)
                std::cerr << "L=256 chain=" + std::to_string(replica) + " sample " + std::to_string(i) + "\\n";
        }""",
    )
    target = directory / "port-complete-record-holdout.cpp"
    target.write_text(body)
    return target


def verify_profiles(selected, original, rep, side):
    b = side // 4
    parent_volume = (side // 2)**3
    mass_of_seeds = sum(original["masses"])
    if (sum(mass for mass, _ in selected) + mass_of_seeds > parent_volume
            or any(a[0] < c[0] for a, c in zip(selected, selected[1:]))):
        raise ValueError("complete gates violate the parent mass bound or rank order")
    background = original["independent"][rep]
    profiles = {tuple(contact): (frequency, total) for contact, frequency, total in background["multi"]}
    for terminal, n, frequency, total in background["pendant"]:
        contact = tuple(n if i == terminal else 0 for i in range(8))
        profiles[contact] = frequency, total
    gate_counts, gate_masses = Counter(), Counter()
    unconnected_mass = 0
    for mass, contact in selected:
        if mass <= 0 or len(contact) != 8 or any(not 0 <= n <= 3 * b**2 for n in contact):
            raise ValueError("invalid complete gate mass or incidence profile")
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
            raise ValueError("complete profile's gate mass differs from the original inner background")
    if unconnected_mass + mass_of_seeds + sum(mass for _, mass in profiles.values()) > parent_volume:
        raise ValueError("degree-zero complete gates overlap original stage-one masses")


def verify_shadow(shadow, cap, inner, rep, side):
    gates = shadow["gates"]
    if len(gates) != 8 or [selected[:RESERVE_CAP] for selected in gates] != cap["gates"]:
        raise ValueError("complete gate ranks do not reproduce the original cap")
    parents = [i // 8 for i in range(64)]
    projected_ids = list(range(64))
    for parent, selected in enumerate(gates):
        verify_profiles(selected, inner["parents"][parent], rep, side)
        parents.extend([parent] * len(selected))
        projected_ids.extend(64 + RESERVE_CAP * parent + rank if rank < RESERVE_CAP else -1
                             for rank in range(len(selected)))

    per_face = Counter()
    seen = bytearray(len(parents))
    previous = (-1, -1)
    projected = []
    for u, v, count in shadow["outer"]:
        if not 0 <= u < v < len(parents) or (u, v) <= previous or count < 1:
            raise ValueError("complete outer edges are invalid, unordered, or repeated")
        previous = (u, v)
        a, b = sorted((parents[u], parents[v]))
        if a ^ b not in (1, 2, 4):
            raise ValueError("complete outer edge crosses a nonadjacent parent face")
        per_face[a, b] += count
        seen[u] = seen[v] = 1
        first, second = projected_ids[u], projected_ids[v]
        if first >= 0 and second >= 0:
            projected.append([min(first, second), max(first, second), count])
    if not all(seen[64:]) or len(per_face) != 12 or set(per_face.values()) != {(side // 2)**2}:
        raise ValueError("complete graph lost an outward gate or physical seam site")
    if sorted(projected) != cap["outer"]:
        raise ValueError("cap projection does not reproduce the original outer edge list")


def verify(records, replay, audit, side, replica, kept, cap_raw=None):
    TWO["verify"](replay, audit, side, replica, kept)
    name = f"free-{side}-{replica}.jsonl.gz"
    original = replay if cap_raw else TWO["DATA"] / name
    capped = cap_raw if cap_raw else RESERVE["DATA"] / name
    with (records.open() as collected, replay.open() as generated,
          open_records(original) as inner_reference, open_records(capped) as cap_reference):
        count = 0
        for count, (line, replay_line, inner_line, cap_line) in enumerate(
            zip(collected, generated, islice(inner_reference, kept), islice(cap_reference, kept), strict=True), 1,
        ):
            where = f"L={side} chain={replica} sample={count - 1}"
            if replay_line != inner_line:
                raise ValueError(f"complete replay changed original inner-shadow geometry at {where}")
            complete, inner, cap = map(json.loads, (line, inner_line, cap_line))
            if any((row["side"], row["chain"], row["sample"]) != (side, replica, count - 1)
                   for row in (complete, cap)):
                raise ValueError(f"complete replay identity mismatch at {where}")
            if len(complete["shadows"]) != 2:
                raise ValueError(f"wrong number of shadow repetitions at {where}")
            for rep, (shadow, capped_shadow) in enumerate(zip(complete["shadows"], cap["shadows"], strict=True)):
                try:
                    if cap_raw:
                        RESERVE["verify_shadow"](capped_shadow, inner, rep, side)
                    verify_shadow(shadow, capped_shadow, inner, rep, side)
                except ValueError as error:
                    raise ValueError(f"{error} at {where} shadow={rep}") from error
        if count != kept:
            raise ValueError(f"incomplete outgoing-graph replay at L={side} chain={replica}")


def open_records(path):
    return gzip.open(path, "rt") if path.suffix == ".gz" else path.open()


def compress(records, zipped):
    with records.open("rb") as source, zipped.open("wb") as output:
        with gzip.GzipFile(filename="", fileobj=output, mode="wb", mtime=0) as compressed:
            shutil.copyfileobj(source, compressed)


def file_record(path):
    with path.open("rb") as source:
        checksum = hashlib.file_digest(source, "sha256").hexdigest()
    return {"file": path.name, "gzip_bytes": path.stat().st_size, "sha256": checksum}


def publish_auxiliary(records, raw, name, destination):
    path = raw / name
    compress(records, path)
    destination.mkdir(parents=True, exist_ok=True)
    return file_record(Path(shutil.move(path, destination / name)))


def collect(binary, directory, side, replica, kept, holdout=False):
    start = monotonic()
    metadata = REPLAY["sample_metadata"](side, replica)
    seed = REPLAY["seed"](f"native-two-layer-passive-shadow/1/{side}/{replica}")
    name = f"free-{side}-{replica}.jsonl.gz"
    zipped = directory / name
    with TemporaryDirectory(prefix=f"port-complete-{side}-{replica}-") as temporary:
        raw = Path(temporary)
        records, replay, audit = raw / "records.jsonl", raw / "two-port.jsonl", raw / "audit.csv"
        cap = raw / "cap32.jsonl" if holdout else None
        extra = [cap] if cap else []
        subprocess.run([binary, str(side), str(replica), str(metadata["seed"]), str(seed), str(metadata["burn"]),
                        str(kept), replay, audit, records, *extra], check=True)
        verify(records, replay, audit, side, replica, kept, cap)
        staging = directory / f"{name}.partial"
        compress(records, staging)
        auxiliary = {}
        if cap:
            auxiliary["two_port"] = publish_auxiliary(replay, raw, name, TWO["DATA"])
            auxiliary["cap32"] = publish_auxiliary(cap, raw, name, RESERVE["DATA"])
        staging.rename(zipped)
    result = {"side": side, "chain": replica, "samples": kept, **file_record(zipped), **auxiliary}
    print(f"L={side} chain={replica}: verified {kept} rows, {result['gzip_bytes']:,} gzip bytes, "
          f"{monotonic() - start:.1f} s", flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", nargs="+", type=int, choices=(64, 128, 256), default=(64, 128))
    parser.add_argument("--chain", nargs="+", type=int, choices=range(4), default=range(4))
    parser.add_argument("--kept", type=int, choices=range(1, 33), default=32)
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    holdout = 256 in args.size
    if holdout and list(args.size) != [256]:
        parser.error("replay the held-out side by itself")
    stage = Path(mkdtemp(prefix="port-complete-verified-"))
    print(f"Verified chain files will first appear in {stage}", flush=True)
    with TemporaryDirectory(prefix="port-complete-record-build-") as temporary:
        binary = build(Path(temporary), holdout)
        with ThreadPoolExecutor(max_workers=args.jobs) as executor:
            jobs = [executor.submit(collect, binary, stage, side, replica, args.kept, holdout)
                    for side in args.size for replica in args.chain]
            files = [job.result() for job in jobs]
    total = sum(file["gzip_bytes"] for file in files)
    destination = stage
    if total < SIZE_LIMIT:
        DATA.mkdir(parents=True, exist_ok=True)
        for file in files:
            shutil.move(stage / file["file"], DATA / file["file"])
        stage.rmdir()
        destination = DATA.relative_to(HERE)
    manifest = HOLDOUT_MANIFEST if holdout else MANIFEST
    report = {"directory": str(destination), "gzip_bytes": total, "chains": files}
    if holdout:
        report["two_port_directory"] = str(TWO["DATA"].relative_to(HERE))
        report["cap32_directory"] = str(RESERVE["DATA"].relative_to(HERE))
    manifest.write_text(json.dumps(report, indent=2) + "\n")
    print(f"Published {total:,} gzip bytes in {destination}", flush=True)


if __name__ == "__main__":
    main()
