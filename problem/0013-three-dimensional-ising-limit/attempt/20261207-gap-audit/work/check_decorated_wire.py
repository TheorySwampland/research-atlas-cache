"""Exact transfer of a 3x3x3 cube, its edited lattice and its eight terminals."""
import itertools
import math
from fractions import Fraction

import numpy as np


BETA = .221654626
PAIRS = tuple(itertools.combinations(range(4),2))
MARKS = ((),*PAIRS,(0,1,2,3))
CORNERS = ((0,0,0),(2,2,0),(2,0,2),(0,2,2))
FACES = ((1,1,0),(1,1,2),(0,1,1),(2,1,1))


def position_parent(site):
    """Dropping the greatest odd coordinate attaches each extra site to one edge."""
    axis = max(i for i, value in enumerate(site) if value % 2)
    return tuple(value - int(i == axis) for i,value in enumerate(site))


def coupling(a,b,wire,bud):
    if wire is None:
        return BETA
    sparse, dense = sorted((a,b),key=lambda x:sum(v%2 for v in x))
    odd = sum(x%2 for x in dense)
    if odd == 1:
        return wire
    return bud if position_parent(dense)==sparse else 0.


def fine_moments(sources,wire,bud):
    coords = list(itertools.product(range(3),repeat=2))
    pos = {a:i for i,a in enumerate(coords)}
    signs = 1-2*((np.arange(512)[:,None]>>np.arange(9))&1)
    vector = np.ones((512,len(MARKS)))
    for z in range(3):
        if z:
            for j,(x,y) in enumerate(coords):
                c = coupling((x,y,z-1),(x,y,z),wire,bud)
                pair = vector.reshape(-1,2,2**j,len(MARKS))
                first, second = pair[:,0].copy(),pair[:,1].copy()
                pair[:,0] = math.exp(c)*first+math.exp(-c)*second
                pair[:,1] = math.exp(-c)*first+math.exp(c)*second
        energy = np.zeros(512)
        for i,(x,y) in enumerate(coords):
            for other in ((x+1,y),(x,y+1)):
                if other in pos:
                    j = pos[other]
                    energy += coupling((x,y,z),(*other,z),wire,bud)*signs[:,i]*signs[:,j]
        vector *= np.exp(energy)[:,None]
        for j,mark in enumerate(MARKS):
            for k in mark:
                x,y,sz = sources[k]
                if z==sz: vector[:,j] *= signs[:,pos[x,y]]
    moments = vector.sum(axis=0)
    return moments/moments[0]


def projected_moments(sources,wire,bud):
    corners = list(itertools.product((0,2),repeat=3))
    pos = {a:i for i,a in enumerate(corners)}
    signs = 1-2*((np.arange(256)[:,None]>>np.arange(8))&1)
    coarse = math.atanh(math.tanh(wire)**2)
    energy = np.zeros(256)
    for i,a in enumerate(corners):
        for j,b in enumerate(corners[:i]):
            if sum(u!=v for u,v in zip(a,b))==1: energy += coarse*signs[:,i]*signs[:,j]
    prob = np.exp(energy); prob /= sum(prob)
    inserts=[]
    for site in sources:
        factor=1.
        while sum(x%2 for x in site)>1:
            factor *= math.tanh(bud);site=position_parent(site)
        if site in pos: inserts.append(factor*signs[:,pos[site]])
        else:
            axis = next(i for i,v in enumerate(site) if v%2)
            left = tuple(v-int(i==axis) for i,v in enumerate(site))
            right = tuple(v+int(i==axis) for i,v in enumerate(site))
            inserts.append(factor*.5*math.tanh(2*wire)*(signs[:,pos[left]]+signs[:,pos[right]]))
    return np.array([prob@np.prod([inserts[j] for j in mark],axis=0) if mark else 1.
                     for mark in MARKS])


def cumulant(moments):
    _,g01,g02,g03,g12,g13,g23,four = moments
    return g01*g23+g02*g13+g03*g12-four


def rational_moments(sources, full_t=None, port_t=None, leaf_t=None):
    # Exact finite-spin trace with integer weights den(t)+num(t)*sigma_u*sigma_v.
    def ratio(a,b):
        if full_t is not None: return full_t
        sparse, dense = sorted((a,b),key=lambda x:sum(v%2 for v in x))
        if sum(v%2 for v in dense)==1: return port_t
        return leaf_t if position_parent(dense)==sparse else Fraction(0)
    coords=list(itertools.product(range(3),repeat=2)); index={a:i for i,a in enumerate(coords)}
    signs=1-2*((np.arange(512)[:,None]>>np.arange(9))&1)
    arr=np.full((512,len(MARKS)),1,dtype=object)
    for z in range(3):
        if z:
            for j,(x,y) in enumerate(coords):
                t=ratio((x,y,z-1),(x,y,z)); a,b=t.denominator+t.numerator,t.denominator-t.numerator
                pair=arr.reshape(-1,2,2**j,len(MARKS)); u,v=pair[:,0].copy(),pair[:,1].copy()
                pair[:,0],pair[:,1]=a*u+b*v,b*u+a*v
        w=np.full(512,1,dtype=object)
        for j,(x,y) in enumerate(coords):
            for o in ((x+1,y),(x,y+1)):
                if o in index:
                    t=ratio((x,y,z),(*o,z))
                    w*=t.denominator+t.numerator*signs[:,j]*signs[:,index[o]]
        arr*=w[:,None]
        for col,mark in enumerate(MARKS):
            for k in mark:
                x,y,h=sources[k]
                if h==z: arr[:,col]*=signs[:,index[x,y]]
    vals=arr.sum(axis=0)
    return [Fraction(n,vals[0]) for n in vals]


def certify_edit_signs():
    lo,hi=Fraction(1,5),Fraction(23,100)
    port_lo,port_hi=Fraction(44,100),Fraction(48,100)
    bud_lo,bud_hi=Fraction(49,100),Fraction(58,100)
    # Each following value is an exact rational with the shown rounded display.
    orig_hi=cumulant(rational_moments(CORNERS,hi))
    adjust_lo=cumulant(rational_moments(CORNERS,None,port_lo,bud_lo))
    orig_lo=cumulant(rational_moments(FACES,lo))
    adjust_hi=cumulant(rational_moments(FACES,None,port_hi,bud_hi))
    assert adjust_lo>orig_hi and adjust_hi<orig_lo
    print("corner upper(original), lower(repaired):", float(orig_hi),float(adjust_lo))
    print("face lower(original), upper(repaired):", float(orig_lo),float(adjust_hi))


if __name__=="__main__":
    t=math.tanh(BETA); wire=math.atanh(math.sqrt(t)); s=math.tanh(2*wire)
    p=(-3+math.sqrt(9+4*((2**2.25-1)/s-3)))/2
    print(f"J*={wire:.9f}, p at A=2^(9/4): {p:.9f}, bud J={math.atanh(p):.9f}")
    print("source\tU_original\tU_after_cut\tU_mass_only\tU_mass_and_source")
    for name,sources in (("corners",CORNERS),("faces",FACES)):
        full=fine_moments(sources,None,None)
        values=[cumulant(full)]
        for port,bud in ((BETA,BETA),(wire,BETA),(wire,math.atanh(p))):
            fine=fine_moments(sources,port,bud)
            projected=projected_moments(sources,port,bud)
            assert np.max(np.abs(fine-projected))<2e-13
            values.append(cumulant(fine))
        print(name,*(f"{v:.10g}" for v in values),sep='\t')
    certify_edit_signs()
