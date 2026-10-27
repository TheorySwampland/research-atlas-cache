# The normalization differential in degree-two type III

Date: 2026-10-28 (Asia/Shanghai). Status: fifth-batch deductions under the actual smooth crepant contraction hypotheses, pending independent mathematical review. The proof retains the full conductor and makes no assertion that every numerical configuration below is realizable. The original deformation-finiteness problem remains open.


**Sixth-batch strengthening.** [Hilbert scheme control](type-iii-hilbert-degeneration.md) improves the branch estimate to \(a_q\le\max(e_qm_i-2,0)\), proves \(z\ge r+2u\), and gives \(c_2E\ge8(g-1)+3r-4\eta+6u\ge-2-4\eta\). It also proves that the image is analytically unibranch and \(\operatorname{Supp}P=\operatorname{Supp}Z\) is exactly the inverse image of \(\operatorname{Sing}C\). Thus \(\eta=0\) forces a smooth image, excluding the hypothetical numerical remainder (D31) below. This note retains the foundational differential construction and its earlier weaker estimates.

Seventh-batch continuation: [the critical-Hilbert proof](type-iii-smooth-image.md) now forces \(P=Z=0\) and a smooth image in the exact degree-two Type III setting used here. In particular \(a=0,\ z=r\), \(c_2E=8(g-1)+3r\ge-2\), and the only negative numerical pair is \((7,-2)\). The differential formulas below remain valid, while their historical singular-image possibilities are superseded. The degree-one boundary is unaffected.

## Result

Keep the notation of [quadratic conductor](type-iii-quadratic-conductor.md) and [vertical conductor descent](type-iii-vertical-conductor.md). Thus

\[
f:X\longrightarrow Y,\qquad E\subset X,\qquad C=f(E)_{\mathrm{red}}
\]

is an actual primitive crepant type-III contraction from a smooth projective threefold with trivial canonical bundle, in degree-two Stein type. The normalization is

\[
\nu:S\longrightarrow E\subset X,\qquad
\pi:S\longrightarrow T,\qquad
\tau:T\longrightarrow C^{\mathrm n},
\]

where \(S\) is a smooth \(\mathbf P^1\)-bundle, \(\deg\tau=2\), and

\[
g=g(C^{\mathrm n}),\quad t=g(T)=2g-1+r/2,
\quad \Delta=D+\pi^*Z,\quad
b=\deg Z=2\ell,\quad d=D^2.
\]

Here \(r\) is the ramification degree and \(\delta=p_a(C)-g\). The previous exact identity is

\[
c_2(X)E=4(g-1)+4r+2d-12\delta+8\ell.
\tag{D1}
\]

At a singular point \(p\) of \(C\), write \(m_{p,i}\) for the multiplicity of its \(i\)-th analytic branch. Define

\[
\eta(C)=\sum_{p\in\operatorname{Sing}C}\sum_i(m_{p,i}-1).
\tag{D2}
\]

Equivalently, this is the sum of \(\operatorname{mult}_p C-s_p\), where \(s_p\) is the number of analytic branches. In particular \(\eta(C)=0\) means that every analytic branch is smooth; the full curve may still have arbitrarily many intersections or tangencies. This invariant is not a Milnor number and need not equal \(\delta\).

**Theorem.** There are canonically defined effective data

\[
P\geq0\text{ on }T,\qquad
\Xi\subset S\text{ of dimension zero},\qquad
a=\deg P,\quad z=\ell(\mathcal O_\Xi),
\]

obtained by removing the divisorial zeros of the normalization differential transverse to the ruling. They satisfy

\[
\boxed{c_2(X)E=4(t-1)-2a+z,\qquad z\geq0,}
\tag{D3}
\]

\[
\boxed{2P\leq Z,\qquad a\leq r+2\eta(C).}
\tag{D4}
\]

Consequently

\[
\boxed{c_2(X)E\geq8(g-1)-4\eta(C)\geq-8-4\delta.}
\tag{D5}
\]

The first inequality in (D5) eliminates the uncontrolled section term from a genuine lower bound. Two useful sectors are:

1. If every analytic branch of \(C\) is smooth, then
   \[
   \boxed{c_2(X)E\geq8(g-1)\geq-8.}
   \tag{D6}
   \]
   There is no restriction on the local Cohen--Macaulay types or on the number or contact orders of the branches.
