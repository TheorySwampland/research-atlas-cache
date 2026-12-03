# Unit base form on the strict 6789 interval chart

In the strict inside quotient and exterior height chart, the entire \(6789\) wall, not just its angular ends, has an independent base-and-fiber normalization. The base form is the unit positive \(\operatorname{Gr}(2,5)\) form times three height-ratio logarithms. The relative projected form is the projective orthant quotient from the [target triangulation](interval-angular-quotient-cone.md). The decomposition agrees with the normalized angular form as the height of column 9 goes to zero.

## Interior source residue

Use the positive \([1,5,6,9]\) pivot and the normalized inside coordinates of the [angular calculation](interval-angular-base-volume.md). Write \(T_i=T_i(y)\), \(U_i=T_i(Z)\). A rank-three inside lift has \(U_i=\rho T_i\) with \(\rho>0\), and the common exterior ray is \(e=(\rho,-1)\) in the \((c_6,c_9)\) frame. The denominator factors for \(A,B,D_9,D_3,E_4,E_6\) have exactly the six positive quotient prefactors computed in the angular chart. Dropping those prefactors, the four nontrivial inside factors are
\[
 (A,B,D_9,D_3)=(T_1U_2-T_2U_1,\ T_2U_3-T_3U_2,\ U_1,\ T_3).
\]
On the strict chart \(T_2>0\), set \(U_2=\rho T_2,\ U_1=\rho T_1+\xi_1,\ U_3=\rho T_3+\xi_3\). The signed Jacobian of \(U\) from \((\xi_1,\xi_3,\rho)\) is \(-T_2\); the signed normal Jacobian of the stripped \((A,B)\) is \(-T_2^2\). Their ratio is positive \(1/T_2\). Since \(D_9\) becomes \(\rho T_1\), the remaining inside factors are the three logarithms in \(T_i\) and \(d\log\rho\). The powers of all internal \(m_i\) and gaps \(g_i\) cancel as in the angular calculation, leaving the unit \(\operatorname{Gr}_{>0}(2,5)\) form \(\omega_{2,5}\). In moving \(d\rho\) after the six quotient differentials the sign is positive.

Write the exterior columns 7 and 8 as \((h_j,s_j)\) in the pivot, and define their true heights and normalized positions by
\[
 H_j=h_j+\rho s_j,\qquad \theta_j=\rho s_j/H_j.
\]
The endpoint heights are \(H_6=1,\ H_9=\rho\), and \(\theta_6=0,\theta_9=1\). The exterior inequalities are exactly \(H_7,H_8>0\) and \(0<\theta_7<\theta_8<1\) on the strict interior. The denominator \(s_7h_8(h_7 s_8-h_8 s_7)\) is
\[
 \frac{H_7^2H_8^2}{\rho^2}\,\theta_7(\theta_8-\theta_7)(1-\theta_8);
\]
the exterior absolute volume factor at fixed \(\rho\) is \(H_7H_8/\rho^2\). It follows that the normalized rank-three source form in this chart wedges the base
\[
 \omega_{2,5}\wedge d\log\rho\wedge d\log H_7\wedge d\log H_8
\]
with the three \(T_i\) logarithms and the unit two-simplex form
\[
 \frac{d\theta_7\wedge d\theta_8}{\theta_7(\theta_8-\theta_7)(1-\theta_8)}.
\]
The signs are those of the angular pivot convention with \((A,B)\) as the first two normals: their normal Jacobian ratio is positive, and the common exterior shuffle is unchanged.

## Projection and comparison to the angular chart

The six projective simplex tests are \((T_1,T_2,T_3,\theta_7,\theta_8-\theta_7,1-\theta_8)\), in the gauge where the last three sum to one. Their unit projective five-simplex form is the product of the three \(T_i\) logarithms and the displayed simplex form in this gauge. The fixed-data quotient cone has the triangulation of the previous calculation, provided the base is invariant under actual translation and repivoting. This can be checked explicitly.

A lift shift is \(t e\kappa^t\) in the initial row gauge. The new exterior pivot is \(F=1+t e(\kappa_6,\kappa_9)\) with determinant \(D=1+t(\rho\kappa_6-\kappa_9)\). For a column \((h_j,s_j)\), applying \(F^{-1}\) after the shift fixes \(H_j\) and sends the position \(s_j/H_j\) to
\[
 \frac{s_j/H_j-t\kappa_j/H_j+t\kappa_6}{D}.
\]
It fixes the height ratio \(\rho\) as well. The inside quotient coordinates do not change. Inside repivoting subtracts an affine function of \(x\) from the normalized ordinate changes, killed by the divided differences. Thus \(T_i\) changes to \((T_i+t\,T_i(\kappa/m))/D\). All six tests undergo a fixed translation on each base, followed by common projective scaling. The inside signs are \(+,-,+\) by kernel alternation and strict quotient gaps, and the exterior signs are \(-,+,-\). The three-cone target triangulation therefore applies over the strict base, with the same unit Grassmannian and height form. Full base wedges annihilate the base differentials introduced by slope normalizing the tests; no extra scale multiplies the projective relative form.

For the height endpoint \(\rho\to0\), put \(\theta_7=\rho j_1,\ \theta_8=\rho(j_1+j_2)\). Modulo \(d\rho\), the simplex form tends to \(d\log j_1\wedge d\log j_2\); the exact extra factor is \(1/[1-\rho(j_1+j_2)]\). Also \(H_j\to h_j\). Thus the \(\rho\) residue is the previous angular source normalization, with the same base coefficient. The third exterior test tends to the nonzero endpoint scale, and normalizing each of the first two shifted tests by \(\rho\) gives the angular affine gaps. This recovers the same projected angular form, with the contour and reciprocal order conventions already checked. The [exact replay](../script/check-interval-base-volume.py) verifies the normal Jacobian, exterior prefactors, repivot formula and endpoint change.

This identifies the full form on the strict base of the 6789 wall. It does not cover quotient order degenerations, simultaneous exterior height zeros, the other outer-ridge component, or the global boundary list and recursion.
