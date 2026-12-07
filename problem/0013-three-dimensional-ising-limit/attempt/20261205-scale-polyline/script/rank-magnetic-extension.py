# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Prespecified amplitude-only L32 signed magnetic rank extension."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
RAW = OUTPUT / "raw" / "rank-magnetic-extension"
PLAN = OUTPUT / "rank-magnetic-extension-plan.json"
FROZEN = OUTPUT / "rank-magnetic-extension-thresholds.json"
RESULT = OUTPUT / "rank-magnetic-extension-result.json"
ENGINE = runpy.run_path(str(HERE / "rank-magnetic-probe-circuit.py"))
PHASE = "L32-original-amplitude-signed-four-width/1"
PILOT_CHAINS, PILOT_STEPS = 4, 6
HELDOUT_CHAINS, HELDOUT_STEPS = 16, 12
BURN = 768
T95 = 2.131449545559323


def exact_lazy_check():
    # Binary priors used here as algebra checks for the normalized selector.
    from fractions import Fraction as F

    for p in (F(0), F(1,4), F(2,3), F(1)):
        assert p + (1-p)*p/2 == p*(1+(1-p)/2)
        assert (1-p)*(1-p/2) == 1-(p+(1-p)*p/2)
    return "For fixed bit probability p, half ordinary plus half max-of-two gives q(1)=p+(1-p)p/2 exactly. Ties retain the first and each selected conditional graph law is unchanged given its bit. The lazy sampler needs 1+(1-p)/2 input draws on average."


def plan():
    audit = json.loads((OUTPUT / "hadamard-contact-result.json").read_text())
    v = next(c["estimates"]["native_V"] for c in audit["cases"] if c["L"] == 32 and c["boundary"] == "torus")
    p = {
        "phase": PHASE,
        "geometry": "True L32 periodic cubic lattice at beta 0.221654626 and the same fixed four normalized magnetic bumps.",
        "whole_widths": [4,8,16,32],
        "amplitude": "Four original independent native Swendsen-Wang chains. Every opened production edge is sampled conditionally on amplitude alone.",
        "base": "Exact independent width-four core laws and independent exact seam component laws. At fixed amplitude, prepay one width-four geometric crossing-count bit by exact downweighting by one half.",
        "orientation": [1,1,1,1],
        "thresholds": "Each floored upper median is trained on an independent cohort at the preceding reached law. Width four uses the unpenalized product law to define its prepaid bit.",
        "pilot": {"chains_per_width": PILOT_CHAINS, "amplitudes_per_chain": PILOT_STEPS},
        "holdout": {"chains": HELDOUT_CHAINS, "amplitudes_per_chain": HELDOUT_STEPS, "burn": BURN},
        "primary": "Fresh paired difference K4−K3 at width 32 using the same reached width-sixteen law on two independent trajectories at a shared amplitude.",
        "secondary": "Absolute matched K0 through K4, relative width32 gain and source ESS. No additional model or outcome-dependent stopping.",
        "estimator": "Sample earlier positive selectors lazily using half ordinary plus half max-by-bit; the second input is needed only when the first bit is zero. Average the width32 coin analytically on a matched pair.",
        "source_count": "Exact site and color sum with exact 16-image symmetry averaging, pruned by parity per corner component and by unsupported residual coordinates.",
        "frozen_native_variance": v,
        "variance_source": "hadamard-contact-result.json L32 torus independent native audit",
        "uncertainty": "Whole-chain delete-one jackknife and two-sided t(15) intervals. Intervals describe finite-sample numerical uncertainty.",
    }
    if PLAN.exists():
        if json.loads(PLAN.read_text()) != p:
            raise ArithmeticError("fixed extension plan changed")
    else:
        PLAN.write_text(json.dumps(p, indent=2) + "\n")
    return p


