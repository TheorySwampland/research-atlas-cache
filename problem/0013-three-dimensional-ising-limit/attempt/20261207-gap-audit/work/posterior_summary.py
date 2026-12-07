"""Delete one independent four-chain group. The variance square uses distinct group products."""
import sys
import numpy as np


def ratios(d):
    n=len(d);steps=d[:,3];variance=d[:,5]/steps
    v2=(variance.sum()**2-variance@variance)/(n*(n-1))
    wt=(d[:,6]/steps).mean()
    a=(d[:,8:-1]/steps[:,None]).mean(axis=0)/wt
    return np.r_[wt/v2,a,(2/3)*wt*a[7]/v2,(2/3)*wt*a[4]/v2,a[14]/a[13],a[16]/a[13]]


if __name__=="__main__":
    for path in sys.argv[1:]:
        d=np.loadtxt(path,ndmin=2)
        print(path)
        if d.shape[1]==17:
            print("W kernel width2 width3 width4 width5 width6 width7 width8 block_size hidden_nonterminal_degree2 | unique median block")
            for w in sorted(set(d[:,0])):
                sample=d[d[:,0]==w]
                def width_ratios(rows):
                    a=(rows[:,6:]/rows[:,3,None]).mean(axis=0)
                    return a[1:]/a[0]
                v=width_ratios(sample)
                e=np.std([width_ratios(np.delete(sample,i,axis=0)) for i in range(len(sample))],axis=0)*np.sqrt(len(sample)-1)
                print(int(w),*(f"{a:.6g}({b:.2g})" for a,b in zip(v,e)))
            continue
        print("W rawESS max_count_if_small T/G2 X_on_hull balanced_exists balanced_count_capped map_certified map_success_part geo hull_geo combined hull_size feasible_size balanced_success_part unique_block max_median_block small_event small_count_weighted mean_block_count small_hull_weighted diameter2 diameter4 diameter8 combined_lower certified_only_lower count_cond_small true_on_hull_cond_small")
        for w in sorted(set(d[:,0])):
            rows=d[d[:,0]==w]
            assert len(set(rows[:,1]))==len(rows)>=3
            v=ratios(rows)
            e=np.std([ratios(np.delete(rows,i,axis=0)) for i in range(len(rows))],axis=0)*np.sqrt(len(rows)-1)
            ess=rows[:,6].sum()**2/rows[:,7].sum()
            print(int(w),f"{ess:.1f}",int(rows[:,-1].max()),*(f"{a:.7g}({b:.2g})" for a,b in zip(v,e)))
