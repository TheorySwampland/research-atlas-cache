# Exact gap test on the regular 6789 interval chart

On the regular rank-three inside, rank-two exterior patch of the physical \(6789\) wall, the six factors in the vertical integral are exactly the needed inequalities for the whole nonnegative lift, not just a selected denominator list. With strictly ordered inside quotient columns, two of the nine cross gaps cannot close while the chart stays regular. The seven remaining candidates have explicit physical-bracket equations.

## All-minor elimination on the line

Let \(U\) and \(E\) be the inside and exterior column spans of a rank-three inside reference lift, with \(U+E=\mathbb R^4\), and put \(W=U\cap E\). Assume the inside block modulo the restricted kernel row has rank three, the exterior block with the kernel row adjoined has rank three, and the four-inside minors \(A=[1234]\), \(B=[2345]\) have nonzero fiber gradients. In particular, the inside block with the kernel row adjoined has rank four.

Exterior-rank-two lifts differ by an exterior translation times \(\kappa\). On \(H=0\), the all-inside minors must vanish by the positive cofactor sum for \(H\), and the condition that the inside block remain of rank at most three cuts the translations to the affine line in direction \(W\). Indeed, a component of the translation outside \(U\) would add the independent kernel row in that fourth direction and raise the rank. Conversely a translation in \(W\) keeps both ranks at most their reference values. The following sign test is valid also if the inside rank drops further at a particular point of this line.

Choose an oriented quotient coordinate on \(U/W=\mathbb R^4/E\) in which the first coordinate of each inside column is positive and the five ratios \(x_1<\cdots<x_5\) are strictly increasing. This holds at the interval fixture and is unchanged along the line. In a compatible oriented basis of \(U\), divide by the positive first coordinates to write the inside columns as \((1,x_i,y_i)\). Exterior heights modulo \(U\) are strictly positive and lift-independent. In the exterior plane choose height and position coordinates with increasing ratios corresponding to nonnegative pair determinants. After the rank constraints, the only nonstructural maximal minors have either three inside and one exterior column, or two inside and two exterior columns. They factor respectively as
\[
 \text{inside triple}\cdot\text{exterior height},\qquad
 \text{inside quotient pair}\cdot\text{exterior pair}.
\]
All inside triples of \((1,x_i,y_i)\) are nonnegative if and only if the four successive secant slopes
\[
 (y_{i+1}-y_i)/(x_{i+1}-x_i),\qquad i=1,\ldots,4,
\]
are weakly increasing. Necessity is the three consecutive triples; sufficiency is that longer secants are positively weighted averages of successive secants. The exterior pair inequalities similarly reduce to the three consecutive pairs by ratio ordering. Thus the complete test consists of inside triples \(123,234,345\) and exterior pairs \(67,78,89\).

In the nonvanishing chart used by the reduced contour these six are, up to positive lift-independent units, \(D_9,s,D_3,D_4,Q,D_8\), respectively. For the opening factor \(s=\bar B/H\) on \(A=0\), expand the augmented inside determinant along the normal row after eliminating that row at \(234\). This gives the oriented \(234\) triple divided by the augmented inside \(1234\) pivot minor (three rows of \(U\) plus \(\kappa\)); the latter is constant on the line by row addition and nonzero by the \(A\)-gradient hypothesis. The sign of the unit is the existing positive interval convention. In particular, with the previous slope groups \(L=\{Q,D_3,D_9\}\), \(R=\{s,D_4,D_8\}\), reachability is equivalent to all nine gaps \(R_j-L_i\ge0\), not merely implied by a subset of the six contour tests. A zero gap in a reached configuration is an actual singleton lift, since it pins the same lower and upper bound.

## Candidate physical boundaries

The two inside–inside cross pairs have a special obstruction in this chart. If \(123\) and \(234\) both vanish, the four consecutive points \(1,2,3,4\) are collinear in the normalized inside affine plane, by strict ordering of the \(x_i\). Hence their inside column rank is at most two. The corresponding augmented \(1234\) minor in \(U\) is zero, so the \(A\) fiber gradient vanishes (it is the augmented minor times the translation's fourth component in a frame adapted to \(U\)). The \(345,234\) collision similarly kills the \(B\) gradient. Neither can occur on the stated chart. The [23 fusion corner](fusion-interval-overlap.md) is not a contradiction: it leaves the strict quotient ordering hypothesis.

For each remaining mixed cross pair, the union of its triple and exterior pair is the complement of a physical bracket:
\[
\begin{array}{c|c|c}
 \text{inside triple}&\text{exterior pair}&\text{physical label set}\\ \hline
 123&67&4589\\
 123&89&4567\\
 234&78&1569\\
 345&67&1289\\
 345&89&1267
\end{array}
\]
On \(H=0\) this augmented determinant is a positive combination of those two active tests: its cofactor signs all agree, and the five source minors factor by the all-minor test above. The coefficients of the triple are exterior heights times positive kernel magnitudes. The coefficients of the exterior pair are inside quotient pair minors times positive kernel magnitudes. These coefficients are constant along the line, and both coefficients are positive. Consequently the determinant is a positive unit times the gap for the associated opposite-slope factors. This identifies an actual target normal where that gap is active and has a nonzero differential. It does not imply that every bracket listed is everywhere a smooth boundary.

The two exterior pairs in the same category are \(78\) versus \(67\) or \(89\). The exterior ratio identity makes \(68\), respectively \(79\), redundant. The exterior \(3\times3\) augmented determinant on \(678\), respectively \(789\), is a positive combination of the two adjacent tests. Multiplying by a strict complementary inside quotient minor gives a physical representative, \(9123\) or \(1236\), respectively. As in the [678 normalization](exterior-678-source-normalization.md), the other physical representatives with the same exterior triple are proportional on the patch.

This covers the finite-root boundary candidates on the specified regular chart. It does not analyze limits where a slope or pivot vanishes, a quotient pair loses its strict order, an exterior height vanishes, or several gaps coalesce. Nor does the sign test alone transfer all normalized residues off \(H=0\); that still uses the source corner conditions for each relevant degeneration.
