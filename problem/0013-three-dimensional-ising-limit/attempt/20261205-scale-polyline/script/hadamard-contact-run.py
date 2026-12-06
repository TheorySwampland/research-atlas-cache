# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from hashlib import sha256
import json
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "hadamard-contact"
AUDIT = HERE.parent / "output" / "raw" / "overlap-domain"
FORMAT = "native-hadamard-contact/1"
BETA = 0.221654626
SIDES = (8, 16, 32)
BOUNDARIES = ("free", "torus")
FIELDS = (
    "single_fixed", "single_average", "triple_increment_fixed", "triple_increment_average",
    "full_fixed", "full_average", "corner_sites", "unique_rows", "repeated_rows", "sites_in_repeated_rows",
    "max_row_multiplicity", "raw_undeduplicated_average", "positive_rows_fixed", "positive_rows_any",
    "supported_triple_rows", "spin_product_fixed", "basis_rank",
)
POSITION = {key: i for i, key in enumerate(FIELDS)}


@dataclass(frozen=True)
class Draws:
    replicates: int
    burn: int
    kept: int


DRAWS = {8: Draws(12, 1024, 4096), 16: Draws(12, 1024, 4096), 32: Draws(8, 1024, 2048)}
FULL = Draws(10, 1024, 1536)


def save(path, value):
    tmp = path.with_suffix(".pending")
    tmp.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    tmp.replace(path)


def compile_sampler():
    source = HERE / "hadamard-contact-sampler.cpp"
    digest = sha256(source.read_bytes()).hexdigest()
    binary = RAW / f"hadamard-contact-sampler-{digest[:16]}"
    if not binary.exists():
        subprocess.run([
            "c++", "-std=c++20", "-O3", "-DNDEBUG", "-Wall", "-Wextra", "-Wpedantic",
            str(source), "-o", str(binary),
        ], check=True)
    subprocess.run([str(binary), "--self-test"], check=True)
    return binary, digest


def simulation(binary, digest, boundary, side, full, replica, draws):
    mode = "exact" if full else "local"
    folder = RAW / boundary / f"L{side}" / mode
    folder.mkdir(parents=True, exist_ok=True)
    file = folder / f"replica-{replica:02d}.npz"
    seeds = [
        int.from_bytes(sha256(f"{FORMAT}:{boundary}:{side}:{mode}:{replica}:{i}".encode()).digest()[:8], "big")
        for i in range(5)
    ]
    meta = {
        "format": FORMAT, "beta": BETA, "L": side, "boundary": boundary, "mode": mode,
        "replica": replica, "draws": asdict(draws), "seeds": seeds, "sampler_sha256": digest,
    }
    width = len(FIELDS) + side
    if file.exists():
        with np.load(file, allow_pickle=False) as saved:
            if json.loads(saved["metadata"].item()) != meta:
                raise ValueError(f"immutable settings differ in {file}")
            samples = saved["sample"]
    else:
        with TemporaryDirectory(prefix=".replica-", dir=folder) as directory:
            raw = Path(directory) / "raw.bin"
            subprocess.run([str(arg) for arg in (
                binary, side, boundary, *seeds, draws.burn, draws.kept, int(full), raw,
            )], check=True)
            samples = np.fromfile(raw, dtype="<f8").reshape(draws.kept, width)
            if not np.all(np.isfinite(samples)):
                raise ValueError(f"invalid primary output in {file}")
            dest = Path(directory) / file.name
            np.savez_compressed(dest, sample=samples, metadata=json.dumps(meta))
            dest.replace(file)
    features = (samples[:, 1] > 0, (samples[:, 1] + samples[:, 3]) > 0,
                samples[:, 5] > 0)
    return np.r_[samples.mean(axis=0), np.mean(features, axis=1)]


def independent_audit(boundary, side):
    samples = []
    paths = sorted((AUDIT / boundary / f"L{side}").glob("replica-*.npz"))
    if len(paths) < 8:
        raise FileNotFoundError("independent original-scale native audits are missing")
    for path in paths:
        with np.load(path, allow_pickle=False) as archive:
            meta = json.loads(archive["metadata"].item())
            if meta["beta"] != BETA or meta["L"] != side or meta["boundary"] != boundary:
                raise ValueError(f"audit mismatch in {path}")
            samples.append(archive["sample"][:, :8].mean(axis=0))
    return np.array(samples)


