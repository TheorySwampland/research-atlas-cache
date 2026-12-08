"""Verify the compressed cuts by explicitly enumerating all six axis orders."""

import runpy
import subprocess
from collections import Counter, defaultdict
from itertools import permutations, product
from pathlib import Path
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
DRIVER=runpy.run_path(str(HERE/"overlap-binary.py"))
GEOMETRY=runpy.run_path(str(HERE/"overlap-collar-check.py"))
L,W=GEOMETRY["L"],GEOMETRY["W"]
CORE,PHYSICAL=GEOMETRY["CORE"],GEOMETRY["PHYSICAL"]


def direct_scores(row):
    frame,a,b=(row[k] for k in ("sample","left","right"))
    joint=GEOMETRY["joint"](frame,a,b,GEOMETRY["UNION_BOX"],((CORE,)*3,W))
    masses=Counter(joint.values())
    leaves=[Counter(joint[p] for p in GEOMETRY["points"](box)) for box in GEOMETRY["CHILD_BOX"]]
    expected={"K2":max(masses.values())**2,"H":sum(n*n for n in masses.values()),
              "leaf_K2":sum(max(h.values())**2 for h in leaves),
              "leaf_H":sum(n*n for h in leaves for n in h.values())}
    for stage in range(3):
        cumulative=Counter()
        for order in permutations(range(3)):
            axis=order[stage]
            rest=order[stage+1:]
            for bits in product((False,True),repeat=len(rest)):
                parts=defaultdict(list)
                for p in joint:
                    if all((p[i]>=CORE+W//2)==flag for i,flag in zip(rest,bits)):
                        parts[p[axis]>=CORE+W//2].append(p)
                left,right=(Counter(joint[p] for p in parts[side]) for side in (False,True))
                def best(hist,side):
                    first=min(parts[side],key=lambda p:(-hist[joint[p]],p))
                    return first,joint[first],hist[joint[first]]
                left_site,L_label,l=best(left,False)
                right_site,R_label,r=best(right,True)
                r_L,l_R=right[L_label],left[R_label]
                scores=((l+r_L)**2,(r+l_R)**2)
                base=l*l+r*r
                heavy=scores[0] if (-l,left_site)<(-r,right_site) else scores[1]
                cumulative.update({"base":base,"true":max((left+right).values())**2-base,
                    "heavy":heavy-base,"best":max(scores)-base,
                    "Sgain":2*sum(n*right[h] for h,n in left.items()),
                    "tau_num":l*r_L+r*l_R,"eta_num":r_L*r_L+l_R*l_R})
        expected.update({f"stage{stage}_{k}":cumulative[k] for k in DRIVER["NODE"]})
    return expected


def main():
    with TemporaryDirectory(prefix="overlap-binary-check-") as tmp:
        directory=Path(tmp)
        binary=DRIVER["build"](directory)
        native=DRIVER["BULK"]["build"](directory)
        files=[]
        for c in range(4):
            spin,labels=(directory/f"{name}-{c}.bin" for name in ("spins","labels"))
            with spin.open("wb") as stream:
                for frame in range(3):
                    field=GEOMETRY["spins"](frame,c)
                    stream.write(bytes(field[p] for p in PHYSICAL))
            subprocess.run([native,"sample",str(L),"3","400",spin,labels],input="1\n2\n3\n",text=True,check=True)
            files.extend((spin,labels))
        out=directory/"rows.csv"
        seeds="".join(f"{i}\n"*4 for i in (1,2,3))
        subprocess.run([binary,str(L),"3","400",out,*files],text=True,input=seeds,check=True)
        with out.open() as stream:
            rows=DRIVER["decode"](stream,L)
        assert len(rows)==18
        for r in rows:
            for k,v in direct_scores(r).items():
                assert r[k]==v,(r["sample"],r["left"],r["right"],k,r[k],v)
    print("all 18 finite records match explicit replay of each of the six axis orders")


if __name__=="__main__":
    main()
