# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Keep the original tetrahedral windows fixed while changing the host box."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import permutations
import json
from math import fsum, hypot
from pathlib import Path
import subprocess

import numpy as np


HERE = Path(__file__).resolve().parent
RAW = HERE.parent/"output"/"raw"/"interior-window"
BINARY = RAW/"interior-window-sampler"
REPORT = HERE.parent/"output"/"interior-window-result.json"
FORMAT = "interior-window/1"
BETA = .221654626
CORNERS = (0,3,5,6)
AXES = (4,2,1)
PAIRS = ((0,0),(1,1),(2,2),(3,3),(0,1),(0,2),(0,3),(1,2),(1,3),(2,3))
WICK = ((0,1,2,3),(0,2,1,3),(0,3,1,2))
SCALES = {8:(8,),16:(8,16),32:(8,16,32),64:(16,32)}
KEPT = {8:8192,16:8192,32:8192,64:3072}
BURN = {8:1024,16:1024,32:1024,64:1024}
COLUMNS = ["V1","V2","V3","V4","C12","C13","C14","C23","C24","C34",
           "conditional_F","signed_F_audit","four_marks_same_cluster_mass"]


def write(path, record):
    pending=path.with_suffix(".pending")
    pending.write_text(json.dumps(record,indent=2,allow_nan=False)+"\n")
    pending.replace(path)


def replica(boundary, host, index, kept):
    directory=RAW/boundary/f"L{host}"
    directory.mkdir(parents=True,exist_ok=True)
    path=directory/f"interior-window-{kept}-replica-{index:02d}.json"
    seed=int.from_bytes(sha256(f"{FORMAT}:{boundary}:{host}:{index}".encode()).digest()[:8],"big")
    meta={"format":FORMAT,"L":host,"boundary":boundary,"beta":BETA,"seed":seed,"replica":index,
          "R":list(SCALES[host]),"burn":BURN[host],"kept":kept,"columns":COLUMNS}
    if path.exists():
        data=json.loads(path.read_text())
        if data["meta"]!=meta:
            raise RuntimeError(f"sample metadata differs in {path}")
        return np.array(data["bins"])
    process=subprocess.run([str(BINARY),str(host),boundary,str(BETA),str(seed),str(BURN[host]),str(kept),
                            *(str(x) for x in SCALES[host])],capture_output=True,text=True)
    if process.returncode:
        raise RuntimeError(process.stderr)
    rows=np.array([[float(x) for x in line.split()] for line in process.stdout.splitlines()])
    shape=(16,len(SCALES[host]),len(COLUMNS))
    rows=rows.reshape(shape)
    if (not np.isfinite(rows).all() or np.any(rows[:,:,:11]<-1e-12)
            or np.any(np.abs(rows)>1+1e-12)):
        raise RuntimeError(f"nonphysical four-window samples at {path}")
    write(path,{"meta":meta,"bins":rows.tolist()})
    return rows


def symmetry(boundary):
    centers=(0,) if boundary=="free" else CORNERS
    for perm in permutations(range(3)):
        for reflected_axes in centers:
            index=[]
            for corner in CORNERS:
                moved=sum(AXES[d] for d,source in enumerate(perm) if corner&AXES[source])
                index.append(CORNERS.index(moved^reflected_axes))
            yield np.array(index)


def cov_matrix(moment, symmetries):
    c=np.zeros((4,4))
    for (i,j),v in zip(PAIRS,moment):
        c[i,j]=c[j,i]=v
    return np.mean([c[np.ix_(order,order)] for order in symmetries],axis=0)


def wick(covariance):
    return fsum(covariance[a,b]*covariance[c,d] for a,b,c,d in WICK)


def delete_means(data):
    mean=data.mean(axis=0)
    return (len(data)*mean-data)/(len(data)-1)


def jackknife(values):
    values=np.asarray(values)
    return np.sqrt((len(values)-1)*np.mean((values-values.mean(axis=0))**2,axis=0))


def estimate(value,se):
    return {"value":float(value),"replica_se":float(se)}


