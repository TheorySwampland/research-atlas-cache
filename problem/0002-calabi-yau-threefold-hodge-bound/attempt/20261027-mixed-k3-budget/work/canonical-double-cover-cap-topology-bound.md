# Uniform topology for canonical double-cover node caps

Date: 2026-10-28, Asia/Shanghai. Status: a new source-relative uniform bound for an explicit cap class, allowing every ramification type of a rational canonical K3 double cover. The arbitrary-link and semistable-smoothing inputs retain their pending independent mathematical review. No numerical examples or experimental enumeration are used.

## Main statement and scope

Let two smooth projective K3 boundaries be transported to one surface \(S\) by the actual boundary markings and link identifications. For each sign, take a smooth canonical double cover
\[
\pi_\pm:S\longrightarrow Y_\pm,
\qquad Y_\pm\text{ smooth projective rational},
\]
with smooth branch divisor in \(|-2K_{Y_\pm}|\), and reduced ramification divisor \(R_\pm\) on \(S\). Choose a \((-1)\)-curve on each \(Y_\pm\) meeting its branch transversely in two distinct points. Contract that curve, put the resulting nodal double cover in the anticanonical linear system of the corresponding split \(\mathbb P^1\)-bundle, and resolve its unique node by blowing up the ambient point. Denote the resulting smooth rational caps by \(V_\pm^0\).

The essential two-end hypothesis is
\[
[R_-]=[R_+]\quad\text{in }\operatorname{NS}(S).
\tag{NC1}
\]
It does not require the two actual ramification divisors, involutions, rational quotients, or cap restriction images to be equal.

Allow arbitrary ordinary blowups along smooth connected curves in the current cap boundaries, and arbitrary smooth projective two-boundary K3 links in the precise source class. Assume actual inverse-normal matching at every double surface. If this path admits the source semistable smoothing with smooth total space and strict smooth projective Calabi–Yau general fiber \(X_t\), then
\[
\boxed{h^{1,1}(X_t)+h^{2,1}(X_t)\le6200.}
\tag{NC2}
\]

The constant is deliberately not optimized. The proof gives smaller bounds for most ramification types and an explicit formula in the positive-genus case. It does not require a chosen scaling MMP, a common genus-one pencil preserved by both quotient involutions, equality of cap images, or exact determination of the residual cohomology rank.

For the possible ramification types of \(R=R_-\), the bounds proved below are:

| Ramification type | Bound for \(h^{1,1}+h^{2,1}\) |
| --- | --- |
| \(s\) rational components | \(22+4s\le62\) |
| One elliptic component and \(q\) rational components | \(158+4q\le198\) |
| Two elliptic components | \(294\) |
| One genus-\(g\) component, \(g\ge2\), and \(q\) rational components | \(22+4q+16d+4\sqrt{3230d(1+2d)}<6182\), where \(d=2g-2\) |

This includes the earlier all-rational bound, and adds both isotropic and positive-square ramification classes. The hypothesis (NC1) remains substantive. Nothing here bounds arbitrary pairs of unrelated ramification classes or reduces all strict Calabi–Yau threefolds to this cap construction.

## Inputs and primary references

The source is pinned at [8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds).

- The [source link transport](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-link-polarization-transport.md), equations (20)–(22), gives the actual integral effective normal defects.
- The [source arbitrary-link budget](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-divisor-budget.md) bounds link topology by the multiplicities and normalization genera of those defects.
- The [source terminal-path note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md), FT14 and FT40–41, supplies the rank-19 inverse-Cartan row bound \(170\), restriction surjectivity, and general chain cohomology formulas. Its separate Fano-endpoint boundedness theorem is not used.
- The [source topology and projectivity note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-topology-projectivity.md), equation (3) and its boundary-blowup discussion, gives the smoothing and ordinary blowup formulas.
- The [previous node-cap construction and restriction image calculation](negative-support-restriction-rank.md), Section 4, is extended below without assuming rational ramification components.
- The [negative-support theorem](negative-support-normal-matching-budget.md) and the new [isotropic fiber budget](isotropic-normal-fiber-budget.md) handle the zero- and one-genus cases.
- The fixed-locus statement is Nikulin's theorem as stated in Artebani–Sarti–Taki, [*K3 surfaces with non-symplectic automorphisms of prime order*, Theorem 3.1](https://arxiv.org/pdf/0903.3481), printed p. 10. Its displayed rank/discriminant-length formulas are the only classification information needed here.
- The genus-one pencil fact is [Huybrechts, *Lectures on K3 surfaces*, Chapter 2, Proposition 3.10](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf); its application to a smooth irreducible elliptic fixed component is also proved in the [elliptic fixed-locus note, EL4–7](common-pencil-elliptic-fixed-locus-reduction.md).

