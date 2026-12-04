"""Check the interior Fejer filter and the two-particle radial shell of a GFF."""

import json
from itertools import combinations_with_replacement, product
from math import acos, asin, cos, expm1, log, sin, sqrt
from collections import Counter

import sympy as sp


def fejer_polynomial(n, center, x):
    """Evenly reflected Fejer kernel in the shifted Chebyshev basis."""
    assert n >= 2
    y_star = 2*center-1
    t = sp.chebyshevt
    numerator = sp.Rational(2, n) + sp.Rational(4, n**2)*sum(
        (n-j)*t(j, y_star)*t(j, 2*x-1) for j in range(1, n))
    f_double = sp.Rational(1, n) + sp.Rational(2, n**2)*sum(
        (n-j)*t(2*j, y_star) for j in range(1, n))
    return sp.Poly(numerator/(1+f_double), x)


def normalized_fejer(n, theta):
    a = sum(cos(j*theta) for j in range(n))
    b = sum(sin(j*theta) for j in range(n))
    return (a*a+b*b)/n**2


def filter_check():
    x = sp.Symbol("x")
    half = sp.Rational(1, 2)
    centers = (half, sp.Rational(4, 5), sp.Rational(5, 17))
    largest_error = 0.0
    for n, center in product(range(2, 13), centers):
        polynomial = fejer_polynomial(n, center, x)
        theta_star = acos(float(2*center-1))
        assert polynomial.eval(center) == 1
        assert polynomial.degree() <= n-1
        assert (polynomial.degree() == n-1) == bool(sp.chebyshevt(n-1, 2*center-1))
        for j in range(41):
            point = sp.Rational(j, 40)
            theta = acos(float(2*point-1))
            expected = (normalized_fejer(n, theta-theta_star)+normalized_fejer(n, theta+theta_star))
            expected /= 1+normalized_fejer(n, 2*theta_star)
            actual = polynomial.eval(point)
            largest_error = max(largest_error, abs(expected-float(actual)))
            assert actual >= 0
    assert largest_error < 2e-13
    # cos(theta*) = 3/5. Both angular endpoints are at the same gap d,
    # with cos(d)=4/5, so sin(d/2)^2=1/10 and the band leakage is <=20/N^2.
    y_star = sp.Rational(3, 5)
    x_low, x_high = half, sp.Rational(49, 50)
    for x_edge in (x_low, x_high):
        y_edge = 2*x_edge-1
        cosine_gap = y_edge*y_star + sp.sqrt((1-y_edge**2)*(1-y_star**2))
        assert cosine_gap == sp.Rational(4, 5)
    n, r_plus, q = 9, half, sp.Rational(4, 5)
    r_minus = r_plus*q**(n-1)
    assert (r_minus/r_plus)**sp.Rational(1, n-1) == q
    filt = fejer_polynomial(n, q, x)
    leakage = sp.Rational(20, n**2)
    outside = [sp.Rational(j, 500) for j in range(501)
               if sp.Rational(j, 500) <= x_low or sp.Rational(j, 500) >= x_high]
    assert all(0 <= filt.eval(point) <= leakage for point in outside)
    spectral = {0: sp.diag(1, 3), 1: sp.Matrix([[2, 1], [1, 2]]),
                4: sp.Matrix([[4, -2], [-2, 1]]), 8: sp.diag(2, 1)}
    assert all(matrix.is_positive_semidefinite for matrix in spectral.values())
    assert all(not (x_low < q**level < x_high) for level in spectral if level != 1)

    def moment(radius):
        return sum((radius**level*g for level, g in spectral.items()), sp.zeros(2))

    coeffs = [filt.nth(j) for j in range(n)]
    native = sum((a*moment(r_plus*q**j) for j, a in enumerate(coeffs)), sp.zeros(2))
    direct = sum((r_plus**k*filt.eval(q**k)*v for k, v in spectral.items()), sp.zeros(2))
    assert native == direct
    tail = native-r_plus*spectral[1]
    tail_cap = leakage*(moment(r_plus)-r_plus*spectral[1])
    assert tail.is_positive_semidefinite and (tail_cap-tail).is_positive_semidefinite
    amplification = sum(abs(c) for c in coeffs)
    perturbation = sp.diag(sp.Rational(1, 10**8), -sp.Rational(1, 10**8))
    errors = sum((a*sp.sign(a)*perturbation for a in coeffs), sp.zeros(2))
    assert errors == amplification*perturbation
    return {"polynomials_checked": 11*len(centers), "exact_rational_grid_points_per_polynomial": 41,
            "direct_trigonometric_agreement_tolerance": 2e-13,
            "even_N_center_half_degree_example": fejer_polynomial(6, half, x).degree(),
            "moment_fixture": {"number_of_radii": n, "q": str(q), "r_minus": str(r_minus),
                               "r_plus": str(r_plus), "target_x": str(q), "band_endpoints_x": [str(x_low), str(x_high)],
                               "certified_pointwise_leakage_bound": str(leakage), "outside_grid_points": len(outside),
                               "coefficient_l1_norm": str(amplification), "native_filtered_equals_spectral": True,
                               "positive_tail_below_matrix_cap": True}}


def fixed_annulus():
    # theta(q_N^level)=2 asin(sqrt(1-q_N^level)). This form is stable
    # as q_N tends to one and the angular separation tends to zero.
    length = log(4)
    energies = (3.0, 3.5, 4.0)
    root_gap = min(sqrt(energies[1])-sqrt(energies[0]), sqrt(energies[2])-sqrt(energies[1]))
    limit = length*root_gap**2
    samples = []
    for n in (64, 1024, 16384, 262144):
        angles = [2*asin(sqrt(-expm1(-length*level/(n-1)))) for level in energies]
        gap = min(angles[1]-angles[0], angles[2]-angles[1])
        scaled = n*sin(gap/2)**2
        samples.append({"N": n, "N_times_sine_squared_gap_half": round(scaled, 10)})
    assert abs(scaled/limit-1) < 2e-5
    return {"annulus_radius_ratio": "4", "energy_interval_and_target": list(energies),
            "limit_N_times_sine_squared_gap_half": round(limit, 10),
            "limit_N_times_the_leakage_upper_bound": round(2/limit, 8), "samples": samples}


