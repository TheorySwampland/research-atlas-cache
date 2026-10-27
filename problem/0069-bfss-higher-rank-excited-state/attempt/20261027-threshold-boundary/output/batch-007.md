# Batch 007: charge localization, a two-sided cutoff bound, and compact atom persistence

Date: 2026-10-28. This continues the same attempt after batch 006, merged at `b0eee3693e592de846b3788f716e2490ac6c93a3`. Source BFSS main was checked and remains `104716666422a5bb310d009b335baf713fea58a5`, source batch 108. All writes are confined to this attempt.

**The original all-rank unbounded positive point-spectrum assertion remains unresolved. No new-rank eigenvalue, actual exclusion interval, or numerical whole-band moment constant is obtained.** This batch contains analytic estimates only. It does not add another physical or synthetic example, or extend the previous vacuum calculation.

## Main advance: a genuine finite-matrix lower bound

The previous Hermite residual construction gave an exact full Hamiltonian residual with four extra shells, and convergence at a fixed nonreal spectral point. This batch changes the auxiliary observable to the original massless supercharge Q, with Q^2=H_N on the complete physical space. Its polynomial degree is two, so

\[
(1-P_{m+2})QP_m=0.
\]

Only two additional output shells are required for the **charge** residual. The Hamiltonian's four-shell requirement is unchanged.

The new [occupation-localization proof](../work/charge-occupation-localization.md) controls all four off-diagonal grade shifts and proves

\[
\|[Q,\chi_n]u\|^2+\|[Q,\xi_n]u\|^2
\le\frac{512\pi^2(D+1)^2}{2n+D-3}
\langle u,\mathcal O u\rangle,
\qquad D=9(N^2-1),\quad \mathcal O=-\Delta+|X|^2+1.
\]

Here \(\chi_n^2+\xi_n^2=1\) is an explicit smooth-in-occupation partition, with the low part in P_{2n} and the high part above grade n. No scalar IMS identity for these noncommuting cutoffs is assumed.

For the closed compact residual form

\[
\mathfrak f_{a,\tau}[u]=\|(Q-a)u\|^2+
\tau\langle u,\mathcal O u\rangle,\qquad \tau>0,
\]

let \(\lambda_k(a,\tau)\) denote its min--max values and \(\lambda_{2n,k}(a,\tau)\) those of its complete finite physical matrix. The [certificate theorem](../work/compact-charge-certificate.md) proves the explicit two-sided enclosure

\[
\boxed{
\frac{\min\{\lambda_{2n,k}(a,\tau),\ \tau(2n+D+3)\}}
{\left(1+\sqrt{512\pi^2(D+1)^2/[\tau(2n+D-3)]}\right)^2}
\le\lambda_k(a,\tau)\le\lambda_{2n,k}(a,\tau).
}
\]

The high-occupation output is bounded explicitly, not replaced by an unknown Schur-complement remainder. The bounds converge at every fixed positive penalty. They are valid at each fixed rank and do not require the inherited eigenstate moment constant. The form penalty is an auxiliary residual objective, not a change to the physical BFSS model whose spectrum is being claimed.

The theorem also gives the finite matrix-error budget and a 1-Lipschitz bound in charge energy for the square roots of all these min--max values. Thus a certified finite charge-energy mesh can cover a continuous interval, rather than merely sample it.

## Compactness distinguishes a true atom from an escaping residual sequence

At fixed charge energy a,

\[
\lim_{\tau\downarrow0}\lambda_1(a,\tau)/\tau
=\min_{\substack{Qu=au,\ \|u\|=1}}
\langle u,\mathcal O u\rangle,
\]

where the minimum is over finite-oscillator-form eigenvectors and is infinity if none exists. The proof uses monotonicity of the penalized forms, compactness of an oscillator-form ball, and closedness of Q. A positive-energy limit vector is in D(Q^2) and is consequently a genuine H_N eigenvector.

More concretely, a proved sequence of full finite trial subspaces with \(a_j\to a>0\), \(\tau_j\downarrow0\), and \(\lambda_{m_j,r}(a_j,\tau_j)\le K\tau_j\) for one uniform finite K forces at least r charge eigenvectors at a. This conclusion needs no pre-existing moment estimate for actual eigenstates. **No such sequence is constructed in this batch.** A finite collection of small residuals or finite penalty levels is insufficient.

For SU(3), the inherited whole-band first-moment estimate gives a conditional complete exclusion test: if the full penalized minimum exceeds tau times the valid oscillator budget throughout a positive charge interval, that energy interval contains no physical BFSS atom. The new lower enclosure makes this a finite sufficient inequality once the budget and matrix bounds are genuinely available. The note proves eventual detection of an atom-free compact interval under a known budget, and multiplicity stabilization in the small-penalty limit. Finite penalty matrices themselves need not display exact supersymmetric multiplicity.

## A necessary analytic coefficient estimate also improves

The complete quadratic-fermion operator has an exact trace-norm expression. Diagonalizing its real skew one-particle coefficient and using the trace-orthonormal adjoint Casimir yields

\[
\boxed{\|V_F(X)\|\le4\sqrt{2N(N^2-1)}\,|X|.}
\]

For SU(3) this gives 16\sqrt3 instead of the earlier deliberately coarse 2688. The whole-band oscillator budget can therefore be taken as

\[
K_M=2M+32\sqrt3\,C_M+C_M^2
\]

instead of \(2M+5376C_M+C_M^2\). This is a bound on the whole Clifford operator, not on a chosen state. It does not determine C_M, and no claim of an optimal Yukawa constant is made.

## Verification and evidence boundary

The new proofs were checked at the specific analytical risk points: the factor in the quadratic Majorana trace norm; the canonical color Casimir normalization; the charge kinetic symbol; the exact two-shell versus four-shell distinction; all four occupation shifts; enlarged transition support; preservation of the physical charge/form domains; the noncommuting cutoff inequality; the higher min--max codimension argument; and compactness with changing charge energies. This is an internal analytical check, not independent review or a computer-verified proof.

No new numerical calculation or example was run or uploaded. Existing scripts and past examples remain historical records and were not altered. Source identifiers and the distinction between first-principles algebra and inherited moment input are recorded in [source-batch-007.json](../input/source-batch-007.json).

The unresolved steps are substantive: prove a useful bound for the actual finite matrices/penalty branch, quantify the whole-band moment C_M for complete exclusion, or construct a uniformly compact persistent small-residual sequence. None is supplied by an unevaluated min--max formula alone. The older physical source-input complement, core-tail incidence, and allowed threshold-flux blocks also remain open.
