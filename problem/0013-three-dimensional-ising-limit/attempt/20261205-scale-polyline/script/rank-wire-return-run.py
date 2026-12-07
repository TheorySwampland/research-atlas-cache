# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Measure stopped native-current return bounds with tip-conditional auxiliary pools."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from math import hypot
from pathlib import Path
import subprocess
from time import monotonic

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "rank-wire-return"
FORMAT = "rank-wire-return/1"
SETTINGS = {"periodic": {16: (8,2048,768), 32: (6,1536,512), 48: (8,2048,1024)},
            "free": {32: (8,2048,1024)}}
SEED_ORDER = ("near_FK", "aux_FK_0", "aux_FK_1", "near_current", "aux_draw_and_current", "switch_units")
ARMS = ("stopped", "empty")
PREFIX = ("near_accepted", "near_FK_far_connected_diagnostic", "tip", "prefix_length",
          "queried_edges", "residual_yY_connected", "unmasked_near_yY_connected", "near_odd_edges")
RECORD = ("tag_Y", "E", "parity_only_E", "spine_avoids_h", "E_and_spine_avoids_h",
          "tag_Y_and_spine_avoids_h", "E_and_reverse_fails", "E_and_reverse_tag_Y")
COLUMNS = (*PREFIX, *(f"{arm}_pool_{j}_{field}" for arm in ARMS for j in (0,1) for field in RECORD))
IDX = {name: i for i,name in enumerate(COLUMNS)}
NATIVE = ("G_near", "G_far", "G_axial_image", "G_transverse_image_2", "G_transverse_image_3")
NATIVE_COLUMNS = ("read_native_translation", *NATIVE)
NATIVE_DISPLACEMENTS = dict(zip(NATIVE,((4,0,0),(8,0,0),(24,0,0),(8,24,0),(8,0,24))))
BENCHMARK = 2**(-1.5)


def build():
    cpp, fk = (HERE / name for name in ("rank-wire-return.cpp", "current-geometry-sampler.cpp"))
    digest = sha256(cpp.read_bytes()+fk.read_bytes()).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-wire-return"
    if not binary.exists():
        needle = "    std::vector<int> tree;\n    std::vector<int> non_tree;"
        source = fk.read_text()
        if source.count(needle) != 1:
            raise ValueError("could not isolate the FK root accessor insertion point")
        accessor = "    bool connected(int a, int b) const { return root_of[a] == root_of[b]; }\n\n"
        (folder / "rank-wire-return-fk.inc").write_text(source.replace(needle,accessor+needle))
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++", "-O3", "-std=c++20", "-Wall", "-Wextra", "-Wpedantic",
                        "-I", str(folder), str(cpp), "-o", str(pending)], check=True)
        pending.replace(binary)
    subprocess.run([binary,"--self-test"],check=True)
    return binary, digest


