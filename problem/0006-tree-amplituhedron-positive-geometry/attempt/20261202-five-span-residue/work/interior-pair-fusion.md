# Interior pair fusion on the five-span ridge

The collapse found for 23 and 34 at nine points is forced by nonnegativity, not by particular exterior data or by a sign choice of the pulling fan. On the smooth five-span ridge, an interior adjacent pair that is proportional modulo the exterior plane with strict inside anchors on both sides must already be proportional in **every** nonnegative lift. This gives an exact reduction to an adjacent fusion of the external data. At external corank one the fused external map is invertible: the entire nonnegative fiber is a singleton whenever the point is reached, and whether it is reached can be tested with that unique inverse.

## Forced source proportionality

Use \(I=\{1,\ldots,5\}\), \(J=\{6,\ldots,n\}\), \(S_0=\mathbb R^I\), \(S=qS_0\), where \(q\) is the positive external quotient. Take a reached point \(Y\) with \(\dim(Y\cap S)=2\). By the [exterior rank lemma](common-ridge.md), any nonnegative lift \(W=\operatorname{rowspan} C\) has exterior column plane \(E\subset\mathbb R^k\) of dimension \(d=k-2\). Indeed the exterior rank equals \(k-\dim(Y\cap S)\). The rows of \(W\) supported on \(I\) are precisely the combinations annihilating \(E\). Under \(q|_{S_0}\) this two-plane is determined by \(Y\cap S\). Consequently the two by two minors of the inside columns modulo \(E\) are the Plücker coordinates of this fixed plane, in a common positive orientation. Nonnegativity of these coordinates also follows by extending them with an exterior basis minor.

Let \(i,i+1\) be 23 or 34. Assume the quotient columns satisfy \(\bar c_{i+1}=t\bar c_i\), and that there are inside anchors \(j_-<i\) and \(j_+>i+1\) with strict oriented minors \(h_{j_-,i}\), \(h_{i,j_+}\). Assume also that the two proportional quotient columns are nonzero, with \(t>0\), as on the generic cyclic pair wall. Both conditions refer only to \(Y\). Put \(v=c_{i+1}-t c_i\in E\). For every ordered \(d-1\) tuple \(L\) of exterior columns, the sorted source minor with labels \(i,i+1,j,L\) is
\[
    -\det_{\mathbb R^k/E}(\bar c_i,\bar c_j)\,
     \det_E(v,c_L).
\]
Here orient the quotient and \(E\) compatibly with the positive orientation of \(C\); for \(j<i\), moving \(j\) past the two adjacent labels is an even permutation. The formula needs no strictness of the exterior tuple. The first factor has opposite nonzero signs for \(j=j_-,j_+\), while both sorted minors are nonnegative. Thus \(\det_E(v,c_L)=0\) for all \(L\). Since the exterior columns span \(E\), completing all but one of an exterior basis proves \(v=0\). For \(k=2\) this conclusion is immediate from \(E=0\). The same proof does not apply to a pair at the end of the inside block, where there is only one side of anchors. This is the sign distinction between the two collapsing walls and the [45 wall](projected-exterior-quotient-wall.md).

## Exact inverse at external corank one

Write \(H_t=\{w\in\mathbb R^n:w_{i+1}=t w_i\}\). All nonnegative lifts of the indicated \(Y\) lie in \(H_t\). Identifying \(H_t\) with \(\mathbb R^{n-1}\) by deleting coordinate \(i+1\), the restricted external map has columns
\[
    (Z_1,\ldots,Z_{i-1},Z_i+tZ_{i+1},Z_{i+2},\ldots,Z_n).
\]
All its maximal minors are positive: each containing the merged column is a sum of two positive ordered maximal minors with coefficients \(1,t\). Also the nonnegative source planes in \(H_t\) are exactly the images of the nonnegative planes on the shortened list. A source minor using both split labels is zero; using just one corresponds to the same reduced minor with multiplier \(1\) or \(t\), and all other minors are unchanged.

This gives a reachability equivalence on the given wall patch for **any** external corank: \(Y\) is reached by the original positive projection if and only if it is reached with the merged data, with the same \(t\) read from \(q^{-1}(Y\cap S)\cap S_0\), where the inverse here is that of \(q|_{S_0}\). The entire nonnegative fiber is identified with the merged fiber. If \(n=k+5\), the merged matrix is square with positive determinant. Every \(Y\) on this patch of the smooth incidence locus, reached or not, now has an exact test: pull it back by the square merged matrix and check the ordered \(k\)-minors. This is also an algebraic inverse on the wall chart, since \(t\) is a quotient of nonzero Plücker coordinates of the two-plane in \(S_0\). It proves degree one on the reached wall, without assuming a local triangle or that particular exterior pair minors are strict.

For \((k,n)=(4,9)\) this extends the *fiber and degree* part of the two [local residue calculations](projected-proportional-wall.md) to the full two-sided-anchor patches. It does not supply a logarithmic-residue proof at their degenerate intersections, nor for the one-sided walls (12, 45) or the branch contact (15). An independent normalization of the positive-dimensional fibers on those walls remains necessary.
