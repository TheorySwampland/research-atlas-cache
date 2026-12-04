# A clipped exterior degeneration and its physical triangle residue

In the local rank-four nine-point common-triple fusion chart, the loss of positivity of the first *anchor* exterior triple does not itself give a boundary of the target image. The fiber crosses it by clipping the source simplex. At the genuine next wall the cap triangle survives, and its normalized weighted contour is the ordered third residue of the physical form.

## Actual lift and genuine wall

Use the rotated label order with common triple \(123\); exterior labels in determinants \([ijk]\) refer locally to rotated columns \(4,\ldots,9\). In the anchor frame require all ordered exterior triples to remain strict except \(\epsilon=[123]_0\), allowed near zero on either side. Maintain the 126 pivot, which stays strict even at \(\epsilon=0\). In the notation of the [fusion chart](common-triple-fiber-simplex.md) take small positive comparable coordinates \(D=a e_1+b e_6+c v\), with \(v=e_1-s e_2\), \(s=[156]/[256]\).

The actual nonnegative pair tests imply \(T,D-T\in K_0\) using just the three defining pairs. That step uses their strict minors, the kernel signs, and the three-inside tests; it does not require \(\epsilon>0\). At \(\epsilon=0\), the tests \(L_{lm}(D)>0\) remain strict: one of \(e_1,e_6\) has a positive test for every pair except \((1,6)\), for which \(L_{16}(v)=s[126]>0\). The \(v\) tests are weakly nonnegative there by continuity from the strict side. Thus the order reduction to \(S_1,S_6\) and the dominance of the upper \((1,2)\) test still hold near this anchor. They force the same tetrahedron as before. All moving exterior three-minors other than \(P(T)=[123]_T\) are strictly positive on it for small \(D\). Conversely, where \(P>0\), the three defining pair tests for the *moving* strict exterior frame imply all pair inequalities; the triple and exterior tests then imply full source positivity. Boundary points with \(P=0\) follow by closure from the strict sides described below.

Write \(P(T)=\epsilon+\ell(T)\), \(A=-\eta_1a,\ B=A+(-\eta_1+s\eta_2)c\), and \(d=(1,(1+A)^{-1},(1+B)^{-1})\). Rank-one expansion gives \(\ell(e_i)=-\eta_i\epsilon\) for \(i=1,2\), and
\[
 q:=\ell(e_6)=-\eta_1[236]+\eta_2[136]-\eta_3[126]>0.
\]
Define \(\lambda=\epsilon(1+B)+bq\). In standard simplex coordinates \(z_1,z_2,z_3,z_4\), the vertex vectors are \(D,(b e_6+c v)/(1+A),b e_6/(1+B),0\). Their values under \(P\) are \(\lambda d_1,\lambda d_2,\lambda d_3,\epsilon\), respectively. Hence the new and only cut is
\[
  P=\epsilon z_4+\lambda\sum_{i=1}^3 d_i z_i\ge0.
\]
For \(b>0\), at \(\epsilon=0\) the actual fiber still has interior, since \(\lambda=bq>0\). In the region \(\epsilon<0\), positive \(\lambda\) clips off the fourth vertex, \(\lambda=0\) retains exactly the cap triangle \(z_4=0\), and negative \(\lambda\) is unreachable. For any cap triangle point at \(\lambda=0\), use cap points for \(\lambda>0\) and, if necessary, approach them from the clipped interior to justify the look at closure. The derivative of \(\lambda\) in a transverse anchor variation \(\epsilon\) is \(1+O(\max(a,b,c))\); \(b\) is fixed positive and small at the simple wall.

The physical bracket is rotated \(1789\), original \(1289\) when the shared triple was \(234\). At \(\lambda=0\), the cap is the vanishing upper mixed \((1,2)\) pair condition, so \(\det(d_2,e'_1,e'_2)=0\) in the moving exterior frame. Its first three columns span a two-plane with the first pair independent, because the 126 pivot is strict and \(P=0\). The five source columns complementary to \(1789\) (rotated \(23456\)) therefore have rank three at generic cap data and rank at most three everywhere there. On the reached side evaluate at \(T_1=D\) on the cap. The complementary minor involving inside column 2 and all three of the first exterior columns is \(p_2\lambda\); its external coefficient in the physical orientation is strictly positive. All complementary contributions are nonnegative there and vanish at the smooth wall. Cauchy–Binet proves the physical bracket is \(\lambda\) times a smooth strictly positive unit, not just zero on the same real set.

