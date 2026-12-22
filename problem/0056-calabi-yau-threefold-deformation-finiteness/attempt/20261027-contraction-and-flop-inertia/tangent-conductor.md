# Conductor degree and a quadratic Stein selector

Date: 2026-10-28 (Asia/Shanghai). Status: new deductions in the actual nodal common-point kernel setting. The local conductor budget is unrestricted within that setting. A new global selector bounds the Stein degree by two when just one global trace factor is curvilinear. The statements below are proposed proofs, not an independently reviewed solution of CY3 deformation finiteness.

Third-batch continuation: [trace integrality](tangent-trace-integrality.md) closes the one-curvilinear-factor remainder identified here. Under residue concentration it excludes the connecting-length-one-or-two branch and then forces d=1. Consequently a single such global trace factor suffices for the bounded/fibered polarization alternative. The no-curvilinear-factor branch remains open beyond the separate [nef-conormal support theorem](tangent-nef-conormal.md).

## Result

Retain the actual ideal-kernel equivalence, full codimension-two local complete intersection B⊂Y, and tangent graph from the published [normalization note][previous]. Write

\[
\Gamma=\operatorname{Bl}_B Y\xrightarrow{\tau}P^2,
\qquad \Gamma^\nu\longrightarrow S\longrightarrow P^2,
\qquad d=\deg(S/P^2).
\tag{1}
\]

The geometric generic tangent curve C has d irreducible components, and its normalization is the disjoint union of d smooth curves of one common genus g. Set b=h⁰(O_B), so p_a(C)=b+1.

There are three new conclusions.

1. Every normalization component has genus g≥2. The exceptional multiplicity, conductor, and canonical discrepancy have exact degree budgets recorded in (7)–(10). In particular the old incidence divisibility extends across a nonnormal exceptional divisor after inserting its normalization residue degree.
2. **If one connected trace factor A_i=H⁰(B_i,O_{B_i}) is curvilinear, then d≤2.** No numerical three-connectedness assumption is used. The distinction between this global trace hypothesis and transverse local curvilinearity is preserved.
3. In that branch, if the corresponding canonical-divisor factor has only one geometric point on the normalization of C, then d=1. The previous theorem then gives the bounded/fibered alternative. Any still-unbounded nonfibered branch with a curvilinear trace factor must therefore have an actual double Stein cover and exactly two geometric tangent components.

The proof of the quadratic selector uses the actual A_i-linear dual extension on the tangent canonical divisor, not the weaker local cDV Artin package. It is therefore additional information beyond an arbitrary plane complete-intersection ideal.

## The generic pencil at a horizontal exceptional divisor

For an irreducible support component D⊂B_red, put k=C(D), and take the completed transverse regular local ring k[[a,t]]. Since the full B is a codimension-two regular immersion, its ideal is an m-primary complete intersection

\[
I=(f,g)\subset k[[a,t]].
\tag{2}
\]

The original exceptional surface F_D has rational function field k(s), where s is its projective-line coordinate. At its generic point the tangent blowup is the one-dimensional generic-pencil ring

\[
k(s)[[a,t]]/(g-sf).
\tag{3}
\]

The generic member is reduced in characteristic zero. One way to see this is to regard f,g as a finite map of formal surface germs; a generic line in the target has a reduced inverse image. Equivalently, after resolving the pencil the general member meets the dicritical exceptional divisors transversely.

Let E_{D,j} be the prime divisors of Γ^ν above F_D. Write

\[
q_{D,j}=[C(E_{D,j}):C(F_D)],\qquad
e_{D,j}=\operatorname{ord}_{E_{D,j}}I,
\qquad a_{D,j}=a(E_{D,j},Y).
\tag{4}
\]

Here a is the canonical discrepancy, so its log discrepancy is a+1. Every E_{D,j} is exceptional over the smooth Y with center a curve; therefore a_{D,j} is an integer at least one. The q_{D,j} are residue degrees of the generic-pencil normalization; they are not silently replaced by one.

Let c_{D,j} be the exponent of the conductor on this normalization branch. The local duality identity for the normalization of a Gorenstein scheme says

\[
K_{\Gamma^\nu}=\nu^*K_\Gamma-\mathfrak C.
\tag{5}
\]

