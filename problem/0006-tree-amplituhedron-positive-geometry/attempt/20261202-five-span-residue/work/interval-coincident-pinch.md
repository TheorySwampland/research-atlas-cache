# Coincident upper pinches are two independent target normals

The \(T_1/N\) pole outside the reached direction quadrilateral can exchange roles with its \(T_3/N\) edge as the inside data vary. At their coincidence the fixed-data directional coefficient has a double pole. On the full angular-opening chart this is the restriction of a **unit codimension-two target residue**, not a double pole in a single target divisor.

## The reached target quadrant

Use the [triple-height fixtures](interval-three-height-cone.md), now with \(T_1=A-48t\) and the other five affine tests unchanged:
\[
 T_2=2+120t,\quad T_3=2-420t,\quad P=1+28t,\quad R=2-8t,\quad S=1+t.
\]
On the positive-height direction slice \(x=1\) let \(N/h_7=n=S-yR\) and \(M/h_7=m=R-P\). The \(n\)-root \(t_n=(2y-1)/(1+8y)\) increases with \(y\). At
\[
 t_*=\frac1{210},\qquad A_*=\frac{8}{35},\qquad y_*=\frac{211}{412}
\]
the root reaches both upper endpoints. The other three tests \(T_2,P,m\) are strictly positive there. The \(n\)-root is the unique maximum lower root on a neighborhood, so the realized target is precisely
\[
 u=T_1(t_n)\ge0,\qquad v=T_3(t_n)\ge0 .
\]
The derivative \(\partial_y t_n=10/(1+8y)^2>0\); the Jacobian \(\partial(u,v)/\partial(A,y)=-420\partial_y t_n\ne0\). Therefore the two inequalities open independently across the full target chart. The boundary lifts at \(u=0\) or \(v=0\) are unique near their intersection. There is no additional pair inequality: \(P>0\), \(m>0\), and \(n\ge0\) suffice for all exterior pairs at these positive heights. The same reasoning is exact off the radial limit: in the common shear frame the first exterior test is \(P-h_7s_6\) instead of \(P\), and at the fixture it stays strictly positive. \(m,n\) are shear-independent.

For a concrete all-minor fixture take \(h_7=h_8=1/100,\ h_9=y_*/100\). The replay checks its 126 source minors and projected rank. It also independently opens each of \(u,v\), singly and together, in the actual nonnegative source. Thus the boundary interchange can be seen on a real target quadrant, even though the frozen-height direction section has only one visible upper edge at a time.

## Unit residue and the frozen double pole

On the strict normalized \(6789\) wall use the maximum-lower-root section \(n=0\). After normalizing by positive slope magnitudes, the remaining five projective tests are the coordinates of one target simplex, just as in the [resolved chamber calculation](interval-height-chamber.md). The sections \(T_2=0\) and exterior-first-test \(=0\) are absent near this reached corner since both tests are strict at the unique lift. The passive section tests are \(T_2,P,m\), up to positive units and common scale. With \(P=1\) as projective gauge, the local form is the unit base wedged with
\[
 d\log u\wedge d\log v\wedge d\log T_2\wedge d\log m
\]
in the specified induced orientation. Cutting \(u,v\) leaves the projective two-simplex in \((P,T_2,m)\), with no multiplicity, and the ordered cuts differ by the usual sign.

In the [radial contour](interval-three-height-cone.md), the \(n\) term is the sole singular term near these two pinches. In the slice with \(A=A_*\), \(u=(48/420)v\), so the scalar radial coefficient as a function of \(y\) has a true second-order pole:
\[
 \left.\lim_{y\to y_*}(y-y_*)^2\,\frac1y
  \sum_{\mathrm{left}}\operatorname{Res}\frac{dt}{T_1T_2T_3Pmn}\right|_{x=1,A=A_*}
  =\frac{7503125}{141258240896}.
\]
The numerator of this limit is a density coefficient after fixing the tangential frame, not a multiplicity of the target residue. The two regular poles in the opened chart and this frozen pole are checked in the [exact replay](../script/check-interval-coincident-pinch.py). This treats one non-isolated corner of the strict \(6789\) wall; it does not prove a global enumeration.