def build():
    old, digest = ENGINE["build"]()
    cpp = HERE / "rank-magnetic-extension.cpp"
    inc = HERE / "rank-magnetic-extension-source.inc"
    key = sha256(digest.encode()+cpp.read_bytes()+inc.read_bytes()).hexdigest()[:16]
    build_folder = RAW / key
    build_folder.mkdir(parents=True, exist_ok=True)
    target = build_folder / "rank-magnetic-extension"
    if not target.exists():
        subprocess.run(("c++","-std=c++20","-O3","-I",str(HERE),"-I",str(old.parent),
                        str(cpp),"-o",str(target)), check=True)
    subprocess.run((str(target),"--self-test"),check=True)
    return target,key


def chain(binary, digest, phase, index, n, cuts):
    keys = [f"{PHASE}:{phase}:{index}:{role}" for role in range(5)]
    seeds = [int.from_bytes(sha256(k.encode()).digest()[:8],"big") for k in keys]
    token = "-".join(map(str,cuts))
    loc = RAW / f"L32-phase{phase}-{index:02}-{n}-{token}-{digest}.npz"
    meta = {"file":loc.name,"seed":seeds,"phase":phase,"cuts":list(cuts),"amplitudes":n}
    if loc.exists():
        with np.load(loc,allow_pickle=False) as archive:
            rows = archive["rows"]
            saved = json.loads(archive["metadata"].item())
        if any(meta[k]!=saved[k] for k in meta):
            raise ArithmeticError("cached extension seed or thresholds changed")
        meta=saved
    else:
        scratch=loc.with_suffix(".bin")
        start=perf_counter()
        subprocess.run(tuple(map(str,(binary,phase,*seeds,*cuts,BURN,n,scratch))),check=True)
        rows=np.fromfile(scratch).reshape(n,17)
        meta["seconds"]=perf_counter()-start
        pending=loc.with_suffix(".pending.npz")
        np.savez_compressed(pending,rows=rows,metadata=json.dumps(meta))
        pending.replace(loc)
        scratch.unlink()
        print(f"{loc.name} {meta['seconds']:.2f}s",flush=True)
    if rows.shape != (n,17) or not np.isfinite(rows).all() or np.any(rows<0):
        raise ArithmeticError("invalid extension sample")
    if phase==4 and (np.any(rows[:,8]<2) or np.any(rows[:,12]<2)):
        raise ArithmeticError("paired path has fewer than two input graphs")
    return rows,meta


def cohort(binary,digest,phase,cuts,workers):
    chains,n = (PILOT_CHAINS,PILOT_STEPS) if phase<4 else (HELDOUT_CHAINS,HELDOUT_STEPS)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs=[pool.submit(chain,binary,digest,phase,index,n,tuple(cuts)) for index in range(chains)]
        return [job.result() for job in jobs]


def estimate(rows, variance):
    m=rows.mean(axis=0)
    k=4*m[:5]/variance**2

    def ratio(a,b):
        return a/b if b>0 else np.nan

    return {
        **{f"K{i}_over_original_V2":k[i] for i in range(5)},
        **{f"width{1<<(j+1)}_increment_over_original_V2":k[j]-k[j-1] for j in range(1,5)},
        **{f"width{1<<(j+1)}_relative_gain":ratio(k[j],k[j-1])-1 for j in range(1,5)},
        **{f"width{1<<(j+1)}_matched_magnetic_gap":2*(ratio(k[j],k[j-1])-1) for j in range(1,5)},
        "final_minus_seed_over_original_V2":k[4]-k[0],
        "final_over_seed_minus_one":ratio(k[4],k[0])-1,
        "source_ESS_fraction":ratio(m[0]**2,m[5]),
        "identity_ESS_fraction":m[6]**2/m[7] if m[7]>0 else 0.0,
        "positive_source_baseline_fraction":m[11],
        "native_variance_on_heldout":m[10],
        "original_graph_proposals_per_matched_amplitude":m[8],
        "exact_graph_source_counts_per_matched_amplitude":m[12],
        "width32_report_pair_disagreement":m[17],
        "width32_source_mass_with_pair_disagreement":ratio(m[18],m[3]),
        **{f"width{1<<(j+2)}_matched_vacuum_bit":m[13+j] for j in range(4)},
    }


