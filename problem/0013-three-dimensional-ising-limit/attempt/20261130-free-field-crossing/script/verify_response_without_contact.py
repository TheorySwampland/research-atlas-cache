"""Exact buffered Ising slab checks and two Gaussian/Ising path controls."""

from collections import Counter
from fractions import Fraction as F
import json

from verify_lattice_angular_response import Slab, multiply, packet


def square_orbits():
    """Boundary-spin configurations modulo the axial square and global flip."""
    maps = []
    for swap in (False, True):
        for sx in (-1, 1):
            for sy in (-1, 1):
                mapping = []
                for y in range(3):
                    for x in range(3):
                        i, j = (y, x) if swap else (x, y)
                        mapping.append((sx*i) % 3 + 3*((sy*j) % 3))
                maps.append(mapping)
    remaining = set(range(512))
    orbits = []
    while remaining:
        seed = min(remaining)
        orbit = set()
        for mapping in maps:
            row = sum(((seed >> j) & 1) << k for j,k in enumerate(mapping))
            orbit.update((row, row ^ 511))
        orbits.append(sorted(orbit))
        remaining -= orbit
    assert sum(map(len, orbits)) == 512
    return orbits


def kernel_contraction(slab, boundary, crossing, scalar, orbits):
    rows = []
    a, b = slab.vertical_equal, slab.vertical_unequal
    kernel = [a**(9-i)*b**i for i in range(10)]
    for orbit in orbits:
        i = orbit[0]
        assert all(scalar[j] == scalar[i] and boundary[j] == boundary[i] for j in orbit)
        row = [F(sum(kernel[(i^j).bit_count()]*boundary[j] for j in dest), crossing[i])
               for dest in orbits]
        assert sum(row) == 1
        rows.append(row)
    # Every row dominates the same subprobability measure. The remaining
    # Markov operator contracts oscillation by at most this coefficient.
    return 1-sum(min(col) for col in zip(*rows))


def buffered_slab(h, v, orbits):
    slab = Slab(h,v)
    one = Counter({(0,0): 1})
    x, mx, y, my = [packet(i,j,(1,2)) for i,j in [(1,0),(-1,0),(0,1),(0,-1)]]
    px, py = multiply(x,mx), multiply(y,my)
    def boundary(poly):
        # The old boundary ends at t=1. Add the unused buffer layer t=2.
        return [w*z for w,z in zip(slab.weights, slab.transfer(slab.boundary(poly)))]
    base = boundary(one)
    crossing = slab.transfer(base)
    partition = sum(z*k for z,k in zip(base,crossing))
    def inner(left,right):
        a, b = boundary(left), slab.transfer(boundary(right))
        return F(sum(v*w for v,w in zip(a,b)), partition)

    p, gd = inner(px,one), inner(x,y)
    assert p == inner(py,one) and gd == inner(x,my)
    wick = p**2+2*gd**2
    fx = [F(n,z) for n,z in zip(boundary(px),base)]
    fy = [F(n,z) for n,z in zip(boundary(py),base)]
    u = fx[0]
    assert u == fy[0] and all(abs(r)<=u for r in fx+fy)
    scalar = [i+j-2*p for i,j in zip(fx,fy)]
    variance = sum(t*t*z*k for t,z,k in zip(scalar,base,crossing))/partition
    assert sum(t*z*k for t,z,k in zip(scalar,base,crossing)) == 0
    contraction = kernel_contraction(slab,base,crossing,scalar,orbits)

    def normalized(lower):
        return max(F(0),lower)/wick
    plus = normalized(wick-u**2)
    variance_fit = normalized(2*gd**2-variance/4)
    contracted_plus = normalized(2*gd**2-contraction*(u**2-p**2))
    contracted_fit = normalized(2*gd**2-contraction*variance/4)
    # Only the following audit accesses a four-window target or its parallel version.
    cross_scalar = inner(px+py,px+py)-4*p**2
    actual = 1-inner(px,py)/wick
    assert 0 <= cross_scalar <= contraction*variance <= variance <= 4*(u**2-p**2)
    assert plus <= variance_fit <= contracted_fit <= actual
    assert plus <= contracted_plus <= contracted_fit
    return {"edge_ratios": [str(h),str(v)], "spin_boundary_orbits":len(orbits),
            "plus_lower":str(plus), "conditional_lower":str(variance_fit),
            "boundary_contraction_upper":str(contraction),
            "contracted_plus_lower":str(contracted_plus),
            "contracted_conditional_lower":str(contracted_fit),
            "actual":str(actual)}


