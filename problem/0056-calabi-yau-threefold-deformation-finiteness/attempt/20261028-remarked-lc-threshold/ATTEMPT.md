# Actual lc members after changing the marking

## Goal

For a fixed smooth strict projective Calabi–Yau threefold \(Z\) and a very ample integral divisor \(H\), seek \(\varepsilon(Z,H)>0\) such that every smooth strict projective \(X\) birational to \(Z\) admits an actual marking \(\phi:X\dashrightarrow Z\) and an effective
\[
T\in|\phi^*H|,\qquad (X,\varepsilon T)\ \text{log canonical}.
\]
Here \(\phi^*H\) means strict transform. Markings may be replaced, and \(T\) need not be normal or smooth. The fixed-birational-class question is kept separate from bounded representatives covering all birational classes and from the original global smooth deformation-finiteness problem.

## Route

Construct actual members using generic Du Val elephants and the base divisor on a common resolution; compare their valuative cost with the virtual first moment through directed complete-local refinements; count finite wall sectors; and select markings by finite integer descent, rational movable sectors and actual fibration geometry. The fourth batch uses regular translations and an actual change of fibration to remove the numerical-kernel obstruction from bounded-base-Chern selection.

## Status

Fourth completed research batch: **progress; the unrestricted fixed-seed positive lower bound remains open**. The preceding batches were published as [2fcae42](https://github.com/ACACIA0047/research-cache/commit/2fcae4258981f94fc159d2ffd72abbb17e84b320), [9b24c4c](https://github.com/ACACIA0047/research-cache/commit/9b24c4c3987d0169b05fe0c430371b2c59965fd1) and [ba61afb](https://github.com/ACACIA0047/research-cache/commit/ba61afb3efc05845ac85e1f80fb6aec5adf7ab1f). The fourth intake found working head [0e10d31](https://github.com/ACACIA0047/research-cache/commit/0e10d31773c6b3252586fef3b2957719eb6d0769), with this attempt unchanged. The reference head advanced to [a874b1c](https://github.com/ACACIA0047/calabi-yau-threefold/commit/a874b1c4fc5bdb2eb40c9e8c89a2b3423b5bdb9a), but its delta only adds sibling-unit checkpoints; the selected reference unit remains exactly the pinned [535f63b](https://github.com/ACACIA0047/calabi-yau-threefold/commit/535f63be490220aa2c32d32dcb444323f30d7892) source. The original problem, current handoff, four requested proofs and relevant earlier attempt were read before the first batch. Only this same attempt directory is changed.

## Conclusion

For every nontrivial fibration of a fixed smooth strict CY3, bounded Chern value of an ample base pullback now implies finitely many ordinary smooth models and actual lc selection in the original unscaled hyperplane systems, without any numerical-kernel or group restriction. Abelian kernels are reduced by actual regular translations; an extra elliptic kernel produces a proved semiample base class and an actual abelian surface pencil. A new mixed-cubic inequality bounds horizontal Chern cost by the generic polarization degree of an integral ample divisor. Remaining escape requires unbounded cost after all markings; no uniform bound covering every model, or global representative cover, has yet been obtained. The alternating-component comparison is already available.

The interrupted fourth-batch publication was recovered at working head [ad807e3](https://github.com/ACACIA0047/research-cache/commit/ad807e36513ad7fa5078a01292e55df2b4eb6242). The only intervening change in this attempt was [elliptic-null-ray-gap.md](work/elliptic-null-ray-gap.md), added in [efab8d7](https://github.com/ACACIA0047/research-cache/commit/efab8d7c34cf3588e35483af5bf3eedd273c3be5). Its surface counterexample is retained and reconciled with the effective klt boundary supplied by the actual fibration; the detailed proof uses that extra hypothesis and does not infer semiampleness from nefness alone.

## Main result: from Chern cost to an actual member

For any marking \(\phi:X\dashrightarrow Z\), put \(D=\phi^*H\). Retain the reference's directed history and its virtual moments
\[
S_\phi=\sum_jq_j
=\frac{c_2(X)D-c_2(Z)H}{2},
\qquad
G_\phi=\sum_jq_j^3=H^3-D^3.
\]
The \(q_j\) include virtual multiplicities. The first expression is nonnegative and integral.

The new local and refinement arguments give
\[
\boxed{\exists\,T\in|D|:\quad
\left(X,\min\left\{1,\frac5{16S_\phi}\right\}T\right)
\text{ is lc}.}
\]
The coefficient is interpreted as one when \(S_\phi=0\). This is the original unscaled complete linear system.

The proof has three geometric steps.

1. For a smooth simple flop of length \(\ell\), compare the positive and negative restrictions of an actual auxiliary section on the same generic Du Val partial resolution. On its full minimal resolution the exceptional cycle is exactly
   \[
   z_i=2mq(A^{-1})_{iv_\ell}.
   \]
   Exact Cartan inversion gives
   \[
   (C_1,\ldots,C_6)=(1,4,12,24,48,60),
   \qquad F_L(v)\le C_\ell q A(v).
   \]
   The constants are independent of analytic width. Inversion of adjunction gives the threefold inequality, and the auxiliary multiple \(m\) cancels.
2. Refine each original reducible fibre over its completed local contraction base into a negative-directed finite chain of regular simple flops. These intermediate models need not globalize to projective threefolds. The actual local \(R^1\) length is constant under a simultaneous ordinary-curve deformation; Leray then gives
   \[
   S_\phi=\sum_i q_i\sum_{d=1}^{\ell_i}d\,n_{i,d}.
   \]
   The formal use of inversion of adjunction is justified by ADE polynomial approximation and lct continuity, rather than assumed.
3. Toda's \(n_{i,d}\ge1\) gives
   \[
   \sum_i C_{\ell_i}q_i\le\frac{16}{5}S_\phi.
   \]
   Crepancy lets the valuation inequalities add. The endpoint system \(|H|\) is free, so the telescoping divisor is exactly the pulled-back base divisor of \(|D|\). A general actual member on a log resolution proves the displayed bound.

The proof is in [local-elephant.md](work/local-elephant.md) and [local-refinement.md](work/local-refinement.md). The independent length-one calculation in [lc-geometry.md](work/lc-geometry.md) retains the sharper estimate
\[
\operatorname{lct}(X,T)\ge
\min\left\{1,
\left(\sum_i\frac{n_iq_i}{n_i+1}\right)^{-1}\right\}
\ge\min\{1,2/S_\phi\}
\]
when the supplied directed history consists of length-one links of widths \(n_i\).

### An attained numerical marking now produces an actual pair

The inherited integer minimization supplies a marking attaining
\[
\lambda_H(X)=
\min_\phi\bigl(c_2(X)\phi^*H-c_2(Z)H\bigr)=2\min_\phi S_\phi.
\]
The new construction turns this marking into a member and proves, for the optimized actual threshold,
\[
\boxed{\sigma_H(X)\ge
\min\left\{1,\frac5{8\lambda_H(X)}\right\},}
\]
with coefficient one if \(\lambda_H(X)=0\).

This is a quantitative conversion from an attained numerical selector to an actual pair. No uniform upper bound for \(\lambda_H(X)\) over all models is assumed or established.

## The numerical bridge works in both directions

The requested forward bridge is retained with its actual-pair hypothesis:
\[
(X,cT)\text{ lc}
\quad\Longrightarrow\quad
q_j\le Q=\lfloor2/c\rfloor.
\]
Let \(N_Z(\beta)\) be the seed genus-zero coefficient, summed over numerical torsion as in the reference, and put
\[
B_Q=\sum_{0<H\beta\le Q}(H\beta)\max\{N_Z(\beta),0\}.
\]
Only finitely many classes contribute. Coefficientwise invariance off the crossed ray and nonrepetition of an oriented ray give
\[
S_\phi\le B_Q,\qquad
h^1(X,D)\le\frac{Q^2-1}{6}B_Q,
\]
\[
h^1(X,2D)\le\frac{4Q^2-1}{3}B_Q,\qquad
c_2(X)D-c_2(Z)H\le2B_Q.
\]

The new construction supplies the quantitative reverse passage:
\[
\boxed{\text{a selected }Q\text{-truncated history}
\quad\Longrightarrow\quad
\exists T\in|D|,\
\left(X,\min\{1,5/(16B_Q)\}T\right)\text{ lc}.}
\]
If \(B_Q=0\), use coefficient one. Thus a geometric degree selector would now construct the requested members with a coefficient expressed in seed data. The existence of a degree selector for every model of an arbitrary seed is still open.

## Direct finite model count

Let \(r_Q\) be the number of positive numerical rays containing a class \(\beta\) with \(0<H\beta\le Q\) and \(N_Z(\beta)>0\). It is finite by bounded-degree stable maps.

The inherited inversion-set/Chern formula determines each \(Q\)-truncated endpoint Chern covector by a subset of these rays. Distinct compatible marked ample chambers have distinct Chern covectors. Consequently
\[
\boxed{\#\mathcal M_Q(Z,H)\le2^{r_Q},}
\]
and, for \(0<c\le1\),
\[
\boxed{
\#\{(X,\phi):\exists T\in|\phi^*H|,\ (X,cT)\text{ lc}\}/\simeq_Z
\le2^{r_{\lfloor2/c\rfloor}}.
}
\]
Compatible marked equivalence means an isomorphism \(u:X\to X'\) with \(\phi=\phi'\circ u\). Forgetting the marking can only decrease the count.

This is a direct fixed-seed conclusion. It does not need a movable boundedness theorem or a period map. [model-finiteness.md](work/model-finiteness.md) gives the proof and credits the reference's existing wall-moment and Chern-separation inputs.

It follows that \(\sigma_H(X)\) is an attained positive rational maximum, and every positive superlevel contains only finitely many ordinary model types. Hence every sequence of pairwise nonisomorphic models satisfies
\[
\sigma_H(X_n)\longrightarrow0.
\]
Attainment alone also follows from ACC; the additional result here is the finite geometric sector and its explicit count. Bad repeated markings of one model do not satisfy this sequence hypothesis.

There is also [one very general seed hyperplane](work/common-hyperplane.md) \(S_0\in|H|\) whose transform realizes the marking-wise maximum simultaneously on every compatible marked model. This uses countability from the finite sectors and countably many Bertini open sets. It removes the member-choice variable without giving any conductor bound.

## A geometric marking selector

[marking-selection.md](work/marking-selection.md) repairs a dependency in the historical fibration argument.

Suppose an actual marked smooth model has a contraction \(f:Y\to B\), with \(0<\dim B<3\) and finite \(\operatorname{Bir}(Y/B)\). Near every real ample pullback \(f^*A\), the closed movable cone agrees with a rational polyhedral cone generated by **actual effective movable divisors**. The effective-cone chamber theorem of Gachet–Lin–Stenger–Wang therefore gives finitely many approaching marked ample chambers.

This avoids the disputed universal prime bound \(c_2E\ge-6\). It repairs this collar only, not the old Chern–Dickson claim for arbitrary cones in the closed pseudoeffective cone.

The finite list is a genuine geometric marking atlas. Resolve its transported base ideals, choose one common general seed hyperplane, and take the minimum of the finitely many positive discrepancy-to-multiplicity ratios. This constructs a positive coefficient and an actual member for every ordinary model admitting a marking in the collar.

A further sufficient theorem combines these collars with a terminating descent using finitely many supplied selfmaps: if the contact directions of the reduced dual Chern forms are covered by proved finite ordinary-model atlases after re-marking, compactness and the positive pairing away from that cover bound the remaining terminal Chern heights. This produces a finite marking atlas and actual lc members globally for such a seed. The contact-cover hypothesis is a geometric condition; it is not verified here for every seed.

## Second batch: concrete selection and localized escape

### Rational movable sectors have a finite auxiliary-history certificate

[dual-selection.md](work/dual-selection.md) repairs Chern–Dickson on every rational polyhedral subcone
\[
P=\operatorname{Cone}(E_1,\ldots,E_r)
\subseteq\overline{\operatorname{Mov}}(Z),
\]
with integral generators. Effectivity and semiampleness are not assumed. The vectors \((c_\phi(E_i))_i\) are nonnegative integral and form an antichain for distinct marked ample chambers meeting \(P\).

More concretely, run an \(E_i\)-negative history to a nef endpoint \(Z_i\). The reference's retained rational descent bounds its length by \(\lfloor c_0(E_i)/2\rfloor\). Its crossed walls are exactly those actual seed-oriented wall classes \(\beta\) with \(E_i\beta<0\). The union of these finite sets contains every inversion set of a chamber meeting \(P\). Therefore
\[
\#\{\text{marked ample chambers meeting }P\}
\le2^{\sum_i\lfloor c_0(E_i)/2\rfloor}.
\]
Record the actual endpoint budget
\[
B=\sum_i\frac{c_2(Z_i)H_i-c_2(Z)H}{2}.
\]
It gives an actual original-system coefficient \(\varepsilon_P=\min\{1,5/(16B)\}\), with coefficient one if \(B=0\). Thus finitely many auxiliary nef-endpoint constructions supply the coefficient, without assuming positivity of an optimized threshold.

If the whole closed movable cone is rational polyhedral, this controls all models of the seed. In rank two a single rational boundary ray has a finite one-sided chamber neighborhood; two rational boundary rays give full coverage. No unproved universal prime-divisor bound is used.

### A finite pair of selfmaps gives an explicit rank-two coefficient

Suppose \(\rho(Z)=2\) and \(\operatorname{Bir}(Z)\) is infinite. An actual selfmap \(g\) has an integral action \(G=g^*\) with determinant one and trace \(a\ge3\). Starting from any marking, compose with \(g\) or \(g^{-1}\) whenever this lowers \(c_\phi(H)\). The heights lie in \(c_0(H)+2\mathbb Z_{\ge0}\), so this procedure terminates.

Writing \(b=c_2(Z)H>0\), terminality and the ample contact comparison give
\[
\boxed{\varepsilon_g=\min\left\{1,\frac5{8(a-1)b}\right\}},
\qquad
\boxed{\#\{\text{ordinary smooth models of }Z\}\le(a-2)b+1}.
\]
The coefficient is realized by an effective member of the selected unscaled \(|\phi^*H|\). The model count follows from a two-coordinate antichain anchored at the seed. The zero-Chern case has only the seed model and coefficient one. Known underlying rank-two cone/model finiteness is credited to Lazić–Peternell; the new outputs are the finite procedure, the quantitative member construction and the explicit count.

[reduced-envelope.md](work/reduced-envelope.md) abstracts the mechanism: terminality makes Chern forms nonnegative on integral classes in the sum of the closed movable cone and the cone generated by \(g_j^*H-H\). A finite rational envelope containing all terminal ample chambers then gives a finite actual atlas. Its generators may lie outside the effective cone. The rank-two pair \(GH-H,G^{-1}H-H\) constructs such an envelope explicitly. No general higher-rank envelope is assumed.

### K3 fibre neighborhoods allow infinite regular symmetry

[relative-marking.md](work/relative-marking.md) treats \(f:Y\to B\) with K3 generic fibre and \(B\) a curve, under
\[
[\operatorname{Bir}(Y/B):\operatorname{Aut}(Y/B)]<\infty.
\]
The regular subgroup may be infinite. Relative Dirichlet reduction minimizes a positive rational functional and bounds the norm of the selected relative class. The absolute coordinate \(t=c_2(Y)v/24\) is invariant under these regular maps because \(c_2(Y)F=24\). Actual globally movable lifts then place all selected classes near \(F\) in one rational polyhedral movable cone.

This gives finitely many **ordinary** model types after re-marking in a true neighborhood of \(F\), and actual lc members from a finite atlas. It does not claim finitely many original marked chambers there. The mixed contact selector now accepts precisely this weaker geometric input.

For nonregular fibrewise maps the same splitting has a cocycle \(b_g(w)\). Relative norm reduction does not control the resulting absolute fibre coordinate. The note identifies the possible loss of the invariant retained base twist \(e(v)=t-\tau(w)\) as the remaining obstruction. The abelian and elliptic cases have additional zero-Chern and generic \(\operatorname{Pic}^0\) issues.

### Threshold escape has a local witness

[valuation-selection.md](work/valuation-selection.md) works with the actual complete base ideal and \(\kappa_\phi=\max_v v(\mathfrak b_\phi)/A(v)\). If \(E\) computes it, then for every directed history and every cutoff \(Q\),
\[
\sum_{\substack{\text{original walls }i:\ F_i(E)>0\\Q_i>Q}}
\frac{F_i(E)}{A(E)}
\ge\kappa_\phi-\frac{16}{5}B_Q(Z,H).
\]
Hence collapse forces high-degree walls contributing at the same computing valuation, rather than only somewhere in the total history. Grouping by original walls avoids an unproved degree-cutoff invariance under local refinement. The note also improves the cost bound by the maximum sum of wall moments over one seed location.

The exact re-marking cocycle contains a signed term. A candidate descent must control all prime divisors on one common log resolution, not just improve the current computing divisor. The local witness has not yet produced the required global selfmap.

## Third batch: nonregular symmetry and bounded horizontal cost

### A nonbig Chern value now controls an absolute model sector

[fibre-chern-selection.md](work/fibre-chern-selection.md) proves the following geometric statement. Let \(f:Y\to B\) be a projective Calabi–Yau threefold contraction with
\[
\ker\bigl(N^1(Y)\to N^1(Y/B)\bigr)=f^*N^1(B).
\]
For an ample integral \(A_B\) and \(L=f^*A_B\), every prescribed finite \(M\) gives only finitely many ordinary smooth models admitting some marking with
\[
c_\phi(L)\le M.
\]
They admit actual selected members of the original \(|\theta^*H|\) with one positive coefficient. The theorem does not require the fibrewise birational group to be finite or virtually regular.

The proof uses Li's finite actual relative cone and globally movable lifts \(L_i\). Re-mark a rational ample class into
\[
P=f^*N^1(B)+\operatorname{Cone}(L_i).
\]
This rational cone is allowed outside the effective cone. The group fixes the base-pullback space, and the single bound on \(c_\phi(L)\) bounds its integral Chern restriction there. Recording both signs with fixed shifts, together with nonnegative \(c_\phi(L_i)\), produces a Dickson antichain: any comparable pair would violate strict Chern decrease at an ample class. A finite atlas follows without controlling the signed absolute lift itself.

Every K3 fibration over a curve satisfies the kernel hypothesis. If \(F\) is its general fibre, then
\[
c_\phi(F)=24+
2\sum_{\beta\in I_\phi}w_\beta(F\beta).
\]
Only horizontal walls contribute. Thus bounded horizontal first moment, with arbitrary intervening vertical modifications, gives finite ordinary models and actual lc selection. This is larger than the exact relative sector. In particular, along any pairwise nonisomorphic sequence,
\[
\boxed{c_{\phi_n}(F)\longrightarrow\infty
\quad\text{for every choice of markings }\phi_n.}
\]
The same holds after minimizing over all markings. Infinite vertical flops alone cannot realize the remaining counterexample.

### Nonregular K3 lifts have a controlled intrinsic volume quantity

[k3-cocycle.md](work/k3-cocycle.md) writes
\[
v=tF+s(w),\quad s(w)\in\ker c_2(Y),\qquad
Q(w)=F\,s(w)^2.
\]
For relatively big \(w\), define the intrinsic cubic intercept by an actual relative nef endpoint:
\[
\operatorname{vol}(s(w)+TF)=\mathcal V(w)+3TQ(w)
\qquad(T\gg0).
\]
The nonregular absolute lift cocycle is exactly
\[
b_g(w)=\frac{\mathcal V(w)-\mathcal V(g_Bw)}{3Q(w)}.
\]
On a fixed rational Dirichlet cone \(\Sigma\), a finite cover by actual relative nef pieces and the K3 Hodge index theorem give
\[
|\mathcal V(w')|\le C_\Sigma Q(w')\|w'\|.
\]
The bound includes approaches to relative isotropic faces; no semiampleness of arbitrary irrational classes is assumed.

Let \(m(w)=\min_g\xi(g_Bw)>0\) be the attained relative orbit height from Dirichlet reduction, and let
\[
\mathfrak h(v)=t+\frac{\mathcal V(w)}{3Q(w)}.
\]
Both are invariant under fibrewise re-marking. A fixed, constructed \(A_*\) gives an actual selector whenever
\[
\mathfrak h(v)\ge A_*m(qv).
\]
The chosen class enters one rational cone of actual movable divisors, so finite generator histories supply the coefficient \(\min\{1,5/(16B)\}\). This includes thin relative directions when their volume intercept is retained.

For a sequence of genuinely different models approaching \(F\) and escaping this sector, the original relative directions must satisfy
\[
\frac{Q(w_n)}{\|w_n\|^2}\to0,\qquad
\mathfrak h(v_n)=O(m(w_n))\to0,\qquad
\frac{\mathcal V(w_n)}{3Q(w_n)}\to-1.
\]
After actual re-marking and division by \(m(w_n)\), a subsequence lies in a fixed compact set and limits to an absolute volume-zero class with nonzero relative image. That limit may still be relatively big; it is not automatically rational, nef, or one of finitely many isotropic cusp rays. The bounded-fibre-Chern theorem additionally forces unbounded horizontal cost.

### Actual vertical support supplies the missing global morphism

[local-wall-geometry.md](work/local-wall-geometry.md) treats any supplied fibration \(f:Z\to W\), with base dimension one or two, including elliptic and abelian cases. Let \(B_\phi\) be the seed image of the actual fixed divisor resolving the complete \(|\phi^*H|\), and \(L=f^*A\) for an ample integral base divisor. It proves
\[
\dim f(B_\phi)\le0
\iff f\circ\phi\text{ extends to a morphism}
\iff c_\phi(L)=c_0(L)
\iff\text{all inversion walls are }L\text{-trivial}.
\]
The support-to-morphism implication descends along connected resolution fibres contained in the fixed divisor. Kawamata's relative model and contraction-face finiteness then gives a finite relative atlas and one finite base point set \(P_f\) supporting all relative histories. In an equidimensional elliptic fibration, its inverse image is a fixed finite union of seed curves; over a curve it consists of whole surface fibres.

An actual global \(g\in\operatorname{Bir}(Z/W)\) re-marks each model into that atlas. Finite recorded histories give an actual original-system coefficient. This controls the exact vertical sector without any finite-group hypothesis, but does not turn the local high-degree computing valuation into a horizontal valuation automatically.

### Finite certificates make the group input reviewable

[higher-rank-selection.md](work/higher-rank-selection.md) gives a finite degree-descent certificate: actual selfmap matrices and a rational outer cone determine a terminal cone; finite nef-model witnesses for its rays prove it movable; strict integer degree reduction sends every model's ample class there. Fixed generator histories then compute the lc coefficient and a \(2^N\) model bound. Its existence corresponds to a polyhedral-type cone action, so this is not claimed to bypass the cone conjecture.

A separate quantitative certificate uses Chern covectors \(c_i\) of actual supplied models. If finite cone arithmetic puts every terminal Chern direction in \(\operatorname{Cone}(c_i)\), strict ample comparison improves this to
\[
c_\phi\in\operatorname{Conv}(0,c_1,\ldots,c_k).
\]
Thus \(T_0=\max_i c_i(H)\) bounds terminal Chern height, giving coefficient \(\min\{1,5/[8(T_0-c_0(H))]\}\), with coefficient one at equality, and a finite lattice-polytope model count. The required finite geometric containment is explicitly part of the certificate.

## Fourth batch: actual kernel reduction and a fibration switch

### Bounded base Chern value works for every nontrivial fibration

Let \(f:Y\to B\) be any supplied contraction from a smooth strict projective CY3, with \(0<\dim B<3\). Fix an ample integral \(A_B\) and put \(L=f^*A_B\). For every prescribed finite \(M\), the fourth batch proves
\[
\boxed{
\#\{X/\simeq:\exists\phi:X\dashrightarrow Y,\
                 c_2(X)\phi^*L\le M\}<\infty.
}
\]
These sectors include models on which the transformed \(L\) is nonnef and the original map to \(B\) is only rational. No condition on the fibrewise group's size or regularity is imposed. A finite actual atlas, followed by the common-member construction, supplies a positive coefficient for the original \(|\theta^*H|\), with the usual virtual-degree and first-twist cohomology consequences.

The previous numerical-kernel hypothesis is removed by two geometric constructions.

In [kernel-translation.md](work/kernel-translation.md), an abelian surface fibration over a curve admits actual regular translations \(g_i\) for a basis \(D_i\) of the extra kernel. They act trivially on the full relative numerical space and satisfy
\[
g_i^*A=A+a_iD_i+t_iF,\qquad
g_i^*D_j=D_j+\lambda_{ij}F,\qquad
\lambda_{ij}=-\frac{2a_iAD_iD_j}{A^2F}.
\]
Hodge index makes \((\lambda_{ij})\) full rank. If \(m=c_\phi(F)>0\), actual translations reduce the kernel Chern coordinates modulo the lattice \(m\Lambda\), with
\[
|c'_\phi(D_j)|\le\frac m2\sum_i|\lambda_{ij}|.
\]
At \(m=0\), positivity on every positive and negative iterate forces those coordinates to vanish. The reduction preserves the already selected relative class, so a shifted integer antichain gives a finite atlas. Together with the K3 theorem, this treats every fibration to a curve.

For an elliptic or genus-one fibration to a surface, [elliptic-kernel.md](work/elliptic-kernel.md) constructs a regular translation from any extra kernel direction using Kawamata's relative translation representation. Its ample orbit has the form
\[
(g^n)^*A=A+nE+\binom n2 f^*Q.
\]
Actual ample orbits make \(Q\) nef. Cubic invariance forces \(Q^2=0\), and Chern invariance gives \(c_2(Y)f^*Q=0\). The class is nonzero and rational. Ambro supplies an effective klt log Calabi–Yau boundary on the base; strictness gives \(\chi(\mathcal O_B)=1\); surface Riemann–Roch gives an effective multiple of \(Q\); surface log abundance proves semiampleness. Thus
\[
Y\longrightarrow B\longrightarrow\mathbb P^1
\]
is an **actual abelian surface fibration**. Its fibre \(F'=r f^*Q\) satisfies
\[
c_\phi(F')\le n\,c_\phi(L)\le nM
\]
for one fixed \(n\), because \(nA_B-rQ\) is ample. The abelian translation theorem then supplies the atlas. This is an auxiliary geometric construction on the seed, not an assumed bound for the unresolved kernel coordinates.

In particular, \(\rho(B)=1\) already forces the elliptic kernel to equal the pullback space. More generally, an extra kernel cannot occur unless the same threefold has an abelian surface pencil.

### Mixed intersection degree pays the horizontal cost

[horizontal-selection.md](work/horizontal-selection.md) proves that for every nonzero integral seed-nef \(L\), every marking, and every integral ample \(A_X\), with seed transform \(A\),
\[
\boxed{
0\le\frac{c_\phi(L)-c_0(L)}2
\le LA^2-L_XA_X^2
\le LA^2-1.
}
\]
The proof polarizes the actual cubic flop formula and compares the third and first virtual moments. On the target ample chamber, every inverted wall has integral \(A\beta\le-1\); its mixed contribution therefore pays its Chern contribution.

For a K3 fibre this gives \(c_\phi(F)\le22+2FA^2\); for an abelian fibre it gives \(c_\phi(F)\le2(FA^2-1)\). Thus bounded integral generic polarization degree is quantitatively contained in the bounded-fibre-Chern sector. The analogous bounded mixed-degree criterion now applies to every supplied fibration through the full theorem above.

[volume-contact.md](work/volume-contact.md) provides a direct constructive refinement for K3 fibres. On Li's fixed actual relative cone, bounded positive square and lattice denominators give finitely many reduced relative lattice classes, with norm \(O(D+\sqrt D)\). Positivity against a seed ample square bounds their absolute integral lifts below; positive fibre twists cover the unbounded upper tail. The resulting finite rational movable cone has fixed generator histories, which give the explicit coefficient \(\min\{1,5/(16B)\}\). This is an additional construction, not a qualitatively larger sector than the Chern theorem.

Taking \(L=H\) in the mixed inequality also gives an actual-member coefficient directly from the supplied marking's mixed defect \(HA^2-H_XA_X^2\).

### The remaining obstruction is now absolute

For every fixed supplied fibration, pairwise nonisomorphic models must have
\[
\min_\phi c_\phi(L)\longrightarrow\infty.
\]
For a curve fibration, the minimum generic square over all markings and integral ample divisors diverges as well, by the mixed inequality. A map preserving that pencil fixes its numerical fibre class and preserves both quantities. Relative reduction cannot lower their levels.

The new fibration switch removes the kernel obstruction with a fixed comparison of costs. It does not construct a universal cost bound across all ordinary models. A further absolute re-marking that changes the pencil, or a bounded integral polarization construction, is still required.

## Rechecked bridge to the other layers

The reference's [closure theorem](https://github.com/ACACIA0047/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-deformation-finiteness/work/general-model-realization.md) already establishes
\[
B(Z)\text{ finite}
\ \Longleftrightarrow\
C(Z)\text{ has finitely many specified smooth deformation classes}
\ \Longleftrightarrow\
C(Z)\text{ is algebraically bounded},
\]
where \(C(Z)=D(B(Z))=B(D(Z))\) is the closure under arbitrary finite alternation of the two operations. Thus any selector here covering all models of one seed also controls that entire component. The rank-two number \((a-2)b+1\) also bounds its deformation classes. This does not assert constancy of individual model counts or coefficients under deformation.

If an algebraically bounded collection of **smooth strict** representatives meeting every target birational class were supplied, choose finitely many deformation seeds \(Z_1,\ldots,Z_s\) in it. All targets would then lie in \(\bigcup_i C(Z_i)\). Fixed-seed model finiteness for that finite list would suffice; no additional family-uniform \(\varepsilon\) or model count is required. This clarifies the remaining global gap: representative/component coverage and selection for the uncovered seeds. Bounded singular representatives still require a separate bridge to the stipulated smooth seeds.

## Continuation

The member construction and the new controlled sectors are quantitative. Continue targeting the still-uncontrolled **selection of markings**.

1. Exclude unbounded horizontal base-Chern cost after optimizing markings, or cover the corresponding nonbig absolute contacts. The bounded-cost theorem now applies to every nontrivial fibration. For K3 approaches to a fibre ray, the cubic calculation gives precise cancellation conditions; a limit may be relatively big and must not be misidentified as an elliptic cusp.
2. Seek a selfmap moving a pencil, or a construction of an integral ample divisor with bounded seed mixed degree. The mixed-cubic inequality converts such data into the required Chern bound. Fibrewise translations preserve the cost; their numerical-kernel reduction and the auxiliary elliptic-to-abelian switch are now proved and need not be assumed again.
3. Apply finite matrix/nef-history or actual-model-Chern certificates when genuine selfmaps and geometric witnesses are available, including seeds without a supplied fibration. Do not treat formal higher-rank block matrices as realized Calabi–Yau data. The finite-group irrational-end case remains uncovered.
4. Use the computing-valuation witness together with the support/morphism theorem to seek an actual global re-marking. A merely local flop changes the model; a high-degree computing divisor need not be the horizontal defect. Keep those two issues separate.
5. A counterexample must give pairwise nonisomorphic models surviving all markings and all controlled alternating components. For the global affirmative route, seek bounded smooth representatives or a finite component cover, then use the existing finite-seed/closure comparison. No seed-volume bound or full cover was obtained here.

## Proof map and source

| Note | Role |
|---|---|
| [local-elephant.md](work/local-elephant.md) | Actual local section, exact Cartan cycle, and width-independent simple-flop bound |
| [local-refinement.md](work/local-refinement.md) | General reducible links, directed complete-local refinement, local \(R^1\) flatness, formal adjunction, and moment compatibility |
| [lc-geometry.md](work/lc-geometry.md) | Sharper explicit arbitrary-width length-one construction |
| [model-finiteness.md](work/model-finiteness.md) | Finite marked sectors, Boolean count, actual threshold maxima and cohomology budget |
| [common-hyperplane.md](work/common-hyperplane.md) | A simultaneous actual member on finite sectors and one very general seed member for all markings |
| [marking-selection.md](work/marking-selection.md) | Effective fibration collar, actual finite atlas, mixed geometric/Chern selector and remaining escape |
| [dual-selection.md](work/dual-selection.md) | Movable Chern–Dickson repair, finite auxiliary wall histories, rank-two re-marking, actual coefficient and model count |
| [reduced-envelope.md](work/reduced-envelope.md) | General finite-selfmap descent and a rational envelope allowed outside the movable cone |
| [relative-marking.md](work/relative-marking.md) | K3 fibre neighborhoods with infinite virtually regular symmetry, controlled absolute lift and the nonregular cocycle |
| [valuation-selection.md](work/valuation-selection.md) | High-degree walls at the computing valuation, local incidence bound and exact simultaneous descent certificate |
| [fibre-chern-selection.md](work/fibre-chern-selection.md) | Bounded nonbig base-pullback Chern value, shifted kernel antichain, actual atlas with arbitrary nonregular fibrewise symmetry |
| [k3-cocycle.md](work/k3-cocycle.md) | Relative cubic intercept, isotropic-face estimate, invariant actual selector and compact remaining contact regime |
| [local-wall-geometry.md](work/local-wall-geometry.md) | Vertical actual support, extension to a fibration morphism, uniform finite base centres and relative re-marking |
| [higher-rank-selection.md](work/higher-rank-selection.md) | Finite matrix/nef-history certificate, polyhedral-type scope and quantitative actual-Chern convex-hull certificate |
| [kernel-translation.md](work/kernel-translation.md) | Actual regular translations and full-rank parabolic dual reduction for every abelian surface fibration over a curve |
| [elliptic-kernel.md](work/elliptic-kernel.md) | Isotropic base class, proved semiampleness, actual abelian pencil switch and bounded-base-Chern selection for all fibrations |
| [elliptic-null-ray-gap.md](work/elliptic-null-ray-gap.md) | Retained numerical-only counterexample and its exclusion by the actual base's effective klt log Calabi–Yau boundary |
| [horizontal-selection.md](work/horizontal-selection.md) | Mixed-cubic inequality paying horizontal Chern cost, sector comparison and fixed-pencil descent obstruction |
| [volume-contact.md](work/volume-contact.md) | Finite relative lattice data and absolute lift envelope for bounded integral generic K3 degree, with explicit history coefficient |
| [source.md](work/source.md) | Pinned intake, the four requested proofs, primary references and the retained dependency correction |

The fixed-birational-class layer has advanced. Bounded representatives across all birational classes and the original global smooth deformation-finiteness assertion remain unproved.
