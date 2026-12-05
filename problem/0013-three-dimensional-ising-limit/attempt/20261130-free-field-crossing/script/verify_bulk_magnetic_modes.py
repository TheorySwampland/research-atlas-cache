"""Rational bounds for reflected magnetic dipoles of three-dimensional OS fields."""

from fractions import Fraction as F
from math import comb, isqrt
import json


def mass_envelope():
    # z=exp(-m/1000); exponents and amplitudes are rounded outwards.
    scale = 1000
    precision = 10**6
    times = (2, 3, 4)
    gaps = {t: isqrt((1 + t*t)*scale**2) - scale*t for t in times}
    amplitudes = {}
    for t in times:
        floor_value = isqrt((t*precision)**2 // (1 + t*t))
        amplitudes[t] = F(floor_value, precision)
        assert amplitudes[t]**2 <= F(t*t, 1+t*t) < (amplitudes[t]+F(1,precision))**2
        assert (scale*t+gaps[t])**2 <= (1+t*t)*scale**2 < (scale*t+gaps[t]+1)**2
    n2, n3, n4 = gaps[2], gaps[3]+1, gaps[4]
    c2, c3, c4 = amplitudes[2]+F(1,precision), amplitudes[3], amplitudes[4]+F(1,precision)
    # P=(91/100) h2_lower h4_lower - (8/9) h3_upper^2.
    alpha, beta = F(91,100), F(8,9)
    polynomial = {0:alpha-beta, n2:-alpha*c2, n4:-alpha*c4,
                  n2+n4:alpha*c2*c4, n3:2*beta*c3, 2*n3:-beta*c3*c3}
    degree = 1795
    denominator = {k:comb(degree,k) for k in polynomial}
    numerators = {k:comb(degree,k) for k in polynomial}
    minimum, index = F(1), None
    for j in range(degree,-1,-1):
        coefficient = sum(v*F(numerators[k],denominator[k]) for k,v in polynomial.items())
        if coefficient < minimum:
            minimum, index = coefficient, j
        if j:
            for k in polynomial:
                numerators[k] = numerators[k]*(j-k)//j if j >= k else 0
    assert minimum > F(1,4000)
    # A positive mass showing that 10 percent is false in this same geometry.
    z = F(49,50)
    h2_upper = 1-amplitudes[2]*z**(gaps[2]+1)
    h4_upper = 1-amplitudes[4]*z**(gaps[4]+1)
    h3_lower = 1-(amplitudes[3]+F(1,precision))*z**gaps[3]
    relative_det_upper = 1-beta*h3_lower**2/(h2_upper*h4_upper)
    assert relative_det_upper < F(1,10)
    return {"lower_fraction":"9/100","Bernstein_degree":degree,
            "least_coefficient_index":index,"least_coefficient_strict_lower":"1/4000",
            "shell_mass_countercheck":"-1000 log(49/50)",
            "upper_fraction_for_that_mass":"1/10"}


def wide_square():
    a,b,l = 1,4,128
    diagonal_factor = (1-F(2*a,l))*(1-F(2*b,l))
    margin = diagonal_factor-F(4*a*b,(a+b)**2)
    within_distance_sq = F(l*l,2) + (a-b)**2
    relative_error = F(32*a*b,1)/(within_distance_sq*margin)
    assert relative_error < F(56,1000)
    row_sum = F(8,17-1)
    error_norm = F(512,64**2)
    assert 2*(1-row_sum)**2 - error_norm == F(3,8)
    return {"depths":[a,b],"diameter":l,"relative_chiral_norm_error_cap":str(relative_error),
            "depth_ratio":289,"normalized_magnetic_off_diagonal_row_sum_cap":str(row_sum),
            "normalized_quartic_Gram_error_cap":str(error_norm),
            "normalized_physical_Gram_lower":"3/8"}


if __name__ == "__main__":
    print(json.dumps({"unit_dipole":mass_envelope(),"wide_square":wide_square()},indent=2))
