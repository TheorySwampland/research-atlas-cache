# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///

"""Independent FK root control variates for the frozen, full free-box hub path."""

import argparse
from itertools import product
import json
from math import sqrt
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
RETURN = runpy.run_path(str(HERE/"hub-path-return.py"))
PATH = RETURN["PATH"]
HUB = RETURN["HUB"]
SCALE = PATH["SCALE"]
T = np.array(RETURN["T"])
ROOT = np.array((.5, 1.))
FIELDS = ROOT[:, None]*np.sqrt(T)[None, :]
LEFT, RIGHT = PATH["LEFT"], PATH["RIGHT"]
MOMENTS = ("Z", "C12", "C13", "C14", "C23", "C24", "C34",
           "P--", "P-+", "P+-", "P++", "N1", "N2", "N3", "N4")
OUTPUT = HERE.parent/"output"/"hub-path-control-result.json"


def average(rows):
    return np.mean(rows, axis=0)


def omitted(rows):
    return [(len(rows)*average(rows)-r)/(len(rows)-1) for r in rows]


def jackknife(rows):
    values = np.array(rows)
    return np.sqrt((len(values)-1)*np.mean((values-values.mean(axis=0))**2, axis=0))


def orbit_moment(group, h, unit):
    """Exact conditional moments of the product tilt over independent FK group signs."""
    x, y = group[:, :, :4], group[:, :, 4]
    argument = h*y
    z = np.cosh(argument).prod(axis=1)
    bias = np.tanh(argument)
    k2 = 1-bias*bias
    k3 = -2*bias*k2
    k4 = -2*k2*(1-3*bias*bias)
    mean = np.einsum("ng,ngi->ni",bias,x)
    pair = mean[:, LEFT]*mean[:, RIGHT] + np.einsum(
        "ng,ngi,ngi->ni", k2, x[:, :, LEFT], x[:, :, RIGHT])
    prefactor = float(SCALE["H"])/(2*unit)
    probes = []
    for eps, delta in SCALE["PROBE_SIGNS"]:
        u = x[:, :, 0] + eps*x[:, :, 1]
        v = x[:, :, 2] + delta*x[:, :, 3]
        mu = mean[:, 0]+eps*mean[:, 1]
        mv = mean[:, 2]+delta*mean[:, 3]
        uu = np.sum(k2*u*u, axis=1)
        vv = np.sum(k2*v*v, axis=1)
        uv = np.sum(k2*u*v, axis=1)
        uuv = np.sum(k3*u*u*v, axis=1)
        uvv = np.sum(k3*u*v*v, axis=1)
        uuvv = np.sum(k4*u*u*v*v, axis=1)
        second_u = uu+mu*mu
        second_v = vv+mv*mv
        mixed_four = (second_u*second_v + 4*mu*mv*uv + 2*mv*uuv + 2*mu*uvv
                      + 2*uv*uv + uuvv)
        probes.append(1+prefactor*(second_u+second_v)+prefactor**2*mixed_four)
    terms = np.column_stack((np.ones(len(x)),pair,np.array(probes).T,mean))
    return np.mean(z[:, None]*terms,axis=0)


def raw_moment(marks, y, h, marked, prefix):
    arg = h*y
    z = np.cosh(arg)
    odd = np.sinh(arg)
    xpair = marks[:, LEFT]*marks[:, RIGHT]
    even = np.column_stack((np.ones(len(y)),xpair,marked))
    return np.mean(np.column_stack((z[:,None]*even,odd[:,None]*marks))*prefix[:,None], axis=0)


def prefix_at(samples, side, frozen):
    return np.array([np.exp(sum(PATH["action_layer"](samples,side,stage,t)[0] for stage in frozen))
                     for t in T])


