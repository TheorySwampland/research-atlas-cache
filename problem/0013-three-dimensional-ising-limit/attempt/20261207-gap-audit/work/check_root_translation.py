"""Exact checks of the comb and the multi-site expansion, including random-shape averaging."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

def diff_law(a,b):
    value=Counter()
    for x,px in a.items():
        for y,py in b.items():
            value[x-y]+=px*py
    return value

def joint(a,n):
    k=Counter()
    for s in product(a,repeat=n):
        p=Fraction(1)
        for x in s: p*=a[x]
        k[tuple(x-s[0] for x in s[1:])]+=p
    return k

def mean(laws):
    ret=Counter()
    for law in laws:
        for v,m in law.items(): ret[v]+=m/len(laws)
    return ret

def atom(s):
    return {v:Fraction(1,len(s)) for v in s}

def verify_comb(k):
    w=4**k
    sites=[sum(x*4**i for i,x in enumerate(bits)) for bits in product((0,1),repeat=k)]
    a=atom(sites)
    ordinary=diff_law(a,a)
    assert len(ordinary)==3**k
    assert w*sum(p*p for p in ordinary.values())==Fraction(3,2)**k
    alternate=diff_law(a,atom([2*z for z in sites]))
    assert sorted(alternate)==list(range(min(alternate),max(alternate)+1))
    assert len(alternate)==w and set(alternate.values())=={Fraction(1,w)}

def verify_hierarchy():
    red=[atom((0,2,5)), {1: Fraction(1,4),3:Fraction(3,4)}]
    blue=[atom((1,4)), atom((2,3,7))]
    shapes=[diff_law(a,b) for a in red for b in blue]
    total=Fraction(0)
    for n in range(1,6):
        kr=mean([joint(a,n) for a in red]); kb=mean([joint(b,n) for b in blue])
        value=sum(m*kb[z] for z,m in kr.items())
        actual=sum(sum(p**n for p in shape.values()) for shape in shapes)/len(shapes)
        assert value==actual
        expected=sum(sum(1-(1-p)**n for p in shape.values()) for shape in shapes)/len(shapes)
        assert expected>=total
        assert expected==sum((-1)**(j+1)*comb(n,j)*sum(sum(p**j for p in shape.values())
                             for shape in shapes)/len(shapes) for j in range(1,n+1))
        total=expected

if __name__=='__main__':
    for depth in range(1,8): verify_comb(depth)
    verify_hierarchy()
    print('Seven comb depths and five mixed single-root moment orders verified exactly.')
