# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Estimate the linear gate certificate for the original four distinct magnetic windows."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from time import monotonic

import numpy as np


SCRIPT = Path(__file__).resolve().parent
OUTPUT = SCRIPT.parent / "output"
ARCHIVE = OUTPUT / "native-bypass-four-tip-result.json"
ORDERED = OUTPUT / "native-ordered-core-result.json"
DESTINATION = OUTPUT / "native-root-overlap-four-result.json"
FORMAT = "native-root-overlap-four/1"
SIZES = (16,32,64)
REPORTS = {16: 96, 32: 72, 64: 48}
RECOLORS = {16: 8, 32: 6, 64: 4}
DYADIC = (1,2,4,8,16,32,64)
SCORES = ["full_physical", "exterior", "single_site_potential", *[f"T{l}" for l in DYADIC]]
ARCHIVED_ORDER = ("F","FK_G01","FK_G02","FK_G03","FK_G12","FK_G13","FK_G23")
BLUE = (6,5,4)


def seed(L, group, label):
    return int.from_bytes(sha256(f"{FORMAT}:L{L}:group{group}:{label}".encode()).digest()[:8], "big")


def build(archive, *, red_distance=False, product_gates=False, reweight=False):
    sources = [SCRIPT / name for name in (
        "native-root-overlap-four.cpp","native-root-overlap-gate.cpp","native-root-overlap.cpp",
        "native-ordered-core.cpp","native-bypass-wide-root-fk.cpp","native-bypass-repeat-soft-seam.cpp",
        "native-bypass-repeat-calibration-clean.hpp","native-bypass-repeat-calibration.hpp","native-bypass-repeat.cpp",
    )]
    includes = {p.name: p.read_bytes() for p in sorted(archive.glob("*.inc"))}
    if len(includes)!=5:
        raise ValueError("five frozen FK library includes are required")
    for path in sources[1:5]:
        body, delimiter, _ = path.read_bytes().partition(b"\nint main(")
        if not delimiter:
            raise ValueError(f"missing CLI boundary in {path.name}")
        if path.stem=="native-ordered-core":
            prefix = b"namespace native_ordered_core {"
            _, found, body = body.partition(prefix)
            if not found:
                raise ValueError("missing ordered source sampler namespace")
            body = prefix + body
        includes[f"{path.stem}-lib.inc"] = body
    if sum((red_distance, product_gates, reweight))>1:
        raise ValueError("select one four-window observer")
    suffix, flags, headers = "", [], []
    if red_distance:
        suffix = "-red-distance"
        flags.append("-DNATIVE_ROOT_OVERLAP_FOUR_RED_DISTANCE")
        headers.extend((SCRIPT/"native-star-window-mass.hpp", SCRIPT/"native-star-red-distance.hpp"))
    if product_gates:
        suffix = "-product-gate"
        flags.append("-DNATIVE_ROOT_OVERLAP_FOUR_PRODUCT_GATES")
        headers.append(SCRIPT/"native-root-overlap-four-product-gate.hpp")
    if reweight:
        suffix = "-reweight"
        flags.append("-DNATIVE_ROOT_OVERLAP_FOUR_REWEIGHT")
        headers.append(SCRIPT/"native-root-overlap-four-reweight.hpp")
    digest = sha256(b"".join(p.read_bytes() for p in [*sources, *headers])+b"".join(includes.values())+
                    " ".join(flags).encode()).hexdigest()[:16]
    folder = OUTPUT/"raw"/f"native-root-overlap-four{suffix}"/digest
    folder.mkdir(parents=True,exist_ok=True)
    binary = folder/"native-root-overlap-four"
    if not binary.is_file():
        for name,body in includes.items():
            (folder/name).write_bytes(body)
        pending = binary.with_suffix(".pending")
        subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic","-Wno-unused-function",
                        *flags,"-I",str(folder),"-I",str(SCRIPT),str(sources[0]),"-o",str(pending)],check=True)
        pending.replace(binary)
    return binary,digest


