"""Replay original periodic currents and measure distinct projected height differences."""

import argparse
from collections import deque
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import gzip
import json
from math import fsum, isclose, sqrt
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "current-geometry" / "periodic"
DEFAULT_OUTPUT = HERE.parent / "output" / "current-height-gap.json"
RESIDUE_OUTPUT = HERE.parent / "output" / "current-height-gap-residues.json"
AXES = ("x", "y", "z")
METRICS = ("size_fraction", "nonempty", "contains_zero")
KINDS = ("path", "reverse_path", "source_component")


def periodic_edges(side):
    edges = []
    for x in range(side):
        for y in range(side):
            for z in range(side):
                site = (x * side + y) * side + z
                edges.extend((
                    (site, (((x + 1) % side) * side + y) * side + z),
                    (site, (x * side + (y + 1) % side) * side + z),
                    (site, (x * side + y) * side + (z + 1) % side),
                ))
    return edges


def breadth_first(incident, start, target=None):
    previous = {start: None}
    queue = deque((start,))
    while queue and target not in previous:
        vertex = queue.popleft()
        # The native sampler prepends arcs in the serialized odd-edge order.
        for neighbor in reversed(incident.get(vertex, ())):
            if neighbor not in previous:
                previous[neighbor] = vertex
                queue.append(neighbor)
    if target is None:
        return previous
    route = [target]
    while route[-1] != start:
        route.append(previous[route[-1]])
    return route[::-1]


def read_pair(row, geometry, validate=True, reverse=True):
    edges = geometry["edges"]
    paths = row["paths"]
    reverse_paths = []
    components = []
    for index, active in enumerate(row["parity_edges"]):
        incident = {}
        for edge in active:
            a, b = edges[edge]
            incident.setdefault(a, []).append(b)
            incident.setdefault(b, []).append(a)
        first, second = row["endpoints"][2 * index:2 * index + 2]
        if validate and paths[index] != breadth_first(incident, first, second):
            raise RuntimeError("saved path differs from original BFS tie order")
        if reverse:
            reverse_paths.append(breadth_first(incident, second, first)[::-1])
        components.append(breadth_first(incident, first))
        if not set(paths[index]).issubset(components[index]):
            raise RuntimeError("saved path left the source odd component")
    return paths, reverse_paths, components


def height_differences(first, second, geometry, axis):
    side = geometry["side"]
    project = geometry["project"][axis]
    columns = {}
    for site in first:
        transverse, height = project[site]
        columns.setdefault(transverse, []).append(height)
    result = 0
    full = (1 << side) - 1
    for site in second:
        transverse, height = project[site]
        for other in columns.get(transverse, ()):
            result |= 1 << ((other - height) % side)
        if result == full:
            break
    return result


def translation_support(first, second, geometry):
    import numpy as np

    side = geometry["side"]
    shape = (side,) * 3
    arrays = [np.zeros(side**3) for _ in (first, second)]
    for array, vertices in zip(arrays, (first, second)):
        array[list(vertices)] = 1
    f, g = [np.fft.rfftn(array.reshape(shape)) for array in arrays]
    support = np.fft.irfftn(f * g.conjugate(), s=shape, axes=(0, 1, 2)) > 0.5
    return support


def measurements(row, geometry, translations):
    result = {}
    first, reverse, component = read_pair(row, geometry)
    side = geometry["side"]
    path_contact = bool(set(first[0]).intersection(first[1]))
    result["route_tie_changes"] = first != reverse
    for kind, (a, b) in zip(KINDS, (first, reverse, component)):
        values = []
        for i, axis in enumerate(AXES):
            bits = height_differences(a, b, geometry, i)
            count = bin(bits).count("1")
            values.append(count)
            if kind == "path" and bool(bits & 1) != path_contact:
                raise RuntimeError("zero height gap does not match unshifted path intersection")
            for name, value in zip(METRICS, (count / side, bits != 0, bool(bits & 1))):
                result[f"{kind}.{axis}.{name}"] = value
        if translations and kind != "reverse_path":
            support = translation_support(a, b, geometry)
            for line, expected in zip((support[:, 0, 0], support[0, :, 0], support[0, 0, :]), values):
                if line.sum() != expected:
                    raise RuntimeError("vertical FFT difference-support mismatch")
            result[f"{kind}.uniform_translation_size_fraction"] = float(support.mean())
    return result


def residue_measurements(row, geometry):
    result = {}
    paths, _, components = read_pair(row, geometry, reverse=False)
    side = geometry["side"]
    for kind, (first, second) in zip(("path", "source_component"), (paths, components)):
        for i, axis in enumerate(AXES):
            residues = height_differences(first, second, geometry, i)
            modulus = side
            while True:
                prefix = f"{kind}.{axis}.{modulus}"
                result[f"{prefix}.count"] = bin(residues).count("1")
                result[f"{prefix}.contains_zero"] = bool(residues & 1)
                if modulus == 1:
                    break
                # Residues r and r + m both map to r when the modulus changes from 2m to m.
                modulus //= 2
                residues = (residues | (residues >> modulus)) & ((1 << modulus) - 1)
    result["path.x.contains_zero"] = result[f"path.x.{side}.contains_zero"]
    return result


