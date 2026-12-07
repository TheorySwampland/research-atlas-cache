# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Split the archived exterior loss into FK reconnection and exterior reweighting."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from importlib import import_module
import json
from time import monotonic

import numpy as np


replay = import_module("native-root-overlap-four-red-distance-run")
product = import_module("native-root-overlap-four-product-gate-run")
base, OUTPUT = replay.base, replay.OUTPUT
DESTINATION = OUTPUT/"native-root-overlap-four-reweight-result.json"
MASKS = replay.MASKS
DIRECT = tuple(f"{measure}_{mask}" for measure in ("I_ext", "I_full", "I_D") for mask in MASKS) + ("I_full_unrestricted",)


def referenced_scores(report, group, old, fields):
    columns = report["raw_columns"]
    raw = np.fromfile(OUTPUT/group["raw"], dtype="=f8").reshape(*old.shape[:-1], len(columns))
    if not np.array_equal(raw[..., :8], old[..., :8]):
        raise ValueError("the archived report used a different red or blue draw")
    return (raw[..., [columns.index(field) for field in fields]],
            raw[..., [columns.index(f"{field}_mean_variance") for field in fields]])


def verify_unweighted_blue(L, group, kept, source, old, unrestricted):
    draws = old[..., :5].astype(int)
    if not np.array_equal(draws[..., 2], np.broadcast_to(np.arange(1, 4)[:, None], draws.shape[:2])):
        raise ValueError("the original plan's red-pair blocks changed")
    for j, pairing in enumerate(draws, 1):
        rng = np.random.default_rng(base.seed(L, group, f"unweighted-blue-for-{j}"))
        for red_chain, _, _, blue_chain, blue_draw in pairing:
            expected = rng.choice([i for i in range(3) if i!=red_chain]), rng.integers(kept)
            if expected!=(blue_chain, blue_draw):
                raise ValueError("the ordinary blue draw did not match the original uniform plan")

    archived = np.array([np.fromfile(OUTPUT/c["data"], dtype="=f8").reshape(kept, -1)[:, :7] for c in source["chains"]])
    expected = archived[draws[..., 3], draws[..., 4], np.array(base.BLUE)[:, None]]
    if not np.allclose(unrestricted, expected, rtol=2e-13, atol=2e-14):
        raise ValueError("the blue FK covariance did not match the original ordinary SW frame")
    return float(np.max(np.abs(unrestricted-expected)))


def measure(binary, L, archive, source, prior, physical_ref, product_ref):
    start = monotonic()
    group, reports = prior["group"], prior["reports_per_pair"]
    raw, scores, _, old = replay.replay_archived_rows(binary, L, archive, source, prior, 0, 0, len(DIRECT), variance=False)
    max_error = verify_unweighted_blue(L, group, archive["retained_per_chain"], source, old, scores[..., -1])
    I_ext, I_full, I_D = (scores[..., i:i+2] for i in (0, 2, 4))
    if (not np.isfinite(scores).all() or np.any(scores<0) or np.any(I_full<I_ext-2e-13) or
            np.any(scores[..., 1:6:2]>scores[..., :6:2]+2e-13)):
        raise ValueError("ordinary FK scores failed a pointwise positivity or nesting identity")

    physical, physical_group = physical_ref
    gate, gate_group = product_ref
    full, full_var = referenced_scores(physical, physical_group, old, tuple(f"{mask}_full" for mask in MASKS))
    lower, gate_var = referenced_scores(gate, gate_group, old, tuple(f"independent_{mask}" for mask in MASKS))
    if not np.allclose(full[..., 0], old[..., 9], rtol=2e-13, atol=2e-14):
        raise ValueError("the same-mask complete physical loss did not match the original overlap readout")
    A = np.maximum(0., I_full-I_ext)
    B = full-A
    B_raw = I_ext-I_D
    fields = {"A": A, "B": B, "B_raw": B_raw, "B_minus_B_raw": B-B_raw, "A_minus_B": A-B,
              "A_minus_independent_gate": A-lower, "full": full, "independent_gate": lower,
              "full_raw": I_full-I_D, "I_ext": I_ext, "I_full": I_full, "I_D": I_D}
    within = {"B": full_var, "B_minus_B_raw": full_var, "A_minus_B": full_var, "full": full_var,
              "A_minus_independent_gate": gate_var, "independent_gate": gate_var}
    averages, variances = {}, {}
    for k, field in fields.items():
        values = field.mean(axis=1)
        errors = within[k].sum(axis=1)/reports**2 if k in within else np.zeros_like(values)
        for j, mask in enumerate(MASKS):
            averages[f"{k}_{mask}"] = values[:, j].tolist()
            variances[f"{k}_{mask}"] = errors[:, j].tolist()
    return {"group": group, "reports_per_pair": reports, "plan": prior["plan"],
            "prior_raw": prior["raw"], "raw": str(raw.relative_to(OUTPUT)),
            "physical_raw": physical_group["raw"], "independent_gate_raw": gate_group["raw"],
            "max_unrestricted_blue_archive_error": max_error,
            "scores_by_pair": averages, "recolor_variance_by_pair": variances, "elapsed_seconds": monotonic()-start}