2. If \(\nu:S\to X\) is immersive at the generic point of every curve in \(S\), then \(P=0\), and
   \[
   \boxed{c_2(X)E\geq4(t-1)\geq-4.}
   \tag{D7}
   \]
   Isolated failures of immersion are allowed. Smoothness of \(C\) and quadratic flatness of the full conductor are not imposed.

There is also a strengthening of the existing smooth-image theorem:

\[
\boxed{C\text{ smooth}\ \Longrightarrow\ Z=0,}
\tag{D8}
\]

and therefore

\[
\boxed{
E^3=10(1-g)-\frac32r,\qquad c_2(X)E=8(g-1)+3r\geq-2.
}
\tag{D9}
\]

Thus higher-order vertical degenerations permitted by the abstract relative conic equation do not occur in the full projective smooth \(K\)-trivial setup when the image curve is smooth. This conclusion uses a global Chern calculation, not just the local conic normal form.

## 1. Every normalized ruling fiber is embedded in the threefold

Let \(F_T\simeq\mathbf P^1\) be a fiber of \(S\to T\), and let \(F\subset E\) be its reduced image. The line bundle \(L=\mathcal O_E(-E)\) is relatively ample over \(C\), and

\[
\deg(\nu^*L|_{F_T})=1.
\]

Since the finite map \(F_T\to F\) has positive integral degree and \(L|_F\) has positive integral degree, both degrees are one. It remains to check that the integral curve \(F\) is smooth.

Let \(\mathcal J\) be the kernel of \(\mathcal O_E\to\mathcal O_F\). The earlier actual-contraction argument gives \(R^1f_*\mathcal O_E=0\). Every fiber of \(E\to C\) has dimension at most one, so \(R^2f_*\mathcal J=0\). The long exact sequence therefore gives

\[
H^1(F,\mathcal O_F)=0.
\]

The finite degree-one morphism \(F_T\to F\) is its normalization. The normalization sequence then implies that its normalization defect is zero. Hence \(F\simeq\mathbf P^1\), and \(\nu|_{F_T}\) is an isomorphism onto the closed smooth curve \(F\subset X\).

In particular the differential is everywhere injective on the relative tangent line:

\[
T_{S/T}\lhook\joinrel\longrightarrow\nu^*T_X.
\tag{D10}
\]

This is an inclusion of vector subbundles, not merely an injection of coherent sheaves. Its quotient

\[
\mathcal Q=\nu^*T_X/T_{S/T}
\tag{D11}
\]

is therefore locally free of rank two. Several normalized fibers may have the same image; that possibility does not affect (D10).

## 2. Removing the divisorial differential zeros

The tangent sequence of the smooth bundle \(S\to T\) gives a well-defined morphism

\[
\alpha:\pi^*T_T\longrightarrow\mathcal Q.
\tag{D12}
\]

It is the normalization differential after quotienting out the ruling direction. It is generically nonzero, because \(\nu\) is birational in characteristic zero. Along the generic horizontal conductor, the normalized rank-two conic has two smooth branches with distinct tangent directions; its normalization is immersive there. Away from the conductor, normalization is an isomorphism. Thus the divisorial zero locus of \(\alpha\) is vertical. Since every fiber of \(\pi\) is an irreducible reduced projective line, that divisor is uniquely

\[
\operatorname{div}(\alpha)=\pi^*P
\]

for an effective integral divisor \(P\) on \(T\).

Dividing by this divisor gives

\[
\widetilde\alpha:
\mathcal L:=\pi^*\bigl(T_T(P)\bigr)
\longrightarrow\mathcal Q
\tag{D13}
\]

whose zero scheme \(\Xi\) has dimension zero or is empty. Locally it is cut out by the two components of a section of a rank-two bundle on the smooth surface. At a nonempty zero, these two components form a regular sequence. Thus

\[
z=c_2(\mathcal Q\otimes\mathcal L^{-1})
=c_2(\mathcal Q)-c_1(\mathcal Q)c_1(\mathcal L),
\tag{D14}
\]

where degrees on \(S\) are understood and \(c_1(\mathcal L)^2=0\).

Since \(K_X\) is trivial, (D11) gives

