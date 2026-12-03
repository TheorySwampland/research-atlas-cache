# Mixed inside–exterior pinch on the 6789 wall

A second local corner of the physical \(6789\) wall has an inside triple and an exterior pair simultaneously degenerate, rather than three exterior columns aligned. Its other target normal is the physical \(4589\) bracket. The whole target quadrant is reached locally and the degree-one source normalization gives \(+1/13920\) in the same reduced convention as the contour.

## Fixture and nonnegative lift

Keep all columns of the original interval fixture except \(c_1,c_6\), replacing those by
\[
 c_1(\delta)=\delta c_1+(1-\delta)(2c_2-c_3),\qquad
 c_6(\delta)=E+(1-\delta)V.
\]
At \(\delta=1\) this is the interval fixture; at \(\delta=0\), inside triple \(123\) and exterior pair \(67\) vanish. Along this path, keep \(u=0\) as the reference lift. In the rank-three inside span the triple \(123\) is nonnegative and the other inside triples are strictly positive: their determinants are affine in \(\delta\), with the stated signs at 0 and 1. The same affine check makes all inside pair quotient minors strictly positive. Exterior heights stay positive and the exterior projective ratios are weakly ordered for \(0\le\delta\le1\). Thus every rank-allowed source minor has the required sign.

Write \(X=D_4=[4567]\), \(T=D_9=[1239]\), \(A=D_1\), and \(B=D_2\). On the full source ridge, including off \(H=0\), these four normals describe the positive region locally. Use \(c_2,c_3,c_4,c_9\) as a frame with positive determinant; it is independent at this fixture. Write each of \(c_6,c_7,c_8\) in that basis. Their \(c_4\) coefficients are \(29/10,29/10,29/20\) and their \(c_9\) coefficients are positive, so near the fixture \([123j]\) for \(j=6,7,8\) is a positive combination of \(A,T\). No other three-inside/one-exterior conditions are active. Projecting along \(c_9\) shows the projected triple \(123\) is nonnegative when \(T\ge0\), and all the other projected inside triples are strict. Expanding in the fourth row after eliminating its entries at \(234\) then shows all four-inside minors are nonnegative when \(A,B\ge0\). The only exterior-pair degeneration is \(67\); strict inside pair quotient minors make \(X\) the complete condition for it. This proves the source orthant test without assuming every inside projected triple is strict.

## Positive target normals and residue

Let \(P\) be the positive augmented determinant on \(12367\), representing the physical \(4589\) bracket. Its five cofactor weights are all positive, since the kernel signs alternate on \(12367\) in that order. The two summands of type \([123j]\) are positive combinations of \(A,T\); the other three are strictly positive multiples of \(X\) by the inside pair quotient rule. Consequently
\[
 H=\alpha A+\beta B,\qquad P=\lambda A+\mu T+\nu X,
 \qquad \alpha,\beta,\lambda,\mu,\nu>0 .
\]
For \(H\) use the inside cofactor expansion. Independence of \(H,P\) follows by varying the fourth coordinate at column 5, which leaves \(P\) fixed and moves \(H\), and the exhibited \(H=0\) path on which \(P\) has first derivative \(1977\). Specifically \(P=3\delta(192\delta+659)\).

Solving \(A=X=0\) by the two affine fiber variables yields a local lift with \(B=H/\beta\) and \(T=P/\mu\). This fills the entire positive target quadrant. Conversely both inequalities are physical-bracket inequalities; when \(H=P=0\), their cofactor sums force both \(A\) and \(X\) to vanish on every nonnegative lift in the rank-two fiber. Thus the affine inverse gives degree one on the corner. The four source normals are independent by these coordinate changes.

In the contour on \(H=0\), the factors \(T,X\) have opposite slopes. Their gap divided by \(P\) tends to \(1/146160\); only \(X=0\), the selected \((1,4)\) term, gives a pole. At the corner \(T/P\) on this section is \(5/168\), \(B/H=1/45\), and the passive product \(Q\,D_3\,D_8\) is \(1\cdot8\cdot29\). The signed fiber determinant \(\partial(A,X)/\partial(u,t_2)\) is \(-270\cdot336\). The same wedge calculation as at the [exterior corner](exterior-678-source-normalization.md), now with source order \(A,B,X,T\), gives positive relative sign. The two target residues therefore transport the normalized fourfold source residue with reduced coefficient
\[
 \frac{45(168/5)}{270\cdot336\cdot232}=\frac{1}{13920}.
\]
The [exact replay](../script/check-interval-residue.py) checks the active minors, the source coefficients and the independent staircase limit. This adds the mixed degeneration to the locally normalized boundary types; it does not assert a complete list of them.
