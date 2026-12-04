# Four physical walls in three target normals

At strictly positive exterior heights on \(6789=0\), two lower lift roots and two upper lift roots can coincide. The reached target normal cone has a quadrilateral section, with four genuine first residues and only three independent normal coordinates. This corner uses the regular \(2345\) pivot, not the vanishing \(1234\) pivot.

## A reached fixture and its four faces

Fix the inside quotient \(x=(0,1/4,1/2,3/4,1)\), the interior masses 4, the same alternating kernel and the exterior positions \(P=1+28t,R=2-8t,S=1+t\). The height ratios are \(h_6=1,h_7=1/100,h_8=1/25,h_9=59/3200\). The active lower tests are \(T_2=2+120t\), \(n=4S-(59/32)R\); the active upper tests are \(T_1=-4/5-48t\), \(m=R-4P\). They all vanish at \(t_*=-1/60\), with slopes \(120,75/4,-48,-120\), respectively. Both passive tests \(T_3=2-420t\) and \(P-h_7s_6\) are positive there. For the true pivot-independent pair tests a further positive height factor is immaterial. Strict inside quotient and heights make these the exact lift inequalities.

Divide the tests by their slope magnitudes. Write \(a,b\) for the gaps from the \(T_2\) lower root to the \(T_1,m\) upper roots and \(c,d\) for the corresponding gaps from the \(n\) lower root. Then
\[
 d=b+c-a,\qquad \text{reached target}\ \Longleftrightarrow\ a,b,c,d\ge0
\]
in a neighborhood where the passive roots remain separated. The gap map has rank three: at fixed strict base, inside intercepts and the two exterior pair intercepts can be varied independently. In the exterior coordinates \((P,R,S)\), the three tests \((P-h_7s_6,m,n)\) are independent triangular coordinates after the fixed shear. Quotienting the one lift direction leaves exactly the three independent gaps, along with the passive data. Positivity of all nonconsecutive minors follows from the regular-chain tests. At the origin the lift is unique. Each individual face also has a unique lift in its relative interior, with the other gaps strict. The two opposite face pairs \((a,d)\) and \((b,c)\) meet only at the vertex.

The [exact replay](../script/check-interval-four-face-corner.py) audits all 126 source minors and rank four after projection at the vertex and on each open facet. The counts of positive minors are \(54,84,86,86,70\), in order vertex, \(a,b,c,d\). At the vertex the augmented \(1234\) pivot is zero, while \(2345\) is nonzero. The replay also computes the four corresponding actual augmented bracket normals, not just their zero sets: up to nonzero scalar, the complements of \(5678,1569,4567,1236\) give \(a,b,c,d\); the \(5689\) bracket gives the same \(a\) normal on this patch. In the replay's sorted-complement convention the units are \(531/5,-576,9,45/8\), and \(288/5\) for the alternate representative. This matches the [rank-two-inside](interval-rank-two-corner.md) and [regular-pinch](regular-interval-corner.md) charts.

## Switch cancellation and oriented residues

Take the maximum lower root as a target section. In the \(T_2\) chamber the three active simplex coordinates are \(a,b,c-a\); in the \(n\) chamber they are \(c,d,a-c\). The third lower root stays below both. The strict-base normalization gives unit projective simplex form in the surviving tests over the common base, with the same two passive factors in the two sections at the corner; choose one strict passive test as the projective gauge. The following coefficient is the normal-cone form with its tangential volume and orientation factored off. In common order \(da\wedge db\wedge dc\), the signed section sum is
\[
 \frac{1}{ab(c-a)}-\frac{1}{cd(c-a)}
 =\frac{b+c}{abcd}.
\]
Indeed \(cd-ab=(c-a)(b+c)\). The residue at the artificial switch \(c=a\) vanishes. This argument only uses the two actual target chambers; it does not require the four active divisors to be coordinate hyperplanes in one chart.

Use the convention that the normal logarithm is wedged first. The residues on \(a,b,c,d\), respectively, are
\[
 d\log b\wedge d\log c,\quad
 -d\log a\wedge d\log d,\quad
 d\log a\wedge d\log d,\quad
 -d\log b\wedge d\log c .
\]
For instance \(a=0\) gives \(d=b+c\), and at \(d=0\) one substitutes \(da=db+dc-dd\). Each physical wall has the unit positive-quadrant form in its surviving normal coordinates, with induced sign. Each adjacent two-face cut leaves a unit one-normal residue; the opposite pairs are not independent two-normal cuts. This verifies the normal-cone recursion at the non-simple corner. It makes no claim about a global covering of \(6789\) or of the full amplituhedron.
