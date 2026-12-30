# Arbitrary double-cover bundle caps and the orbit trace of their normals

Date: 2026-10-28 (Asia/Shanghai). Status: a new extension of the cap class and a source-relative uniform topology theorem. The proofs below are author derivations; the inherited arbitrary-link and semistable-smoothing inputs retain their stated pending external mathematical review. No numerical examples or enumeration are used.

## Main statement

Let two smooth canonical double covers of smooth projective rational surfaces be marked on the same projective K3 surface:
\[
\pi_i:S\longrightarrow Y_i,\qquad \sigma_i^2=1,
\qquad R_i=-\pi_i^*K_{Y_i},\qquad i\in\{-,+\}.
\]
For **arbitrary** line bundles \(A_i\in\operatorname{Pic}(S)\), put
\[
E_i=\pi_{i*}A_i,\qquad V_i^0=\mathbb P_{Y_i}(E_i).
\]
We use the quotient convention for projective bundles. The evaluation quotients embed \(S\) as a smooth anticanonical divisor in each \(V_i^0\). Its actual normal class is
\[
\boxed{N_i^0=2R_i+(1-\sigma_i^*)A_i.}
\tag{OT1}
\]
These constructions include every smooth anticanonical K3 divisor in a rank-two projective bundle over a smooth rational surface whose map to the base is finite of degree two. In particular, the bundles need not split and the individual normals need not be twice the ramification class.

Allow arbitrary sequences of ordinary smooth boundary-curve blowups on these caps and arbitrary smooth source-class internal K3 links, with actual inverse-normal matching throughout. Suppose the resulting projective path has a semistable smoothing in the pinned source framework, with smooth total space and strict smooth projective Calabi–Yau general fiber \(X_t\).

1. If \(\sigma_- =\sigma_+\), then
   \[
   \boxed{h^{1,1}(X_t)+h^{2,1}(X_t)\le6200.}
   \tag{OT2}
   \]
   The sharper bounds for rational, one-elliptic and two-elliptic ramification remain \(62,198,294\), respectively.
2. If \(\tau=\sigma_-\sigma_+\) has finite order, there is an absolute bound for this entire enlarged cap class. One explicit choice is
   \[
   \boxed{h^{1,1}(X_t)+h^{2,1}(X_t)
   \le140+27232\cdot2^{19}<14\,300\,000\,000.}
   \tag{OT3}
   \]
   If the sum of the positive-genus ramification curves of the generated group has positive square, the proof improves this to \(<50\,000\).

The point of (OT3) is its independence of the arbitrary line bundles \(A_i\), not optimization of its constant. These line bundles can contribute additional restriction directions and arbitrarily large anti-invariant normal classes; no bound on those classes is assumed.

The finite-order hypothesis is substantive. The companion [general-correction construction](general-correction-polarization-constraint.md) shows that actual normal matching and an actual common ample bundle do not force it, even for the earlier split caps. None of the statements above supplies a degeneration for an arbitrary Calabi–Yau threefold or proves the existence of a smoothing for every normally matched path.

## Inputs and conventions

All inherited source inputs remain pinned at [8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds).

