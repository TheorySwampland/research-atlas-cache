# The actual common-point sector has finitely many smooth deformation classes

Date: 2026-10-28 (Asia/Shanghai). Status: seventh-batch synthesis of the retained [full-base theorem](tangent-full-base.md) with established boundedness results. The boundedness inputs below are external theorems, not new claims of this attempt. The new application includes all smooth parameter threefolds \(Y\) satisfying the full retained actual nodal codimension-two common-point kernel package. It does not supply such a kernel for an arbitrary Calabi--Yau threefold.

Eighth-batch continuation: [deformation invariance of the nef-big spectrum](deformation-nef-spectrum.md) proves that this entire bounded parameter sector has bounded saturation under the exact smooth deformation relation. The nonfibered supplied bound \(L^3\le98\), and its \((L^3,c_2L)\) pair, propagate unchanged. Separately, [the transposed-kernel theorem](tangent-source-birational.md) proves birational boundedness of the original sources whenever the supplied \(b\le49\). That source result does not yet give boundedness or deformation finiteness, and does not cover fibered parameters with unbounded supplied \(L^3\).

## The conditional conclusion

Let \(\mathcal C\) denote the exact class in [the specified problem][problem]: smooth connected complex projective threefolds with

\[
K_Y\simeq\mathcal O_Y,
\qquad H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0.
\]

