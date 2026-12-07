# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Test ordered future-contact lower kernels on the fixed four magnetic windows."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "rank-halo"
FORMAT = "rank-halo/1"
PATH_RUN = runpy.run_path(str(HERE / "rank-window-path-run.py"))
MODELS = ("independent", "static_square", "ordered_square", "halo", "native")
WIDTHS = (2, 4, 8, 16, 32)
MODIFIED = ("ordered_square", "halo")
SEED_ORDER = ("native_0", "native_1", "native_2", "native_3", "open_edge", "dyadic_order", "local_future")
STAGE_FIELDS = (
    "eligible_edges", "ordered_total_a", "halo_total_a", "ordered_a_on_unconnected", "halo_a_on_unconnected",
    "ordered_unconnected_with_positive_a", "halo_unconnected_with_positive_a",
    "ordered_extra_open", "halo_extra_open", "ordered_extra_connects", "halo_extra_connects",
    "ordered_extra_live_connects", "halo_extra_live_connects", "halo_proposed", "halo_accepted",
)
FIELDS = (
    *(f"{model}_{field}" for field in ("x", "open_edges", "rank") for model in MODELS),
    *(f"{model}_width_{w}_x" for model in MODIFIED for w in WIDTHS),
    *(f"width_{w}_{field}" for w in WIDTHS for field in STAGE_FIELDS),
)
IDX = {name: i for i, name in enumerate(FIELDS)}
SETTINGS = {8: (12, 512, 1), 16: (12, 256, 2), 32: (4, 16, 0)}


def build():
    sources = [HERE / name for name in ("rank-halo.cpp", "rank-glue.cpp", "rank-quantile-large.cpp", "rank-window-path.cpp")]
    digest = sha256(b"".join(source.read_bytes() for source in sources)).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True, exist_ok=True)
    binary = folder / "rank-halo"
    if not binary.exists():
        rank = sources[2].read_text().split("class RankTree", 1)[0] + "}\n"
        contact = sources[3].read_text().split("// A corner row", 1)[1].split("class Environment", 1)[0]
        (folder / "rank-halo-witness.inc").write_text(rank + "\nnamespace window_path {\n// A corner row" + contact + "}\n")
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++", "-std=c++20", "-O3", "-Wall", "-Wextra", "-Wpedantic", "-I", str(HERE),
                        "-I", str(folder), str(sources[0]), "-o", str(pending)], check=True)
        pending.replace(binary)
    return binary, digest


def chain(binary, side, i, burn, kept, stride):
    seeds = [int.from_bytes(sha256(f"{FORMAT}:{side}:holdout:{i}:{role}".encode()).digest()[:8], "big")
             for role in range(len(SEED_ORDER))]
    path = binary.parent / f"L{side}-holdout-{i:02d}-b{burn}-n{kept}-s{stride}.bin"
    if not path.exists():
        pending = path.with_suffix(".pending")
        subprocess.run([str(arg) for arg in (binary, side, burn, kept, stride, int(i == 0 and side < 32), pending, *seeds)],
                       check=True)
        pending.replace(path)
    rows = np.fromfile(path, dtype="=f8").reshape(kept, len(FIELDS))
    if not np.isfinite(rows).all() or np.any(rows[:, :len(MODELS)] < 0):
        raise ValueError(f"invalid witness in {path}")
    for field in ("x", "open_edges", "rank"):
        indices = [IDX[f"{model}_{field}"] for model in MODELS[:-1]]
        if np.any(np.diff(rows[:, indices], axis=1) < -1e-12):
            raise ValueError(f"common bond coupling lost {field} order in {path}")
    for model in MODIFIED:
        root = rows[:, IDX[f"{model}_width_{side}_x"]]
        if not np.array_equal(root, rows[:, IDX[f"{model}_x"]]):
            raise ValueError(f"wrong root-stage witness in {path}")
        for width in (w for w in WIDTHS if w < side):
            populated = rows[:, IDX[f"{model}_width_{width}_x"]] >= 0
            expected = np.arange(kept) % stride == 0 if stride else np.zeros(kept, dtype=bool)
            if not np.array_equal(populated, expected):
                raise ValueError(f"invalid stage schedule in {path}")
    return rows, {"path": str(path.relative_to(OUTPUT)), "seeds": seeds}


def ratio(x, y):
    return x/y if y != 0 else np.nan


def chain_mean(rows, side):
    means = rows.mean(axis=0)
    for model in MODIFIED:
        keep = rows[:, IDX[f"{model}_width_2_x"]] >= 0
        indices = [IDX["independent_x"], *(IDX[f"{model}_width_{w}_x"] for w in WIDTHS if w <= side)]
        if keep.any():
            means[indices[1:]] = rows[keep][:, indices[1:]].mean(axis=0)
            means = np.r_[means, rows[keep][:, indices[0]].mean()]
        else:
            means[indices[1:]] = np.nan
            means = np.r_[means, np.nan]
    return means


