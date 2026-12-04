# Six resolved facets at an inside rank drop and exterior triple pinch

At the simultaneous five-column inside rank-two locus and \(678\) exterior triple pinch, the interior-ray resolution of \(6789\) gives a four-dimensional normal cone with six real facets. Its projective section is a triangular bipyramid. Both lift chambers have unit form, and their sum has no switch pole.

## Exact resolved lift region

Use the vector divided-difference chart of the [rank-two cone](interval-rank-one-cone.md). On the interior ray \(e\), write \(v_1=\alpha e,\ v_3=\beta e,\ w=-re\), with the sign of \(r\) chosen to give the inside conditions \(0\le r\le\min(\alpha,\beta)\). This chart is defined on the closure of the ray resolution: when \(\alpha=\beta=0\), the pointed cone defined by the two exterior endpoints still forces \(w=0\) for a nonnegative lift. For nonzero \(\alpha\) or \(\beta\), rank at most three forces any allowable \(w\) onto the chosen ray line. The exterior endpoints remain independent. Middle exterior columns no longer need to be strictly between the endpoint rays, but each of their four heights against the chosen interior ray is positive near this fixture. That suffices to keep the consecutive inside inequalities equivalent to the full inside tests.

At the exterior triple pinch, the \(67\) and \(78\) consecutive pair tests have opposite nonzero lift slopes. Write their bounds as \(r\ge L,\ r\le U\); the adjacent \(89\) test remains strict. At fixed heights and ray these bounds vary independently by changing the two exterior successive ratios. All exterior pair tests follow from the consecutive ones because the heights remain positive. Thus the reached target in this resolved chart is exactly
\[
 \max(0,L)\le\min(\alpha,\beta,U).
\]
The six first walls are \(q_i=0\) and \(q_i-L=0\) for \(q=(\alpha,\beta,U)\). All are actual facets; for a point in the relative interior of any facet the lift is unique. The \(L\le0\) and \(L\ge0\) parts are positive orthants in the respective coordinates \((q,-L)\) and \((q-L,L)\), meeting in a common three-dimensional face.

For exact realization take the inside quotient rows \((1,3,2,1,0)\), \((0,1,2,3,1)\), and exterior heights all one, with source ray row
\[
 (0,d_1,d_2,d_3,0,0,-84L,-84L+36U,1)+r\kappa,
 \qquad
 \begin{pmatrix}d_1\\d_2\\d_3\end{pmatrix}
 =\tfrac14
 \begin{pmatrix}3&2&1\\2&4&2\\1&2&3\end{pmatrix}
 \begin{pmatrix}48\alpha\\0\\420\beta\end{pmatrix}.
\]
Here \(\kappa_i=(-1)^{i-1}\binom8{i-1}\). The six tests in source order are \(48(\alpha-r),120r,420(\beta-r),84(r-L),36(U-r),1+84L-36U+9r\) up to positive factors. At the origin the inside five have rank two; exterior \(6,7,8\) are proportional and \(6,9\) independent. The [replay](../script/check-interval-rank-two-six-face.py) verifies all 126 minors and projected rank at the origin, six separate face points, and an interior point. On the six open face fixtures the added physical bracket zeros are \(5678/5689\), \(1679/1789\), \(1569\), \(4589\), \(1289\), and \(1239/1349/1459\), respectively. Multiple labels for a face are proportional normals on the fixed wall patch, not extra independent cuts.

## Unit chamber form and signed first residues

The \(89\) test is a common positive projective gauge. Starting from the [strict-height unit form](interval-strict-base-volume.md), all five active tests can be slope-normalized. Their nonzero slope units and the remaining height and quotient coordinates are part of the common tangential normalization. At a fixed interior ray this remains valid up to the resolved cone chart: the actual two sections \(r=0\) and \(r=L\) have the four independent simplex coordinates displayed above. This is also an intrinsic target construction of the relative form, since projecting either chosen section is one-to-one.

For the ordered common volume \(dq_1\wedge dq_2\wedge dq_3\wedge dL\), the density up to the inherited overall sign is
\[
 \frac1L\left[\frac1{\prod_i(q_i-L)}-\frac1{\prod_i q_i}\right]
 =\frac{q_1q_2+q_1q_3+q_2q_3-L(q_1+q_2+q_3)+L^2}
 {\prod_iq_i(q_i-L)} .
\]
The \(L=0\) pole cancels. With the logarithm of the normal placed first, the residue at \(q_i=0\), \(i=1,2,3\), is \((-1)^i\) times the ordered two surviving \(d\log q_j\)'s wedged with \(d\log(-L)\). At \(q_i-L=0\) it is \((-1)^{i-1}\) times the ordered surviving \(d\log(q_j-L)\)'s wedged with \(d\log L\). These signs follow from moving the normal into the leading coordinate and using \(dL/L=d\log(-L)\) on the first side. Thus every first residue has unit magnitude on its actual simplicial facet.

This proves a relative recursion statement at an interior angular direction of a resolved non-simple corner. At \(\alpha=\beta=0\) the original target forgets the chosen inside ray. The calculation gives no independent residue prescription along that contracted locus or at either angular endpoint.