\[
\det\mathcal Q=\omega_{S/T}.
\tag{D15}
\]

On a projective-line bundle, \(c_1(\omega_{S/T})^2=0\). The Whitney formula applied to (D11), followed by the projection formula for \(\nu_*[S]=[E]\), yields

\[
c_2(\mathcal Q)=\int_S\nu^*c_2(X)=c_2(X)E.
\tag{D16}
\]

Finally \(\deg T_T(P)=2-2t+a\), while \(\omega_{S/T}\) has degree \(-2\) on a fiber. Hence

\[
c_1(\mathcal Q)c_1(\mathcal L)
=-2(2-2t+a)=4(t-1)-2a.
\]

Substitution in (D14) proves (D3). In particular \(z\) is even: the earlier identity \(2E^3+c_2E=12(1-p_a(C))\) makes \(c_2E\) even, and the other terms in (D3) are even.

The condition \(P=0\) is exactly immersion of \(\nu\) in codimension one, because the relative tangent direction is already injective everywhere. This proves (D7).

## 3. Relation with the vertical conductor

Fix a normalized fiber \(F_T\) and a general point of its image \(F\), away from the horizontal conductor. Since \(F_T\to F\) is an isomorphism, choose a local ambient coordinate whose restriction is a parameter on \(F\). With that coordinate held fixed, the surface hypersurface becomes a reduced plane-curve germ over the function field \(\mathbb C(F)\). On the chosen normalized branch its parametrization has the form

\[
x=x(s),\qquad y=y(s),\qquad
m_F=\min\{\operatorname{ord}_s x,\operatorname{ord}_s y\}.
\]

The transverse differential has components \(x'(s),y'(s)\). In characteristic zero its common order is exactly \(m_F-1\). Therefore the coefficient of \(P\) on this normalized fiber is

\[
\operatorname{coeff}_{F_T}(\pi^*P)=m_F-1.
\tag{D17}
\]

The residue field of this branch is \(\mathbb C(F)\), since the normalized fiber maps with degree one. No additional residue degree enters this calculation.

The coefficient of the full surface conductor on this branch is the conductor exponent of the corresponding reduced plane-curve germ. It is at least the conductor exponent of the individual branch: a common conductor element supported on this branch remains a conductor element after projecting to the branch ring. The individual branch is Gorenstein. The local canonical-module inequality in [conductor type](conductor-type.md), specialized to type one, gives its conductor exponent at least twice its normalization defect. That defect is at least \(m_F-1\): modulo \(s^{m_F}\), the branch ring has only the constant term. Thus its conductor exponent is at least \(2(m_F-1)\).

At the general point considered, the horizontal conductor is absent, so the surface conductor coefficient is the coefficient of \(Z\). This proves coefficient by coefficient

\[
\boxed{2P\leq Z,\qquad a\leq\ell.}
\tag{D18}
\]

In particular every negative contribution in (D3) is caused by an actual generic nonimmersion of the normalized surface along a fiber. Mere intersections of smooth normalized branches do not contribute to \(P\).

## 4. The image-branch multiplicity bound

Let \(p\in C\). Work analytically or after completion. Let \(p_i\in C^{\mathrm n}\) be its analytic branches and let

\[
m_{p,i}=\min\{
\operatorname{ord}_{p_i}(h):h\in\mathfrak m_{C,p},\ h|_{p_i}\ne0
\}.
\tag{D19}
\]

These are precisely the multiplicities of the reduced analytic branch rings. A sufficiently general linear combination of generators of \(\mathfrak m_{C,p}\) attains all the minima at once; fix such an \(h\). Lift \(h\) to a regular function on the ambient target \(Y\) locally. Its pullback to \(X\), and then to \(S\), depends only on the base coordinate of \(T\).

For \(q\in T\) over \(p_i\), let \(e_q\in\{1,2\}\) be the ramification index of \(\tau\). In a uniformizer \(s\) at \(q\),

\[
\operatorname{ord}_s(h\circ\tau)=e_qm_{p,i},\qquad
\operatorname{ord}_s\frac{d(h\circ\tau)}{ds}=e_qm_{p,i}-1.
\]

The ambient differential of the lifted function annihilates \(T_{S/T}\), so it factors through \(\mathcal Q\). Pairing it with (D12) gives the derivative just displayed. If the coefficient of \(P\) at \(q\) is \(a_q\), every such pairing is divisible by \(s^{a_q}\). Consequently

