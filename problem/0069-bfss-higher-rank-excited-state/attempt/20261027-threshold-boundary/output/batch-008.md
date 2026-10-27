# Batch 008: spatial form enclosure and a penalty-free atom test

Date: 2026-10-28. Continue the same attempt after [batch 007](batch-007.md), merged at `4f1a883aafd48a59d2c54bd15dbaafd6d7aad0c0`. The source BFSS main was rechecked and remains `104716666422a5bb310d009b335baf713fea58a5`, source batch 108. All writes are confined to this attempt.

**The original all-rank unbounded positive point-spectrum assertion remains unresolved.** No actual finite-matrix inequality, exclusion interval, moment constant, or new-rank eigenstate is evaluated. This batch is analytic and adds no illustrative or physical example and no numerical script.

## Exact spatial localization, rather than a coarse occupation commutator

The [spatial enclosure](../work/spatial-charge-enclosure.md) keeps the same auxiliary residual form as batch 007,

\[
\mathfrak f_{a,\tau}[u]=\|(Q-a)u\|^2+\tau\langle u,\mathcal O u\rangle,
\quad Q^2=H_N,\quad\mathcal O=-\Delta+|X|^2+1.
\]

For a physical radial cosine/sine partition across R<|X|<2R, the scalar principal symbol gives the exact identity

\[
\mathfrak f[\chi_Ru]+\mathfrak f[\xi_Ru]
=\mathfrak f[u]+\frac{\pi^2(1+2\tau)}{8R^2}
\|\mathbf1_{\{R<|X|<2R\}}u\|^2.
\]

The scalar cross terms cancel exactly, including the charge-energy shift a. The penalty controls the annular mass, so the relative localization error is

\[
x_R=\frac{\pi^2(1+2\tau)}{8\tau R^4}.
\]

Let \(\nu_{R,k}(a,\tau)\) be the same full charge-residual form on the physical Dirichlet domain of B_{2R}. The full compact-form eigenvalues satisfy

\[
\boxed{
\frac{\min\{\nu_{R,k}(a,\tau),\tau(1+R^2)\}}{1+x_R}
\le\lambda_k(a,\tau)\le\nu_{R,k}(a,\tau),\quad\tau>0.
}
\]

The radius required to keep this particular relative error bounded grows as \(\tau^{-1/4}\). This is not a bound on total computational cost: the complete frequency cutoff can be large. The exact identity is a standard IMS mechanism applied with the actual BFSS symbol, not a claimed new universal localization principle.

## The local quantity itself has a finite lower certificate

The companion proof does not leave an unevaluated high-frequency operator remainder inside the ball. It uses a complete Dirichlet-Laplacian spectral projection, retaining all gauge and Clifford components, and the full finite form matrix with eigenvalues \(\mu_{R,L,k}\). With \(c_N=4\sqrt{2N(N^2-1)}\), define

\[
\begin{gathered}
\beta=1+2\tau,\quad C=2a^2/\beta+2c_NR,\\
V=16R^4+2c_NR+8|a|R^2+4\tau R^2,\\
A=16a^2/\beta,\quad B=AC+2V^2,\quad h=\beta L_+/2-C.
\end{gathered}
\]

Here \(L_+\) is a certified lower reference kinetic threshold on the omitted modes. For \(h>2A\),

\[
\boxed{
\min\{(1-2A/h)\mu_{R,L,k}-2B/h,\ h/2\}
\le\nu_{R,k}\le\mu_{R,L,k}.
}
\]

The first-order cross block is charged to the actual low-vector form, rather than bounded by the growing reference cutoff times its mass. This makes the displayed lower error vanish at fixed R,a,tau as the frequency cutoff increases. The argument is valid also at tau=0 on the bounded ball.

The form matrix is built from full inner products of (Q-a) applied to the reference basis, not from the square of a compressed charge. Zero-extension belongs to D(Q), which is all the form comparison needs; no false global D(H_N) membership is asserted. The combined spatial and frequency bounds converge for each fixed positive penalty. No numerical feasibility or uniform small-penalty rate is claimed.

## A fixed-radius point-spectrum implication with no penalty limit

The [finite-radius test](../work/finite-radius-charge-exclusion.md) assumes a valid whole-eigenspace first-moment bound

\[
\|\sqrt{1+|X|^2}\,u\|\le C_*\|u\|.
\]

For an actual charge eigenvector Qu=a u, the cutoff residual is just [Q,chi_R]u. If \(1+R^2>C_*^2\), every vector in its cutoff eigenspace has residual Rayleigh quotient at most

\[
\Theta_R(C_*)=\frac{\pi^2C_*^2}{8R^2(1+R^2-C_*^2)}.
\]

At positive physical energy, the complete sixteen-charge Clifford algebra gives at least 128 positive-sign eigenvectors of one fixed charge. Therefore

\[
\boxed{
\nu_{R,128}(\sqrt e,0)>\Theta_R(C_*)
\quad\Longrightarrow\quad e\notin\sigma_p(H_N).
}
\]

More generally, a strict lower bound on the k-th local level gives physical multiplicity at most \(256\lfloor(k-1)/128\rfloor\). The finite matrix itself need not have exact supersymmetric multiplicities. The proof uses the actual full eigenspace and does not impose a one-parity truncation.

The local lower certificate above can be inserted directly. Its square-root min--max values are 1-Lipschitz in charge energy; including the finite mesh radius therefore gives a rigorous continuous-interval test. This avoids taking a small-penalty or shrinking-resolvent-height limit for this **negative** certificate. For the complete SU(3) band it still requires the inherited, unevaluated \(C_M\). Neither that number nor a strict finite local inequality has been supplied.

The same argument gives a necessary lower first moment from the local minimum,

\[
\langle1+|X|^2\rangle_u\ge
(1+R^2)\frac{\nu_{R,1}(a,0)}{\nu_{R,1}(a,0)+\pi^2/(8R^2)}.
\]

It does not provide an upper moment bound. Existence of a finite-moment positive atom forces \(\nu_{R,128}(\sqrt e,0)=O(R^{-4})\); no converse or general lower rate for continuum states is claimed.

## Verification and unresolved work

Internal analytical checks covered the factor 1/2 in the charge symbol, exact scalar cross cancellation, Lipschitz cutoff/form domains, the R^{-4} annular budget, the complete first-order high-frequency coupling, positivity of the low-form coefficient, higher min--max codimension, all reference spectral degeneracies, and the distinction between 128 charge-sign states and 256 Hamiltonian states. The enclosure and the atom implication have separate premises. These are not computer-verified or independently reviewed proofs.

The canonical charge/domain source and pinned cache dependencies are recorded in [source-batch-008.json](../input/source-batch-008.json). No previous result or script was altered, and no example computation was added.

The remaining issue is not the existence of another unevaluated criterion: a useful actual lower bound on the complete physical local form, a certified band moment, or a uniformly compact persistent small-residual branch is still needed. The old source-complement and threshold/core dynamical gaps remain. This batch supplies an alternative explicit truncation lower bound and removes the penalty limit from one conditional exclusion test, but does not decide the original spectrum.
