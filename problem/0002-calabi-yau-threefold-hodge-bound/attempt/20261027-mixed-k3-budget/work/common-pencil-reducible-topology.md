# Terminal topology for a common pencil with reducible fibers

Date: 2026-10-28, Asia/Shanghai. Status: direct cohomological and topological proof. The reduction from actual cap MMPs to smooth conic bundles uses the pinned source boundary-regularity lemma. No restriction on the generated involution group is imposed.

## Result

Use the actual finite-boundary conic endpoints and common primitive nef pencil of [common-pencil-cap-fiber.md](common-pencil-cap-fiber.md). Assume both deck involutions act nontrivially on the pencil base. Allow arbitrary reducible fibers of the K3 pencil, and allow nonreduced or multiple fibers of the descended base fibrations.

For either endpoint write

\[
f:W\longrightarrow B,\qquad h:S\longrightarrow B=S/\langle\sigma\rangle,
\qquad p:S\longrightarrow\mathbb P^1,
\]

where \(S\) is the common smooth K3, \(F\) is its primitive fiber class, and \(g:B\to Q\simeq\mathbb P^1\) is the descended morphism. Let \(R\) be the reduced ramification divisor of \(h\), and let \(r_0\) be the number of its rational components. Then

\[
\boxed{\rho(B)=10+r_0\le20,\qquad
\rho(W)=11+r_0\le21,\qquad b_3(W)=0.} \tag{RT1}
\]

Moreover, every connected component of the reduced conic discriminant \(\Delta\) has arithmetic genus one. The discriminant need not have bounded degree for this argument: arbitrary numbers of disjoint smooth elliptic components contribute neither third Betti number nor a negative Euler correction.

This removes the irreducible-fiber hypothesis from the **terminal topology** conclusion of [irreducible-pencil-vertical-budget.md](irreducible-pencil-vertical-budget.md). Occurrence coefficients require a separate argument; they are not bounded by the cohomology calculation below.

## Imported geometric setting

The common-pencil calculation (PF8)–(PF11) shows that, when both base actions are nontrivial,

\[
F n_i=0,\qquad \Delta_i\cdot G_i=0,
\qquad h_i^*G_i\sim2F, \tag{RT2}
\]

where \(G_i\) is a general fiber of \(g_i\). Because \(G_i\) is nef and \(\Delta_i\) is effective, every discriminant component is vertical for \(g_i\). The same calculation retains every cap/link occurrence and shows its verticality, but that second statement is not needed for the terminal result here.

The finite boundary hypothesis makes \(W\) and \(B\) smooth in the actual cap setting. Precisely, use [the pinned conic-base note, (CB19) and its preceding boundary-regularity argument](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md): singularities of the ordinary cap MMP model lie on its Du Val boundary, and smoothness of the boundary forces ambient regularity there. Finiteness of its K3 map leaves no boundary-resolution curves. The quotient of the smooth K3 by its nonsymplectic involution is smooth as well. The cap is rationally connected, and \(B\) is a smooth rational surface.

