import concurrent.futures as cf, itertools, math, os, statistics as st, subprocess, time
d=os.environ["D"]
def run(job):
    l,bc,beta,seed,burn,n,sc=job
    cmd=[d+"/pilot",str(l),"6",str(bc),str(beta),str(seed),str(burn),str(n),str(sc)]
    s=subprocess.check_output(cmd,text=True)
    return [tuple(map(float,line.split(','))) for line in s.splitlines()]
def mean(rows,i):
    return st.fmean(r[i] for r in rows)
groups=[(l,bc,beta) for l,bc,beta in itertools.product((12,24,36),(0,1),(.221654626,))]
groups.extend((24,bc,beta) for bc,beta in [(0,.2164203058063),(1,.2293910294998)])
start=time.monotonic()
with cf.ThreadPoolExecutor(max_workers=4) as ex:
    def batch(g,base,n,scale):
        return ex.map(run,[(*g,base+k,600,n,scale) for k in range(4)])
    for i,g in enumerate(groups):
        cal=list(batch(g,5000+20*i,1250,1))
        V=st.fmean(mean(rr,0) for rr in cal)
        obs=list(batch(g,7000+20*i,2200,math.sqrt(V)))
        blocks=[(mean(rr[j:j+550],0),mean(rr[j:j+550],1),mean(rr[j:j+550],2)) for rr in obs for j in range(0,2200,550)]
        Q,Mu4,C=(mean(blocks,k) for k in range(3))
        def se(vals):
            return st.stdev(vals)/math.sqrt(len(vals))
        calibration_se=se([mean(rr[j:j+250],0) for rr in cal for j in range(0,1250,250)])
        K=3-Mu4/(Q*Q)
        # Approximate the normalization error (conservatively by the t^2 Lipschitz bound).
        cse=se([r[2] for r in blocks])
        print(g, f'V={V:.3f} SE={calibration_se:.3f} Vobs={Q:.3f} K={K:.4f} C={C:.6f} CSE={cse:.6f}',flush=True)
print(f'wall={time.monotonic()-start:.2f}s')
