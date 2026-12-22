# Three-connected tangent curves remove the reduced-trace hypothesis

Date: 2026-10-27 (Asia/Shanghai). Status: a new conditional theorem in the actual nodal common-point Fourier–Mukai sector, with a complete proposed proof. It extends the previously recorded bound from reduced exceptional schemes to numerically three-connected geometric generic tangent curves. The deduction is not independently reviewed and does not solve unrestricted CY3 deformation finiteness.


**Sixth-batch continuation.** [Full-base duality](tangent-full-base.md) now proves the same bounded/fibered conclusion for the entire retained actual nodal codimension-two kernel sector, without the numerical three-connectedness hypothesis below. Its new inputs are the universal socle bound four, Lech's multiplicity estimate, and a smooth sectional Clifford argument. This note remains the source of the precise quotient-index and branch package used by that proof.

Seventh-batch continuation: the [natural full-fiber proof](tangent-fiber-base.md) gives the required multiplicity bound directly from the retained canonical-vertex algebra map, and strengthens the large-base geometry to a reduced nodal rational chain. Applying established boundedness results to the resulting volume bound gives [finitely many smooth deformation classes of all retained parameter threefolds](tangent-sector-boundedness.md). The upstream index and branch inputs remain explicit hypotheses.

## Result

Keep the actual setting of the pinned source [common-point source constraint][source]: smooth connected complex projective threefolds X and Y satisfy K_X=K_Y=0 and H^1(O)=H^2(O)=0; an equivalence D^b(Y)≃D^b(X) is given by the ideals of a flat family of connected reduced nodal curves on X, with smooth general member; and a point x∈X lies on every member. Assume that the **full** maximal-minor scheme B⊂Y of the gradient at x has codimension two. No reducedness assumption is made on B.

Let L be the geometric determinant line bundle, b=h^0(B,O_B), Γ=Bl_B Y, and τ:Γ→P² the tangent-direction morphism. Let C be its geometric generic fiber. The pinned source proves that C is connected Gorenstein of genus b+1, and that L is nef and big with

\[
L^3=2b,\qquad c_2(Y)L=8b+24,\qquad h^0(Y,L)=b+2,
\qquad |2L|\text{ free}.
\tag{1}
\]

**Theorem.** If C is numerically three-connected, then either Y admits a nontrivial fibration, or

\[
\boxed{b\le49,\qquad L^3\le98.}
\tag{2}
\]

Here numerical three-connectedness has its usual Gorenstein-curve meaning: for every proper nonzero subcurve C′, the degree of ω_C on C′ exceeds deg ω_{C′} by at least three. Geometric integrality is a sufficient condition. Numerical three-connectedness of C is an additional hypothesis, not a consequence claimed here for arbitrary B.

The new mechanism is to pass from the full trace to the isolated base ideal on the canonical ample model, and then use its equivariant quadratic tangent cone. It avoids assuming that the possibly nonnormal blowup Γ is canonical. The surviving unbounded-width sector must fail numerical three-connectedness, or fall outside the actual nodal codimension-two kernel setting.

The [tangent-normalization continuation](tangent-normalization.md) proves this curve hypothesis when B is generically transversely curvilinear along every support component, with arbitrary local thickness, and more generally when the tangent graph is normal at every horizontal exceptional generic point. It identifies the remaining finite Stein cover and an incidence-degree divisibility constraint.

The third batch supplies two further sufficient conditions: [one curvilinear connected global trace factor](tangent-trace-integrality.md), or [smooth nef-conormal connected supports](tangent-nef-conormal.md). The first criterion forces geometric integrality under residue concentration; it makes no smooth-support or transverse-curvilinearity assumption. The fifth-batch [ribbon-base theorem](tangent-ribbon-base.md) now gives the bounded/fibered alternative whenever each connected reduction of the full exceptional scheme is smooth, with no prescribed normal type or quadratic-jet condition. Its new degree-two argument uses the full ribbon base and sectional genus, so it does not assert numerical three-connectedness in the previously unresolved positive-normal branch.

There is also an unconditional local consequence within this actual setting. If ℓ is concentrated at the residue of one connected trace factor A_0=H^0(B_0,O_{B_0}), and J is the full base ideal at the corresponding canonical-model point, then

\[
\boxed{\operatorname{length}(\mathcal O_{W,p}/J)
\le 1+\dim_\mathbf C\operatorname{Soc}(A_0).}
\tag{3}
\]

This bound uses the actual global sections and cannot be obtained from the local pagoda package alone. If A_0 is curvilinear, the right side is two. Equation (3) is a colength statement; it is not used as a substitute for the discrepancy argument below.

