# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Replay native periodic four-window currents and test cyclic axial return."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
from time import monotonic

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "height-tube-return"
ARCHIVE = OUTPUT / "raw" / "current-geometry" / "periodic"
REFERENCE = runpy.run_path(str(HERE / "current-geometry-run.py"))
FORMAT = "height-tube-return/1"
BETA = .221654626
RETAINED = 1024
ARMS = ("true", "decoded")
TERMINAL = ("pair", "neutral", "max")
PREFIX = ("W", "q0", "decoder_matches_both", "wrong_columns_first", "wrong_columns_second",
          "fine4_open_coins", "fine8_open_coins")
RECORD = ("A", "joined_odd", "joined_fine4", "joined_fine8", "postfine_disjoint_common_column",
          "all_score", "single_score", "interval_count", "common_column_count", "min_missing",
          "n_intervals_at_minimum", "n_intervals_with_one_missing",
          *(f"{name}_score" for name in TERMINAL), "direct_bundle_edges", "one_neutral_candidates")
COLUMNS = (*PREFIX, *(f"{arm}_{field}" for arm in ARMS for field in RECORD))
IDX = {name: i for i,name in enumerate(COLUMNS)}


def build():
    source, original = HERE / "height-tube-return.cpp", HERE / "current-geometry-sampler.cpp"
    digest = sha256(source.read_bytes()+original.read_bytes()).hexdigest()[:16]
    folder = RAW / digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder / "height-tube-return"
    if not binary.exists():
        text = original.read_text()

        def replace(old, new):
            nonlocal text
            if text.count(old) != 1:
                raise ValueError("a unique native odd-current observation point is required")
            text = text.replace(old,new,1)

        replace("class Experiment {", "using OddObserver = void (*)(void*, const Sources&, const Sources&, "
                "const std::vector<int>&, const std::vector<int>&);\n\nclass Experiment {")
        replace("Sample read(std::ostream* snapshot, int draw, int quota) {",
                "Sample read(std::ostream* snapshot, int draw, int quota, OddObserver observe = nullptr, "
                "void* context = nullptr) {")
        after_parity = "        parity2.sample(second.tree, second.non_tree, two.first, two.second, rng);"
        replace(after_parity, after_parity+"\n        if (observe) observe(context, one, two, parity1.odd, parity2.odd);")
        old_even = """            for (std::size_t e = gap(); e < g.edges.size(); e += gap() + 1) {
                const auto [a, b] = g.edges[e];
                united.join(a, b);
                bridge |= (membership[a] == 1 && membership[b] == 2)
                       || (membership[a] == 2 && membership[b] == 1);
            }"""
        replace(old_even, "            // Retain the historical RNG position without querying any old even-edge geometry.\n"
                "            for (std::size_t e = gap(); e < g.edges.size(); e += gap() + 1) {}")
        (folder / "height-tube-return-replay.inc").write_text(text)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic",
                        "-I",str(folder),str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    subprocess.run([binary,"--self-test"],check=True)
    return binary,digest