\[
\boxed{a_q\leq e_qm_{p,i}-1.}
\tag{D20}
\]

Over an unramified branch there are two points \(q\), giving total at most \(2(m_{p,i}-1)\). Over a ramified branch there is one point, giving at most \(2(m_{p,i}-1)+1\). A smooth double cover in characteristic zero has simple ramification. Summing over all points yields

\[
\boxed{a\leq2\eta(C)+r.}
\tag{D21}
\]

For completeness, \(\eta(C)\leq\delta\). At \(p\), the image of the local curve ring in

\[
\bigoplus_i\mathbb C[[s_i]]/(s_i^{m_{p,i}})
\]

is exactly the one-dimensional diagonal space of constants. Thus

\[
\delta_p\geq\sum_i m_{p,i}-1
\geq\sum_i(m_{p,i}-1).
\tag{D22}
\]

Combining (D3), Riemann--Hurwitz, and (D21) proves (D5) and (D6). More precisely the nonnegative integer

\[
\varepsilon=r+2\eta(C)-a
\]

gives the exact refinement

\[
\boxed{
c_2(X)E=8(g-1)-4\eta(C)+2\varepsilon+z.
}
\tag{D23}
\]

No equality between image-curve branch multiplicities and the transverse surface-branch multiplicities is assumed. Only the actual differential pairing proves the inequality needed here.

## 5. Smooth image: the global constraint removes higher exponents

Now assume \(C\) is smooth. The previous quadratic-conductor theorem supplies the completed local relative conic form

\[
x^2-u^n y^2=0,\qquad n\geq0,
\tag{D24}
\]

with \(u\) a base parameter and the third homogeneous coordinate of the conic omitted in the vertex chart. It also supplies

\[
c_2(X)E=8(g-1)+3(r+b).
\tag{D25}
\]

The differential defects of (D24) can be computed on both affine charts covering each normalized fiber. These are invariants of the hypersurface normalization map, so formal changes of smooth ambient coordinates do not change them.

If \(n=2k\), the two local normalized sheets are

\[
(u,y)\longmapsto(\pm u^k y,y,u).
\]

After quotienting by the ruling direction, the differential has a component equal to one. It has no divisorial or isolated zero. On the chart where the homogeneous coordinate \(y\) is a unit, the same conclusion is immediate from the surviving coordinate \(u\). The conductor has coefficient \(k\) on each of the two fibers.

If \(n=2k+1\), put \(u=s^2\). The normalized vertex chart is

\[
(s,y)\longmapsto(s^{2k+1}y,y,s^2).
\]

Modulo the ruling direction, the horizontal differential is represented by

\[
\bigl((2k+1)s^{2k}y,\ 2s\bigr).
\tag{D26}
\]

For \(k=0\), its ideal is \((y,s)\). It contributes one reduced point to \(\Xi\) and nothing to \(P\). In the other fiber chart the first component is a unit, so there is no further zero.

For \(k\geq1\), the common divisorial factor is precisely \(s\). After division, the second component is the unit two. Thus the fiber contributes one to \(P\) and nothing to \(\Xi\). The other fiber chart gives the same result. Its conductor coefficient is \(2k\).

Let \(k_+\) be the number of ramification points whose local odd exponent is at least three. Every ramification point has an odd exponent, and each contributes once to \(r\). The complete calculation gives

\[
a=k_+,\qquad z=r-k_+.
\tag{D27}
\]

There are no differential zeros outside these conic charts: normalization is an isomorphism off the conductor, and the charts cover the entire conductor. Formula (D3) therefore gives

\[
c_2(X)E
=8(g-1)+2r-2k_++r-k_+
=8(g-1)+3r-3k_+.
\tag{D28}
\]

Comparing (D25) and (D28) forces

\[
3b=-3k_+.
\]

Both integers are nonnegative, so \(b=k_+=0\). Hence \(Z=0\), and every local exponent in (D24) is zero or one. This proves (D8)--(D9).

The converse \(Z=0\Rightarrow C\) smooth was already proved by vertical conductor descent. Thus in the actual projective setup there is now the equivalence

\[
\boxed{C\text{ smooth}\quad\Longleftrightarrow\quad Z=0.}
\tag{D29}
\]