def load_raw(side, frozen):
    train = [PATH["replica"]("free",side,i) for i in PATH["TRAIN"]]
    holdout = [PATH["replica"]("free",side,i) for i in PATH["HOLDOUT"]]
    train_prefix = prefix_at(train,side,frozen)
    hold_prefix = prefix_at(holdout,side,frozen)
    center = train_prefix.mean(axis=(1,2))
    norm = HUB["training"](side,"free")
    v = norm["V0_training"]
    sd = norm["sd_original_total_mean_training"]
    mark = np.stack([r.marks for r in holdout])
    marks_positive = SCALE["physical_observations"](mark,v)
    raw_root, raw_full, correction, root_y = [], [], [], []
    ess = np.zeros_like(FIELDS)
    for i, replica in enumerate(PATH["HOLDOUT"]):
        carrier, raw_file = HUB["raw_native"]("free",side,replica)
        if str(raw_file.relative_to(HERE.parent/"output")) != holdout[i].source or not np.array_equal(mark[i],carrier[:,0,:4]):
            raise ValueError("prefix carrier and root sample do not refer to identical native configurations")
        y = carrier[:,0,4]/sd
        root_y.append(y)
        raw_root.append(np.array([[raw_moment(mark[i],y,h,marks_positive[i],np.ones_like(y))
                                   for h in row] for row in FIELDS]))
        raw_full.append(np.array([[raw_moment(mark[i],y,h,marks_positive[i],hold_prefix[j,i])
                                   for j,h in enumerate(row)] for row in FIELDS]))
        correction.append(np.array([[raw_moment(mark[i],y,h,marks_positive[i],hold_prefix[j,i]-center[j])
                                     for j,h in enumerate(row)] for row in FIELDS]))
    roots = np.stack(raw_root)
    full = np.stack(raw_full)
    delta = np.stack(correction)
    analytic = delta + center[None,None,:,None]*roots
    np.testing.assert_allclose(analytic,full,atol=5e-13,rtol=1e-12)
    y = np.stack(root_y)
    for a,row in enumerate(FIELDS):
        for b,h in enumerate(row):
            weight = hold_prefix[b]*np.cosh(h*y)
            ess[a,b] = weight.mean()**2/(weight**2).mean()
    return {"full":full,"root":roots,"delta":delta,"center":center,"norm":norm,
            "variance":np.mean(mark**2,axis=(1,2)),"paths":[r.source for r in holdout],
            "validation_prefix_sd":hold_prefix.std(axis=(1,2)),
            "validation_prefix_ESS":hold_prefix.mean(axis=(1,2))**2/(hold_prefix**2).mean(axis=(1,2)),
            "validation_full_ESS":ess,"maximum_split_roundoff":float(np.max(np.abs(analytic-full)))}


def project(positive, unit):
    # The four positive probe weights project to M1 M2 M3 M4 exactly.
    four = SCALE["four_from_partitions"](positive[...,7:11])*unit**2
    return np.concatenate((positive[...,:7],four[...,None],positive[...,11:]),axis=-1)


def evaluate(rows,variance,unit):
    primitive = project(rows,unit)
    return [RETURN["read"](primitive[i],variance) for i in range(len(ROOT))]


def summarize(center, list_leaves):
    result = []
    for i,row in enumerate(center):
        record = {}
        for key,value in row.items():
            errors = [jackknife([leave[i][key] for leave in deletes]) for deletes in list_leaves]
            error = sqrt(sum(float(e*e) for e in errors))
            record[key] = {"value":float(value),"replica_se":error}
            if len(errors)>1:
                record[key]["raw_replica_se"] = float(errors[0])
                record[key]["orbit_replica_se"] = sqrt(sum(float(e*e) for e in errors[1:]))
        result.append(record)
    return result


def independent_orbit(side, replica, panel):
    if panel=="long32":
        filename = HERE.parent/"output"/"raw"/"hub-path-control"/f"hub-path-control-free-L{side}-orbit-{replica:02d}.npz"
        with np.load(filename,allow_pickle=False) as file:
            meta = json.loads(file["metadata"].item())
            group = file["orbit"]
        if (meta["format"]!="hub-path-root-orbit/1" or meta["J"]!=SCALE["BETA"]
                or meta["L"]!=side or meta["replica"]!=replica or meta["mark_corners"]!=SCALE["CORNERS"]
                or group.shape!=(meta["kept"],16,5)):
            raise ValueError(f"unexpected independent long orbit {filename}")
    else:
        group,filename = HUB["raw_native"]("free",side,replica,orbit=True,confirmation=panel=="long")
    return group,filename


