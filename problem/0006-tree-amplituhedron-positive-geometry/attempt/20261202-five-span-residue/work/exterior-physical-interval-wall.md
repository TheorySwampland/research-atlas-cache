# A physical wall with a one-dimensional positive lifting fiber

All three fiber dimensions from the [mixed-cut elimination](mixed-cut-elimination.md) actually occur on smooth boundary patches of the rank-four nine-point five-span branch. The missing interval case lies on the **physical bracket \(6789=0\)**, not on an inside quotient pair wall. There are strictly positive external data and an explicit source fixture, and the proof below works for every positive \(8\times9\) external matrix with that same source fixture. No residue normalization is claimed here.

## Positive target normal

Let \(I=12345,\ J=6789\), and take a rank-four source row frame \(C\) with \(CZ\) in a fixed target row frame. The one-dimensional external kernel has a representative \(\kappa\) with sign \((-1)^{j-1}\) at label \(j\). Complementary minors give, up to a fixed nonzero orientation factor, the target bracket \(\langle Y6789\rangle\) as
\[
 H(Y)=\det\begin{bmatrix}C_I\\ \kappa_I\end{bmatrix}
      =\sum_{j=1}^5|\kappa_j|\,[I\setminus j]_C .
\]
The last equality uses cofactor expansion in the fifth row. The determinant is lift-independent in this frame, since each change of lift adds a multiple of the last row to an existing row. In any oriented chart for nonnegative lifts it follows equivalently from the positive Cauchy–Binet expansion of the physical bracket that \(H\ge0\), and equality forces **all five** source four-minors on the inside block to be zero. Thus the contact condition is rank at most three on the entire five-column block, not proportionality after dividing by the exterior plane.

Take \(c_i=(1,i,i^2,0)^{\mathsf T}\) for \(1\le i\le5\) and \(c_{6+s}=e+s v\), \(0\le s\le3\), with \(e=(1,6,36,1)^{\mathsf T}\), \(v=(0,1,12,3)^{\mathsf T}\). Each minor with three inside labels and one exterior label is a positive three-point Vandermonde times the fourth exterior coordinate. For two inside labels \(i<j\) and two exterior labels \(6+s<6+t\), the minor is
\[
  (t-s)(j-i)\,[3(6-i)(6-j)-(12-i-j)]>0 .
\]
Indeed with \(a=6-i,\ b=6-j\), we have \(a>b\ge1\) and \(3ab>a+b\). All other source minors vanish from the two block ranks. In particular there are 100 strict minors. The reached target is smooth in the five-span incidence locus because its exterior rank is precisely two. For positive moment-curve external data the [exact check](../script/check-interval-wall.py) also obtains only the physical zeros \(1234,1245,2345,6789\). That zero set is independent of positive external data by the same positive complement rule.

## The real half-space and interval

Use a smooth exterior-rank-two section over the smooth target incidence chart as in the [rank and lift reduction](exterior-amplituhedron-fiber.md). On the source take the first three coordinates of \(C_I\) as the three-dimensional chart, with the projections of \(c_2,c_3,c_4\) a basis. Subtract a linear combination of these rows from the fourth row so its entries at labels \(234\) are zero, leaving two coordinates \(s_1,s_5\). All the ordered three-minors of the first three rows stay strictly positive near the fixture. Thus every one of the five inside four-minors is a nonnegative linear combination of \(-s_1\) and \(s_5\) (expand in the fourth row: label 1 is first and label 5 last). In particular \(A=[1234]\) and \(B=[2345]\) are positive multiples of \(-s_1\) and \(s_5\) respectively, and \(H=\alpha A+\beta B\) with smooth \(\alpha,\beta>0\). All other nonstructural minor inequalities are already strict on a sufficiently small neighborhood of the lift.

The derivative of \(A\) along a fiber translation \(e\kappa^{\mathsf T}\) is nonzero: the fourth entry of \(e\) is 1, and the four terms from the appended \(\kappa\) row in the \(1234\) determinant have the same sign, since all three-minors are positive and \(\kappa\) alternates. Therefore \(A=0\) can be solved smoothly in one fiber coordinate near the fixture. On this local section \(B=H/\beta\). It gives a positive-or-nonnegative lift of each nearby \(Y\) with \(H\ge0\), while the positive target normal excludes the entire other side. The target normal has nonzero differential: decrease the fourth entry of \(c_1\) holding the others fixed on the source rank locus. Each affected inside minor strictly increases to first order, and the cofactor sum has positive weights. Thus \(H=0\) is a genuine smooth boundary of the reached ridge.

On that boundary all lifts have \(A=B=0\) by the positive sum, and \(A=0\) is a single nonconstant affine equation in the two-dimensional lift fiber of the fixed target. The local construction leaves an open interval on that line by strictness of the other conditions. The full feasible fiber is compact and convex, so it is exactly a nontrivial closed interval. At the rational fixture, in the frame \((e,v)\), the opposing gradients of \(A\) and \(B\) are \((-330,-990)\) and \((660,1980)\). This realizes the size-two circuit geometrically, between the size-three point collapses (23/34) and size-one full-dimensional fiber (45).

**Next step:** isolate the pole in the reduced six-term pushforward along this \(6789\) facet. The two opposed lines coincide in the limit, so an isolated positive-lift normalization or an unchanged affine-root formula cannot justify the residue. The two endpoints of the actual interval provide an explicit geometry against which to test the signed rational residue.
