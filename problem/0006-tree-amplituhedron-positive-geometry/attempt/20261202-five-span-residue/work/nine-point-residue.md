# Exact nine-point residue comparison

At one rational transverse fixture of the \((k,n)=(4,9)\) tile sum, the two outer iterated residues match for every cyclic pulling fan. The down-to-ridge residue through the middle divisor is zero. Its ordinary first residue is **not** zero, even on this slice.

Take \(Z_i=(1,i,\ldots,i^7)\), so \(\kappa_i=(-1)^{i-1}\binom{8}{i-1}\) spans the external kernel. For \(v(t)=(1,t,t^2,t^3)^t\), let the first five source columns be \(v(i)\), and let column \(i\ge6\) be \(v(6)+(i-5)v'(6)\). Perturb only column 9 by \(-x c_1+y c_5\). At the origin, either axis, and the interior (nonzero parameters \(10^{-9}\)), exact source positivity holds. The axes \(x=0\) and \(y=0\) correspond to 1234 and 2345.

The fiber is \(C(x,y)+\lambda\kappa^t\). Let \(H\) have one row per cyclic consecutive four-minor, with four affine gradient coefficients followed by the constant. For each pulling vertex of the cyclic \(4\)-polytope, use the 15 simplices obtained by joining it to facets not containing it. For a simplex with complement \(J\), let \(A_J\) be the determinant of its four gradient rows, and \(B_{Ji}\) the augmented determinant with rows \(J\) followed by \(i\notin J\). At the fiber root \(D_i=B_{Ji}/A_J\), so the oriented summand is \(\operatorname{sgn}(A_J)A_J^4/\prod_i B_{Ji}\), with signs continued from the positive wedge. This uses the corank-one fiber residue recipe of [Mohammadi–Monin–Parisi, Theorem 4.8, Proposition 5.5 and Theorem 6.3](https://arxiv.org/html/2010.07254), suppressing a common smooth target volume factor.

The [exact replay](../script/check-residue.py) uses sparse integer bivariate determinants. In each order the first poles are at most simple; the second pole of every first-residue term is also at most simple. Six terms contribute in each of the 18 fan/order cases. In one chart orientation the coefficient of \(1/(xy)\) in both orders is
\[
 \frac{173746581464422620741350736392261}{195179354814413930616707103316004595329654784000000000000}.
\]
The differential-form residues differ by the sign of the ordered normal differentials.

For 1245, the bracket is \(\alpha x+\beta y\), with \(\alpha=6772211712000000\) and \(\beta=270888468480000\). Use \(x=\beta(u-w),\ y=\alpha w\). Exactly one term per fan has a simple pole in \(u\), whose coefficient extends to \(w=0\) and is nonzero there. Thus the first residue survives on the complex middle divisor, while its further residue along the five-span ridge is zero. The middle divisor can support a pole of the global form without supplying a real facet in the neighborhood of the positive wedge.

This is a calculation at the stated fixture, not a test at all points. It does not identify an independently normalized canonical form on the reached ridge.
