# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Calibrate the previous gate rates using independent zero-field spin overlaps."""

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from hashlib import sha256
import json
from math import log1p, sqrt
from pathlib import Path
import subprocess
from time import monotonic

import numpy as np


HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent/"output"
RAW = OUTPUT/"raw"/"height-boundary-gate"
PREVIOUS = OUTPUT/"height-boundary-gate-result.json"
REFERENCE = OUTPUT/"raw"/"overlap-domain"/"torus"/"L32"
FORMAT = "height-boundary-gate-h/1"
PAIRS = tuple(range(4,12))
SIDE,BETA,BURN,KEPT = 32,.221654626,1024,2048
GEOMETRIES = ((7,"trimmed",5,2),(7,"full",7,2),(6,"trimmed",4,3),(6,"full",6,3))
FIELDS = (*(f"archived_native_{j}" for j in range(8)),"archived_overlap_agreement",
          *(f"b{b}_{name}_{axis}" for b,name,_,_ in GEOMETRIES for axis in "xyz"))


def build():
    source,authoritative = (HERE/name for name in ("height-boundary-gate-h.cpp","overlap-domain-sampler.cpp"))
    data = authoritative.read_bytes()
    native_digest = sha256(data).hexdigest()
    digest = sha256(source.read_bytes()+data).hexdigest()[:16]
    folder = RAW/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"height-boundary-gate-h"
    if not binary.exists():
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-DNDEBUG","-Wall","-Wextra","-Wpedantic",
                        str(source),"-o",str(pending)],check=True)
        pending.replace(binary)
    subprocess.run([binary,"--self-test"],check=True)
    return binary,digest,native_digest


def replay(binary,index,native_digest):
    reference = REFERENCE/f"replica-{index:02d}.npz"
    with np.load(reference,allow_pickle=False) as archive:
        meta = json.loads(archive["metadata"].item())
        original = archive["sample"]
    expect = {"format":"native-overlap-domain/1","boundary":"torus","L":SIDE,"i":index,"split":"heldout",
              "beta":BETA,"sampler_sha256":native_digest,"settings":{"training":4,"heldout":8,"burn":BURN,"kept":KEPT}}
    if any(meta[key]!=value for key,value in expect.items()) or original.shape!=(KEPT,21):
        raise ValueError(f"unsuitable native calibration archive {reference}")
    seeds = meta["seeds"][:2]
    if len(set(seeds))!=2:
        raise ValueError(f"correlated replica seed choice in {reference}")
    out = binary.parent/f"L32-native-faces-{index:02d}-n{KEPT}.bin"
    if not out.is_file():
        pending = out.with_suffix(".bin.pending")
        subprocess.run([str(arg) for arg in (binary,*seeds,BURN,KEPT,pending)],check=True)
        pending.replace(out)
    data = np.fromfile(out,dtype="<f8").reshape(KEPT,len(FIELDS))
    if (not np.isfinite(data).all() or not np.array_equal(data[:,:8],original[:,:8])
            or not np.array_equal(data[:,8],original[:,20])):
        raise ValueError(f"native FK moments or overlap fraction changed in replay of {reference}")
    return data[:,9:].reshape(KEPT,len(GEOMETRIES),3),{
        "data":str(out.relative_to(OUTPUT)),"verified_native_archive":str(reference.relative_to(OUTPUT)),
        "independent_native_seeds":seeds,
    }


def independent_chain_mean(values):
    values = np.asarray(values)
    return {"value":float(values.mean()),"chain_se":float(values.std(ddof=1)/sqrt(len(values)))}


def transformed_mean(chains,transform):
    chains = np.asarray(chains)
    deleted = (chains.sum()-chains)/(len(chains)-1)
    trial = np.array([transform(x) for x in deleted])
    return {"value":float(transform(chains.mean())),"chain_se":float(sqrt((len(chains)-1)*trial.var()))}


