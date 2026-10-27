# Elliptic fixed curves, a canonical pencil, and the remaining common-pencil obstruction

Date: 2026-10-28, Asia/Shanghai. Status: seventh-batch geometric reductions and new absolute subclasses of the horizontal-exceptional budget. Source pin: `8fd695b4692cba500887221f9a827c61d0c0cb93`; continuation of the sixth-batch results at `f9777ef`. The elementary reductions below concern actual boundary morphisms. Their whole-path consequences additionally retain all actual shared-polarization and imported source hypotheses of the preceding budget. Imported source results remain pending independent mathematical review.

## 1. Setting and conclusions

Let \(S\) be a smooth projective complex K3 surface, and let the two actual conic-boundary maps have the smooth-quotient factorizations
\[
h_i:S\xrightarrow{\pi_i}Y_i=S/\langle\sigma_i\rangle
\xrightarrow{g_i}B_i,
\qquad
E_i=(\pi_i^{-1}\operatorname{Exc}(g_i))_{\mathrm{red}}.
\tag{EL1}
\]
The surfaces \(Y_i\) are smooth rational surfaces, \(\pi_i\) is finite of degree two, and \(g_i\) is birational. Each \(E_i\) is a negative-definite configuration of smooth rational \((-2)\)-curves. These are the actual quotient and exceptional-locus facts established in [the orbit-root note](orbit-root-discriminant-budget.md), not a finiteness assertion for \(h_i\). Write \(\mathcal G=\langle\sigma_1,\sigma_2\rangle\).

For any common primitive nef pencil class \(F\), put
\[
F^2=0,\qquad
H=F(E_1+E_2),\qquad
m=\#\{i:\sigma_i\text{ acts trivially on the base of }|F|\}.
\tag{EL2}
\]
The main new bounds are as follows.

* A pointwise fixed smooth elliptic curve \(Q\) canonically determines a primitive nef pencil class \(F_Q=[Q]\). All elliptic components fixed by the same involution have this class. The involution acts nontrivially on the base of \(|Q|\).
* For the boundary map of this involution, the total exceptional degree in this pencil satisfies
  \[
  F_QE\le
  \begin{cases}
  9,&\operatorname{Fix}(\sigma)\text{ consists of two elliptic curves},\\
  18,&\operatorname{Fix}(\sigma)\text{ consists of one elliptic curve},\\
  2(9+k),&\operatorname{Fix}(\sigma)=Q\sqcup C_1\sqcup\cdots\sqcup C_k,
  \end{cases}
  \tag{EL3}
  \]
  where the \(C_j\) in the third line are rational. The elementary quotient argument gives \(k\le10\), hence the uniform bound \(38\); the standard fixed-locus classification improves this to \(k\le9\), hence \(36\). The bound \(9\) in the first line is attained by the nine-section single-cap example of [the preceding geometry note, (HG9)–(HG15)](common-pencil-horizontal-contraction-geometry.md).
* If \(\mathcal G\) is infinite and preserves a common pencil, every elliptic class with finite \(\mathcal G\)-orbit is that same pencil class. Thus a second common pencil cannot be obtained by averaging a finite orbit of different elliptic classes.
* If \(\mathcal G\) is finite, the sum of a nonconstant orbit of elliptic classes is invariant, nef and big. This provides a positive-square class, not a new pencil or a bound on the full exceptional orbit.

The first two statements do not require a common pencil or a finite group. To use them for a paired budget, \(F_Q\) must be preserved by the other involution as well. Even then, (EL3) bounds the exceptional locus belonging to the involution that fixes \(Q\); the other endpoint requires its own bound.

## 2. The pencil and its base action need no fixed-locus classification

Let \(\sigma\) be one of the involutions, and suppose \(Q\subset\operatorname{Fix}(\sigma)\) is a smooth elliptic component.

