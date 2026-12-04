# Twelve mixed tests on the strict common-triple branch

For a strict exterior lift of the nine-point rank-four common-triple branch, the [exact lift criterion](exterior-amplituhedron-fiber.md) reduces its 51 mixed inequalities to 12. This uses the geometry of the exterior rank-three columns and leaves the pure exterior positivity conditions in place.

Rotate so the three common labels come first. The inside row is \((p_1,p_2,p_3)\) with \(p_i>0\). Let \(b_i\) be the remaining three entries of its inside columns, \(z_i=b_i/p_i\), and \(d_1=z_2-z_1,\ d_2=z_3-z_2\). Denote the six exterior columns of the lift by \(e_1,\ldots,e_6\) in their rotated order, with \([ijk]=\det(e_i,e_j,e_k)>0\) for all increasing triples. A two-inside/two-exterior minor is \(p_i p_j\det(z_j-z_i,e_l,e_m)\). Since \(z_3-z_1=d_1+d_2\), it is enough to test \(d_1,d_2\) separately.

## Three pair tests suffice for each difference

Let \(s=[156]/[256]>0\) and \(v=e_1-se_2\). The cone of \(d\) satisfying all \(\det(d,e_l,e_m)\ge0,\ l<m\), is exactly
\[
 \operatorname{pos}(e_1,e_6,v).
\]
It is cut out by the three pairs \((1,2),(1,6),(5,6)\). Indeed each generator saturates two of these inequalities and is strict on the third, and the three generators are independent since \(\det(v,e_1,e_6)=s[126]>0\). The vectors \(e_1,e_6\) satisfy all pair tests by positive triples. For \(v\) the tests with \(l\le2\) follow directly from the determinant expansion. For the other tests,
\[
 \frac{[1lm]}{[2lm]}\ge\frac{[156]}{[256]},\qquad 3\le l<m\le6 .
\]
First increase \(m\) to six: the cross-multiplied ratio difference is \([12l][l m 6]\) by the two-dimensional determinant identity modulo \(e_l\). Next increase \(l\) to five: the corresponding difference is \([126][l56]\), this time modulo \(e_6\). Differences with already equal indices are zero. Therefore \(\det(v,e_l,e_m)\ge0\) in every case. In particular no additional pair is needed, and none of the three defining pairs can be dropped for an unconstrained difference.

## Remaining tests and scope

A three-inside/one-exterior minor is \(p_1p_2p_3\det(d_1,d_2,e_j)\). Keep these six tests, together with the six pair tests just proved. Minors with exactly one inside are already covered by exterior positivity, and those with no inside vanish by the exterior rank. This gives the twelve mixed tests, all affine in the three corank-one lift variables for a fixed target: the update of each exterior column and both normalized differences is a scalar multiple of the same vector, so terms of degree at least two in a determinant vanish.

The [exact replay](../script/check-common-triple-mixed-test.py) verifies the generating cone in two positive exterior frames and checks a strictly reached mixed source in each frame, including all 126 source minors and rank four after projection. The criterion assumes a strictly positive exterior lift. It does not yet cover the exterior boundary or normalize the common-triple fiber form.
