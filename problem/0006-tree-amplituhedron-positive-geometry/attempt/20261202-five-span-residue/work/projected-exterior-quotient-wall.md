# A projected wall whose positive lifting fiber does not collapse

For nine points at rank four, the five-span ridge has a smooth boundary where the two inside columns 4 and 5 become proportional **modulo the exterior plane**. Unlike the [two collapsing-triangle walls](projected-proportional-wall.md), a generic positive lifting fiber is still two-dimensional on this patch. The apparent failure of the affine-root chart can be removed by dividing one line equation before taking the residue. All six normalized summands are nonzero at an exact fixture. This computes a residue candidate but does not independently normalize the target wall.

Use the notation of the [reduced fiber](five-span-source-form.md). Let \(E_0=[u_0,v_0]\) be a smooth exterior basis from a section of the smooth Schubert ridge. Each rank-two lift is obtained by translation of its columns by \(\lambda \kappa^t\), with \(\lambda\in\operatorname{span}(E_0)\). Thus all columns are fixed modulo the exterior plane. Write \(L_{ij}(t)\) for the determinant of the coefficient columns of \(c_i(t),c_j(t)\) in \(E_0\) if \(i,j\in\{6,7,8,9\}\). This is an affine function. The factorization is exact:
\[
 D_4(t)=H(Y)L_{67}(t),\qquad H(Y)=[c_4,c_5,u_0,v_0].
\]
Here \(H\) is independent of the lift, with the target local section fixing its scale. Every minor \([4,5,i,j]\) for exterior \(i<j\) equals \(H L_{ij}\). The quotient bracket \(H_{12}=[c_1,c_2,u_0,v_0]\) similarly factors every \([1,2,i,j]\), and choose \(H_{12}>0\) on the chart. Any nonnegative lift of a smooth five-span point has exterior rank two, by the [rank lemma](common-ridge.md), and therefore has some \(L_{ij}\ne0\). Nonnegativity of the two four-minors with that same exterior pair forces \(H\ge0\).

For sufficiency on a neighborhood of one boundary point, use the moment-curve source of the previous fixture and set
\[
 c_5=c_4+(2c_6-c_7)/100 .
\]
Direct exact checks give every source four-minor strictly positive except the rank-locus zeros (three or more exterior columns) and the six \([4,5,i,j]\). At this point \(H=0\) and each exterior pair is strict. In a neighborhood each initially strict minor stays positive when the lift and \(t\) stay in a small neighborhood of this choice. The only inequalities not already strict are rank-locus identities and \(H L_{ij}(t)\ge0\). A section through this point exists by the same complement argument as for the triangle walls, since the alternating exterior kernel does not lie in the nonnegative rank-two exterior row space. Hence the positive image is exactly \(H\ge0\) locally, and at \(H=0\) the positive fiber contains an open two-dimensional set. The differential of \(H\) is nonzero: vary \(c_5\) in a direction outside \(\operatorname{span}(c_4,u_0,v_0)\) on the source ridge and use the factorization (the derivative of the section gauge is multiplied by the vanishing bracket). This is a genuine local boundary of the five-span region.

## Residue without a degenerate line

Replace the fourth affine line in the six-term formula by \(L_{67}\), leaving the other five lines and \(Q\) unchanged. For a pair not using 4, \(H\) factors directly out of the remaining denominator \(D_4\). For an active pair using 4, the interior-side root is unchanged because \(D_4=0\) and \(L_{67}=0\) coincide for \(H>0\); the absolute gradient determinant factors by \(H\). Therefore **every term** of the reduced formula is \(H^{-1}\) times the corresponding term in the modified arrangement on that side. Across \(H=0\) the rational terms use the signs continued from \(H>0\). This isolates the logarithmic pole without requiring a singular change of fiber coordinates or expanding six separately degenerate terms.

The [exact replay](../script/check-residue.py) verifies at the displayed wall fixture that all six modified root determinants are nonzero, that \(Q\) and every remaining line at each root are nonzero, and that the modified sum with common sign stripped is
\[
 \frac{181240278481043742542659237699}
 {38539556748084233744652891248520111626803200}.
\]
This is the coefficient in the reduced trivialization (the same common target volume used in the six-term formula), not a numerical assertion of unit target residue. It establishes a genuine simple pole whose residue is a nontrivial fiber sum even at a smooth wall. The source-side normal residue is along \([4,5,6,9]=0\) in the retained \(\operatorname{Gr}(4,7)\) chart; because the fiber does not collapse, comparing its pushforward with a separately normalized target form still requires an argument. In particular the degree-one inverse proof for the previous two walls cannot be reused.
