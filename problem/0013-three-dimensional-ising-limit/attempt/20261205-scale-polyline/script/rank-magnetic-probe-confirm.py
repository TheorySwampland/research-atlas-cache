# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Fixed fresh confirmation of the original two-stage full-width-four path."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
PATH_RUNNER = runpy.run_path(str(HERE / "rank-magnetic-probe-path.py"))
RAW = PATH_RUNNER["RAW"]
OUT = HERE.parent / "output" / "rank-magnetic-probe-confirm-result.json"
PLAN = HERE.parent / "output" / "rank-magnetic-probe-confirm-plan.json"
PHASE = "confirm2560-full4-v1"
REPLICAS = 32
KEPT = 80
T95 = 2.0395134463964077
GROUPS = ("K0_over_V2", "K1_over_V2", "K2_over_V2",
          "K1_minus_K0_over_V2", "K2_minus_K1_over_V2", "K2_minus_K0_over_V2",
          "K1_over_K0_minus_one", "K2_over_K1_minus_one", "K2_over_K0_minus_one")


def frozen_plan():
    previous_path = HERE.parent / "output" / "rank-magnetic-probe-path-result.json"
    old = json.loads(previous_path.read_text())["cases"]["L16-full4"]
    pilot = []
    for meta in old["pilot_files"]:
        with np.load(RAW / meta["file"], allow_pickle=False) as data:
            pilot.append((data["rows"], meta))
    first, second, _ = PATH_RUNNER["infer_direction"](pilot)
    if [2*first-1, 2*second-1] != old["pilot_stage_signs"] or (first, second) != (1, 1):
        raise ArithmeticError("could not recover the pre-fixed pilot signs")
    files = [{"file": meta["file"], "sha256": sha256((RAW/meta["file"]).read_bytes()).hexdigest()}
             for _, meta in pilot]
    plan = {
        "phase": PHASE,
        "side": 16,
        "boundary": "torus",
        "beta": 0.221654626,
        "inner_law": "Original fixed-amplitude free rank law in each independent width-four core.",
        "amplitude_chain": {"replicas": REPLICAS, "burn": 768, "kept": KEPT},
        "production_baseline_draws_per_amplitude": 4,
        "threshold_rule": "Same as the existing full4 path. Three ordinary proposals set the first median, then three independently selected actual first-stage proposals set the second median. Both medians have floor one.",
        "sign_rule": "Upward at both stages as fixed by the previous independent four-chain pilot.",
        "pilot_raw_sha256": files,
        "native_variance_value": old["native_variance_value"],
        "primary": "Fresh-only paired K2−K0 divided by the same original variance V squared.",
        "interval": "Whole-chain delete-one jackknife standard error and two-sided Student t interval with 31 degrees of freedom.",
        "stopping": "Publish the fresh-only result after all 32 fixed chains are complete.",
    }
    if PLAN.exists():
        if json.loads(PLAN.read_text()) != plan:
            raise ValueError("saved fixed plan changed")
    else:
        PLAN.write_text(json.dumps(plan, indent=2) + "\n")
    return plan


def loaded(index):
    match = sorted(RAW.glob(f"L16-full4-{PHASE}-{index:02}-{KEPT}-*.npz"))
    if not match:
        return None
    records = []
    for name in match:
        with np.load(name, allow_pickle=False) as data:
            rows = data["rows"]
            meta = json.loads(data["metadata"].item())
        if rows.shape != (KEPT, PATH_RUNNER["N_FIELDS"]) or not np.isfinite(rows).all() or np.any(rows < 0):
            raise ArithmeticError(f"invalid raw chain {name}")
        records.append((rows, meta))
    for rows, _ in records[1:]:
        np.testing.assert_array_equal(rows, records[0][0])
    return records[0]


def save_results(plan):
    all_rows = [loaded(i) for i in range(REPLICAS)]
    if any(row is None for row in all_rows):
        print(f"Completed {sum(row is not None for row in all_rows)}/{REPLICAS} fixed chains", flush=True)
        return
    comparison = set()
    own = {meta["file"] for _, meta in all_rows}
    prior_probe = RAW.parent / "rank-magnetic-probe"
    for folder in (RAW, prior_probe):
        for f in folder.glob("L*.npz"):
            if f.name in own or PHASE in f.name:
                continue
            with np.load(f, allow_pickle=False) as r:
                comparison.update(json.loads(r["metadata"].item())["seeds"])
    for _, meta in all_rows:
        seeds = set(meta["seeds"])
        if len(seeds) != 6 or comparison.intersection(seeds):
            raise ArithmeticError("confirmation random streams overlap")
        comparison.update(seeds)
    row = np.stack([draws.mean(axis=0) for draws, _ in all_rows])
    metric = PATH_RUNNER["metrics"]
    args = (1, 1, plan["native_variance_value"])
    estimates = metric(row, *args)
    delete = np.array([list(metric(np.delete(row, i, axis=0), *args).values()) for i in range(len(row))])
    errors = np.sqrt((len(row)-1)*np.mean((delete-delete.mean(axis=0))**2, axis=0))
    out = {
        "plan": plan,
        "fresh_raw_chains": [meta for _, meta in all_rows],
        "engine_digests": sorted({Path(meta["file"]).stem.rsplit("-", 1)[-1] for _, meta in all_rows}),
        "exact_engine_replay": "rank-magnetic-probe-circuit-check.json",
        "maximum_exact_cftp_horizon": int(max(np.max(draws[:, 20]) for draws, _ in all_rows)),
        "proposal_weight_ESS": 4*REPLICAS*KEPT*estimates["source_weight_ess_fraction"],
        "chain_weight_ESS": float(row[:, 0].sum()**2 / (row[:, 0]**2).sum()),
        "identity_proposal_weight_ESS": 4*REPLICAS*KEPT*estimates["identity_weight_ess_fraction"],
        "ESS_definition": "Kish effective counts from baseline proposal weights and aggregated chain weights. Chain autocorrelation enters the jackknife uncertainty.",
        "estimates": {
            name: {"value": float(v), "se": float(e),
                   **({"ci95": [float(v-T95*e), float(v+T95*e)]} if name in GROUPS else {})}
            for (name, v), e in zip(estimates.items(), errors)
        },
    }
    OUT.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out["estimates"], indent=2), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--stop", type=int, default=REPLICAS)
    parser.add_argument("--engine", choices=("reference", "circuit"), default="reference")
    args = parser.parse_args()
    if not 1 <= args.workers <= 4 or not 0 <= args.start < args.stop <= REPLICAS:
        raise ValueError("invalid worker count or work partition")
    plan = frozen_plan()
    if args.engine == "circuit":
        binary, digest = runpy.run_path(str(HERE / "rank-magnetic-probe-circuit.py"))["build"]()
    else:
        binary, digest = PATH_RUNNER["build"]()
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        jobs = [workers.submit(PATH_RUNNER["chain"], binary, digest, 16, "full4", PHASE, i, KEPT)
                for i in range(args.start, args.stop) if loaded(i) is None]
        for job in jobs:
            job.result()
    save_results(plan)


if __name__ == "__main__":
    main()