def make_panel(side,raw,panel):
    unit=raw["norm"]["V0_training"]
    sd=raw["norm"]["sd_original_total_mean_training"]
    moments, variance, original, files, counts = [], [], [], [], []
    for i in PATH["HOLDOUT"]:
        group,source=independent_orbit(side,i,panel)
        group=group.copy()
        group[:,:,4]/=sd
        variance.append(float(np.mean(np.sum(group[:,:,:4]**2,axis=1))))
        moments.append(np.array([[orbit_moment(group,h,unit) for h in row] for row in FIELDS]))
        original.append(orbit_moment(group,0.,unit))
        files.append(str(source.relative_to(HERE.parent/"output")))
        counts.append(len(group))
    orbit=np.stack(moments)
    variance=np.array(variance)
    raw_mean=average(raw["delta"])
    root_mean=raw["center"][:,None]*average(orbit)
    combination=raw_mean+root_mean
    center=evaluate(combination,average(variance),unit)
    raw_leaves=[evaluate(delta+root_mean,average(variance),unit) for delta in omitted(raw["delta"])]
    orbit_leaves=[evaluate(raw_mean+raw["center"][:,None]*root,v,unit)
                  for root,v in zip(omitted(orbit),omitted(variance))]
    summary=summarize(center,[raw_leaves,orbit_leaves])
    native0=np.stack(original)

    def direct0(row,v):
        row=project(row,unit)
        return (sum(row[1+i]*row[1+j] for i,j in PATH["MATCHINGS"])-row[0]*row[7])/(row[0]*v)**2

    base_original = direct0(average(native0),average(variance))
    original_se = jackknife([direct0(m,v) for m,v in zip(omitted(native0),omitted(variance))])
    raw_root_audit = average(raw["root"])-average(orbit)
    raw_root_se = np.hypot(jackknife(omitted(raw["root"])),jackknife(omitted(orbit)))
    result={"panel":panel,"independent_orbit_sources":files,"independent_orbit_kept_each":counts,
            "independent_original_window_variance": {"value":float(average(variance)),
                                                     "replica_se":float(jackknife(omitted(variance)))},
            "native_K_audit_from_positive_probes": {"value":float(base_original),"replica_se":float(original_se)},
            "summary":summary,
            "raw_correction_moments":np.asarray(raw_mean,dtype=float).tolist(),
            "scaled_root_orbit_moments":np.asarray(root_mean,dtype=float).tolist(),
            "combined_moments":np.asarray(combination,dtype=float).tolist(),
            "combined_projected_Z_C_F_N":np.asarray(project(combination,unit),dtype=float).tolist(),
            "raw_root_minus_independent_orbit_moments":np.asarray(raw_root_audit,dtype=float).tolist(),
            "raw_root_minus_independent_orbit_replica_se":np.asarray(raw_root_se,dtype=float).tolist()}
    return result,{"orbit":orbit,"variance":variance,"count":sum(counts)}


def pool_panels(raw,panels,records):
    # Keep the cohort weights fixed at their observed sample counts, including
    # when deleting an individual chain. The shared raw correction enters once.
    count=np.array([r["count"] for r in records])
    weight=count/count.sum()
    center={key:sum(w*average(r[key]) for w,r in zip(weight,records)) for key in ("orbit","variance")}
    unit=raw["norm"]["V0_training"]
    raw_mean=average(raw["delta"])
    root_mean=raw["center"][:,None]*center["orbit"]
    combined=raw_mean+root_mean
    leaves=[[evaluate(delta+root_mean,center["variance"],unit) for delta in omitted(raw["delta"])]]
    for w,panel in zip(weight,records):
        leaves.append([evaluate(combined+w*raw["center"][:,None]*(root-average(panel["orbit"])),
                                center["variance"]+w*(v-average(panel["variance"])),unit)
                       for root,v in zip(omitted(panel["orbit"]),omitted(panel["variance"]))])
    return {"panel":"pooled_fixed_sample_count_weights",
            "panel_weights":{name:float(w) for name,w in zip(panels,weight)},
            "independent_original_window_variance":float(center["variance"]),
            "summary":summarize(evaluate(combined,center["variance"],unit),leaves)}


