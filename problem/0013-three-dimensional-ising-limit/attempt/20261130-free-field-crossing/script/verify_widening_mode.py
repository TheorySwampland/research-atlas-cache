"""Verify the reflected stress curl and its alternating free-pair normalization."""
from fractions import Fraction as F
import json

import sympy as sp

from verify_crossing_response_transfer import positive_power


def tensor_contraction():
    u, v, z = sp.symbols("u v z", real=True)
    k = [u, v]
    denom = 1 + u**2 + v**2

    def tensor(b, d):
        ibd = int(b == d) - 2*k[b]*k[d]/denom
        return (ibd*(1-2/denom)+4*k[b]*k[d]/denom**2)/(2*denom**3)

    alternating = [(0, 1, 1), (1, 0, -1)]
    norm = sum(i*j*sp.diff(tensor(b, d), k[a], k[c]).subs({u: 0, v: 0})
               for a, b, i in alternating for c, d, j in alternating)
    assert norm == 4

    # Scalar-scalar-stress tensor at one example of the orthogonal pair.
    x, y = (1, 0, -2), (0, 1, -1)
    q1, q2 = (sp.Matrix(x)-sp.Matrix([u,v,z]), sp.Matrix(y)-sp.Matrix([u,v,z]))
    a1, a2 = q1.dot(q1), q2.dot(q2)
    direction = q1/a1 - q2/a2
    pref = 1/sp.sqrt(a1*a2)
    ward = sum(i*sp.diff(pref*direction[b]*direction[2], k[a])
               for a, b, i in alternating).subs({u:0, v:0, z:0})
    target = -4*(sp.Rational(-2,5)-sp.Rational(-1,2))/sp.sqrt(10)**3
    assert sp.simplify(ward-target) == 0
    return {"curl_norm_coefficient": int(norm), "ward_component_sample": str(ward)}


def short_scalar():
    u = sp.Symbol("u", real=True)
    def truncate(e, degree):
        return sp.series(e, u, 0, degree+1).removeO().expand()
    def g(t):
        return 2*(1/t-1/sp.sqrt(t*t+4*u*u))
    gm, g0, gp = [truncate(g(t), 10) for t in (1-u, sp.S.One, 1+u)]
    wick = truncate(2*(gm*gp-g0**2), 10)
    t1,t2 = 1-u/2, 1+u/2
    product = (u**2+t1**2)*(u**2+t2**2)
    projection = truncate(96*u**6*(t1*t2-u**2)**2/product**5, 10)
    assert wick == 96*u**6-960*u**8+6240*u**10
    assert projection == 96*u**6-960*u**8+4440*u**10
    return {"wick_through_degree_ten":str(wick), "projection_through_degree_ten":str(projection),
            "relative_leading_loss":str((wick-projection).coeff(u,10)/96)}


def filtered_short_scalar():
    # Taylor coefficients of a quadratic polynomial to a rational power.
    order = 14
    def quadratic_power(linear, quadratic, exponent):
        f = [F(1)]
        for n in range(1,order+1):
            corr = (2*exponent-n+2)*quadratic*f[n-2] if n>1 else 0
            f.append(((exponent-n+1)*linear*f[n-1]+corr)/n)
        return f
    def entry(r, z, i, j):
        gap = (i*r+j*z)/2
        a,b = [quadratic_power(2*gap, gap**2 + (r+sgn*z)**2, F(-1,2))
               for sgn in (-1,1)]
        return [2*(x-y) for x,y in zip(a,b)]
    def multiply(first, second):
        return [sum(first[i]*second[n-i] for i in range(n+1)) for n in range(order+1)]
    radii = [(F(1),F(4,3)), (F(2),F(-1,24))]
    wick = [F(0)]*(order+1)
    amp = [F(0)]*(order+1)
    factor = quadratic_power(F(3,2), F(25,16), F(-5,2))
    for r,c in radii:
        for k in range((order-3)//2+1):
            v = factor[k] - (F(5,4)*factor[k-1] if k else 0)
            amp[2*k+3] += c*r**(2*k+3)*v
        for z,d in radii:
            a = multiply(entry(r,z,-1,-1),entry(r,z,1,1))
            b = multiply(entry(r,z,-1,1),entry(r,z,1,-1))
            for k in range(order+1):
                wick[k] += 2*c*d*(a[k]-b[k])
    projection = multiply(amp,amp)
    difference = [m-96*p for m,p in zip(wick,projection)]
    assert wick[6] == 96 and difference[:14] == [0]*14 and difference[14]>0
    return {"radii":[1,2], "scaled_coefficients":["4/3","-1/24"],
            "first_relative_loss_degree":8,
            "first_relative_loss_coefficient":str(difference[14]/wick[6])}


def finite_geometry(delta, free_over_ct, a):
    s = F(1)
    def g(t):
        return 2*(positive_power(t, -2*delta)-positive_power(t*t+4*a*a, -delta))
    middle = g(s)
    wick = 2*(g(s-a)*g(s+a)-middle*middle)
    t1, t2 = 1-a/2, 1+a/2
    product = (a*a+t1*t1)*(a*a+t2*t2)
    gamma = F(3,2)*delta**2*free_over_ct
    projection = (256*gamma*positive_power(3*a*a, 1-2*delta)
                  * a**6*(t1*t2-a*a)**2/product**5)
    # Four sums, one for each of the two lower/upper depth profiles.
    # Within every sum there are four unit-mass points at transverse radius a.
    def sum_covariance(vertical_gap):
        h=vertical_gap**2
        return (4*positive_power(h,-delta)+8*positive_power(h+2*a*a,-delta)
                +4*positive_power(h+4*a*a,-delta))
    w01 = sum_covariance(a)
    w12 = sum_covariance(s)
    aggregate_wick = w01*w01 + w12*w12 + sum_covariance(s-a)*sum_covariance(s+a)
    margin = (projection-wick)/aggregate_wick
    assert wick.lo > 0 and (projection/wick).lo > F(11,10) and margin.lo > F(1,10**9)
    return {"delta":str(delta), "CTfree_over_CT":str(free_over_ct), "a_over_s":str(a),
            "projected_over_wick":(projection/wick).decimal_enclosure(),
            "prescribed_normalized_gap":margin.decimal_enclosure()}


if __name__ == "__main__":
    print(json.dumps({"tensor":tensor_contraction(), "free_endpoint":short_scalar(),
                      "two_radius_free_endpoint":filtered_short_scalar(),
                      "example":finite_geometry(F(13,25), F(1), F(1,8))}, indent=2))
