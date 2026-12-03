# Exact angular residue of the rank-one normal cone

The [rank-one normal cone calculation](interval-rank-one-cone.md) gives the leading transverse form. Here the three exterior factors are retained. Their two negative roots contribute to the full angular facet residues even though they do not contribute after an additional rank-two facet residue.

## Contour in the two ray charts

In the \(x\) chart use \(e=-e_9+x e_6\), with \(w=-r e\). Normalize each of \(Q,D_4,D_8\) by its nonzero value at \(r=0\), so the three affine factors are \(1-q r,1+u r,1+v r\), respectively. At the fixed rank-two fixture direct exterior determinants give
\[
 (q,u,v)=(44+64x,\ 196+56x,\ 1+26x).
\]
In the reciprocal chart \(e=e_6-y e_9\), \(y=1/x\), they give instead \(64+44y,56+196y,26+y\). On the two compact real charts \(0\le x\le1\) and \(0\le y\le1\), both negative exterior roots are distinct and uniformly separated from zero, while the positive exterior root stays on its own side. The strict separation persists for nearby tangential data and sufficiently small \(\alpha,\beta\).

Use the fixed target row frame in the original seven-factor normalized relative form. Its common volume is constant along the affine fiber before the change to divided differences, which is affine in that fiber at fixed target. The two determinant cuts in the ray chart have combined Jacobian \(1/r\) as computed previously. The three exterior factors remain affine; their values at \(r=0\) and the local quotient units are independent of \(r\) and can be included in a common \(G(Y)\). Since translation along the ray leaves the heights \(\det(e,e_j)\) unchanged, the inside triple factors are likewise exactly \((\alpha-r)x\) and \((\beta-r)\) times fiber-independent units in the \(x\) chart. The adapted source residue density is therefore
\[
  \frac{G(Y)}{x}\,
  \frac{dr\,d\alpha\,d\beta\,dx}{r(\alpha-r)(\beta-r)(1-q r)(1+u r)(1+v r)}
\]
with the inherited tangential wedge and the same convention as the interior contour.

The left closure has roots \(0,-1/u,-1/v\). Its exact scalar after stripping \(G(Y)/x\) is
\[
 C=\frac{1}{\alpha\beta}
   -\frac{u^4}{(u+q)(u-v)(1+u\alpha)(1+u\beta)}
   -\frac{v^4}{(v+q)(v-u)(1+v\alpha)(1+v\beta)}.
\]
The last two terms are analytic in \(\alpha,\beta\) near zero in both angular charts. They can also be written as minus the divided difference of
\(t^4/[(t+q)(1+t\alpha)(1+t\beta)]\), which makes the cancellation at a same-side root coincidence explicit. In the reciprocal chart \(r,\alpha,\beta\) are all multiplied by \(x\) and \(q,u,v\) divided by \(x\). Thus \(C\) is divided by \(x^2\), exactly canceled by the radial volume factor; \(d\log y=-d\log x\) gives the angular order sign.

The [exact replay](../script/check-rank-one-angular.py) checks the slope functions and both contour closures. At the consecutive endpoints \(x=0\) and \(y=0\), the analytic exterior tails at \(\alpha=\beta=0\) are \(-21285419/675\) and \(-1729724/675\). If the three inside roots are first replaced by their confluent triple pole, the sums of the left residues are \(234256/675\) and \(1048576/675\), respectively. These latter numbers equal the opposite of the single right exterior residue of that confluent integrand; they are not finite limits of the full \(C\), which has its explicit \(1/(\alpha\beta)\) pole.

## Angular and mixed boundary residues

For positive \(\alpha,\beta\), the \(x=0\) residue is obtained by evaluating the stripped coefficient in the \(x\) chart at zero. On the open source lift interval \(D_9/[(\alpha-r)x]\) is a unit. Thus the residue here is exactly the pushforward of the normalized source angular residue on \(D_9=0\), with the same exterior contributions. In the reciprocal chart the \(y=0\) residue is the \(D_3=0\) source angular pushforward, with the opposite angular order. The physical normal representatives can be taken as \(5678\) and \(1789\): before removing nonzero local units they are proportional to \(\alpha x\) and \(\beta y\), respectively. These relations follow by expanding the physical bracket with its four inside columns against its one exterior column on \(H=0\); the inside cofactor is the corresponding four-column divided-difference gap and the exterior component is its ray height.

On \(\alpha=0,\beta>0\) or \(\beta=0,\alpha>0\), only the \(r=0\) residue contributes: the inside endpoint conditions collapse the interval to its degree-one lift. At intersections with an angular face the two analytic exterior terms have no \(\alpha\) or \(\beta\) pole even after the angular residue. The mixed residue orders therefore coincide up to the normal-order sign, including the reciprocal angular chart. This compares the angular forms to normalized **source** residues and their mixed corners. It does not supply an independent target-space normalization of the entire angular facet, which still has a positive-dimensional lifting fiber.