def summarize(data,boundary):
    group=list(symmetry(boundary))

    def metrics(moment):
        c=cov_matrix(moment,group)
        v=np.trace(c)/4
        pair=wick(c)
        f,signed_f,quad=moment[10:]
        K=pair-f
        return np.array([v,pair,f,K,K/v**2,signed_f,(f-signed_f)/v**2,quad]),c

    point,c=metrics(data.mean(axis=0))
    leave=[metrics(row) for row in delete_means(data)]
    se=jackknife([row[0] for row in leave])
    cov_se=jackknife([row[1] for row in leave])
    summary={k:estimate(v,e) for k,v,e in zip(
        ("V","Wick","F","K","K_over_V_squared","signed_F_audit",
         "FK_minus_signed_F_over_V_squared","all_four_in_one_cluster_mass"),point,se)}
    summary.update(window_two_point=c.tolist(),window_two_point_replica_se=cov_se.tolist(),
                   replica_leave_one_V=[float(row[0][0]) for row in leave],
                   replica_leave_one_Wick=[float(row[0][1]) for row in leave],
                   replica_leave_one_F=[float(row[0][2]) for row in leave],
                   replica_leave_one_K=[float(row[0][3]) for row in leave])
    return summary


def comparisons(rows):
    by_key={(r["R"],r["L"],r["boundary"]):r for r in rows}
    references={R:r for (R,L,b),r in by_key.items() if R==L and b=="periodic"}
    for row in rows:
        ref=references.get(row["R"])
        if ref is None:
            continue
        rV=ref["V"]["value"]
        k=row["K"]["value"]
        if row is ref:
            normalized=row["K_over_V_squared"]
        else:
            numerator=jackknife(np.array(row["replica_leave_one_K"])/rV**2)
            denominator=jackknife(k/np.array(ref["replica_leave_one_V"])**2)
            normalized=estimate(k/rV**2,hypot(numerator,denominator))
        row["K_over_common_periodic_L_equal_R_V_squared"]=normalized
        row["common_reference_V"]=ref["V"]
    match=[]
    for (R,L,b),free in by_key.items():
        if b!="free" or (R,L,"periodic") not in by_key or R not in references:
            continue
        periodic=by_key[R,L,"periodic"]
        ref=references[R]
        f,p,v=free["K"]["value"],periodic["K"]["value"],ref["V"]["value"]
        f_leave=(np.array(free["replica_leave_one_K"])-p)/v**2
        p_variance=np.array(periodic["replica_leave_one_V"]) if periodic is ref else v
        p_leave=(f-np.array(periodic["replica_leave_one_K"]))/p_variance**2
        error=hypot(jackknife(f_leave),jackknife(p_leave))
        if periodic is not ref:
            error=hypot(error,jackknife((f-p)/np.array(ref["replica_leave_one_V"])**2))
        match.append({"R":R,"L":L,"free_minus_periodic_K_over_common_V_squared":
                      estimate((f-p)/v**2,error)})
    return sorted(match,key=lambda r:(r["R"],r["L"]))


def torus_return(rows):
    by_key={(r["R"],r["L"],r["boundary"]):r for r in rows}
    result=[]
    keys=("W_free_minus_F_torus_over_common_V_squared","W_free_over_W_torus",
          "W_free_minus_F_torus_raw","W_torus_minus_W_free_over_common_V_squared",
          "K_torus_over_common_V_squared","F_torus_over_W_torus")

    def measures(wf,wt,ft,v):
        return np.array(((wf-ft)/v**2,wf/wt,wf-ft,(wt-wf)/v**2,(wt-ft)/v**2,ft/wt))

    for (R,L,b),free in by_key.items():
        if b!="free":
            continue
        torus=by_key.get((R,L,"periodic"))
        ref=by_key.get((R,R,"periodic"))
        if (torus is None or ref is None or "replica_leave_one_Wick" not in free
                or "replica_leave_one_Wick" not in torus):
            continue
        wf=free["Wick"]["value"]
        wt=torus["Wick"]["value"]
        ft=torus["F"]["value"]
        v=ref["V"]["value"]
        free_leaves=[measures(w,wt,ft,v) for w in free["replica_leave_one_Wick"]]
        # At L=R the torus W, F and common V have the same chain indices.
        v_leaves=torus["replica_leave_one_V"] if ref is torus else [v]*torus["replicas"]
        torus_leaves=[measures(wf,w,f,a) for w,f,a in zip(
            torus["replica_leave_one_Wick"],torus["replica_leave_one_F"],v_leaves)]
        error=np.hypot(jackknife(free_leaves),jackknife(torus_leaves))
        if ref is not torus:
            error=np.hypot(error,jackknife([measures(wf,wt,ft,a) for a in ref["replica_leave_one_V"]]))
        center=measures(wf,wt,ft,v)
        result.append({"R":R,"L":L,"common_reference_V":ref["V"],
                       "W_free_raw":free["Wick"],"W_torus_raw":torus["Wick"],
                       "F_free_raw":free["F"],"F_torus_raw":torus["F"],
                       **{k:estimate(a,b) for k,a,b in zip(keys,center,error)}})
    return sorted(result,key=lambda r:(r["R"],r["L"]))


