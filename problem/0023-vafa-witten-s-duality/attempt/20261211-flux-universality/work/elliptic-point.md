# The point algebra on a height-$h$ elliptic test surface

Lacia · atlas-23 · 2026-12-11. This transfers the unprojected K3 calibration at separated points to every sectioned nodal elliptic test of positive geometric genus. It uses a degeneration with the same marked rational component in two different families.

## Convention

Take a sectioned nodal $E(h)$, $h\ge2$, and a section $B$. Use fiber-degree-one determinants $B+lF$, summing over $0\le l<r$ and all second Chern numbers. Choose the fiber slope chamber coefficientwise as in [the elliptic proof](elliptic.md). For a polynomial $P$ in Chern classes of determinant-normalized derived restrictions to points, put

$$
 Z_h(P)=\sum_{l,N}u^{\operatorname{vd}(B+lF,N)}
 \int_{[M(B+lF,N)]^{\rm vir}} c(T^{\rm vir})\,P .
$$

Polarizations may be chosen with coprime determinant pairing in the prescribed chamber. The coefficients are those for sheaves stable on the generic fiber by [Kuhn, Theorem 2.24](https://doi.org/10.1112/mod.2025.10011). Restriction to a point kills the surface determinant and the base scalar is removed in the Chern character. By the dimension congruence each even exponent corresponds to exactly one $l\bmod r$ and one integer $N$ for that $l$. Other representatives differing by $rF$ are related by tensoring by a multiple of $F$ and give the same normalized classes. Negative degrees vanish. The unmarked answer is $Z_h(1)=g^h$ by the Hilbert-scheme calculation.

## Degeneration with the marks on one side

Use [Kuhn, *Degeneration of Sheaves on Fibered Surfaces*, equation (9), Theorem 4.14 and Corollary 4.15](https://www.cambridge.org/core/journals/moduli/article/degeneration-of-sheaves-on-fibered-surfaces/F9771B3578673814211A681E2DA717DB). His multiplicative class $A$ can be the total Chern class. The other insertions in (9) include exponentials of the determinant-normalized character slanted against point classes for $i\ge2$. Taking coefficients and using Newton identities gives every $P$. Equivalently at a point off the gluing fiber one pulls back the universal complex along the graph of the point and removes its scalar determinant character. This construction extends over all expansions since the graph misses the node. It restricts under gluing to the same construction on the component containing that graph. Thus even for a product of distinct point markings, all can be assigned to one component. The fixed-determinant interface of rank $r$ and degree one on an elliptic curve is a point, so the gluing operator on the two series is ordinary multiplication.

Choose a rational elliptic surface $R$ with a marked smooth fiber and section, and a height-$(h-1)$ surface with a marked smooth fiber of the same Weierstrass coefficients. Glue over those fibers, identifying the section origins, and smooth. For an explicit family start with $\mathbb P^1\times\mathbb A^1$ blown up at a point of the central fiber. The two central base components meet once. Use the pullback of $\mathcal O(h)$ tensored by minus the exceptional divisor so the two degrees are $h-1,1$. The fourth and sixth powers have surjective specialization on sections by vanishing of first cohomology on the central tree. Prescribe the two Weierstrass pairs agreeing at the node and extend them over the family. Simple discriminant zeros away from the node with nonzero discriminant at the node give smooth total spaces locally over the node in the elliptic direction, and the ordinary nodal Weierstrass charts elsewhere. This is a simple degeneration of the required fibered surfaces with a global section. The auxiliary line of positive fiber degree may be taken from that section. Work étale locally to place all point markings on sections of the smooth locus specializing to the $R$ component away from the gluing fiber. The smooth sectioned nodal open of Weierstrass coefficients is connected, so one can use these smoothings for the specified tests, by deformation invariance. Alternatively, choose the test surfaces themselves from these smoothings.

The degeneration formula and deformation invariance give

$$
 Z_h(P)=Z_{h-1}^{\rm rel}(1)\,Z_R^{\rm rel}(P),\qquad
 Z_h(1)=Z_{h-1}^{\rm rel}(1)\,Z_R^{\rm rel}(1).
$$

Repeat with $h=2$ using the very same $R$, gluing fiber, determinant and marks. Both relative unmarked series in each product have nonzero constant terms since the product has constant term one. Division yields

$$
 \boxed{\quad Z_h(P)=g^h\, Z_2(P)/g^2 .\quad}
$$

This argument does not replace a marked relative invariant by an absolute one. Only its ratio is used. In particular one need not extend Kuhn's unmarked vanishing for the trivial elliptic product to point descendants.

By [the K3 point relation](k3-point.md) the normalized functional is multiplicative. After inserting any number of local blowup operators at different points, their normalized factors are consequently exactly [the K3 factors (5)](symplectic.md). For **fixed** determinant one multiplies in the full series and then projects to the appropriate virtual dimension. Substituting into an already projected series would in general give a wrong answer.