## Retained input and provenance

Every source-unit link in this note is pinned to commit `8fd695b4692cba500887221f9a827c61d0c0cb93`. The source entry, statement, and current status were read. The following deductions are used with their stated hypotheses, without reopening unrelated audits:

1. [Source constraint][source]: (1), H¹(O_B)=0, L|_B=O_B, and the actual Hilbert–Burch sequence.
2. [Trace selection][trace]: the tangent direct image, canonical nonembedding under residue concentration, and the actual trace functional. Its proof of the hyperelliptic conclusion already applies when C is numerically three-connected, without requiring B reduced.
3. [Canonical vertex][vertex]: a crepant contraction φ:Y→W with L=φ* A for an ample Cartier A, the cDV property of every relevant point, and the square-zero dual extension of the trace algebra.
4. [Polarization bound][polarization]: if L is generated then b≤9; otherwise the trace is concentrated at exactly one connected component. The full base locus on W is a single point.
5. [Quotient index][index]: the equivariant Hilbert-polynomial calculation, whose hypotheses are reformulated explicitly below. Its calculation uses the degree-two map, regular involution, e(J)≤2, cDV condition and Hilbert polynomial. It does not use the scheme-theoretic reducedness of B after those inputs have been supplied.
6. [Minimal-image branch bound][branch]: the scroll calculation from an effective even degree-two divisor Δ and a klt subpair. The new proof below supplies those same inputs using a different blowup; its smooth-scroll descent is proved separately.

No withdrawn type-III prime bound, closed-effective-cone Chern–Dickson claim, numerical-semipositivity assertion, or uniform finiteness of all crepant models is used.

## The full base ideal sees the socle

Write R=O_{W,p}/I, where I is the parameter ideal generated by the three gradient minors downstairs. The [canonical-vertex calculation][vertex] gives an exact sequence of finite algebras and modules

\[
0\longrightarrow A_0^*\longrightarrow R\longrightarrow A_0
\longrightarrow0,
\tag{4}
\]

whose kernel K is square zero and is identified with the usual dual A_0-module. The full base ideal J contains I. Let \(\bar J=J/I\subset R\). Actual global sections restrict to ker ℓ, and ℓ is residue evaluation on A_0. Therefore the image of \(\bar J\) in A_0 is exactly its maximal ideal \(\mathfrak n\).

Multiplication by \(\bar J\) on K factors through this maximal ideal. Consequently

\[
\mathfrak n A_0^*=\bar J K\subset \bar J\cap K.
\tag{5}
\]

The induced exact sequence for R/\bar J gives

\[
\operatorname{length}(R/\bar J)
\le 1+\dim_\mathbf C(A_0^*/\mathfrak n A_0^*)
=1+\dim_\mathbf C\operatorname{Soc}(A_0).
\tag{6}
\]

The last identity is ordinary finite-dimensional duality. Since I⊂J, equation (6) is precisely (3). In the three-connected branch [the nonreduced-trace theorem][nonreduced] says every A_i is curvilinear, hence Gorenstein of socle dimension one. This proves the claimed colength-two consequence. It is independent of the degree calculation in the next section.

## A degree-two map without reduced B

It suffices to consider b>9, since otherwise (2) already holds. The polarization result then forces residue concentration. The [trace calculation][trace] gives

\[
\tau_*\beta^*L=O_{P^2}(1)\oplus O_{P^2}^{b-1}\oplus O_{P^2}(-1).
\tag{7}
\]

Thus global sections of L span a b-dimensional hyperplane in H⁰(C,ω_C), which has dimension b+1. The trace obstruction makes ω_C non-very-ample. Under numerical three-connectedness, C is honestly hyperelliptic by Catanese–Franciosi–Hulek–Reid, Theorem 3.6 and Remark 3.8 [CFHR]. Its canonical system is the pullback of the complete degree-b system on P¹ under a finite flat double cover.

The b-dimensional subsystem from H⁰(Y,L) has a base point: its sections vanish at the reduced support of the concentrated factor D_0⊂C∩Exc(β). A codimension-one subsystem of H⁰(P¹,O(b)) with a base point is exactly H⁰(P¹,O(b)(−q)). Its moving map has degree one for b≥2. Therefore the restricted rational |L|-map has degree two on C.

The ratios of the three minor sections recover τ. Hence equality under |L| already forces equality of the tangent direction, and the global rational map

\[
\psi:W\dashrightarrow Z\subset P^{b+1}
\]

has generic degree two. This argument does not use normality of Γ.