By adjunction, \(Q^2=0\), and \(Q\) is nef since it is an irreducible curve with nonnegative self-intersection. The standard K3 isotropic-divisor result says that a nonzero nef divisor of square zero is a positive multiple of a primitive genus-one pencil class. Here the divisor \(Q\) itself is smooth, reduced and irreducible, so that multiple is one. Equivalently, the complete system is composed with the primitive pencil, and a member of degree greater than one on its base would be reducible or nonreduced. Therefore
\[
F_Q=[Q]\text{ is primitive and nef},\qquad |Q|:S\longrightarrow\mathbb P^1
\text{ is a genus-one pencil}.
\tag{EL4}
\]
See [Huybrechts, *Lectures on K3 surfaces*, Chapter 2, Proposition 3.10](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf) for the isotropic-divisor statement. No section of this pencil is asserted or needed.

The fixed locus of a nonsymplectic involution is a disjoint union of smooth curves. Locally along \(Q\), its tangent and normal characters are \((1,-1)\). Since \(Q\) is a smooth fiber of \(|Q|\), the normal character is the character on the tangent line to the base at this fiber. Consequently the induced base action is nontrivial:
\[
\sigma_{\mathrm{base}}\ne1\quad\text{on }|Q|.
\tag{EL5}
\]
It has exactly two fixed base points. Every pointwise fixed curve is contained in the corresponding two fibers.

