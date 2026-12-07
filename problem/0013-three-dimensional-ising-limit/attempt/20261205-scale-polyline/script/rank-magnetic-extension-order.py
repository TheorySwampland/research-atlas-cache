# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Fresh within-amplitude L32 rank ordering with positive source-screen inclusion weights."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import runpy
import subprocess
from tempfile import TemporaryDirectory
from time import perf_counter

import numpy as np


HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
RAW = OUT / "raw" / "rank-magnetic-extension-order"
EXTENSION = runpy.run_path(str(HERE / "rank-magnetic-extension.py"))
PHASE = "L32-within-amplitude-ordered-ranks-with-inclusion/1"
PLAN = OUT / "rank-magnetic-extension-order-plan.json"
FROZEN = OUT / "rank-magnetic-extension-order-screen.json"
RESULT = OUT / "rank-magnetic-extension-order-result.json"
LOW = 0.35
PILOT_CHAINS, PILOT_STEPS = 4, 4
CHAINS, STEPS, BURN = 16, 15, 768
T95 = 2.131449545559323


def design():
    prior = json.loads((OUT/"rank-magnetic-extension-result.json").read_text())
    p = {
        "phase": PHASE,
        "geometry":"L32 original amplitude-only periodic torus and fixed four windows",
        "reached_law": "Exactly the existing prepaid full4 width-sixteen reached law Q3. Keep the frozen cuts in the first three widths and their upward orientations.",
        "frozen_prior_cuts": prior["frozen"]["cuts"],
        "old_global_cut_control": "Use D>=314 in the same matched pair as the rank comparison.",
        "primary": "Paired absolute gain over Q3 from a width32 rank comparison of two iid realized Q3 draws given the same amplitude and closed-out pilots.",
        "selector": "Choose the larger raw root D with probability 3/4, the smaller with 1/4, and break ties evenly. Integrate the coin analytically via (Xa-Xb)*sgn(Da-Db)/4.",
        "screen": "For a graph take the largest softened three/four-source common-corner product over both parity sets of reflection-folded magnetic windows and all color assignments. Use the larger of the two graph scores only to choose readout probability.",
        "inclusion": "In the fresh holdout the pilot upper quartile sets a fixed proxy cutoff. Include exact X for every high-score pair and with independent probability 0.35 for other pairs; use 1/q inverse inclusion weights after observing X. Screening acts after the actual pair is drawn and uses a separate random stream.",
        "pilot": {"chains":PILOT_CHAINS,"pairs_per_chain":PILOT_STEPS,"inclusion":1},
        "holdout":{"chains":CHAINS,"pairs_per_chain":STEPS,"burn":BURN},
        "frozen_native_variance": prior["design"]["frozen_native_variance"],
        "errors":"Whole-chain delete-one jackknife and t(15) intervals after the fixed 240 fresh pairs. The proxy pilot and reference replay do not enter the holdout estimate.",
    }
    if PLAN.exists():
        if json.loads(PLAN.read_text())!=p:
            raise ArithmeticError("fixed matched-order plan changed")
    else:
        PLAN.write_text(json.dumps(p,indent=2)+"\n")
    return p,prior


def build():
    _, digest = EXTENSION["build"]()
    base = (HERE/"rank-magnetic-extension.cpp").read_text().rsplit("\nint main(",1)[0]
    circuit,_ = EXTENSION["ENGINE"]["build"]()
    cpp=HERE/"rank-magnetic-extension-order.cpp"
    key=sha256(digest.encode()+base.encode()+cpp.read_bytes()).hexdigest()[:16]
    folder=RAW/key
    folder.mkdir(parents=True,exist_ok=True)
    binary=folder/"rank-magnetic-extension-order"
    if not binary.exists():
        (folder/"rank-magnetic-extension-library.inc").write_text(base)
        subprocess.run(("c++","-std=c++20","-O3","-I",str(HERE),"-I",str(circuit.parent),"-I",str(folder),
                        str(cpp),"-o",str(binary)),check=True)
    subprocess.run((str(binary),"--self-test"),check=True)
    return binary,key