The unique base point of |A| is p. Three general sections compute its Hilbert–Samuel base multiplicity e(J), while their remaining intersection consists of two preimages of each point in a general complementary linear section of Z. Hence

\[
2b=A^3=2\deg Z+e(J).
\tag{8}
\]

The nondegenerate threefold Z⊂P^{b+1} has degree at least b−1. Also e(J)>0 and (8) makes it even. Thus

\[
\boxed{e(J)=2,\qquad \deg Z=b-1.}
\tag{9}
\]

This is the minimal-degree image conclusion without reducedness. It follows from degree positivity, rather than trying to identify b_0 with one.

## The involution acts on the ample model

The quadratic function-field extension supplies a birational involution σ of Y. A birational selfmap of a smooth projective K-trivial variety is an isomorphism in codimension one. One direct proof takes a smooth graph resolution: the pullbacks of the one-dimensional space of holomorphic volume forms agree up to a scalar, and their divisors have exactly the exceptional divisors of each projection, with positive coefficients. The exceptional supports therefore agree.

Since σ fixes the rational map |L|, the strict transform of a general divisor in |L| is the same divisor. Thus σ*L≃L under this codimension-one identification. It acts on H⁰(Y,mL) for every m by identifying sections as rational sections with effective divisors. The action descends to

\[
W=\operatorname{Proj}\bigoplus_{m\ge0}H^0(Y,mL)
\tag{10}
\]

as a regular involution. This supplies the missing regularity without invoking pluricanonical invariance on a possibly nonnormal Γ.

The action on H⁰(W,A) is scalar because its projectivization fixes ψ; choose the linearization making every section invariant. The unique base point p is fixed. Let T=W/⟨σ⟩, with reflexive descended polarization F, so q*(2F)=2A. The quotient is birational to the minimal-degree Z and hence rational. Rational singularities of the quotient and equivariant Serre duality force σ to act by −1 on H⁰(W,ω_W).

## The quotient-index dichotomy needs only the retained data

For clarity, the part of [the quotient-index proof][index] that is reused can be stated independently of B:

**Index lemma.** Suppose W is a normal canonical Gorenstein projective K-trivial threefold with the cohomology inherited from a smooth strict crepant source; A is ample Cartier, |2A| is free, |A| has one cDV base point p with e(J)≤2; the dimensions are

\[
h^0(W,mA)=\frac b3m^3+\left(\frac{2b}3+2\right)m\quad(m>0);
\tag{11}
\]

and a regular involution fixes |A| with rational quotient. Then either b≤9, or the fiber character of A_p is negative and the equivariant germ has the form

\[
W:\quad t^2+f(x,y,z)=0,\qquad
\sigma(x,y,z,t)=(-x,-y,-z,t),\qquad f(-x,-y,-z)=f(x,y,z).
\tag{12}
\]

The fixed scheme in (12) has length two.

Here is the precise dependence of that lemma. Outside p, an invariant section of A is nonzero, so its stabilizer character is positive. If it is positive at p also, F descends as Cartier. If it is negative, p is isolated in the fixed support. At a singular cDV point, the negative canonical character and isolated fixed support force three negative and one positive tangent directions. All sections of A are odd in the three negative directions, so J⊂(x,y,z); monotonicity of multiplicity and e(J)≤2 force the fixed scheme length to equal two. Equivariant preparation gives (12).

For completeness, write k=0 in the Cartier case, k=1 for a hypothetical smooth negative-character fixed point, and k=2 in the singular negative-character case. The singular equivariant Riemann–Roch calculation of [index] gives

\[
\chi(T,O_T(mF))=
\frac b6m^3+\left(\frac b2+\frac k8\right)m^2
+\left(\frac b3+1\right)m+1-
\frac k8\mathbf1_{m\text{ odd}}.
\tag{13}
\]

In particular h⁰(T,ω_T(2F))=1−k/2, excluding k=1. For k=0, a nonzero section of ω_T(2F) and the symmetry of (13) give ω_T≃O_T(−2F): its cokernel has identically zero ample Hilbert polynomial. Thus T is canonical Gorenstein Fano with (−K_T)³=8b≤72, so b≤9. This is exactly the Cartier branch of the pinned proof. No reducedness of B is an input in these steps.

All hypotheses have been supplied by (1), (9), (10), and [vertex]. Hence when b>9 we are in (12).

## The normal quadratic blowup and its exact charge

Let R=O_{W,p} and m its maximal ideal. The cDV hypersurface has multiplicity e(m)=2. Since J⊂m and e(J)=e(m)=2, Rees' multiplicity theorem gives

\[
\overline J=m.
\tag{14}
\]