Any other elliptic fixed component \(Q'\) is disjoint from \(Q\). Hodge index implies that the two nonzero nef isotropic classes with \(QQ'=0\) are proportional, and their primitivity gives
\[
[Q']=[Q].
\tag{EL6}
\]
Both curves are entire smooth fibers. There can therefore be at most two of them. If there are two, they fill the two possible fixed fibers, and there are no further fixed components. If there is one, all remaining fixed components are rational: a vertical curve for a genus-one pencil has normalization genus at most one, and another genus-one component would be another entire smooth fiber. Thus the possibilities with an elliptic fixed component are already
\[
R=Q+Q'\quad\text{or}\quad R=Q+C_1+\cdots+C_k,
\tag{EL7}
\]
where \(R\) is the reduced ramification divisor and the \(C_j\) are disjoint smooth rational curves. This geometric conclusion does not use Nikulin's lattice list.

The pencil \(|Q|\) is a common pencil for the pair precisely when
\[
\sigma_j^*[Q]=[Q]\qquad(j\ne i).
\tag{EL8}
\]
Preservation of the class is sufficient; preservation of this particular fiber as a curve is unnecessary. For example, commutation with \(\sigma_i\) implies (EL8), since it permutes the fixed elliptic components of \(\sigma_i\), which all have the same class. Finiteness of \(\mathcal G\) alone does not imply (EL8).

## 3. Exceptional degree, counted on the smooth rational quotient

Suppress the endpoint index and set \(F=F_Q\). We first recall the individual root calculation, including the pointwise-fixed case. If \(C\) is an exceptional root, its possibilities are:

1. If \(C\) is fixed pointwise, it is disjoint from \(Q\), so \(FC=0\). Here \(RC=-2\); no inequality \(QC\le RC\) is used.
2. If \(C\) is preserved but not fixed pointwise, its involution has two fixed points. The tangent character on \(C\) at either point is \(-1\), so its intersections with the ambient fixed curves are transverse. Hence \(RC=2\), and \(FC\le2\).
3. If \(C\) and \(\sigma(C)\) are distinct, negative definiteness gives \(C\sigma(C)\le1\). Every fixed point on \(C\) belongs to their intersection. The local fixed-curve intersection multiplicity is at most their intersection multiplicity, as in [the horizontal budget, (HE39)](common-pencil-horizontal-exceptional-budget.md). Thus \(RC\le1\), and \(FC\le1\).

In particular,
\[
FC\le2\quad\text{for every exceptional root.}
\tag{EL9}
\]
When \(R=Q+Q'\equiv2F\), the second case gives \(FC\le1\), while the third gives \(2FC\le1\), hence \(FC=0\). Thus every horizontal root is individually invariant and has degree one in that case.

To improve the root-rank bound, count images in \(Y\). Let \(D\) be an irreducible \(g\)-exceptional curve whose inverse image has a horizontal component. It cannot be a branch component, since every branch component is vertical for \(|Q|\). The group action is transitive on the prime divisors over the generic point of \(D\). Therefore, with generic ramification index one, exactly one of the following holds:
\[
\pi^*D=C
\quad\text{or}\quad
\pi^*D=C+\sigma(C).
\tag{EL10}
\]
All components in (EL10) are roots of \(E\). In the one-elliptic case, their total \(F\)-degree is at most two, by cases 2 and 3 above. In the two-elliptic case, the exchanged alternative is vertical and the invariant alternative has degree one. Hence, if \(t=\#\operatorname{Irr}\operatorname{Exc}(g)\),
\[
FE\le2t\quad\text{for one elliptic component},
\qquad
FE\le t\quad\text{for two elliptic components}.
\tag{EL11}
\]
Vertical exceptional images may occur; they simply make these bounds weaker.

The double-cover canonical formula and rationality of \(Y\) give
\[
R\equiv-\pi^*K_Y,
\qquad
R^2=2K_Y^2,
\qquad
\rho(Y)=10-K_Y^2.
\tag{EL12}
\]
The disjointness in (EL7) shows \(R^2=-2k\), with \(k=0\) in the two-elliptic case. Consequently
\[
K_Y^2=-k,\qquad \rho(Y)=10+k.
\tag{EL13}
\]
The exceptional classes of a birational morphism of normal projective surfaces are linearly independent and perpendicular to the pulled-back numerical divisor space of the target. Since \(B\) is projective, \(\rho(B)\ge1\), and
\[
t\le\rho(Y)-\rho(B)\le9+k.
\tag{EL14}
\]
Equations (EL11)–(EL14) prove (EL3). Moreover, finite pullback embeds \(\operatorname{NS}(Y)_{\mathbb R}\) in \(\operatorname{NS}(S)_{\mathbb R}\), so \(\rho(Y)\le20\). This gives the classification-free bound \(k\le10\) and hence \(FE\le38\).

The two-elliptic value \(9\) uses only the smooth rational quotient, the actual birational contraction, and the elementary ramification calculation. It is stronger than merely counting at most nineteen roots on \(S\). In particular, the nine exceptional sections in (HG10) saturate the bound even though their original boundary map is not finite.

## 4. What the standard classification adds

For precise identification of the relevant loci, let \((u,v,\delta)\) be the rank, discriminant-length and parity invariants of the invariant 2-elementary lattice. Nikulin's fixed-locus theorem says that the empty case has \((10,10,0)\), the two-elliptic case has \((10,8,0)\), and otherwise the fixed locus has one genus-\(g\) component and \(k\) rational components, with
\[
g=(22-u-v)/2,\qquad k=(u-v)/2.
\tag{EL15}
\]
The original reference is Nikulin, [*Quotient-groups of groups of automorphisms of hyperbolic forms by subgroups generated by 2-reflections. Algebro-geometric applications*, Theorem 4.2.2](https://www.mathnet.ru/eng/intd51), Russian 1981, English translation 1983, DOI [10.1007/BF01094757](https://doi.org/10.1007/BF01094757). The statement used here was checked in the accessible research paper of Artebani–Sarti–Taki, [*K3 surfaces with non-symplectic automorphisms of prime order*, Theorem 3.1](https://arxiv.org/pdf/0903.3481), which attributes it to Nikulin.

For the one-elliptic case, (EL15) gives
\[
u+v=20,\qquad u=10+k,\qquad v=10-k.
\tag{EL16}
\]
The endpoint \(k=10\) would give an even unimodular lattice of signature \((1,19)\), impossible because its signature difference is not divisible by eight; see [Huybrechts, Chapter 14, Theorem 1.1 and Corollary 1.3(i)](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). Thus \(k\le9\), and
\[
\boxed{FE\le36\text{ whenever an elliptic fixed component supplies the pencil}.}
\tag{EL17}
\]
If \(k=0\), the one-elliptic case has \((u,v,\delta)=(10,10,1)\). The empty \((10,10,0)\) case is excluded independently in the actual rational-quotient setting: its fixed-point-free quotient would not be a smooth rational surface. No classification of automorphism groups or exceptional configurations is invoked in (EL3).

## 5. Infinite groups, finite class orbits, and finite-group averages

The following lattice reduction is independent of the fixed-locus classification.

**Proposition.** Suppose an infinite subgroup \(\mathcal G\subset\operatorname{Aut}(S)\) preserves a primitive nef isotropic class \(F\). If a primitive nef isotropic class \(Q\) has finite \(\mathcal G\)-orbit, then \(Q=F\). In particular, \(F\) is the unique common primitive nef isotropic class.

**Proof.** Let \(Q_1,\ldots,Q_N\) be the distinct classes in that orbit, and put
\[
A=Q_1+\cdots+Q_N.
\tag{EL18}
\]
The class \(A\) is invariant and nef. If two orbit classes are distinct, their intersection is positive by the Hodge index theorem; hence \(A^2>0\). If all orbit classes agree but \(Q\ne F\), then \((Q+F)^2=2QF>0\). Either case supplies an invariant integral positive-square class \(x\).

The stabilizer of \(x\) in the real orthogonal group of \(\operatorname{NS}(S)\) is compact, since \(x^\perp\) is negative definite. Its intersection with the integral orthogonal group is finite. The kernel of \(\operatorname{Aut}(S)\to O(\operatorname{NS}(S))\) is finite: it preserves an ample line bundle, and its polarized automorphism group is an algebraic group with zero tangent space \(H^0(S,T_S)=0\). Thus \(\mathcal G\) would be finite, a contradiction. The only remaining possibility is \(Q=F\). \(\square\)

For a pointwise fixed elliptic component \(Q\) of \(\sigma_i\), this gives the exact infinite-group dichotomy
\[
\begin{array}{c|c|c}
\text{relation to the common }F&\sigma_i\text{ on its base}&\text{orbit of }[Q]\text{ under infinite }\mathcal G\\ \hline
[Q]=F&\text{nontrivial}&\text{one class}\\
[Q]\ne F&\text{trivial}&\text{infinite}.
\end{array}
\tag{EL19}
\]
Indeed, the first row follows from (EL5). In the second, \(FQ>0\), so \(Q\) is horizontal. A pointwise fixed horizontal curve forces the induced base action to be trivial. Then (EL18) proves that its class orbit cannot be finite. The ramification degree on a general fiber also gives \(1\le FQ\le4\) in the second row, but this does not bound \(FE_i\): the sixth-batch fixed-ruling example has bounded \(FQ\) and unbounded exceptional degree for its prescribed pencil.

If instead \(\mathcal G\) is finite, (EL18) is still useful, but its conclusion is different. When the orbit consists of one class, this class is a common pencil and (EL3) applies to the corresponding endpoint. When the orbit has more than one class, \(A\) is invariant, nef and big. It need not be ample: the curves perpendicular to \(A\) form a finite negative-definite root configuration, possibly nonempty. One may contract that invariant configuration and obtain a descended ample rational class, using the usual K3 contraction theorem. This does not assert that the actual \(E_1,E_2\) lie in that configuration, or bound \(AE_i\) for roots outside it.

In particular, an invariant positive-square average does not recover the negative-definiteness hypothesis for the full orbit of \(E_1\cup E_2\). The actual individually realized cap markings in [the preceding note, (HG18)–(HG20)](common-pencil-horizontal-contraction-geometry.md) already show that a finite group and a common pencil can coexist with a positive direction in the full exceptional union. That example does not provide a complete paired path; it identifies why an additional geometric or shared-polarization argument is required.

## 6. Closed paired subclasses and exact residual cases

For an endpoint whose elliptic fixed class is the selected common pencil, define
\[
\eta_i=
\begin{cases}
9,&\text{two elliptic fixed components},\\
18,&\text{one elliptic fixed component and no rational fixed components},\\
2(9+k_i),&\text{one elliptic and }k_i\text{ rational fixed components}.
\end{cases}
\tag{EL20}
\]
Thus \(FE_i\le\eta_i\le36\) using (EL15), or \(\eta_i\le38\) without the fixed-locus lattice theorem. These are bounds for the given actual contractions, including horizontal ones.

The following cases now have absolute bounds for \(H\).

| Paired geometric hypothesis | Selected common pencil and base actions | Exceptional-degree bound |
| --- | --- | ---: |
| Both sides have elliptic fixed components of the same class | \(F=[Q_1]=[Q_2]\), \(m=0\) | \(H\le\eta_1+\eta_2\le72\) |
| Both fixed loci consist of two elliptic curves, and their classes agree | Same \(F\), \(m=0\) | \(H\le18\) |
| One side has two elliptic components and the other one elliptic component alone, with the same class | Same \(F\), \(m=0\) | \(H\le27\) |
| Each fixed locus is one elliptic curve alone, and the classes agree | Same \(F\), \(m=0\) | \(H\le36\) |
| Side \(i\) has an elliptic fixed class preserved by \(\sigma_j\); side \(j\) has a pointwise fixed curve of genus at least two | \(F=[Q_i]\), \(m=1\) | \(H\le\eta_i+171\le207\) |
| The same mixed case with two elliptic fixed components on side \(i\) | \(F=[Q_i]\), \(m=1\) | \(H\le180\) |
| Side \(i\) has an elliptic fixed class preserved by \(\sigma_j\), and all of \(E_j\) is vertical for it | \(F=[Q_i]\), \(m\le1\) | \(H\le\eta_i\) |

The high-genus contribution \(171\) is exactly [the horizontal budget, (HE37)–(HE40)](common-pencil-horizontal-exceptional-budget.md). In its mixed application the elliptic side acts nontrivially on the chosen pencil base, while the high-genus side acts trivially. If \(\mathcal G\) is infinite and both elliptic fixed classes have finite \(\mathcal G\)-orbits, the first row applies automatically by (EL18). Finiteness of \(\mathcal G\) alone does not replace the equal-class hypothesis in the first four rows.

Every row supplies a bound \(H\le\overline H\) and a value or upper bound \(m\le\overline m\). Insert these into the preceding horizontal budget:
\[
K_{\overline m,\overline H}=8\overline m+680\overline H,
\qquad
L_{\overline m,\overline H}=12248+12256\overline m+1095480\overline H,
\tag{EL21}
\]
\[
M\le34L_{\overline m,\overline H},
\qquad
G_{\rm occ}\le(1+rK_{\overline m,\overline H})L_{\overline m,\overline H},
\qquad r=\operatorname{lcm}(1,\ldots,20).
\tag{EL22}
\]
Here \(G_{\rm occ}\) denotes the weighted occurrence genus, not the automorphism group. The terminal and whole-path bounds are then (HE26)–(HE36), with those same parameters and the original source constants \(D'_d\). Rechoosing the test pencil changes neither the actual polarization nor its actual allocations. No descent through a horizontal contraction is required.

There remain three distinct limitations.

* An elliptic fixed class not preserved by the other involution is not a common test pencil. For infinite \(\mathcal G\), its infinite class orbit cannot be replaced by a finite invariant average.
* A common elliptic class controls its own endpoint. An arbitrary other endpoint with rational-only fixed locus and horizontal exceptions is not covered by (EL3). The seventh-batch [nontrivial-base construction, (NB3)–(NB4)](common-pencil-nontrivial-base-exceptional-bound.md) realizes \(FC_n=8n^2\) and \(FD_n=32n^2\) by actual smooth individual conic caps with one rational fixed component. Thus nontrivial base action alone provably does not give the missing one-sided bound. That example does not assert that its involution can be paired with the elliptic endpoint on the same K3.
* In the finite-group branch, a nef and big orbit average does not control roots of positive degree or make an indefinite full exceptional union contractible. The seventh-batch [optimized-pencil obstruction, (OP4) and (OP26)](common-pencil-optimized-degree-obstruction.md) goes further: on a fixed K3 with a rational-only fixed locus, actual pairs of single-cap markings have exceptional degree tending to infinity even after minimizing over every common primitive nef pencil. The statement concerns individual cap realizability; the actual joint polarization, matching and smoothing conditions remain unconstructed.

Thus these results enlarge the actual paired subclasses with absolute horizontal degree, while leaving the remaining common-pencil and shared-polarization obstruction explicit. They neither construct a suitable degeneration for every Calabi–Yau threefold nor prove the unrestricted Hodge bound.