def update_comparisons(report):
    report["matched_host_boundary_comparisons"]=comparisons(report["size"])
    report["torus_to_infinite_lower_expression"]=torus_return(report["size"])
    report["torus_return_units"]="W_free - F_torus <= K_free <= K_infinite, all in the same original window weights"
    report["torus_return_error"]="independent whole-chain deletions, jointly preserving torus W,F,V when L=R"


def reanalyze():
    report=json.loads(REPORT.read_text())
    for row in report["size"]:
        boundary,L,R,kept=row["boundary"],row["L"],row["R"],row["kept_each"]
        values=[]
        for i in range(row["replicas"]):
            path=RAW/boundary/f"L{L}"/f"interior-window-{kept}-replica-{i:02d}.json"
            saved=json.loads(path.read_text())
            j=saved["meta"]["R"].index(R)
            values.append(np.asarray(saved["bins"])[:,j,:].mean(axis=0))
        row.update(summarize(np.array(values),boundary))
    update_comparisons(report)
    write(REPORT,report)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--host",type=int,nargs="+",choices=SCALES,default=[8,16,32])
    parser.add_argument("--boundary",nargs="+",choices=("free","periodic"),default=["free","periodic"])
    parser.add_argument("--replicas",type=int,default=8)
    parser.add_argument("--kept",type=int)
    parser.add_argument("--reanalyze",action="store_true",help="read the existing raw chains without sampling")
    args=parser.parse_args()
    if args.reanalyze:
        reanalyze()
        return
    if args.replicas<3 or (args.kept is not None and (args.kept<16 or args.kept%16)):
        parser.error("at least three replicas and retained sweeps divisible by 16 are required")
    RAW.mkdir(parents=True,exist_ok=True)
    source=HERE/"interior-window-sampler.cpp"
    if not BINARY.exists() or BINARY.stat().st_mtime<source.stat().st_mtime:
        subprocess.run(["c++","-std=c++20","-O3","-DNDEBUG","-Wall","-Wextra","-Wpedantic",
                        str(source),"-o",str(BINARY)],check=True)
    subprocess.run([str(BINARY),"--self-test"],check=True)
    old=json.loads(REPORT.read_text()) if REPORT.exists() else {"size":[]}
    report={"format":FORMAT,"beta":BETA,"model":"unmodified nearest-neighbor Ising",
            "windows":"product bump with axial radius R/6. Four centers L/2 +/- R/4 on each axis, even high-bit corners",
            "boundary_symmetry":"axis permutations for both; even-axis inversions about host center additionally for torus",
            "estimator":"exact conditional FK second and fourth window moments, averaged on independent SW chains",
            "errors":"whole-chain delete one. Common fixed-R variance comes from the independent periodic L=R panel",
            "size":old["size"]}
    with ThreadPoolExecutor(2) as tasks:
        for L in sorted(set(args.host)):
            keep=args.kept or KEPT[L]
            for boundary in dict.fromkeys(args.boundary):
                jobs=[tasks.submit(replica,boundary,L,i,keep) for i in range(args.replicas)]
                measurements=np.stack([job.result().mean(axis=0) for job in jobs])
                for j,R in enumerate(SCALES[L]):
                    data={"R":R,"L":L,"L_over_R":L/R,"boundary":boundary,"replicas":args.replicas,
                          "kept_each":keep,"burn":BURN[L],**summarize(measurements[:,j],boundary)}
                    report["size"]=[r for r in report["size"] if (r["boundary"],r["R"],r["L"])!=(boundary,R,L)]+[data]
                    print(f"{boundary} L{L} R{R}: {data['K_over_V_squared']}, V {data['V']}",flush=True)
                report["size"].sort(key=lambda r:(r["R"],r["L"],r["boundary"]))
                update_comparisons(report)
                write(REPORT,report)


if __name__=="__main__":
    main()
