"""Run and summarize one-room FK contact measurements at R=4 and R=8."""

import argparse
import hashlib
import json
import math
import statistics
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path


RAW = Path(__file__).with_name("raw")
PROFILES = ("uniform", "near_first", "far_first", "near_weaker", "far_weaker")
COLUMNS = ["u", "v", "group", "F_A", "F_E", "F_I"]


def replica_seed(side, chain, host):
    label = f"20261205-calibrated-spin-tree:contact-supply:R{side}:{host}:{chain}"
    return int.from_bytes(hashlib.sha256(label.encode()).digest()[:8], "big")


def chain_mean(values):
    return {"mean": statistics.fmean(values),
            "se": statistics.stdev(values) / math.sqrt(len(values))}


def jackknife_se(*strata):
    # The cut and native hosts are independent strata. Each delete-one estimate
    # recomputes the cross-chain average with the remaining replicas.
    return math.sqrt(sum((len(values) - 1) * statistics.pvariance(values) for values in strata))


def product_matrix(replica, contacts, right, skip_diagonal):
    groups = [[i for i, row in enumerate(contacts) if row[2] == group] for group in range(3)]
    return {
        (i, j): [math.fsum(a[k][3] * b[k][right] for k in group) for group in groups]
        for i, a in enumerate(replica) for j, b in enumerate(replica)
        if not (skip_diagonal and i == j)
    }


def project(matrix, weight, size, same_host):
    scaled = {key: math.fsum(w * value for w, value in zip(weight, row))
              for key, row in matrix.items()}
    point = statistics.fmean(scaled.values())
    if same_host:
        omitted = [[statistics.fmean(x for key, x in scaled.items() if i not in key)
                    for i in range(size)]]
    else:
        omitted = [[statistics.fmean(x for key, x in scaled.items() if key[host] != i)
                    for i in range(size)] for host in range(2)]
    return {"mean": point, "se": jackknife_se(*omitted)}


def summarize(settings, data):
    replica = [chain["contact"] for chain in data]
    contacts = [row[:3] for row in replica[0]]
    if any([row[:3] for row in chain] != contacts for chain in replica):
        raise RuntimeError("contact identities differ by replica")
    cut = product_matrix(replica, contacts, 4, skip_diagonal=True)
    native = product_matrix(replica, contacts, 5, skip_diagonal=False)
    size = len(replica)
    result = {**settings, "chains": size, "group": [], "profile": {},
              "native_pair": chain_mean([item["native_pair"] for item in data])}
    for group in range(3):
        weight = [float(j == group) for j in range(3)]
        result["group"].append({
            "group": group,
            "contact_count": sum(row[2] == group for row in contacts),
            "L_A": chain_mean([math.fsum(row[3] for row in chain if row[2] == group)
                               for chain in replica]),
            "Hcut": project(cut, weight, size, same_host=True),
            "Hnative": project(native, weight, size, same_host=False),
        })
    for i, (name, fraction) in enumerate(settings["fractions"].items()):
        couplings = [settings["beta"] * x for x in fraction]
        lower = [item["lower"][i] for item in data]
        result["profile"][name] = {
            "tanh_first": project(cut, [math.tanh(j) for j in couplings], size, same_host=True),
            "Simon_Lieb_upper": project(native, couplings, size, same_host=False),
            "direct_lower": chain_mean([item["value"] for item in lower]),
            "cut_joint_first": chain_mean([item["joint_first"] for item in lower]),
            "direct_lower_positive_sweeps": [item["positive_sweeps"] for item in lower],
        }
    return result


def run_chain(binary, directory, settings, chain):
    side, burn, sweeps = (settings[key] for key in ("R", "burn", "sweeps"))
    destination = directory / f"chain-{chain}.json"
    temporary = destination.with_suffix(".partial")
    if not destination.exists():
        start = time.monotonic()
        fractions = [x for group in settings["fractions"].values() for x in group]
        arguments = [side, burn, sweeps, *(replica_seed(side, chain, host) for host in ("cut", "native")),
                     settings["beta"], *fractions]
        with temporary.open("w") as stream:
            subprocess.run([binary, *map(str, arguments)], stdout=stream, check=True)
    raw = destination if destination.exists() else temporary
    data = json.loads(raw.read_text())
    if (data["sweeps"] != sweeps or data["contact_columns"] != COLUMNS
        or len(data["contact"]) != 6 * (3 * side - 2) ** 2
        or len(data["lower"]) != len(settings["fractions"])
        or not 0 <= data["native_pair"] <= 1
        or any(len(row) != 6 or row[2] not in (0, 1, 2)
               or not all(0 <= x <= 1 for x in row[3:]) for row in data["contact"])
        or any(not (0 <= item["value"] <= min(1, item["joint_first"] + 1e-12)
                    and 0 <= item["positive_sweeps"] <= sweeps) for item in data["lower"])):
        raise RuntimeError(f"invalid chain data in {raw}")
    if raw == temporary:
        temporary.replace(destination)
        print(f"R{side}, chain {chain}, {time.monotonic() - start:.1f} s", flush=True)
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary", type=Path)
    parser.add_argument("--side", type=int, choices=(4, 8), nargs="+", default=[4, 8])
    parser.add_argument("--chains", type=int, default=8)
    parser.add_argument("--burn", type=int, default=512)
    parser.add_argument("--sweeps", type=int, default=2048)
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    parser.add_argument("--output", type=Path, default=RAW / "supply")
    args = parser.parse_args()
    if args.chains < 3 or args.burn < 0 or args.sweeps <= 0:
        parser.error("expected chains >= 3, burn >= 0 and sweeps > 0")
    if len(set(args.side)) != len(args.side):
        parser.error("each side may appear once")
    binary = args.binary.resolve(strict=True)
    for side in args.side:
        profiles = [json.loads((RAW / "ordinary" / f"one-{name}-R{side}" / "config.json").read_text())
                    for name in PROFILES]
        betas = {item["beta"] for item in profiles}
        if len(betas) != 1:
            raise RuntimeError("profiles use different bulk couplings")
        settings = {"R": side, "beta": betas.pop(), "burn": args.burn, "sweeps": args.sweeps,
                    "fractions": {item["profile"]: item["fractions"] for item in profiles}}
        directory = args.output / f"R{side}"
        directory.mkdir(parents=True, exist_ok=True)
        config = directory / "config.json"
        if config.exists() and json.loads(config.read_text()) != settings:
            raise RuntimeError(f"incompatible chain settings in {config}")
        config.write_text(json.dumps(settings, indent=2) + "\n")
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            jobs = [pool.submit(run_chain, binary, directory, settings, chain) for chain in range(args.chains)]
            result = summarize(settings, [job.result() for job in jobs])
        (args.output / f"summary-R{side}.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