The new estimate in Section 4 uses the norm of the full null-root projection, rather than bounding the contacts with each root separately. The classification is only used to bound \(g,q\), not to provide the cap, the matching, or a smoothing.

## 1. The cap construction works for every ramification genus

Work with one endpoint. Write \(b:Y\to B\) for the contraction of the selected curve \(E\), set \(L=-K_B\), and form
\[
W=\mathbb P_B(\mathcal O_B\oplus L).
\]
In the quotient convention, its canonical class is \(-2\xi\). The pushed-forward branch has exactly one ordinary node. The corresponding surface
\[
T=\{u^2=s_Dv^2\}\in|2\xi|
\]
has exactly one \(A_1\) point. Blow up that point in \(W\), with exceptional divisor \(Q\), to obtain \(V_E\). The strict surface is the minimal resolution of \(T\), hence the original K3 \(S\).

The local equation is \(z^2=xy\). Its multiplicity two and the discrepancy two of the ambient point blowup show that the strict K3 remains anticanonical. These facts do not use the genera of the branch components or nefness of \(-K_B\).

Let \(C_E=\pi^*E\), a smooth rational \((-2)\)-curve, and let \(h=b\pi\). The restrictions of \(\xi,Q\) are respectively \(h^*L,C_E\). The canonical double-cover formula gives
\[
R=-\pi^*K_Y=h^*L-C_E,
\qquad
\boxed{N_{S/V_E}=2h^*L-2C_E=2R.}
\tag{NC3}
\]

Put \(r=\rho(Y)\). Rational-surface blowups and the projective-bundle formula give
\[
\boxed{
b_2(V_E)=r+1,\qquad b_3(V_E)=0,\qquad
I_E:=\operatorname{im}H^2(V_E,\mathbb Q)|_S
=\pi^*H^2(Y,\mathbb Q).
}
\tag{NC4}
\]
The equality of images follows because the exceptional restriction supplies \(\pi^*E\), while the base restrictions supply \(\pi^*b^*H^2(B)\); the tautological restriction is already in that base subspace. Pullback is injective by \(\pi_*\pi^*=2\), so \(\dim I_E=r\).

Also
\[
R^2=2K_Y^2,\qquad
\boxed{r=10-\frac{R^2}{2}.}
\tag{NC5}
\]
The equality \(\rho(Y)+K_Y^2=10\) holds on a minimal rational surface and is preserved by point blowups. In particular, (NC1) makes the two initial cap ranks equal, even when their restriction subspaces differ.

## 2. A one-sided rank lower bound is enough

This paragraph applies more generally to source-class K3 paths with rationally connected initial caps. Let \(I_\pm\) be their initial full rational-cohomology restriction images and put \(r_\pm=\dim I_\pm\). Each boundary-curve blowup only adds restriction classes, so the final cap image still contains its initial image.

For a path with \(k\) internal links, write the rank of its full difference-of-restrictions map as
\[
\operatorname{rank}\delta=22k+\kappa.
\tag{NC6}
\]
The incoming restriction of each link is surjective. The outgoing restriction is surjective by the same resolution argument over its other open cell. Successively eliminating those \(22k\) coordinates leaves a final-edge image that contains the entire right cap restriction image. Reversing the order gives the left cap version. Thus
\[
\boxed{\kappa\ge\max\{r_-,r_+\}.}
\tag{NC7}
\]
This does not require the link transfer operators to be invertible, or to act identically modulo any prescribed support space.