Only its codimension-one meaning is needed. It follows directly from finite duality: Hom(O_{Γ^ν},ω_Γ) is the conductor times the pullback of the invertible ω_Γ. The tangent graph satisfies K_Γ=F, whereas the volume form pulled back from smooth Y has coefficient a_{D,j} on E_{D,j}. Thus

\[
\boxed{c_{D,j}=e_{D,j}-a_{D,j}\ge0,
\qquad a_{D,j}\ge1.}
\tag{6}
\]

If m_D=length(k[[a,t]]/I) is the generic multiplicity of B along D, finite pushforward of the Cartier exceptional cycle gives

\[
\boxed{\sum_j e_{D,j}q_{D,j}=m_D.}
\tag{7}
\]

Indeed the exceptional Cartier divisor of Bl_I has multiplicity m_D on the underlying P¹ over the residue field, while its normalized pullback has coefficients e_{D,j}. This also gives a direct proof of (7) without a normality assumption on the original blowup.

## The global degree budget

As in [the previous note][previous], define the incidence degree

\[
r_D=\deg(\omega_B^{-1}|_{\widetilde D}),\qquad
\widetilde D\simeq P^1.
\]

Only r_D>0 contributes over the generic point of P². The normalized exceptional divisor E_{D,j} has degree

\[
h_{D,j}=r_Dq_{D,j}
\]

over P². Since its map to P² factors through S, the correct nonnormal extension of the old gcd test is

\[
\boxed{d\mid h_{D,j}=r_Dq_{D,j}.}
\tag{8}
\]

No normality of Γ along F_D is assumed. If q_{D,j}=1 this reduces to the previous test. Taking the gcd of any nonempty collection of the h_{D,j} still gives a valid bound on d.

Let δ be the total delta invariant of the geometric generic C. Applying adjunction on the smooth locus of Γ^ν, which contains its generic fiber, and then using (6) gives

\[
\boxed{
\begin{aligned}
2b&=\sum_{D,j}e_{D,j}h_{D,j},\\
2d(g-1)&=\sum_{D,j}a_{D,j}h_{D,j},\\
2\delta&=\sum_{D,j}c_{D,j}h_{D,j},\\
b&=d(g-1)+\delta.
\end{aligned}}
\tag{9}
\]

The first equality is the degree of the exceptional canonical divisor F∩C. It also follows from (7) and −deg ω_B=2b. The second is the degree of the pulled-back holomorphic volume form on the normalized generic fiber. The third is the Gorenstein conductor degree formula, and the fourth follows either by subtraction or the normalization sequence of C.

Some horizontal exceptional divisor exists, because F∩C has degree 2b>0. Every a_{D,j} in the second sum is positive, so

\[
\boxed{g\ge2.}
\tag{10}
\]

The components are conjugate under the generic field extension, so their genera agree. This excludes rational or elliptic normalization components in the actual residual tangent branch. It does not give a universal upper bound for g or d.

## Generic tangent singularities are planar pencil singularities

The next lemma makes explicit a local feature of the actual gradient that is needed for the trace selector.

**Lemma.** Over the geometric generic point of P², every point of F∩C is a planar singularity of C. At a point lying above a general point of D, the multiplicity of C is the minimum order of the two-generator transverse ideal I in (2).

**Proof.** A horizontal F_D has r_D>0. Its gradient line defines a nonconstant map j_D:\widetilde D→(P²)^∨. A general hyperplane section of this curve consists of simple points, avoiding the finitely many singular or ramification points. In characteristic zero the first equation of a generic section of the rank-two gradient bundle therefore has a nonzero derivative along D. Its zero set is a smooth transverse surface in the smooth Y.

On that surface, the second equation is the general linear combination g−sf of the two transverse generators, up to changes of regular parameters and multiplication by units. The coefficient s is the generic coordinate of the projective-line fiber of F_D→D, so cancellation of all lowest-degree terms is a proper condition and does not occur generically. The curve is planar and has multiplicity min{ord f,ord g}. Substituting the first equation changes higher normal-order terms but not this generic initial-order statement.

Vertical exceptional components and exceptional loci over finitely many support points do not meet the generic fiber. Outside F the tangent graph agrees with smooth Y, and generic smoothness applies. ∎

