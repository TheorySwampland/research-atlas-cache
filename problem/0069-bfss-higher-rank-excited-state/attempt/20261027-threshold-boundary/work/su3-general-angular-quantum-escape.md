# Quantum radius obstruction on every positive-threshold angular ray

Date: 2026-10-28. Batch 018. Status: analytic consequence for full physical SU(3) state families of the global classical minimum. Only the final interpretation relative to actual essential thresholds uses the separately identified source theorem. No eigenstate is constructed and no quantum absence theorem is asserted.

## Result

Use the undeformed gauge-singlet Hamiltonian on all 72 bosonic coordinates and the entire physical fermion fiber,

\[
H_3=-\tfrac12\Delta_X+V_B(X)+V_F(X),\qquad
\|V_F(X)\|\le16\sqrt3\,|X|.
\tag{1}
\]

The operator bound is from [charge occupation localization](charge-occupation-localization.md), equation (5), not a vacuum expectation or a fast-mode truncation.

Let k_j tend to infinity and let Psi_j be normalized physical highest-weight vectors of ordinary Spin(9) type rho^(j), with

\[
\rho^{(j)}/k_j\longrightarrow\Lambda=(a,b,c,d),
\quad a\ge b\ge c>0,\quad 0\le d\le c.
\tag{2}
\]

Assume their complete energies divided by k_j^(4/3) are bounded and impose the explicit family hypothesis

\[
\limsup_j k_j^{-1/3}\langle |X|\rangle_{\Psi_j}\le C,
\qquad 0<C<\infty.
\tag{3}
\]

This is the first radius expectation, not the L2 norm of |X|Psi. C is a hypothesis on the family, not the old unevaluated energy-band constant C_M assigned a guessed value.

When a>b, the explicit new estimate is

\[
\boxed{\liminf_j q_3[\Psi_j]/k_j^{4/3}
\ge F(b,c,d)+\frac{a^2-b^2}{2C^2}>F(b,c,d).}
\tag{4}
\]

When a=b there is still a strict excess. Let Delta_Lambda(R)>0 be the compact-radius gap in the [classical theorem](su3-global-angular-minimum.md), equation (20). For any R>C,

\[
\boxed{\liminf_j q_3[\Psi_j]/k_j^{4/3}
\ge F(b,c,d)+(1-C/R)\Delta_\Lambda(R)>F(b,c,d).}
\tag{5}
\]

No new closed formula for Delta is claimed at a=b with otherwise unequal weights. Its positivity is proved by compact classical minimization and the strict global inequality, not added as an assumption. The previous explicit formulas on the two equal rays remain valid. The result covers every fixed limiting ray with positive third coordinate, but asserts no uniform positive excess as that coordinate tends to zero.

## 1. Scaling and full phase-space tightness

Put h_j=1/k_j and use the unitary scaling

\[
u_j(Y)=k_j^{12}\Psi_j(k_j^{1/3}Y).
\]

Exactly as in [batch 017](su3-equal-angular-quantum-escape.md),

\[
\frac{q_3[\Psi_j]}{k_j^{4/3}}
=\frac12\|h_j\nabla_Yu_j\|^2+
\int V_B(Y)|u_j|^2\,dY+
 h_j\int\langle u_j,V_F(Y)u_j\rangle\,dY.
\tag{6}
\]

The full Yukawa term has magnitude at most \(16\sqrt3 h_j(C+o(1))\), so it tends to zero. The kinetic and quartic forms are separately finite and uniformly bounded. For charge-form-domain vectors this follows first with compact radial cutoffs, then by bounding the negative Yukawa integral by its first moment and passing to the limit. No cancellation of divergent positive forms is used.

The kinetic bound gives tightness in semiclassical momentum; the position tail is at most (C+o(1))/R outside |Y|<=R. A subsequence realizing the energy liminf therefore has a positive semiclassical measure nu on T*R^72 with **total mass one**, obtained by tracing the fixed finite fermion module. Moreover

\[
\int |Y|\,d\nu\le C.
\tag{7}
\]

The compactness and localized principal-symbol construction was supplied in the preceding quantum note, with its primary semiclassical reference. It works for arbitrary limiting Lambda. No Born--Oppenheimer reduction or channel approximation enters this argument.

## 2. Retain the whole angular tensor

The exact highest-weight equations are

\[
(h_jJ_{H_i}-\rho_i^{(j)}/k_j)u_j=0,
\qquad h_jJ_{E_\alpha}u_j=0\quad(\alpha>0).
\tag{8}
\]