Let \(b\) be the number of additional cap boundary blowups, \(a_i\) the source link contribution to \(b_2-23\), and \(g_i\) half the link third Betti number. Set
\[
A=b+\sum_i a_i,\qquad
G_{\mathrm{eff}}=
\sum_{\text{cap centers }C}g(C)+\sum_i g_i.
\tag{NC8}
\]
For the rational initial node caps, the source smoothing formulas give
\[
\begin{aligned}
h^{1,1}(X_t)&=r_-+r_++1+A-\kappa,\\
h^{2,1}(X_t)&=G_{\mathrm{eff}}+21-\kappa.
\end{aligned}
\tag{NC9}
\]

Let \(D\) be the actual integral effective total of all cap centers, with repetitions, and all link normal defects. For an effective integral divisor \(D=\sum m_C C\), write
\[
M(D)=\sum m_C,\qquad
G(D)=\sum m_C\,g(\widetilde C),
\tag{NC10}
\]
where \(\widetilde C\) is the normalization. The actual source budgets imply
\[
A\le M(D),\qquad G_{\mathrm{eff}}\le G(D).
\tag{NC11}
\]
The genus bound for the cap part is exact, since a permitted blowup center is smooth. The link part includes the source fixed-curve and isolated-point contributions.

Equations (NC7)–(NC11) yield the useful general inequality
\[
\boxed{
h^{1,1}+h^{2,1}
\le22-|r_--r_+|+M(D)+G(D).
}
\tag{NC12}
\]
For (NC1), the rank difference vanishes.

Normal matching and (NC3) give
\[
D\equiv2R_-+2R_+\equiv4R,\qquad R=R_-.
\tag{NC13}
\]
Unlike the negative-support case, (NC13) need not determine \(D\) as a divisor. The remaining task is to bound every effective integral representative of this one class.

## 3. The three ramification regimes

The deck involution is nonsymplectic, since its invariant holomorphic two-forms descend to the rational quotient. Its fixed locus is precisely \(R\). The fixed-locus theorem gives either two elliptic curves, or one smooth curve \(C\) of genus \(g\ge0\) together with \(q\) disjoint rational curves. The fixed-point-free case has Enriques quotient and does not occur here.

In the latter case, if \(u,a\) are the invariant-lattice rank and discriminant length, the theorem states
\[
g=\frac{22-u-a}{2},\qquad q=\frac{u-a}{2}.
\]
Since \(u\ge1\) and \(a\ge0\),
\[
\boxed{g\le10,\qquad g+q\le11.}
\tag{NC14}
\]
These are consequences of the quoted formulas; no enumeration of lattice types is used.

When \(g=0\), combine \(C\) with the rational components and denote their total number by \(s\). When \(g=1\), \(C\) itself is a primitive nef fiber class \(F\). When \(g\ge2\), \(C\) is integral, nef and big:
\[
d=C^2=2g-2,\qquad 2\le d\le18.
\tag{NC15}
\]
All the rational ramification components are \(C\)-null roots.

## 4. A norm estimate for a nef-big class plus a fixed null divisor

We give the surface estimate in a form independent of the cap construction.

Let \(H\) be an integral nef-big class on a smooth projective K3, \(d=H^2\ge2\), and let \(Q_1,\ldots,Q_s\) be all prime \(H\)-null curves. They form a finite negative-definite ADE configuration, with \(s\le19\). Put
\[
\mathsf C=-(Q_iQ_j),\qquad
K=\mathbf1^{\mathsf t}\mathsf C^{-1}\mathbf1\le19\cdot170=3230.
\tag{NC16}
\]
For empty null support, take \(K=0\) and omit all root vectors.

Let \(N=\sum\nu_jQ_j\) be effective integral, \(m\ge1\) integral, and suppose \(D\) is effective integral with
\[
D\equiv mH+N.
\tag{NC17}
\]
Then
\[
\boxed{
\begin{aligned}
M(D)&\le M(N)+md+m\sqrt{K\,d(1+2d)},\\
G(D)&\le md+\frac{m^2d}{2}.
\end{aligned}}
\tag{NC18}
\]