def summarize(rows, prior_case):
    result = replay.summarize_with_archive(rows, prior_case)
    points, deleted = result["estimates"], result["leave_one_group_out"]
    W = points["W"]
    values, omissions = {mask: {} for mask in MASKS}, []
    for key in rows[0]["scores_by_pair"]:
        mask = next(mask for mask in MASKS if key.endswith(f"_{mask}"))
        label = key.removesuffix(f"_{mask}")
        ratio = f"{key}_over_W"
        value = points[ratio]
        values[mask][label] = {"scaled": {**points[f"{key}_linear_K_lower_over_W"],
                                          "conditional_resampling_se": 2*value["conditional_recolor_se"]/3},
                               "unscaled_sum": replay.jackknife(value["value"]*W["value"], (p[ratio]*p["W"] for p in deleted)),
                               "scaled_by_pair": [{k: 2*v/3 for k, v in points[f"{ratio}_pair_0{i}"].items()}
                                                  for i in (1, 2, 3)]}
    for p in deleted:
        omissions.append({"W": p["W"], **{k: 2*p[f"{k}_over_W"]/3 for k in rows[0]["scores_by_pair"]}})
    return {"R": prior_case["R"], "L": prior_case["L"], "W": W, "estimates": values, "groups": rows,
            "leave_one_group_out": omissions}


def main(workers):
    paths = (base.ARCHIVE, base.DESTINATION, replay.DESTINATION, product.DESTINATION)
    archive, saved, physical, gate = (json.loads(path.read_text()) for path in paths)
    prior_cases = {c["L"]: c for c in saved["cases"]}
    archive_cases = {c["L"]: c for c in archive["cases"]}
    physical_groups, gate_groups = ({(c["L"], g["group"]): (p, g) for c in p["cases"] for g in c["groups"]}
                                    for p in (physical, gate))
    if sorted(prior_cases)!=list(base.SIZES) or any(len(c["raw"])!=4 for c in prior_cases.values()):
        raise ValueError("expected the original four separated-window groups per size")
    first_data = OUTPUT/archive["cases"][0]["raw"][0]["chains"][0]["data"]
    binary, digest = base.build(first_data.parent, reweight=True)
    start = monotonic()
    cases, groups = {}, {}

    def write_report():
        report = {"format": "native-root-overlap-four-reweight/1", "source_digest": digest,
                  "elapsed_seconds": monotonic()-start, "archives": [path.name for path in paths],
                  "law": "Replay the original red pair, odd root and the ordinary blue frame. The blue SW chain is chosen uniformly from the two chains other than the red chain, and the blue slot uniformly from the retained slots, with the saved independent blue draw generator. Verify every choice and the unmasked covariance of each blue graph against the original archive.",
                  "score": "Read I_ext on the ordinary blue H-FK frame restricted to edges with both endpoints outside S, I_full on that same frame with all original open edges, and I_D on the original red frame restricted to the exterior. Use the two complementary passive windows restricted to outside S or distance at least two from S. A=I_full-I_ext. B subtracts A from the previously measured full physical loss using the same reports and same masks. B_raw=I_ext-I_D. The independent gate lower bound comes from the original independent tanh(J) gate replay.",
                  "normalization": "Scaled entries multiply the original group mean G_H(0,i) by each group's mean mixed score, average over the four original groups, sum the three pairings, divide by the archived W, and multiply by two thirds. Unscaled sums omit the last two factors.",
                  "uncertainty": "All scaled estimates and differences use paired four-group delete-one standard errors with W recomputed within each deletion. Conditional resampling errors retain the original red and blue reports and use the archived recolor or gate variance.",
                  "raw_columns": [*saved["raw_head"], *DIRECT], "cases": [cases[L] for L in sorted(cases)]}
        pending = DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
        pending.replace(DESTINATION)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs = {}
        for L, case in sorted(prior_cases.items()):
            archived_groups = {g["group"]: g for g in archive_cases[L]["raw"]}
            for row in case["raw"]:
                group = row["group"]
                jobs[pool.submit(measure, binary, L, archive, archived_groups[group], row,
                                 physical_groups[L, group], gate_groups[L, group])] = L
        for job in as_completed(jobs):
            row, L = job.result(), jobs[job]
            groups.setdefault(L, {})[row["group"]] = row
            print(f"R{L//2} group {row['group']} verified in {row['elapsed_seconds']:.1f}s", flush=True)
            if len(groups[L])==4:
                rows = [groups[L][r["group"]] for r in prior_cases[L]["raw"]]
                cases[L] = summarize(rows, prior_cases[L])
                write_report()
                for mask, estimates in cases[L]["estimates"].items():
                    print(f"R{L//2} {mask} " + " ".join(f"{k}={estimates[k]['scaled']['value']:.6f}±{estimates[k]['scaled']['group_se']:.6f}"
                                                        for k in ("A", "B", "B_raw", "A_minus_independent_gate")), flush=True)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=4)
    main(parser.parse_args().workers)