def serial_diagnostic(draws):
    centered = draws-draws.mean(axis=1,keepdims=True)
    size = centered.shape[1]
    spectrum = np.fft.rfft(centered,n=2*size,axis=1)
    cov = np.fft.irfft(spectrum*spectrum.conj(),axis=1)[:,:size].mean(axis=0)/np.arange(size,0,-1)
    rho = cov/cov[0]
    # Positive pairs include lag zero; monotone truncation reduces noisy tails.
    pairs = (rho[0:512:2]+rho[1:512:2])
    accepted = []
    for pair in pairs:
        if pair<=0:
            break
        accepted.append(min(accepted[-1],pair) if accepted else pair)
    inflation = 2*sum(accepted)-1
    batches = {}
    for length in (16,64,256):
        means = draws.reshape(len(draws),size//length,length).mean(axis=2).ravel()
        batches[str(length)] = float(means.std(ddof=1)/sqrt(len(means)))
    return {"rho_lag_one":float(rho[1]),"variance_inflation_IAT_sweeps":float(inflation),
            "positive_pair_last_lag":2*len(accepted)-1,"approx_draw_ESS":float(draws.size/inflation),
            "consecutive_batch_SE_diagnostic":batches,
            "paired_second_half_minus_first_half":independent_chain_mean(draws[:,size//2:].mean(axis=1)
                                                                         -draws[:,:size//2].mean(axis=1))}


def summarize(data,gate):
    pooled = data.mean(axis=-1)
    estimates = {}
    calibration = {}
    for j,(b,name,width,separation) in enumerate(GEOMETRIES):
        draws = pooled[:,:,j]
        means = draws.mean(axis=1)
        if means.mean()<=0:
            raise ArithmeticError("mean face-pair overlap must be positive before calibrating gate rates")
        entry = {"width_sites":width,"normal_separation":separation,"face_sites":width**2,"face_pairs":width**4,
                 "H":independent_chain_mean(means),"sqrt_H":transformed_mean(means,sqrt),
                 "H_by_axis":{axis:independent_chain_mean(data[:,:,j,i].mean(axis=1)) for i,axis in enumerate("xyz")},
                 "each_pair_mean":means.tolist(),"autocorrelation":serial_diagnostic(draws)}
        estimates.setdefault(f"b{b}",{})[name] = entry
        if name!="trimmed":
            continue
        key = f"b{b}"
        arm = gate["geometry"][key]
        conditional = gate["estimates"][key]["native_unjoined"]
        calibration[key] = []
        for level,(geometric,rho) in enumerate(zip(arm["t_doses"],arm["rates"],strict=True)):
            real = None if rho==1 else transformed_mean(means,lambda h: -log1p(-rho)*sqrt(h))
            calibration[key].append({"previous_geometric_t":geometric,"rho":rho,"true_t":real,"true_t_is_infinite":rho==1,
                                     "archived_native_unjoined_reconnection":conditional[f"l{level}_hit_conditional"]})
    return estimates,calibration


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=2)
    args = parser.parse_args()
    binary,digest,native_digest = build()
    start = monotonic()
    results = [None]*len(PAIRS)
    with ThreadPoolExecutor(max_workers=args.workers) as workers:
        pending = {workers.submit(replay,binary,i,native_digest):j for j,i in enumerate(PAIRS)}
        for task in as_completed(pending):
            j = pending[task]
            results[j] = task.result()
            print(f"L32 native face pair {PAIRS[j]:02d} matched archive",flush=True)
    timing = binary.parent/"execution-meta.json"
    if not timing.is_file():
        timing.write_text(json.dumps({"wall_seconds":monotonic()-start,"workers":args.workers})+"\n")
    kept,manifest = zip(*results)
    seeds = [seed for item in manifest for seed in item["independent_native_seeds"]]
    if len(set(seeds))!=len(seeds):
        raise ValueError("the held-out pair replays reuse an original spin-chain seed")
    gate = json.loads(PREVIOUS.read_text())
    if (gate["L"],gate["beta"],gate["boundary"])!=(SIDE,BETA,"periodic"):
        raise ValueError("gate report and zero-field calibration use different hosts")
    estimates,calibration = summarize(np.stack(kept),gate)
    report = {"format":FORMAT,"source_digest":digest,"native_sampler_sha256":native_digest,"L":SIDE,"beta":BETA,
              "boundary":"torus","gate_reference":PREVIOUS.name,"raw":manifest,**json.loads(timing.read_text()),
              "independent_pairs":len(PAIRS),"replayed_heldout_pairs":PAIRS,"burn_sweeps_per_spin_chain":BURN,
              "kept_sweeps_per_pair":KEPT,"stride_sweeps":1,"verified_archived_spin_pair_rows":len(PAIRS)*KEPT,
              "measurement":"q(v)=sigma_a(v)sigma_b(v) for independent zero-field spins. At every translation and each normal direction multiply the sums of q on opposed aligned squares, then average translations and directions within each draw. Expectation is the unnormalized double sum of original G_T(x,y)^2. Trimmed width is b-2, full width b, and both use separation d-b+1. Finite H retains the full torus measure.",
              "averaging_and_error":"Use eight independent archived held-out SW pairs, each from the same seeds and thermalization as its existing audit. Pair means provide chain SE; true t and sqrt H use matched leave-one-pair jackknife. Serial diagnostics give lag-one covariance, positive-pair monotone integrated autocorrelation inflation and batch mean SE for reference. Spatial translates, axes and sequential sweeps are not counted as independent chains.",
              "rate_transform":"True t=-log(1-rho)*sqrt(H_trimmed), with propagated H error only. At rho=1 true t is infinite and encoded by true_t_is_infinite rather than a finite numeric value. Earlier reconnection measurements are copied unchanged.",
              "raw_binary_layout":{"dtype":"little-endian IEEE 754 binary64","columns":FIELDS},
              "H_estimates":estimates,"calibrated_gate_table":calibration}
    dest = OUTPUT/"height-boundary-gate-h-result.json"
    pending = dest.with_suffix(".pending")
    pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    pending.replace(dest)


if __name__ == "__main__":
    main()