The conic presentation is [Mori–Prokhorov, *On Q-conic bundles*, Corollary 2.4.2](https://www.kurims.kyoto-u.ac.jp/~prims/pdf/44-2/44-2-13.pdf): a Gorenstein terminal conic bundle has a smooth base and embeds fiberwise as plane conics in a rank-three projective bundle. Below, \(W\) itself is smooth, as just explained.

The proof also gives a one-endpoint statement: any smooth rationally connected conic Mori bundle over a smooth rational quotient \(B=S/\langle\sigma\rangle\), with \(\sigma\) preserving a primitive K3 pencil and with vertical discriminant, has \(b_3(W)=0\). The paired hypothesis is a way to obtain the required verticality. The more specific Picard-number formula in (RT1) uses the nontrivial base action.

## Cohomology of every scheme fiber

The complete linear system of a primitive nef \(F\ne0\) with \(F^2=0\) is a genus-one pencil and has \(h^0(S,\mathcal O_S(F))=2\); see [Huybrechts, Chapter 2, Proposition 3.10](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). Let \(T\in|F|\) be any **scheme fiber**, including one with reducible or nonreduced structure. Its defining sequence is

\[
0\longrightarrow\mathcal O_S(-F)
\longrightarrow\mathcal O_S
\longrightarrow\mathcal O_T\longrightarrow0. \tag{RT3}
\]

Since \(H^1(S,\mathcal O_S)=0\), its long exact sequence identifies

\[
H^1(T,\mathcal O_T)
=\ker\bigl(H^2(S,\mathcal O_S(-F))
\longrightarrow H^2(S,\mathcal O_S)\bigr). \tag{RT4}
\]

Serre duality identifies the displayed map with the dual of multiplication by the nonzero section defining \(T\), from \(H^0(\mathcal O_S)\) into \(H^0(\mathcal O_S(F))\). That map is injective, with dimensions one and two. Therefore

\[
\boxed{h^1(T,\mathcal O_T)=1\quad\text{for every scheme fiber }T.} \tag{RT5}
\]

No cohomology-and-base-change assertion for nonreduced fibers is needed.

If \(D\) is any reduced closed subcurve of the support of \(T\), the scheme inclusion \(D\subset T\) gives a surjection \(\mathcal O_T\twoheadrightarrow\mathcal O_D\). Its coherent kernel has support of dimension at most one and hence has no second cohomology. Consequently

\[
H^1(T,\mathcal O_T)\twoheadrightarrow H^1(D,\mathcal O_D),
\qquad h^1(D,\mathcal O_D)\le1. \tag{RT6}
\]

The subcurve \(D\) may be disconnected. This observation avoids case-by-case Kodaira fiber analysis and does not discard components with higher multiplicity in the scheme fiber.

## Finite quotient of a vertical curve

Let \(C\subset B\) be any connected reduced vertical curve. It is supported in one fiber of \(g\). Put

\[
D=(h^{-1}C)_{\mathrm{red}}. \tag{RT7}
\]

This is an invariant reduced curve, and its finite quotient by \(\sigma\) is exactly \(C\). To check the scheme structure, take invariants in the quotient by the invariant radical ideal defining \(D\). In characteristic zero taking invariants is exact, by the averaging projector. The contraction of this radical ideal to the invariant ring is the radical ideal defining \(C\), since the finite map is surjective over \(C\). Thus

\[
\mathcal O_C=(h_*\mathcal O_D)^\sigma,
\qquad
H^1(C,\mathcal O_C)=H^1(D,\mathcal O_D)^\sigma. \tag{RT8}
\]

For the latter equality, finite pushforward has no higher direct images; the averaging idempotent commutes with cohomology. The relevant invariant-quotient facts are also recorded in [Stacks, tag 0BRE](https://stacks.math.columbia.edu/tag/0BRE), in particular the characteristic-invertible case of Remark 15.112.5.

There are two possibilities for the orbit on the pencil base.

* If the fiber of \(g\) lies under a fixed point of the base involution, \(D\) is a reduced subcurve of one scheme fiber \(T\). Equations (RT6)–(RT8) give \(h^1(C,\mathcal O_C)\le1\).
* If it lies under two exchanged base points, then \(D=D_1\sqcup D_2\), where each \(D_j\) is a reduced subcurve of a single scheme fiber and \(\sigma\) exchanges them. Its invariant first cohomology is isomorphic to \(H^1(D_1,\mathcal O_{D_1})\), again of dimension at most one.

For a trivial base action only the first case occurs, with the same conclusion. Since \(C\) is connected, reduced and projective, \(H^0(C,\mathcal O_C)=\mathbb C\). We have proved the general vertical-curve estimate

\[
\boxed{p_a(C)=h^1(C,\mathcal O_C)\le1,
\qquad\chi(C,\mathcal O_C)\ge0.} \tag{RT9}
\]

In particular every connected component of the vertical discriminant satisfies (RT9), so

\[
\chi(\Delta,\mathcal O_\Delta)\ge0. \tag{RT10}
\]

## The conic Euler formula forces equality

The discriminant of the smooth conic bundle over the smooth surface \(B\) is reduced and nodal. The local conic equation explains the exact statement being used. At a rank-two conic, smoothness of the total space makes the determinant vanish to first order. At a rank-one conic, the two first-order binary quadrics in the base directions have no common zero, again by total-space smoothness. A basepoint-free pencil of binary quadrics meets the rank-one locus in two distinct points, so the discriminant has a nondegenerate quadratic term and is a node. Rank zero cannot occur because every fiber is a plane conic rather than the whole plane.

Let \(\nu\) be the number of discriminant nodes. Smooth conics, rank-two conics, and double lines have topological Euler characteristics \(2,3,2\), respectively. Stratification by the three fiber types yields

\[
e(W)=2e(B)+e(\Delta)-\nu. \tag{RT11}
\]

The normalization exact sequence for a nodal curve, together with its topological normalization formula, gives

\[
e(\Delta)=2\chi(\Delta,\mathcal O_\Delta)+\nu. \tag{RT12}
\]

Both identities hold for a disconnected discriminant, and for an empty discriminant with all terms zero.

Smooth rationality of \(B\) gives \(e(B)=2+\rho(B)\). The Mori property gives \(\rho(W)=\rho(B)+1\). Smooth rational connectedness of \(W\) gives \(b_1(W)=b_5(W)=0\) and \(b_2(W)=b_4(W)=\rho(W)\). Substitution into (RT11)–(RT12) therefore gives the exact identity

\[
\begin{aligned}
b_3(W)
&=2+2\rho(W)-e(W)\\
&=\nu-e(\Delta)\\
&=-2\chi(\Delta,\mathcal O_\Delta).
\end{aligned} \tag{RT13}
\]

The left side is nonnegative, while (RT10) makes the right side nonpositive. Hence

\[
\boxed{b_3(W)=0,\qquad\chi(\Delta,\mathcal O_\Delta)=0.} \tag{RT14}
\]

Each connected component contributes a nonnegative integer to the latter Euler characteristic. Each contribution must therefore vanish. Thus every connected discriminant component has arithmetic genus exactly one, as claimed. In particular, a rational tree cannot occur as a connected component of this discriminant.

This step bounds topology without bounding the number of genus-one connected components. It does not infer a discriminant degree bound from verticality.

## The Picard numbers

Return to the nontrivial base-action case. The involution is nonsymplectic because its quotient is rational. At any fixed point its derivative has determinant \(-1\), so its fixed locus consists of disjoint smooth curves; there are no isolated fixed points. Every fixed curve is vertical, since it lies over a fixed point of the involution on the pencil base.

By (RT6), each such smooth connected curve has genus at most one. Write \(r_0\) for the number of rational fixed curves; the remaining fixed curves are elliptic. The ramification divisor maps isomorphically to the branch divisor. Its topological Euler characteristic is therefore \(2r_0\). Stratifying the finite double cover into its unramified and ramified parts gives

\[
24=e(S)=2e(B)-2r_0,
\qquad e(B)=12+r_0. \tag{RT15}
\]

As \(B\) is smooth rational,

\[
\rho(B)=e(B)-2=10+r_0. \tag{RT16}
\]

Finite pullback injects \(N^1(B)_{\mathbb R}\) into \(N^1(S)_{\mathbb R}\), whose dimension is at most twenty. Hence

\[
0\le r_0\le10,\qquad
\rho(W)=\rho(B)+1=11+r_0\le21. \tag{RT17}
\]

Equations (RT14), (RT16), and (RT17) prove (RT1). When all K3 fibers are irreducible, the fixed vertical curves are smooth elliptic fibers, so \(r_0=0\) and the preceding exact value \(\rho(W)=11\) is recovered.

## A curve estimate compatible with later contractions

The following separate estimate is useful when the actual boundary map factors through the smooth quotient and then contracts vertical curves. It makes no nodality assumption on the curve being estimated.

Let \(\pi:S\to\overline B=S/\langle\sigma\rangle\) be the smooth finite quotient, with \(\sigma\) preserving \(F\) and acting nontrivially on its pencil base. Let \(C\subset\overline B\) be any reduced vertical curve. Then

\[
\boxed{|e(C)|\le48,\qquad \#\operatorname{Sing}C\le24.} \tag{RT18}
\]

To prove this, let \(\mathcal T\) be the reduced union of all singular fibers of \(p\). The Kodaira table and the K3 Euler formula imply

\[
\#\operatorname{Irr}(\mathcal T)\le24. \tag{RT19}
\]

Indeed every singular fiber has at most as many irreducible components as its topological Euler number, and these Euler numbers sum to \(24\). These statements hold for the genus-one fibrations considered here without a section; see [Huybrechts, Chapter 11, Theorem 1.9 and Remark 1.12](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

The images of smooth pencil fibers are smooth elliptic curves. For two exchanged smooth fibers this is immediate. At a fixed base point, the action on the tangent line of the pencil base is \(-1\); its action on the K3 two-form is also \(-1\). Its induced action on the holomorphic one-form of the smooth elliptic fiber is therefore \(+1\). The restriction is a translation, possibly the identity, and its quotient is again a smooth elliptic curve. Such image curves are disjoint from the images of singular fibers and from one another.

Split \(C=C_{\mathrm{good}}\sqcup C_{\mathrm{bad}}\) accordingly. The good part has Euler characteristic zero and no singularities. The reduced inverse image

\[
D=(\pi^{-1}C_{\mathrm{bad}})_{\mathrm{red}}
\]

is a subcurve of \(\mathcal T\), with at most \(24\) components and with rational normalization components. Since \(DF=0\), Hodge index gives \(D^2\le0\). Adjunction and the normalization sequence on the K3 give

\[
\delta(D)=\frac{D^2}{2}+\#\operatorname{Irr}(D)\le24. \tag{RT20}
\]

The invariant normalization-sequence argument in [conic-discriminant-root-topology.md, (DT13)–(DT14)](conic-discriminant-root-topology.md) applies to this finite quotient. It gives \(\delta(C_{\mathrm{bad}})\le\delta(D)\le24\). Every normalization component of \(C_{\mathrm{bad}}\) is rational, and there are at most \(24\) of them. If \(r_x\) is the number of normalization branches at \(x\), its Euler formula is

\[
e(C_{\mathrm{bad}})=2\#\operatorname{Irr}(C_{\mathrm{bad}})
-\sum_x(r_x-1),\qquad
\sum_x(r_x-1)\le\delta(C_{\mathrm{bad}}).
\]

This proves (RT18).

There is also a contact bound. If \(E_0\) is a reduced union of vertical rational curves on \(S\), with no component in common with \(D\), then \(D\cup E_0\subset\mathcal T\). Applying (RT20) to this union and using the local intersection formula for normalization defects gives

\[
\boxed{\#(D\cap E_0)\le D\cdot E_0
=\delta(D\cup E_0)-\delta(D)-\delta(E_0)\le24.} \tag{RT21}
\]

Consequently suppose \(g:\overline B\to B\) is a birational contraction to a normal surface, its exceptional curves are vertical, and their reduced inverse image on \(S\) has at most nineteen components. These upstairs components are rational: a smooth elliptic fiber has self-intersection zero and cannot belong to the negative-definite exceptional configuration of \(g\pi\). If \(C\) contains no exceptional component and \(C'=g(C)\), the Euler point-replacement formula of (DT19) and (RT21) give

\[
\boxed{|e(C')|\le72,\qquad
\#\operatorname{Sing}C'\le43.} \tag{RT22}
\]

The contraction is an isomorphism off at most nineteen image points, and \(C\) has at most twenty-four contact points with its exceptional set. This is a topological estimate; it does not assert that \(\delta(C')\) stays bounded at singular points of the surface \(B\). It also does not apply the exact smooth-conic calculation (RT13) to a singular total space.

## Scope

The new argument controls every terminal conic cap in the paired finite-boundary, two-nontrivial-base-action pencil case, including reducible K3 fibers. No finiteness condition is imposed on the group generated by the two involutions.

It supplies the terminal inputs \(b_2(W_i)\le21\) and \(b_3(W_i)=0\) for the source whole-path topology calculation. Uniform bounds for the original cap/link occurrence mass, normalization genera, and the number of earlier divisorial steps remain separate inputs. No morphism on the Calabi–Yau smoothing is asserted, and no suitable degeneration for an arbitrary Calabi–Yau threefold is produced here.
