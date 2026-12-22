# Batch 002: quartic capture and repaired radiation geometry

Date: 2026-10-28, Asia/Shanghai. This continues cache batch 001, published at [608d15df703ab21d22a7a84adb26bc4275e3d9e3](https://github.com/TheorySwampland/research-atlas-cache/commit/608d15df703ab21d22a7a84adb26bc4275e3d9e3), from the unchanged source snapshot [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states).

**The original assertion remains unresolved.** This batch produces no positive eigenvalue at a new rank and no higher-rank absence theorem. It advances quantitative subproblems using the inherited physical estimates explicitly identified in each note.

## Main advance

Retaining the quartic potential in the exact gauge capture improves the full SU(2) positive point count to the endpoint exponent 18. The proof uses a fixed third moment, so its improvement does not rely on taking a limit in the order of a decay estimate.

The preceding batch proved that the old radiation packet cannot meet the proposed component target. This batch constructs a different admitted space, with a shorter longitudinal side and fewer longitudinal modes, for which the entire radiation component does meet that target. The original physical source, observation radius, energy window, and resolvent height remain fixed. The actual comparison with the compact physical lift is still a separate unresolved operator.

The actual finite-column threshold flux is also shown to intertwine all sixteen supercharges. This reduces its undetermined part to a map between supermultiplet multiplicity spaces. A fully explicit charge-recoupling example explains why that new structure alone does not force the flux to vanish.

For the independent core-tail question, a new one-sided quadratic residual identity replaces the exact boundary-kernel test by a strict finite certification margin. Its actual physical matrices and exterior constants still need evaluation.

## Endpoint SU(2) point count

Let \(P_M^{\mathrm p,+}=\mathbf1_{(0,M]}(H_2)P_{\mathrm p}(H_2)\). The new result is

\[
\boxed{\operatorname{rank}P_M^{\mathrm p,+}\le C(1+M)^{18}.}
\]

It includes the full Clifford fiber, all ordinary rotation types, both parities, and every physical eigenvector multiplicity. The sole inherited decay input needed for this count is the fixed third-moment estimate

\[
H_2\psi=E\psi,\quad E>0
\quad\Longrightarrow\quad
\|\langle X\rangle^3\psi\|
\le C(1+E)^4\|\psi\|.
\]

That input is an inherited research estimate, explicitly sourced in the [full proof](../work/gauge-capture-asymptotic.md). Its validity is not independently established in this batch.

The new argument keeps the original ambient \(9\times3\) SU(2) coordinate matrix \(X\). With quartic potential \(U(X)\) and gauge inertia \(\mathsf I_X=|X|^2I-X^tX\), exact Haar projection gives

\[
\int_{SU(2)}e^{-K^2|X-\operatorname{Ad}(g)X|^2/4}\,dg
\le C\det(I+K^2\mathsf I_X)^{-1/2}.
\]

A quaternion calculation proves this bound through every stabilizer stratum. A largest-column Fubini decomposition then gives the integrable singular volume estimate

\[
\int_{\substack{|X|\asymp r\\U(X)\le S}}
(\det\mathsf I_X)^{-1/2}\,dX
\le C\min\{r^{24},S^{15/2}r^{-6}\}.
\]

No gauge fixing or removal of the commuting locus is involved. In sixteen transverse variables the only new singular factor is \(|v|^{-1}\), which is integrable.

On an annulus of radius \(r\), choose potential height \(S\asymp1+M+r\) and Gaussian momentum scale \(K^2\asymp1+M+r\). The localized eigenfunction identity pays both the original kinetic energy and the derivative of this potential cutoff. The losses sum with their actual shell masses, without a logarithmic factor. The resulting full physical capture satisfies

\[
\operatorname{Tr}_{\mathrm{phys}}\mathcal C_{M,R}
\le C\bigl((1+M)^{18}+R^{27/2}\bigr).
\]

The inherited third moment permits the common capture radius \(R\asymp(1+M)^{4/3}\). Both terms are then of order \((1+M)^{18}\). Every actual eigenvector below \(M\) has a fixed positive capture, and the positive trace bounds the size of every finite orthonormal eigenvector family. No moment assumption is made on a combination of vectors at different energies.

The following consequences use the additional fixed-moment and scalar-current inputs stated in the same note:

| Quantity | Cache batch 001 | Cache batch 002 |
| --- | --- | --- |
| Full SU(2) positive point multiplicity | \(C_\eta(1+M)^{36+\eta}\) | \(C(1+M)^{18}\) |
| Positive-band \(s\)-moment norm | \(C_{s,\epsilon}(1+M)^{s+19+\epsilon}\) | \(C_s(1+M)^{s+10}\) |
| Positive-band \(3/2\)-moment and adapted current norm | \(C_\epsilon(1+M)^{41/2+\epsilon}\) | \(C(1+M)^{23/2}\) |
| SU(3) threshold-free interval width and separation in \([M,2M]\) | \(c_\eta M^{-35-\eta}\) | \(cM^{-17}\) |
| Associated scalar current margin | \(c_\eta M^{-71-2\eta}\) | \(cM^{-35}\) |

There are also point-subspace Schatten bounds at \(ap>18\), and the corresponding weak endpoint class. No sharp Weyl asymptotic, numerical threshold location, higher-rank moment estimate, or quantitative physical LAP norm is inferred.

## A new admitted space that meets the radiation component target

Keep the original parameters

\[
p=1+M,\qquad E\in[M/2,M],\qquad
L=2^{4835}p,\qquad
\zeta=2^{-19500}\sqrt M\,p^{-5},\qquad
\kappa_*=2^{-14672}p^{-4}.
\]

Write \(b=L/64\), \(s=2^{40}+8\log(2p)\), and \(N=\lfloor\sqrt s/2^{18}\rfloor\ge4\). The new rectangle has longitudinal length \(a=b/32\), with its other seventeen lengths still \(b\). Retain \(n=\lfloor N/4\rfloor\) longitudinal sine modes and \(N\) modes in each transverse direction, together with the full positive free-charge fiber and complete six-copy Weyl extension. Its dimension is

\[
\dim\mathscr K_\parallel=2^{15}nN^{17}\ge2^{49}.
\]

The new first-order charge width satisfies

\[
\|(S-\sqrt E)T_\parallel\|
\le\frac{576\pi}{\sqrt2}\frac NL
<\frac{2^{11}N}{L}.
\]

This fits within the original physical admission budget. The smaller box preserves all support and root-separation requirements, and the full compact correction and exact Gram normalization produce an isometry \(U_\parallel\) with

\[
\|\mathcal C_{\rm weak}U_\parallel-U_\parallel\|<\tfrac18,
\qquad
\|B_z\mathcal C_{\rm weak}U_\parallel-B_zU_\parallel\|
<\kappa_*/256.
\]

The new free-space estimate handles arbitrary mixtures in this entire space. Its key uniform bound is

\[
\int_{\mathbb R}
\frac{\zeta^2}{(q^2/2-e')^2+\zeta^2}\,dq
\le\sqrt2\pi\sqrt\zeta,
\qquad e'\in\mathbb R.
\]

It remains valid at the turning point, where a positive-energy Jacobian bound alone would fail. Combined with the exact Fourier tails of the zero-extended sine functions, it proves

\[
\|\zeta(K-z)^{-1}T_\parallel\|^2
\le\frac{6\zeta a}{\sqrt{2E}}
+\frac{2^{15}n^3\sqrt\zeta}{a^3(2E)^2}
\le(3/8+2^{-9500})\kappa_*.
\]

The full Weyl interference is paid by the explicit factor six. The bound has no transverse-mode or Clifford-dimension loss, and it requires only the actual first-order domain of the sine profiles.

The inherited exact Cartan intertwiner therefore gives

\[
\boxed{
\|B_zW_{\rm C}T_\parallel\|^2
<\frac{25}{64}\kappa_*<\frac12\kappa_*.
}
\]

This repairs the component target by changing the space. The old-space lower bound from batch 001 remains valid.

The literal remaining comparison is

\[
D_\parallel=U_\parallel-W_{\rm C}T_\parallel,\qquad
B_z\mathcal C_{\rm weak}U_\parallel
=B_zW_{\rm C}T_\parallel+B_zD_\parallel+\mathcal E_\parallel.
\]

A sufficient unproved estimate would be

\[
\|B_zD_\parallel\|\le\frac1{16}\sqrt{\kappa_*}.
\]

Together with the established terms it would yield the full admitted-space coefficient \(177/256<1/\sqrt2\). The complementary input \(B_z\mathcal C_{\rm weak}(1-U_\parallel U_\parallel^*)\) would still require control. Strong wave-operator convergence supplies neither missing estimate at the fixed physical radius.

See [longitudinal-radiation-repair.md](../work/longitudinal-radiation-repair.md), its [exact arithmetic script](../script/check-radiation-repair.py), and the [recorded certificate](radiation-repair-certificate.json).

## Complete-supercharge structure of the actual threshold flux

Fix the same global physical column throughout, retain a complete child energy-\(e\) block including the center Clifford carrier, and let

\[
\mathscr T_e:\ker(H_3-e)\longrightarrow\operatorname{Ran}P_e
\]

be the canonical source-integral flux from batch 001. The new statement is

\[
\boxed{\mathscr T_eQ_\alpha=q_{e,\alpha}\mathscr T_e,
\qquad \alpha=1,\ldots,16.}
\]

The proof establishes a decay estimate for the complete adjoint charge defect on an actual eigenvector:

\[
\|\langle C\rangle^s\zeta_0
(I^*Q_\alpha-S_{P,\alpha}I^*)\Psi\|
\le C\mathfrak M_b(\Psi),
\qquad s<b+\tfrac14.
\]

It retains the full fast correction and exact Gram, the actual bare physical charge graph, the normal-form commutator, and the neutral response. In particular the normal-form commutator includes its matrix-principal second derivative. The inherited actual-eigenvector derivative ladder pays this term; it is not declared a scalar first-order commutator.

The available parent moment \(b<5/2\), for every charge partner as well as the original eigenvector, lets this adjoint defect cross the monopole's critical weight. The exact low-pass product rule retains the collar charge current. Comparing the critical \(r^{-7}\) coefficient then proves the displayed intertwining identity.

Normalize all charges by \(\sqrt e\). The resulting sixteen complex Clifford generators have irreducible dimension \(256\). Consequently

\[
\operatorname{rank}\mathscr T_e\in256\mathbb N_0,
\]

and every nonzero singular value has multiplicity divisible by \(256\). The coefficient of the critical logarithmic norm is constant along every normalized charge orbit. These conclusions do not require the parent eigenspace itself to have finite dimension.

An explicit smooth momentum-dependent unitary recouples the child and center charges. Multiplying that unitary by the threshold symbol \(1/(|p|^2/2)\) gives a nonzero monopole with all sixteen charge defects Schwartz. Thus even this strong charge compatibility alone cannot set the monopole to zero. That coefficient example is not an actual physical eigenstate.

The full proof and the exact distinction from an arbitrary-input operator source theorem are in [threshold-charge-flux.md](../work/threshold-charge-flux.md).

## A finite residual certificate for ground-tail incidence

The preceding exact core asymptotic leaves the actual compact-source overlap \(GT\) unevaluated. Under the source-authorized unique-ground-state theorem,

\[
\lim_{L\to\infty}L^{11}\lambda_1(L)
=\frac2{11}\|GT\|^2,
\qquad
GT=-\frac{11}{2}\mathsf A^*1.
\]

The new [core-incidence-certificate.md](../work/core-incidence-certificate.md) gives a sufficient finite test for this overlap. No actual positive margin has been computed.

Place the physical matching interface outside the compact support of \(T\). The observable on a boundary trace becomes the interior row \(\tau(b)=\langle T,P_i b\rangle\). Choose a finite smooth boundary frame and trial Poisson fields \(U_i,U_e\) with exactly matching traces. With their full equation residuals \(R_j=HU_j\) and all sixteen physical charges in the Gram matrix, the exact identity is

\[
\boxed{
PMP=\mathsf Q_U-R_i^*E_iR_i-R_e^*E_eR_e.
}
\]

The correction is nonnegative and quadratic in the residuals. The fields need not match normal derivatives, and they are not assumed to be in the global operator domain. Their common trace is enough for the full physical form identity.

An interior Dirichlet lower bound and the complete exterior weighted inverse bound supply a positive residual matrix \(\mathsf E\). For certified high-boundary bounds

\[
\mathsf D\ge d_0,\qquad
\|\mathsf B\|\le b_0,\qquad
\|\tau Q\|\le t_H,
\]

and a finite Gram integration error \(\epsilon_Q\), set

\[
\mathsf Q_+=\widehat{\mathsf Q}+\epsilon_Q I,\qquad
\Delta=\|\mathsf E\|+\frac{b_0^2}{d_0}+2\epsilon_Q.
\]

The exact Schur matrix is needed only in the proof; it is not a numerical input. Its difference from \(\mathsf Q_+\) lies between zero and \(\Delta I\). If the second finite eigenvalue satisfies \(q_2>\Delta\), write \(e_1\) for the first finite eigenvector and \(\eta=\sqrt{\Delta/q_2}\). The strict margin

\[
\boxed{
\mathfrak m=
\sqrt{1-\eta^2}|te_1|
-\eta\|t(1-e_1e_1^*)\|
-e_\tau-t_Hb_0/d_0
}
\]

uses only finite eigendata and certified errors. Here \(t\) approximates the actual source row, with error \(e_\tau\). A positive \(\mathfrak m\) proves \(GT\ne0\). With a separately certified physical Poisson norm \(C_P\), it also gives

\[
\|GT\|\ge
\frac{\mathfrak m}{C_P\sqrt{1+(b_0/d_0)^2}}.
\]

The high-boundary lower bound is not supplied by merely declaring an elliptic remainder bounded. A specified trial collar extension gives the quantitative route

\[
\|M-\Lambda\|
\le q_0+r_i^2L_i^2+r_e^2L_e^2,
\]

where the right side consists of actual collar coefficient bounds, form residuals, and local energy constants. The note states the spaces and the checks needed to certify those constants. It also proves eventual detection if \(GT\ne0\) and the required enclosures can be refined.

All physical matrices, exterior constants, and the strict margin remain unevaluated. This is a new residual certification scheme, not a completed BFSS nonvanishing certificate. It avoids trying to infer a threshold atom from finitely many negative-energy or heat responses without controlling near-zero continuum leakage.

## Verification and completion boundary

The new analytic arguments received targeted checks at their concrete risk points. These checks do not constitute a separate validation of every inherited physical theorem:

- The quartic capture check retained the singular gauge strata, potential-cutoff derivative, and shell masses. The endpoint count uses only the inherited fixed third moment.
- The radiation proof was checked independently for the exact quartic integral, true sine Fourier tails, arbitrary mixtures, all Weyl cross terms, and the unchanged physical admission budget. Its rational arithmetic certificate passes; it is not a BFSS numerical simulation.
- The threshold proof received a separate check of fixed-column localization, matrix principal commutators, actual eigenvector derivatives, and the critical-weight argument. That check identified a missing second-jet explanation in the first draft. The final note supplies a new finite-gap projection, Kato-phase, Gaussian-moment, and actual normal-chart proof of that step.
- The core certificate was checked for the one-sided quadratic error, actual residual spaces, collar-to-energy estimate, high-boundary return, source approximation error, and normalization of a physical ground vector. Its numerical inputs are explicitly marked unfinished.

New source dependencies and their pinned blob identifiers are recorded in [source-batch-002.json](../input/source-batch-002.json). The earlier batch report received one LaTeX delimiter correction; its mathematical claims are unchanged.

The next concrete tasks are to bound the actual physical radiation comparison and complementary source, evaluate a physical core residual certificate, or derive a dynamical nonvanishing/vanishing result for the threshold multiplicity map. The improved counting and threshold margins are available for those tasks. None of these deductions settles the unbounded positive point spectrum assertion at fixed \(N\ge3\).