def run_side(side,saved):
    source=next(r for r in saved["size"] if r["L"]==side and r["boundary"]=="free")
    raw=load_raw(side,source["frozen_prefix"])
    v=raw["norm"]["V0_training"]
    direct=evaluate(average(raw["full"]),average(raw["variance"]),v)
    direct_leaves=[evaluate(row,var,v) for row,var in zip(omitted(raw["full"]),omitted(raw["variance"]))]
    # Verify the original raw calculation before replacing its root contribution.
    for i,row in enumerate(direct):
        archive=source["terminal"][i]["summary"]
        for key,value in row.items():
            if abs(value-archive[key]["value"])>1e-10:
                raise ValueError(f"frozen raw path did not replay L{side} {key}")
    panels=["short"]
    if side in (8,16):
        panels.append("long")
    elif (HERE.parent/"output"/"raw"/"hub-path-control"/"hub-path-control-free-L32-orbit-07.npz").exists():
        panels.append("long32")
    results,records=map(list,zip(*(make_panel(side,raw,panel) for panel in panels)))
    if side==32 and "long32" in panels:
        path=HERE.parent/"output"/"current-geometry-result.json"
        if path.exists():
            currents=json.loads(path.read_text())
            independent=next(row for row in currents["size"] if row["boundary"]=="free" and row["L"]==32)
            audit=independent["K_over_native_V_squared"]["K_full_union"]
            result=results[panels.index("long32")]
            original=result["native_K_audit_from_positive_probes"]
            result["independent_original_current_reference"]={
                "source":path.name,"normalized_K":audit,
                "orbit_minus_current":float(original["value"]-audit["value"]),
                "combined_replica_se":float(np.hypot(original["replica_se"],audit["replica_se"]))}
    pooled=pool_panels(raw,panels,records) if len(results)>1 else None
    for p in results:
        cell=[s["return_0.0625_0.25"] for s in p["summary"]]
        print(f"free L{side} {p['panel']}: {cell}",flush=True)
    if pooled is not None:
        print(f"free L{side} pooled: {[s['return_0.0625_0.25'] for s in pooled['summary']]}",flush=True)
    return {"L":side,"boundary":"free","frozen_prefix":source["frozen_prefix"],
            "raw_correction_samples":raw["paths"],"frozen_training_normalizations":raw["norm"],
            "frozen_c_training_prefix_means":raw["center"].tolist(),
            "raw_prefix_weight_sd":raw["validation_prefix_sd"].tolist(),
            "raw_prefix_ESS_fraction":raw["validation_prefix_ESS"].tolist(),
            "raw_full_path_ESS_fraction":raw["validation_full_ESS"].tolist(),
            "raw_only_summary_replayed":summarize(direct,[direct_leaves]),
            "maximum_raw_control_split_roundoff":raw["maximum_split_roundoff"],"orbit_panel":results,
            "pooled_independent_orbit_panels":pooled}


def self_test():
    # Compare exact tilted sign cumulants with literal enumeration on a
    # nontrivial multicomponent group carrying all four marked windows.
    group=np.array([[[.2,0.,.3,.1,.5],[.4,.2,0.,.1,.3],
                     [0.,.2,.2,.2,-.2],[.1,.05,.1,0.,.25]]])
    states=np.array(list(product((-1,1),repeat=group.shape[1]))) @ group[0]
    marks,y=states[:,:4],states[:,4]
    unit=.4
    probes=SCALE["physical_observations"](marks[None,...],unit)[0]
    for h in (0.,.125,.5,1.):
        literal=raw_moment(marks,y,h,probes,np.ones_like(y))
        np.testing.assert_allclose(orbit_moment(group,h,unit),literal,atol=5e-15,rtol=1e-13)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--side",type=int,nargs="+",choices=(8,16,32),default=[8,16,32])
    args=parser.parse_args()
    self_test()
    path=HERE.parent/"output"/"hub-path-return-result.json"
    saved=json.loads(path.read_text())
    old=json.loads(OUTPUT.read_text()) if OUTPUT.exists() else {"size":[]}
    report={"format":"full-hub-path-control/1","scope":"frozen full ferromagnetic path in the original free box",
            "frozen_schedule_source":path.name,"t":T.tolist(),"root_strength_at_t1":ROOT.tolist(),
            "primitive_moment_order":list(MOMENTS),"projected_moment_order":["Z",*MOMENTS[1:7],"F",*MOMENTS[11:]],
            "control":"c times independent FK root-only moments plus E_raw[(prefix-c)*root_only]",
            "source_probes":"same four positive quadratic probe products as frozen raw path",
            "return":"B=Z^4*(K-2*product(m_i)) in native variance units; return=(B(t1)-(t1/t2)*B(t2))/(1-t1/t2)",
            "error":"separate native raw and independent FK whole-chain omissions, recomputing nonlinear B and return; variances added",
            "size":old["size"]}
    for side in sorted(set(args.side)):
        row=run_side(side,saved)
        report["size"]=sorted([r for r in report["size"] if r["L"]!=side]+[row],key=lambda r:r["L"])
        SCALE["write"](OUTPUT,report)


if __name__=="__main__":
    main()
