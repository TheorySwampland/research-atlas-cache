"""Replay the archived native-chain prefix and measure reflection-paired rank-one leaves."""
import csv
import gzip
import json
import math
import runpy
import subprocess
from concurrent.futures import ThreadPoolExecutor
from itertools import islice
from pathlib import Path
from statistics import mean
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
REPLAY = runpy.run_path(str(HERE/'layer-probe.py'))
SIZES = (64,128,256)
FRAMES = 32
FIELDS = ("sample","axis","left","right","V_left","V_right","C","A_left","A_right",
          "cross_left","cross_right","host_left","host_right","ties_left","ties_right","changed_host")


FRAGMENT_FIELDS = ("sample","largest","winner_rep","seed_count","seed_mask","seed_mass",
                   "t1","winner_first","max_first","t2","winner_second","max_second")


def build(tmp):
    src=REPLAY["SOURCE"].read_text()
    for old,new in [
        ("    using WindowObserver =", "    std::function<void(int,Forest&)> mirror_observer;\n    using WindowObserver ="),
        ("            const int level = jlevel+1==layers_.size();",
         """            const int level = jlevel+1==layers_.size();
            if (mirror_observer && &edges==&layers_[jlevel].front()) {
                if (jlevel+2==layers_.size()) mirror_observer(0,native_);
                if (level) mirror_observer(1,native_);
            }"""),
        ("        if(windows)windows(native_,edited_[1]);",
         "        if (mirror_observer) mirror_observer(2,native_);\n        if(windows)windows(native_,edited_[1]);")]:
        if src.count(old)!=1:
            raise ValueError("unexpected native observer insertion point")
        src=src.replace(old,new)
    (tmp/'seed-mirror-native.hpp').write_text(src)
    binary=tmp/'seed-mirror'
    subprocess.run(['c++','-std=c++20','-O3','-Wall','-Wextra','-Wpedantic','-I',str(tmp),
                    str(HERE/'seed-mirror.cpp'),'-o',str(binary)],check=True)
    return binary


