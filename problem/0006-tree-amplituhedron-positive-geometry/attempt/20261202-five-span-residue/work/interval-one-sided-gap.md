# One-sided quotient walls of the normalized interval chart

The strict \(6789\) chart extends to the one-sided ties \(12\) and \(45\), singly and together, while \(g_2,g_3>0\). Unlike interior fusion, these ties need not identify the source columns and do not reduce the interval to a point. The relative quotient form survives, and the simple gap poles have normalized residues from the smaller quotient Grassmannians.

## Lift test with a zero endpoint gap

Use the quotient abscissae and normalized ordinates of the [strict-base calculation](interval-strict-base-volume.md), with \(g_i=x_{i+1}-x_i\). Replace the first and last consecutive slope differences by
\[
 S_1=g_1\,\frac{y_3-y_2}{g_2}-(y_2-y_1),\qquad
 S_3=(y_5-y_4)-g_4\,\frac{y_4-y_3}{g_3}.
\]
These are \(g_1T_1,g_4T_3\) when the gaps are strict. Together with \(T_2\), they are nonsingular linear coordinates in the three free ordinates: the determinant is \(-1/(g_2g_3)\) with \(y_1=y_5=0\). This holds at the tied gaps as well. The rescaled slopes for lift translation are \(g_1T_1(\kappa/m),T_2(\kappa/m),g_4T_3(\kappa/m)\), continued by these formulas. At the left tie the first slope is \(\kappa_1/m_1-\kappa_2/m_2>0\); at the right tie the last is \(\kappa_5/m_5-\kappa_4/m_4>0\). The middle slope stays strictly negative.

At \(g_1=0\), the triples using both 1 and 2 test \(y_1-y_2\ge0\). In any triple that uses just one of the two tied left labels, taking label 2 is the stricter inequality, because the coefficient of the leftmost ordinate is positive. The right tie similarly tests \(y_5-y_4\ge0\), and label 4 gives the stricter inequality when only one right label is used. Thus all remaining tests are consecutive tests for the retained strictly spaced list (use \(234\) if both ties occur). The complete inside test is \(S_1,T_2,S_3\ge0\), without any new conditions at the double wall.

The three-inside source minors multiply these inside tests by the exterior heights, and the two-inside source minors use weakly positive quotient pairs times nonnegative exterior pairs. The remaining source minors vanish by ranks. Consequently the relative condition is still the **same projective six-test orthant quotient**, with nonsingular coordinates and the same slope signs. This applies on the relative interior where there is a positive lift interval and the rank-three ray is defined. At positive values of the endpoint tests a tied pair has distinct ordinates, so the source columns are not proportional.

The [exact fixture](../script/check-interval-end-gaps.py) uses \(x=(0,0,1/2,1,1)\) and \(y=(0,-1,-2,-1,0)\), giving tests \(1,4,1\). It checks all 126 maximal source minors with strict exterior heights, and independently at the angular end where only the height of column 9 vanishes. In the strict-height fixture the only zeros among the 60 two-inside/two-exterior minors are the 12 using pair \(12\) or \(45\); all 40 three-inside/one-exterior minors are positive. Both end gaps can open independently with the ordinate tests remaining strict.

## Base residues and their orders

Changing the source test logarithms from \(T_1,T_3\) to \(S_1,S_3\) adds only \(d\log g_1,d\log g_4\) terms. These vanish against the full base wedge. Each test and its signed slope are scaled by the same gap, so the normalized target quotient is unchanged on the strict set and continues without a singular test change to the ties. The fixed-data target triangulation therefore computes the relative form also on the gap walls. Only the base form contributes the gap poles.

In the exact base order
\[
  d\log m_2\wedge d\log m_3\wedge d\log m_4
  \wedge \frac{dx_2\wedge dx_3\wedge dx_4}{g_1g_2g_3g_4},
\]
the \(g_1\) residue has negative sign with the three \(m\) factors kept first in its tangential expression; the \(g_4\) residue has positive sign in that same convention. Their magnitudes are the unit retained \(\operatorname{Gr}_{>0}(2,4)\) form times the positive duplication-ratio logarithm. With \(g_1\) taken first then \(g_4\), the double residue has positive sign in the order of the three \(m\) factors followed by \(dx_3/[x_3(1-x_3)]\). It is the unit \(\operatorname{Gr}_{>0}(2,3)\) form and two duplication logarithms, in that specified order. This follows by \(dx_2=dg_1,\ dx_4=-dg_4\); exchanging normal order changes the sign.

The same gap computation can be made on the [one-zero-height angular chart](interval-angular-base-volume.md): the quotient form of its base is identical, the remaining positive exterior heights still test the three inside inequalities, and the three exterior tests retain the angular chart's nonzero slopes. The explicit angular fixture above shows this mixed corner is reached. Thus the gap residues commute with the height residue up to normal-order sign on the overlapping chart, not just at positive heights. Interior quotient fusion, loss of the quotient pivot, and simultaneous exterior height zeros are separate cases.