def ratio(a, b):
    return a / b if b else math.nan


def evaluate(contact, audit, side, boundary, full):
    x = contact.mean(axis=0)
    native = audit.mean(axis=0)
    c = native[:6]
    if boundary == "torus":
        c = np.full(6, c.mean())
    f = native[6]
    v = native[7]
    scale = 4 / v**2
    k = (np.dot(c[:3], c[5:2:-1]) - f) / v**2
    m = dict(zip(FIELDS, x))
    value = {
        "native_V": v,
        "native_K_over_V_squared": k,
        "native_mean_C_over_V": c.mean() / v,
        "single_row_fixed_over_V_squared": scale * m["single_fixed"],
        "single_row_average_over_V_squared": scale * m["single_average"],
        "local_triple_increment_fixed_over_V_squared": scale * m["triple_increment_fixed"],
        "local_triple_increment_average_over_V_squared": scale * m["triple_increment_average"],
        "single_plus_local_triples_fixed_over_V_squared": scale * (m["single_fixed"] + m["triple_increment_fixed"]),
        "single_plus_local_triples_average_over_V_squared": (
            scale * (m["single_average"] + m["triple_increment_average"])
        ),
        "corner_site_fraction": m["corner_sites"] / side**3,
        "mean_unique_rows": m["unique_rows"],
        "fraction_unique_rows_with_repeats": ratio(m["repeated_rows"], m["unique_rows"]),
        "fraction_corners_in_repeated_rows": ratio(m["sites_in_repeated_rows"], m["corner_sites"]),
        "corners_per_unique_row": ratio(m["corner_sites"], m["unique_rows"]),
        "mean_maximum_multiplicity": m["max_row_multiplicity"],
        "weighted_multiplicity_before_deduplication": ratio(m["raw_undeduplicated_average"], m["single_average"]),
        "mean_supported_single_rows": m["positive_rows_any"],
        "mean_supported_local_triple_rows": m["supported_triple_rows"],
        "fraction_single_positive_samples": x[-3],
        "fraction_single_plus_triple_positive_samples": x[-2],
        "signed_transformed_product_over_V_squared": scale * m["spin_product_fixed"],
    }
    if full:
        value.update({
            "exact_span_fixed_over_V_squared": scale * m["full_fixed"],
            "exact_span_average_over_V_squared": scale * m["full_average"],
            "exact_span_minus_single_over_V_squared": scale * (m["full_average"] - m["single_average"]),
            "exact_span_minus_single_and_triple_over_V_squared": (
                scale * (m["full_average"] - m["single_average"] - m["triple_increment_average"])
            ),
            "single_fraction_of_exact_span": ratio(m["single_average"], m["full_average"]),
            "single_plus_triple_fraction_of_exact_span": ratio(
                m["single_average"] + m["triple_increment_average"], m["full_average"]
            ),
            "mean_span_rank": m["basis_rank"],
            "fraction_independent_rows": ratio(m["basis_rank"], m["unique_rows"]),
            "fraction_exact_span_positive_samples": x[-1],
            "exact_span_minus_native_K_over_V_squared": scale * m["full_average"] - k,
        })
    for i, (same, both, g, g2) in enumerate(x[len(FIELDS):-3].reshape(side // 4, 4), 1):
        value[f"axial_r{i}_same_tuple_probability"] = same
        value[f"axial_r{i}_both_corners_probability"] = both
        value[f"axial_r{i}_same_tuple_given_two_corners"] = ratio(same, both)
        value[f"axial_r{i}_native_G"] = g
        value[f"axial_r{i}_native_G2_over_2"] = g2
        value[f"axial_r{i}_G2_over_2_minus_same_tuple"] = g2 - same
        value[f"axial_r{i}_fraction_of_G2_over_2"] = ratio(same, g2)
    return value


def jackknife(contact, audit, side, boundary, full):
    values = evaluate(contact, audit, side, boundary, full)
    variance = np.zeros(len(values))
    for group, is_contact in ((contact, True), (audit, False)):
        deletion = []
        for i in range(len(group)):
            parts = np.delete(group, i, axis=0)
            reduced = (parts, audit) if is_contact else (contact, parts)
            deletion.append(list(evaluate(*reduced, side, boundary, full).values()))
        deletion = np.array(deletion)
        variance += (len(group) - 1) * np.mean((deletion - deletion.mean(axis=0))**2, axis=0)
    return {
        label: {
            "value": float(value) if np.isfinite(value) else None,
            "se": float(se) if np.isfinite(se) else None,
        }
        for (label, value), se in zip(values.items(), np.sqrt(variance))
    }


def current_record(boundary, side):
    source = HERE.parent / "output" / "current-geometry-result.json"
    if not source.exists():
        return None
    for row in json.loads(source.read_text())["size"]:
        if row["boundary"] == boundary and row["L"] == side:
            k = row["K_over_native_V_squared"]
            return {key: k[key] for key in ("K_full_union", "K_intersect_or_any_sprinkle_edge")}
    return None


def measure(workers, binary, digest, side, boundary, full):
    settings = FULL if full else DRAWS[side]
    jobs = {
        workers.submit(simulation, binary, digest, boundary, side, full, i, settings): i
        for i in range(settings.replicates)
    }
    replicas = [None] * len(jobs)
    for job in as_completed(jobs):
        replicas[jobs[job]] = job.result()
    audit = independent_audit(boundary, side)
    result = jackknife(np.array(replicas), audit, side, boundary, full)
    report = {
        "L": side, "boundary": boundary, "mode": "exact" if full else "local",
        "draws": asdict(settings), "independent_native_audit_replicates": len(audit),
        "estimates": result, "source_current_comparison": current_record(boundary, side),
    }
    save(RAW / boundary / f"L{side}" / ("exact" if full else "local") / "summary.json", report)
    keys = ["single_row_average_over_V_squared", "single_plus_local_triples_average_over_V_squared",
            "weighted_multiplicity_before_deduplication"]
    if full:
        keys.append("exact_span_average_over_V_squared")
    print(boundary, side, "exact" if full else "local",
          json.dumps({key: result[key] for key in keys}), flush=True)


def summarize():
    reports = sorted(RAW.glob("*/L*/*/summary.json"))
    fixture = RAW / "exact-small-graph.json"
    save(HERE.parent / "output" / "hadamard-contact-result.json", {
        "format": FORMAT,
        "beta": BETA,
        "conditional_geometry": "four independent native replicas, /2 Hadamard, four separate amplitude FK bond sets",
        "single_rows": "exactly deduplicated four-color cluster tuples on corner sites",
        "local_triples": "XOR three distinct rows at one corner and two of its physical neighbors; deduplicate all output tuples",
        "exact_span": "meet-in-the-middle of pairwise quotient signatures, with every match checked on full bit vectors",
        "normalization": "factor 4, divided by V squared from independent unmodified replica pairs in raw/overlap-domain",
        "source_current": "independent reference current-geometry-result.json; its own original V normalization",
        "axial_probes": "four window centers, three inward axes, paired checks at all r≤L/4 against the mean of G(x,y)^2/2",
        "uncertainty": "independent delete-one-replica jackknife contributions from contacts and native audit",
        "exact_small_graph_checks": json.loads(fixture.read_text()) if fixture.exists() else None,
        "cases": [json.loads(path.read_text()) for path in reports],
    })


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--side", type=int, choices=SIDES, nargs="+", default=SIDES)
    parser.add_argument("--boundary", choices=BOUNDARIES, nargs="+", default=BOUNDARIES)
    parser.add_argument("--mode", choices=("all", "exact", "local"), default="all")
    args = parser.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    binary, digest = compile_sampler()
    with ThreadPoolExecutor(max_workers=2) as workers:
        for side in sorted(set(args.side)):
            for boundary in args.boundary:
                if args.mode != "exact":
                    measure(workers, binary, digest, side, boundary, False)
                if side == 8 and args.mode != "local":
                    measure(workers, binary, digest, side, boundary, True)
            summarize()


if __name__ == "__main__":
    main()
