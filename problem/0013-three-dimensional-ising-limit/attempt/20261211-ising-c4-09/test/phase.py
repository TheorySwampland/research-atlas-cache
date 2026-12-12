"""Search tiny exact-enumeration examples numerically. Only a falsification tool."""
import argparse
import numpy as np
from scipy.optimize import brentq


def root(x, p, v):
    signs = x@v
    def char(t):
        return p@np.cos(signs*t)
    hi = 0.
    while char(hi)>0 and hi < 9:
        hi += .03
    return brentq(char, hi-.03, hi) if hi < 9 else None


def check(n, mode, rng, steps):
    x = (((np.arange(2**n)[:,None] >> np.arange(n)) & 1)*2.-1.)
    smallest = 0.0
    for i in range(steps):
        J = np.triu((rng.random((n,n)) < rng.uniform(.2,1.)) * rng.exponential(.7,(n,n)),1)
        u = ((x@J)*x).sum(1)
        p = np.exp(u-u.max())
        p /= p.sum()
        f = rng.exponential(1,n)**rng.uniform(.3,3.)
        f /= f.max()
        r = root(x,p,f)
        if r and r>np.pi/2+1.e-6: continue
        if r is None: continue
        v = f*(r*rng.uniform(.01,.9999))
        g = rng.exponential(1,n)**rng.uniform(.3,3.)
        g *= (rng.random(n) < rng.uniform(0,1))
        if not g.max(): g[rng.integers(n)] = 1.
        g *= 10**rng.uniform(-2,1)/g.max()
        if mode == "GHS": g = g*0
        if mode == "pair" and i%2==0: v[rng.permutation(n)[2:]]=0.
        if mode in ("tube","pair","strength"): g = g*rng.choice([-1,1],n)
        w = p*np.exp(x@(g+1j*v))
        z = w.sum()
        a = w@x/z
        b = (x.T*w)@x/z
        c = b-np.outer(a,a)
        if mode == "pair":
            qi = p*np.exp(1j*(x@v))
            ai = qi@x/qi.sum()
            ci = ((x.T*qi)@x/qi.sum()-np.outer(ai,ai)).real
            e = np.min((ci-np.abs(c))/(1.+np.abs(ci)))
        if mode == "strength":
            mg = (p*np.exp(x@g))@x/(p@np.exp(x@g))
            e = abs(z)/(p@np.exp(x@g))-(p@np.cos(x@v))*np.sqrt(np.prod(1.+(mg*np.tan(v))**2))
        if mode == "phase":
            e = np.linalg.eigvalsh(-c.imag)[0]
        if mode == "tube":
            e = min(abs(z)/(p@np.exp(x@g))-p@np.cos(x@v),
                    np.min((p*np.sin(x@v))@x/(p@np.cos(x@v))-a.imag))
        if mode == "GHS":
            xi = x-a
            e = min(np.linalg.eigvalsh((xi.T*(w*xi[:,j]/z))@xi*1j).real[0]
                    for j in range(n))/(1+np.linalg.norm(c)*np.linalg.norm(a))
        smallest = min(smallest, e)
        if e < -2.e-8:
            if np.any(p@np.cos((x*v)@((x.T+1.)/2)) <= 0.): continue
            print("Check root and accuracy separately", n,i, e,
                  dict(J=J.tolist(), v=v.tolist(),g=g.tolist()), flush=True)
            return False
    print(mode, n, steps, smallest, flush=True)
    return True


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument('mode', choices=['phase','GHS','tube','pair','strength'])
    parser.add_argument('--seed', type=int, default=1963399)
    parser.add_argument('--steps', type=int, default=3000)
    parser.add_argument('--size', type=int, default=9)
    args=parser.parse_args()
    rng=np.random.default_rng(args.seed)
    for n in range(2,args.size+1):
        if not check(n,args.mode,rng,args.steps): break
