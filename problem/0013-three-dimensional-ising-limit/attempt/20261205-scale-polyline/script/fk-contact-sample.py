# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Collect native free-box FK component masses meeting predetermined separators."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import numpy as np

HERE=Path(__file__).resolve().parent
RAW=HERE.parent/"output"/"raw"/"fk-contact-return"
BETA=.221654626


def collect(task):
    binary,side,i,mode,unit=task
    tag="fk-contact-return/1" if mode=="fixed" else "fk-contact-return/2/"+mode
    seed=int.from_bytes(sha256(f"{tag}/{side}/{i}".encode()).digest()[:8],"big")
    kept=2048 if side==128 else 8192
    boundary="torus" if mode.endswith("torus") else "free"
    meta={"format":tag,"L":side,"replica":i,"boundary":boundary,"beta":BETA,
          "seed":seed,"burn":1024,"kept":kept}
    if mode!="fixed":
        meta["frozen_gate_unit"]=unit
    prefix="free" if mode=="fixed" else mode
    dest=RAW/f"{prefix}-{side}-{i}.npz"
    if dest.exists():
        with np.load(dest) as stored:
            if json.loads(stored["metadata"].item())!=meta:
                raise ValueError("cached ensemble uses different parameters")
        return
    with TemporaryDirectory(dir=RAW) as tmp:
        packed=Path(tmp)/"components.bin"
        flag=["contact-histogram"] if mode=="fixed" else [mode,str(unit)]
        subprocess.run([binary,str(side),str(BETA),str(seed),"1024",str(kept),packed,*flag],check=True)
        if mode.startswith("window-"):
            sample=np.fromfile(packed,dtype="<f8").reshape(kept,4,12)
            if not np.all(np.isfinite(sample)) or np.any(sample<0):
                raise ValueError("invalid window mass")
            archive=Path(tmp)/"sample.npz"
            np.savez_compressed(archive,metadata=json.dumps(meta),sample=sample)
            archive.replace(dest)
            print("completed",mode,side,i,flush=True)
            return
        a=np.fromfile(packed,dtype="<u4")
        steps=[]
        start=0
        gates=[]
        for _ in range(kept):
            if mode!="fixed":
                gates.append(a[start:start+2])
                start+=2
            n=int(a[start])
            steps.append(a[start+1:start+1+2*n].reshape(n,2))
            start+=2*n+1
        if start!=len(a):
            raise ValueError("incomplete component record")
        offsets=np.cumsum([0]+[len(v) for v in steps])
        pairs=np.concatenate(steps)
        masses=pairs[:,0].astype(np.int64)>>7
        if np.any(np.add.reduceat(masses*pairs[:,1],offsets[:-1]) != side**3):
            raise ValueError("FK masses do not tile the box")
        archive=Path(tmp)/"sample.npz"
        extra={"gates":np.array(gates,dtype=np.uint8)} if gates else {}
        np.savez_compressed(archive,metadata=json.dumps(meta),offsets=offsets,pairs=pairs,**extra)
        archive.replace(dest)
        print("completed",mode,side,i,flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--sides",nargs="+",type=int,default=[128,64,32,16])
    p.add_argument("--workers",type=int,default=4)
    p.add_argument("--modes",nargs="+",choices=["fixed","hierarchy-free","hierarchy-torus","window-free","window-torus"],default=["fixed"])
    args=p.parse_args()
    RAW.mkdir(parents=True,exist_ok=True)
    binary=RAW/("sampler-window" if any(m.startswith("window") for m in args.modes) else "sampler")
    subprocess.run(["c++","-std=c++20","-O3","-Wall","-Wextra","-Wpedantic",HERE/"wick-path-free.cpp","-o",binary],check=True)
    records=json.loads((HERE.parent/"output"/"seam-tree-confirm-result.json").read_text())["records"]
    units={r["L"]:float(np.sqrt(r["native"]["variance_total_spins"])) for r in records}
    with ThreadPoolExecutor(args.workers) as pool:
        list(pool.map(collect,[(binary,b,i,m,units[b]) for b in args.sides for m in args.modes for i in range(4)]))