def two_particle_kernel():
    z, u, delta = sp.symbols("z u delta")
    a, b, c, d = sp.symbols("a b c d")
    one = sp.series((1-2*u*z+z*z)**(-delta), z, 0, 3).removeO()
    one = sp.Poly(one, z)

    def cross_term(v, w):
        return sum(one.nth(i)*one.nth(2-i)*v**i*w**(2-i) for i in range(3))

    direct = cross_term(a*c, b*d) + cross_term(a*d, b*c)
    predicted = (a*a+b*b)*(c*c+d*d)*(2*delta*(delta+1)*u*u-delta)+8*delta**2*a*b*c*d*u*u
    assert sp.expand(direct-predicted) == 0
    phi = (1+sp.sqrt(5))/2
    directions = [sp.Matrix(v) for v in ((0, 1, phi), (0, 1, -phi), (1, phi, 0),
                                         (1, -phi, 0), (phi, 0, 1), (phi, 0, -1))]
    squared_angles = sp.Matrix(6, 6, lambda i, j: sp.simplify(
        directions[i].dot(directions[j])**2/(directions[i].norm()**2*directions[j].norm()**2)))
    ones = sp.ones(6)
    assert squared_angles == (4*sp.eye(6)+ones)/5
    half = sp.Rational(1, 2)
    profiles = [(half, -half), (half, sp.Rational(1, 4))]
    s = sp.Matrix([abs(a-b)**(2*delta)*(a*a+b*b) for a, b in profiles])
    t = sp.Matrix([abs(a-b)**(2*delta)*a*b for a, b in profiles])
    wedge = sp.factor(sp.det(sp.Matrix.hstack(s, t)))
    assert sp.simplify(wedge-sp.Rational(9, 64)*4**(-2*delta)) == 0
    scalar_s = 2*delta*(2*delta-1)
    scalar_t = 16*delta**2
    traceless_s = sp.Rational(8, 5)*delta*(delta+1)
    traceless_t = sp.Rational(32, 5)*delta**2
    mean = scalar_s*s*s.T+scalar_t*t*t.T
    traceless = traceless_s*s*s.T+traceless_t*t*t.T
    assert sp.simplify(mean.det()-scalar_s*scalar_t*wedge**2) == 0
    assert sp.simplify(traceless.det()-traceless_s*traceless_t*wedge**2) == 0
    # The two 2x2 angular blocks occur once and five times, respectively.
    ranks = {}
    for dim, expected_rank in [(half, 11), (sp.Rational(3, 4), 12)]:
        sv, tv = s.subs(delta, dim), t.subs(delta, dim)
        gram = sp.kronecker_product(sv*sv.T, 2*dim*(dim+1)*squared_angles-dim*ones)
        gram += 8*dim**2*sp.kronecker_product(tv*tv.T, squared_angles)
        g0, g2 = mean.subs(delta, dim), traceless.subs(delta, dim)
        assert gram == sp.kronecker_product(g0, ones/6)+sp.kronecker_product(g2, sp.eye(6)-ones/6)
        assert gram.rank() == expected_rank
        assert gram.det() == g0.det()*g2.det()**5
        assert g0.is_positive_semidefinite and g2.is_positive_definite
        ranks[str(dim)] = expected_rank
    # The simple eigenvalue lifting from zero is det'(mean)/tr(mean) at the endpoint.
    slope = sp.simplify(sp.diff(scalar_s*scalar_t*wedge**2, delta).subs(delta, half) /
                        mean.trace().subs(delta, half))
    assert slope == sp.Rational(81, 2080)
    return {"normalized_icosahedral_line_count": len(directions), "off_diagonal_squared_dot": "1/5",
            "wick_kernel_coefficient_matches_symbolically": True, "two_angular_block_multiplicities": [1, 5],
            "shell_gram_rank_by_delta": ranks, "smallest_eigenvalue_right_slope_at_half": str(slope),
            "full_determinant_order_at_free_endpoint": 1}


def shell_character(maximum=10):
    z = sp.Symbol("z")
    long, short = (1-z)**(-3), (1+z)/(1-z)**2
    representations = {}
    for name, char in [("long", long), ("short", short)]:
        if name == "long":
            levels = [i+j+k for i, j, k in product(range(maximum+1), repeat=3) if i+j+k <= maximum]
        else:
            levels = [j for j in range(maximum+1) for _ in range(-j, j+1)]
        count = Counter(a+b for a, b in combinations_with_replacement(levels, 2) if a+b <= maximum)
        char2 = (char**2+char.subs(z, z**2))/2
        terms = sp.series(char2, z, 0, maximum+1).removeO().as_poly(z)
        assert all(count[k] == terms.nth(k) for k in range(maximum+1))
        representations[name] = [count[k] for k in range(maximum+1)]
    assert representations["long"][2] == 12 and representations["short"][2] == 11
    return {"degrees": list(range(maximum+1)), "two_particle_shell_dimensions": representations}


if __name__ == "__main__":
    print(json.dumps({"scope": "Exact spectral and Gram fixtures; the finite tests use generalized-free data.",
                      "interior_filter": filter_check(), "fixed_annulus_scaling": fixed_annulus(),
                      "level_two_gram": two_particle_kernel(),
                      "boson_character": shell_character()}, indent=2))