def verify_reference(binary,digest,p,prior):
    output=OUT/"rank-magnetic-extension-order-replay.json"
    if output.exists():
        saved=json.loads(output.read_text())
        if saved["digest"]==digest and saved.get("nonzero_source_and_cutoff_change"):
            return saved
    for meta in prior["raw"]:
        with np.load(EXTENSION["RAW"]/meta["file"],allow_pickle=False) as old:
            a=old["rows"][0]
        if a[3]>0 and a[4]!=a[3]:
            break
    else:
        raise ArithmeticError("positive old cutoff replay record unavailable")
    with TemporaryDirectory(dir=RAW) as temp:
        output_row=Path(temp)/"replay.bin"
        subprocess.run(tuple(map(str,(binary,*meta["seed"],12397,*p["frozen_prior_cuts"],0,BURN,1,output_row))),check=True)
        b=np.fromfile(output_row)
    np.testing.assert_allclose(b[[5,7,12,13,14]],[a[3],a[4]-a[3],a[10],a[8],a[9]],rtol=1e-8,atol=1e-13)
    replay={
        "digest":digest,"old_raw":meta["file"],"replayed_rows":1,
        "nonzero_source_and_cutoff_change":True,
        "checks":"Incoming Q3 source mean, old global cutoff gain, original variance draw, graph count and maximum CFTP horizon agree on the old amplitude and graph seed. The replay enters no estimate.",
    }
    output.write_text(json.dumps(replay,indent=2)+"\n")
    return replay


def chain(binary,digest,p,index,n,cutoff,phase):
    seeds=[int.from_bytes(sha256(f"{PHASE}:{phase}:{index}:{k}".encode()).digest()[:8],"big") for k in range(6)]
    dest=RAW/f"L32-order-{phase}-{index:02}-{n}-{digest}.npz"
    meta={"file":dest.name,"seeds":seeds,"pairs":n,"cutoff":cutoff,"phase":phase}
    if dest.exists():
        with np.load(dest,allow_pickle=False) as z:
            rows=z["rows"]
            old=json.loads(z["metadata"].item())
        if any(meta[k]!=old[k] for k in meta):
            raise ArithmeticError("cached screening design changed")
        meta=old
    else:
        temp=dest.with_suffix(".bin")
        begin=perf_counter()
        subprocess.run(tuple(map(str,(binary,*seeds,*p["frozen_prior_cuts"],cutoff,BURN,n,temp))),check=True)
        rows=np.fromfile(temp).reshape(n,18)
        meta["seconds"]=perf_counter()-begin
        pending=dest.with_suffix(".pending.npz")
        np.savez_compressed(pending,rows=rows,metadata=json.dumps(meta))
        pending.replace(dest)
        temp.unlink()
        print(f"{dest.name} {meta['seconds']:.2f}s",flush=True)
    if rows.shape!=(n,18) or not np.isfinite(rows).all():
        raise ArithmeticError("invalid rank-order record")
    np.testing.assert_array_equal(rows[:,1], np.where(rows[:,0]>=cutoff,1,LOW))
    np.testing.assert_allclose(rows[:,5],rows[:,8:11].sum(axis=1),rtol=1e-12,atol=1e-16)
    np.testing.assert_allclose(rows[:,6],(rows[:,8]-rows[:,9])/2,rtol=1e-12,atol=1e-16)
    np.testing.assert_allclose(rows[:,5]*rows[:,1],rows[:,15],rtol=1e-12,atol=1e-16)
    np.testing.assert_allclose(rows[:,6]*rows[:,1],rows[:,16],rtol=1e-12,atol=1e-16)
    return rows,meta


def cohort(binary,digest,p,phase,cutoff,workers):
    trains,n=(PILOT_CHAINS,PILOT_STEPS) if phase=="pilot" else (CHAINS,STEPS)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        jobs=[pool.submit(chain,binary,digest,p,index,n,cutoff,phase) for index in range(trains)]
        return [job.result() for job in jobs]


def ratio(a,b):
    return a/b if b>0 else np.nan


