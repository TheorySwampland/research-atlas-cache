# Uniform physical fusion normalization on the anchored octant

Keep the external Vandermonde data, inside masses and strict exterior moment-curve anchor of the [radial fixture](common-triple-fan-normalization.md). Let the three target fusion components (a,b,c) vary independently. The actual physical double ridge residue has unit leading normalization on this **entire small octant**, including anisotropic approaches in which some positive components go to zero much faster than the others. Its first correction after removing the logarithms is homogeneous of degree one but nonlinear, so a smooth unit times the product of the three fusion logarithms cannot represent the exact coefficient.

## Exact residue on the octant

The exact fusion tetrahedron provides reached interior lifts for every strictly positive triple of components in this range: retain the fixed interior ratios of the radial fixture and use its uniform small-component inequalities. The two endpoint openings then produce the physical wedge at each of these base points.

Use the pulling fan with vertex 3. For each of its 15 pole sets, construct the gradient and augmented determinants from the same four-minor rows as in the [radial fixture](common-triple-fan-normalization.md), now in (mathbb Q(a,b,c)[x,y]). Take the (x,y) valuations in each order. No first or second normal pole is stronger than simple. Ten terms survive in each order, and the two signed rational sums are identical.

These computations apply to every (0<a,b,c<10^{-8}), not just generic directions. For each leading (x,y) coefficient, its lowest homogeneous polynomial in (a,b,c) has strict common coefficient sign. Every higher monomial is divisible by a monomial of that lowest polynomial. On the stated cube the sum of the higher terms is therefore smaller in magnitude than the lowest polynomial: the replay checks that (10^{-8}) times the sum of the absolute higher coefficients is less than the smallest absolute coefficient of the lowest polynomial. This proves that the (x,y) orders and the signs used in the residues do not specialize on a hidden wall in this fan.

Let (F) denote the common scalar sum, in the same suppressed-volume convention as the fixture, and set (H=54067200000000000,abc,F). This removes the three tentative logarithms and matches the unit leading coefficient computed by the independent source volume. The calculation represents the physical (F) as the sum of the ten determinant fractions; it is not a fit or selection of positive lifts.

## Uniform error and the nonlinear term

Write (H-1=N/Q) in reduced form. Its denominator has positive coefficients and factors as
[
 Q=2703360825(3a+c)(3b+c)(9a+9b+4c)
 prod_{ellinmathcal L}(3+ell),
quad
 mathcal L={168a+228b+188c, 168a+558b+518c, 168a+5838b+518c, 1752a+492b+452c}.
]
Write (Q_3) for its degree-three initial part and (N_4) for the degree-four initial part of (N). The replay verifies that each monomial of (N) is divisible by some monomial of (Q_3). With (s=max(a,b,c)), this gives (|N|le C s Q_3). The part of (N) above degree four is bounded by (C s^2Q_3) in the same way. Also (Q/Q_3=1+O(s)), uniformly on the octant, by the four smooth factors. Consequently
[
 H=1+rac{N_4}{Q_3}+O(s^2),qquad
 |H-1|le Cs,
]
without any lower bound on the ratios of the three fusion components.

All coefficients of (N_4) are negative, and (Q_3) does not divide (N_4). The degree-one directional correction is thus strictly negative on the open octant and is not a linear functional. The normalized coefficient has no differentiable extension through the apex, even after multiplication by a nonzero smooth target-volume factor, which changes the first directional correction only by a nonzero scalar and a linear term. This does not contradict unit logarithmic leading normalization: the signed contributions of the other fiber poles matter at the very next order.

The [exact replay](../script/check-common-triple-octant.py) verifies the sum, support and divisibility tests. The exterior and inside anchors are still fixed here. This does not show an octant estimate for arbitrary positive external and tangential data, nor that the residual denominator factors themselves describe real facet patches outside this octant.