def slot(q):
    x,y,z=q//16,(q//4)%4,q%4
    return 4*(x//2)+2*(y//2)+z//2,4*(x%2)+2*(y%2)+z%2


def collect(binary,L,chain):
    meta=REPLAY['sample_metadata'](L,chain)
    cmd=[str(binary),str(L),str(meta['seed']),str(meta['burn']),str(FRAMES)]
    fpath=f'free-{L}-{chain}'
    with gzip.open(HERE/'data'/'two-port'/(fpath+'.jsonl.gz'),'rt') as f:
        leaves=list(map(json.loads,islice(f,FRAMES)))
    with open(REPLAY['OLD_DATA']/(fpath+'.csv')) as f:
        native=list(islice(csv.DictReader(f),FRAMES))
    audit_keys=['native_second']+[f'native_a{j}' for j in range(1,257)]
    audit, rows, fragments=[],[],[]
    for cols in csv.reader(subprocess.run(cmd,text=True,capture_output=True,check=True).stdout.splitlines()):
        values=list(map(int,cols[1:]))
        sample=values[0]
        if cols[0]=='A':
            rec=leaves[sample]
            if [rec[k] for k in ('side','chain','sample')]!=[L,chain,sample]:
                raise ValueError("native archive row identity")
            match=[int(native[sample][k]) for k in audit_keys]+rec['native']['parent_maxima']
            for q in range(64):
                p,i=slot(q)
                match.extend(rec['parents'][p][key][i] for key in ('masses','active_sites'))
            if values[1:]!=match:
                raise ValueError(f"native archive changed at {L=}, {chain=}, {sample=}")
            audit.append(sample)
        elif cols[0]=='F':
            info=dict(zip(FRAGMENT_FIELDS,values,strict=True))
            if (info["largest"]!=int(native[sample]["native_a1"])
                    or info["seed_count"]!=info["seed_mask"].bit_count()
                    or not (info["winner_first"]<=info["max_first"]<=info["largest"])
                    or not (info["winner_second"]<=info["max_second"]<=info["max_first"])):
                raise ValueError("leaf fragment weights disagree with the native archive")
            fragments.append(dict(L=L,chain=chain,**info))
        elif cols[0]=='P':
            r=dict(zip(FIELDS,values,strict=True))
            if any(r[k] < 1 for k in ("V_left","V_right","A_left","A_right","ties_left","ties_right")):
                raise ValueError("invalid native row")
            rows.append(dict(L=L,chain=chain,**r))
        else:
            raise ValueError("unknown native record")
    expected={(sample,axis,q,q+step) for sample in range(FRAMES) for axis,step in enumerate((16,4,1))
              for q in range(64) if (q//step)%4==1}
    observed={(r["sample"],r["axis"],r["left"],r["right"]) for r in rows}
    if audit!=list(range(FRAMES)) or len(rows)!=len(expected) or observed!=expected:
        raise ValueError("incomplete native mirror replay")
    print(f'L={L} chain={chain} matched {len(audit)} native frames',flush=True)
    if [r["sample"] for r in fragments]!=audit:
        raise ValueError("missing native fragment record")
    return rows,fragments


def center(r):
    coords=[r['left']//16,(r['left']//4)%4,r['left']%4]
    return all(x in (1,2) for d,x in enumerate(coords) if d!=r['axis'])


def chain_means(rows):
    def obs(r):
        return ((r['V_left']+r['V_right'])/2,r['C'],(r['A_left']+r['A_right'])/2,
                (r['cross_left']+r['cross_right'])/2,int(r['host_left']==r['host_right']),
                (int(r['ties_left']>1)+int(r['ties_right']>1))/2,r['changed_host'])
    return [list(map(mean,zip(*(obs(r) for r in rows if r['chain']==i)))) for i in range(4)]


def combine(chains,scale):
    v,c,a,b,p,t,h=map(mean,zip(*chains))
    return dict(V=v,C_face=c,A_in=a,A_cross=b,p_pair=p,alpha=a/math.sqrt(v),rho=c/v,
                test=a*a/v+c/v,os_lower=b*b/c,p_minus_os=p-b*b/c,tie_rate=t,changed_right_host=h,
                V_scaled=v/scale**4.5,C_scaled=c/scale**4.5,
                A_in_scaled=a/scale**2.25,A_cross_scaled=b/scale**2.25)


def summary(rows,L):
    chains=chain_means(rows)
    result=combine(chains,L//4)
    removed=[combine(chains[:i]+chains[i+1:],L//4) for i in range(4)]
    return {k:dict(mean=v,chain_se=math.sqrt(.75*sum((z[k]-mean(d[k] for d in removed))**2 for z in removed)))
            for k,v in result.items()}


def paired_contacts(rows,L):
    by_chain=[]
    for chain in range(4):
        with gzip.open(HERE/'data'/'two-port'/f'free-{L}-{chain}.jsonl.gz','rt') as f:
            contacts=[{(i,j) for i,j,n in json.loads(line)['outer'] if n>0} for line in islice(f,FRAMES)]
        values=[]
        for r in rows:
            if (r['L'],r['chain'])!=(L,chain):
                continue
            ids=sorted(8*p+q for p,q in (slot(r['left']),slot(r['right'])))
            same=r['host_left']==r['host_right']
            values.append(int(same and r['ties_right'] == 1 and tuple(ids) not in contacts[r['sample']]))
        by_chain.append(mean(values))
    center=mean(by_chain)
    return {"mean":center,"chain_se":math.sqrt(sum((x-center)**2 for x in by_chain)/12)}


def fragment_summary(rows):
    def estimates(group):
        m=mean(r["largest"] for r in group)
        result={"largest":m,"seed_event":mean(r["seed_count"]>0 for r in group),
                "seed_count":mean(r["seed_count"] for r in group)}
        for col in ("seed_mass","winner_first","winner_second","max_first","max_second"):
            credited=mean(r[col] for r in group)
            result[col]=credited
            result[col+"_mass_share"]=credited/m
            result[col+"_frame_share"]=mean(r[col]/r["largest"] for r in group)
            if col.startswith("max_"):
                result[col+"_mean_loss"]=mean(r["largest"]-r[col] for r in group)
                result[col+"_mass_loss_share"]=1-credited/m
                result[col+"_frame_loss_share"]=mean((r["largest"]-r[col])/r["largest"] for r in group)
        return result
    all_values=estimates(rows)
    deleted=[estimates([r for r in rows if r["chain"]!=i]) for i in range(4)]
    return {k:{"mean":v,"chain_se":math.sqrt(.75*sum((a[k]-mean(b[k] for b in deleted))**2 for a in deleted))}
            for k,v in all_values.items()}


def main():
    with TemporaryDirectory(prefix='seed-mirror-') as d:
        binary=build(Path(d))
        with ThreadPoolExecutor(4) as pool:
            tasks=[pool.submit(collect,binary,L,i) for L in reversed(SIZES) for i in range(4)]
            outputs=[t.result() for t in tasks]
    rows=[r for pairs,_ in outputs for r in pairs]
    fragments=[r for _,pieces in outputs for r in pieces]
    with gzip.open(HERE/'seed-mirror-rows.csv.gz','wt',newline='') as f:
        w=csv.DictWriter(f,fieldnames=('L','chain')+FIELDS)
        w.writeheader()
        w.writerows(rows)
    with gzip.open(HERE/'seed-mirror-fragment-rows.csv.gz','wt',newline='') as f:
        w=csv.DictWriter(f,fieldnames=('L','chain')+FRAGMENT_FIELDS)
        w.writeheader()
        w.writerows(fragments)
    result={L:{name:summary([r for r in rows if r['L']==L and pred(r)],L)
               for name,pred in [('all',lambda r:True),('central_tangential',center)]} for L in SIZES}
    for L in SIZES:
        result[L]['all']['same_without_direct']=paired_contacts(rows,L)
        result[L]['leaf_fragment']=fragment_summary([r for r in fragments if r["L"]==L])
    (HERE/'seed-mirror-result.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    main()
