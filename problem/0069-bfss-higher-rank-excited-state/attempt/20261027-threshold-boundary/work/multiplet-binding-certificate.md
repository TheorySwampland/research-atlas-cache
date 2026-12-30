# A finite full-multiplet binding certificate below a physical sector threshold

Date: 2026-10-28. Cache batch: 009. Status: conditional analytic positive-eigenvalue certificate. The charge-algebra gap is explicit; the sector threshold must be independently valid and the trial inequality must actually be proved. Neither a numerical threshold nor a successful trial is produced here. The original all-rank assertion remains unresolved.

## Why this is a different certificate

The earlier complete-frame and finite-ball tests were mainly negative certificates, or required an infinite uniformly compact sequence for a positive conclusion. An embedded eigenvalue cannot in general be certified merely from a few small residuals. A genuine essential gap in an exact reducing sector changes that logic: an upper variational bound below that gap suffices.

The obstacle is maintaining the exact superspin label with local trial data. The [complete-charge construction](complete-charge-matching.md) addresses it by using maps U:F->H_N, dim F=256, and

\[
\mathfrak l_a[U]=\frac1{16}\sum_\alpha
\|Q_\alpha U-aU\gamma_\alpha\|_{\rm HS}^2.
\tag{1}
\]

Its local diagonal Spin(9) action is R_N(g)U V(g)^*. On its exact Clifford-matching branch this action is the original physical superspin. Every other alignment branch has the explicit lower bound

\[
g_a=15a^2/64.
\tag{2}
\]

This note uses that gap to pay for not applying a nonlocal normalized-charge projector to the trial. Rayleigh--Ritz and spectral mapping are standard; the new interface is the complete local multiplet residual, its explicit alignment gap, and the consequent finite symmetry-adapted test.

## The indispensable threshold hypothesis

Fix a diagonal Spin(9) isotypic label lambda, and any additional commuting discrete label that is retained consistently. On the original positive physical space write

\[
\mathcal H_N^+=F\otimes\mathcal M_N,\qquad H_N=1_F\otimes h.
\]

Suppose a valid number T_lambda>0 satisfies

\[
\boxed{\inf\sigma_{\rm ess}(h|_{\mathcal M_N[\lambda]})\ge T_\lambda.}
\tag{3}
\]

All degeneracies of the representation are included. In particular, every compact spectral interval strictly inside (0,T_lambda) has finite-rank projection. This is a statement about the **actual full physical operator in its exact superspin sector**, not just a free channel Hamiltonian or a bounded-domain approximation.

For rank three the pinned source [low-rank superspin channel](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/low-rank-superspin-channel.md), equation (11a), derives such a positive full-operator threshold for lambda_3>6 from its ordinary exterior theorem. Its source equation (11) is only a channel-model bound and must not be substituted for (3). The full-operator result is an inherited research claim whose proof chain is not independently audited here. Its constants are qualitative in that source; no numerical value is invented in this batch.

## Explicit essential gap of the local auxiliary problem

Choose 0<a<sqrt(T_lambda). Restrict the extended residual operator L_a to the diagonal isotypic component lambda. The matching branch is unitarily equivalent to

\[
(\sqrt h-a)^2\big|_{\mathcal M_N[\lambda]}.
\]

The other branches are bounded below by g_a regardless of their physical superspin content. The H_N=0 contribution has residual a^2 and is likewise above g_a. Hence

\[
\boxed{\inf\sigma_{\rm ess}(\mathcal L_a|_{\lambda})
\ge b_a(T_\lambda):=
\min\left\{\frac{15a^2}{64},(\sqrt{T_\lambda}-a)^2\right\}>0.}
\tag{4}
\]

One can avoid any unqualified essential-spectrum mapping assertion by looking at a compact residual interval below the right side. Nonmatching branches have no spectrum there. Its inverse image under (sqrt(e)-a)^2 is compactly contained in (0,T_lambda), so (3) makes the matching spectral projection finite rank. This proves (4) directly, including all continuous spectral types.

A low residual interval is therefore physically meaningful only after both sources of unwanted spectrum are controlled: the Clifford-alignment gap and the actual sector essential threshold.

## A single strict finite inequality forces a physical atom

Let U be a normalized Hilbert--Schmidt trial map with all columns in the common physical charge domain, and lying exactly in the diagonal isotypic component lambda. Suppose a proved upper bound q satisfies

\[
\boxed{\mathfrak l_a[U]\le q<b_a(T_\lambda).}
\tag{5}
\]

Then the global operator L_a in that sector has an eigenvalue delta<=q below its essential spectrum. Since delta<g_a, its eigenvector belongs entirely to the matching branch. There it is an eigenvector of (sqrt(h)-a)^2. The scalar inverse image of delta consists of at most the two points (a-sqrt(delta))^2 and (a+sqrt(delta))^2. Its spectral measure is supported on those points, and at least one carries nonzero mass. Consequently

\[
\boxed{\sigma_p(H_N)\cap
[(a-\sqrt q)^2,(a+\sqrt q)^2]\ne\varnothing.}
\tag{6}
\]

The interval is strictly positive and strictly below T_lambda: q<15a^2/64<a^2 and sqrt(q)<sqrt(T_lambda)-a. A resulting eigenvector is in the original self-adjoint H_N domain, by its spectral projection. No boundary extension or penalized-operator state is identified with a BFSS eigenvector.

