"""Summarize paired FK chain totals by deleting one complete independently seeded pair."""
from pathlib import Path
from statistics import mean
from math import sqrt
import sys

NAMES=('odd union','odd and double','standard current','mandatory intersection',
       'mandatory via double','terminal via double','direct fourth','double - direct fourth',
       'double - standard','double - odd','added mandatory via double')

EXTRA=('quotient mandatory','quotient mandatory interior','physical mandatory interior',
       'cooperative interior gain','removed terminal components')

def estimates(rows):
    h=mean(r[6]/r[3] for r in rows); m4=mean(r[8]/r[3] for r in rows)
    prob=[mean(r[k]/r[3] for r in rows)/h for k in range(9,15)]
    # Each replica chain has its own seed; this estimate also avoids using
    # within-row covariance of the squared magnetic normalizer and the fourth.
    g2=mean((a[4]+a[5])*(b[4]+b[5])/(4*a[3]*b[3])
            for i,a in enumerate(rows) for j,b in enumerate(rows) if i!=j)
    direct=(3-m4/g2)/2
    out=prob+[direct,prob[1]-direct,prob[1]-prob[2],prob[1]-prob[0],prob[4]-prob[3]]
    if len(rows[0])==18:
        extra=[mean(r[k]/r[3] for r in rows)/h for k in range(15,18)]
        out+=extra+[extra[1]-extra[2],extra[0]-extra[1]]
    return out

def main(path):
    with Path(path).open() as source:
        rows=[list(map(float,line.split())) for line in source if line.strip() and not line.startswith('#')]
    for width in sorted({r[0] for r in rows}):
        s=[r for r in rows if r[0]==width]; n=len(s)
        assert n>=3 and len({r[1] for r in s})==n
        f=estimates(s); jk=[estimates(s[:i]+s[i+1:]) for i in range(n)]
        weights=sum(r[6]/r[3] for r in s); eff=weights**2/sum(r[7]/r[3]**2 for r in s)
        print('W %d, %d chain pairs, nominal magnetic-weight effective count %.1f' % (width,n,eff))
        for name,x,samples in zip(NAMES+EXTRA,f,zip(*jk)):
            se=sqrt((n-1)/n*sum((y-mean(samples))**2 for y in samples))
            print('  %-25s %.5f (%.5f)'%(name,x,se))

if __name__=='__main__':
    main(sys.argv[1])