Let \(\mathcal K\subset\mathcal C\) consist of the parameter threefolds \(Y\) to which the full theorem in [full-base duality](tangent-full-base.md#theorem-and-exact-retained-hypotheses) applies. Every hypothesis of that theorem is retained, including the actual ideal-kernel equivalence, nodal source family, codimension-two full maximal-minor scheme, Hessian splitting and deformation bound, canonical-vertex calculation, and the stated upstream quotient-index and branch inputs. This is not a theorem about arbitrary complexes or arbitrary Fourier--Mukai partners.

**Theorem.** The collection \(\mathcal K\) is algebraically bounded: there are finitely many projective families over bases of finite type whose fibers contain every member of \(\mathcal K\), up to ordinary isomorphism. Consequently \(\mathcal K\) meets only finitely many of the specified smooth projective deformation classes.

The original full-base theorem gives, for each \(Y\in\mathcal K\),

\[
Y\text{ is fibered},\qquad\text{or}\qquad
L\in\operatorname{Pic}(Y)\text{ is nef and big with }L^3=2b\le98.
\tag{B1}
\]

The second alternative is a volume bound on a Cartier line bundle on the actual smooth \(Y\). That is enough to apply the boundedness theorem below. It is unnecessary to first replace \(Y\) by its singular ample model and then recover it by an unspecified resolution process.

The accompanying identity

\[
c_2(Y)\cdot L=8b+24
\tag{B2}
\]

gives explicit Hilbert polynomials in Section 4, but is not required for the boundedness implication itself.

## 1. The external boundedness input includes nef and big bundles

[Martinelli--Schreieder--Tasin, Corollary 10][mst], abbreviated MST, applies to projective klt varieties of fixed dimension with numerically trivial canonical class and a nef and big Cartier line bundle of bounded top self-intersection. It concludes algebraic boundedness of the underlying varieties. Smoothness, simple connectedness, an ample polarization, and intermediate-cohomology vanishing are not extra hypotheses of that corollary.

Thus the nonfibered members of \(\mathcal K\) belong to the bounded collection obtained from MST with

\[
n=3,\qquad 0<L^3\le98.
\tag{B3}
\]

This is boundedness, not just birational boundedness.

There is a direct application of MST's Theorem 6 that uses the retained generation statement and makes the relevant adjoint pair visible. The source supplies \(|2L|\) without base points. Choose a general smooth divisor \(D\in|2L|\) by Bertini and put

\[
\Delta=\frac12D.
\]

Then \((Y,\Delta)\) is klt,

\[
K_Y+\Delta\sim_{\mathbb Q}L,
\qquad K_Y+\Delta\text{ is nef and big},
\qquad (K_Y+\Delta)^3=2b.
\tag{B4}
\]

The coefficients form the fixed set \(\{1/2\}\), and \(b\) takes one of the 49 values \(1,\ldots,49\). Apply MST's boundedness theorem for klt pairs with nef-big adjoint divisor separately to these finitely many volumes, then forget the divisor. This proves the same boundedness conclusion without any need for the general effective-generation step in the proof of its Corollary 10.

MST's theorem counts actual models in a finite-type family. Replacing it by a theorem that merely bounds the canonical models would omit precisely the distinction relevant here.

## 2. The fibered branch and the exact deformation relation

[Engel--Filipazzi--Greer--Mauri--Svaldi, Corollaries 1.2 and 8.3][efgms] bound the Calabi--Yau threefolds admitting a nontrivial fibration. Their convention includes the smooth strict threefolds used here. A fibration means a surjective projective morphism with connected fibers to a normal base of dimension one or two, after Stein factorization if necessary.

Their Theorem A gives an intermediate birational-boundedness result. The stronger Corollary 8.3 is the input used in this note. Its proof upgrades boundedness using the relevant relative cone results in dimensions one and two. It is not legitimate to make that upgrade for arbitrary nonfibered birational classes solely from Theorem A.

Combining the bounded fibered family with the bounded family in (B3) proves algebraic boundedness of \(\mathcal K\).

Here is why this gives the exact deformation relation in the input, which requires a smooth connected quasi-projective base and strict Calabi--Yau fibers throughout. Start with the finitely many projective bounding families. Apply finite flattening stratifications and then restrict to the loci where the fibers are smooth. Properness and openness of the smooth locus show that the restriction is a smooth projective morphism. Further finite stratification gives connected smooth quasi-projective bases.

On each such connected base, Hodge numbers of a smooth projective family are constant. If one fiber is in \(\mathcal C\), then all fibers have

\[
h^0(\mathcal O)=1,\qquad h^1(\mathcal O)=h^2(\mathcal O)=0,
\qquad h^0(K)=1.
\]

The topological first Chern class of the relative canonical bundle is a section of the integral cohomology local system, so its vanishing on one fiber implies its vanishing on every fiber of that connected stratum. A nonzero canonical section on any fiber has no zero divisor: a nonempty effective divisor has positive intersection with the square of an ample divisor, whereas a numerically trivial canonical divisor has zero intersection. Hence its canonical bundle is trivial. All fibers of every relevant stratum therefore belong to \(\mathcal C\).

Each of the finitely many strata contributes at most one class for the required smooth projective deformation relation. No singular transition is inserted into this argument, and no claim of finitely many individual complex structures is made.

## 3. All crepant models over the bounded ample model

There is also a precise positive answer to the resolution question for the morphisms that actually occur here.

Let \((W,A)\) be any canonical Gorenstein ample model supplied by a nonfibered member of \(\mathcal K\). Thus

\[
K_W\simeq\mathcal O_W,\qquad A\text{ is ample Cartier},
\qquad A^3=2b\le98,\qquad |2A|\text{ is free}.
\tag{B5}
\]

**Crepant-model corollary.** As \((W,A)\) ranges over these ample models, all smooth projective varieties admitting a crepant birational morphism

\[
g:Z\longrightarrow W
\]

form an algebraically bounded collection. They therefore occupy finitely many smooth projective deformation classes. The same algebraic-boundedness conclusion holds for projective klt crepant models over these \(W\).

Indeed \(g^*A\) is a nef and big Cartier line bundle and

\[
K_Z\equiv0,\qquad (g^*A)^3=A^3\le98.
\tag{B6}
\]

MST's Corollary 10 applies to \(Z\) itself. For smooth \(Z\), crepancy gives \(K_Z\simeq\mathcal O_Z\). Rational singularities of \(W\) give

\[
H^i(Z,\mathcal O_Z)=H^i(W,\mathcal O_W)
=H^i(Y,\mathcal O_Y),
\]

so \(Z\) is also strict. This proof does not require the new \(Z\) to carry the original ideal kernel, a bound on the number of exceptional components, or a simultaneous resolution of a whole family of \(W\)'s.

### Finitely many models over each fixed target

There is a stronger relative assertion. For each fixed \((W,A)\) in (B5), the smooth projective crepant morphisms \(Z\to W\), up to isomorphism over \(W\), form a finite set. Their number is bounded by a constant independent of \(W\) and \(b\in\{1,\ldots,49\}\).

Choose one supplied smooth crepant resolution \(g_0:Y_0\to W\). For a general \(D_W\in|2A|\), its pullback \(D_0=g_0^*D_W\) is smooth and has no \(g_0\)-exceptional prime component. Put \(\Delta_0=D_0/2\). The pair \((Y_0,\Delta_0)\) is klt, its adjoint is nef and big, and its coefficient set and volume are

\[
\{1/2\},\qquad
\operatorname{vol}(K_{Y_0}+\Delta_0)=2b.
\tag{B7}
\]

Two smooth crepant models over \(W\) are isomorphic in codimension one. For clarity, any prime divisor appearing on one such model has discrepancy zero over \(W\). If its valuation were exceptional over the other smooth model, it would have strictly positive discrepancy there, contradicting crepancy. Thus the prime valuations on both models agree. In particular all crepant exceptional valuations already appear among the finitely many exceptional primes of \(Y_0\).

Choose \(D_W\) so that it does not contain any of their centers. On every other smooth crepant \(g:Z\to W\), its pullback has no exceptional prime component and is the strict transform of \(D_0\). Set \(\Delta_Z=g^*D_W/2\). On a common resolution of the two models, the pullbacks of

\[
K_{Y_0}+\Delta_0=g_0^*(K_W+D_W/2),
\qquad K_Z+\Delta_Z=g^*(K_W+D_W/2)
\tag{B8}
\]

agree. Hence \(Y_0\dashrightarrow Z\) is a weak log canonical model of the fixed klt pair \((Y_0,\Delta_0)\): it is a birational contraction, it is adjoint-crepant, the target is klt, and the target adjoint is nef. Klt singularities of the target pair follow from the same discrepancy equality.

[MST, Corollary 5][mst] bounds the number of these weak log canonical models using only dimension, the boundary coefficients, and the adjoint volume. Taking the maximum over the finitely many values in (B7) proves the assertion. This also bounds the markings over the fixed \(W\), since the birational map over \(W\) is determined by the common function field and an isomorphism of the marked models is exactly an isomorphism over \(W\).

### The distinction from arbitrary birational partners

An arbitrary smooth minimal model birational to \(Y_0\) need not admit a morphism to this fixed \(W\). Across a flop outside the contracted face, the transform of \(g_0^*A\) need not remain nef. Such a model need not be a weak log canonical model of the fixed pair in (B7), and (B6) cannot be asserted on it. Neither the preceding corollary nor the uniform relative count proves finiteness of an unrestricted smooth birational class.

Thus relative crepant resolutions and minimal models over the supplied ample target are covered. An arbitrary birational enlargement of the sector still requires its own bounded nef polarization, fibration, or other justified selection theorem.

## 4. An explicit bounded family of canonical ample models

The argument above already bounds the actual smooth threefolds. The retained numerical data also give a concrete Hilbert-scheme presentation of their nonfibered ample models.

Rational singularities of \(W\) and the projection formula identify the Hilbert polynomial of \(A\) with that of \(L\). Riemann--Roch and (B2) give

\[
\chi(W,kA)=\frac b3k^3+
\left(\frac{2b}3+2\right)k.
\tag{B9}
\]

Set \(H=2A\). It is ample and free, with

\[
h^0(W,H)=4b+4\ge8.
\]

By [Gallego--Purnaprajna, Part 2, Theorem 1.4 and its canonical-singularity extension in the appendix][gp], \(3H=6A\) is very ample. The exceptional case of that theorem has \(h^0(H)=4\), so is excluded here. Its application uses the canonical Gorenstein Calabi--Yau and intermediate-cohomology hypotheses of the actual ample model; it is not an assertion for arbitrary singular polarized threefolds.

The resulting embeddings have

\[
\begin{aligned}
\deg_{6A}W&=(6A)^3=432b\le21168,\\
h^0(W,6A)-1&=76b+11\le3735,\\
P_b(n):=\chi(W,6nA)&=72b\,n^3+(4b+12)n,
\qquad 1\le b\le49.
\end{aligned}
\tag{B10}
\]

There are finitely many resulting Hilbert schemes, with bounded ambient dimensions, and their universal families contain all these \((W,6A)\). This is an explicit bounded polarized-model statement. It is logically weaker than the boundedness of all smooth crepant models in Section 3; the latter uses MST rather than an unsupported inference from Hilbert schemes alone.

## 5. Relation to the pinned source and the remaining global problem

The abstract nef-big boundedness bridge was already available in the source. [The pinned general birational-counterexample criterion][source-birational] invokes MST's Corollary 10 directly in its class-boundedness lemma and in the equivalence between a uniform minimum nef-big cube and boundedness inside a fixed birational class. The present note does not reprove or newly discover that external theorem.

The more specialized [pinned common-point polarization note][source-polarization] establishes bounded canonical ample models whenever \(b\) is bounded, and expressly stops short of a statement about all smooth crepant models. The sixth-batch [full-base theorem](tangent-full-base.md) supplies the previously missing universal alternative (B1) within its exact actual-kernel sector. Applying the already established bridge now gives the stronger final conclusion for that entire sector, together with the relative crepant-model corollary.

Accordingly, the remaining global issue is coverage. One would have to prove that every member of the specified class, or at least one member of every required deformation class, lies in this actual sector or another bounded class. No such existence or coverage theorem is proved here. In particular, the inverse of an actual kernel equivalence is not automatically another ideal kernel of the required nodal codimension-two form, and the unrelated source threefold \(X\) is not included merely because its parameter partner \(Y\) is bounded.

The conclusion is nevertheless a deformation-finiteness theorem for the entire retained sector, not merely a bound on the degree of singular models. It eliminates a possible resolution-counting gap within that sector while preserving the unrestricted problem's unresolved status.

## References and verification boundary

[problem]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/input/56-calabi-yau-threefold-deformation-finiteness.md
[mst]: https://arxiv.org/pdf/1610.08932v5
[efgms]: https://arxiv.org/html/2507.00973v1#S8
[gp]: https://arxiv.org/pdf/alg-geom/9703036
[source-birational]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-birational-counterexample.md
[source-polarization]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-polarization-bound.md

- D. Martinelli, S. Schreieder and L. Tasin, *On the number and boundedness of log minimal models of general type*, Ann. Sci. Éc. Norm. Supér. (4) **53** (2020), 1183--1207; arXiv:1610.08932v5. Theorem 6 and Corollary 5 are on printed p. 3; Corollary 10 is on printed p. 4, with its proof on printed p. 24. The theorem statements, the meaning of boundedness, and the general-type adjoint hypothesis were checked directly.
- P. Engel, S. Filipazzi, F. Greer, M. Mauri and R. Svaldi, *Boundedness of some fibered \(K\)-trivial varieties*, arXiv:2507.00973v1, Corollaries 1.2/8.3 and Section 8. The introduction independently identifies MST as the bounded-nef-big-volume input. The stronger boundedness corollary, rather than only the birationally bounded Theorem A, is retained here.
- F. J. Gallego and B. P. Purnaprajna, *Very ampleness and higher syzygies for algebraic surfaces and Calabi--Yau threefolds*, arXiv:alg-geom/9703036v3, Part 2, Theorem 1.4, printed p. 33, and the canonical-singularity extension, printed pp. 42--43. The exceptional numerical condition and extension were checked directly.

The new deduction consists of applying these inputs to the supplied line bundle, preserving the exact smooth deformation relation, and identifying which crepant models inherit the bounded polarization. It does not constitute a fresh audit of the upstream kernel, quotient-index, or branch theorems, whose exact hypothesis package remains unchanged.