def frozen_screen(pilot):
    raw=np.concatenate([row for row,_ in pilot])
    cutoff=float(np.sort(raw[:,0])[int(len(raw)*0.75)])
    q=np.where(raw[:,0]>=cutoff,1,LOW)
    sq=raw[:,15]**2
    pair=(raw[:,3]!=raw[:,4])
    return {
        "cutoff":cutoff,
        "fully_counted_pilot_pairs":len(raw),
        "raw_pilot":[m for _,m in pilot],
        "pilot_design_expected_readout_fraction":float(q.mean()),
        "pilot_source_mass_in_high_score_stratum":float(ratio(raw[q==1,15].sum(),raw[:,15].sum())),
        "pilot_source_ESS_per_readout_gain_proxy":float(ratio(sq.mean(),(sq/q).mean()*q.mean())),
        "pilot_root_non_tie_fraction":float(pair.mean()),
    }


def estimates(r,v):
    m=r.mean(axis=0)
    k=4/v**2
    return {
        "incoming_K3_over_V2":k*m[5],
        "ordered_K4_over_V2":k*(m[5]+m[6]),
        "ordered_paired_gain_over_V2":k*m[6],
        "ordered_relative_gain":ratio(m[6],m[5]),
        "ordered_magnetic_gap":2*ratio(m[6],m[5]),
        "global314_K4_over_V2":k*(m[5]+m[7]),
        "global314_paired_gain_over_V2":k*m[7],
        "ordered_minus_global314_gain_over_V2":k*(m[6]-m[7]),
        "source_mass_at_higher_rank":ratio(m[8],m[5]),
        "source_mass_at_lower_rank":ratio(m[9],m[5]),
        "source_mass_at_ties":ratio(m[10],m[5]),
        "source_mass_at_nonties":ratio(m[8]+m[9],m[5]),
        "vacuum_pair_nontie":m[18],
        "vacuum_global314_disagreement":m[19],
        "source_mass_at_global314_disagreement":ratio(m[20],m[5]),
        "source_mass_in_high_score_stratum":ratio(m[21],m[5]),
        "source_score_high_stratum_fraction":m[22],
        "exact_readout_fraction":m[2],
        "mean_HT_normalization":m[23],
        "original_graph_draws_per_pair":m[13],
        "native_V_on_holdout":m[12],
    }


def ess(x):
    return float(ratio(x.sum()**2,np.dot(x,x)))


def lag_one(records,column):
    m=np.concatenate([r[:,column] for r,_ in records]).mean()
    a=np.concatenate([r[:-1,column]-m for r,_ in records])
    b=np.concatenate([r[1:,column]-m for r,_ in records])
    return float(ratio(np.dot(a,b),np.sqrt(np.dot(a,a)*np.dot(b,b))))


def condense(rows):
    nontie=rows[:,3]!=rows[:,4]
    global_diff=(rows[:,3]>=314)!=(rows[:,4]>=314)
    high=rows[:,1]==1
    return np.r_[rows.mean(axis=0),nontie.mean(),global_diff.mean(),(rows[:,5]*global_diff).mean(),
                 (rows[:,5]*high).mean(),high.mean(),np.mean(rows[:,2]/rows[:,1])]