def snapshots(path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt") as stream:
        for line in stream:
            # The audit needs paths and odd edges only. The sampler stores its FK
            # forest fields last and keeps the preceding order fixed.
            prefix, marker, _ = line.partition(',"fk_tree_edges"')
            yield json.loads(prefix + "}" if marker else line)


def update(sums, weight, measures):
    for key, value in measures.items():
        sums[key] = sums.get(key, 0.) + weight * value


def read_audit(path, geometry, aux):
    rows = list(snapshots(path))
    strata = []
    for meet in (0, 1):
        group = [row for row in rows if row["meet"] == meet]
        values = {}
        for row in group:
            update(values, 1., measurements(row, geometry, aux))
        strata.append({"meet": meet, "count": len(group), "draw_indices": [row["draw"] for row in group],
                       "mean_unweighted": {key: value / len(group) for key, value in values.items()}})
    return rows, {"file": str(path.relative_to(HERE.parent)), "strata": strata}


def replay(binary, metadata_path, geometry, audit_rows, translations, residues):
    original = json.loads(metadata_path.read_text())
    meta = original["metadata"]
    if residues:
        geometry = setup(meta["L"])
    length = meta["kept"]
    with TemporaryDirectory(prefix="current-height-gap-") as tmp:
        path = Path(tmp) / "all-positive.jsonl"
        cmd = [binary, meta["L"], meta["boundary"], meta["beta"], *meta["seeds"],
               meta["burn"], length, path, length]
        proc = subprocess.run([str(item) for item in cmd], check=True, capture_output=True, text=True)
        bins = [[float(x) for x in line.split()] for line in proc.stdout.splitlines()]
        if bins != original["bins"]:
            raise RuntimeError(f"original binned observations changed during replay: {metadata_path.name}")
        count = 0
        weight_sum = 0.
        square_sum = 0.
        meet_sum = 0.
        results = {}
        check = {row["draw"]: row for row in audit_rows}
        for row in snapshots(path):
            draw = row["draw"]
            if draw in check and row != check.pop(draw):
                raise RuntimeError("archived quota snapshot differs from full replay")
            weight = row["A12"] * row["A34"]
            if weight <= 0:
                raise RuntimeError("nonpositive source pair in full dump")
            count += 1
            weight_sum += weight
            square_sum += weight * weight
            meet_sum += weight * row["meet"]
            readings = residue_measurements(row, geometry) if residues else measurements(row, geometry, translations)
            update(results, weight, readings)
    columns = {key: i for i, key in enumerate(meta["columns"])}
    expected = {key: fsum(row[i] for row in bins) * length / len(bins)
                for key, i in columns.items()}
    checks = ((count, expected["valid_fraction"]), (weight_sum, expected["A12A34"]),
              (square_sum, expected["A12A34_squared"]), (meet_sum, expected["weighted_meet"]),
              (results["path.x.contains_zero"], expected["weighted_intersection"]))
    if check or any(not isclose(actual, want, rel_tol=1e-12) for actual, want in checks):
        raise RuntimeError("replayed snapshots miss original draws or weights")
    return {"replica": meta["replica"], "kept": length, "valid": count, "weight_sum": weight_sum,
            "weight_square_sum": square_sum, "weighted_meet_sum": meet_sum, "weighted_sums": results}


def summarize(chains):
    denominator = fsum(row["weight_sum"] for row in chains)
    estimate = {}
    for metric in chains[0]["weighted_sums"]:
        numerator = fsum(row["weighted_sums"][metric] for row in chains)
        replicates = [(numerator - row["weighted_sums"][metric]) / (denominator - row["weight_sum"])
                      for row in chains]
        n = len(chains)
        center = fsum(replicates) / n
        se = sqrt((n - 1) / n * fsum((item - center)**2 for item in replicates))
        estimate[metric] = {"mean": numerator / denominator, "se": se}
    return estimate


def ratio_jackknife(numerators, denominators):
    numerator = fsum(numerators)
    denominator = fsum(denominators)
    n = len(numerators)
    leave_one = [(numerator - a) / (denominator - b) for a, b in zip(numerators, denominators)]
    center = fsum(leave_one) / n
    se = sqrt((n - 1) / n * fsum((value - center)**2 for value in leave_one))
    return {"mean": numerator / denominator, "se": se}


def summarize_residues(chains, side):
    weights = [chain["weight_sum"] for chain in chains]
    result = {}
    for kind in ("path", "source_component"):
        result[kind] = {}
        for axis in AXES:
            scale = []
            previous_count = previous_hit = None
            for bit in range(side.bit_length()):
                m = 1 << bit
                prefix = f"{kind}.{axis}.{m}"
                count = [chain["weighted_sums"][f"{prefix}.count"] for chain in chains]
                hit = [chain["weighted_sums"][f"{prefix}.contains_zero"] for chain in chains]
                row = {"m": m, "p_m": ratio_jackknife(count, [m * weight for weight in weights]),
                       "E_m": ratio_jackknife(hit, weights)}
                if m > 1:
                    added_children = [a - b for a, b in zip(count, previous_count)]
                    lost_zero = [a - b for a, b in zip(previous_hit, hit)]
                    row["parent_m"] = m // 2
                    row["B_parent_to_m"] = ratio_jackknife(added_children, previous_count)
                    row["zero_loss_parent_to_m"] = ratio_jackknife(lost_zero, previous_hit)
                scale.append(row)
                previous_count, previous_hit = count, hit
            result[kind][axis] = scale
    return result


def sampler_source(directory, residues):
    source = HERE / "current-geometry-sampler.cpp"
    if not residues:
        return source
    # Omit the serialized FK forest from the temporary replay executable. The
    # draw, weights, parity sampling and original bin output are all untouched.
    text = source.read_text()
    start = text.index(r'            *snapshot << "],\"fk_tree_edges\":[";')
    finish = text.index(r'            *snapshot << "]}\n";', start)
    slim = directory / source.name
    slim.write_text(text[:start] + text[finish:])
    return slim


def setup(side):
    proj = [[], [], []]
    for x in range(side):
        for y in range(side):
            for z in range(side):
                proj[0].append((y * side + z, x))
                proj[1].append((x * side + z, y))
                proj[2].append((x * side + y, z))
    return {"side": side, "edges": periodic_edges(side), "project": proj}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", nargs="+", type=int, choices=(8, 16, 32), default=(8, 16, 32))
    parser.add_argument("--replicas", type=int, choices=range(3, 9), default=8)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--translations", action="store_true", help="also calculate FFT support, requires numpy")
    parser.add_argument("--residues", action="store_true", help="measure all dyadic residues and zero-hit losses")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.residues and args.translations:
        parser.error("run dyadic residues and FFT translations separately")
    output = args.output or (RESIDUE_OUTPUT if args.residues else DEFAULT_OUTPUT)
    report = {"boundary": "periodic", "beta": 0.221654626, "pairing": [[1, 2], [3, 4]],
              "axis": "coordinate retained as height, other two projected coordinates must match",
              "path": "native FIFO shortest odd path, reversed endpoint BFS for tie sensitivity",
              "source_component": "all vertices in the odd-edge component containing the two sources",
              "audit_selection": "replica zero, first four positive-weight draws in each full-union meet stratum",
              "weight": "A12*A34 for every positive-weight draw; pooled ratio",
              "se": "delete one independent paired chain, weighted ratio",
              "sizes": []}
    if args.residues:
        report["residue"] = "D mod m = {d mod m : d in D}, not height intervals"
        report["p_m"] = "E[|D mod m|]/m"
        report["E_m"] = "P(0 in D mod m), original window positions"
        report["B_parent_to_m"] = "E[|D mod m|-|D mod (m/2)|] / E[|D mod (m/2)|]"
        report["zero_loss_parent_to_m"] = "1-E_m/E_(m/2)"
    executor = ProcessPoolExecutor if args.residues else ThreadPoolExecutor
    with TemporaryDirectory(prefix="current-height-gap-build-") as tmp, executor(args.workers) as pool:
        binary = Path(tmp) / "current-geometry-sampler"
        subprocess.run(["c++", "-std=c++20", "-O3", "-DNDEBUG",
                        str(sampler_source(Path(tmp), args.residues)), "-o", str(binary)], check=True)
        subprocess.run([str(binary), "--self-test"], check=True)
        for side in args.side:
            sources = sorted((RAW / f"L{side}").glob("*.json"))[:args.replicas]
            if len(sources) != args.replicas:
                raise RuntimeError(f"L{side} cached replica count does not match")
            audit_file, = (RAW / f"L{side}").glob("*-paths.jsonl.gz")
            geometry = setup(side)
            audit_rows, audit = read_audit(audit_file, geometry, args.translations)
            pending = [pool.submit(replay, binary, path, None if args.residues else geometry,
                                   audit_rows if i == 0 else (), args.translations, args.residues)
                       for i, path in enumerate(sources)]
            chains = [future.result() for future in pending]
            statistics = summarize_residues(chains, side) if args.residues else summarize(chains)
            report["sizes"].append({"L": side, "archived_snapshots": audit, "chains": chains,
                                    "measurements": statistics})
            output.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
            print(f"L{side}: {len(chains)} chains, {sum(row['valid'] for row in chains)} positive draws", flush=True)


if __name__ == "__main__":
    main()
