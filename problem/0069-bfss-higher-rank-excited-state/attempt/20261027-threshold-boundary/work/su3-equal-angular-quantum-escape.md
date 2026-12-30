# A quantitative radius-budget obstruction for physical high-angular SU(3) states

Date: 2026-10-28. Batch 017. Status: analytic consequence of the new global classical theorem for the original full physical quantum operator. The last interpretation in terms of the actual essential threshold additionally uses a precisely identified inherited theorem. No new eigenstate and no quantum absence result are claimed.

## Result

Use the undeformed gauge-singlet SU(3) Hamiltonian with all 72 bosonic coordinates and the complete fermionic Clifford module,

\[
H_3=-\tfrac12\Delta_X+V_B(X)+V_F(X).
\]

The already proved full-fiber estimate is

\[
\|V_F(X)\|\le16\sqrt3\,|X|.
\tag{1}
\]

It is an operator bound, not a selected-vacuum expectation; see [charge occupation localization](charge-occupation-localization.md), equation (5).

Fix m=3 or m=4. Put \(\Lambda_3=(1,1,1,0)\), \(\Lambda_4=(1,1,1,1)\), and

\[
e_3=3\,2^{-2/3},\qquad e_4=9\,2^{-4/3}.
\]

Let k_j tend to infinity, and let Psi_j be normalized physical **highest-weight vectors** of ordinary Spin(9) type rho^(j), with

\[
\rho^{(j)}/k_j\longrightarrow\Lambda_m.
\tag{2}
\]

Assume their full energy forms are bounded on the k_j^(4/3) scale and, for one fixed C>=1,

\[
\boxed{k_j^{-1/3}\int |X|\,|\Psi_j(X)|^2\,dX\le C.}
\tag{3}
\]

This is an explicitly imposed uniform first-moment budget for a trial or state family, not a previously unknown all-band constant being assigned a value. Then

\[
\boxed{\liminf_{j\to\infty}\frac{q_3[\Psi_j]}{k_j^{4/3}}
\ge e_m+\delta_m(C),\qquad
\delta_m(C)=\frac{e_m}{2}
\left[\left(1+\frac1{32C^2}\right)^{2/3}-1\right]>0.}
\tag{4}
\]

The first moment here is the expectation of |X|, not the norm of |X|Psi. The conclusion applies to arbitrary physical fermionic superpositions and to every bosonic position rank. It is not restricted to Gaussian trials, a polynomial trial family, or the four-plane configurations of batch 016.

Consequently, if full energies on these angular rays satisfy

\[
\limsup_j q_3[\Psi_j]/k_j^{4/3}\le e_m,
\tag{5}
\]

their scaled first moments cannot have any bounded subsequence; they tend to infinity, with an infinite moment allowed. This is a radius-budget obstruction, not a statement that all probability mass escapes every scaled ball. An unbounded first moment alone would not justify that stronger assertion.

## 1. Exact scaling and the full fermion term

Let h_j=1/k_j and set

\[
u_j(Y)=k_j^{12}\Psi_j(k_j^{1/3}Y),\qquad \|u_j\|_2=1.
\tag{6}
\]

The exponent 12 is 72/6, so this is the unitary scaling in the actual bosonic dimension. Quartic homogeneity and the linear Yukawa term give the exact form identity

\[
\frac{q_3[\Psi_j]}{k_j^{4/3}}
=\frac12\|h_j\nabla_Yu_j\|^2+
\int V_B(Y)|u_j(Y)|^2\,dY+
 h_j\int\langle u_j,V_F(Y)u_j\rangle\,dY.
\tag{7}
\]

The moment assumption says int |Y||u_j|^2<=C. Equation (1) therefore bounds the last term in absolute value by 16 sqrt(3) C h_j, which tends to zero. No fast-mode projection, Born--Oppenheimer cancellation, or parity choice is used.

The kinetic and quartic forms in (7) are separately finite and uniformly bounded. For a physical form-domain vector this follows by first multiplying by compact radial cutoffs, using the constant-symbol charge localization identity, and bounding the negative Yukawa integral by its finite first moment. Fatou and weak lower semicontinuity then pass to the full space. Thus (7) does not subtract two infinite nonnegative forms.

The bounded kinetic term makes the semiclassical momentum laws tight, and the first position moment gives the uniform spatial tail bound

\[
\int_{|Y|>R}|u_j|^2\le C/R.
\tag{8}
\]

## 2. A probability measure retaining the exact angular constraint

