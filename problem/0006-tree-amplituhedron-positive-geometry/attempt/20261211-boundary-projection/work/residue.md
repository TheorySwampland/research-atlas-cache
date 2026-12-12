# Form construction along the actual boundary

Status on 2026-12-11, atlas-6. Supplementary research draft, conditional and pending separate review. The [counterexample](../proof.md) uses none of the claims below. Section 1 selects a lift over $\mathbb C$ using the weight-zero piece of the mixed Hodge structure. Section 2 gives a criterion for the strict Arkani-Hamed–Bai–Lam (ABL) recursion, including the sign convention. Section 3 gives the associated trace formula. The geometric hypotheses in Section 2 fail for the general amplituhedron, as the [real-interior calculation](real-interior.md) shows.

The construction uses [Brown–Dupont, *Positive geometries and canonical forms via mixed Hodge theory*, §§1–2](https://arxiv.org/pdf/2501.03202), abbreviated BD. Their Definition 2.6 assumes genus zero. The extra step here is a simultaneous choice of section in the complex vector spaces of their Lemma 2.3. This makes an existence argument work even at positive genus. Uniqueness in the sense of [ABL, §2.1 and Appendix A](https://arxiv.org/pdf/1703.04541v2) has a separate hypothesis.

## 1. Functorial lift

Let $H$ be a rational mixed Hodge structure all of whose types $(p,q)$ have $p,q\le 0$. We write all filtrations below on $H_{\mathbb C}$. Define

$$
A=\overline F^0+\sum_{j\ge 1}(W_{-j-1}\cap \overline F^{-j}),\qquad I=F^0\cap A .
$$

This is the $(0,0)$ piece of Deligne's splitting in this range. Here is a direct proof of the only property needed. The map $I\to\operatorname{gr}^W_0 H_{\mathbb C}$ is an isomorphism functorial for morphisms of mixed Hodge structures. Indeed $W_0=H$ and both $F^0$ and $A$ surject onto the weight-zero quotient, of type $(0,0)$. For each $r\ge1$ the image of $A\cap W_{-r}$ in $\operatorname{gr}^W_{-r}$ is exactly $\overline F^{1-r}$ there. All terms with $j\ge r$ lie in $W_{-r-1}$, the preceding terms lie in $\overline F^{1-r}$, and the term with $j=r-1$ supplies the desired filtration piece (use the first term when $r=1$). On this pure structure of weight $-r$, the subspaces $F^0$ and $\overline F^{1-r}$ are complementary. Given lifts of the same weight-zero class in $F^0$ and $A$, correct their difference successively in the weights $-1,-2,\ldots$, using this direct sum. The resulting common lift is unique by the same direct sum at the highest weight of any putative difference. All the defining filtrations are respected by morphisms. This proves the claim.

For $V$ an irreducible complex projective $d$-fold and $D$ a proper closed algebraic subset containing $\operatorname{Sing}V$, use

$$
H=H_d(V,D;\mathbb Q),\qquad U=V\setminus D.
$$

By BD (14), dualized, the preceding range applies. Write $L_{V,D}$ for the composition

$$
H\longrightarrow \operatorname{gr}^W_0 H_{\mathbb C}
\xrightarrow{\sim} I\subset F^0H_{\mathbb C}
\xrightarrow{\mathrm{PD}} F^dH^d(U;\mathbb C)
\xrightarrow{\sim}\Omega^d_{\log}(U).
$$

The middle isomorphism to $I$ is the inverse just constructed. The last two arrows use BD (16), (17), (21), including the Tate normalization. By BD Remark 1.9 these are rational differential forms with complex coefficients. We require no arithmetic statement about these coefficients in this construction. When BD's genus is zero the map agrees with their canonical map. When it is positive the section does not give uniqueness among all lifts.

Two compatibilities are essential.

* Enlarging $D$ to $D'$ leaves the resulting rational form unchanged under the natural map of relative homology groups. The latter is a morphism of mixed Hodge structures. Under duality it gives restriction on the complement and hence restriction of logarithmic forms. The injectivity in BD (21) identifies the forms themselves.
* Suppose $Z\subset D$ is closed, $\dim Z\le d-2$, and $V\setminus Z$ is smooth with $D\setminus Z$ a disjoint union of smooth hypersurfaces. If $D_i$ is the closure of one such irreducible component, write $Z_i=D_i\cap Z$. Then
  $$
  \operatorname{Res}_{D_i} L_{V,D}(\sigma)
   = L_{D_i,Z_i}(\partial_i\sigma).
  $$
  Here $\partial_i$ is the ordinary relative boundary followed by the projection $H_{d-1}(D,Z)\to H_{d-1}(D_i,Z_i)$, by excision on the disjoint complement. The boundary and the projection are morphisms of mixed Hodge structures, as in BD §§1.1–1.2. The Poincaré duality square in the **proof** of BD Proposition 2.14(2a), p. 18 of v2, commutes before any assumption on the genus is used. It identifies the boundary with the cohomological residue in the convention of BD (19), with $d\log$ on the right. Equivalently one resolves the pair by a modification supported over $Z$ and uses the smooth normal crossings square there. A component of $D$ already contained in $Z$ contributes nothing. The square restricts to the top Hodge filtrations, where the residue on cohomology is induced by the residue on forms. Functoriality of $I$ and (21) give the displayed equality. This argument uses the underlying duality square, without applying the genus-zero conclusion of that proposition to other pairs.

In particular the form has at most simple poles at smooth generic points of the boundary divisors, since a log resolution can be chosen unchanged on the smooth pair there. It is regular on $U$. If $V$ is normal and the indicated $Z$ contains all singularities, these assertions cover every divisorial point.

## 2. Criterion with the ABL sign

Starting with a projective pair $(V,S)$ defined over $\mathbb R$, take exactly the recursive pairs prescribed by ABL Appendix A. That is, take every irreducible codimension-one component $D_i$ of the complex Zariski closure of the actual Euclidean boundary of $S$ and on it take

$$
S_i=\overline{\operatorname{Int}_{D_i(\mathbb R)}
                       (D_i(\mathbb R)\cap\partial S)}
$$

with Euclidean closure. Keep the separate occurrences and orientations along different paths. Suppose at **each** pair the following conditions hold.

1. The ambient variety is irreducible and normal. The semialgebraic region is the closure of its nonempty oriented manifold interior of full real dimension. On each child the specified orientation agrees with the induced ABL orientation on generic one-sided patches of every full-dimensional part. This includes the requirement that those orientations extend consistently over its actual interior.
2. In dimension $d>0$ there is at least one child and
   $$
   H^0(V_{\mathrm{reg}},\Omega^d_{V_{\mathrm{reg}}})=0
   $$
   for algebraic forms, equivalently the space of global sections of the reflexive canonical sheaf vanishes.
3. In dimension zero the pair is a single oriented real point.

**Claim.** The root is a strict positive geometry. There is no condition on the genus of the union of divisors, on intersections which do not occur as real faces, or on matching all the branches of the recursive tree in one graded arrangement.

**Proof.** At a pair let $D$ be the union of the algebraic boundary and $\operatorname{Sing}V$. The oriented interior supplies a class $[S]\in H_d(V,D)$, for example by a compatible semialgebraic triangulation and the oriented sum of full-dimensional simplices. Internal codimension-one faces cancel. One can equivalently use locally finite homology on the complement of $D$ and the proper inclusion of the real locus there. Put
$$
\Theta(S)=(-1)^{d(d+1)/2}L_{V,D}([S]).
$$

When $d>0$ choose $Z\subset D$ containing $\operatorname{Sing}V$, the lower-dimensional components of $D$, the singular loci of the divisorial components and their pairwise intersections. Include the algebraic boundaries of each $S_i$ in its ambient $D_i$, and the Zariski closures of the exceptional real subsets where the boundary fails to have a single smooth one-sided patch. These sets have dimension at most $d-2$. Indeed at a smooth real point of $V$ on just one smooth real divisor the two complementary local half-balls have no boundary of $S$ in them, so membership is constant on each. At a point of $\partial S$ regular closure and the definition of interior force exactly one side. Remaining lower-dimensional exceptions are semialgebraic and have complex Zariski closures of at most their real dimension. Thus $Z$ may be taken of dimension at most $d-2$.

On $D_i\setminus Z_i$ the component of the ordinary chain boundary is
$$
\partial_i[S]=(-1)^d[S_i]\quad\text{in } H_{d-1}(D_i,Z_i).
$$
To check the sign, take a chart ordered $(u_1,\ldots,u_{d-1},z)$ with interior $z>0$. ABL uses the tangential orientation in this order. Moving the outward vector $-\partial_z$ from the last position to the first multiplies the sign by $(-1)^d$. This also gives the ABL lower endpoint sign $+1$ on an increasing interval. Equality as relative classes follows from the generic chain equality by excision, or by triangulating compatibly and working modulo $Z_i$.

By the two compatibilities and $(-1)^{d(d+1)/2}(-1)^d=(-1)^{(d-1)d/2}$,
$$
\operatorname{Res}_{D_i}\Theta(S)=\Theta(S_i)
$$
as rational forms. The enlargement of the child's own boundary by $Z_i$ does not affect that form. In dimension zero the construction is the signed unit, since duality there has no factor. Induction over dimension now makes every child residue nonzero, and the existence of a child makes each positive-dimensional parent form nonzero. It has no further divisorial poles. Two possible parent forms differ by a rational top form with zero residue at each allowed simple pole, hence regular at every divisorial point. On the smooth locus it extends over codimension two and vanishes by hypothesis 2. This proves uniqueness. For real data uniqueness also implies invariance under conjugation by induction from the point residues. $\square$

The vanishing in 2 is logically separate from the existence argument. In particular, *rationality of a singular ambient alone* has not been used to infer the vanishing.

## 3. Signed projection formula

Let $P_a$ and $V$ be projective irreducible varieties over $\mathbb R$ of the same dimension $d$, and let $f_a:P_a\dashrightarrow V$ be dominant generically finite rational maps. Let $B_a$ be compact semialgebraic regions as in condition 1 for their own interiors, with $f_a$ regular near $B_a$. Consider a compact region $S$ in $V$ as above. Assume a signed equality of oriented full-dimensional real chains

$$
[S]=\sum_a m_a(f_a)_![B_a],
$$

where the pushforward counts **real** preimages with their local orientation signs at general points, and $m_a\in\mathbb Z$. It suffices to check this away from lower-dimensional semialgebraic sets. Then

$$
\Theta(S)=\sum_a m_a\operatorname{Tr}_{\mathbb C(P_a)/\mathbb C(V)}\Theta(B_a).
$$

Here the trace of a differential top form is the usual field trace on the coefficient after expressing the form in a common rational volume element. It sums **all complex sheets**. No division by the degree occurs. This assertion needs neither a positivity theorem for the image pieces nor smoothness in codimension one of artificial walls.

Indeed, shrink a nonempty smooth open $U\subset V$ so that each function-field map is represented over $U$ by a finite étale cover $U_a\to U$ in its source. One may use the projective graph and discard images of the exceptional locus, the critical values, the algebraic boundaries and singular loci, and the Zariski closures of all lower-dimensional exceptional sets in the real chain equality. These are proper since the maps are generically finite and the graph is irreducible of dimension $d$. The chain equality now holds in locally finite homology on $U$, using the real sheets. Under the identification with relative homology of compact pairs this is an equality of images under morphisms of mixed Hodge structures. For the pushforward use the projective graph with complement of $U_a$ as its relative subset, or the covering transfer under Poincaré duality. The use of the graph is harmless by excision, since the retained opens agree. The section in Section 1 respects all these maps. The duality pushforward on the top Hodge filtration is the sum over local inverse branches in de Rham cohomology, by integration against compactly supported test forms, as in BD (17) and §2.3.4.

For clarity, that sum of algebraic differential forms is logarithmic at infinity. Compactify $U$ smoothly with simple normal crossing boundary and take a Galois closure of the finite field extension. At each boundary divisor take a divisorial valuation above it. The pullbacks of all conjugates of a logarithmic top form have at most simple poles there. This follows on a common smooth model by pulling back local wedges of regular forms and $d\log$ terms, since two occurrences of the same logarithmic normal wedge to zero. The same bound holds for their sum. For ramification index $e$ the pullback of a base top form of order $b$ has order $eb+e-1$ in characteristic zero, by a uniformizer and a separating transcendence basis of the residue field. Thus $b\ge-1$ for the trace. It is regular on $U$ by étaleness. On a smooth normal crossings compactification these divisorial bounds suffice for a top form to be logarithmic. Consequently BD (21) identifies the equality of cohomology classes with equality of forms, giving the formula. The sign factor in $\Theta$ is common to all maps in this dimension.

If the left chain is zero, the right-hand sum vanishes by the same proof. This includes signed cancellation along artificial walls without needing a top-form vanishing theorem for each such wall. A fold or a multiply covered real region requires the signed identity in the hypothesis. An unsigned set-theoretic cover alone is insufficient.
