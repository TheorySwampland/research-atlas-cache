"""Paired errors for the original transfer, rewiring bounds, and graph deletions."""
from pathlib import Path
from math import sqrt
import sys

names=['H','H2','physical','all_one','across','within','within_C','erased','softened','direct_parallel','has_parallel','low1','high1','low2','high2','low35','high35','full35','disagree35']
groups=['all','separated']
def load(path):
    return [list(map(float,line.split())) for line in path.read_text().splitlines() if line.strip() and not line.startswith('#')]
fields=['physical','all_one','within_weight','true_transfer','native_erase','native_soft','parallel','has_parallel','soft_low','soft_high','hi_minus_lo','full_minus_softlow','full_minus_softhigh','full_minus_native_erase','soft_fraction_low','soft_fraction_high','full_price','soft_price_low','soft_price_high','pass1_gap','pass2_gap']
def stat(rows,offset):
    sums=[sum(r[offset+i] for r in rows) for i in range(19)]
    H,h2,C,T,X,D,raw,erase,soft,par,has,lo1,hi1,lo2,hi2,lo,hi,full,gap=sums
    return [C/H,T/H,D/H,full/D,erase/D,soft/D,par/D,has/D,lo/D,hi/D,(hi-lo)/D,
            (full-lo)/D,(full-hi)/D,(raw-erase)/D,lo/full,hi/full,(T+3*full)/H,(T+3*lo)/H,(T+3*hi)/H,
            (hi1-lo1)/D,(hi2-lo2)/D]
if __name__=='__main__':
    dst=Path(sys.argv[1])
    if len(sys.argv)>2:
        raw=Path(sys.argv[2])
        head='# W id warm sweeps '+' '.join(g+'_'+k for g in groups for k in names)
        (dst/'neutral-quotient-chain.tsv').write_text(head+'\n'+''.join((raw/f'{w}-{i}').read_text() for w in (16,24,32,48) for i in range(8)))
    rows=load(dst/'neutral-quotient-chain.tsv')
    out=['# W group measure estimate chain_delete_one_se']
    for w in (16,24,32,48):
        rr=[r for r in rows if r[0]==w]
        assert [r[1] for r in rr]==list(range(8))
        for group in range(2):
            i=4+19*group
            val=stat(rr,i);leave=[stat(rr[:j]+rr[j+1:],i) for j in range(8)]
            for j,k in enumerate(fields):
                v=[z[j] for z in leave];m=sum(v)/8
                se=sqrt(7/8*sum((x-m)**2 for x in v))
                out.append(f'{w} {groups[group]} {k} {val[j]:.10f} {se:.10f}')
    (dst/'neutral-quotient-summary.tsv').write_text('\n'.join(out)+'\n')