Equation (6) is a finite positive certificate **once (3) and (5) are genuinely certified**. It does not need a whole-band first-moment constant, shrinking spectral height, or an infinite small-penalty sequence. This is possible because the missing continuous spectrum is paid by a genuine sector essential gap, not because generic embedded eigenvalues have become finitely decidable from arbitrary residuals.

For an r-dimensional extended trial space contained in that same diagonal component, if its largest full residual Rayleigh quotient is <=q<b_a(T_lambda), the min--max principle gives at least r extended eigenvectors in this residual interval. They all lie in the matching branch. Therefore the original physical spectral projection on the interval in (6) has rank at least 256r. The states may occur at more than one physical energy; the statement does not put all 256r states at one energy.

## Exact finite Hermite realization of the hypothesis

The total physical Hermite cutoff P_m commutes with ordinary spatial rotations and the gauge action. Tensor it with the full auxiliary F^*. The diagonal-isotypic projector is the bounded compact-group integral

\[
\mathcal P_\lambda=d_\lambda\int_{\operatorname{Spin}(9)}
\overline{\chi_\lambda(g)}\,\mathcal R(g)\,dg.
\tag{7}
\]

It preserves this finite cutoff. This is an ordinary finite representation problem on the extended space, not the nonlocal physical superspin projector on H_N. Any exactly certified subspace of its range is an admissible variational trial space; one need not represent every low occupation state to obtain an upper bound. One must, however, keep the complete sixteen-charge outputs of the chosen trial vectors.

The stacked matrix T_m(a) from the companion note has output occupation at most m+2. Its positive matrix T_m(a)^*T_m(a) is the exact global residual form on the finite trial space. If a computed matrix has certified error epsilon and an upper bound on its first (or r-th) eigenvalue plus epsilon is strictly below (4), then (5) holds. Full gauge-singlet and diagonal representation membership, normalization, and matrix errors are part of the certificate; a rounded approximately symmetric basis cannot simply be declared exact.

A compactly supported Dirichlet H^1_0 trial map in the same diagonal sector is another valid option. Its zero extension belongs to every charge form domain, sufficient for (1). It is not asserted to belong to D(H_N). The resulting variational eigenvector obtained from (4)--(6), not the zero-extended trial, is the original physical atom.

The certificate is basis-independent. It contains no unspecified high-output tail for a finite Hermite trial, no replacement of Q_alpha by a retained-channel approximation, and no omitted physical Clifford branch.

## Choice of charge center

For a fixed certified T>0, the largest available threshold in (4) is obtained by equating its two terms. This gives the exact optimization

\[
\boxed{a_{\rm opt}=\frac{8\sqrt T}{8+\sqrt{15}},\qquad
\max_{0<a<\sqrt T} b_a(T)=\frac{15T}{(8+\sqrt{15})^2}.}
\tag{8}
\]

This is an analytic choice of residual center, not an evaluated BFSS trial or a numerical example. A source threshold lower bound may be smaller than the true threshold; the same expression using that lower bound remains sufficient.

## What remains when no positive sector threshold is available

Without (3), a small residual on the matching branch may be a continuum packet. Even a perfect normalized-Clifford intertwiner C_alpha U=U gamma_alpha need not be an eigenvector, since its multiplicity vector can have continuous spectral measure. Thus the algebraic gap (2) alone is not a binding theorem.

The source superspin analysis does not provide positive sector thresholds at every rank. In particular its fully separated-channel analysis at higher ranks prevents simply extrapolating the rank-three gap to all N. The present finite positive certificate is a route to a rank-three milestone under its stated threshold input, not a solution of the all-rank unboundedness assertion.

The uniform-compactness route remains available at any fixed rank without (3). If a_j->a>0, tau_j decreases to zero, and normalized full trial maps obey

\[
\mathfrak l_{a_j}[U_j]+\tau_j\|\mathcal O^{1/2}U_j\|_{\rm HS}^2
\le K\tau_j
\tag{9}
\]

for one finite K and all j, compactness of the oscillator-form ball in each of the 256 columns yields a unit strong limit U. Closedness of every Q_alpha gives Q_alpha U=aU gamma_alpha. Its Gram is I_F/256, so it produces a full physical multiplet. For r Hilbert--Schmidt orthonormal maps with the same uniform budget, a simultaneous compact subsequence gives r orthonormal intertwiners. Schur's lemma gives U_i^*U_j=delta_ij I_F/256, hence 256r physical eigenvectors at a^2. This is a proved infinite-sequence criterion; no such sequence is constructed here.

## Evidence and present result

The companion gap and local symmetry realization depend only on the canonical closed supersymmetry algebra and the full auxiliary irreducible Clifford module. The finite positive implication additionally uses (3), at the explicitly distinguished full-operator scope. It does not use the inherited SU(3) moment constant or the earlier radiation-response estimates.

Internal analytical checks covered the 1/16 average, right-action reversal, the one-dimensional all-plus Clifford character, the scalar minimum 15a^2/64, the zero-energy contribution, the precise diagonal/superspin identification, spectral preimages, higher-rank multiplicity counting, and full two-shell charge outputs. This is not independent review or machine-verified proof. No new numerical example or script was needed.

The missing step is concrete: produce a valid quantitative sector threshold and an actual symmetry-adapted full trial matrix whose rigorous upper bound lies below (4), or prove a compact branch as in (9). Neither has been achieved in this batch. No new physical positive eigenvalue, exclusion interval, core-tail nonzero margin, or resolution of the original problem is claimed.