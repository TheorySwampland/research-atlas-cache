"""Reweight a fixed dyadic path in paired Ising even subgraphs."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
import json
from math import exp, fsum, sqrt
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
SOURCE = HERE / "vacuum-scale.cpp"
THRESHOLDS = (4, 8, 16, 32, 64, 128)
GAMMAS = (0., 0.5, 1.)
SIDES = (8, 16, 32)


def read_chain(path, anchors, parents, kept):
    selected = [0] * len(parents)
    activated = [0] * len(parents)
    norm = [[0., 0.] for _ in GAMMAS]
    event = [[[0., 0.] for _ in THRESHOLDS] for _ in GAMMAS]
    depth = len(parents)
    count = 0
    with path.open(newline="") as stream:
        for count, row in enumerate(csv.reader(stream), start=1):
            values = [int(x) for x in row]
            tail = values[2 * depth:]
            if (len(tail) != len(THRESHOLDS) or not 0 <= tail[-1] <= tail[0] <= anchors
                or any(a < b for a, b in zip(tail, tail[1:])) or any(values[:2])):
                raise ValueError(f"invalid tail or leaf layer at row {count} of {path}")
            log_unit = 0.
            for j, size in enumerate(parents):
                picked, active = values[2 * j:2 * j + 2]
                if not 0 <= active <= picked <= size:
                    raise ValueError(f"invalid seam counts at row {count}, level {j+1} of {path}")
                selected[j] += picked
                activated[j] += active
                log_unit += active / size
            f = [value / anchors for value in tail]
            for g, gamma in enumerate(GAMMAS):
                w = exp(gamma * log_unit)
                w2 = w * w
                norm[g][0] += w
                norm[g][1] += w2
                for j, value in enumerate(f):
                    event[g][j][0] += w * value
                    event[g][j][1] += w2 * value
    if count != kept:
        raise ValueError(f"wrong count in {path}")
    return {"samples": count, "selected": selected, "activated": activated,
            "normalizer_sums": norm, "event_moment_sums": event}


def draw(binary, folder, base, side, parents, sample, reference):
    path = folder / f"L{side}-chain-{sample['index']:02d}.csv"
    kept = reference["kept"]
    anchors = side**3 if reference["boundary"] == "periodic" else 8
    args = [str(side), reference["boundary"], str(reference["beta"]), *(str(x) for x in sample["seeds"][:4]),
            str(reference["burn"]), str(kept), str(reference["lag"])]
    if not path.exists():
        pending = path.with_suffix(".pending")
        with pending.open("w") as output:
            subprocess.run([str(binary), *args], stdout=output, check=True)
        moments = read_chain(pending, anchors, parents, kept)
        pending.replace(path)
    else:
        moments = read_chain(path, anchors, parents, kept)
    return {"index": sample["index"], "reference_raw": sample["raw"],
            "seeds": sample["seeds"][:4], "raw": str(path.relative_to(base)), **moments}


def evaluate(chains, parents):
    size = sum(c["samples"] for c in chains)
    levels = {}
    for j, parent_count in enumerate(parents):
        selected = sum(c["selected"][j] for c in chains) / (parent_count * size)
        active = sum(c["activated"][j] for c in chains) / (parent_count * size)
        levels[str(2**(j + 1))] = {
            "selected_parent_fraction": selected, "activated_parent_fraction": active,
            "activated_given_selected": active / selected if selected else None,
        }

    base = [fsum(c["event_moment_sums"][0][j][0] for c in chains) / size
            for j in range(len(THRESHOLDS))]
    gamma_estimates = {}
    for g, gamma in enumerate(GAMMAS):
        z, z2 = [fsum(c["normalizer_sums"][g][k] for c in chains) / size for k in range(2)]
        ess = z * z / z2
        events = {}
        for j, n in enumerate(THRESHOLDS):
            weighted, squared = [fsum(c["event_moment_sums"][g][j][k] for c in chains) / size
                                 for k in range(2)]
            probability = weighted / z
            bound_event = weighted * weighted / squared if squared else 0.
            bound_global = probability * probability * ess
            if bound_event > base[j] + 1e-10 or bound_global > bound_event + 1e-10:
                raise ValueError("empirical Cauchy inequalities failed")
            events[str(n)] = {
                "P0": base[j], "P_gamma": probability,
                "gain": probability - base[j],
                "gain_ratio": probability / base[j] if base[j] else None,
                "E0_W_event": weighted, "E0_W2_event": squared,
                "cauchy_event_bound": bound_event, "cauchy_global_bound": bound_global,
                "event_bound_over_P0": bound_event / base[j] if base[j] else None,
            }
        gamma_estimates[str(gamma)] = {"E0_W": z, "E0_W2": z2, "weight_ess_fraction": ess,
                                      "weight_ess_nominal": size * ess, "tail": events}
    return {"level": levels, "gamma": gamma_estimates}


def stderr(samples):
    first = samples[0]
    if isinstance(first, dict):
        return {key: stderr([sample[key] for sample in samples]) for key in first}
    if any(sample is None for sample in samples):
        return None
    replicas = len(samples)
    avg = fsum(samples) / replicas
    return sqrt((replicas - 1) / replicas * fsum((x - avg)**2 for x in samples))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path, help="vacuum-frontier report to replay")
    parser.add_argument("--side", type=int, nargs="+", choices=SIDES, default=list(SIDES))
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()

    reference = json.loads(args.reference.read_text())
    if (reference["boundary"] not in ("periodic", "free") or args.jobs < 1
        or any(str(side) not in reference["extent"] for side in args.side)
        or any(len(reference["extent"][str(side)]["chains"]) < 2 for side in args.side)):
        parser.error("each extent requires at least two reference chains")
    digest = sha256(SOURCE.read_bytes() + (HERE / "current-geometry-sampler.cpp").read_bytes()).hexdigest()
    tag = f"{args.reference.stem.removeprefix('vacuum-frontier-')}-{digest[:8]}"
    folder = OUTPUT / "raw" / "vacuum-scale" / tag
    folder.mkdir(parents=True, exist_ok=True)
    destination = OUTPUT / f"vacuum-scale-{'-'.join(map(str, args.side))}-{tag}.json"

    report = {
        "format": "vacuum-scale/1", "reference": args.reference.name, "source_sha256": digest,
        "beta": reference["beta"], "burn": reference["burn"], "kept": reference["kept"],
        "lag": reference["lag"], "thresholds": THRESHOLDS, "gammas": GAMMAS,
        "boundary": reference["boundary"],
        "anchor_design": ("all torus sites" if reference["boundary"] == "periodic"
                          else "all eight central sites"),
        "event": "the anchor belongs to an odd-union component of at least n sites",
        "selection": "maximize child masses product times seam contact multiplicity; minimum mass 2, tie by first edge",
        "weight": "W = exp(gamma * sum_j activated_j / parents_j)",
        "cauchy_event": "P0(A) >= E0[W 1_A]^2 / E0[W^2 1_A]",
        "cauchy_global": "P0(A) >= P_gamma(A)^2 * E0[W]^2 / E0[W^2]",
        "uncertainty": "delete-one-chain jackknife of pooled ratios with paired weights",
        "extent": {},
    }
    with TemporaryDirectory(prefix="vacuum-scale-") as temp:
        program = Path(temp) / "vacuum-scale"
        subprocess.run(["c++", "-O3", "-std=c++20", "-Wno-return-type",
                        str(SOURCE), "-o", str(program)], check=True)
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            works = {}
            for side in args.side:
                parents = [(side // (1 << level))**3 for level in range(1, side.bit_length())]
                works[side] = (parents, [pool.submit(draw, program, folder, OUTPUT, side, parents, c, reference)
                                for c in reference["extent"][str(side)]["chains"]])
            for side, (parents, futures) in works.items():
                chains = [job.result() for job in futures]
                leave_one_out = [evaluate(chains[:j] + chains[j+1:], parents) for j in range(len(chains))]
                report["extent"][str(side)] = {
                    "parents_per_layer": parents,
                    "estimate": evaluate(chains, parents), "stderr": stderr(leave_one_out),
                    "chains": chains,
                }
                pending = destination.with_suffix(".pending")
                pending.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
                pending.replace(destination)
                print(f"L={side} complete", flush=True)
    print(destination)


if __name__ == "__main__":
    main()