The ring is formally equidimensional, as required: its completion is a three-dimensional normal hypersurface. The criterion is recalled in Sarkar [Rees], Introduction, citing Rees' original 1961 paper. A maximal ideal is integrally closed; otherwise a unit integral over it would satisfy an impossible monic equation modulo m.

The quadratic part of (12) has rank at least two. Indeed, if it had rank one, then f would start in degree at least four: f is even and has no quadratic part. A general surface section would have rank-one quadratic part and no residual cubic after completing its square. It cannot be Du Val. In the ADE equation list every rank-one Du Val equation has a nonzero cubic in the variables transverse to the square: the D and E cases; the A case has quadratic rank at least two. See Reid [ADE]. Thus the projectivized quadratic tangent cone

\[
Q=\{t^2+f_2(x,y,z)=0\}\subset P^3
\tag{15}
\]

is a **reduced connected quadric**. It may be reducible or singular.

Now blow up the ordinary maximal ideal:

\[
\gamma:\Omega=\operatorname{Bl}_p W\longrightarrow W,
\qquad E=\gamma^{-1}(p).
\tag{16}
\]

Near p, Ω is the strict transform of the multiplicity-two hypersurface in the blowup of its smooth four-dimensional ambient space. It is a hypersurface and hence S₂. At each generic point of E, the reduced quadratic equation (15) is smooth, so Ω is regular there. Away from E it is the normal W. Serre's criterion therefore makes Ω normal. In particular this ordinary blowup is already the normalized blowup of m, and (14) makes it the normalized blowup of J as well. The tautological ideals agree on Ω:

\[
J O_\Omega=mO_\Omega=O_\Omega(-E).
\tag{17}
\]

Thus M=γ*A−E is globally generated and resolves ψ. Adjunction in the smooth ambient blowup gives the exact equality of canonical divisors defined by the volume form

\[
\boxed{K_\Omega=E.}
\tag{18}
\]

The coefficient is 3−2=1. No claim that Ω itself has canonical singularities is required. The exceptional Cartier divisor is the reduced quadric Q with O_E(E)=O_Q(−1), so

\[
E^3=2,\qquad M^2E=2,\qquad M^3=2b-2.
\tag{19}
\]

All mixed intersections containing γ*A and E vanish because E maps to a point. This is the exact canonical charge that a colength estimate alone would not justify.

## The degree-two branch package

Take the Stein factorization

\[
\Omega\xrightarrow{\rho}D\xrightarrow{\pi}Z,
\tag{20}
\]

where D is normal, ρ is birational and π has degree two. Put E_D=ρ_*E and Δ=π_*E_D. The volume form shows that E_D represents K_D and is invariant under the quadratic involution. Finite norm therefore gives

\[
\pi^*\Delta=2E_D,\qquad H^2\Delta=2.
\tag{21}
\]

Writing the anti-invariant trace summand as O_Z(−Q_0), normality gives a reduced branch divisor R_br∼2Q_0. Hurwitz and (21) give

\[
R_{\rm br}\sim-2K_Z+\Delta,\qquad
[\Delta]=2[K_Z+Q_0]\ \text{in }\operatorname{Cl}(Z).
\tag{22}
\]

The subpair

\[
\left(Z,\frac{R_{\rm br}-\Delta}{2}\right)
\tag{23}
\]

is klt. Here is a proof that does not assume Ω canonical. Its finite pullback is (D,−E_D), whose log canonical divisor is zero for the chosen volume form. For every divisorial valuation w of the common function field, properness gives a center on the smooth projective Y. Since the volume form has no zeros on Y, its order at w is the nonnegative discrepancy a(w,Y). Therefore

\[
A_{(D,-E_D)}(w)=1+a(w,Y)\ge1.
\tag{24}
\]

The finite-cover discrepancy formula divides this by a ramification index at most two; every discrepancy of (23) is consequently positive. This recovers precisely the subpair hypothesis used by [branch].

## Completion of the branch bound

The classification of minimal-degree threefolds leaves projective space, a quadric, a cone over the Veronese surface, and rational normal scrolls with possible vertices. The first three have degree at most four and hence b≤5.

The scroll estimates in [branch] require only (21)–(23), and carry over as follows. Write H for the hyperplane and F for a ruling plane.