def group(binary, archive, L, g, old, reports, recolors):
    i = g["group"]
    kept,burn = archive["retained_per_chain"],archive["burn_per_chain"]
    prior = np.array([np.fromfile(OUTPUT/c["data"],dtype="=f8").reshape(kept,-1)[:,:7] for c in g["chains"]])
    group_stats = prior.mean(axis=(0,1))
    old_by_pair = [[],[],[]]
    if old:
        plan_lines = (OUTPUT/old["plan"]).read_text().splitlines()
        plan = [list(map(int,s.split())) for s in plan_lines[1:]]
        moments = np.fromfile(OUTPUT/old["moments"],dtype="=f8").reshape(len(plan),-1)
        for row,(a,t,j,se,sp,*_) in enumerate(plan):
            old_by_pair[j-1].append(((a,t,j,se,sp),moments[row,4:6]))
    start = monotonic()
    expected, selections, lines, verified, population_ess = [],[],[],{},[]
    old_rows = []
    for j in range(1,4):
        p = prior[:,:,j].ravel()
        prob = p/p.sum()
        population_ess.append(float(p.sum()**2/(p@p)))
        rng = np.random.default_rng(seed(L,i,f"red-pair-{j}"))
        blue = np.random.default_rng(seed(L,i,f"unweighted-blue-for-{j}"))
        count = len(old_by_pair[j-1])
        if reports<count:
            raise ValueError("reports must include all original weighted red reports")
        red = list(old_by_pair[j-1])
        for r,draw in enumerate(rng.choice(len(p),size=reports-count,p=prob,replace=True)):
            a,t = divmod(int(draw),kept)
            red.append(((a,t,j,seed(L,i,f"ends-{j}-{r}"),seed(L,i,f"parity-{j}-{r}")),None))
        draws=[]
        for (a,t,j,se,sp),ends in red:
            b = int(blue.choice([x for x in range(3) if x!=a]))
            u = int(blue.integers(kept))
            if ends is not None:
                verified[len(expected)] = ends
                old_rows.append(len(expected))
            expected.append((a,t,j,b,u,prior[a,t,j]))
            lines.append(" ".join(map(str,(a,t,j,b,u,se,sp))))
            draws.append((a,t))
        selections.append(len(set(draws)))

    raw = binary.parent/f"R{L//2}-group{i:02d}-red{reports}-k{recolors}.bin"
    plan_file = raw.with_suffix(".plan")
    recolor_seed = seed(L,i,"recolor")
    if not raw.is_file():
        plan_file.write_text(f"{len(lines)}\n"+"\n".join(lines)+"\n")
        pending = raw.with_suffix(".bin.pending")
        cmd = (binary,L,L//2,burn,kept,*(c["SW"] for c in g["chains"]),recolor_seed,recolors,plan_file,pending)
        subprocess.run(list(map(str,cmd)),check=True,timeout=170)
        pending.replace(raw)
    rows = np.fromfile(raw,dtype="=f8").reshape(3*reports,42)
    expect = np.asarray(expected)
    if not np.array_equal(rows[:,:5],expect[:,:5]) or not np.allclose(rows[:,5],expect[:,5],rtol=2e-14,atol=2e-15):
        raise ValueError("replayed red source weight or independent role changed")
    for r,e in verified.items():
        if not np.array_equal(rows[r,6:8],e):
            raise ValueError("original ordered source endpoints did not replay")

    levels = [l for l in DYADIC if l<=L]
    names = SCORES[:3+len(levels)]
    data = rows[:,[8,9,*range(12,13+len(levels))]].reshape(3,reports,len(names))
    variances = rows[:,[10,11,*range(27,28+len(levels))]].reshape(data.shape)
    if (not np.isfinite(rows).all() or (data<0).any() or (variances<0).any()
            or (np.diff(data[...,3:],axis=-1)<-2e-12).any() or (data[...,0]+2e-12<data[...,1]).any()):
        raise ValueError("positive full and gate-mass audit failed")
    a,b = expect[:,3:5].T.astype(int)
    ordinary_blue = prior[a,b,np.repeat(BLUE,reports)]
    channel = data.mean(axis=1)
    color_var = variances.sum(axis=1)/reports**2
    mu_blue = ordinary_blue.reshape(3,reports).mean(axis=1)
    return {
        "group":i,"archive_stats":group_stats.tolist(),"chain_data":[c["data"] for c in g["chains"]],
        "ordered_plan":old["plan"] if old else None,"original_ordered_rows_verified":len(verified),
        "plan":str(plan_file.relative_to(OUTPUT)),"raw":str(raw.relative_to(OUTPUT)),
        "recolor_seed":recolor_seed,"reports_per_pair":reports,"recolors":recolors,"elapsed_seconds":monotonic()-start,
        "direct_reports_with_positive_mass":{k: np.count_nonzero(data[...,n],axis=1).tolist() for n,k in enumerate(names)},
        "archive_frame_weight_ESS":population_ess,"red_unique_slots_by_pair":selections,
        "scores_by_pair":dict(zip(names,channel.T.tolist(),strict=True)),
        "recolor_variance_by_pair":dict(zip(names,color_var.T.tolist(),strict=True)),
        "ordinary_blue_by_pair":mu_blue.tolist(),
        "ordered_subset_scores_by_pair":dict(zip(names,data[:,:len(old_rows)//3].mean(axis=1).T.tolist(),strict=True)) if old_rows else None,
    }


def summary(rows,L):
    levels = [l for l in DYADIC if l<=L]
    names = tuple(rows[0]["scores_by_pair"])

    def point(keep):
        archive=np.array([r["archive_stats"] for r in keep])
        red,other = archive[:,1:4],archive[:,BLUE]
        n=len(archive)
        W_pair=(red.sum(axis=0)*other.sum(axis=0)-(red*other).sum(axis=0))/(n*(n-1))
        W=W_pair.sum()
        F=archive[:,0].mean()
        K=(W-F)/W
        x={"W":W,"F":F,"K_over_W":K,
           "coupled_ordinary_blue_over_W":(red*np.array([r["ordinary_blue_by_pair"] for r in keep])).sum()/(n*W)}
        for k in names:
            channel = (red*np.array([r["scores_by_pair"][k] for r in keep])).sum(axis=0)/(n*W)
            m=channel.sum()
            x[k+"_over_W"]=m
            if k!="single_site_potential":
                x[k+"_linear_K_lower_over_W"]=2*m/3
            for j,v in enumerate(channel,1):
                x[f"{k}_over_W_pair_0{j}"]=v
        for k in ("full_physical", "exterior", *[f"T{a}" for a in levels]):
            x[k+"_share_of_full_physical"]=x[k+"_over_W"]/x["full_physical_over_W"]
        x["K_minus_2L_over_3W"]=K-2*x["full_physical_over_W"]/3
        x["L_minus_K_over_W"]=x["full_physical_over_W"]-K
        x["exterior_minus_full_red_gate_over_W"]=x["exterior_over_W"]-x[f"T{L}_over_W"]
        return x

    center=point(rows)
    deleted=[point([row for row in rows if row["group"]!=r["group"]]) for r in rows]
    errors=np.sqrt((len(rows)-1)*np.var([list(r.values()) for r in deleted],axis=0))
    estimates={k:{"value":float(v),"group_se":float(e)} for (k,v),e in zip(center.items(),errors,strict=True)}
    red=np.array([r["archive_stats"][1:4] for r in rows])
    norm=len(rows)*center["W"]
    for k in names:
        variance=np.array([r["recolor_variance_by_pair"][k] for r in rows])
        estimates[k+"_over_W"]["conditional_recolor_se"]=float(np.sqrt((red**2*variance).sum())/norm)
    return {"R":L//2,"L":L,"levels":levels,"estimates":estimates,"raw":rows,"leave_one_group_out":deleted}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size",type=int,nargs="+",choices=SIZES,default=SIZES)
    parser.add_argument("--reports",type=int,help="override red reports per pairing and original group")
    args=parser.parse_args()
    if args.reports is not None and args.reports<5:
        parser.error("at least five reports per pairing are required to preserve the saved draws")
    archive=json.loads(ARCHIVE.read_text())
    original=json.loads(ORDERED.read_text())
    if tuple(archive["raw_columns"][:7])!=ARCHIVED_ORDER:
        raise ValueError("the original six source covariance column labels changed")
    prior={(c["L"],r["group"]):r for c in original["cases"] for r in c["raw"]}
    binary,digest=build((OUTPUT/archive["cases"][0]["raw"][0]["chains"][0]["data"]).parent)
    cases={}
    if DESTINATION.is_file():
        saved=json.loads(DESTINATION.read_text())
        if saved.get("source_digest")==digest:
            cases={c["L"]:c for c in saved["cases"]}
    start=monotonic()
    for case in archive["cases"]:
        L=case["L"]
        if L not in args.size:
            continue
        groups=[]
        for g in case["raw"]:
            row=group(binary,archive,L,g,prior.get((L,g["group"])),args.reports or REPORTS[L],RECOLORS[L])
            groups.append(row)
            print(f"R{L//2} group {g['group']:02d}: {row['elapsed_seconds']:.2f}s, original magnetic frame verified",flush=True)
        cases[L]=summary(groups,L)
        report={
            "format":FORMAT,"source_digest":digest,"wall_seconds_this_invocation":monotonic()-start,"workers":1,
            "original_archive":str(ARCHIVE.relative_to(OUTPUT)),"ordered_report_archive":str(ORDERED.relative_to(OUTPUT)),
            "normalization":"W is the sum of the three products of original separated-window FK covariances using distinct original groups for the two factors. Recompute W, F and K/W=(W-F)/W on each group omission.",
            "law":"In each original group and each partner i=1,2,3, sample red original frames proportional to the same archived FK cross-window covariance. At R=8,16 the first five slots per pair preserve the frozen ordered-core plan and exact endpoints. Independently pick an ordinary FK blue frame uniformly from the two other original SW chains. Reconstruct the complete red parity, use its marked odd root S, and color the original blue FK and the red FK restricted to the exterior. No first cut and no new equilibrium samples.",
            "score":"For each pair of opposite-colored components, count twice the product of blue masses in genuinely different windows j,k in both orders. The full physical score integrates free signs on S exactly. Partial scores T_l delete residual edges except the physical legs of the two exterior clusters to individual or contracted red hubs. Each report is weighted by its group's original mean G(0,i); 2/3 of each normalized positive score is a linear lower bound for K/W by the full-red identity.",
            "uncertainty":"Four-group delete-one jackknife preserves all sampled plans, original SW chain dependence, and pairing. Recolor standard errors also reported conditional on the original frames.",
            "raw_head":["red_chain","red_draw","red_partner","ordinary_blue_chain","ordinary_blue_draw","red_covariance","red_start","red_end"],
            "cases":[cases[l] for l in sorted(cases)]}
        pending=DESTINATION.with_suffix(".pending")
        pending.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
        pending.replace(DESTINATION)
        e=cases[L]["estimates"]
        print(f"R{L//2} "+", ".join(f"{k}={e[k]['value']:.6f}±{e[k]['group_se']:.6f}" for k in
            ("K_over_W","full_physical_over_W","exterior_over_W","T1_over_W","T2_over_W","T4_over_W",f"T{L}_over_W")),flush=True)


if __name__=="__main__":
    main()
