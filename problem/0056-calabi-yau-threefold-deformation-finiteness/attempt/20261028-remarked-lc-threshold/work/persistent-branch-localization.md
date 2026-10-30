# Persistent branch localization across all smooth models

Date: 2026-10-31. Status: proved persistent localization for the shared-divisor branch; this gives incidence and lower-contact constraints, not an upper flop-degree bound.

Let (Y) be a smooth strict projective Calabi–Yau threefold with two nonproportional abelian surface pencils (f_i:Y	omathbb P^1), fibre classes (F_i), and put (L=F_1+F_2). The fully (L)-null primes are exactly the common vertical primes (E_1,dots,E_r). For an ample (A), these classes lie in the negative-definite orthogonal complement of (L) for the form (q_A(D,D')=ADD'), hence they are independent and (rleho(Y)-1).

Use the retained full-null contraction theorem to contract precisely these primes after (L)-null flops. The descended semiample class has numerical dimension two, zero intrinsic Chern pairing and no fully null prime, so its morphism is equidimensional. The retained equidimensional Chern-cover theorem and singular product-factor argument give a finite quasi-étale product cover with a fixed smooth product model
[
V_0=A^3quad	ext{or}quad S_{mathrm{K3}}	imes E.
]
Only the rational semiample statement is used; no numerical-semiampleness conjecture and no withdrawn universal prime-divisor Chern bound enter.

For any smooth marked model (phi:Xdashrightarrow Y), normalize (X) in the fixed finite extension (mathbb C(V_0)/mathbb C(Y)). Let (B_X) be its reduced divisorial branch locus and (W_X	o Xsetminus B_X) the finite étale locus. Resolve the normalization without changing (W_X). The pulled-back volume form has an effective canonical divisor supported on the boundary. A threefold canonical MMP therefore leaves (W_X) unchanged. Its minimal endpoint is connected to (V_0) by flops. Since an abelian threefold has no rational curves and a rational curve in (S	imes E) moves in the elliptic direction, (V_0) has no small projective birational contraction. Hence the endpoint is (V_0) and
[
W_Xhookrightarrow V_0
]
is an actual open immersion.

Ramification is valuation-theoretic and smooth minimal-model markings are isomorphisms in codimension one. Therefore
[
B_X=phi_*^{-1}B_Y
]
as reduced strict transforms. On the seed the support lies in the fixed finite union (igcup E_i).

**Persistent-flop theorem.** Every irreducible rational curve contracted by a small projective birational contraction of any such (X) meets (B_X).

Indeed, a curve disjoint from (B_X) lifts étale to complete rational curves in (W_X). This is impossible for (A^3). In (S	imes E), translating a lifted rational curve in the elliptic direction gives a surface worth of numerically equivalent curves; finite pushdown would make the exceptional locus of the small contraction two-dimensional.

In the abelian-cover case, every common vertical prime is actually ramified. For a flopping rational curve (C
otsubset B_X), normalize a connected component of the covering curve, of degree (d). It maps nontrivially to the abelian threefold and hence has genus at least one. Riemann–Hurwitz gives
[
B_XCge leftlceilrac{2d}{d-1}ightceilge3,
]
and at least four when (d=2).

These are lower contact bounds only. They do not control total contact, covering genus, or hyperplane degree. Current-model incidence also does not imply that every seed centre of every wall valuation lies in the original branch support. The companion Kummer note shows that even the complete labelled branch-contact vector and covering genus can stay fixed while a fixed-polarization wall degree diverges.