It is essential here that C is the **generic pencil** supplied by the actual tangent map. For an arbitrary chosen generator of a fixed complete-intersection ideal, its order can be larger than the minimum order of the ideal.

## One curvilinear trace factor forces d≤2

Write B=\coprod B_i and A_i=H⁰(B_i,O_{B_i}). Let D_i be the corresponding factor of F∩C. Over the geometric generic field \(\mathbf K\), the actual [trace-selection construction][trace], equation (22), gives an A_i-linear exact sequence

\[
0\longrightarrow A_i\otimes\mathbf K
\longrightarrow R_i:=H^0(D_i,O_{D_i})
\longrightarrow A_i^*\otimes\mathbf K
\longrightarrow0.
\tag{11}
\]

The left arrow is an algebra inclusion. This is the tangent-divisor algebra; it should not be confused with the different quotient algebra on the canonical ample model.

**Theorem.** If, for at least one i,

\[
A_i\simeq C[z]/(z^n),\qquad n\ge1,
\tag{12}
\]

then d≤2.

**Proof.** Write A=\mathbf K[z]/(z^n). The dual A* is isomorphic to A as an A-module. Consequently (11) splits as an A-module sequence and R_i is free of rank two over A.

Decompose R_i into its local factors over the algebraically closed \mathbf K. Each is a projective direct summand of a free A-module, hence is free over the local ring A. The ranks add to two. There are only two possibilities.

**Two rank-one local factors.** Each factor is A itself as an A-algebra: its unit generates modulo the maximal ideal of A, so Nakayama and equality of ranks make A→R_{i,j} an isomorphism. Both local Artin algebras are curvilinear. By the planar-pencil lemma, their transverse ideals contain a linear initial form and the generic C is smooth at each of these points. The normalization therefore has exactly two points above D_i.

**One rank-two local factor.** Choose u lifting a generator of R_i/(z) as a length-two local \mathbf K-algebra. Nakayama gives an A-basis 1,u, so

\[
R_i\simeq
\mathbf K[[z,u]]/(z^n,\ u^2+\alpha(z)u+\beta(z)).
\tag{13}
\]

If this algebra has embedding dimension one, the preceding linear-initial-form argument makes C smooth at its support. Otherwise z,u are minimal embedding coordinates, and the relation monic in u has a nonzero quadratic initial part. The transverse complete-intersection ideal therefore has order at most two. The generic planar-pencil lemma makes C have multiplicity at most two. A reduced plane curve of multiplicity at most two has at most two normalization branches at that point.

In either case the set of points of the normalization lying above D_i has cardinality at most two. This nonempty finite set is defined over the original generic field K=C(P²), since B_i is fixed over C. The Galois action on the d geometric components of the normalized generic fiber is transitive. Therefore the set meets every component, with the same number of points on each. Its cardinality is a positive multiple of d. Hence d≤2. ∎

The argument requires one curvilinear global trace factor, not all factors, and does not assume that any transverse ideal itself is curvilinear. In particular it can apply to the new nonnormal two-generator sector left by the preceding batch.

**Corollary.** Under (12), if the normalization has a single geometric point above D_i, then d=1. Thus C is geometrically integral and the already proved bounded/fibered alternative applies. If d=2 remains, the normalization must have exactly two points above every curvilinear trace factor.

For example, a single-support unibranch generic plane pencil can satisfy this selector even though the original tangent blowup is nonnormal. This is a criterion on the actual D_i; a chartwise cusp by itself is not asserted to determine the entire global factor.

There is a precise geometric form of the surviving d=2 obstruction. Write C=C₁∪C₂. The two components are conjugate and have the same arithmetic genus p, with p≥g≥2. Local planarity makes their intersection length k the numerical connectedness defect:

\[
\deg(\omega_C|_{C_1})-\deg\omega_{C_1}=k.
\tag{14}
\]

Consequently failure of numerical three-connectedness is exactly

\[
\boxed{k\in\{1,2\},\qquad b=2p+k-2.}
\tag{15}
\]