Here is a direct proof, including the root multiplicities. Decompose
\[
D=\sum_\alpha t_\alpha\Gamma_\alpha+\sum_j v_jQ_j,
\qquad c_\alpha=H\Gamma_\alpha\ge1,
\qquad \sum_\alpha t_\alpha c_\alpha=md.
\tag{NC19}
\]
Every \(t_\alpha\) is a positive integer and \(\Gamma_\alpha\) is not \(H\)-null. In particular the outside mass is at most \(md\).

The intersection matrix of the null curves is negative definite by Hodge index. One can also see their independence directly: a nontrivial dependence would equate two nonzero effective null divisors without common components; their common numerical class would have nonnegative square from their mutual intersections, contrary to Hodge index. Each null prime has square \(-2\) by adjunction, and the negative-definite matrix with nonnegative off-diagonal curve intersections is of finite ADE type. The inverse has nonnegative entries. The bound \(170\) for its maximum row sum in rank at most 19 is the inherited FT14 calculation, so (NC16) follows without new enumeration.

For each outside prime define
\[
b_\alpha=(\Gamma_\alpha Q_j)_j,\qquad
a_\alpha=\mathsf C^{-1}b_\alpha\ge0.
\]
Intersecting (NC17) with every \(Q_j\) yields the exact identity
\[
\boxed{v-\nu=\sum_\alpha t_\alpha a_\alpha.}
\tag{NC20}
\]
In particular all the specified null components of \(N\) remain as fixed components; further null components may occur.

The orthogonal decomposition in \(\operatorname{NS}(S)_{\mathbb R}\) is
\[
\Gamma_\alpha=
\frac{c_\alpha}{d}H-\sum_j(a_\alpha)_jQ_j+Z_\alpha,
\qquad Z_\alpha\perp H,Q_1,\ldots,Q_s.
\]
Hodge index gives \(Z_\alpha^2\le0\), while adjunction gives \(\Gamma_\alpha^2\ge-2\). Hence
\[
a_\alpha^{\mathsf t}\mathsf C a_\alpha
\le\frac{c_\alpha^2}{d}+2.
\tag{NC21}
\]
Cauchy–Schwarz for the positive form \(\mathsf C\), followed by \(c_\alpha\ge1\), gives
\[
\begin{aligned}
\mathbf1^{\mathsf t}(v-\nu)
&\le\sqrt K\sum_\alpha t_\alpha
      \sqrt{c_\alpha^2/d+2}\\
&\le\sqrt K\sqrt{1/d+2}\sum_\alpha t_\alpha c_\alpha\\
&=m\sqrt{K\,d(1+2d)}.
\end{aligned}
\tag{NC22}
\]
Together with the outside mass bound this proves the first line of (NC18). The use of the joint projection norm avoids separately paying the row bound for every null root and every contact.

For genus, the roots contribute zero. Hodge index and adjunction give
\[
g(\widetilde\Gamma_\alpha)
\le1+\frac{\Gamma_\alpha^2}{2}
\le1+\frac{c_\alpha^2}{2d}.
\]
Since \(t_\alpha\ge1\), every occurring \(c_\alpha\le md\); therefore
\[
\sum_\alpha t_\alpha c_\alpha^2
\le(md)\sum_\alpha t_\alpha c_\alpha
=m^2d^2.
\]
Consequently
\[
G(D)\le\sum_\alpha t_\alpha+\frac{1}{2d}
\sum_\alpha t_\alpha c_\alpha^2
\le md+\frac{m^2d}{2},
\tag{NC23}
\]
as asserted. Integrality of the actual divisor is used in this genus estimate and is part of the matching hypothesis.

## 5. Positive-genus ramification and the uniform constant

Suppose \(R=C+\sum_{j=1}^q R_j\) with \(g(C)=g\ge2\). Apply (NC18) with
\[
H=C,\qquad m=4,\qquad N=4\sum_jR_j.
\]
Every possible actual matching cycle \(D\) in (NC13) then satisfies
\[
\boxed{
M(D)\le4q+4d+4\sqrt{3230d(1+2d)},\qquad
G(D)\le12d.
}
\tag{NC24}
\]
The normal sum itself need not be nef: its negative rational components have been retained explicitly in \(N\).