def path_check():
    # Cell averages of disjoint unit intervals starting at 0,2,4,6,
    # rho=1/(1+1/n) on a mesh of spacing 1/n. The two upper windows are
    # the reflections of the two lower windows about the central gap.
    result = []
    for n in (1,2,4,8,16):
        rho = F(n,n+1)
        cov = lambda d: sum(rho**(d*n+j-i) for i in range(n) for j in range(n))/n**2
        p = cov(2)
        wick = p*p+cov(4)**2+cov(6)*cov(2)
        deficit = 1-p*p/wick
        assert deficit == 2/(rho**(-4*n)+2)
        # For a Gaussian Markov path with exactly the same two-point function,
        # each conditional product has shape k+c(z^2-1), Var(z^2)=2.
        # On a central cut (the cut site belongs to neither window), c is
        # the product of the two pair-to-cut covariances. Its square is the
        # product of one near and one far reflected-window covariance.
        c_squared = cov(6)*cov(2)
        assert 2*c_squared == wick-p*p
        result.append({"sites_per_window":n, "exact_ising_ratio":str(deficit),
                       "gaussian_boundary_variance":str(2*c_squared),
                       "gaussian_certified_ratio":"0"})
    return result


def nested_slab_check():
    """Two free buffer layers on each side of a 3x3x8 slab."""
    slab = Slab(F(3,2),F(3,2))
    one = Counter({(0,0): 1})
    x,mx,y,my = [packet(i,j,(1,2)) for i,j in ((1,0),(-1,0),(0,1),(0,-1))]
    px, py = multiply(x,mx), multiply(y,my)
    def extend(vector):
        return [w*z for w,z in zip(slab.weights,slab.transfer(vector))]
    def side(poly):
        return extend(slab.boundary(poly))
    def interface_product(left,right):
        return sum(v*w for v,w in zip(extend(left),slab.transfer(extend(right))))

    base = side(one)
    part = interface_product(base,base)
    p = F(interface_product(side(px),base),part)
    gd = F(interface_product(side(x),side(y)),part)
    wick = p**2+2*gd**2
    far = extend(base)
    far_mate = slab.transfer(far)
    far_probability = [F(a*b,part) for a,b in zip(far,far_mate)]
    assert sum(far_probability) == 1
    scalar = side(px+py)
    near_mean = [F(v,b)-2*p for v,b in zip(scalar,base)]
    far_mean = [F(v,b)-2*p for v,b in zip(extend(scalar),far)]
    # Conditional mean of the near-square given each far boundary.
    near_square_vector = [z*v*v for z,v in zip(base,near_mean)]
    near_square_at_far = [F(v,b) for v,b in zip(extend(near_square_vector),far)]
    shell_loss = [t-s*s for t,s in zip(near_square_at_far,far_mean)]
    assert min(shell_loss)>=0
    average = lambda values: sum(v*r for v,r in zip(values,far_probability))
    v_near = average(near_square_at_far)
    v_far = average([s*s for s in far_mean])
    loss = average(shell_loss)
    assert v_near-v_far == loss > 0
    u_near = F(side(px)[0],base[0])
    u_far = F(extend(side(px))[0],far[0])
    assert u_far <= u_near
    lower = lambda variance: max(F(0),2*gd**2-variance/4)/wick
    actual = 1-F(interface_product(side(px),side(py)),part)/wick
    assert lower(v_near) <= lower(v_far) <= actual
    return {"edge_ratios":["3/2","3/2"],"cut_layers":[2,3],
            "variance_loss_over_four_wick":str(loss/(4*wick)),
            "near_conditional_lower":str(lower(v_near)),
            "far_conditional_lower":str(lower(v_far)),
            "actual":str(actual)}


if __name__ == "__main__":
    groups = square_orbits()
    weights = ((2,2),(F(5,3),F(7,4)),(F(3,2),F(3,2)))
    slabs = [buffered_slab(h,v,groups) for h,v in weights]
    assert F(slabs[-1]["plus_lower"]) == 0 < F(slabs[-1]["conditional_lower"])
    print(json.dumps({"status":"pass","graph":"3x3x6 square slab, buffered two-layer packets",
                      "slabs":slabs,"nested_3x3x8_slab":nested_slab_check(),
                      "refining_path":path_check()},indent=2))
