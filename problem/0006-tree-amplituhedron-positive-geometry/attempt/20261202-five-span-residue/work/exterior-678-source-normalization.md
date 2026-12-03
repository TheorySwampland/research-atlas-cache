# Source normalization at the 678 corner

At the reached 678 pinch inside the 6789 wall, the ordered target residues on \((H,P)\) equal the degree-one pushforward of the corresponding fourfold residue of the [independently normalized source ridge form](five-span-source-form.md). This gives a local geometric normalization, including a full target quadrant, rather than a comparison of two contour evaluations.

## Source orthant and target quadrant

Write \(A=D_1,\ B=D_2,\ X=D_4\), and use \(Q\) for the oriented exterior \(78\) determinant in the fixed exterior frame. The source corner has coordinates \(A=B=X=Q=0\). In a neighborhood in the full source ridge, including \(H>0\), the local positive region is exactly
\[
 A,B,X,Q\ge0.
\]
The four-inside minors are positive combinations of \(A,B\), by eliminating the last coordinates at \(234\) as in the [interval geometry](exterior-physical-interval-wall.md). The three-inside/one-exterior minors are strict by continuity. Each two-inside/two-exterior minor factors as a strictly positive quotient pair minor times an exterior pair minor. Choose an exterior frame with strictly positive first coordinates \(h_6,h_7,h_8,h_9\), and write \(J_{ij}\) for the exterior pair minors in this frame. Then \(J_{68}=(h_8 J_{67}+h_6 J_{78})/h_7\); every pair involving 9 is already strict. Thus \(X,Q\) suffice for all the additional inequalities. The first two source normals vary independently in the residual fourth coordinates at 1 and 5; the last two vary independently in the exterior ratios at 6 and 8 with 7 fixed.

The positive augmented target normals split as
\[
 H=\alpha A+\beta B,\qquad P=\gamma X+\eta Q,\qquad
 \alpha,\beta,\gamma,\eta>0.
\]
For \(H\), use cofactor expansion and the positive combinations just described. For \(P=-\det[C_{45678};\kappa_{45678}]\), factor out the inside quotient determinant at 45. The exterior factor is
\[
 -\kappa_6 J_{78}+\kappa_7 J_{68}-\kappa_8 J_{67}.
\]
Substitution of the ratio identity and \(X=[45]_{\rm quot}J_{67}\) gives \(\gamma,\eta>0\). Adjust both factors by the same positive frame unit if needed. This computation does not require the inside span to have rank three. To see that the two target normals are independent, move the fourth coordinate at column 1, which varies \(H\) and fixes \(P\); the [exterior path](exterior-678-pinch.md) then varies \(P\) at \(H=0\).

In the fixed target row frame, solve \(A=X=0\) by the two affine fiber variables. At the fixture \(A_{t_2}=-990\) and the \(u=t_1\) derivative of \(X\) on \(A=0\) is \(-588\), so the determinant is nonzero. This section has \(B=H/\beta\) and \(Q=P/\eta\). It proves that the **whole local target quadrant** \(H,P\ge0\) is reached: necessity is physical-bracket positivity, and sufficiency is the constructed source lift. On \(H=P=0\) all four source normals vanish for any nonnegative lift. For \(H\) this follows globally in the fiber by the positive sum of inside minors. For \(P\), use the positive complement sum of source minors on columns \(45678\): in particular it kills \(4567\) and \(4578\). Since the inside pair quotient is invariant along exterior fiber translations and nonzero near the fixture, the latter forces \(Q=0\). The two affine equations \(A=X=0\) therefore give uniqueness even outside the local source neighborhood. The source corner projects with degree one onto the reached patch.

## Ordered residue

In the source chart write the normalized source form as its common oriented tangential factor times the local density with denominator \(ABXQ D_3D_8D_9\). On \(A=X=0\), the fiber term in the reduced target sum is
\[
 \frac{\beta\eta}{|\det \partial(A,X)/\partial(u,t_2)|\,H P\, D_3D_8D_9}
\]
in the stripped sign convention. Equivalently, changing from \((A,B,X,Q)\) to \((A,H,X,P)\) divides the normal volume by \(\beta\eta\) at the corner, which cancels the same factor from \(1/(BQ)\). Among selected contour roots, only \(X=0\) collides with \(Q\) here, so the \((1,4)\) fiber term is the entire \(HP\) iterated residue. The calculation holds along the open corner patch and transports the common tangential form by its degree-one lift.

For the relative sign, compare source order \(dA\wedge dB\wedge dX\wedge dQ\) and target-first order \(dH\wedge dP\wedge du\wedge dt_2\). At the corner the normal wedges obey
\[
 dA\wedge dB\wedge dX\wedge dQ
 =-\frac{\det\partial(A,X)/\partial(u,t_2)}{\beta\eta}
       dH\wedge dP\wedge du\wedge dt_2
\]
modulo corner-tangential differentials. The fiber determinant is \(-990\cdot588\), so these orders agree positively. This fixes their relative sign; any common orientation carried by the earlier outer residues stays attached to both forms.

The [exact replay](../script/check-interval-residue.py) derives the two-unit normalization from the affine slopes at the corner: \(\beta=165,\eta=252\), the Jacobian magnitude is \(990\cdot588\), and the passive product is \(14\cdot51\cdot20\). Their quotient is \(1/199920\) in the same reduced gauge as the contour. This verifies one local step of normalized boundary recursion; other reached wall types and the global recursion are still separate.
