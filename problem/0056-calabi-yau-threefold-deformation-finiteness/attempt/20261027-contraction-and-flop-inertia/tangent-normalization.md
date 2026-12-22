# The Stein degree detects the remaining nonnormal tangent branch

Date: 2026-10-27 (Asia/Shanghai). Status: a focused continuation of the [three-connected tangent-curve theorem](tangent-curve-polarization.md). The deductions below use the actual common-point kernel setting and preserve all of its hypotheses. No correction to the main theorem is needed. The new deductions await independent review.


**Sixth-batch continuation.** [Rational support trees](tangent-rational-tree.md) shows that one geometrically unibranch horizontal pencil already forces Stein degree one under residue concentration; one generically curvilinear support component is enough. The [full-base theorem](tangent-full-base.md) now proves the bounded/fibered conclusion without even that local condition, under the full actual kernel package.

## Setting

Retain the actual nodal ideal-kernel equivalence, full codimension-two degeneracy curve B⊂Y, and tangent graph

\[
\beta:\Gamma=\operatorname{Bl}_B Y\longrightarrow Y,
\qquad \tau:\Gamma\longrightarrow P^2.
\tag{1}
\]

The pinned [trace-selection proof][trace] supplies: Γ is integral and Gorenstein, τ is dominant and projective, τ_*O_Γ=O_{P²}, its geometric generic fiber C is a connected Gorenstein curve, and its exceptional Cartier divisor F has the incidence presentation

\[
0\longrightarrow\omega_B\boxtimes O_{P^2}(-1)
\longrightarrow O_{B\times P^2}
\longrightarrow O_F\longrightarrow0.
\tag{2}
\]

It also supplies H¹(O_B)=0 and global generation of ω_B^{-1}. The full B is a codimension-two regular immersion in Y: in [the source constraint][source], “The full exceptional scheme,” equations (9)–(13), nodality excludes rank-zero gradient points, and a rank-one local normal form makes the full minor ideal (a,b′). The codimension-two hypothesis in the smooth Y makes these two generators a regular sequence. This uses the actual nodal setting, not a claim that all determinantal schemes are local complete intersections.

The [preceding continuation](tangent-curve-polarization.md) proves

\[
C\text{ numerically three-connected}
\quad\Longrightarrow\quad
Y\text{ fibered, or }b\le49,\ L^3\le98.
\tag{3}
\]

Here b=h⁰(O_B), and all the actual-kernel hypotheses of (3) remain in force. The purpose below is to identify new sufficient conditions for its curve hypothesis and a precise remaining obstruction.

## The finite Stein cover

Normalize Γ, and take the Stein factorization

\[
\Gamma^\nu\xrightarrow{g}S\xrightarrow{f}P^2,
\qquad d=\deg f.
\tag{4}
\]

The surface S is normal and f is finite. Equivalently, if K=C(P²), then C(S) is the algebraic closure K′ of K inside C(Y), and d=[K′:K].

**Lemma 1.** The geometric generic fiber C has exactly d irreducible components. In particular,

\[
d=1\quad\Longrightarrow\quad C\text{ geometrically integral}
\quad\Longrightarrow\quad C\text{ numerically three-connected}.
\tag{5}
\]

**Proof.** The singular locus of the normal threefold Γ^ν has dimension at most one, so cannot dominate P². Characteristic-zero generic smoothness then makes its generic fiber smooth. This fiber is the normalization of the integral generic fiber of Γ. Over an algebraic closure of K it is a disjoint union of d smooth connected curves, one for each embedding of K′; these are exactly the normalizations of the geometric components of C. Geometric reducedness holds in characteristic zero. An integral Gorenstein curve has no proper nonzero subcurve in the numerical-connectedness test. This proves (5). ∎

Thus any remaining failure of the curve hypothesis in (3) necessarily has d≥2. A nonnormal curve alone is not enough: a geometrically integral singular C still satisfies (3).

## Generic transverse curvilinearity is sufficient

For an irreducible component D of B_red, consider the two-dimensional regular local ring of Y at the generic point of D. Say that B is **generically transversely curvilinear along D** if the Artin quotient by I_B has embedding dimension at most one over C(D). In completed transverse regular parameters this is exactly

\[
I_B=(a,t^n)\subset C(D)[[a,t]],\qquad n\ge1.
\tag{6}
\]

This concerns the transverse local scheme of B in Y. It is different from the global trace-algebra statement H⁰(B_i,O_{B_i})≃C[t]/(t^{b_i}). Neither statement is silently substituted for the other.

**Lemma 2.** If (6) holds along every irreducible component of B_red, then C is smooth and geometrically connected. Therefore the conclusion (3) holds, with no bound on the exponents n in (6).

**Proof.** The blowup of (a,t^n) has a smooth chart a=t^n r and a hypersurface chart

\[
as=t^n.
\tag{7}
\]

For n=1 both are smooth. For n≥2 the latter is normal: its transverse surface singularity is A_{n−1}. Spreading over the support curve gives a singular locus of dimension at most one. In particular the ambient Γ is normal, hence regular, at the generic point of every exceptional surface lying over D.

