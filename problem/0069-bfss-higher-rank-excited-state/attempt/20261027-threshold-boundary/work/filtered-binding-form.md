# A finite binding form on locally filtered exact superspin trials

Date: 2026-10-28. Cache batch: 010. Status: explicit finite trial-space construction and conditional variational implication. No actual trial matrix has been shown to lie below a physical threshold. The higher-rank point-spectrum assertion remains unresolved.

## A different use of the complete-charge construction

The [preceding batch](multiplet-binding-certificate.md) controlled unwanted Clifford alignment by the residual gap 15a^2/64. The [local polynomial filter](local-superspin-filter.md) now annihilates every intermediate alignment branch exactly. Its surviving two branches have the same physical superspin label, and a fixed auxiliary chirality selects one multiplicity copy. This permits an ordinary energy Rayleigh test on the filtered image, with no alignment-error allowance.

This is not a proof that the new trial quotient is smaller, a computational speedup, or a higher-rank binding result. The filter has high differential order and can amplify high physical energies. That cost is quantified below.

## Exact finite trial map

Let S_m:C^s -> HS(F,H_phys) be an isometric finite seed map whose physical columns have total Hermite occupation at most m. Require exact gauge invariance, an exact diagonal Spin(9) isotypic label lambda, and the auxiliary condition U Gamma=epsilon U. The diagonal action and this constant auxiliary condition commute with the oscillator cutoff. Any exactly known finite subspace satisfying them can be used; an upper variational test does not require the entire cutoff space.

Use the filter

\[
\mathcal Z=c_8^{-1}\prod_{j=0}^{7}
\left(\mathcal A^2-\frac{j^2}{64}\mathbb H\right)
=\mathbb H^8\mathcal E,
\qquad \mathcal A U=\frac1{16}\sum_\alpha Q_\alpha U\gamma_\alpha.
\tag{1}
\]

All applications are to global physical Schwartz maps. Set

\[
\Phi_m=\mathcal ZS_m,\qquad
\mathsf G_m=\Phi_m^*\Phi_m,
\qquad
\mathsf E_m=\frac1{16}\sum_{\alpha=1}^{16}
(Q_\alpha\Phi_m)^*(Q_\alpha\Phi_m).
\tag{2}
\]

The adjoints in (2) are for the finite coefficient space and the Hilbert--Schmidt physical output. Every charge acts on the physical columns, not on the auxiliary index. Both matrices are finite and positive, and

\[
y^*\mathsf E_my=\langle\Phi_my,\mathbb H\Phi_my\rangle.
\tag{3}
\]

G_m can be singular because the filter has a large exact kernel. Work on a coefficient subspace on which G_m is strictly positive, or quotient by its exact kernel. A square root of a singular Gram must not be inverted without this step.

On the filtered image there is a unitary identification with the actual positive-energy superspin multiplicity space, supplied by the companion's iota_epsilon. Thus (2) is a variational form for the original h in that superspin component, not an energy form for an alignment-penalized model.

## A strict finite matrix inequality and its physical consequence

Assume an independently valid full-operator threshold

\[
\inf\sigma_{\rm ess}(h|_{\mathcal M_N[\lambda]})\ge T_\lambda>0.
\tag{4}
\]

The threshold is for the positive physical multiplicity operator, retaining all ordinary types contributing to the superspin label. A channel-model threshold or a finite-ball eigenvalue is not a substitute.

Suppose an r-dimensional coefficient subspace has

\[
\boxed{\mathsf G_m\succeq gI\quad(g>0),\qquad
\mathsf E_m\preceq q\mathsf G_m,\qquad q<T_\lambda.}
\tag{5}
\]

The normalized filtered image then gives r independent trial vectors in M_N[lambda] with energy form at most q. The min--max principle and (4) imply

\[
\boxed{\operatorname{rank}\mathbf1_{(0,q]}(H_N)\ge256r.}
\tag{6}
\]

More precisely, the indicated states lie in the physical superspin sector lambda; the displayed total rank bound is weaker. Different states can occur at different energies. If the seed subspace is not the whole isotypic representation, r is still its full trial dimension, not an assumed representation multiplicity.

For the proof of positivity, every filtered column is orthogonal to the physical zero space, and the target operator h acts on the positive spectral space. A positive essential threshold prevents an accumulation at zero in that sector. The spectral projection below q is therefore finite rank and consists of strictly positive eigenvalues. No zero-mode uniqueness theorem is used. The spectral eigenvectors are in the original operator domain; the trial vectors are not identified with exact eigenvectors.

Compared with the preceding residual test, (5) contains neither an adjustable charge center a nor a minimum with 15a^2/64. This removes an alignment obstruction by changing the trial construction and the observable. It is not a numerical improvement factor for an unchanged matrix or trial.

For SU(3), the source [low-rank superspin channel](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/low-rank-superspin-channel.md), equation (11a), supplies an inherited qualitative full-operator threshold when lambda_3>6. Its proof chain has not been independently audited here and its constants remain unevaluated. Its different channel-model equation (11) is not used as (4). The filter is valid at all fixed ranks, but availability of a useful positive threshold is rank- and label-dependent.

## Full rectangular implementation

Let U_q be a complete physical Hermite/auxiliary orthonormal frame of occupation <=q. Write A^(r,q)=U_r^* A U_q, H^(r,q)=U_r^* mathbb H U_q. For q=m+4j define the rectangular step

\[
\mathsf B_{q,j}=
\mathsf A^{(q+4,q+2)}\mathsf A^{(q+2,q)}
-\frac{j^2}{64}\mathsf H^{(q+4,q)}.
\tag{7}
\]

