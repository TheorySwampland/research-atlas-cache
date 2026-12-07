"""Enumerate spins and FK partitions independently on a 2 x 2 x 2 cube."""
import itertools
import math


def cube():
    return [(v, v ^ bit) for v in range(8) for bit in (1, 2, 4) if not v & bit]


def components(mask, edges):
    neighbors = [[] for _ in range(8)]
    for j, (u, v) in enumerate(edges):
        if mask & (1 << j):
            neighbors[u].append(v)
            neighbors[v].append(u)
    seen = set()
    out = []
    for root in range(8):
        if root in seen:
            continue
        group, stack = [], [root]
        seen.add(root)
        while stack:
            v = stack.pop()
            group.append(v)
            for u in neighbors[v]:
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
        out.append(group)
    return out


def main():
    beta, t = .221654626, .91
    edges = cube()
    fx = [.1, .2, .3, .4] + [0.]*4
    fy = [0.]*4 + [.3, .2, .1, .4]
    spin = {}
    for signs in itertools.product((-1, 1), repeat=8):
        p = math.exp(beta*sum(signs[u]*signs[v] for u, v in edges))
        x = sum(a*s for a, s in zip(fx, signs))
        y0 = sum(fy[i]*signs[i] for i in (4, 5))
        y1 = sum(fy[i]*signs[i] for i in (6, 7))
        y = y0+y1
        w = math.cosh(t*y0)*math.cosh(t*y1)
        for k, value in dict(Z=1, plus=math.exp(t*(x+y)), minus=math.exp(t*(x-y)),
                mx=math.exp(t*x), my=math.exp(t*y), cross=x*y, resp=math.exp(t*x)*y,
                wp=w, mxwp=w*math.exp(t*x), xx=(x+y)**2, fourth=(x+y)**4,
                by0=x*y0, by1=x*y1, c00=y0*y0, c01=y0*y1, c11=y1*y1).items():
            spin[k]=spin.get(k,0)+p*value
    z=spin["Z"]
    spin={k:v/z for k,v in spin.items()}
    fk={}
    v = math.expm1(2*beta)
    for mask in range(1 << len(edges)):
        clusters=components(mask, edges)
        p=2**len(clusters)*v**mask.bit_count()
        xs=[sum(fx[i] for i in c) for c in clusters]
        ys=[sum(fy[i] for i in c) for c in clusters]
        parts=[[sum(fy[i] for i in c if i in ij) for c in clusters]
               for ij in ((4,5),(6,7))]
        def mgf(xsign, signs):
            return math.prod(math.cosh(t*(xsign*x+signs[0]*y0+signs[1]*y1))
                             for x,y0,y1 in zip(xs,*parts))
        mx=mgf(1,(0,0))
        b=sum(x*y for x,y in zip(xs,ys))
        resp=sum(y*math.tanh(t*x) for x,y in zip(xs,ys))
        configs=tuple(itertools.product((-1,1),repeat=2))
        for k,value in dict(Z=1,plus=mgf(1,(1,1)),minus=mgf(1,(-1,-1)),mx=mx,
                my=mgf(0,(1,1)),cross=b,resp=mx*resp,weighted_b=mx*b,
                loss=mx*t*(t*b-resp),wp=sum(mgf(0,s) for s in configs)/4,
                mxwp=sum(mgf(1,s) for s in configs)/4).items():
            fk[k]=fk.get(k,0)+p*value
    z=fk["Z"]
    fk={k:v/z for k,v in fk.items()}
    for key in ("plus","minus","mx","my","cross","resp","wp","mxwp"):
        assert math.isclose(fk[key],spin[key],rel_tol=2e-12), key
    theta=t*t*spin["cross"]
    k=.5*math.log(spin["plus"]/spin["minus"])
    gamma=math.log(spin["plus"]/(spin["mx"]*spin["my"]))
    early=math.log(spin["mxwp"]/(spin["mx"]*spin["wp"]))
    m=t*spin["resp"]/spin["mx"]
    l=fk["loss"]/fk["mx"]
    shift=t*t*fk["weighted_b"]/fk["mx"]-theta
    assert 0<gamma<k<m<theta and 0<shift<l
    assert math.isclose(l-shift,theta-m,abs_tol=2e-13)
    u=3*spin["xx"]**2-spin["fourth"]
    assert u*t**4/24 >= theta-gamma
    a=1-t*t*spin["c00"]; b=-t*t*spin["c01"]; d=1-t*t*spin["c11"]
    det=a*d-b*b
    assert a>0 and det>0
    r0=(d*spin["by0"]-b*spin["by1"])/det
    r1=(a*spin["by1"]-b*spin["by0"])/det
    upper=t**4*(r0*r0+r1*r1)/2
    assert 0<early<upper
    print(f"theta={theta:.9f} K={k:.9f} Gamma={gamma:.9f} "
          f"one_sided={theta-m:.9f} two_cell_cost={early:.9f} bound={upper:.9f}")


if __name__=="__main__":
    main()