def statistic(values, audit, side):
    def col(name):
        return values[IDX[name]]

    v = audit[7]
    scale = 4/v**2
    base, native = col("independent_x"), col("native_x")
    report = {"native_window_variance": v,
              "native_spin_audit_K_over_V_squared": (3*audit[:6].mean()**2-audit[6])/v**2}
    for j, model in enumerate(MODELS):
        x, opened, rank = (col(f"{model}_{name}") for name in ("x", "open_edges", "rank"))
        report[f"{model}_K_over_V_squared"] = scale*x
        report[f"{model}_fraction_of_native"] = ratio(x,native)
        report[f"{model}_mean_open_edges"] = opened
        report[f"{model}_mean_rank"] = rank
        if j < len(MODELS)-1:
            previous = MODELS[max(0,j-1)]
            report[f"{model}_paired_delta_from_independent_K_over_V_squared"] = scale*(x-base)
            report[f"{model}_paired_relative_delta_from_independent"] = ratio(x-base,base)
            report[f"{model}_paired_delta_from_{previous}_K_over_V_squared"] = scale*(x-col(f"{previous}_x"))
            report[f"{model}_paired_rank_gain_from_independent"] = rank-col("independent_rank")
            report[f"{model}_paired_rank_gain_from_{previous}"] = rank-col(f"{previous}_rank")
    for i, model in enumerate(MODIFIED):
        previous = values[len(FIELDS)+i]
        for w in (w for w in WIDTHS if w <= side):
            x = col(f"{model}_width_{w}_x")
            report[f"{model}_through_width_{w}_K_over_V_squared"] = scale*x
            report[f"{model}_width_{w}_paired_increment_K_over_V_squared"] = scale*(x-previous)
            previous = x
    for w in (w for w in WIDTHS if w <= side):
        head = f"width_{w}_"
        info = {field: col(head+field) for field in STAGE_FIELDS}
        for model in ("ordered", "halo"):
            unconnected = info["eligible_edges"]-(info[f"{model}_total_a"]-info[f"{model}_a_on_unconnected"])
            info[f"{model}_mean_A_on_unconnected"] = ratio(info[f"{model}_a_on_unconnected"],unconnected)
            info[f"{model}_fraction_unconnected_with_positive_A"] = ratio(info[f"{model}_unconnected_with_positive_a"],
                                                                           unconnected)
            info[f"{model}_fraction_extra_connected"] = ratio(info[f"{model}_extra_connects"],info[f"{model}_extra_open"])
            info[f"{model}_fraction_extra_connects_reaching_window"] = ratio(info[f"{model}_extra_live_connects"],
                                                                            info[f"{model}_extra_connects"])
        info["halo_acceptance_given_proposal"] = ratio(info["halo_accepted"],info["halo_proposed"])
        report.update({head+name: value for name,value in info.items()})
    return report


def support(weights):
    x = np.maximum(weights,0)
    total = x.sum()
    return {"positive": int(np.count_nonzero(x)),
            "ESS_before_chain_correction": float(total**2/(x @ x)) if total else 0,
            "max_fraction_of_total": float(x.max()/total) if total else None}


def finite(value):
    if isinstance(value, dict):
        return {name: finite(x) for name,x in value.items()}
    if isinstance(value, (float, np.floating)):
        return float(value) if np.isfinite(value) else None
    return value