The equal-rank version of (NC12) now gives
\[
\boxed{
h^{1,1}+h^{2,1}
\le22+4q+16d+4\sqrt{3230d(1+2d)}.
}
\tag{NC25}
\]
To obtain one absolute constant, (NC14)–(NC15) give
\[
4q+16d\le28g+12\le292,
\qquad
3230d(1+2d)\le3230\cdot18\cdot37<1467^2.
\]
Thus
\[
h^{1,1}+h^{2,1}<22+292+4\cdot1467=6182<6200.
\tag{NC26}
\]
These are substitutions in an analytic inequality, not sampled examples.

## 6. Rational and elliptic ramification

### All components rational

If \(R=\sum_{j=1}^sR_j\), the components are disjoint \((-2)\)-curves. Negative-support uniqueness applied to (NC13) gives
\[
D=4R,\qquad M(D)=4s,\qquad G(D)=0.
\]
Also \(r=10+s\le20\), because the cap restriction image is algebraic on the K3. Hence
\[
\boxed{h^{1,1}+h^{2,1}\le22+4s\le62.}
\tag{NC27}
\]
In this case (NC1) already forces equality of the two effective ramification divisors. The preceding exact-rank theorem supplies its sharper individual Hodge statements when its image hypotheses hold.

### One elliptic component

Suppose \(R=C+\sum_{j=1}^qR_j\), with \(C\) smooth elliptic. Its class \(F=[C]\) is the primitive genus-one fiber class. The disjoint rational components are \(F\)-vertical and have negative-definite support. The integral version of the new fiber-budget theorem applied to
\[
D\equiv4F+4\sum_jR_j
\]
gives an actual divisor decomposition
\[
D=4\sum_jR_j+\sum_t k_tF_t,
\qquad k_t\in\mathbb Z_{\ge0},\qquad\sum_tk_t=4,
\tag{NC28}
\]
where \(F_t\) denotes the whole scheme fiber. In particular the rational fixed part is retained, while the fibers may move.

The companion theorem proves
\[
\boxed{A+33G_{\mathrm{eff}}\le4q+136.}
\tag{NC29}
\]
Using \(G_{\mathrm{eff}}\ge0\), (NC9) and (NC7) therefore give
\[
\boxed{h^{1,1}+h^{2,1}\le158+4q\le198.}
\tag{NC30}
\]
The last inequality only uses \(g+q\le11\), so \(q\le10\); it does not need the finer exclusion of the largest lattice case.

### Two elliptic components

The two disjoint smooth elliptic components have the same primitive fiber class \(F\), so \(R\equiv2F\). Equation (NC13) is now \(D\equiv8F\). The same theorem gives
\[
D=\sum_tk_tF_t,\qquad\sum_tk_t=8,\qquad
A+33G_{\mathrm{eff}}\le272.
\]
Consequently
\[
\boxed{h^{1,1}+h^{2,1}\le294.}
\tag{NC31}
\]
All three regimes are below the common bound (NC2).

## 7. What this closes and what it leaves

The preceding batch bounded the all-rational ramification case through rigid negative support and an exact restriction-rank calculation. The present argument reaches every ramification type for these node caps with equal transported ramification classes. It combines exact fiber structure for isotropic classes with a joint null-root norm estimate for nef-big classes. A one-sided cohomology-rank lower bound cancels the initial cap ranks, so neither equality of the restriction images nor the earlier individual-normal support assumption is required.

The proof works for any actual allowed curve repairs and source-class links, not just for a selected MMP realization of the node map. It does not assert that all allowed divisors split into realizable defects, that normal matching supplies a common ample divisor, or that a particular repaired path smooths.

For two inequivalent ramification classes, their mixed intersection and the corresponding effective normal sum have not been uniformly controlled here. More general initial caps need not have the topology and restriction image in (NC4). A universal degeneration theorem for strict projective Calabi–Yau threefolds remains absent. The new conditional bound therefore does not resolve the original unrestricted Hodge-bound problem.

