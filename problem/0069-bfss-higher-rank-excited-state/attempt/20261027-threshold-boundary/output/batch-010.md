# Batch 010: an exact local superspin filter and its binding form

Date: 2026-10-28. Continue the same attempt after [batch 009](batch-009.md), published at `bf2338ae376af55a86085c033bdac87e53348bc6`. The source BFSS main was rechecked and remains `104716666422a5bb310d009b335baf713fea58a5`, source batch 108. Only this attempt is modified.

**The original all-rank unbounded positive point-spectrum assertion remains unresolved.** This batch constructs an explicit local operator and its finite trial image. It does not evaluate a successful binding inequality, a numerical threshold, a physical exclusion interval, or a new eigenvalue. No new example or numerical script is added.

## The alignment problem is removed algebraically

Batch 009 used the full residual of sixteen supercharges and paid for nonmatching Clifford branches by a gap 15a^2/64. The new [local filter](../work/local-superspin-filter.md) instead removes every intermediate branch exactly.

On the extended space of Hilbert--Schmidt maps from the auxiliary 256-dimensional Clifford module into the complete physical space, put

\[
\mathcal A U=\frac1{16}\sum_\alpha Q_\alpha U\gamma_\alpha,
\qquad
c_8=\prod_{j=0}^{7}(1-j^2/64).
\]

The explicit polynomial is

\[
\boxed{\mathcal Z=c_8^{-1}\prod_{j=0}^{7}
(\mathcal A^2-j^2\mathbb H/64)=\mathbb H^8\mathcal E.}
\]

Here E retains just the two extreme Clifford characters, represented by I and the auxiliary chirality Gamma, and is zero on physical ground states. The proof uses the exact spectrum A=(1-k/8)sqrt(H) on each character. All eight unwanted squared ratios are roots of the polynomial. A second derivation writes the same operator as an even Clifford average with all energy denominators cleared:

\[
\mathcal ZU=2^{-15}\sum_{|I|\ {\rm even}}
H^{8-|I|/2}Q_IU\gamma_I^*.
\]

Every term is local and has only nonnegative integer powers. The adjoint in the right Clifford factor, including its order reversal, is retained. Clifford averaging is established algebraic background; the application here is its homogeneous physical-supercharge realization and the exact trial-space consequences.

The filter is **not** a bounded projection. It equals H^8 on the retained branches, not the identity; its higher-order domain is not silently identified with the charge form domain. All actual trials used here are global physical Schwartz maps or smooth compact maps.

## Exact physical superspin before any energy estimate

Both retained characters transform trivially under conjugation by the auxiliary Spin(9) implementer. After the local auxiliary condition U Gamma=epsilon U is imposed, their sum gives exactly one copy of the physical positive-energy multiplicity space:

\[
\iota_\epsilon(m)v=128^{-1/2}p_\epsilon v\otimes m,
\qquad p_\epsilon=(I+\epsilon\Gamma)/2.
\]

The local diagonal Spin(9) label of the seed becomes the actual physical superspin label of every filtered column. No H^{-1/2} is applied in the construction. The physical zero-energy space is annihilated exactly, without using ground-state uniqueness or rotational invariance.

This is even-Clifford matching, not an assertion that the auxiliary-chiral output intertwines all odd generators. The distinction is essential: even matching suffices to identify superspin, while an actual positive eigenvalue still carries the full physical 256-dimensional multiplet.

Every existing positive eigenmultiplet has nonzero overlap with some filtered finite Hermite seed in its label. That non-invisibility statement is weaker than energy-form density, and no latter claim is made.

## The new finite variational interface

The [filtered form note](../work/filtered-binding-form.md) constructs two exact finite matrices for Phi=Z S_m:

\[
\mathsf G=\Phi^*\Phi,\qquad
\mathsf E=\frac1{16}\sum_\alpha(Q_\alpha\Phi)^*(Q_\alpha\Phi).
\]

If a genuinely valid physical superspin essential threshold T_lambda>0 is available, the sufficient finite inequalities on an r-dimensional coefficient subspace are simply

\[
\boxed{\mathsf G\succeq gI>0,\qquad
\mathsf E\preceq q\mathsf G,\qquad q<T_\lambda.}
\]

They imply at least 256r physical positive eigenvectors with energies in (0,q], not necessarily at the same energy. The alignment-gap restriction and the charge-center optimization of batch 009 are no longer needed for this filtered trial construction. This is a different observable and trial family, not an improvement factor for the old unaltered matrix.

The source supplies an inherited qualitative SU(3) sector threshold for lambda_3>6, but its constants remain uncomputed and its proof chain has not been independently audited here. No channel-model threshold is substituted for the full-operator threshold. The algebraic filter is valid at every rank; existence of a useful positive threshold is not asserted at every rank.

## Full output, error, and high-energy cost

A seed of bosonic Hermite occupation <=m is sent by Z to occupation <=m+32. Its complete energy form needs charge outputs through m+34. A full Hamiltonian residual would instead require m+36. Each polynomial factor uses two rectangular A steps with all intermediate rows, not a squared compression. A flips auxiliary chirality at each intermediate step, and individual physical charges can change the diagonal rotation label; those outputs are explicitly retained.

The note provides a telescoping product error bound and separate certified errors for the positive normalization Gram and the energy Gram. A strictly positive denominator is required because Z can annihilate the seed. No actual finite matrix has been assembled or certified.

The cost is substantive: if E U corresponds to a multiplicity vector v, the filtered energy quotient is

\[
\frac{\langle v,h^{17}v\rangle}{\langle v,h^{16}v\rangle}
\ge\frac{\langle v,hv\rangle}{\|v\|^2}.
\]

Within the retained part of the seed, the filter favors high energies rather than lowering them. Thus exact angular selection is not a binding mechanism. A seed with a controlled energy distribution, a valid quantitative threshold, and a successful full-form upper bound remain necessary.

## Verification and repository status

Internal analytical checks covered both polynomial and even-character derivations, the right-product adjoint, the two extreme characters and ground contribution, the auxiliary-chirality intermediate step, exact superspin covariance, the common polynomial domain, 32/34/36 output distinctions, nonzero normalization, min--max multiplicity, and the high-energy moment ratio. No independent review, machine proof, numerical diagonalization, or example calculation is claimed.

The primary algebraic background and pinned source/blob provenance are in [source-batch-010.json](../input/source-batch-010.json). Historical proof files and scripts are unchanged.

No new temporary branch is created. The previous eight-branch cleanup remains pending; a new read-only environment check still found no GitHub DNS resolution and no gh executable. No deletion was performed or claimed. The existing [cleanup record](branch-cleanup-pending.json) and script are retained unchanged.

The next substantive step is an actual subthreshold energy bound for the exact filtered superspin trial family, or a separate dynamical binding mechanism. This batch closes exact local superspin preparation, not the original spectral question.