def summarize(p,frozen,sample,replay):
    m=np.stack([condense(r) for r,_ in sample])
    v=p["frozen_native_variance"]["value"]
    e=estimates(m,v)
    delete=np.array([list(estimates(np.delete(m,j,axis=0),v).values()) for j in range(len(m))])
    err=np.sqrt((len(m)-1)*np.mean((delete-delete.mean(axis=0))**2,axis=0))
    raw=np.concatenate([r for r,_ in sample])
    def finite(x):
        return float(x) if np.isfinite(x) else None
    q=raw[:,1]
    raw_cost=q.mean()
    largest_pair=int(np.argmax(raw[:,5]))
    largest_chain=int(np.argmax(m[:,5]))
    source_second_fully_counted=np.mean(raw[:,5]**2*q)
    source_second_weighted=np.mean(raw[:,5]**2)
    gain_fully_counted=np.mean(raw[:,6]**2*q)-raw[:,6].mean()**2
    gain_weighted=np.mean(raw[:,6]**2)-raw[:,6].mean()**2
    result={
        "design":p,
        "frozen_screen":frozen,
        "verified_replay":replay,
        "raw_holdout":[meta for _,meta in sample],
        "exact_readout_pairs":int(raw[:,2].sum()),
        "average_design_readout_probability":float(raw_cost),
        "screen_source_ESS_efficiency_per_exact_readout":finite(ratio(source_second_fully_counted,raw_cost*source_second_weighted)),
        "screen_paired_gain_efficiency_per_exact_readout":finite(ratio(gain_fully_counted,raw_cost*gain_weighted)),
        "screen_efficiency_definition":"Estimate unscreened second moments by q times squared HT observations and divide by the observed HT second moment times mean inclusion probability. For the paired gain subtract the squared mean from each second moment.",
        "root_source_HT_pair_ESS":ess(raw[:,5]),
        "root_source_HT_chain_ESS":ess(m[:,5]),
        "identity_physical_window_HT_pair_ESS":ess(raw[:,17]),
        "largest_HT_pair_share":finite(ratio(raw[:,5].max(),raw[:,5].sum())),
        "largest_HT_chain_share":finite(ratio(m[:,5].max(),m[:,5].sum())),
        "ordered_relative_gain_without_largest_HT_pair":finite(
            ratio(raw[:,6].sum()-raw[largest_pair,6],raw[:,5].sum()-raw[largest_pair,5])),
        "ordered_relative_gain_without_largest_HT_chain":finite(
            ratio(m[:,6].sum()-m[largest_chain,6],m[:,5].sum()-m[largest_chain,5])),
        "pair_HT_source_weight_lag_one":finite(lag_one(sample,5)),
        "outer_native_window_variance_lag_one":finite(lag_one(sample,12)),
        "interval_basis":"Paired amplitudes, stratified source counting with exact inclusion weights, and whole-chain jackknife.",
        "max_exact_CFTP_horizon":int(raw[:,14].max()),
        "estimates":{
            key:{"value":finite(value),"se":finite(se),"ci95":[finite(value-T95*se),finite(value+T95*se)]}
            for (key,value),se in zip(e.items(),err)
        },
    }
    return result


def check_density():
    p=(Fraction(1,5),Fraction(1,4),Fraction(11,20))
    multiplier=[]
    for i in range(len(p)):
        multiplier.append(1+(sum(p[:i])-sum(p[i+1:]))/2)
    q=[Fraction(0)]*len(p)
    for i,a in enumerate(p):
        for j,b in enumerate(p):
            win=Fraction(1,2)+Fraction((i>j)-(i<j),4)
            q[i]+=a*b*win
            q[j]+=a*b*(1-win)
    assert all(u==v*d for u,v,d in zip(q,p,multiplier))
    assert all(multiplier[i+1]<=2*multiplier[i] for i in range(len(p)-1))
    return {"input": [str(x) for x in p],"ordered_output":[str(x) for x in q]}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=range(1,5),default=4)
    args=parser.parse_args()
    p,prior=design()
    binary,digest=build()
    replay=verify_reference(binary,digest,p,prior)
    pilot=cohort(binary,digest,p,"pilot",0,args.workers)
    frozen=frozen_screen(pilot)
    if FROZEN.exists() and json.loads(FROZEN.read_text())!=frozen:
        raise ArithmeticError("frozen source screening changed")
    FROZEN.write_text(json.dumps(frozen,indent=2)+"\n")
    print(f"Frozen screening from {frozen['fully_counted_pilot_pairs']} pilot pairs; expected readout fraction "
          f"{frozen['pilot_design_expected_readout_fraction']:.3f}",flush=True)
    held=cohort(binary,digest,p,"heldout",frozen["cutoff"],args.workers)
    seeds=[s for _,meta in [*pilot,*held] for s in meta["seeds"]]
    if len(set(seeds))!=len(seeds):
        raise ArithmeticError("fresh proposal streams overlap")
    result=summarize(p,frozen,held,replay)
    result["exact_three_rank_check"]=check_density()
    RESULT.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps(result["estimates"],indent=2),flush=True)


if __name__=="__main__":
    main()