| Image | Consequence of the retained branch package |
| --- | --- |
| Smooth S(a,c,d), 1≤a≤c≤d | If Δ∼pH+(2−p(a+c+d))F is effective, then p(a+c)≤2. Its class is even, so p=0 and Δ∈|2F|. This gives a fibration, as proved immediately below. |
| Point vertex S(0,a,c), 1≤a≤c, horizontal alternative | Effectivity and parity leave a=1 and Δ∈|2H−2cF|. Reducedness of R_br forces c≤3, hence b≤5. |
| Point vertex S(0,a,c), vertical alternative, a≤6 | R_br∈|6H+(6−2a−2c)F|. Reducedness forces c≤3a+6, hence b≤31. |
| Point vertex S(0,a,c), vertical alternative, a>6 | The transverse weights (1,1) and (1,2) in (23) force c≥2a−6 and c≤3a/2+3. Thus a≤18, c≤30 and b=a+c+1≤49. |
| Line vertex S(0,0,c)≃P(1,1,c,c) | Δ∈|2P| and R_br∈|(4c+6)P|. If c>6, the first transverse quotient valuation has discrepancy at most 2/c−(6/c−2/c)/2=0. Thus c≤6 and b≤7. |

For the new smooth-scroll descent, observe that M|_E=O_Q(1) is ample. Since M is generated, each exceptional surface maps finitely to its image under Ω→Z; no exceptional component is lost as a lower-dimensional image. The effectivity and equality Δ∈|2F| force every such image into one of finitely many ruling planes. The quadric E is connected, while distinct ruling planes of a smooth scroll are disjoint. Therefore the composite E→Z→P¹ is constant. The morphism Ω→P¹ is consequently constant on every fiber of γ, and descends to the normal W. Composing with Y→W and taking Stein factorization gives a nontrivial fibration of Y.

Every remaining scroll case satisfies b≤49. This completes the proposed proof of (2).

## Relation to the arbitrary-width pagoda

The earlier local pagoda example has trace A_n=C[t]/(t^n) and permits arbitrary n under the local Hessian, normal-bundle, cDV and dual-extension constraints. It does not carry the entire global ideal-kernel package. The present theorem does not contradict that example: the actual full |A|-system supplies the radical directions in (5), the actual tangent direct image supplies the canonical hyperplane in (7), and the regular involution forces the even cDV equation (12).

In particular, no claim is made that arbitrary curvilinear local length is universally bounded. The new conclusion is that arbitrary local width cannot survive **simultaneously** with the actual global kernel, the nonfibered target, and numerical three-connectedness of the geometric generic tangent curve.

The remaining unbounded common-point possibility is now more specific: the geometric generic tangent curve must fail numerical three-connectedness. There can then be a proper subcurve C′ with

\[
\deg(\omega_C|_{C'})-\deg\omega_{C'}\le2.
\tag{25}
\]

Controlling that subcurve from the fixed source and the spherical bundle is the next global step. Neither arbitrary Fourier–Mukai kernels, divisorial rank drop, nor the number of smooth crepant models is settled by this theorem.

## Reference

[source]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-source-constraint.md
[trace]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-trace-selection.md
[vertex]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-canonical-vertex.md
[polarization]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-polarization-bound.md
[index]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-quotient-index.md
[branch]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-minimal-image-branch.md
[nonreduced]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-nonreduced-trace.md

- [CFHR] F. Catanese, M. Franciosi, K. Hulek and M. Reid, *Embeddings of curves and surfaces*, Theorem 3.6 and Remark 3.8; [author-hosted manuscript](https://people.dm.unipi.it/franciosi/lavori/embeddings.pdf). Used only for the stated numerically three-connected Gorenstein curve.
- [Rees] D. Rees, *a-transforms of local rings and a theorem on multiplicities of ideals*, Proc. Cambridge Philos. Soc. 57 (1961), 8–17. The precise formally equidimensional criterion is restated in P. Sarkar, *Rees' theorem for filtrations, multiplicity function and reduction criteria*, [arXiv:1704.07643v7, Introduction](https://arxiv.org/pdf/1704.07643v7).
- [ADE] M. Reid, *The Du Val singularities A_n, D_n, E_6, E_7, E_8*, [author-hosted equation list](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf). Used for the elementary quadratic-rank/cubic-jet exclusion.
- Y. Prokhorov, *On birational involutions of P³*, [arXiv:1206.4985v2, Theorem 2.5.1](https://arxiv.org/pdf/1206.4985v2), for the minimal-degree classification. The source branch note also supplies its scroll divisor-class and finite-cover discrepancy references.

## Validation scope

The new argument checks the specific hypotheses needed to carry the existing quotient-index and branch calculations across nonreduced B. The full base-ideal colength calculation, the minimal-degree calculation, the volume-form regularization, the reduced-quadratic blowup, and its canonical charge are provided above. No numerical experiment is used as proof, and no broad independent audit of inherited results is claimed.