Each rotation generator is its orbital first-order part plus a fixed fermion matrix, whose contribution after multiplication by h_j is O(h_j). Testing (8) with arbitrary compact phase-space symbols shows that the measure is supported on the complete canonical angular tensor with skew parameters Lambda. All Cartan components are fixed; each complex root symbol vanishes, so both corresponding real non-Cartan components vanish. Merely fixing a Casimir or four mean angular components would not be sufficient.

The exact physical Gauss equations similarly put the support on the classical Gauss-zero set. The new classical lower theorem would remain valid without using this last restriction.

Nonnegativity of the separate kinetic and quartic forms and compact-symbol lower semicontinuity give

\[
\liminf_j q_3[\Psi_j]/k_j^{4/3}\ge\int H_B(Y,\Pi)\,d\nu.
\tag{9}
\]

The entire Yukawa term in (6) was paid by the stated moment hypothesis. It is not declared negligible for families without that hypothesis.

## 3. Distinct largest weights: integrate the global inverse-square gap

On the measure support, equation (4) of the classical theorem gives

\[
H_B(Y,\Pi)\ge F(b,c,d)+\frac{a^2-b^2}{2|Y|^2}.
\tag{10}
\]

The nonzero angular tensor excludes Y=0. Jensen's inequality for r -> r^(-2), together with unit mass and (7), yields

\[
\int |Y|^{-2}\,d\nu
\ge\left(\int |Y|\,d\nu\right)^{-2}\ge C^{-2}.
\tag{11}
\]

This remains valid when the inverse-square integral is infinite. The mean radius of a unit measure on this support cannot be zero. Equations (9)–(11) prove (4), with no unspecified dimension-dependent constant in the added term. Using the global inverse-square inequality avoids the loss from discarding exterior probability and requires only the first radius moment.

## 4. Repeated largest weights

At a=b the extra term in (10) is zero and cannot be used to claim a positive explicit number. Instead the classical theorem gives H_B>=F everywhere on the constraint and H_B>=F+Delta_Lambda(R) on |Y|<=R, with Delta_Lambda(R)>0. Equation (7) places at least 1-C/R of the measure in that ball. Integrating proves (5).

This covers all ties among the angular parameters. It does not claim that the non-sharp gap is uniform near the boundary c=0. The strict inequality on each fixed positive-threshold ray is all that is needed below.

## 5. Consequence for actual subthreshold eigenstate families

The separate inherited premise is the sharp **full-operator ordinary-sector** threshold asymptotic

\[
\frac{\inf\sigma_{ess}(H_{3,\rho^{(j)}})}{k_j^{4/3}}
\longrightarrow F(b,c,d),\qquad \rho^{(j)}/k_j\to\Lambda,\quad c>0.
\tag{12}
\]

Its pinned statement is [SU(2) semiclassical trial and sharp SU(3) threshold](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-semiclassical-trial.md), equation (4), with the source's exterior and lower-bound dependencies. Those research proofs are not independently re-audited here. A channel-model formula alone is not substituted for (12).

Under (12), every family of actual eigenstates in these ordinary sectors with energies below their respective essential thresholds must satisfy

\[
\boxed{k_j^{-1/3}\langle |X|\rangle_{\Psi_j}\longrightarrow\infty.}
\tag{13}
\]

A bounded subsequence would satisfy (3), and (4) or (5) would contradict the upper limiting energy from (12). Infinite first moments are allowed in this conclusion.

Changing the magnetic component cannot evade the eigenstate statement. An ordinary isotypic space factors as V_rho tensor its multiplicity space, and H and the positive radial observable act trivially on V_rho. For an energy eigenvector with bounded moment, one nonzero multiplicity component has no larger normalized radial moment. Pair it with a highest-weight vector; its energy is unchanged and the preceding argument applies. This selection is stated for eigenvectors, all of whose multiplicity components have the same energy, not as a simultaneous energy-and-moment selection for an arbitrary mixed trial.

Equation (13) is first-moment divergence, not escape of all probability from every scaled ball. It proves neither existence of a subthreshold state nor absence of a quantum bound state at a second separation scale. It says nothing by itself about unbounded radial excitation within one fixed angular label. Ordinary and superspin labels have not been equated.

## Research consequence

The compact-core leading-order obstruction now covers every fixed positive-threshold angular ray, not merely the two equal rays or a finite sample of unequal weights. A genuinely quantum subleading interaction at a noncompact scale, an embedded-state mechanism, or another angular scaling regime is still possible. The new theorem does not decide those mechanisms or the original all-rank positive-point-spectrum assertion.

This continuation adds no generic detector, illustrative quantum example, numerical diagonalization, independent audit or research script. It transfers the new classical inequality through the already established full-operator semiclassical argument and isolates exactly where the separate threshold premise enters.
