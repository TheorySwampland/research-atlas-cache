# A reached pinch on the 6789 wall

The positive contour on the 6789 wall has a simple pole at a further **reached** boundary, where exterior labels 6, 7, and 8 align in the positive lift. The corresponding transverse coordinate is the signed augmented bracket for the physical labels 9123. The other two physical brackets vanishing there are proportional to it on this patch. The scalar coefficient in the fixed reduced chart is \(1/199920\) against that signed normal at the exact fixture. This computes the pole of the reduced target sum; a comparison with an independently normalized lower-dimensional target form remains open.

## Positive staircase expansion

Let the roots of the positive-slope factors be \(L_1,\ldots,L_p\), and those of the negative-slope factors be \(R_1,\ldots,R_q\). Use any fixed order within each group, and choose the vertical contour strictly between the groups. Let \(M=|A_2|\prod_j |b_j|\) for the slopes \(b_j\). The scalar contour is
\[
 M^{-1}\sum_{\gamma:(1,1)\nearrow(p,q)}
       \ \prod_{(i,j)\in\gamma}\frac{1}{R_j-L_i}.
\]
The paths increment one index at a time. Indeed, after scaling out the slopes, the Laplace parameters on the two sides of the Fourier integral have equal total \(T\). Normalize each list by \(T\). Interleave the \(p-1\) and \(q-1\) partial sums of the two normalized lists to partition the product of simplices into staircase simplices. On each piece the consecutive gaps between the ordered partial sums are barycentric coordinates with unit Jacobian in the natural simplex measures. Multiplying the gaps by \(T\) removes the radial factor \(T^{p+q-2}\) and gives independent Laplace parameters for the visited cells. The exponent at cell \((i,j)\) is its parameter times \(R_j-L_i\), giving the displayed product.

The fixture has \(p=q=3\), hence six positive terms. Same-slope collisions with nonzero cross gaps are removable. If \(k\ge2\) roots from both groups cluster at \(u_*+\delta r_j+o(\delta)\) with strict scaled separation, the leading coefficient at order \(\delta^{1-k}\) is the staircase sum for the scaled cluster, with its limiting slopes and \(|A_2|\), times the passive factors' reciprocals at \(u_*\). This follows by shifting the contour to an interior scaled point and rescaling its imaginary coordinate, with integrable decay \((1+|x|)^{-k}\).

## Real collision and transverse normal

On the 6789 wall, restrict to the rank-three inside and rank-two exterior chart. The lift line moves along the intersection of the inside span and exterior plane. Exterior heights modulo the inside span, and inside pair minors modulo the exterior plane, are thus fixed along that line. At the fixture both sets are strictly positive. A three-inside minor times one exterior column is the corresponding inside triple determinant times the exterior height. A two-inside/two-exterior minor is the quotient inside pair determinant times the exterior pair determinant. These factorization rules apply to every nonstructural source inequality. With positive exterior heights, consecutive exterior pair inequalities suffice: they say the affine exterior ratios are weakly increasing.

Write the exterior frame as \((E,V)\) as in the interval fixture. Keep all inside columns and exterior 8, 9 fixed, but take
\[
 c_6=E+(2-2\delta)V,\qquad c_7=E+(2-\delta)V,\qquad
 c_8=E+2V,\qquad c_9=E+3V .
\]
This runs from the old fixture at \(\delta=1\) to the triple alignment at \(\delta=0\). All inside triples and quotient pairs are strict at \(u=0\), all exterior heights are unchanged, and \(89\) stays strict. At the new endpoint, all residual source inequalities are strict except the exterior pair inequalities for \(67,68,78\). The inequality for \(68\) follows from \(67,78\) by the ratio ordering just proved.

In the fixed frame, the active factors along the lift line are
\[
 Q=\delta+(84-8\delta)u,\qquad D_4=3\delta+(-588+336\delta)u .
\]
Here \(Q\) is the \(78\) pair determinant and \(D_4=[4567]\) is the \(67\) determinant times its invariant quotient factor. The root gap is \((5/294)\delta+O(\delta^2)\). For neighboring targets the root gap is a positive unit times the lift-independent exterior augmented determinant (take the orientation positive on this path). Indeed in coordinates \((\text{height},\text{position})\) on the exterior plane, the lift adds a multiple of \(\kappa_j\) to each position, keeping heights fixed. The two successive differences of position divided by height have opposing nonzero slopes; cross-multiplication expresses their root gap as a unit times the determinant of the three rows of heights, positions, and \(\kappa\), at columns 678. Other source constraints are strict locally, including the nonconsecutive exterior inequalities involving 9. Consequently this gap is a complete local reachability test on the wall, with equality realized by a single lift.

For an inside pair, augment its two columns together with 678 by the \(\kappa\) row. Factoring by the exterior plane shows that the corresponding physical bracket is the same exterior augmented determinant times the inside pair quotient determinant. For the inside pairs \(45,25,23\) the physical labels are respectively \(9123,9134,9145\). All three quotient cofactors are nonzero here. Thus the three physical zeros represent a single smooth normal on the 6789 wall, not three independent normals. In the original target row frame the positive signed normal
\[
 P=-\det\begin{bmatrix} C_{45678}\\ \kappa_{45678}\end{bmatrix}
\]
equals \(360\delta\) on the path, so its differential is nonzero. This normalization is the augmented representative, not the target bracket after changing frames or external normalization.

The four passive factors \(s,\bar D_3,\bar D_8,\bar D_9\) at the collision are \(1/165,14,51,20\), and \(|A_2|=990\). The isolated-pinch rule now gives the stripped scalar limit \(P\cdot\text{contour}=1/199920\). The [exact replay](../script/check-interval-residue.py) separately takes this limit in the six-product staircase sum. The physical test removes one ambiguity from the contour: at least this cross-gap pole is an actual reached-wall pole with an identified target normal, not an artifact of a degenerating lifting chart.
