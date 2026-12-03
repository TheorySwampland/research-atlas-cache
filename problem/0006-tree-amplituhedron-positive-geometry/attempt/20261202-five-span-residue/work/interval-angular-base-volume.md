# Unit tangential form on the strict angular base

The [fixed-data target triangulation](interval-angular-quotient-cone.md) leaves the base volume to be determined. On the strict angular chart with zero height at column 9, the base is positive \(\operatorname{Gr}(2,5)\) and two positive height ratios. Its volume is the unit product of the Grassmannian cyclic-minor form and the two height logarithms. This completes the normalization in the stated chart, including changes of the base coordinates.

## Source chart and ordered cuts

Use the positive \([1,5,6,9]\) pivot, so these columns are the standard basis. For \(i=2,3,4\) write the inside column as \(c_i=(a_i,b_i,z_i,d_i)^t\), and introduce
\[
  m_i=a_i+b_i,\qquad x_i=b_i/m_i,\qquad Z_i=z_i/m_i,\qquad y_i=-d_i/m_i .
\]
At the endpoints \(m_1=m_5=1,\ x_1=0,\ x_5=1,\ Z_1=Z_5=y_1=y_5=0\). Put \(g_i=x_{i+1}-x_i>0\). For \(U=Z\) or \(y\) let \(T_i(U)\) be the \(i\)-th consecutive difference of normalized secant slopes. The three-by-three difference matrix with zero endpoint values has determinant \(-1/\prod g_i\): its tridiagonal determinant is \(-(\sum g_i)/\prod g_i\).

The normalized source ridge denominator in this pivot is
\[
 A B D_9 D_3 E_4 E_6 \,s_7 h_8 M,\qquad
 E_4=[4569],\quad E_6=[1269],\quad M=h_7s_8-h_8s_7 ,
\]
where \(c_j=(0,0,h_j,s_j)^t\) for \(j=7,8\). This follows from the retained-Grassmannian and insertion-coordinate normalization in the [source calculation](five-span-source-form.md).

On the angular locus, the inside three-plane contains \(c_9\), so \(Z=0\). Put \(U_i=T_i(Z),\ T_i=T_i(y)\) in the following normal calculation. After dropping their positive prefactors, \(D_9,A,B,D_3\) are respectively
\[
 U_1,\qquad T_1U_2-T_2U_1,\qquad T_2U_3-T_3U_2,\qquad T_3 .
\]
This follows by replacing consecutive normalized columns by their secants and then by differences of secants. The four prefactors, in that order, are \(m_{123}g_1g_2,\ m_{1234}g_1g_2g_3,\ m_{2345}g_2g_3g_4,\ m_{345}g_3g_4\), where \(m_I=\prod_{i\in I}m_i\). The other two are \(E_4=m_{45}g_4\) and \(E_6=m_{12}g_1\). Thus the \((D_9,A,B)\) normal Jacobian in \((U_1,U_2,U_3)\) is positive and includes the factor \(T_1T_2\). This ordered triple cut is a cyclic permutation of \((A,B,D_9)\), with the same sign.

The three inside column Jacobians supply absolute \(\prod_{i=2}^4m_i^3\). The two inverse difference maps supply \((\prod g_i)^2\). Each internal \(m_i\) occurs four times and each \(g_i\) three times in the six prefactors. With \(j_1=s_7/h_7,\ j_2=s_8/h_8-s_7/h_7\), the exterior Jacobian supplies \(h_7h_8\), while \(s_7h_8 M=h_7^2h_8^2 j_1j_2\). Consequently the normalized angular source form is the wedge of
\[
 \omega_{\rm base}=
  \left(\bigwedge_{i=2}^4d\log m_i\right)
  \wedge\frac{dx_2\wedge dx_3\wedge dx_4}{g_1g_2g_3g_4}
  \wedge d\log h_7\wedge d\log h_8
\]
and the five logarithms in \(T_1,T_2,T_3,j_1,j_2\), with absolute coefficient one. The first six differentials are precisely the unit cyclic-minor form in the \([1,5]\) pivot of positive \(\operatorname{Gr}(2,5)\).

The [signed replay](../script/check-angular-base-volume.py) also gives \(+\) relative to the lexicographic pivot volume (columns \(2,3,4\), then \(h_7,s_7,h_8,s_8\)), with normal order \((D_9,A,B)\) followed by the displayed base and simplex orders. The three signs from \(y=-d/m\) combine with the single exterior reorder, both divided-difference signs cancel, and the remaining permutation is even. Any orientation of the previous outer ridge carried by the pivot volume is common to this calculation and the contour.

## Relative projection over the base

Before setting the last exterior column to its pivot unit, use a common ray unit, \(h_6=1,h_9=0\), and retain a signed endpoint test \(s_9>0\) as the sixth homogeneous simplex coordinate. The other exterior tests are \(s_7/h_7-s_6\) and \(s_8/h_8-s_7/h_7\). Together with the three inside \(T_i\) these form a homogeneous positive orthant; a change of the ray unit scales all six tests together. The projected Grassmannian quotient and the height ratios are invariant under shifts of the lift and subsequent pivot normalization. At fixed base the six tests determine the remaining inside positions modulo affine functions of \(x\), and the exterior positions modulo common shear. These operations are exactly the frame freedoms removed before the common projective scaling.

Translation along the ray has three slopes of each sign. The inside signs are \(-,+,-\) by the alternating normalized kernel and \(y=-d/m\); the exterior signs in the order of the two successive tests and the endpoint test are \(+,-,+\). All slopes are nonzero on the strict base. Rescaling the tests by their slope magnitudes changes their logarithmic differentials only by base differentials, which vanish against \(\omega_{\rm base}\). Thus the projective five-simplex source form above projects to the same unit base form times the projectivized canonical form of the five-dimensional quotient cone. Projection commutes with common scaling, so the cone triangulation gives this relative projective form without a choice of scale at a vanishing simplex coordinate.

This gives the angular normalized target form on the strict-base chart and retains the full relative coefficient, rather than just its leading rank-two corner. Signed cyclic reversal exchanges the two angular charts and preserves the magnitude, with the angular normal sign reversed by the reciprocal-chart convention of the [contour calculation](interval-rank-one-angular.md). Degenerate quotient pairs or vanishing remaining exterior heights require another base chart, and this result does not prove global recursion.