def summarize(fixed, frozen, held):
    rows=np.stack([np.r_[r.mean(axis=0), np.mean(r[:,16]==0.5), np.mean(r[:,3]*(r[:,16]==0.5))]
                   for r,_ in held])
    joined=np.concatenate([r for r,_ in held])
    variance=fixed["frozen_native_variance"]["value"]
    m=estimate(rows,variance)
    delete=np.array([list(estimate(np.delete(rows,i,axis=0),variance).values()) for i in range(len(rows))])
    se=np.sqrt((len(rows)-1)*np.mean((delete-delete.mean(axis=0))**2,axis=0))
    def finite(value):
        return float(value) if np.isfinite(value) else None

    primary = list(m).index("width32_increment_over_original_V2")
    return {
        "design":fixed,
        "frozen":frozen,
        "raw": [meta for _,meta in held],
        "lazy_kernel_validation":exact_lazy_check(),
        "n_heldout_amplitudes":sum(len(r) for r,_ in held),
        "largest_CFTP_past":int(max(r[:,9].max() for r,_ in held)),
        "proposal_weight_ESS":finite(2*HELDOUT_CHAINS*HELDOUT_STEPS*m["source_ESS_fraction"]),
        "baseline_source_weight_chain_ESS":float(rows[:,0].sum()**2/(rows[:,0]**2).sum()) if np.any(rows[:,0]) else None,
        "width32_input_matched_pair_weight_ESS":finite(joined[:,3].sum()**2/(joined[:,3]**2).sum()) if np.any(joined[:,3]) else None,
        "width32_disagreeing_pairs_with_positive_source":int(np.count_nonzero((joined[:,16]==0.5) & (joined[:,3]>0))),
        "width32_largest_chain_fraction_of_input_source":finite(rows[:,3].max()/rows[:,3].sum()) if np.any(rows[:,3]) else None,
        "width32_largest_pair_fraction_of_input_source":finite(joined[:,3].max()/joined[:,3].sum()) if np.any(joined[:,3]) else None,
        "width32_paired_95_percent_half_width_over_original_V2":finite(se[primary]*T95),
        "magnetic_gap_definition":"The source-weighted mean conditional gap E_nu(s-p) is twice the relative gain of the upward selector on that reached law.",
        "estimates":{
            kind:{"value":finite(value),"se":finite(error),"ci95":[finite(value-T95*error),finite(value+T95*error)]}
            for (kind,value),error in zip(m.items(),se)
        },
    }


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=range(1,5),default=4)
    args=parser.parse_args()
    fixed=plan()
    binary,digest=build()
    cuts=[0]*4
    pilot=[]
    for phase in range(4):
        values=cohort(binary,digest,phase,cuts,args.workers)
        ranks=np.sort(np.concatenate([r[:,12] for r,_ in values]))
        cuts[phase]=max(1,int(ranks[len(ranks)//2]))
        width=1<<(phase+2)
        pilot.append({"width":width,"cut":cuts[phase],"ranks":ranks.astype(int).tolist(),"chains":[m for _,m in values]})
        print(f"Width {width} froze cutoff {cuts[phase]} from {len(ranks)} independent pilot amplitudes",flush=True)
    frozen={"cuts":cuts,"pilot":pilot}
    if FROZEN.exists() and json.loads(FROZEN.read_text())!=frozen:
        raise ArithmeticError("frozen extension medians changed")
    FROZEN.write_text(json.dumps(frozen,indent=2)+"\n")
    sample=cohort(binary,digest,4,cuts,args.workers)
    seed=[s for _,m in sample for s in m["seed"]]+[s for p in pilot for m in p["chains"] for s in m["seed"]]
    if len(seed)!=len(set(seed)):
        raise ArithmeticError("extension seed streams overlap")
    result=summarize(fixed,frozen,sample)
    RESULT.write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps(result["estimates"],indent=2),flush=True)


if __name__=="__main__":
    main()
