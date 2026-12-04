# Consecutive zero exterior heights on the angular face

On the angular face of the normalized \(6789\) interval chart where \(h_9=0\), there is a second reached height wall \(h_8=0\) with \(h_7>0\). Columns 8 and 9 are positively proportional in the exterior plane. This proportionality does not collapse the positive lift interval. The ordered residue, height 9 first and height 8 second, has a unit Grassmannian-and-height base and the same three-cone relative form in nonsingular coordinates. The calculation is for strict inside quotient gaps and a nonzero rank-three ray.

## Minor inequalities and projection

Use the \([1569]\) pivot and angular coordinates of the [one-zero-height computation](interval-angular-base-volume.md). Thus \(Z=0\) for the inside columns, and the exterior columns are \((1,0),(h_7,s_7),(h_8,s_8),(0,1)\) in their plane. Replace the singular test \(j_2=s_8/h_8-s_7/h_7\) by
\[
 J=s_8-h_8s_7/h_7.
\]
Together with \(j_1=s_7/h_7\), these are independent coordinates for \(s_7,s_8\), with determinant \(1/h_7\) in that order, including at \(h_8=0\). The six exterior pair minors, in order \(67,68,69,78,79,89\), are
\[
 h_7 j_1,\quad J+h_8j_1,\quad 1,\quad h_7 J,\quad h_7,\quad h_8 .
\]
Thus the exact angular source conditions remain \(j_1,J\ge0\), \(h_8\ge0\) at fixed \(h_7>0\). Four-inside and three-exterior minors vanish by rank. Two-inside/two-exterior minors are positive quotient pairs times the listed pair minors; three-inside/one-exterior minors are positive heights times inside triple tests, and height 6 is still positive, so all three inside differences remain necessary.

For the homogeneous relative lift, keep the ray unit unfixed and \(s_9\) as the sixth test. In the fixed frame with \(h_6=1,h_9=0\), before removing common shear, the exterior tests are \(s_7/h_7-s_6,\ s_8-h_8s_7/h_7,\ s_9\), with positive \(s\)-axis in the direction of column 9. They are independent modulo the common shear by the height vector. With kernel signs alternating from \(\kappa_1>0\), their lift slopes are \(\kappa_7/h_7-\kappa_6,\ \kappa_8-h_8\kappa_7/h_7,\ \kappa_9\), hence strictly \(+,-,+\) throughout this chart, including at the wall. The inside tests retain \(-,+,-\). Therefore the exact six-test orthant quotient survives; strict feasibility in these coordinates leaves a positive-width lift interval. A strict point cannot be obtained by imposing a unique lift just because \(89\) is a proportional pair: every point of the interval already satisfies that proportionality at \(h_8=0\).

## Ordered normalized residue

In the angular source volume, wedge the full base with the relative wedges. The exterior part uses \(d\log h_7\wedge d\log h_8\) in the base and \(d\log j_1\wedge d\log j_2\) in the relative order. Substituting \(j_2=J/h_8\) leaves the wedge unchanged with \(d\log J\) in place of \(d\log j_2\). In particular, the residue after the angular cut has base \(\omega_{2,5}\wedge d\log h_7\), with unit coefficient and a minus sign when moving \(d\log h_8\) to the front of the angular tangential order (seven preceding differentials). On the target, the same result follows by the three-cone triangulation over this smooth test family: rescaling \(j_2\) to \(J\) also rescales its lift slope by \(h_8\), and the new slope stays nonzero. The full quotient form, not an individual polar term, continues to the residue.

A useful distinction from the strict chart is that its true height \(H_8=h_8+\rho s_8\) is not a free second orthant normal near this stratum. In the original positive pivot at any strict corner lift with \(s_8>0\), the exterior minor \(89\) is \(h_8=H_8-\rho s_8\), so at that lift the opening is inclined in \((\rho,H_8)\). In the angular face the second cut is unambiguous: \(H_8=h_8\) and all lifts have that same height. This calculation does not give a product neighborhood of both height cuts off the angular face.

The [exact check](../script/check-interval-double-height.py) verifies the volume change and all 126 source minors at a strictly feasible double-height fixture and at openings of the exterior normals. Signed reversal gives the opposite endpoint version with zero heights at 6 and 7. The case of three simultaneous zero heights is not addressed.
