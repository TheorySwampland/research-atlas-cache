"""Whole-chain deletion, pairing each new score with the original native sample."""
import sys
import numpy as np


def summarize(data, old):
    for row, prior in zip(data,old):
        np.testing.assert_array_equal(row[:8],prior[:8])
        np.testing.assert_allclose(row[8],prior[13],rtol=3e-15,atol=0)
        np.testing.assert_allclose(row[13],prior[16],rtol=2e-13,atol=0)
        np.testing.assert_allclose(row[17],prior[9],rtol=2e-13,atol=0)
    g = data[:,5]/data[:,3]
    variance_product = (g.sum()**2 - g@g)/(len(g)*(len(g)-1))
    scores = (data[:,8:11]/data[:,3,None]).mean(axis=0)/variance_product
    old_join = (old[:,9]/old[:,3]).mean()/variance_product
    means=(data[:,5:]/data[:,3,None]).mean(axis=0)
    weighted=means[7:12]       # original bypass, full join, and three joint events
    returns=means[12:16]/variance_product
    return np.r_[scores, scores[2]-scores[1], scores[2]/scores[0], scores[2]/old_join,
                 weighted[0]/means[1], weighted[2:]/weighted[0], returns,
                 returns[1:]/returns[0], (weighted[2]-weighted[3])/means[1], (weighted[2]-weighted[3])/weighted[0]]


if __name__ == '__main__':
    data, previous = (np.loadtxt(path) for path in sys.argv[1:])
    print("# W statistic estimate chain_jackknife_se")
    for w in np.unique(data[:,0]):
        rows=data[data[:,0]==w]
        old=np.array([previous[(previous[:,0]==w)&(previous[:,1]==r[1])][0] for r in rows])
        point=summarize(rows,old)
        deletes=np.array([summarize(np.delete(rows,i,0),np.delete(old,i,0)) for i in range(len(rows))])
        err=np.std(deletes,axis=0)*np.sqrt(len(rows)-1)
        for name,val,se in zip(("original","best_of_five","route_union","union_minus_best",
                                "union_over_original","union_over_resplit","original_four_out",
                                "given_four_out_true_global","given_four_out_true_cross_out",
                                "given_four_out_true_four_out","true_return","true_given_bypass_return",
                                "true_cross_out_return","true_four_out_return","bypass_fraction_of_return",
                                "cross_fraction_of_return","four_fraction_of_return","blocked_label_original_mass",
                                "blocked_label_given_four_out"),point,err):
            print(int(w),name,f"{val:.10g}",f"{se:.10g}",sep="\t")