Take a subsequence realizing a finite energy liminf. Standard semiclassical compactness, applied componentwise to the fixed finite Clifford module and then traced, produces a positive measure nu on T*R^72. The background result is Evans--Zworski, [Lectures on Semiclassical Analysis, version 0.2](https://math.mit.edu/~vwg/semiclassicalEvansZworski.pdf), Chapter 5, Theorems 5.2--5.4 (printed pp. 75--79). Only existence, positivity and compactly localized principal-symbol calculus are used. This is not a new general semiclassical-measure theorem.

Here the measure has total mass one. Indeed, (8) controls the position tail and the bounded h_j-gradient norm controls the momentum tail by a constant times P^(-2). Smooth position and momentum cutoffs consequently capture arbitrarily close to unit norm. Their product has the corresponding compactly supported principal symbol; its composition error tends to zero at each fixed cutoff. Equivalently one can use positive coherent-state phase-space smoothing. Neither a spatial nor a momentum mass defect remains. Lower semicontinuity also gives

\[
\int|Y|\,d\nu\le C.
\tag{9}
\]

Let J_A=L_A^orb+S_A be the full physical rotation generators. The S_A are fixed finite matrices. In a Cartan/root basis, the highest-weight equations are

\[
(h_jJ_{H_i}-\rho_i^{(j)}/k_j)u_j=0,
\qquad h_jJ_{E_\alpha}u_j=0\quad(\alpha>0).
\tag{10}
\]

The fermionic contributions after multiplication by h_j have norm O(h_j). Thus (10) fixes, in the limiting principal symbols, the four Cartan components of the entire orbital angular tensor and annihilates all its positive-root components. The root symbols are complex linear combinations of real angular components; their real and imaginary parts both vanish. The support of nu consequently has the complete canonical angular form with skew parameters Lambda_m, not merely the right quadratic Casimir or four prescribed commuting expectations.

For clarity, no global ellipticity hypothesis for an angular generator is being used here. Multiply each equation (10) by an arbitrary compactly microlocalized test operator and use principal-symbol composition on that compact set. The coefficients of L_A^orb are linear in Y, so the composition errors are O(h_j) after the localization. This gives int b*(ell_Hi-Lambda_m,i) dnu=0 and int b*ell_Ealpha dnu=0 for every compact test b. Positivity yields the stated support. The exact physical Gauss equations likewise put nu on the classical Gauss-zero set, because their finite fermion terms become O(h_j). The new classical lower bound would remain valid even without using this last restriction.

## 3. Energy lower semicontinuity and the strict excess

The nonnegative kinetic and quartic terms imply

\[
\liminf_j\left[\frac12\|h_j\nabla u_j\|^2+
\int V_B|u_j|^2\right]\ge\int H_B(Y,\Pi)\,d\nu.
\tag{11}
\]

One first truncates each nonnegative observable on compact phase-space sets, uses local quantization, and then increases the cutoffs. Equivalently apply the separate momentum-second-moment and position-potential lower-semicontinuity statements. No global higher position moment is assumed. The Yukawa contribution in (7) is o(1), so (11) bounds the original full energy liminf.

The [global classical theorem](su3-global-equal-angular-minimum.md) gives H_B>=e_m on this support, and on |Y|<=R gives the stronger bound

\[
H_B\ge e_m+\Delta_m(R),\qquad
\Delta_m(R)=e_m\left[\min\{\beta_m,(1+1/(8R^2))^{2/3}\}-1\right],
\]

where \(\beta_3=(27/16)^{1/3}\), \(\beta_4=(32/27)^{1/3}\). By (9), at least 1-C/R of nu lies in this ball for R>C. Consequently

\[
\liminf_j q_3[\Psi_j]/k_j^{4/3}
\ge e_m+(1-C/R)\Delta_m(R).
\tag{12}
\]

Take R=2C. For C>=1 the smaller factor in the definition of Delta is the second one for both m. Equation (12) becomes precisely (4). This positive quantitative margin is why bounded-radius concentration cannot be hidden in an unquantified little-o remainder.

To obtain the divergence conclusion, suppose the scaled first moments of a sequence satisfying (5) had a bounded subsequence. Apply (4) on that subsequence with a finite C>=1, contradicting (5). No assumption of eigenstate existence was used in this implication.

## 4. Interpretation relative to the actual quantum threshold

The source [SU(2) semiclassical trial and sharp SU(3) threshold](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-semiclassical-trial.md), equation (4), together with its identified exterior/lower-bound premises, asserts for ordinary physical types rho^(j)/k_j -> Lambda with Lambda_3>0 that

\[
\frac{\inf\sigma_{ess}(H_{3,\rho^{(j)}})}{k_j^{4/3}}
\longrightarrow F(\Lambda_2,\Lambda_3,\Lambda_4).
\tag{13}
\]

On the two rays here the right side is e_3 or e_4. This **full-operator ordinary-sector theorem** remains an inherited research premise; it has not been independently re-audited. Its channel-model precursor alone would not suffice for the next statement.

Under (13), every family of normalized highest-weight eigenvectors with energies strictly below those actual sector thresholds must satisfy

\[
\boxed{k_j^{-1/3}\langle |X|\rangle_{\Psi_j}\longrightarrow\infty.}
\tag{14}
\]

The same necessity applies to any highest-weight variational family whose energy is no greater than the corresponding threshold. The eigenvector statement does not need a preferred magnetic state: if an eigenvector within an ordinary isotypic component had a bounded radial moment, expand it in V_rho tensor its energy multiplicity space. One nonzero multiplicity component has no larger normalized radial moment. Pair that component with a highest-weight vector. Radial multiplication and H commute with rotations, so its energy is unchanged, and (4) gives the contradiction. Thus the conclusion is not evaded by changing the magnetic component inside an eigenspace.

No result here asserts that such subthreshold eigenvectors actually exist. Equation (14) constrains them if they do. It also gives no rate beyond divergence, no quantum absence at all large weights, and no statement for a fixed angular label while radial excitation tends to infinity. Ordinary Spin(9) and superspin labels are not identified with one another.

## Research consequence

The compact-core search on these two important angular rays now has an exhaustive obstruction at leading order, covering all color orientations, covariance anisotropies and position ranks. A family satisfying a uniform natural-scale first-moment budget has an explicit energy excess above the sharp breakup coefficient, even with its entire physical fermionic fiber retained.

The remaining possibilities include a genuinely noncompact high-weight family with a second separation scale, a subleading quantum binding mechanism in the separating channel, or a different unequal-angular ray. The old large-radius one-loop attraction cannot simply be substituted for the complete quantum Hamiltonian in any of those routes. No such mechanism has been proved here, and the original all-rank unbounded positive point-spectrum problem is still unresolved.

This batch uses analytic arguments only. No new numerical example, trial diagonalization, independent proof audit or formal verification was performed. The new first-moment condition is a hypothesis on the family being tested, not the earlier unevaluated C_M being silently made uniform in a growing energy band.
