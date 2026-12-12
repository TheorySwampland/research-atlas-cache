"""Exact sign of two phase normals in a complete bipartite Ising graph."""
from fractions import Fraction as Q
from math import comb

def check(n, a):
    # a=exp(2J)>1. The common cosh factor a**(-n/2)/2 cancels.
    assert n % 2 == 1 and a > 1
    m = [Q(2*j-n,n) for j in range(n+1)]
    r = [(a**j-a**(n-j))/(a**j+a**(n-j)) for j in range(n+1)]
    p = [comb(n,j)*(a**j+a**(n-j))**n for j in range(n+1)]
    mass = sum(p)
    v = n*sum(x*x*w for x,w in zip(m,p))/mass
    c = n*sum(x*z*w for x,z,w in zip(m,r,p))/mass
    rho = (sum(x*z**n*w for x,z,w in zip(m,r,p))
           / sum(z**(n-1)*w for z,w in zip(r,p)))
    difference = (1+rho)**2/(v+c) - (1-rho)**2/(v-c)
    return rho, v+c, v-c, difference

if __name__=='__main__':
    rho, high, low, gap = check(31,Q(16,15))
    assert Q(63,100)<rho<Q(64,100)
    print(tuple(map(float, (rho,high,low,gap))))
    assert gap<Q(-7,1000)