def chain(binary, boundary, side, group, burn, kept, pool_size):
    label = f"L{side}" if boundary == "periodic" else f"L{side}-free"
    stem = binary.parent / f"{label}-holdout-{group:02d}-b{burn}-n{kept}-p{pool_size}"
    data_path, tip_path = stem.with_suffix(".bin"), stem.with_suffix(".tip")
    key = f"{FORMAT}:{side}" if boundary == "periodic" else f"{FORMAT}:free:{side}"
    seeds = [int.from_bytes(sha256(f"{key}:{group}:{i}".encode()).digest()[:8], "big")
             for i in range(len(SEED_ORDER))]
    timing = stem.with_suffix(".timing.json")
    seconds = json.loads(timing.read_text())["wall_seconds"] if timing.is_file() else None
    if not (data_path.exists() and tip_path.exists()):
        pending, pending_tip = stem.with_suffix(".bin.pending"), stem.with_suffix(".tip.pending")
        started = monotonic()
        subprocess.run([str(arg) for arg in (binary,side,burn,kept,pool_size,1,pending,pending_tip,*seeds,boundary)],check=True)
        seconds = monotonic()-started
        pending.replace(data_path)
        pending_tip.replace(tip_path)
        timing.write_text(json.dumps({"wall_seconds": seconds})+"\n")
    columns = (*COLUMNS,*NATIVE_COLUMNS) if side == 48 else COLUMNS
    sample = np.fromfile(data_path,dtype="=f8").reshape(kept,len(columns))
    tips = np.loadtxt(tip_path,dtype=int,ndmin=2)
    accepted = sample[:,IDX["near_accepted"]] == 1
    radius = 1 if side == 16 else 2
    if (tips.shape != ((2*radius+1)**3-(2*radius-1)**3+1,8)
            or np.any(tips[:,4:] > pool_size) or np.any(tips[:,4:] < 0)
            or np.any(tips[:,4:].reshape(-1,2,2).sum(axis=2) == 0)
            or not np.isfinite(sample).all() or not np.all(sample[~accepted,2] == -1)
            or np.any(sample[accepted,2] <= 0) or np.any(sample[accepted,2] >= len(tips))):
        raise ValueError(f"invalid raw current or auxiliary pool data at {stem}")
    if side == 48:
        read = np.arange(kept)%8 == 0
        translation = sample[:,len(COLUMNS):]
        if (not np.array_equal(read,translation[:,0]) or np.any(translation < 0) or np.any(translation > 1)
                or np.any(translation[~read,1:] != 0)):
            raise ValueError(f"invalid unconditioned translation reads at {stem}")
    conditional = sample[accepted]
    for arm in ARMS:
        for pool in (0,1):
            head = f"{arm}_pool_{pool}_"
            tag,event,parity,avoids,both,strict,correction,reverse_tag = (
                conditional[:,IDX[head+field]] for field in RECORD)
            if (np.any(parity > event) or np.any(both != event*avoids) or np.any(strict != tag*avoids)
                    or np.any(strict > event) or np.any(correction > event) or np.any(reverse_tag > event)
                    or (arm == "empty" and (np.any(avoids != 1) or np.any(tag > parity)))):
                raise ValueError(f"pointwise current event check failed at {stem}")
    return sample, tips, {"current_rows": str(data_path.relative_to(OUTPUT)),
                          "auxiliary_pool_tip_counts": str(tip_path.relative_to(OUTPUT)), "seeds": seeds,
                          "wall_seconds_if_new": seconds}


def moments(data, tips):
    near = data[:,0] == 1
    sample = data[near]
    result = {
        "attempted": len(data), "accepted": len(sample),
        "unmasked_near_yY": sample[:,6].sum(), "stopped_near_yY": sample[:,5].sum(),
        "prefix_length": sample[:,3].sum(), "queried_edges": sample[:,4].sum(),
    }
    if data.shape[1] > len(COLUMNS):
        result.update(dict(zip(NATIVE_COLUMNS,data[:,len(COLUMNS):].sum(axis=0))))
    for arm in ARMS:
        tip = sample[:,2].astype(int) if arm == "stopped" else np.zeros(len(sample),dtype=int)
        for pool in (0,1):
            prefix = f"{arm}_pool_{pool}_"
            q = {field: sample[:,IDX[prefix+field]] for field in RECORD}
            fields = q | {
                "E_and_tag_Y": q["E"]*q["tag_Y"],
                "reverse_fails_and_tag_Y": q["E_and_reverse_fails"]*q["tag_Y"],
                "expected_tag_Y": tips[tip,5+2*pool]/tips[tip,4+2*pool:6+2*pool].sum(axis=1),
            }
            result.update({prefix+name: values.sum() for name,values in fields.items()})
    return result


