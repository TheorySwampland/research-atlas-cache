# Target triangulation of the fixed-data angular quotient

The angular facet has an independent normalization after freezing its quotient and height data. In that affine family the actual target is a projection of a six-dimensional source orthant to a five-dimensional cone. Three target simplicial cones give its canonical form directly. This recovers the entire angular contour in the fixed-data volume, including the two exterior terms.

## The actual orthant on an angular face

Work first at the angular end where exterior column 9 lies in the inside three-plane. Freeze the oriented exterior plane \(E\), the ray \(e\) along its intersection with the inside span, and the oriented inside quotient columns. They have positive first coordinates and strictly increasing normalized ratios \(x_1,\ldots,x_5\). Freeze the positive exterior heights \(h_j=\det_E(e,c_j)\) for \(j=6,7,8\), and put \(h_9=0\). In the fixed target row frame, this data is constant along the remaining affine lift direction \(e\kappa^t\).

Each normalized inside ordinate in the \(e\) direction contributes to three successive differences of secant slopes. Their nonnegativity is equivalent to all three-inside/one-exterior tests: the other three exterior heights are positive, exterior 9 has height zero, and longer secants are weighted averages. The differences are three independent linear coordinates in the five inside ordinates, modulo the two affine functions of \(x\). The other exterior coordinate of the inside columns has already been fixed by the three-plane condition: its normalized values are affine in \(x\).

Each exterior column is \(h_j f+s_j e\) for a fixed \(f\) with \(\det_E(e,f)=1\). The three consecutive pair tests \(J_{67},J_{78},J_{89}\) are independent linear functions of the four \(s_j\), with one-dimensional kernel spanned by the heights. Indeed the first two tests compare consecutive ratios \(s_j/h_j\) for \(j=6,7,8\), and the last tests \(-s_9\). They imply all other exterior pair inequalities, including every \(i9\). The two-inside/two-exterior tests then follow from the strictly positive inside quotient pairs. Four-inside and three-exterior tests vanish by ranks. This accounts for every maximal-minor condition, with no approximation or truncation of the lift interval.

Freeze the remaining three affine kernel coordinates in the inside and exterior positions. They can be chosen invariant along the lift by subtracting suitable linear combinations of the six tests, since the direction of translation in the six tests is nonzero. The six independent tests are thus literal orthant coordinates. In the target the only identification on this affine family is translation by their six constant fiber slopes. The positive geometry of this fixed-data family is the image cone of that orthant, using its closure at rank drops. The same argument at the other angular end uses column 6 as the zero-height column and freezes heights of \(7,8,9\); now \(J_{67}\) is the signed endpoint-position test and \(J_{78},J_{89}\) compare ratios. We use relative forms (varying the six test coordinates and their quotient); no restriction or pullback of a full top-degree form to a lower-dimensional slice is intended.

## Target simplices and normalization

Normalize each test by the magnitude of its nonzero lift slope. Name the three tests with positive slopes \(\ell_i\), and those with negative slopes \(m_j\). Their lift descriptions are \(\ell_i+t\), \(m_j-t\). The linear target quotient \(V\) has dimension five, and the cone \(C\) is cut out by the nine linear forms
\[
 g_{ij}=\ell_i+m_j\ge0.
\]
Indeed the lift exists precisely when \(-\min_i\ell_i\le\min_j m_j\).

The following is a target triangulation, independent of the fiber contour. Given a class in \(C\), take its unique orthant representative with \(\min_i\ell_i=0\). Choosing the index \(i\) attaining this minimum labels one of three target simplicial cones. The inverse coordinates in this cone are
\[
 \ell_k-\ell_i\quad(k\ne i),\qquad m_j+\ell_i\quad(j=1,2,3),
\]
five independent nonnegative coordinates. The cones have disjoint interiors and common faces where two minima tie. The coordinate volume bases on \(V\) agree in absolute determinant, since changing the index \(i\) is an integral basis change of determinant \(\pm1\). Orient each cone by the common quotient volume, also used in the contour. The canonical density of this target cone is therefore
\[
 \sum_{i=1}^{3}
 \frac{1}{\displaystyle\prod_{k\ne i}(\ell_k-\ell_i)
                  \prod_{j=1}^{3}(m_j+\ell_i)} .
\]
For completeness, each summand is the product logarithmic form of its simplicial cone; the two residues along any common face cancel by induced orientation. Every exterior facet is \(g_{ij}=0\), where \(\ell_i\) is a minimizing coordinate and only cone \(i\) contributes at a generic point. Its residue has the unit simplicial normalization there. This is the canonical relative form of \(C\), equivalently the homogeneous cone form over a compact affine section of its projectivization.

The \(i\)-th summand also equals the normalized fiber residue at \(t=-\ell_i\). At the angular end, choosing the positive slope group appropriate to the \(r\)-orientation gives the three roots \(0,-1/u,-1/v\) of the [exact contour](interval-rank-one-angular.md). The target construction thus recovers that entire coefficient rather than only its \(1/(\alpha\beta)\) piece. Returning from slope-normalized tests to the original relative volume supplies the common determinant factor from the affine coordinate change. This closes the independent target normalization for the **fixed-data quotient**. It does not yet identify a globally normalized wedge in the remaining tangential data, or assert a global angular-facet recursion across different exterior or quotient charts.

## Interior comparison

The same fixed-data triangulation also applies to the regular interior ray of the \(6789\) wall. In that case freeze four positive heights instead of one zero height. The three exterior consecutive differences are again independent linear coordinates modulo the common shear: the four positions are \(s_j\), and the conditions are the three consecutive inequalities for \(s_j/h_j\). The inside convexity tests are unchanged. This gives the same orthant quotient and slope-normalized target triangulation for the interior ray, with no limiting argument at its angular ends. It still leaves the absolute normalization of the tangential wedge unresolved.
