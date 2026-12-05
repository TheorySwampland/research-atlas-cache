"""Fit the three hard-wall paths and replay frozen profiles with fresh chains."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
import io
import json
import math
from pathlib import Path
import statistics
import subprocess


ROOT = Path(__file__).resolve().parent
RAW = ROOT / "raw" / "wired"
PATHS = {
    "uniform": None,
    "near_first": (0, 1, 2),
    "far_first": (2, 1, 0),
}
SECONDARY = {
    "near_weaker": (0.60, 0.83, 1.0),
    "far_weaker": (1.0, 0.83, 0.60),
}


def profile(path, location):
    order = PATHS[path]
    if order is None:
        return (location,) * 3
    scales = [0.0] * 3
    for step, group in enumerate(order):
        scales[group] = min(1.0, max(0.0, location - step))
    return tuple(scales)


def run_chain(binary, run, radius, scales, burn, samples, replica):
    identity = [run, radius, scales, burn, samples, replica]
    digest = sha256(json.dumps(identity).encode()).digest()
    seed = int.from_bytes(digest[:8], byteorder="big")
    output = RAW / f"{run}-R{radius}" / f"chain-{replica}-{digest.hex()[:12]}.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        payload = output.read_text()
    else:
        command = [binary, radius, *scales, burn, samples, seed]
        payload = subprocess.run(list(map(str, command)), check=True, capture_output=True, text=True).stdout
        temporary = output.with_suffix(".partial")
        temporary.write_text(payload)
        temporary.replace(output)
    rows = list(csv.DictReader(io.StringIO(payload)))
    if sum(int(row["samples"]) for row in rows) != samples:
        raise ValueError(f"incomplete chain {output}")
    for row in rows:
        if (int(row["R"]), int(row["burn"]), int(row["seed"])) != (radius, burn, seed):
            raise ValueError(f"chain metadata mismatch in {output}")
        if any(abs(float(row[f"t{i}"]) - scale) > 5e-15 for i, scale in enumerate(scales)):
            raise ValueError(f"coupling mismatch in {output}")
    return {
        "file": str(output.relative_to(ROOT)),
        "seed": seed,
        "m": sum(int(row["samples"]) * float(row["m"]) for row in rows) / samples,
        "v": sum(int(row["samples"]) * float(row["v"]) for row in rows) / samples,
    }


def ensemble(args, run, scales, pool):
    futures = [pool.submit(run_chain, args.binary, run, args.radius, scales,
                           args.burn, args.samples, replica) for replica in range(args.replicas)]
    chains = [future.result() for future in futures]
    m = [chain["m"] for chain in chains]
    return {"t": scales, "m": statistics.mean(m),
            "m_se": statistics.stdev(m) / math.sqrt(len(m)), "chains": chains}


def write_json(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".partial")
    temporary.write_text(json.dumps(payload, indent=2) + "\n")
    temporary.replace(path)


def fit(args, pool):
    m_target = math.sqrt(args.target)
    all_open = ensemble(args, "pilot-all_open", (1.0, 1.0, 1.0), pool)
    if all_open["m"] <= m_target:
        raise ValueError("target exceeds the pilot all-open mean")
    result = {"R": args.radius, "C_target": args.target, "m_target": m_target,
              "burn": args.burn, "samples": args.samples, "replicas": args.replicas,
              "all_open": all_open, "paths": {}}

    for path, order in PATHS.items():
        low, high = (0.0, 0.0), (1.0 if order is None else 3.0, all_open["m"])
        observations = []
        for _ in range(8):
            fraction = (m_target - low[1]) / (high[1] - low[1])
            fraction = min(0.85, max(0.15, fraction))
            location = low[0] + fraction * (high[0] - low[0])
            observed = {"location": location, **ensemble(args, f"pilot-{path}", profile(path, location), pool)}
            observations.append(observed)
            print(f"R{args.radius} {path} {location:.6f} m={observed['m']:.6f} "
                  f"+/- {observed['m_se']:.6f}  target={m_target:.6f}", flush=True)
            if abs(observed["m"] - m_target) <= 0.0015:
                break
            bracket = (location, observed["m"])
            if observed["m"] < m_target:
                low = bracket
            else:
                high = bracket
        chosen = min(observations, key=lambda point: abs(point["m"] - m_target))
        result["paths"][path] = {"location": chosen["location"], "t": chosen["t"],
                                   "m": chosen["m"], "m_se": chosen["m_se"], "observations": observations}

    write_json(RAW / f"frozen-R{args.radius}.json", result)


def measure_profiles(args, pool, stage, profiles, **metadata):
    result = {"R": args.radius, **metadata, "burn": args.burn,
              "samples": args.samples, "replicas": args.replicas, "profiles": {}}
    for name, scales in profiles.items():
        observed = ensemble(args, f"{stage}-{name}", scales, pool)
        means = [chain["m"] for chain in observed["chains"]]
        products = [a * b for i, a in enumerate(means) for b in means[i + 1:]]
        result["profiles"][name] = {"C_hard": statistics.mean(products), **observed}
        write_json(RAW / f"{stage}-R{args.radius}.json", result)


def validate(args, pool):
    path = RAW / f"frozen-R{args.radius}.json"
    frozen = json.loads(path.read_text())
    profiles = {key: tuple(entry["t"]) for key, entry in frozen["paths"].items()}
    profiles.update(all_open=(1.0, 1.0, 1.0), all_closed=(0.0, 0.0, 0.0))
    measure_profiles(args, pool, "validation", profiles, profile_file=str(path.relative_to(ROOT)))


def graded_target(radius):
    if radius == 16:
        source = "../20261205-critical-quartic-family/running-estimate.json"
        rows = json.loads((ROOT / source).read_text())["rows"]
        row = next(row for row in rows if row["R"] == radius)
        reference = row["chain_VCW"]["reference"]
        if len(reference) != 6:
            raise ValueError("expected six archived R16 reference chains")
        return statistics.mean(chain["mean"][1] for chain in reference), source
    source = "ordinary-pilot.json"
    rows = json.loads((ROOT / source).read_text())
    row = next(row for row in rows if row["R"] == radius)
    return row["mean"]["C"], source


def graded_profile(dose):
    return tuple(min(1.0, factor * dose) for factor in (4.0, 1.0, 0.25))


def graded_fit(args, pool):
    c_target, source = graded_target(args.radius)
    m_target = math.sqrt(c_target)
    dose = 0.08 * (4 / args.radius) ** 0.62
    low = (0.0, 0.0)
    high = None
    observations = []
    for _ in range(6):
        observed = {"dose": dose, **ensemble(args, "graded-pilot", graded_profile(dose), pool)}
        m = observed["m"]
        observations.append(observed)
        print(f"R{args.radius} dose={dose:.8f} m={m:.6f} +/- {observed['m_se']:.6f} "
              f"target={m_target:.6f}", flush=True)
        if abs(m - m_target) <= 0.0015:
            break
        if m < m_target:
            low = (dose, m)
        else:
            high = (dose, m)
        if high is None:
            if dose == 4.0:
                raise ValueError("target exceeds the pilot all-open mean")
            growth = 2.0 if m == 0 else min(2.0, max(1.12, m_target / m))
            dose = min(4.0, dose * growth)
        else:
            fraction = (m_target - low[1]) / (high[1] - low[1])
            dose = low[0] + min(0.90, max(0.10, fraction)) * (high[0] - low[0])
    chosen = min(observations, key=lambda point: abs(point["m"] - m_target))
    frozen = {"R": args.radius, "C_target": c_target, "target_source": source, "m_target": m_target,
              "burn": args.burn, "samples": args.samples, "replicas": args.replicas,
              "dose": chosen["dose"], "t": chosen["t"], "m": chosen["m"], "m_se": chosen["m_se"],
              "observations": observations}
    write_json(RAW / f"graded-frozen-R{args.radius}.json", frozen)


def graded_validate(args, pool):
    path = RAW / f"graded-frozen-R{args.radius}.json"
    frozen = json.loads(path.read_text())
    measure_profiles(args, pool, "graded-validation", {"graded": tuple(frozen["t"])},
                     profile_file=str(path.relative_to(ROOT)), dose=frozen["dose"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["fit", "validate", "secondary", "graded-fit", "graded-validate"])
    parser.add_argument("radius", type=int)
    parser.add_argument("--target", type=float, help="native pilot interwindow C, required for fit")
    parser.add_argument("--binary", type=Path, default=Path("/tmp/ising-wired-room"))
    parser.add_argument("--burn", type=int)
    parser.add_argument("--samples", type=int)
    parser.add_argument("--replicas", type=int)
    parser.add_argument("--workers", type=int, default=3)
    args = parser.parse_args()
    if args.mode == "fit" and not (args.target is not None and args.target > 0):
        parser.error("fit requires a positive --target")
    defaults = {
        "fit": (384, 2048, 4), "validate": (768, 4096, 12), "secondary": (768, 4096, 12),
        "graded-fit": (512, 1536, 3), "graded-validate": (512, 1536, 8),
    }
    if args.mode.startswith("graded-") and (args.radius not in (4, 8, 16) or args.workers > 3):
        parser.error("graded runs require R in {4, 8, 16} and at most three workers")
    for option, default in zip(("burn", "samples", "replicas"), defaults[args.mode]):
        if getattr(args, option) is None:
            setattr(args, option, default)
    if args.replicas < 2 or args.workers < 1 or args.samples < 1 or args.burn < 0:
        parser.error("expected replicas >= 2, workers >= 1, samples >= 1, and burn >= 0")
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        if args.mode == "fit":
            fit(args, pool)
        elif args.mode == "validate":
            validate(args, pool)
        elif args.mode == "secondary":
            measure_profiles(args, pool, "secondary", SECONDARY)
        elif args.mode == "graded-fit":
            graded_fit(args, pool)
        else:
            graded_validate(args, pool)


if __name__ == "__main__":
    main()