def summarize(side, jobs, burn, stride):
    audit, audit_paths = PATH_RUN["native_audit"](side)
    rows, inputs = zip(*jobs)
    means = np.stack([chain_mean(data,side) for data in rows])
    measured = np.concatenate(rows)
    contrasts = {}
    for model in MODELS:
        x = measured[:,IDX[f"{model}_x"]]
        contrasts[model] = support(x)
        if model not in ("independent", "native"):
            contrasts[f"{model}_minus_independent"] = support(x-measured[:,IDX["independent_x"]])
    for previous, model in zip(MODELS[1:3], MODELS[2:4]):
        contrasts[f"{model}_minus_{previous}"] = support(measured[:,IDX[f"{model}_x"]]-
                                                        measured[:,IDX[f"{previous}_x"]])
    for model in MODIFIED:
        mask = measured[:,IDX[f"{model}_width_2_x"]] >= 0
        if not mask.any():
            continue
        previous = measured[mask,IDX["independent_x"]]
        for w in (w for w in WIDTHS if w <= side):
            x = measured[mask,IDX[f"{model}_width_{w}_x"]]
            contrasts[f"{model}_width_{w}_increment"] = support(x-previous)
            previous = x
    function = lambda values, reference: statistic(values,reference,side)
    return {
        "L": side, "burn": burn, "heldout_chains": len(rows), "kept_per_chain": len(rows[0]), "stage_stride": stride,
        "raw": inputs, "independent_native_audit_raw": audit_paths,
        "estimates": finite(PATH_RUN["jackknife"](means,audit,function)), "witness_support": contrasts,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--side", type=int, choices=SETTINGS, action="append")
    parser.add_argument("--chains", type=int)
    parser.add_argument("--kept", type=int)
    parser.add_argument("--stage-stride", type=int)
    parser.add_argument("--burn", type=int, default=384)
    parser.add_argument("--workers", type=int, choices=(1,2), default=2)
    parser.add_argument("--output", type=Path, default=OUTPUT / "rank-halo-result.json")
    options = parser.parse_args()
    sides = options.side or [8,16]
    if (len(set(sides)) != len(sides) or options.burn < 0 or
        (options.chains is not None and options.chains < 2) or (options.kept is not None and options.kept < 1) or
        (options.stage_stride is not None and options.stage_stride < 0)):
        parser.error("invalid holdout budget")
    settings = {s: (options.chains or SETTINGS[s][0], options.kept or SETTINGS[s][1],
                    SETTINGS[s][2] if options.stage_stride is None else options.stage_stride) for s in sides}
    binary, digest = build()
    cases = {side: [None]*settings[side][0] for side in sides}
    with ThreadPoolExecutor(max_workers=options.workers) as pool:
        tasks = {}
        for i in range(max(n for n,_,_ in settings.values())):
            for side, (n, kept, stride) in settings.items():
                if i < n:
                    tasks[pool.submit(chain,binary,side,i,options.burn,kept,stride)] = (side,i)
        for task in as_completed(tasks):
            side,i = tasks[task]
            cases[side][i] = task.result()
            print(f"L{side} halo chain {i:02d} complete",flush=True)
    report = {
        "format": FORMAT, "source_digest": digest, "beta": 0.221654626, "boundary": "three-dimensional torus",
        "raw_binary_layout": {"dtype": "native-endian IEEE 754 binary64", "fields": FIELDS, "seed_order": SEED_ORDER},
        "order": "A color edge with positive native amplitude product is eligible irrespective of its original signs. Each eligible physical edge is processed once at the first dyadic width containing both endpoints. Independently seeded priorities order edges of each width. At successive widths carry the actual opened monochrome relations in a disjoint-set structure.",
        "square_law": "At each fixed-amplitude and realized past, the target's native conditional odds are w/2*(1+a), with a the probability its endpoints' relation lies in the span of actual past plus future under the target-absent native suffix. The suffix dominates independent π=w/(2+w) eligible future edges. On each of the four unit-square detours, a leg contributes probability one when its endpoints already connect in the monochrome past, π if eligible and later, and zero otherwise. Future edge sets are disjoint across the four detours. Their union probability A gives the certified ordered-square opening probability π*(1+A)/(1+π*A). The static control uses the same order and no actual past routes.",
        "halo_law": "Use the same A on the halo's own reached past. Draw an independent Bernoulli π sample of the later edges of a 2-by-3-by-3 box around the target when the opening uniform falls in the additional probability band. Contract actual past monochrome components. The event B requires halo connection but no elementary-square witness in the same local sample. Add π*(1-π)*P(B)/[(1+π*A)*(1+π)] to the ordered opening probability. Since A+P(B) is a lower bound on a, this is a secant lower bound on the native conditional probability. Reuse earlier actual choices during all later opening steps.",
        "comparison": "Conditional native target odds increase with the realized past by monotone suffix coupling. Common uniforms inductively dominate each lower kernel by the native fixed-amplitude law when its own local-sample randomness is integrated. The simulation pairs lower arms and a genuine native Edwards–Sokal draw on the same spins and opening uniforms. Native Edwards–Sokal is a paired mean reference, with comparisons stated at fixed-amplitude-law level.",
        "measurement": "The witness sums all original window weights and all 24 color-window assignments in the complete corner quotient. Endpoint rank is the full corner-quotient rank. A promotion marked as connecting joins two distinct same-color past components; live connecting promotions have at least one such component intersect the original window support in that color. The exact rank and four-window witness are evaluated on the same mask. The staged hybrid for width w uses the realized ordered choices through w, then independent π on all higher widths. Its stage increment pairs with the previous hybrid on the same environment and opening coins.",
        "uncertainty": "Paired delete-one-whole-chain standard errors combine a separate delete-one normalization-audit variance. Witness ESS is a weight concentration diagnostic before correlation adjustment. Stage estimates use the same fixed systematic subset for every stage, kernel, and baseline.",
        "cases": [summarize(s,cases[s],options.burn,settings[s][2]) for s in sides],
    }
    pending = options.output.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(options.output)


if __name__ == "__main__":
    main()
