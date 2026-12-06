# /// script
# dependencies = ["numpy"]
# ///
"""Replay origin-aligned periodic decimation on persisted marked coarse populations."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent / "output" / "raw" / "coarse"
TETRA = (0, 3, 5, 6)
OTHER_TETRA = (1, 2, 4, 7)
PAIR_MASKS = ((3, 12), (5, 10), (9, 6))
WEIGHT = 0
WEIGHT_SQUARED = 1
DRAW_COUNT = 2
MOMENT_START = 3
SQUARE_START = 18
COLUMN_COUNT = 22
COLUMNS = (
    "weight", "weight_squared", "draw_count",
    *(f"mark_mask_{mask:02x}" for mask in range(1, 16)),
    *(f"mark_{index}_squared" for index in range(4)),
)


def digest(path):
    with path.open("rb") as file:
        result = sha256()
        for block in iter(lambda: file.read(1 << 20), b""):
            result.update(block)
        return result.hexdigest()


def write_npz(path, **arrays):
    temporary = path.with_name(f"{path.name}.tmp")
    with temporary.open("wb") as file:
        np.savez_compressed(file, **arrays)
    temporary.replace(path)


def sample_file(directory, replica):
    return directory / f"sample-{replica:02d}.npz"


def frozen_couplings(path, fine_side):
    data = json.loads(path.read_text())
    if data["L"] != fine_side or not data["couplings"]:
        raise ValueError(f"freeze does not supply the requested L={fine_side}: {path}")
    if any(not np.isfinite(value) for value in data["couplings"]):
        raise ValueError(f"non-finite coupling in {path}")
    return data["couplings"]


def run_sample(binary, directory, args, replica, seed):
    path = sample_file(directory, replica)
    if path.exists():
        with np.load(path, allow_pickle=False) as sample:
            recorded = (sample["side"], sample["coupling"], sample["seed"], sample["burn"])
            requested = (args.side, args.coupling, seed, args.burn)
            if recorded != requested or sample["mark"].shape != (args.kept, 4):
                raise ValueError(f"existing sample disagrees with requested parameters: {path}")
        return

    byte_count = (args.side // 2) ** 3 // 8
    layout = np.dtype([("config", "u1", byte_count), ("weight", "<f8"), ("mark", "<f8", 4)])
    with TemporaryDirectory(prefix="ising-coarse-run-") as temporary:
        output = Path(temporary) / "sample.bin"
        subprocess.run(
            [binary, str(args.side), str(args.coupling), str(seed),
             str(args.burn), str(args.kept), output],
            check=True,
        )
        record = np.fromfile(output, dtype=layout)
    if len(record) != args.kept or not np.all(record["weight"] == 1):
        raise ValueError(f"invalid sampler output for replica {replica}")
    if not np.all(np.abs(record["mark"]) <= 1 + 1e-12):
        raise ValueError(f"invalid normalized window mark for replica {replica}")
    write_npz(
        path, config=record["config"].reshape(args.kept, byte_count), weight=record["weight"],
        mark=record["mark"], side=args.side, coupling=args.coupling, burn=args.burn,
        seed=np.uint64(seed),
    )
    print(f"L={args.side} replica={replica} seed={seed} kept={args.kept}", flush=True)


def sample(args):
    if args.freeze:
        if args.coupling is not None:
            raise ValueError("supply either a fine coupling or a freeze file")
        args.coupling = frozen_couplings(args.freeze, args.side)[0]
    if args.coupling is None:
        raise ValueError("supply a fine coupling or a freeze file")
    directory = RAW / args.label / f"L{args.side}"
    directory.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="ising-coarse-build-") as temporary:
        binary = Path(temporary) / "sampler"
        subprocess.run(
            ["clang++", "-O3", "-DNDEBUG", "-std=c++20", "-Wall", "-Wextra", "-Wpedantic",
             HERE / "coarse-sampler.cpp", "-o", binary],
            check=True,
        )
        with ThreadPoolExecutor(max_workers=args.jobs) as executor:
            jobs = []
            for replica in range(args.replicas):
                seed_key = f"periodic-block-flow/coarse/{args.label}/{args.side}/{replica}"
                seed = int.from_bytes(sha256(seed_key.encode()).digest()[:8], "little")
                jobs.append(executor.submit(run_sample, binary, directory, args, replica, seed))
            for job in jobs:
                job.result()


def weighted_moments(weight, mark):
    value = np.empty((len(weight), COLUMN_COUNT))
    value[:, WEIGHT] = weight
    value[:, WEIGHT_SQUARED] = weight**2
    value[:, DRAW_COUNT] = 1
    for mask in range(1, 16):
        sites = [index for index in range(4) if mask & (1 << index)]
        value[:, mask + 2] = weight * np.prod(mark[:, sites], axis=1)
    value[:, SQUARE_START:] = weight[:, None] * mark**2
    return value


def distinct(config):
    keys = np.ascontiguousarray(config).view(np.dtype((np.void, config.shape[1]))).ravel()
    unique, inverse = np.unique(keys, return_inverse=True)
    return unique.view(np.uint8).reshape(-1, config.shape[1]), inverse


def initial_checkpoint(directory, fine_side):
    paths = sorted(directory.glob("sample-*.npz"))
    if len(paths) < 2:
        raise ValueError(f"at least two independent replica samples are required in {directory}")
    seeds, coupling, configs, replicas, raw = [], None, [], [], []
    for index, path in enumerate(paths):
        with np.load(path, allow_pickle=False) as file:
            if fine_side != file["side"] or (coupling is not None and coupling != file["coupling"]):
                raise ValueError(f"inconsistent input sample metadata in {path}")
            coupling = float(file["coupling"])
            seeds.append(int(file["seed"]))
            configs.append(file["config"])
            replicas.append(np.full(len(file["weight"]), index))
            raw.append(weighted_moments(file["weight"], file["mark"]))
    if len(set(seeds)) != len(seeds):
        raise ValueError("replica seeds must be independent")
    config, inverse = distinct(np.concatenate(configs))
    value = np.zeros((len(config), len(seeds), COLUMN_COUNT))
    np.add.at(value, (inverse, np.concatenate(replicas)), np.concatenate(raw))
    checkpoint = directory / "initial.npz"
    write_npz(
        checkpoint, config=config, value=value, side=fine_side // 2, coupling=coupling,
        seeds=np.array(seeds, dtype=np.uint64), columns=np.array(COLUMNS),
        parent_sha256=np.array([digest(path) for path in paths]), log_weight_shift=0.0,
    )
    return checkpoint, coupling


def directions():
    axes = np.eye(3, dtype=int)
    for axis in axes:
        yield tuple(axis), 2
    for first, second in combinations(axes, 2):
        yield tuple(first + second), 1
        yield tuple(first - second), 1


def twice_tilt_operator(spin, side):
    result = np.empty(len(spin), dtype=int)
    for start in range(0, len(spin), 512):
        block = spin[start:start + 512].reshape(-1, side, side, side)
        total = np.zeros(len(block), dtype=int)
        for offset, factor in directions():
            disagreements = np.count_nonzero(
                block ^ np.roll(block, offset, axis=(1, 2, 3)), axis=(1, 2, 3),
            )
            total += factor * (side**3 - 2 * disagreements)
        result[start:start + len(block)] = total
    return result


def read_checkpoint(path):
    with np.load(path, allow_pickle=False) as file:
        return dict(file)


def transition(previous, next_path, strength):
    checkpoint = read_checkpoint(previous)
    side = int(checkpoint["side"])
    spin = np.unpackbits(checkpoint["config"], axis=1, bitorder="little")
    operator = twice_tilt_operator(spin, side) / 2
    exponent = strength * operator
    shift = float(exponent.max())
    tilt = np.exp(exponent - shift)
    value = checkpoint["value"]
    before = stage_statistics(value, operator, spin, side)
    value[:, :, WEIGHT] *= tilt[:, None]
    value[:, :, WEIGHT_SQUARED] *= tilt[:, None] ** 2
    value[:, :, MOMENT_START:] *= tilt[:, None, None]
    after = stage_statistics(value, operator, spin, side)

    if side > 2:
        kept = spin.reshape(-1, side, side, side)[:, ::2, ::2, ::2].reshape(len(spin), -1)
        config, inverse = distinct(np.packbits(kept, bitorder="little", axis=1))
        next_value = np.zeros((len(config), *value.shape[1:]))
        np.add.at(next_value, inverse, value)
        next_side = side // 2
    else:
        config, next_value, next_side = checkpoint["config"], value, side
    np.testing.assert_allclose(next_value.sum(axis=0), value.sum(axis=0), rtol=1e-11, atol=1e-11)
    parent_hash = digest(previous)
    write_npz(
        next_path, config=config, value=next_value, side=next_side, coupling=checkpoint["coupling"],
        seeds=checkpoint["seeds"], columns=checkpoint["columns"], parent_sha256=parent_hash,
        log_weight_shift=float(checkpoint["log_weight_shift"]) + shift, source_side=side,
        source_lambda=strength,
    )
    return {
        "input": str(previous.relative_to(RAW)), "input_sha256": parent_hash,
        "output": str(next_path.relative_to(RAW)), "output_sha256": digest(next_path),
        "side_before": side, "side_after": next_side,
        "distinct_input": len(value), "distinct_output": len(next_value),
        "lambda": strength, "log_weight_shift": shift, "before": before, "after": after,
    }


def estimate(value):
    result = {}
    count = int(value[DRAW_COUNT])
    weight = value[WEIGHT]
    weight_squared = value[WEIGHT_SQUARED]
    result["draws"] = count
    result["mass"] = float(weight)
    result["importance_ess"] = float(weight**2 / weight_squared)
    result["importance_ess_fraction"] = result["importance_ess"] / count
    total = value / weight
    moment = np.r_[1.0, total[MOMENT_START:SQUARE_START]]
    pair = [moment[mask] for group in PAIR_MASKS for mask in group]
    c, f, v = np.mean(pair), moment[15], np.mean(total[SQUARE_START:COLUMN_COUNT])
    d = f - 3 * c**2
    result.update({
        "window_C": float(c), "window_F": float(f), "window_V": float(v),
        "window_D": float(d), "window_D_pair": float(f - sum(moment[a] * moment[b] for a, b in PAIR_MASKS)),
        "window_D_over_V2": float(d / v**2),
        "window_negative_D_over_C2": float(-d / c**2) if c else None,
        "window_F_over_C2": float(f / c**2) if c else None,
        "window_moment_by_mask": moment.tolist(),
        "window_squares": total[SQUARE_START:COLUMN_COUNT].tolist(),
        "O": float(total[COLUMN_COUNT]),
    })
    if len(total) > COLUMN_COUNT + 1:
        c_spin, f_spin, f_both = total[COLUMN_COUNT + 1:]
        result.update({
            "spin_C": float(c_spin), "spin_F": float(f_spin), "spin_F_both": float(f_both),
            "spin_D": float(f_spin - 3 * c_spin**2),
        })
    return result


def stage_statistics(value, operator, spin, side):
    weight = value[:, :, WEIGHT]
    totals = [value.sum(axis=0), np.einsum("i,ir->r", operator, weight)[:, None]]
    if side == 2:
        sign = 2 * spin.astype(np.int8) - 1
        pair = [(a, b) for tetra in (TETRA, OTHER_TETRA) for a, b in combinations(tetra, 2)]
        c = np.mean([sign[:, a] * sign[:, b] for a, b in pair], axis=0)
        even, odd = [np.prod(sign[:, tetra], axis=1) for tetra in (TETRA, OTHER_TETRA)]
        totals.extend(np.einsum("i,ir->r", obs, weight)[:, None] for obs in (c, even, (even + odd) / 2))
    per_replica = np.concatenate(totals, axis=1)
    pooled = per_replica.sum(axis=0)
    result = estimate(pooled)
    replicas = [estimate(row) for row in per_replica]
    leave_one_out = [estimate(pooled - row) for row in per_replica]
    error = {}
    for key, observation in result.items():
        if key in {"draws", "mass", "importance_ess", "importance_ess_fraction"} or isinstance(observation, list):
            continue
        values = [entry[key] for entry in leave_one_out]
        if any(value is None for value in values):
            continue
        error[key] = float(np.sqrt((len(values) - 1) * np.var(values)))
    return {"pooled": result, "replica": replicas, "jackknife_se": error}


def state_orbit_representatives(spin_flip):
    mappings = []
    for permutation in permutations(range(3)):
        permuted = [
            sum(((site >> permutation[index]) & 1) << index for index in range(3))
            for site in range(8)
        ]
        mappings.extend([site ^ origin for site in permuted] for origin in range(8))
    minimum = []
    for mask in range(256):
        images = [sum(((mask >> site) & 1) << destination for site, destination in enumerate(mapping))
                  for mapping in mappings]
        if spin_flip:
            images += [image ^ 255 for image in images]
        minimum.append(min(images))
    return np.array(minimum, dtype=int)


def write_table(path, header, rows):
    with path.open("w", newline="") as file:
        writer = csv.writer(file, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def tetra_trace(directory, full, probability, pooled_probability):
    masks = np.arange(256)
    tetra_mask = [
        sum(((masks >> site) & 1) << index for index, site in enumerate(tetra))
        for tetra in (TETRA, OTHER_TETRA)
    ]
    even, odd = [np.bincount(mask, weights=probability, minlength=16) for mask in tetra_mask]
    pooled = np.bincount(tetra_mask[0], weights=pooled_probability, minlength=16)
    normalized = full / full[:, WEIGHT].sum()
    marked = np.column_stack([
        np.bincount(tetra_mask[0], weights=numerator, minlength=16)
        for numerator in normalized[:, MOMENT_START:].T
    ])
    np.testing.assert_allclose([even.sum(), odd.sum(), pooled.sum()], 1)
    path = directory / "tetra-trace.tsv"
    write_table(
        path, ("tetra_mask", "even_probability", "odd_probability", "both_probability",
               "pooled_probability", *COLUMNS[MOMENT_START:]),
        zip(range(16), even, odd, (even + odd) / 2, pooled, *marked.T),
    )
    return {"tetra_trace": str(path.relative_to(RAW)), "tetra_trace_sha256": digest(path)}


def terminal_table(checkpoint_path, directory):
    checkpoint = read_checkpoint(checkpoint_path)
    if int(checkpoint["side"]) != 2:
        raise ValueError("terminal table requires an eight-spin checkpoint")
    state = checkpoint["config"][:, 0]
    full = np.zeros((256, COLUMN_COUNT))
    full[state] = checkpoint["value"].sum(axis=1)
    raw_mass = full[:, WEIGHT]
    raw_count = full[:, DRAW_COUNT].astype(int)
    orbit = state_orbit_representatives(spin_flip=True)
    orbit_size = np.bincount(orbit, minlength=256)[orbit]
    orbit_count = np.bincount(orbit, weights=raw_count, minlength=256)[orbit].astype(int)
    orbit_mass = np.bincount(orbit, weights=raw_mass, minlength=256)[orbit]
    probability = raw_mass / raw_mass.sum()
    pooled_probability = orbit_mass / orbit_size / raw_mass.sum()
    np.testing.assert_allclose(pooled_probability.sum(), 1)
    log_probability = np.full(256, -np.inf)
    np.log(pooled_probability, where=pooled_probability > 0, out=log_probability)
    table_path = directory / "effective-table.tsv"
    write_table(
        table_path, ("mask", "orbit", "draw_count", "probability", "orbit_size", "orbit_draw_count",
                     "pooled_probability", "log_pooled_probability"),
        zip(range(256), orbit, raw_count, probability, orbit_size, orbit_count, pooled_probability, log_probability),
    )
    missing = np.unique(orbit[orbit_count == 0]).tolist()
    result = {
        "table": str(table_path.relative_to(RAW)), "table_sha256": digest(table_path),
        "observed_masks": int(np.count_nonzero(raw_count)),
        "orbit_count": len(np.unique(orbit)), "absent_orbits": missing,
        "min_draws_per_orbit": int(orbit_count.min()),
        "min_raw_probability": float(probability.min()),
        "min_pooled_probability": float(pooled_probability.min()),
        **tetra_trace(directory, full, probability, pooled_probability),
    }
    if missing or not np.all(np.isfinite(log_probability)):
        return result
    character = np.array([
        [(-1) ** ((mask & ~configuration).bit_count()) for configuration in range(256)]
        for mask in range(256)
    ])
    coefficient = character @ log_probability / 256
    monomial_orbit = state_orbit_representatives(spin_flip=False)
    np.testing.assert_allclose(coefficient, coefficient[monomial_orbit], atol=2e-14)
    odd = np.array([bool(mask.bit_count() % 2) for mask in range(256)])
    np.testing.assert_allclose(coefficient[odd], 0, atol=2e-14)
    coefficient[odd] = 0
    np.testing.assert_allclose(coefficient @ character, log_probability, atol=2e-14)
    walsh_path = directory / "effective-walsh.tsv"
    write_table(
        walsh_path, ("mask", "order", "orbit", "coefficient_log_probability"),
        [(mask, mask.bit_count(), monomial_orbit[mask], coefficient[monomial_orbit[mask]])
         for mask in range(256)],
    )
    result.update({
        "walsh": str(walsh_path.relative_to(RAW)), "walsh_sha256": digest(walsh_path),
        "max_abs_walsh_by_order": {
            order: float(max(abs(coefficient[mask]) for mask in range(256) if mask.bit_count() == order))
            for order in range(2, 9, 2)
        },
        "pair_walsh": {key: float(coefficient[mask]) for key, mask in {"axis": 3, "face": 9, "body": 129}.items()},
    })
    return result


def lambda_entry(argument):
    side, strength = argument.split("=", maxsplit=1)
    return int(side), float(strength)


def replay(args):
    directory = RAW / args.label / f"L{args.side}"
    ckpt, coupling = initial_checkpoint(directory, args.side)
    strengths = dict(args.add)
    side = args.side // 2
    expected = []
    while side >= 2:
        expected.append(side)
        side //= 2
    if args.freeze:
        if args.add:
            raise ValueError("supply either explicit additions or a freeze file")
        locked = frozen_couplings(args.freeze, args.side)
        if coupling != locked[0] or len(locked[1:]) != len(expected):
            raise ValueError(f"freeze is incomplete or disagrees with the sampled model: {args.freeze}")
        strengths = dict(zip(expected, locked[1:]))
    elif (len(strengths) != len(args.add) or any(side not in expected for side in strengths)
          or any(not np.isfinite(value) for value in strengths.values())):
        raise ValueError(f"addition sides must be unique choices from {expected}")
    for name, model in (("frozen", strengths), ("zero", {})):
        target = directory / name
        target.mkdir(exist_ok=True)
        previous = ckpt
        stages = []
        for side in expected:
            next_path = target / (f"side-{side // 2}.npz" if side > 2 else "terminal.npz")
            stages.append(transition(previous, next_path, model.get(side, 0)))
            previous = next_path
        coverage = terminal_table(previous, target)
        trace = {
            "fine_side": args.side, "weak_coupling": coupling, "model": name, "stages": stages,
            "terminal": stages[-1]["after"], "coverage": coverage,
        }
        if args.freeze:
            trace["freeze_sha256"] = digest(args.freeze)
            trace["freeze_file"] = args.freeze.name
        trace_path = target / "trace.json"
        trace_path.write_text(json.dumps(trace, indent=2, allow_nan=False) + "\n")
        terminal = trace["terminal"]["pooled"]
        print(f"L={args.side} {name}: C={terminal['spin_C']:.5f} F={terminal['spin_F']:.5f} "
              f"window_C={terminal['window_C']:.5f} window_F={terminal['window_F']:.5f} "
              f"ESS={terminal['importance_ess']:.1f} coverage={coverage['observed_masks']}/256")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    sampling = actions.add_parser("sample")
    sampling.add_argument("side", type=int, choices=(4, 8, 16, 32))
    sampling.add_argument("coupling", type=float, nargs="?")
    sampling.add_argument("--freeze", type=Path)
    sampling.add_argument("--replicas", type=int, default=8)
    sampling.add_argument("--burn", type=int, default=512)
    sampling.add_argument("--kept", type=int, default=4096)
    sampling.add_argument("--jobs", type=int, choices=(1, 2), default=2)
    sampling.add_argument("--label", default="weak")
    replaying = actions.add_parser("replay")
    replaying.add_argument("side", type=int, choices=(4, 8, 16, 32))
    replaying.add_argument("--label", default="weak")
    replaying.add_argument("--add", action="append", type=lambda_entry, default=[])
    replaying.add_argument("--freeze", type=Path)
    args = parser.parse_args()
    {"sample": sample, "replay": replay}[args.action](args)


if __name__ == "__main__":
    main()
