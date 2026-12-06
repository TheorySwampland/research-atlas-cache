# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.2,<3"]
# ///
"""Enumerate the physical spins and bonds independently on a six-site graph."""
from itertools import combinations, combinations_with_replacement, product
import numpy as np

EDGES = [(0,1),(1,2),(2,0),(2,3),(3,4),(3,5),(4,5)]
P = np.array([.31,.46,.57,.52,.41,.65,.37])
N = 6


def components(bits, edges):
    part = [{i} for i in range(N)]
    for i in edges:
        a,b = EDGES[i]
        if not bits[i]:
            continue
        ca = next(s for s in part if a in s)
        cb = next(s for s in part if b in s)
        if ca != cb:
            part.remove(cb)
            ca.update(cb)
    return part


def selected(bits, part, rule):
    if rule == "all":
        return part
    if rule == "empty":
        return []
    seeds = {0}
    if rule == "two":
        seeds.add(4)
    if rule == "adaptive":
        local = components(bits, range(3))
        if len(next(s for s in local if 0 in s))>=2:
            seeds.add(4)
        if any(4 in s and 3 in s for s in part) and 4 in seeds:
            seeds.add(5)
    return [s for s in part if s & seeds]


def spin_basis():
    sig = np.array(list(product((-1,1),repeat=N)))
    coupling = -np.log1p(-P)/2
    weight = np.exp(sum(j*sig[:,a]*sig[:,b] for (a,b),j in zip(EDGES,coupling)))
    return sig, weight/weight.sum()


def main():
    sig, spin_weights = spin_basis()
    patterns = list(product((0,1),repeat=len(P)))
    clusters = [components(b,range(len(P))) for b in patterns]
    prob = np.array([np.prod(np.where(b,P,1-P))*2**len(c) for b,c in zip(patterns,clusters)])
    prob /= prob.sum()
    mass = np.array([.5,1,.2,.7,.3,.9])
    fields = (.25,1.,2.,3.)
    v = spin_weights @ (sig@mass)**2
    correlations = (sig.T*spin_weights)@sig
    p4 = np.einsum('n,ni,nj,nk,nl->ijkl',spin_weights,sig,sig,sig,sig)
    pairs = [(0,1,2,3),(0,2,1,3),(0,3,1,2)]
    checks = 0
    path_checks = 0
    for rule in ("empty","single","two","adaptive","all"):
        geom = [selected(b,c,rule) for b,c in zip(patterns,clusters)]
        for physical_sites in (False,True):
            parts = [kept+([{i} for i in range(N) if all(i not in c for c in kept)] if physical_sites else [])
                     for kept in geom]
            conn = np.zeros((len(parts),N,N))
            fourth = np.zeros((len(parts),N,N,N,N))
            atom_mass = []
            for n, groups in enumerate(parts):
                am = []
                for c in groups:
                    nodes = list(c)
                    conn[n][np.ix_(nodes,nodes)] = 1
                    fourth[n][np.ix_(nodes,nodes,nodes,nodes)] = 1
                    am.append(mass[nodes].sum())
                atom_mass.append(np.array(am))
            two = np.einsum('n,nij->ij',prob,conn)
            cov = lambda x,y: prob@(x*y)-(prob@x)*(prob@y)
            for indices in combinations_with_replacement(range(N),4):
                exact = -p4[indices]
                modified = 2*prob@fourth[(slice(None),)+indices]
                for a,b,c,d in pairs:
                    i,j,k,l = [indices[x] for x in (a,b,c,d)]
                    exact += correlations[i,j]*correlations[k,l]
                    modified -= cov(conn[:,i,j],conn[:,k,l])
                assert exact+1e-12>=modified
                if rule=="all":
                    assert abs(exact-modified)<1e-12
                checks+=1
            conditional_var = np.array([a@a for a in atom_mass])
            for h in fields:
                y=sig@mass
                w=spin_weights*np.exp(h*y)
                native_m=w@y/w.sum()
                z=np.array([np.cosh(h*a).prod() for a in atom_mass])
                deriv=np.array([a@np.tanh(h*a) for a in atom_mass])
                bound=prob@(z*deriv)/(prob@z)+h*(v-prob@conditional_var)
                assert native_m<=bound+2e-13
                if rule=="all":
                    assert abs(native_m-bound)<2e-13 and np.allclose(two,correlations)
                if not physical_sites:
                    z2=np.array([np.cosh(2*h*a).prod() for a in atom_mass])
                    d=4*np.log(prob@z)-np.log(prob@z2)
                    native=4*np.log(w.sum())-np.log(spin_weights@np.exp(2*h*y))
                    assert native+2e-12>=d
        belongs=np.array([[any(i in c for c in g) for i in range(N)] for g in geom])
        full=np.array([[[any(i in c and j in c for c in g) for j in range(N)] for i in range(N)] for g in clusters])
        def noisy(lam,ids):
            s=np.where(belongs,1.,lam)
            i,j,k,l=ids
            q=s[:,i]*s[:,j]*s[:,k]*s[:,l]*full[:,i,j]*full[:,j,k]*full[:,k,l]
            value=2*(prob@q)
            for a,b,c,d in pairs:
                u,v,x,y=[ids[n] for n in (a,b,c,d)]
                value-=cov(s[:,u]*s[:,v]*full[:,u,v],s[:,x]*s[:,y]*full[:,x,y])
            return value
        for ids in combinations(range(N),4):
            lam=np.arange(N)/8
            for i in (2,1,5,0,3,4):
                before=noisy(lam,ids)
                lam[i]=1
                assert noisy(lam,ids)>=before-1e-12
                path_checks+=1
    print(f"{checks} mixed fourth comparisons and {path_checks} sitewise restorations; both scalar models at four fields; full-graph equalities agree with direct spin enumeration.")


if __name__=="__main__":
    main()
