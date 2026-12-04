# A middle exterior cut reaches the source apex

There is a different first exterior degeneration of the rank-four nine-point common-triple ridge. Instead of sending \([123]_0\) to zero, send \(\epsilon=[234]_0\) to zero with every other exterior triple strict. Work at small fixed positive fusion components, in the rotated convention of the [source tetrahedron](common-triple-fiber-simplex.md). This cut leaves only the source apex, not a triangle. The new physical wall is rotated \(3489\), and its residue after the two outer residues is a single-vertex coefficient.

## The actual cut

The anchor rays are \(e_1,e_6,v=e_1-qe_2\), where \(q=[156]_0/[256]_0>0\). Write \(P_j(T)\) for the four moving consecutive exterior triples, numbered in increasing order, and \(\eta\) for the exterior part of the external alternating kernel. With our rotated labeling \(\eta_2>0,\ \eta_3<0,\ \eta_4>0\). The affine differential of \(P_2(T)=[234]_T=\epsilon+\mathcal L(T)\) is
\[
 \mathcal L(X)=-\eta_2\det(X,e_3,e_4)-\eta_3\det(e_2,X,e_4)
               -\eta_4\det(e_2,e_3,X).
\]
Putting \(X=e_1\) or \(e_6\) and sorting determinants gives strictly negative values in both cases. Also \(\mathcal L(e_2)=-\eta_2\epsilon\), so \(\mathcal L(v)=\mathcal L(e_1)+q\eta_2\epsilon<0\) for all sufficiently small \(|\epsilon|\).

The three defining pair tests and the two order tests still force the same tetrahedron \(y_i\ge0,\ y_1+(1+A)y_2+(1+B)y_3\le1\). Indeed their derivation uses strict \([126]_0,[156]_0,[256]_0\) and strict pair tests on \(D\). For these latter tests at \(\epsilon=0\), the \(v\)-tests are weak by continuity, and one of \(e_1,e_6\) gives strictness except for the pair \(16\), on which \(v\) gives strictness. In fact one may traverse the anchor zero by varying \(e_3\) transversely to the plane of \(e_2,e_4\); this keeps all three pivot triples and \(D\) fixed. After cutting by \(P_2\ge0\), every other exterior triple remains strict by smallness of \(D\); the three-pair lemma applied to the moving strict exterior proves sufficiency on the strict side. At equality take closure. There is no lift for \(\epsilon<0\), because any nonzero \(T\) in the tetrahedron is a nonnegative combination of the three anchor rays and \(-\mathcal L\) is strictly positive on them. At \(\epsilon=0\) the only lift is \(T=0\). For \(0<\epsilon\ll\min D_i\), the cut discards the old cap completely. In the exact positive coordinates \(\zeta_i\) of \(T\) along the three edge vectors of the original tetrahedron at zero, the fiber is
\[
 \zeta_i\ge0,\qquad \sum_i \bigl[-\mathcal L(T_i)\bigr]\zeta_i\le\epsilon ,
\]
where \(T_1,T_2,T_3\) are the three nonzero original vertices. Thus the whole three-dimensional fiber shrinks to the apex, with positive shrinking volume.

## Physical wall and ordered residue

In target bracket \(3489\) the complement consists of rotated inside columns \(1,2\) and exterior \(2,3,4\). Evaluate at \(T=0\) in the same target frame. Columns 1 and 2 are proportional, so exactly two of the five complementary four-minors can contribute. They are \(p_1\epsilon,p_2\epsilon\). Their positive external coefficients show that \(3489\) is exactly a positive smooth unit times \(\epsilon\), including off the ridge under the two endpoint openings, which do not change these five columns. On the ridge all other physical brackets except the two outer brackets stay strict on the wall: a complement with one inside and four exteriors contains a strict exterior triple, and a complement with all three inside and two exteriors has a nonzero minor from \(D\) and the two exteriors. For two inside and three exteriors with the exceptional triple \(234\), failure occurs only with the proportional inside pair \(1,2\); otherwise the strict tests on \(D\) make rank four. All-exterior complements give the outer ridge zeros. In the last class, exactly the two endpoint complements occur among physical brackets: the bracket uses all three inside labels in a union of two cyclic adjacent pairs. These observations apply at fixed strictly positive fusion components and other strict anchor triples.

Use the smooth raw normalization of the [first exterior cut](common-triple-exterior-cut.md). For \(\epsilon>0\) the ordered outer pair gives the raw eight-factor tetrahedron contour, with smooth anchor volume in the \(126\) pivot. Its maximum formula over the four **original** vertices remains exact after clipping: the positive point used in the coarea proof is in the clipped interior, and the four original simplex dual variables enforce the maximum even when an exterior weight is negative at an original vertex. In particular,
\[
 I(\epsilon)=\int_{\mathbb R_+^4}
 \exp\left[-\max_{i=0,1,2,3}\sum_j t_jP_j(T_i)\right]\,dt,\qquad T_0=0 .
\]
In \(\epsilon I(\epsilon)\) substitute \(t_2=u/\epsilon\). At \(T_0\) the exponent before the minus sign is \(u+\sum_{j\ne2}t_jP_j(0)\), providing a uniform integrable majorant for the exponential on a neighborhood of the fixed wall datum. For any \(u>0\) the other three vertex exponents tend to \(-\infty\), because \(\mathcal L(T_i)<0\) uniformly there. Hence
\[
 \lim_{\epsilon\downarrow0}\epsilon I(\epsilon)
   =\frac{1}{[123]_0[345]_0[456]_0}\bigg|_{\epsilon=0}.
\]
This coefficient also follows from the ordinary normalized form of the shrinking simplex in the \(\zeta_i\) chart: the three lower facets are the old apex facets, the new upper facet is \(\epsilon-\sum_i[-\mathcal L(T_i)]\zeta_i\), and rescaling each \(\zeta_i\) to the standard simplex cancels its positive coefficient between numerator and denominator. The fourth surviving exterior factor is precisely the new upper test, not an additional weight on that simplex. The raw tangential base is smooth after removing the original anchor factor \([234]_0\) as in the first-cut calculation. Thus the formula gives the absolute ordered residue with the same base convention, not only the divergence exponent.

There is a specific difference from the triangle cap: the outer affine factor \(L_4=x[234]_T-\mu L_5\) now contains the vanishing weight. The previous all-orders proof assumed that coefficient was strict at a cap point. The joint three-normal limit and cap-first orders therefore require a new scaling of the affine constraints; the ordered result above does not justify them. The [product-rescaling follow-up](common-triple-middle-orders.md) gives the joint limit and all six orders in this patch.

The [exact replay](../script/check-common-triple-middle-cut.py) tests all source minors inside and outside the shrinking simplex and the full physical bracket zero set at a rational apex.
