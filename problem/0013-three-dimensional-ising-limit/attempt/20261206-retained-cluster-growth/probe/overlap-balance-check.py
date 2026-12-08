"""Enumerate finite compatible fragments independently of the native observer."""

import runpy
import subprocess
from collections import Counter, defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
DRIVER=runpy.run_path(str(HERE/"overlap-balance.py"))
GEOMETRY=runpy.run_path(str(HERE/"overlap-collar-check.py"))
L,W=GEOMETRY["L"],GEOMETRY["W"]
PHYSICAL,CORE=GEOMETRY["PHYSICAL"],GEOMETRY["CORE"]
joint,points=GEOMETRY["joint"],GEOMETRY["points"]
CHILDREN=GEOMETRY["CHILD_BOX"]


def reference(row):
    frame,a,b=(row[k] for k in ("sample","left","right"))
    fragments=[]
    for child,halo in zip(CHILDREN,GEOMETRY["CHILD_HALO"]):
        cells=defaultdict(list)
        for site,label in joint(frame,a,b,halo,child).items():
            cells[label].append(site)
        fragments.append(sorted(((min(p),len(p)) for p in cells.values()),key=lambda x:(-x[1],x[0])))
    leaders=[group[0] for group in fragments]
    baseline=sum(k*k for _,k in leaders)
    result={"baseline":baseline,"child_H":sum(n*n for group in fragments for _,n in group)}
    for scope,box in (("union",GEOMETRY["UNION_BOX"]),("parent",GEOMETRY["PARENT_BOX"])):
        partition=joint(frame,a,b,box,((CORE,)*3,W))
        parent=Counter(partition.values())
        parents=[partition[p] for p,_ in leaders]
        oracle=min(parents,key=lambda label:(-parent[label],min(p for p,_ in leaders if partition[p]==label)))
        fixed=partition[min(leaders,key=lambda k:(-k[1],k[0]))[0]]
        compatible={q:[[x for x in child if partition[x[0]]==q] for child in fragments] for q in parents}
        heads=Counter()
        for p,n in leaders:
            heads[partition[p]]+=n
        result |= {scope+"_H":sum(n*n for n in parent.values()),
                   scope+"_K2":max(parent.values())**2,scope+"_truncated":max(heads.values())**2,
                   scope+"_within":sum(sum(n*n for n in Counter(partition[p] for p in points(child)).values())
                                       for child in CHILDREN)}
        for cap in DRIVER["CAPS"]:
            result[scope+f"_z{cap}_square"]=max(sum(n for group in parts for _,n in group[:cap])
                                               for parts in compatible.values())**2
        for mode,label in (("oracle",oracle),("fixed",fixed)):
            parts=compatible[label]
            v=[sum(n for _,n in group) for group in parts]
            first=[group[0][1] if group else 0 for group in parts]
            seen=[group[0] for group,lead in zip(parts,leaders) if group and group[0]!=lead]
            scores={"y2":sum(v)**2,"one_square":sum(first)**2,
                    "selection_loss":baseline-sum(n*n for n in first),
                    "reassembly":sum(n*n for n in v)-sum(n*n for n in first),
                    "one_active":sum(n>0 for n in first),"one_nonwinner":len(seen),
                    "one_nonwinner_mass":sum(n for _,n in seen)}
            for hop,band in enumerate(DRIVER["BANDS"],1):
                for key,vec in (("cross",v),("one",first)):
                    scores[key+"_"+band]=sum(x*y for i,x in enumerate(vec) for j,y in enumerate(vec)
                                                if (i^j).bit_count()==hop)
            result |= {scope+"_"+mode+"_"+k:v for k,v in scores.items()}
    return result


def main():
    with TemporaryDirectory(prefix="overlap-balance-check-") as tmp:
        directory=Path(tmp)
        binary=DRIVER["build"](directory)
        native=DRIVER["BULK"]["build"](directory)
        files=[]
        for c in range(4):
            path,labels=(directory/f"{name}-{c}.bin" for name in ("spins","labels"))
            with path.open("wb") as stream:
                for frame in range(3):
                    spins=GEOMETRY["spins"](frame,c)
                    stream.write(bytes(spins[p] for p in PHYSICAL))
            subprocess.run([native,"sample",str(L),"3","400",path,labels],input="1\n2\n3\n",text=True,check=True)
            files.extend((path,labels))
        out=directory/"rows.csv"
        seeds="".join(f"{i}\n"*4 for i in (1,2,3))
        subprocess.run([binary,str(L),"3","400",out,*files],text=True,input=seeds,check=True)
        with out.open() as stream:
            rows=DRIVER["decode"](stream,L)
        assert len(rows)==18
        for r in rows:
            for k,v in reference(r).items():
                assert r[k]==v,(r["sample"],r["left"],r["right"],k,r[k],v)
    print("18 finite records match independent compatible-fragment enumeration")


if __name__=="__main__":
    main()