This is stronger than the preceding implication and the quadratic-flatness criterion. The local higher-exponent conic equations remain valid abstract hypersurface germs; the conclusion is that they cannot comprise the smooth-image projective contraction under all the retained ambient hypotheses. That local calculation alone did not forbid such a germ over a smooth point of an otherwise singular global image curve. The sixth-batch [Hilbert argument](type-iii-hilbert-degeneration.md) now does: the vertical conductor is supported exactly over singular image points.

## 6. Consequences and exact limits

The section term in (D1) now has an intrinsic differential expression:

\[
\boxed{
2d=4(g-1)-2r+12\delta-8\ell-2a+z.
}
\tag{D30}
\]

The proof does not set \(a\) or \(z\) equal to a defect of a singular vertex curve, nor does it assume that its normalization is immersed. Instead it works with the actual ruled surface mapping to the smooth threefold, where the relative tangent quotient is a vector bundle.

For a fixed bound on \(\eta(C)\), (D5) is a uniform Chern lower bound for the entire degree-two sector, with no assumption on local Cohen--Macaulay type. It is particularly useful when all image branches are smooth: the arithmetic-genus defect caused by their intersections has disappeared from the bound.

In that smooth-branch sector, the only numerical way to violate \(c_2E\geq-6\) is

\[
g=0,\quad a=r,\quad z=0,\quad c_2E=-8.
\tag{D31}
\]

Indeed (D23) is \(-8+2\varepsilon+z\) when \(g=0\), and \(z\) is even. In (D31) the image must be singular by the smooth-image theorem, and

\[
E^3=10-6\delta.
\tag{D32}
\]

These were necessary conditions left by the fifth-batch estimate, not an example. The sixth-batch [Hilbert and compact-fiber proof](type-iii-hilbert-degeneration.md) excludes (D31): smooth analytic branches force the entire image to be smooth, with Chern bound \(-2\). The seventh-batch critical-Hilbert argument further excludes all singular images in this exact degree-two sector. The unrestricted all-prime \(-6\) claim remains unproved outside the sectors covered here.

If normalization is immersive in codimension one, then \(a=0\). The fifth-batch identity alone allowed \(c_2E=-4\) or \(-2\) when the Chern intersection was negative. The sixth-batch support equality now forces \(C\) to be smooth; its residual-zero bound gives \(z\ge r\). Thus the negative case has \(g=t=0\), \(r=z=2\), and the unique numerical pair \((E^3,c_2E)=(7,-2)\). The former \(-4\) alternative and its unresolved image defect are excluded in this immersive sector. This does not assert realization of that pair. The seventh-batch theorem rules out \(a>0\) entirely within this degree-two sector.

The remaining contraction problem includes the higher-type conductor deficit in degree-one singular-image contractions. The degree-two defects \(\eta(C)\) and \(a\) vanish by the seventh-batch theorem, under its exact hypotheses. No claim about all prime divisors, mixed-sign flop paths, or universal deformation finiteness follows.

## Inputs and verification

The geometric inputs from the existing notes are precisely: the smooth ruled normalization in degree two; fiber degree one of \(-\nu^*E\); the vanishing \(R^1f_*\mathcal O_E=0\); the full conductor decomposition and descent; the smooth-image conic form; and the previously derived smooth-image identity (D25). All new differential and Chern calculations are displayed above.

- [Stacks, Lemma 69.22.9](https://stacks.math.columbia.edu/tag/0A4T): proper cohomology vanishes above the dimension of the fibers, used for \(R^2f_*\mathcal J=0\).
- [Stacks, Lemma 42.44.1](https://stacks.math.columbia.edu/tag/0FA8): a regular section computes the top Chern class, used for the full zero scheme \(\Xi\).
- [Stacks, Chern classes of a vector bundle](https://stacks.math.columbia.edu/tag/02TZ): conventions for the Chern calculation; the Whitney and twisting identities in the rank-two calculation are written explicitly.
- [Conductor type](conductor-type.md): its canonical-module inequality, applied to a single Gorenstein transverse plane branch in the proof of \(2P\leq Z\).

The new argument does not use a smoothness assertion for arbitrary type-III images, a classification of all threefold contraction germs, or an ambient formal linearization.