- The [source link transport, equations (20)–(22)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-link-polarization-transport.md) supplies the effective integral normal defect and its telescoping identity.
- The [source link divisor budget](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-divisor-budget.md), [source terminal-path formulas FT14 and FT40–41](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md), and [source topology note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-topology-projectivity.md) supply the topology transfer, restriction surjections and rank-19 inverse-Cartan estimate.
- The previous [cap topology theorem, NC6–12 and NC14–26](canonical-double-cover-cap-topology-bound.md), [finite-product theorem, FP13–24](finite-product-ramification-topology.md), and [integral fiber theorem](isotropic-normal-fiber-budget.md) supply the explicitly referenced surface estimates. Their scope is retained.
- [Stacks, Tag 01OA](https://stacks.math.columbia.edu/tag/01OA), fixes the quotient convention for projective bundles. [Stacks, Tag 0BCX](https://stacks.math.columbia.edu/tag/0BCX), Lemmas 31.18.1, 31.18.2 and 31.18.6 as retrieved, constructs norms using local trivializations and multiplication determinants. The double-cover identities needed here are also derived below.
- The fixed-locus data and finite symplectic intersection bound are the ones used in FP: Artebani–Sarti–Taki, [Theorem 3.1](https://arxiv.org/pdf/0903.3481), and Mukai, [Basic Observation 3.4](https://www.impan.pl/~pragacz/mukai.pdf). We do not invoke a classification of vector bundles or a bounded-family theorem.

For an effective integral divisor \(D=\sum m_C C\), define its mass and normalization-genus mass by
\[
M(D)=\sum m_C,\qquad
\gamma(D)=\sum m_C\,g(\widetilde C).
\tag{OT4}
\]
They are additive on effective divisors and invariant under automorphisms of \(S\). They are not functions of the numerical class alone.

## 1. Every line bundle supplies an actual anticanonical cap

Consider one canonical cover \(\pi:S\to Y\), with deck involution \(\sigma\), and a line bundle \(A\) on \(S\). Since \(\pi\) is finite flat of degree two, \(E=\pi_*A\) is locally free of rank two. The adjunction map \(\pi^*E\to A\) is surjective, so it defines a map
\[
j_A:S\longrightarrow V=\mathbb P_Y(E),\qquad j_A^*\mathcal O_V(1)=A.
\tag{OT5}
\]
It is a closed immersion. To see this directly, shrink an open set on \(Y\) so that \(A\) is trivial over its inverse image, and the double-cover algebra has the form
\[
\mathcal O_Y[t]/(t^2-b).
\]
The evaluation quotient has homogeneous coordinates \([1:t]\). Its image is the closed relative quadratic divisor \(v^2=b u^2\) in the projective line bundle; this equation has no point at \(u=0\). Thus the local maps are closed immersions, including over a branch point, and glue to (OT5).

Write \(\xi=c_1(\mathcal O_V(1))\). The image has relative degree two, hence class \(2\xi+f^*B\) for a line bundle \(B\) on \(Y\). The projective-bundle canonical class is
\[
K_V=-2\xi+f^*(K_Y+\det E).
\]
Adjunction on \(S\) gives \(\pi^*(K_Y+\det E+B)=0\). Pullback on \(\operatorname{Pic}(Y)\) is injective: applying the norm shows that its kernel is two-torsion, while the Picard group of a smooth rational surface is torsion free. Consequently
\[
S\sim2\xi-f^*(K_Y+\det E)=-K_V.
\tag{OT6}
\]
The threefold \(V\) is smooth projective and rational, since it is a projective bundle over a rational surface.

The cover algebra is \(\pi_*\mathcal O_S=\mathcal O_Y\oplus\mathcal O_Y(K_Y)\). Locally trivialize \(A\) over inverse images of base opens. A change of generator is multiplication by a unit \(u\) of the cover algebra. Its determinant on the rank-two base module is \(\operatorname{Nm}_\pi(u)\). Comparing transition determinants gives
\[
\operatorname{Nm}_\pi(A)=\det(\pi_*A)-K_Y.
\]
For a double cover, the pulled-back norm transition is \(u\sigma^*u\), and therefore
\[
\pi^*(\det E-K_Y)=A+\sigma^*A.
\tag{OT7}
\]
Restricting (OT6), and using \(R=-\pi^*K_Y\), proves
\[
N_{S/V}=2A-\pi^*(K_Y+\det E)
=2R+A-\sigma^*A,
\]
which is (OT1). This is an identity in \(\operatorname{Pic}(S)\), not merely a numerical equivalence.

Conversely, start with such an anticanonical finite degree-two embedding in \(\mathbb P_Y(E)\), and set \(A=\mathcal O(1)|_S\). Its restriction sequence has left term
\[
\mathcal O_V(-1)\otimes f^*\mathcal O_Y(K_Y+\det E).
\]
Both its direct image and first higher direct image vanish, by the cohomology of \(\mathcal O_{\mathbb P^1}(-1)\). Hence \(E\simeq\pi_*A\), and the original embedding is (OT5). Its cover is canonical because adjunction gives \(\pi^*(K_Y+L)=0\) for the double-cover line bundle \(L\), and pullback is injective. Smoothness of \(S\) makes its branch divisor smooth.

## 2. Initial topology and the extra restriction direction

Put \(r=\rho(Y)\). The projective-bundle cohomology formula gives
\[
\boxed{
b_2(V)=r+1,\qquad b_3(V)=0,\qquad
I:=\operatorname{im}\bigl(H^2(V,\mathbb Q)\to H^2(S,\mathbb Q)\bigr)
=\pi^*H^2(Y,\mathbb Q)+\mathbb Q[A].
}
\tag{OT8}
\]
Here \(b_3=0\) follows from \(H^1(Y)=H^3(Y)=0\) and the bundle formula; rationality of a threefold alone would not imply it.

Let \(I^0=\pi^*H^2(Y,\mathbb Q)\). Its classes are \(\sigma\)-invariant, while (OT7) shows that the invariant part \((A+\sigma^*A)/2\) of \(A\) belongs to \(I^0\). Thus
\[
\dim I=r+\varepsilon,\qquad
\varepsilon=\begin{cases}0,&A-\sigma^*A=0,\\1,&A-\sigma^*A\ne0,\end{cases}
\qquad
r=10-\frac{R^2}{2}\le20.
\tag{OT9}
\]
These equalities explain why replacing \(N\) by \(2R\), or silently retaining the old restriction-image equality, would lose genuine data.

Let \(D\) be the actual effective integral sum of every additional cap center, with repetitions, and every internal-link normal defect. Normal matching and (OT1) give
\[
\boxed{D\equiv2R_-+2R_+
+(1-\sigma_-^*)A_-+(1-\sigma_+^*)A_+.}
\tag{OT10}
\]
The source chain formulas and the one-sided elimination argument NC6–7 still apply: if the full difference-map rank is \(22k+\kappa\), then
\[
\kappa\ge\max\{r_-+\varepsilon_-,r_++\varepsilon_+\}.
\]
The initial Betti numbers in (OT8), together with the actual mass and genus budgets, therefore yield
\[
\boxed{
h^{1,1}+h^{2,1}
\le22+r_-+r_+-2\max\{r_-+\varepsilon_-,r_++\varepsilon_+\}
+M(D)+\gamma(D)
\le22+M(D)+\gamma(D).
}
\tag{OT11}
\]
No equality of restriction images or bound on the number of internal links is used.

## 3. A common involution retains the previous constants

Assume \(\sigma_- =\sigma_+=\sigma\), so the ramification divisor is the same actual divisor \(R\). Applying \(1+\sigma^*\) to (OT10) gives an effective integral divisor
\[
\mathcal D=D+\sigma^*D\equiv8R,
\qquad M(\mathcal D)=2M(D),\quad
\gamma(\mathcal D)=2\gamma(D).
\tag{OT12}
\]
The individual anti-invariant normal terms have disappeared.

If \(R\) is a union of \(s\le10\) disjoint rational curves, negative-support uniqueness gives \(\mathcal D=8R\). Hence \(D\) is supported on \(R\). Every such component is fixed by \(\sigma\), so in fact \(D=4R\), and (OT11) gives \(h^{1,1}+h^{2,1}\le22+4s\le62\).

If \(R=C+\sum_{j=1}^qR_j\), with \(C\) smooth elliptic and the \(R_j\) disjoint rational curves, \(C\) is a primitive fiber class. The integral fiber theorem applied to \(\mathcal D\equiv8C+8\sum R_j\) gives
\[
M(\mathcal D)+33\gamma(\mathcal D)\le8q+272.
\]
Dividing by two proves the same \(158+4q\le198\) Hodge bound. If \(R\) is two elliptic curves, they are fibers of the same primitive pencil, and \(\mathcal D\equiv16F\). The analogous bound is \(M(D)+33\gamma(D)\le272\), giving \(294\).

Finally let \(R=C+\sum_{j=1}^qR_j\), where \(C\) has genus \(g\ge2\), and put \(d=C^2=2g-2\). The fixed-locus bounds are \(g\le10\), \(g+q\le11\). The mass estimate NC18 for \(\mathcal D\equiv8C+8\sum R_j\), divided by two, gives
\[
M(D)\le4q+4d+4\sqrt{3230d(1+2d)}.
\tag{OT13}
\]
For genus, apply Hodge index directly to the integral divisor \(D\), rather than dividing a quadratic estimate for \(\mathcal D\). Because \(\sigma^*C=C\), (OT12) gives \(CD=4d\). Every \(C\)-null prime is rational; every other prime \(\Gamma\), with \(c=C\Gamma\ge1\), has normalization genus at most \(1+c^2/(2d)\). Since the coefficients of \(D\) are positive integers, the same argument as NC23 yields
\[
\gamma(D)\le CD+\frac{(CD)^2}{2d}=12d.
\tag{OT14}
\]
Equations (OT11), (OT13) and (OT14) recover exactly
\[
h^{1,1}+h^{2,1}
\le22+4q+16d+4\sqrt{3230d(1+2d)}<6182<6200.
\tag{OT15}
\]
This proves (OT2) for arbitrary \(A_-,A_+\), without asserting their anti-invariant parts vanish separately.

## 4. The finite dihedral orbit trace has a fixed coefficient

Suppose \(\tau=\sigma_-\sigma_+\) has finite order \(n\). Since the involutions are nonsymplectic, their product is symplectic. If \(n>1\), the finite symplectic order bound gives \(2\le n\le8\); if \(n=1\), the preceding section applies. The generated group
\[
\mathfrak G=\langle\sigma_-,\sigma_+\rangle
\]
is dihedral of order \(2n\). It has exactly \(n\) nonsymplectic reflections. Each is conjugate to one of the two chosen generators, so its quotient is rational and its fixed divisor has the same permitted types. Denote the reflection set by \(\mathcal R\), and put
\[
T=\sum_{\alpha\in\mathcal R}R_\alpha.
\tag{OT16}
\]
Distinct \(R_\alpha\) share no component and satisfy \(R_\alpha R_\beta\le8\). Indeed their involution product is nonidentity finite symplectic, so has at most eight fixed points; the finite-group linearization argument FP24 makes the two fixed curves transverse at every common point.

There is a useful exact multiplicity identity:
\[
\sum_{g\in\mathfrak G}g^*(R_-+R_+)=4T.
\tag{OT17}
\]
For odd \(n\), all reflections are one conjugacy class, each with centralizer of order two; each endpoint contributes twice to every reflection. For even \(n\), the two generators lie in the two different reflection conjugacy classes, each with centralizer of order four. This also proves (OT17) for \(n=1\) directly.

The group sum kills both \((1-\sigma_i^*)A_i\). Hence (OT10) implies
\[
\boxed{\mathcal D:=\sum_{g\in\mathfrak G}g^*D\equiv8T.}
\qquad
\boxed{M(\mathcal D)=2nM(D),\quad\gamma(\mathcal D)=2n\gamma(D).}
\tag{OT18}
\]
This is the step that removes the arbitrary vector-bundle normal data. One must retain the actual orbit sum \(\mathcal D\); replacing \(D\) itself by the average class would not be legitimate.

The fixed-locus estimates FP10 give
\[
M(T)\le11n,
\qquad
\sum_{C\subset R_\alpha}\max\{C^2,0\}\le18.
\tag{OT19}
\]
For every effective real subdivisor \(P\le T\), dropping negative diagonal terms and using \(R_\alpha R_\beta\le8\) gives
\[
\boxed{P^2\le18n+16\binom n2=n(8n+10).}
\tag{OT20}
\]

## 5. An invariant test class bounds the actual unsymmetrized divisor

Apply the maximal-nef-subdivisor construction FP13–16 to \(T\). It gives
\[
T=P+N,\qquad P\text{ nef},\quad N\ge0,
\quad PN=0,
\]
where the support of \(N\) is negative-definite ADE and there is an integer \(1\le q\le2^{19}\) with \(qP\) integral. The maximal coefficient vector is unique. Since \(T\) is \(\mathfrak G\)-invariant, so are \(P\) and \(qP\).

If \(P=0\), negative-support uniqueness forces \(\mathcal D=8T\). All reflection fixed divisors then have only rational components, so \(M(T)\le10n\). Equation (OT18) gives \(M(D)\le40\), \(\gamma(D)=0\), and Hodge sum at most \(62\).

If \(P\ne0\) and \(P^2=0\), its ray contains a primitive nef integral fiber class \(F\), with \(FT=0\). The integral fiber theorem applied to \(\mathcal D\equiv8T\), and then (OT18), gives
\[
M(D)+33\gamma(D)
\le\frac{34M(8T)}{2n}\le1496.
\tag{OT21}
\]
The corresponding Hodge sum is at most \(1518\).

Suppose now \(p=P^2>0\), and set \(H=qP\), \(d=H^2=q^2p\ge2\). Invariance, (OT18), and \(PN=0\) give the degree of the **actual** divisor:
\[
\boxed{B:=HD=\frac{H\mathcal D}{2n}
=\frac{4}{n}HT=\frac{4qp}{n}.}
\tag{OT22}
\]
Although the last expression is written rationally, \(B\) is a nonnegative integer because \(H,D\) are integral.

Let \(Q_j\) be all \(H\)-null prime curves, and let \(K_0\) be the coefficient mass of the part of \(T\) supported there. The reference-divisor mass estimate FP18, applied to \(\mathcal D\equiv8T\), says
\[
M(\mathcal D)
\le8K_0+\left(1+\sqrt{3230(1/d+2)}\right)H\mathcal D.
\]
Dividing by \(2n\), using \(K_0\le11n\), and using \(\sqrt{3230(1/d+2)}<90\), gives
\[
M(D)\le44+91B.
\]
The genus argument is again applied directly to \(D\), giving \(\gamma(D)\le B+B^2/(2d)\). Consequently
\[
\boxed{M(D)+\gamma(D)\le44+92B+\frac{B^2}{2d}.}
\tag{OT23}
\]
This use of an invariant test class avoids losing an extra factor \(2n\) in the quadratic genus term.

Combining (OT11), (OT20), (OT22) and (OT23),
\[
\begin{aligned}
h^{1,1}+h^{2,1}
&\le66+\frac{368qp}{n}+\frac{8p}{n^2}\\
&\le130+\frac{80}{n}+368q(8n+10)\\
&\le140+27232\cdot2^{19},\qquad 1\le n\le8.
\end{aligned}
\tag{OT24}
\]
For the last line, the preceding expression, with \(q\) replaced by \(2^{19}\), increases for integer \(n\ge1\). This bound also exceeds (OT21) and the negative-definite case, proving (OT3).

## 6. A smaller constant when the positive-genus orbit is big

Let \(H_{\mathrm{pos}}\) be the sum of all positive-genus components in \(T\), each once. It is an integral invariant nef divisor. Assume \(H_{\mathrm{pos}}^2>0\). Its degree against \(T\) satisfies
\[
H_{\mathrm{pos}}T\le18n+8n(n-1)=n(8n+10).
\]
The same argument as (OT22)–(OT23), using this \(H\) directly, gives
\[
B=H_{\mathrm{pos}}D\le4(8n+10)\le296,
\qquad d=H_{\mathrm{pos}}^2\ge2.
\]
Therefore
\[
\boxed{h^{1,1}+h^{2,1}
\le66+92\cdot296+\frac{296^2}{4}=49202<50000.}
\tag{OT25}
\]
No extra condition is imposed on the individual line bundles \(A_i\).

## 7. What this changes, and what remains

The old formula \(N_i^0=2R_i\) is special to the earlier canonical split construction and its specified node modifications. The present classification identifies the exact additional normal term for every finite anticanonical double cover in a smooth rank-two bundle, and records the possible additional restriction-image direction. The orbit trace eliminates these terms without bounding them, and actual topology is then controlled by the existing integral surface estimates.

This does not extend (OT3) to infinite deck groups. The companion positive-entropy construction makes that boundary concrete. Nor does it treat arbitrary conic bundles with singular fibers, arbitrary birational models of caps, or all possible Calabi–Yau degenerations. Ordinary boundary-curve blowups and the stated source links are included precisely because their actual defect and topology formulas are available.

The same-involution argument also does not follow merely from equality of the two ramification classes: here equality of the involutions is what supplies the operator killing both arbitrary anti-invariant normal terms. The older equal-class theorem for canonical caps remains a separate, more flexible statement about those particular normals.