def statistic(sums):
    n = sums["accepted"]
    def probability(k):
        return sums[k]/n

    result = {"near_acceptance_probability": n/sums["attempted"],
              "mean_prefix_odd_edges": probability("prefix_length"),
              "mean_queried_edges_including_even": probability("queried_edges"),
              "stopped_near_tail_already_connects_yY": probability("stopped_near_yY"),
              "unmasked_near_current_already_connects_yY": probability("unmasked_near_yY")}
    if "read_native_translation" in sums:
        means = {name: sums[name]/sums["read_native_translation"] for name in NATIVE}
        image_sum = sum(means[name] for name in NATIVE[2:])
        result.update(means)
        result.update({"G_far_over_G_near": means["G_far"]/means["G_near"],
                       "three_images_sum": image_sum,
                       "three_images_sum_over_G_near": image_sum/means["G_near"],
                       "three_images_sum_over_G_far": image_sum/means["G_far"]})
    for arm in ARMS:
        def avg(field):
            return (probability(f"{arm}_pool_0_{field}")+probability(f"{arm}_pool_1_{field}"))/2

        tag, event, event_far = (avg(field) for field in ("tag_Y","E","E_and_tag_Y"))
        correction, correction_far = (avg(field) for field in ("E_and_reverse_fails","reverse_fails_and_tag_Y"))
        group = {
            "C1": event, "C2": event+correction, "C2_minus_C1": correction,
            "C1_minus_benchmark": event-BENCHMARK, "C2_minus_benchmark": event+correction-BENCHMARK,
            "far_tag_probability": tag,
            "far_tag_probability_expected_under_empirical_pool_mixture": avg("expected_tag_Y"),
            "E_and_far_tag": event_far, "E_and_near_tag": event-event_far,
            "E_given_far_tag": event_far/tag,
            "E_given_near_tag": (event-event_far)/(1-tag),
            "reverse_failure_given_forward_success": correction/event,
            "C2_correction_from_far_tag": correction_far,
            "C2_correction_from_near_tag": correction-correction_far,
            "parity_only_E_probability": avg("parity_only_E"),
            "aux_spine_avoids_h_probability": avg("spine_avoids_h"),
            "E_and_aux_spine_avoids_h_probability": avg("E_and_spine_avoids_h"),
            "far_tag_and_aux_spine_avoids_h_probability": avg("tag_Y_and_spine_avoids_h"),
        }
        for pool in (0,1):
            estimate = probability(f"{arm}_pool_{pool}_E")
            group[f"C1_forward_pool_{pool}"] = estimate
            group[f"C2_forward_pool_{pool}"] = estimate + probability(f"{arm}_pool_{pool}_E_and_reverse_fails")
        group["C1_forward_pool_0_minus_1"] = group["C1_forward_pool_0"]-group["C1_forward_pool_1"]
        group["C2_forward_pool_0_minus_1"] = group["C2_forward_pool_0"]-group["C2_forward_pool_1"]
        result.update({f"{arm}_{name}": value for name,value in group.items()})
    for name in ("C1","C2","C2_minus_C1"):
        result[f"stopped_minus_empty_{name}"] = result[f"stopped_{name}"]-result[f"empty_{name}"]
    return result


