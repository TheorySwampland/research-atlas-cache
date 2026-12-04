# The common-triple fusion opens in an exact simplicial cone

On the distinct common-triple branch, a strict exterior lift over a fused triple has three independent transverse normals. The target is exactly a simplicial cone in those normals, while the three-dimensional allowed lift polytope collapses to a point at a linear rate. The simplicial target cone does not imply that the lift polytope is a simplex or a box.

## Normalize the two inside differences with opposite signs

Use the rotated inside-first frame and the [three-pair exterior test](common-triple-mixed-test.md). Choose the corank-one kernel sign with \(\kappa_1>0,\kappa_2<0,\kappa_3>0\). Put
\[
 A=\kappa_1/p_1-\kappa_2/p_2>0,\qquad
 B=\kappa_3/p_3-\kappa_2/p_2>0.
\]
The lift translation changes \(d_1,d_2\) with coefficients \(-A,B\), so the vector \(D=d_1/A+d_2/B\) is a target coordinate. Anchor the lift by \(d_1=0\), uniquely, and write \(e_j\) for its exterior columns. They are strictly positive in the open patch under consideration. For another lift write \(T=d_1/A\); its normalized differences and exterior columns are
\[
 T,\quad D-T,\quad e_j-\eta_j T,\qquad \eta_j=\kappa_{j+3}.
\]
In this chart \(D\) varies freely at fixed exterior anchor and inside row before imposing positivity: change only the second inside difference after anchoring and removing the irrelevant common inside translation.

Write \(L_{lm}(Z)=\det(Z,e_l,e_m)\), \(S_j=\det(T,D,e_j)\). The three-inside tests are \(S_j\ge0\) since the shift in \(e_j\) drops out. The two-inside tests of \(T\) are exactly \(L_{lm}(T)\ge0\). For the other difference the exact identity is
\[
 \det(D-T,e_l-\eta_l T,e_m-\eta_m T)
 = L_{lm}(D-T)+\eta_l S_m-\eta_m S_l .
\]
For all three defining pairs \((1,2),(1,6),(5,6)\), the kernel signs are \(\eta_l<0<\eta_m\). Consequently any allowed lift has \(T,D-T\in K_0\), where \(K_0=\operatorname{pos}(e_1,e_6,e_1-([156]/[256])e_2)\) is the anchor cone. In particular \(D\in K_0\). This necessity does not assume that the translated exterior itself stays strict. Conversely \(D\in K_0\) is sufficient: take the anchor \(T=0\), for which the exterior is strict, the mixed pair tests reduce to those of \(D\), and \(S_j=0\). Thus the reached target is exactly \(D\in K_0\); the three defining pair inequalities are independent target normals. When \(D=0\), pointedness forces \(T=0\). The inside differences vanish, so the source columns of the triple are positively proportional in a unique lift.

## Lift size and its scaled limit

In the simplicial coordinates of \(K_0\), \(0\le T\le D\) coordinatewise. This proves linear shrinkage of the complete allowed fiber and gives strict translated exterior positivity for sufficiently small \(D\). In particular the twelve tests from the strict chart apply uniformly in the shrinking fiber.

For a fixed interior \(D_0\) and \(D=\epsilon D_0\), put \(T=\epsilon X\). The scaled lift polytope is the subset of \(X,D_0-X\in K_0\) satisfying
\[
 \det(X,D_0,e_j)\ge0,\qquad
 L_{lm}(D_0-X)\ge
  \epsilon\bigl[\eta_m\det(X,D_0,e_l)-\eta_l\det(X,D_0,e_m)\bigr]
\]
for the six labels and three defining pairs, respectively. Thus it is an explicitly controlled deformation of the anchor box cut by six homogeneous halfspaces. The limiting cut box is full-dimensional: take
\[
 X_*=\tfrac12D_0+\delta(e_6-e_1)
\]
with small \(\delta>0\). Both \(X_*,D_0-X_*\) stay in the strict cone, and all six triple tests are strict, since \(\det(e_6-e_1,D_0,e_j)=L_{j6}(D_0)+L_{1j}(D_0)>0\) (the term with repeated index is zero). The correction inequalities are \(O(\epsilon)\) over the compact box. Interpolating every point of the limiting cut box toward \(X_*\) by a fraction \(O(\epsilon)\) pays these errors uniformly for this fixed direction, proving \(O(\epsilon)\) Hausdorff convergence of the scaled fibers. The implied constant can depend on \(D_0\); no uniform claim at its exterior walls is made.

The [exact replay](../script/check-common-triple-fusion-cone.py) checks the determinant identity, the fused apex, and a strict lifted interior direction against all source minors and projected rank. The result provides the transverse target and the actual fiber limit for a future form comparison. It does not yet identify the normalized common-triple form.
