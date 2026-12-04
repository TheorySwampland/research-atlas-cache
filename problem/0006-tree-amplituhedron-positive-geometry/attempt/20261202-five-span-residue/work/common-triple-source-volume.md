# Unit source volume at the common-triple fusion

The exterior rank-three source chart has three exterior normal logarithms and a normalized tangential form. In the strict fusion neighborhood the latter separates, to leading order, into the two smaller Grassmannian forms, the three target fusion logarithms, and the exact relative tetrahedron form. Separately, the three exterior normal directions project to the physical two-normal quadrant with unit relative normalization.

## Exterior normal chart

Rotate so the three shared labels are first and write exterior labels locally as \(1,\ldots,6\). Use the source pivot consisting of inside column 1 and the first three exterior columns. At exterior rank three the top exterior row vanishes; off it write its last three entries \(r_4,r_5,r_6\). The consecutive four-minors of the exterior frame, denoted \(a_1,a_2,a_3\) in order \(1234,2345,3456\), are triangular linear coordinates in \((r_4,r_5,r_6)\). The absolute determinant is \([123][234][345]=[234][345]\) in the pivot, by expansion in the top row.

These three tests suffice for every exterior four-minor. Indeed take a Gale frame of the positive rank-three exterior matrix and multiply its columns by alternating signs. Its ordered triples are positive by complementary minors. The oriented exterior four-minors for the added row become, up to the same positive scalar, the pair tests of one vector against the complementary pair in this twisted rank-three frame. This follows by taking the Hodge dual of the wedge of the three exterior rows with the added row; the alternating column twist cancels the complement signs. By the [three-pair lemma](common-triple-mixed-test.md), the three defining complementary pairs are \(12,16,56\), exactly the three consecutive exterior four-minors. Thus where the mixed tests are strict, the actual source normal cone is the positive orthant.

The remaining exterior kernel direction is induced by adding the alternating kernel row to the top exterior row, modulo the pivot rows. Its three normal components alternate in sign: in each consecutive four-minor all four cofactor terms have the same sign, which alternates with the beginning label. Orient that line as \((+,-,+)\). Thus, up to positive scalar units, the quotient coordinates are
\[
 P=a_1+\mu a_2,\quad Q=a_3+\nu a_2,\qquad \mu,\nu>0 .
\]
They give the two physical normal directions: expanding a target bracket for the common triple and either exterior endpoint retains only complementary exterior four-minors avoiding that endpoint, with positive coefficients. The \(a_1\) and \(a_3\) axes open opposite brackets and leave the other zero, so the physical brackets are positive multiples of \(P,Q\) to first order. With \(a_2\) as fiber variable the interval is \(0\le a_2\le\min(P/\mu,Q/\nu)\). The source unit three-log form has the lower contour coefficient \(d\log P\wedge d\log Q\), found by the residue at \(a_2=0\); there is no external-data multiplier. This calculation concerns the normal factor before the tangential pushforward.

## Tangential wedge and its fusion normalization

On the rank-three source use the pivot above and \(p_1=1\). The cyclic minors that do not vanish identically are the four [mixed simplex factors](common-triple-fiber-simplex.md) and the two one-inside minors \(p_3[123]=p_3\), \([456]\). In \((d_1,d_2)\) the powers of the inside masses carried by the four mixed factors are \(p_2^4p_3^3\). The transformation from the six bottom inside entries to the two differences has Jacobian \(p_2^3p_3^3\). Thus after stripping the three exterior normal logarithms, the source wedge contains \(dp_2/p_2\wedge dp_3/p_3\), and its remaining scalar denominator is \([234][345][456]\) times the four mixed determinants with their mass factors removed.

Now use the fixed anchor with exterior columns \(E_j\) and lift \(T\), so the exterior is \(E_j-\eta_jT\) before repivoting. If the anchor's first three exterior columns are the identity, the moving exterior pivot is \(F=I-T(\eta_1,\eta_2,\eta_3)\); write \(s=\det F>0\). The repivot maps \(T\) to \(T/s\), and \(D\) and each of the three free exterior columns through \(F^{-1}\), so its tangential Jacobian is \(s^{-8}\). The factors \(A,B\) in \(d_1=AT,d_2=B(D-T)\) contribute \((AB)^3\) and cancel in the mixed determinants. The seven remaining determinants each scale by \(s^{-1}\) when repivoting. The net adjustment in anchor coordinates is therefore \(1/s\) times the unrepivoted determinant denominator.

In the anchor cone basis \((e_1,e_6,v)\) of determinant \(V>0\), let \(D_i\) be the positive target components and let \(y_i\) be the tetrahedron coordinates of the prior calculation. Exactly, the four mixed determinants after removing mass and \(A,B\) units have product
\[
 [156][126]\, V^2(D_1D_2D_3)^2\,
 y_1y_2y_3[1-y_1-(1+a)y_2-(1+b)y_3] .
\]
Indeed the pair determinants contribute \([156]D_1\), \([126]D_2\), and the triple determinants contribute \(VD_1D_3\), \(VD_2D_3\). The joint Jacobian of \((D,T)\) against \((D_1,D_2,D_3,y_1,y_2,y_3)\) has magnitude \(V^2D_1D_2D_3\). Hence the tangential wedge is the product
\[
 \omega_{1,3}\wedge\omega_{3,6}^{\rm anchor}
 \wedge\bigwedge_{i=1}^{3}d\log D_i\wedge\omega_{\rm tetra}
\]
times a smooth unit \( [234]_0[345]_0[456]_0/(s[234]_T[345]_T[456]_T)\), in the common orientation. Here the exterior brackets in this unit are measured **before repivoting**, and \(\omega_{\rm tetra}\) is the exact relative tetrahedron form. The unit equals one at the anchor \(T=0\) and is \(1+O(\|D\|)\) uniformly over the full shrinking lift. This yields the unit leading source normalization and identifies its exact remaining coefficient. It does not identify the physical tangential contour or determine the full common-triple ridge form.

The [replay](../script/check-common-triple-source-volume.py) checks the exterior normal quotient, the cyclic mass factors, and the mixed determinant product in an exact strictly reached frame.