def summarize(boundary, side, jobs, settings, burn):
    rows, tips, raw = zip(*jobs)
    n_chains, kept, pool_size = settings
    chain_means = [moments(sample, info) for sample,info in zip(rows,tips)]
    names = list(chain_means[0])
    stack = np.asarray([[group[name] for name in names] for group in chain_means])
    totals = stack.sum(axis=0)
    estimate = statistic(dict(zip(names,totals)))
    leave_one = np.asarray([list(statistic(dict(zip(names,totals-row))).values()) for row in stack])
    errors = np.sqrt((n_chains-1)*leave_one.var(axis=0))
    result = {name: {"value": float(value), "chain_se": float(error)}
              for (name,value),error in zip(estimate.items(),errors)}
    occupancy = sum(np.bincount(sample[sample[:,0] == 1,2].astype(int),minlength=len(tips[0])) for sample in rows)
    candidates = np.stack([info[:,4:].reshape(-1,2,2) for info in tips])
    ell, center = (2 if side == 16 else 4), (side-1)//2
    if boundary == "periodic":
        x, y, Y = [0,0,0], [ell,0,0], [2*ell,0,0]
        faces = None
    else:
        x, y, Y = [center-ell,center,center], [center,center,center], [center+ell,center,center]
        faces = [[x[0],side-1-Y[0]], [center,side-1-center], [center,side-1-center]]
    return {
        "L": side, "ell": ell, "x": x, "y": y, "Y": Y,
        "marked_segment_padding_bonds_to_negative_positive_faces_by_axis": faces,
        "stopping_radius": ell//2, "burn_before_every_FK_chain": burn,
        "independent_near_and_two_aux_pool_groups": n_chains, "near_sweeps_per_group": kept,
        "auxiliary_FK_graphs_per_pool": pool_size, "near_proposed": int(totals[0]), "near_accepted": int(totals[1]),
        "conditional_forward_draws_per_arm": int(2*totals[1]),
        "raw": list(raw),
        "pool_support": {
            "minimum_candidates_across_all_tips_and_pools": int(candidates.sum(axis=3).min()),
            "minimum_candidates_at_any_tip_by_tag_y_Y": candidates.min(axis=(0,1,2)).tolist(),
            "number_of_tips_visited": int(np.count_nonzero(occupancy)),
            "near_tip_counts_and_total_candidates": [
                {"tip": tips[0][i,1:4].tolist(), "visits": int(n),
                 "candidate_pairs_in_all_pools_by_tag_y_Y": candidates[:,i,:,:].sum(axis=(0,1)).tolist()}
                for i,n in enumerate(occupancy)
            ],
        },
        "estimates": result,
        "per_group": [{key: float(item) for key,item in statistic(group).items()
                       if (key.startswith("stopped_C") or key in ("empty_C1","empty_C2"))} for group in chain_means],
        **({"unconditioned_translation_FK_draws": int(sum(group["read_native_translation"] for group in chain_means)),
            "unconditioned_translation_displacements": NATIVE_DISPLACEMENTS} if side == 48 else {}),
    }