## Coarea and the normalization across the anchor zero

The [outer two-residue coarea limit](common-triple-coarea.md) only needs a strict point of the eight factors, an invertible minor of simplex gradients and the constant exterior slope signs. These hold in the clipped interior. The three exterior top-row slopes remain nonzero by continuity at the wall: at \(\epsilon=0\) the first consecutive quadruple already has strict complementary triples among its cofactor terms, and the other slopes are strict. The top/bottom quotient remains a smooth affine split if one uses the exterior 126 pivot.

For absolute normalization use the raw exterior weights \(P_j=[123]_T,[234]_T,[345]_T,[456]_T\). In the old formula the factor \(\omega_{3,6}^{\rm anchor}\prod_j P_j(0)\) is the ordinary smooth anchor chart volume in a fixed 126 frame (up to the chosen unit orientation). In that frame the Grassmannian canonical form is chart volume divided by those four ordered cyclic minors, so the anchor pole in \(\omega_{3,6}^{\rm anchor}\) cancels before taking the limit. Together with the nondegenerate \(D\) coordinates and the inside mass logs, this is the same smooth base factor for the raw form on both sides. Equivalently the identity of source wedge factors from the strict side is rational in the 126 frame and extends there after removing the raw denominators. Neither the normalization of an exterior weight by \(\epsilon\) nor a division by the vanishing 123 pivot is used.

Integrating the dual variable of the simplex cap, as for the strict anchor, gives the raw scalar
\[
 F_{\mathrm{raw}}=\int_{\mathbb R_+^4}
       \exp[-\max_{i=1,\ldots,4}\sum_{j=1}^4 u_j P_j(T_i)]\,du.
\]
At \(\epsilon=0\) the exponent is coercive because each raw weight is strictly positive at a cap vertex, with \(P_1(T_i)=bq\,d_i\) there. Indeed all four coefficients at that vertex are strictly positive, so the integral stays finite across the anchor zero. At fixed small \(b>0\), approach \(\lambda=0\) from the clipped side. In \(\lambda F_{\mathrm{raw}}\) put \(u_1=w/\lambda\). For \(w>0\) the fourth vertex drops out due to the negative \(\epsilon w/\lambda\) term. Each of the three remaining linear forms has strictly positive coefficients for all four dual variables, uniformly near the chosen wall point. Thus dominated convergence gives an ordinary simple pole and the triangle coefficient
\[
 \lim_{\lambda\downarrow0}\lambda F_{\mathrm{raw}}
 =
 \int_{\mathbb R_+^4}\exp[-\max_{i=1,2,3}(d_i w+\sum_{j=2}^4 u_jP_j(T_i))]\,dw\,du_2\,du_3\,du_4.
\]
This is exactly coarea for the unit cap triangle with weights \(\sum_i d_i z_i,P_2,P_3,P_4\). Independently the shrinking source interval transverse to the cap has the factors \(z_4\) and \(\epsilon z_4+\lambda\sum_i d_i z_i\), up to replacing the \(z_i\) by \((1-z_4)\) times their cap coordinates. Taking the lower source residue and multiplying by \(\lambda\) gives the same \(1/\sum_i d_i z_i\) weight with unit interval normalization. Replacing \(\lambda\) by the physical bracket preserves the logarithmic coefficient.

The [exact replay](../script/check-common-triple-exterior-cut.py) verifies all source minors at a wall lift, a clipped interior lift, and an excluded lift, and compares two tetrahedron Laurent coefficients with two triangle contour sums. The result is for the ordered third residue after the two outer normals. Other normal orders and simultaneous exterior degenerations are not claimed.
