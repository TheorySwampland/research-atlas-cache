"""Count colors of one retained physical bundle and bound short synchronized returns."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product

def bundle(t):
    E=[]
    A=[]
    for assignment in product(range(4),repeat=t):
        counts=Counter(assignment)
        odd={i for i in range(4) if counts[i]%2}
        if not odd:E.append(counts)
        if odd=={0,2}:A.append(counts)
    direct=sum(bool(s[0]+s[2]) for s in E)
    L=sum(bool(s[0]) for s in E)
    R=sum(bool(s[2]+s[3]) for s in E)
    LnotR=sum(bool(s[0]) and not(s[2]+s[3]) for s in E)
    assert direct==len(A)==R
    assert direct==4**t//8
    return len(E),len(A),direct,L,R,LnotR

def step_bound():
    b=Fraction(26,100)
    d=[tuple(v if j==i else 0 for j in range(3)) for i in range(3) for v in (1,-1)]
    sums=defaultdict(Fraction)
    def walk(x,n,seen):
        if n:sums[x]+=b**n
        if n==3:return
        for v in d:
            y=tuple(i+j for i,j in zip(x,v))
            if y not in seen:walk(y,n+1,seen|{y})
    z=(0,0,0);walk(z,0,{z})
    first=sum(v*v for v in sums.values())
    assert first==6*b*b+102*b**4+606*b**6
    later=first*Fraction(5,6)
    assert later<1
    return first,later

def main():
    for t in (2,4,6):
        print(t,bundle(t))
    print('first and later short step weights:',*(float(x) for x in step_bound()))
if __name__=='__main__':main()