def replay(binary, side, archive):
    archived = json.loads(archive.read_text())
    meta = archived["metadata"]
    if (meta["boundary"],meta["L"],meta["beta"],len(archived["bins"])) != ("periodic",side,BETA,16):
        raise ValueError(f"incorrect current archive {archive}")
    original = np.asarray(archived["bins"])
    bin_size = meta["kept"]//len(original)
    if RETAINED%bin_size or RETAINED>meta["kept"]:
        raise ValueError(f"replay budget does not cover exact archival bins {archive}")
    original = original[:RETAINED//bin_size]
    group = meta["replica"]
    stem = binary.parent / f"L{side}-replay-{group:02d}-n{RETAINED}"
    raw, audit = stem.with_suffix(".bin"),stem.with_suffix(".audit")
    seed = int.from_bytes(sha256(f"{FORMAT}:{side}:{group}:transverse".encode()).digest()[:8],"big")
    if not (raw.exists() and audit.exists()):
        raw_pending, audit_pending = stem.with_suffix(".bin.pending"),stem.with_suffix(".audit.pending")
        args = (binary,side,*meta["seeds"],meta["burn"],RETAINED,bin_size,seed,raw_pending,audit_pending)
        subprocess.run([str(arg) for arg in args],check=True)
        raw_pending.replace(raw)
        audit_pending.replace(audit)
    data = np.fromfile(raw,dtype="=f8").reshape(RETAINED,len(COLUMNS))
    verification = np.loadtxt(audit,ndmin=2)
    physical = [j for j,label in enumerate(meta["columns"])
                if label not in ("weighted_meet","weighted_sampled_bridge")]
    if not np.array_equal(verification[:,physical],original[:,physical]):
        raise ValueError(f"archived native pre-even samples changed at {archive.name}")
    if not np.isfinite(data).all() or np.any(data < 0):
        raise ValueError(f"invalid replay observation at {raw}")
    original_cols = {label: j for j,label in enumerate(meta["columns"])}
    W = data[:,IDX["W"]]
    odd = data[:,IDX["true_joined_odd"]]
    if (not np.allclose(W.reshape(-1,bin_size).mean(axis=1),original[:,original_cols["A12A34"]],rtol=1e-14,atol=0)
            or not np.allclose((W*odd).reshape(-1,bin_size).mean(axis=1),
                               original[:,original_cols["weighted_parity_meet"]],rtol=1e-14,atol=0)):
        raise ValueError(f"new and archived parity-connection readings differ at {raw}")
    for arm in ARMS:
        values = {name: data[:,IDX[f"{arm}_{name}"]] for name in RECORD}
        odd,fine4,fine8,best,all_ = (values[k] for k in ("joined_odd","joined_fine4","joined_fine8",
                                                       "single_score","all_score"))
        eligible = (values["A"] > 0) & (fine8 == 0)
        if (np.any(odd>fine4) or np.any(fine4>fine8) or np.any(fine8>best) or np.any(best>all_+1e-15)
                or np.any(all_>1) or np.any(values["interval_count"][eligible]<2)):
            raise ValueError(f"invalid staged axial return observation at {raw}")
        pair,neutral,max_ = (values[f"{name}_score"] for name in TERMINAL)
        if (np.any(pair<fine8) or np.any(pair>neutral+1e-15)
                or np.any(max_>1) or not np.array_equal(max_,np.maximum(neutral,all_))):
            raise ValueError(f"invalid component-bundle comparison at {raw}")
    return data, float(original[:,original_cols["weighted_meet"]].mean()), {
        "archived_chain": str(archive.relative_to(OUTPUT)), "archive_burn": meta["burn"],
        "retained": RETAINED, "audited_original_bins": len(original), "archived_seeds": meta["seeds"],
        "independent_transverse_seed": seed, "data": str(raw.relative_to(OUTPUT)),
        "replay_audit": str(audit.relative_to(OUTPUT)),
    }


def arm_columns(rows, arm):
    return {name: rows[:,IDX[f"{arm}_{name}"]] for name in RECORD}


def eligible(values):
    return (values["A"] > 0) & (values["joined_fine8"] == 0)


def moments(data, old_full):
    W,q,match = (data[:,IDX[k]] for k in ("W","q0","decoder_matches_both"))
    result = {"W": W.mean(), "positive": (W>0).mean(), "archived_full": old_full,
              "decoder_all_columns_probability": (W*q).mean(), "observed_decoder_matches": (W*match).mean(),
              "q0_arithmetic_mean_given_positive": q[W>0].sum()/len(W)}
    true = arm_columns(data,"true")
    decoded = arm_columns(data,"decoded")
    for name in ("A","joined_odd","joined_fine4","joined_fine8","all_score","single_score",
                 *(f"{key}_score" for key in TERMINAL)):
        result[f"uncorrected_decoded_{name}"] = (W*decoded[name]).mean()
        result[f"true_matches_decoder_{name}"] = (W*match*true[name]).mean()
    result["weighted_absolute_uncorrected_score_disagreement"] = (W*np.abs(true["all_score"]-decoded["all_score"])).mean()
    for label,values,w in (("true",true,W),("decoded",decoded,W*q)):
        A, j0, j4, j8 = (values[k] for k in ("A","joined_odd","joined_fine4","joined_fine8"))
        all_, single = values["all_score"], values["single_score"]
        still = eligible(values)
        fields = {
            "projected_A": A, "A_and_joined_odd": A*j0, "A_and_joined_fine4": A*j4, "A_and_joined_fine8": A*j8,
            "A_and_disjoint_fine8": still, "already_joined_odd": j0, "already_joined_fine4": j4,
            "already_joined_fine8": j8, "all_score": all_, "single_score": single,
            "all_macro_gain": all_-j8, "single_macro_gain": single-j8,
            "all_repair_on_disjoint_A": all_*still, "single_repair_on_disjoint_A": single*still,
            "new_projected_disjoint": (1-A)*values["postfine_disjoint_common_column"],
            "A_disjoint_with_at_least_two_intervals": still*(values["interval_count"]>=2),
            "A_disjoint_with_at_least_four_intervals": still*(values["interval_count"]>=4),
            "A_disjoint_with_one_missing": still*(values["min_missing"]==1),
            "A_disjoint_interval_count": still*values["interval_count"],
            "A_disjoint_min_missing": still*values["min_missing"],
            "A_disjoint_min_multiplicity": still*values["n_intervals_at_minimum"],
            "A_disjoint_direct_bundle_edges": still*values["direct_bundle_edges"],
            "A_disjoint_one_neutral_candidates": still*values["one_neutral_candidates"],
            "A_disjoint_neutral_beats_all": still*(values["neutral_score"]>all_+1e-12),
            "A_disjoint_all_beats_neutral": still*(all_>values["neutral_score"]+1e-12),
        }
        for name in TERMINAL:
            score = values[f"{name}_score"]
            fields.update({f"{name}_score": score, f"{name}_macro_gain": score-j8,
                           f"{name}_repair_on_disjoint_A": score*still})
        result.update({f"{label}_{name}": (w*value).mean() for name,value in fields.items()})
    return result


def ratio(a,b):
    return a/b if b > 0 else np.nan


def statistic(row, v):
    W, factor = row["W"], 2/v**2
    out = {
        "native_window_variance": v, "mean_importance_weight": W,
        "archived_native_full_support_K_over_V_squared": factor*row["archived_full"],
        "q0_native_weighted_mean": ratio(row["decoder_all_columns_probability"],W),
        "decoder_observed_exact_match_fraction_native_weighted": ratio(row["observed_decoder_matches"],W),
        "q0_unweighted_mean_among_positive_draws": ratio(row["q0_arithmetic_mean_given_positive"],row["positive"]),
        "uncorrected_macro_score_absolute_disagreement_native_weighted": ratio(row["weighted_absolute_uncorrected_score_disagreement"],W),
    }
    for arm in ARMS:
        def get(key):
            return row[f"{arm}_{key}"]

        A, still = (get(k) for k in ("projected_A","A_and_disjoint_fine8"))
        stats = {
            "projected_A_fraction": ratio(A,W),
            "projected_A_already_joined_odd_fraction_of_native_weight": ratio(get("A_and_joined_odd"),W),
            "projected_A_already_joined_odd_fraction_of_A": ratio(get("A_and_joined_odd"),A),
            "projected_A_already_joined_fine4_fraction_of_A": ratio(get("A_and_joined_fine4"),A),
            "projected_A_already_joined_fine8_fraction_of_A": ratio(get("A_and_joined_fine8"),A),
            "projected_A_still_disjoint_fraction_of_native_weight": ratio(still,W),
            "projected_A_still_disjoint_fraction_of_A": ratio(still,A),
            "new_projected_disjoint_fraction_of_native_weight": ratio(get("new_projected_disjoint"),W),
        }
        suffixes = ("score","macro_gain","repair_on_disjoint_A")
        for key in ("already_joined_odd","already_joined_fine4","already_joined_fine8",
                    *(f"{name}_{suffix}" for name in ("all","single",*TERMINAL) for suffix in suffixes)):
            stats[key+"_fraction_of_native_weight"] = ratio(get(key),W)
            stats[key+"_K_over_V_squared"] = factor*get(key)
        for n in ("all","single",*TERMINAL):
            stats[n+"_recovery_given_A_and_disjoint_after_fine8"] = ratio(get(n+"_repair_on_disjoint_A"),still)
        both_gain, best_gain = get("all_macro_gain"), get("single_macro_gain")
        stats["all_minus_single_gain_K_over_V_squared"] = factor*(both_gain-best_gain)
        stats["all_minus_single_recovery_given_A_and_disjoint_after_fine8"] = ratio(
            get("all_repair_on_disjoint_A")-get("single_repair_on_disjoint_A"),still)
        stats["all_macro_gain_from_pre_fine_A_fraction"] = ratio(get("all_repair_on_disjoint_A"),both_gain)
        stats["archived_full_minus_all_score_K_over_V_squared"] = factor*(row["archived_full"]-get("all_score"))
        for name in TERMINAL:
            delta = get(name+"_macro_gain")-both_gain
            disjoint_delta = get(name+"_repair_on_disjoint_A")-get("all_repair_on_disjoint_A")
            stats[name+"_minus_all_macro_gain_K_over_V_squared"] = factor*delta
            stats[name+"_minus_all_macro_gain_fraction_of_native_weight"] = ratio(delta,W)
            stats[name+"_minus_all_repair_given_A_and_disjoint_after_fine8"] = ratio(disjoint_delta,still)
            stats[name+"_minus_all_repair_on_disjoint_A_fraction_of_native_weight"] = ratio(disjoint_delta,W)
            stats[name+"_minus_all_repair_on_disjoint_A_K_over_V_squared"] = factor*disjoint_delta
            stats["archived_full_minus_"+name+"_score_K_over_V_squared"] = factor*(row["archived_full"]-get(name+"_score"))
        stats["max_minus_neutral_macro_gain_K_over_V_squared"] = factor*(get("max_macro_gain")-get("neutral_macro_gain"))
        for key in ("interval_count","min_missing","min_multiplicity","with_at_least_two_intervals",
                    "with_at_least_four_intervals","with_one_missing","direct_bundle_edges","one_neutral_candidates",
                    "neutral_beats_all","all_beats_neutral"):
            stats[key+"_given_A_and_disjoint_after_fine8"] = ratio(get("A_disjoint_"+key),still)
        stats["fine4_gain_K_over_V_squared"] = factor*(get("already_joined_fine4")-get("already_joined_odd"))
        stats["fine8_gain_K_over_V_squared"] = factor*(get("already_joined_fine8")-get("already_joined_fine4"))
        out.update({f"{arm}_{name}": value for name,value in stats.items()})
    for label in ("A","joined_odd","joined_fine4","joined_fine8","all_score","single_score",
                  *(f"{name}_score" for name in TERMINAL)):
        out[f"uncorrected_decoded_{label}_fraction_of_native_weight"] = ratio(row[f"uncorrected_decoded_{label}"],W)
        out[f"true_{label}_on_exact_decoder_matches_fraction_of_native_weight"] = ratio(row[f"true_matches_decoder_{label}"],W)
    for key in (*(f"{name}_score" for name in ("all","single",*TERMINAL)),
                *(f"{name}_{suffix}" for name in ("all",*TERMINAL) for suffix in ("macro_gain","repair_on_disjoint_A"))):
        out[f"true_minus_corrected_decoded_{key}_K_over_V_squared"] = factor*(row[f"true_{key}"]-row[f"decoded_{key}"])
    return out


def support(weights):
    total = weights.sum()
    return {"positive_draws": int(np.count_nonzero(weights)), "exact_weight_sum": float(total),
            "exact_weight_square_sum": float(weights@weights),
            "ESS_before_chain_correction": float(total**2/(weights@weights)) if total else 0.0}


def summarize(side, jobs):
    rows, old, raw = zip(*jobs)
    cov,_,refs,_ = REFERENCE["baseline"]("periodic",side)
    variance = np.trace(cov,axis1=1,axis2=2)/4
    chain_moments = [moments(data,full) for data,full in zip(rows,old)]
    keys = list(chain_moments[0])
    values = np.asarray([[group[key] for key in keys] for group in chain_moments])
    avg, V = values.mean(axis=0), variance.mean()
    point = statistic(dict(zip(keys,avg)),V)
    err = []
    for block in (values,variance):
        deletes = (block.sum(axis=0)-block)/(len(block)-1)
        deleted = [tuple(statistic(dict(zip(keys,drop)),V).values()) if block.ndim == 2 else
                   tuple(statistic(dict(zip(keys,avg)),drop).values()) for drop in deletes]
        err.append((len(block)-1)*np.asarray(deleted).var(axis=0))
    result = {key: {"value": float(a), "chain_se": float(b)}
              for (key,a),b in zip(point.items(),np.sqrt(err[0]+err[1]))}
    all_rows = np.concatenate(rows)
    W = all_rows[:,IDX["W"]]
    denominators = {"all_native": support(W), "native_on_exact_decoder_match": support(W*all_rows[:,IDX["decoder_matches_both"]]),
                    "corrected_native_decoder": support(W*all_rows[:,IDX["q0"]])}
    histogram = {}
    for arm in ARMS:
        w = W if arm == "true" else W*all_rows[:,IDX["q0"]]
        info = arm_columns(all_rows,arm)
        still = eligible(info)
        for label, part in {
            "A": info["A"], "A_already_joined_odd": info["A"]*info["joined_odd"],
            "A_still_disjoint_after_fine8": still, "A_still_disjoint_all_repair": still*info["all_score"],
            "A_still_disjoint_single_repair": still*info["single_score"],
            "all_macro_gain": info["all_score"]-info["joined_fine8"],
            "single_macro_gain": info["single_score"]-info["joined_fine8"],
            **{f"{name}_macro_gain": info[f"{name}_score"]-info["joined_fine8"] for name in TERMINAL},
            **{f"A_still_disjoint_{name}_repair": still*info[f"{name}_score"] for name in TERMINAL},
            "max_minus_all": info["max_score"]-info["all_score"],
            "max_minus_neutral": info["max_score"]-info["neutral_score"],
        }.items():
            denominators[f"{arm}_{label}"] = support(w*part)
        hist = info["min_missing"].astype(int)
        histogram[arm] = {str(k): support(w*still*(hist == k)) for k in np.unique(hist[still])}
    return {
        "L": side, "replayed_chains": len(rows), "replayed_draws_per_chain": RETAINED, "raw": raw,
        "normalization_audit_raw": refs, "estimates": result, "exact_denominators": denominators,
        "min_missing_histogram_on_A_and_disjoint_after_fine8": histogram,
    }


def verify_previous_replay(cases, previous):
    """Verify every unchanged per-draw reading before replacing the earlier result."""
    if "straight_only_replay_audit" in previous:
        return previous["straight_only_replay_audit"]
    columns = previous["raw_binary_layout"]["columns"]
    if len(columns) >= len(COLUMNS):
        return None
    offsets = [IDX[field] for field in columns]
    references = []
    for old,new in zip(previous["cases"],cases,strict=True):
        if old["L"] != new["L"]:
            raise ValueError("a new terminal comparison changed its native volume")
        for past,series in zip(old["raw"],new["raw"],strict=True):
            data = np.fromfile(OUTPUT/past["data"],dtype="=f8").reshape(-1,len(columns))
            extended = np.fromfile(OUTPUT/series["data"],dtype="=f8").reshape(-1,len(COLUMNS))
            if not np.array_equal(data,extended[:,offsets]):
                raise ValueError(f"new terminal comparison changed a previous straight-only observation {past['data']}")
            references.append(past["data"])
        for key,value in old["estimates"].items():
            for metric,x in value.items():
                if not np.isclose(new["estimates"][key][metric],x,rtol=1e-12,atol=1e-15):
                    raise ValueError(f"new terminal comparison changed archived summary {key}")
    return {"source_digest": previous["source_digest"], "exactly_matched_previous_raw_files": references}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, choices=(1,2), default=2)
    parser.add_argument("--output", type=Path, default=OUTPUT / "height-tube-return-result.json")
    options = parser.parse_args()
    binary,digest = build()
    paths = {side: sorted((ARCHIVE/f"L{side}").glob("*.json")) for side in (16,32)}
    if any(len(files) != 8 for files in paths.values()):
        raise ValueError("expected the eight saved native periodic chains per size")
    completed = {side: [None]*len(files) for side,files in paths.items()}
    started = monotonic()
    with ThreadPoolExecutor(max_workers=options.workers) as workers:
        tasks = {workers.submit(replay,binary,side,files[i]): (side,i)
                 for i in range(8) for side,files in paths.items()}
        for task in as_completed(tasks):
            side,i = tasks[task]
            completed[side][i] = task.result()
            print(f"L{side} archive chain {i:02d} verified",flush=True)
    elapsed, used_workers = monotonic()-started, options.workers
    execution = binary.parent / "execution-meta.json"
    if execution.is_file():
        meta = json.loads(execution.read_text())
        elapsed, used_workers = meta["wall_seconds"],meta["workers"]
    result = {
        "format": FORMAT, "source_digest": digest, "beta": BETA, "boundary": "periodic",
        "wall_seconds": elapsed, "workers": used_workers, "source_windows": "The archived 0,3,5,6 tetrahedral bumps.",
        "raw_binary_layout": {"dtype": "native-endian IEEE 754 binary64", "columns": COLUMNS},
        "replay": "Use the eight saved pairs of Swendsen–Wang and current seeds per size. After the saved burn, keep the first 1,024 draws per chain. Audit exact original pre-even bin means using the archived replay RNG, advancing its legacy even-spray position without accessing any even bond endpoints.",
        "decoder": "Use only original endpoint charges and transverse odd bonds to solve the binary difference equation down each periodic x-column. Choose the completion with fewer occupied axial bonds, preferring zero on the edge out of x=L−1 for an exact tie. Sum log conditional column probabilities −log(1+tanh(beta)^(L−2*k)) for both currents. Archived axial parity is used only to score the exact-match diagnostic and the independently labelled true comparison. Each weighted decoded certificate includes q0, the conditional probability that all decoded columns match.",
        "fine": "The true and decoded arms share the same fresh transverse Bernoulli coins of probability tanh(beta)^2. First expose transverse edges within width-four dyadic parents, then the additional edges within width-eight parents. Each stage joins the actual available components. A is the pre-fine projection event using the two individual odd source components.",
        "macro": "On surviving disjoint source roots find all cyclic x-intervals between consecutive marked stations of opposite root labels. On each, count k unoccupied axial bonds from the union of the given odd graphs. The intervals have disjoint edge sets, so the conditional chance at least one opens is 1−product(1−tanh(beta)^(2*k)). Integrate these axial coins analytically. The single comparator keeps the largest interval probability. A graph already joined by the fine stages contributes one to either score.",
        "component_bundle_macro": "Contract the same realized odd and fine-stage graph. For each source-incident unordered pair of distinct components count its still-unexposed axial physical edges m and assign bundle opening probability q=1−(1−tanh(beta)^2)^m. The pair score uses only the direct source-to-source bundle q_ST. The neutral score B combines that bundle and one intermediary C at a time as 1−(1−q_ST) product_C(1−q_SC*q_CT). Distinct alternatives use disjoint physical bonds. On each reached configuration the max score chooses whichever analytic certificate, B or the original all-interval score, is larger before any remaining edge is opened. Closed transverse edges are never drawn again. All three scores are one when the reached roots have already joined.",
        "normalization": "Native pair mass W=A12*A34; normalized source certificates are 2*mean(W*score)/V^2, with q0 in the decoded score. The previous full-current reference reads only the aggregates already saved in matching archival bins. This is the current-union submeasure in the original four-window units.",
        "uncertainty": "Delete matched original chain groups and independently delete native variance audit groups, recomputing ratios on each leave-one group. Conditional ratios report exact weighted denominators and Kish ESS before chain correction. No axial even coin is used in scoring.",
        "cases": [summarize(side,completed[side]) for side in paths],
    }
    if options.output.is_file():
        previous = json.loads(options.output.read_text())
        audit = verify_previous_replay(result["cases"],previous)
        if audit is not None:
            result["straight_only_replay_audit"] = audit
    pending = options.output.with_suffix(".pending")
    pending.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    pending.replace(options.output)


if __name__ == "__main__":
    main()
