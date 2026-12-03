# Nine-point five-span source form

At \((k,n)=(4,9)\), the five-span double residue of the vertex-6 pulling fan reduces on a dense patch to six affine two-dimensional residues. There are **seven** denominator lines, not six. An independent source calculation identifies the seventh with the adjacent minor for the two interior exterior-block columns. In particular, this factor comes from a genuine boundary of the positive source ridge. The result does not identify the canonical form of the projected ridge.

## Reduced fiber

Write \(D_i\) for the sorted cyclic four-minors, \(\kappa\) for the fixed external null vector, and
\[
 (f,e,a,b,c,d)=(c_1,c_5,c_6,c_7,c_8,c_9),\qquad
 E=[b,c],\quad \Delta=[f,e,b,c].
\]
For a generic initial ridge lift, \(E_0=[b_0,c_0]\) spans the exterior plane and \(a_0=E_0u_0,\ d_0=E_0v_0\). On the ridge, a lift has exterior rank two precisely when its fiber translation is in that plane. Indeed, adding a direction outside the plane produces rank three whenever the exterior restriction of \(\kappa\) is independent of its two rows. This independence holds on the patch in use. Write \(\lambda=E_0t\) for the surviving fiber coordinates. With \(K=(\kappa_7,\kappa_8)\),
\[
 E=E_0(I+tK),\qquad Q=1+Kt,\qquad \Delta=\Delta_0 Q .
\]
The restricted \(D_i(t)\) are affine by the rank-one update formula.

Off the ridge, on \(D_5=D_7=0\), write \(a=Ae+Eu,\ d=Bf+Ev\) where \(\Delta\ne0\). Put \(\xi=\kappa_6-Ku,\ \zeta=\kappa_9-Kv\). Let \(P_1,P_5\) be the determinants for \((1,6,7,8,9)\), \((5,6,7,8,9)\) augmented with the \(\kappa\) row. Both are independent of the lift; they are fixed nonzero multiples of the target brackets \(2345\), \(1234\), respectively. Eliminating \(Eu,Ev\) from the columns gives
\[
 P_1=A\Delta(\zeta-B\kappa_1),\quad
 P_5=B\Delta(\xi-A\kappa_5),\quad
 D_6=-AB\Delta.
\]
Thus one source minor supplies both transverse poles:
\[
 D_6=-\frac{P_1P_5}{\Delta(\zeta-B\kappa_1)(\xi-A\kappa_5)} .
\]
On the ridge, the inverse of \(I+tK\) gives \((\xi,\zeta)=(\xi_0,\zeta_0)/Q\).

For \(J=\{5,7,i,j\}\), compute the fiber determinant in the basis \([f,e,E_0]\). In the first two coordinates the normal gradients of \(D_5,D_7\) are \((-\xi\Delta,0),(0,\zeta\Delta)\); they vanish along the last two coordinates. Let \(G_{ij}\) be the gradient of \((D_i,D_j)\) with respect to \(t\). Converting to the original fiber coordinates gives absolute Jacobian \(|\xi\zeta\Delta Q|\,|\det G_{ij}|\). Consequently in the orientation convention of the [nine-point calculation](nine-point-residue.md), the \(P_1P_5\)-scaled term at \(D_i(t_*)=D_j(t_*)=0\) is
\[
 -\frac{\operatorname{sgn}(\xi_0\zeta_0\Delta_0)}
 {Q(t_*)\,|\det G_{ij}|\,\prod_{\ell\in\{1,2,3,4,8,9\}\setminus\{i,j\}}D_\ell(t_*)}.
\]
The pairs are \((1,2),(1,4),(2,8),(3,4),(4,8),(8,9)\): their complements in the path \(8,9,1,2,3,4\) are unions of two disjoint consecutive pairs. This is the cyclic-polytope pulling rule for simplices whose complement contains 5 and 7.

Here is the dense-patch check excluding the other nine terms. On the ridge, \(D_6\) vanishes on the full four-dimensional fiber, because a fiber translation raises the exterior rank by at most one. At the earlier fixture, the affine roots of all 15 terms are regular, all other nonactive minors are nonzero, and for each of the nine terms missing 5 or 7 the numerator determinant for \(D_6\) has a nonzero linear transverse derivative. These are open nonvanishing conditions on the irreducible rank locus. They exclude a double residue: after the first normal specialization, either there is no first pole generically, or the first residue is regular on the second normal cut. Terms with both 5 and 7 instead use the exact product factorization above. The exact replay verifies all these tests and compares the six reduced values **term by term** with both orders of the full four-dimensional calculation.

## Independent source normalization

Use the source chart with pivot \([f,e,a,d]=I\) on the reached positive ridge. The retained columns with labels \(1,2,3,4,5,6,9\) form a generic point of the positive cell of \(\operatorname{Gr}(4,7)\). Write the two remaining columns as
\[
 b=(p,q,b_1,b_2)^t,\qquad c=(r,s,c_1,c_2)^t .
\]
The rank-two ridge is \(p=q=r=s=0\). On it, positivity of all bases is equivalent to positivity of the retained bases and
\[
 b_1,b_2,c_1,c_2>0,\qquad M=b_1c_2-b_2c_1>0 .
\]
To see this, any sorted minor with one or two inserted columns expands into retained minors with coefficients among \(b_i,c_i,M\); triples from the block are zero. Conversely, minors containing one inserted column and one endpoint isolate each coefficient; the minor with both inserted columns and \(f,e\) isolates \(M\).

The four extra positive coordinates can be taken to be
\[
 b_1,\quad c_1,\quad x=b_2/b_1,\quad y=c_2/c_1-b_2/b_1 .
\]
Their product \(d\log\) volume has coefficient \(1/(b_2c_1M)\) in the \(db_1\,db_2\,dc_1\,dc_2\) coordinates, up to orientation. To compare this normalization with the top-cell residue, use the normal equations in the same pivot chart:
\[
 D_5=p c_2-r b_2,\qquad D_7=q c_1-s b_1,\qquad D_6=p s-r q .
\]
Changing \(r,s\) to \(D_5,D_7\) gives absolute Jacobian factor \(1/(b_1b_2)\) in the volume. On their common cut, \(D_6=-Mpq/(b_1b_2)\). Taking both further normal residues in \(p,q\) therefore leaves exactly \(1/M\), up to orientation, not an arbitrary regular factor.

For the retained seven-column Grassmannian let \(E_4=[4,5,6,9]\), \(E_5=[1,5,6,9]=1\), \(E_6=[1,2,6,9]\). Its seven cyclic minors are \(D_1,D_2,D_3,E_4,E_5,E_6,D_9\) on the ridge, and
\[
 D_4=b_2E_4,\qquad D_8=c_1E_6,\qquad \Delta=M E_5 .
\]
Combining the normal calculation with the six surviving cyclic minors, the iterated source residue is precisely the product of the retained positive Grassmannian form and the four extra \(d\log\)'s. In the pivot coordinates its denominator is \(D_1D_2D_3D_4D_8D_9\Delta\). This identifies independently the seventh factor in the reduced fiber: in the original affine lift it is \(\Delta_0 Q\). It vanishes at the positive source boundary \(y=0\) where the two interior columns of the exterior block become parallel. Dropping it would change the source form itself.

**Remaining step.** The source normalization and the target coefficient now have the same seven denominator factors, and the orientation of the reduced target sum is fixed. A comparison with an independently normalized *target* ridge still requires control of the projected source boundaries and their oriented multiplicities. In particular, the six affine roots in the formula do not constitute a positive triangulation of the target ridge.