The blowup of a codimension-two regular immersion has one-dimensional fibers. Exceptional loci lying over the finite complement of these generic support charts consequently have dimension at most one. Outside F, Γ is the smooth Y\B. It follows that the locus where Γ may fail to be smooth has no component dominating P². Generic smoothness gives a smooth generic C.

The equality τ_*O_Γ=O_{P²} gives H⁰(C_K,O_{C_K})=K for the generic fiber over K. A smooth proper K-curve with that ring of constants is geometrically connected, and hence geometrically integral. Now apply (3). ∎

In particular, the arbitrary-width local pagoda thickenings I_B=(a,t^n) from [the nonreduced-trace note][nonreduced] cannot by themselves produce the remaining obstruction. If an actual global kernel has only these generic transverse types, its generic tangent curve is smooth and the bounded/fibered alternative already follows. This does not construct or rule out a global kernel on the basis of a single local chart.

A slightly more intrinsic form is useful: it is enough that Γ be normal at the generic point of **every horizontal exceptional surface**. Nonnormal exceptional surfaces mapping to curves or points of P² do not meet the generic fiber. Normality in codimension one then confines all remaining singularities over the generic base to a set of dimension at most one, yielding the same argument.

## Incidence degree controls d

Each irreducible component D of B_red is rational after normalization. Indeed H¹(O_B)=0 surjects onto H¹(O_{B_red}), and the latter surjects onto the H¹ of the normalization of every component. Let \(\widetilde D\simeq P^1\), and put

\[
r_D=\deg\bigl(\omega_B^{-1}|_{\widetilde D}\bigr)\ge0.
\tag{8}
\]

The rank-one gradient image defines j_D:\widetilde D→(P²)^∨ with j_D*O(1)=ω_B^{-1}|_{\widetilde D}. The reduced exceptional surface F_D over D normalizes to the ruled incidence surface

\[
\{(z,v):j_D(z)(v)=0\}\subset\widetilde D\times P^2.
\tag{9}
\]

For r_D>0 this surface maps generically finitely to P² with degree exactly r_D: a general v cuts a section of a degree-r_D line bundle on \widetilde D. For r_D=0 its image is a line, so it is vertical.

**Lemma 3.** Suppose r_D>0 and the **ambient Γ is normal at the generic point of F_D**. Then

\[
\boxed{d\mid r_D.}
\tag{10}
\]

The normalization of F_D also gives a dominant rational map from a rational surface to S, so S is unirational in this case.

**Proof.** Ambient normality identifies Γ^ν with Γ at the generic point of F_D. Hence the rational factorization Γ⇢S is defined there. Since F_D dominates P² and S→P² is finite, its image is dense in S. The induced inclusion of function fields is

\[
K\subset K'\subset C(F_D),\qquad
[C(F_D):K]=r_D.
\tag{11}
\]

Tower degree gives (10). The ruled surface in (9) is rational, proving the final assertion. ∎

Ambient normality is essential here. The normalization of an exceptional component as an abstract surface is not enough: when Γ is nonnormal along that component, its normalization may separate or cover the conductor branches, and K′ need not specialize to C(F_D).

**Corollary.** Let D₁,…,D_s be any horizontal support components at whose exceptional generic points Γ is normal. Then

\[
d\mid\gcd(r_{D_1},\ldots,r_{D_s}).
\tag{12}
\]

If the gcd is one, d=1 and (3) applies. A single such component with r_D=1 is enough. If one has r_D=2, every still-unresolved branch has d=2, so the possible Stein cover is explicitly a double cover of P². This does not assert that all exceptional components have r_D≤2.

## Exact remaining obstruction

Within the actual nodal codimension-two common-point setting, an unbounded nonfibered branch must satisfy all of the following:

1. The normalized tangent map has finite Stein degree d≥2.
2. The geometric generic tangent curve is geometrically reducible and fails numerical three-connectedness.
3. Some horizontal exceptional surface lies in the codimension-one nonnormal locus of the ambient Γ.
4. At least one support component fails the transverse curvilinearity condition (6).
5. Every collection of horizontal components at whose exceptional generic points Γ is normal has incidence degrees with gcd divisible by d. In particular their gcd cannot be one.

These conclusions do not supply a universal bound on d, nor do they turn the rational tangent map into a regular fibration of Y. The actual direct-image splitting does not by itself eliminate the conductor gluing across the finite Stein cover. The next focused target is therefore the conductor over a horizontal exceptional surface with a genuinely two-generator transverse Artin algebra, together with its finite-cover monodromy. No broad source audit or unchanged computation was repeated.

## Reference

[trace]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-trace-selection.md
[source]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-source-constraint.md
[nonreduced]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-nonreduced-trace.md

The only new local blowup equation is (7); the Stein and function-field steps are proved above. The source remains read-only. This note does not change the proof or scope of the preceding three-connected tangent-curve theorem.