The last formula follows from 0→O_C→O_{C₁}⊕O_{C₂}→O_{C₁∩C₂}→0. Thus the residual is a pair of conjugate positive-genus components joined in total scheme length one or two. If every trace factor is curvilinear, every generic tangent singularity has multiplicity at most two by the same proof; the connecting singularities are then ordinary nodes or, for one length-two contact, an ordinary tangency of two smooth branches. This remains compatible with arbitrary component genus, so it does not itself bound b.

## What the unrestricted local pencil still allows

For comparison, take I=(a^p,t^q). Let r=gcd(p,q). There is one normalized dicritical divisor, with

\[
q_1=r,\qquad e_1=\frac{pq}{r},\qquad
a_1=\frac{p+q}{r}-1,\qquad
c_1=\frac{pq-p-q+r}{r}.
\tag{16}
\]

These formulas follow from the primitive valuation weights (q/r,p/r), the residue of t^{q/r}/a^{p/r}, and the canonical Jacobian. They satisfy e_1q_1=pq and c_1=e_1−a_1 exactly.

When p=q=n, the generic pencil has n geometric smooth branches, the original blowup is nonnormal for n>1, and q_1=n is unbounded. Thus no universal bound on the normalization residue degree follows from the m-primary two-generator complete-intersection condition alone. When p=1, the conductor vanishes and the prior transverse-curvilinear criterion is recovered.

This local example does not satisfy all the global kernel constraints automatically. In the elementary compact-support model inside Tot(O_{P¹}(−1)²), the thickening (a^p,t^q) has

\[
O_B\text{ with associated summands }O_{P^1}(i+j),
\quad 0\le i<p,\ 0\le j<q,
\]

and split N_B=O_B(−p)\oplus O_B(−q). It gives b=pq(p+q)/2, but h⁰(N_B) is already five at (p,q)=(2,3), violating the actual h⁰(N_B)≤3 condition. The case (2,2) has b=8 and h⁰(N_B)=2. This calculation is a scope check on the illustrative split model, not an actual Fourier–Mukai construction or a classification of all thickenings.

## Remaining target

At the end of the second batch, the remaining common-point branch divided into the following two cases. Case 1 is now closed by the third-batch trace-integrality note linked above; case 2 retains its stated obstruction.

1. **At least one trace factor is curvilinear.** Then d=2 is the only unresolved Stein degree, the two normalization components have common genus at least two, and failure of numerical three-connectedness remains the necessary obstruction. The exact trace algebra and its two normalization points can be used in a subsequent conductor-gluing argument.
2. **No trace factor is curvilinear.** The corrected degrees r_Dq_{D,j}, rather than r_D alone, control d. The new conductor and discrepancy budget still applies, but no universal upper bound for the q_{D,j} has been proved. Here the full Hessian splitting and h⁰(N_B)≤3 remain essential global restrictions absent from the raw local pencil.

No conclusion here identifies every two-generator transverse ideal with a monomial one. No claim is made that the displayed local examples globalize to a proper source family, an equivalence, or infinitely many CY3 deformation classes. The new selector and budgets are reductions of the actual remaining branch, not a solution of the universal proposition.

## Reference

[previous]: https://github.com/TheorySwampland/research-atlas-cache/blob/c2250b3abc2742a544f30f08be5a034016e9accd/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/tangent-normalization.md
[trace]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-trace-selection.md

The local normalization/conductor identity is proved from finite duality in (5)–(6). For the surrounding published two-dimensional Rees-valuation theory, see W. Heinzer and M.-K. Kim, *Complete ideals and multiplicities in two-dimensional regular local rings*, Journal of Algebra 377 (2013), 250–268, [doi:10.1016/j.jalgebra.2012.11.014](https://doi.org/10.1016/j.jalgebra.2012.11.014). The exact multiplicity and discrepancy formulas used here are derived above rather than imported from an unstated general theorem.

## Validation scope

The square-zero quotient package on the canonical model and the tangent-divisor extension (11) are kept distinct. The trace selector uses only (11). The argument explicitly supplies generic local planarity and generic-pencil order before using an Artin quadratic relation to bound branch count. The illustrative split-thickening section counts were computed directly as sums of h⁰(P¹,O(k)); they are not used to prove the global selector. No unchanged source calculation was reaudited.