def independent_periodic_reference(case, reference_side, difference_label):
    path = OUTPUT / "rank-wire-return-result.json"
    if not path.is_file():
        return None
    periodic = next((row for row in json.loads(path.read_text())["cases"] if row["L"] == reference_side), None)
    if periodic is None:
        return None
    comparisons = {}
    for arm in ARMS:
        for measure in ("C1","C2","C2_minus_C1"):
            key = f"{arm}_{measure}"
            current, torus = case["estimates"][key], periodic["estimates"][key]
            comparisons[key] = {"value": current["value"]-torus["value"],
                                "independent_chain_se": hypot(current["chain_se"],torus["chain_se"])}
    return {"periodic_report": path.name, "reference_L": reference_side, difference_label: comparisons}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--boundary", choices=SETTINGS, default="periodic")
    parser.add_argument("--side", type=int, choices=(16,32,48), action="append")
    parser.add_argument("--burn", type=int, default=512)
    parser.add_argument("--workers", type=int, choices=(1,2), default=2)
    parser.add_argument("--output", type=Path)
    options = parser.parse_args()
    settings = SETTINGS[options.boundary]
    sides = options.side or ([16,32] if options.boundary == "periodic" else [32])
    if (len(set(sides)) != len(sides) or options.burn < 0 or any(side not in settings for side in sides)
            or (48 in sides and len(sides) > 1)):
        parser.error("invalid current sampling settings")
    extended = sides == [48]
    if options.output is None:
        stem = "rank-wire-return-periodic-L48" if extended else (
            "rank-wire-return" if options.boundary == "periodic" else "rank-wire-return-free")
        options.output = OUTPUT / f"{stem}-result.json"
    binary, digest = build()
    cases = {side: [None]*settings[side][0] for side in sides}
    started = monotonic()
    with ThreadPoolExecutor(max_workers=options.workers) as executor:
        tasks = {executor.submit(chain,binary,options.boundary,side,i,options.burn,kept,pool): (side,i)
                 for side in sides for n,kept,pool in (settings[side],) for i in range(n)}
        for task in as_completed(tasks):
            side,i = tasks[task]
            cases[side][i] = task.result()
            print(f"L{side} {options.boundary} wire return group {i:02d} complete",flush=True)
    elapsed = monotonic()-started
    run_meta = binary.parent / "L48-execution-meta.json"
    worker_count = options.workers
    if extended and options.burn == 512 and run_meta.is_file():
        saved = json.loads(run_meta.read_text())
        elapsed, worker_count = saved["wall_seconds"], saved["workers"]
    summary = [summarize(options.boundary,side,cases[side],settings[side],options.burn) for side in sides]
    report = {
        "format": FORMAT, "source_digest": digest, "beta": 0.221654626,
        "boundary": "three-dimensional torus" if options.boundary == "periodic" else "free cubic boundary",
        "workers": worker_count, "pool_and_sample_wall_seconds": elapsed,
        "benchmark": BENCHMARK,
        "raw_binary_layout": {"dtype": "native-endian IEEE 754 binary64",
                              "columns": (*COLUMNS,*NATIVE_COLUMNS) if extended else COLUMNS, "seed_order": SEED_ORDER},
        "current": "Generate an ordinary native FK graph by Swendsen–Wang sweeps and condition on connectivity of the desired source pair. On its spanning forest and independent cycle bits use the uniform source-pair parity. Sample positive even current support with independent probability 1−sech(beta), given parity, on all physical even edges. The source-pair current is the resulting parity plus that positive even support; multiplicities are sampled lazily only if a switch needs them.",
        "stopping": "The near pair is x,y. Starting at x, query unqueried edges in fixed local order +e1,−e1,+e2,−e2,+e3,−e3. Follow the first odd edge and stop on the first vertex z at the designated infinity radius. Remove all queried edges from both currents when evaluating connectivity in the common domain D. The independent empty-history calculation shares the same near current, takes z=x and D=H, and draws its own auxiliary.",
        "pool_conditioning": "On each chain group, two separately burned independent auxiliary FK chains supply two pools. For each stopped tip and forward pool, sample uniformly from the eligible (graph,T) pairs with T in {y,Y} and z connected to T. This implements a per-tip conditional approximation to the native correlation mixture. The finite auxiliary pools are reused for several prefixes only within their own group. Rejected pairs are counted in the pool denominators and never reweight prefixes.",
        "bounds": "C1 is the probability of y↔Y in the union on common D edges. On a successful forward draw use a deterministic BFS path for switching. Draw independent Poisson weights conditional on each edge's zero, odd or positive even class and transfer one uniformly chosen unit on each BFS edge to the other current. Test the resulting far tail with a fresh auxiliary draw from the other independent pool at the same tip. C2=C1+P(forward success and reverse failure). The native comparison concerns the ideal conditional laws. The finite-pool computation estimates their lower bounds without drawing a native far current.",
        "diagnostic": "The individually selected auxiliary odd spine uses the same fixed local scan before masking. The avoiding-spine figures test whether this particular spine used any near-query edge. The auxiliary hard pin is omitted from the common-edge connection check.",
        "uncertainty": "Delete one whole group of the near chain and both auxiliary FK pools. The reported standard errors retain the common prefix, tag, switch, and reciprocal-pool dependence. Stationary-chain and finite empirical-conditioning errors limit these finite-run estimates; the pool comparison reports a sensitivity check.",
        "cases": summary,
    }
    if options.boundary == "free":
        report["independent_boundary_comparison"] = [
            independent_periodic_reference(case,case["L"],"free_minus_periodic_same_size") for case in summary]
    if extended:
        report["independent_period_comparison"] = independent_periodic_reference(
            summary[0],32,"period_48_minus_32_at_ell_4")
        report["native_translation"] = (
            "Average the same unconditioned native FK graph over all translations every eighth near sweep. "
            "The y-centered quarter-period reflection diagnostics use the three displacements recorded in the case. "
            "Their sum and the native far/near ratio use chain-paired native graph means.")
    pending = options.output.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(options.output)


if __name__ == "__main__":
    main()