The entire polynomial image is exactly represented by

\[
\mathsf Z_m=c_8^{-1}
\mathsf B_{m+28,7}\cdots\mathsf B_{m+4,1}\mathsf B_{m,0}.
\tag{8}
\]

Indeed A raises occupation by at most two, so its first intermediate output in each factor is contained in q+2 and its final output in q+4. H raises it by at most four. Replacing the two rectangular A matrices by the square of its q-level compression would not compute (7).

If auxiliary chirality is used to reduce storage, each intermediate A step must use the opposite chirality, since A anticommutes with right Gamma. The two-step factor returns to the original chirality. An exact diagonal-label reduction is compatible with A and H, but only when all required states in that label are retained along each polynomial application.

After applying (8) to the seed coefficient map, the normalization matrix needs output occupation <=m+32. For the energy matrix, stack the sixteen full physical charge matrices from m+32 to m+34, each scaled by 1/4. Their squared norm is precisely (2). A single Q_alpha need not preserve the diagonal Spin(9) label, so its output labels cannot be projected back to the seed label before taking the norm. Keeping the complete physical output is a sufficient implementation.

A full Hamiltonian residual, if separately wanted, requires occupation <=m+36. The energy-form computation here does not need that operator residual. The 32/34/36 bounds concern different objects and should not be conflated.

These exact support statements replace an unknown omitted-row tail by finite rows. They do not make the resulting full physical representation small. The auxiliary fiber, gauge singlet basis, and all polynomial intermediate output remain part of the computation.

## Certified denominator and numerator

For an exact seed subspace, let X denote the exact output matrix of Phi_m in its full finite orthonormal frame, and T the exact scaled charge stack for that output. Suppose certified approximations satisfy

\[
\|\widehat X-X\|\le\epsilon_X,\qquad
\|\widehat T-T\|\le\epsilon_T.
\]

Including any certified finite integration or arithmetic errors in epsilon_G^0,epsilon_E^0, valid Gram bounds are

\[
\delta_G=2\|\widehat X\|\epsilon_X+\epsilon_X^2+\epsilon_G^0,
\qquad
\delta_E=2\|\widehat T\|\epsilon_T+\epsilon_T^2+\epsilon_E^0.
\tag{9}
\]

For instance, the strict finite inequalities

\[
\widehat{\mathsf G}_m-\delta_G I\succeq gI>0,
\qquad
\widehat{\mathsf E}_m+\delta_E I
\preceq q(\widehat{\mathsf G}_m-\delta_G I),
\quad 0\le q<T_\lambda,
\tag{10}
\]

imply (5). The positive denominator is indispensable; near annihilation by Z can make the normalization ill-conditioned.

There is an explicit operator-error budget for (8). If ||B_hat_j-B_j||<=epsilon_j and ||B_hat_j||<=b_j, a telescoping product gives

\[
\|\widehat{\mathsf Z}_m-\mathsf Z_m\|
\le c_8^{-1}\sum_{j=0}^{7}\epsilon_j
\prod_{\ell>j}(b_\ell+\epsilon_\ell)
\prod_{\ell<j}b_\ell.
\tag{11}
\]

The products use the appropriate rectangular source and target frames; their operator norms compose. Assembly errors in A and H must first be included in epsilon_j. Seed/frame errors and any failure of exact gauge or symmetry membership require separate enclosures. A rounded approximately symmetric vector is not simply declared to belong to the exact sector.

## The genuine cost: high-energy amplification

Let an exact seed U satisfy the auxiliary condition, and write E U=iota_epsilon(v). When ZU is nonzero, its normalized physical energy quotient is

\[
\boxed{\mathcal R_Z(U)=
\frac{\langle v,h^{17}v\rangle}{\langle v,h^{16}v\rangle}.}
\tag{12}
\]

For the polynomial-core seeds these moments are finite. Equation (12) follows because the filtered multiplicity vector is h^8 v, not v. Consequently

\[
\mathcal R_Z(U)\ge
\frac{\langle v,hv\rangle}{\|v\|^2}.
\tag{13}
\]

To prove this, use the positive spectral measure mu of v. The difference after multiplication by the positive denominators is

\[
\frac12\iint(e-f)(e^{16}-f^{16})\,d\mu(e)d\mu(f)\ge0.
\]

The comparison is to the exactly projected seed E U, not to the original unfiltered U, whose intermediate branches have been removed. The inequality shows why the filter is not itself a binding mechanism: it removes angular contamination while, within the surviving spectral measure, favoring high energies. A low-energy seed or a separately controlled spectral prefilter is still required. Applying an unchecked approximate inverse of H^8 would undo the local construction and is not part of this theorem.

There is also no claim that every nonzero filtered image has a useful Rayleigh quotient, or that finite Hermite images have been proved form-dense in the target superspin sector. The companion's non-invisibility result supplies overlap with each actual eigenmultiplet, which is a weaker statement.

## What has been closed, and what has not

The closed step is the construction of exact, local, finite-output trial maps with the actual physical superspin label and no ground contribution. It replaces the previous alignment-gap condition by exact algebraic filtering and gives an explicit full-output matrix implementation with a normalization error budget.

The unresolved step is still physical binding: a valid quantitative full-operator threshold and an actual nonzero filtered trial whose complete energy form lies below it. No matrix in (2), strict inequality in (5), eigenvalue, or numerical threshold is evaluated here. No new physical or synthetic example, simulation, or numerical check script was added. Internal analytic verification is not independent review or formal proof verification.
