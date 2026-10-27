# Thermal transfer to the occupation bulk

## Statement

The exponential actual-weight estimate in [fermion occupation barrier](occupation-barrier.md) permits an exponentially accurate compression of the original Gibbs problem to the bulk of all eight complex-species occupations. In contrast to the preceding all-temperature full-species pressure-deletion bound, this result removes both near-empty and near-filled bands, and controls the actual Gibbs state and its energy. It applies in the sufficiently-low-temperature, fixed-small-positive-mass regime of the inherited thermal inputs.

Keep the exact singlet space and Hamiltonian. Let
\[
d=N^2-1,\quad g=\frac{27}{16}e^{-6},\quad
K=\left\lfloor\frac{gm^2N^2}{4096}\right\rfloor,\quad
Q=\prod_{j=1}^8\mathbf1_{\{K<n_j<d-K\}},\quad P=1-Q.
\tag{1}
\]
Define the closed form compression
\[
C_{N,m}=H_{N,m}\big|_{Q\mathcal H_{\rm phys}}^{\rm form},
\qquad Z_C(\beta)=\operatorname{Tr}e^{-\beta C_{N,m}},
\qquad\rho_C=Z_C^{-1}e^{-\beta C_{N,m}},
\tag{2}
\]
with \(\rho_C\) extended by zero on \(P\mathcal H\). This is not a claim that \(Q\mathcal H\) is invariant under \(H\).

**Theorem.** Adopt the source heat and dilute-block bounds specified in the companion note. For every compact \(I\Subset(\beta_*,\infty)\), there is \(m_0(I)>0\) such that, for every fixed \(0<m<m_0(I)\), sufficiently large \(N\) satisfy, uniformly for \(\beta\in I\),
\[
\boxed{
\begin{aligned}
0\le \frac{\log Z_H-\log Z_C}{N^2}
&\le C_{m,I}e^{-\alpha_mN^2/4},\\
\|\rho_H-\rho_C\|_1
&\le C_{m,I}N e^{-\alpha_mN^2/8},\\
\frac{|\langle H\rangle_{\rho_H}-\langle C_{N,m}\rangle_{\rho_C}|}{N^2}
&\le C_{m,I}N e^{-\alpha_mN^2/8},
\qquad \alpha_m=\frac{g\log4}{4096}m^2.
\end{aligned}}
\tag{3}
\]
The constants are not optimized. In particular, the occupation bulk has exactly the same rank limsup and liminf of pressure and energy at these fixed parameters, whether or not the full-sequence limits exist.

The physical Hamiltonian, energy zero, trace convention, and order of limits in the original problem remain unchanged. Equation (3) is a controlled auxiliary compression. It is not a computation of the low-temperature coefficient.

## General projection lemma

Let \(H\ge0\) have finite heat trace at nearby positive inverse temperatures. Suppose a projection \(P\) and \(Q=1-P\) preserve its form domain. In its exact Gibbs state \(\rho\), write
\[
p=\operatorname{Tr}(P\rho)<1,\qquad
\rho_P=P\rho P/p,\qquad\rho_Q=Q\rho Q/(1-p).
\]
The branch with \(p=0\) is omitted. Assume the two branch energies are finite and put
\[
e_{\rm pin}=\operatorname{Tr}\bigl[(P\rho P+Q\rho Q)H\bigr]
-\operatorname{Tr}(\rho H).
\tag{4}
\]
If \(C\) is the form compression to \(Q\mathcal H\), then
\[
\boxed{
0\le\log Z_H-\log Z_C
\le\frac{h_2(p)+\beta|e_{\rm pin}|}{1-p},
\qquad h_2(p)=-p\log p-(1-p)\log(1-p).
}
\tag{5}
\]

To prove this, pinching is the average of conjugation by the identity and by \(P-Q\), so it does not decrease entropy. Its orthogonal-branch entropy is
\[
S(P\rho P+Q\rho Q)=h_2(p)+pS(\rho_P)+(1-p)S(\rho_Q).
\]
For \(\mathcal F_H(\sigma)=S(\sigma)-\beta\operatorname{Tr}(\sigma H)\), this gives
\[
p\mathcal F_H(\rho_P)+(1-p)\mathcal F_H(\rho_Q)
\ge\log Z_H-h_2(p)-\beta e_{\rm pin}.
\]
The original Gibbs variational principle bounds \(\mathcal F_H(\rho_P)\le\log Z_H\). The compressed principle bounds \(\mathcal F_H(\rho_Q)\le\log Z_C\). Rearranging proves the upper bound in (5); min–max or the variational principle gives the lower bound. This argument compares a postselected trial state with the compressed Gibbs state; it does not identify them.

Finite-energy branches have finite entropy by the entropy–energy inequality at a warmer inverse temperature. Finite-dimensional approximations and entropy lower semicontinuity justify the pinching step in the infinite-dimensional setting. In the application below, the branch energies are explicitly controlled by the scalar-mass moment and the Yukawa estimate.

## Pinching cost for the actual BFSS projection

The projection (1) acts only on fermions. Hence it commutes with the bosonic kinetic, quartic, and mass terms; only the actual Yukawa operator contributes to (4). The Clifford normal form with \(\{\psi_i,\psi_j\}=\delta_{ij}\) gives
\[
\|F(X)\|\le\tfrac14\|h_X\|_1.
\]
There are \(16d\) real fermions and \(\|h_X\|_{\rm HS}^2=32N|X|^2\). Thus
\[
\boxed{\|F(X)\|^2\le32Nd|X|^2=64dW(X).}
\tag{6}
\]
For example, the factor \(1/4\) follows by putting an imaginary-skew Hermitian block of \(h_X\) with eigenvalues \(\pm\sigma\) into the form \(\sigma(c^\dagger c-1/2)\). This is an estimate on the complete Yukawa interaction, not a deletion of any signed term in the Hamiltonian.

Since
\[
e_{\rm pin}=-\operatorname{Tr}\rho(PFQ+QFP),
\]
Cauchy–Schwarz, (6), and the commutation of \(P\) with \(W\) imply
\[
\begin{aligned}
|e_{\rm pin}|
&\le2\sqrt{\operatorname{Tr}(\rho Q)}
\sqrt{\operatorname{Tr}(\rho PFQFP)}\\
&\le16\sqrt d\,\sqrt{\langle WP\rangle_\rho}\\
&\le16\sqrt d\,\langle W^2\rangle_\rho^{1/4}p^{1/4}.
\end{aligned}
\tag{7}
\]
The loss from \(p\) to \(p^{1/4}\) is harmless for exponential suppression but is retained explicitly.

The preceding [actual Gibbs radius estimate](gibbs-radius-tail.md) supplies, on any compact inverse-temperature interval and at fixed positive mass,
\[
\langle W^2\rangle_{N,\beta,m}\le M_{m,I}N^4.
\tag{8}
\]
One can also see this by integrating its actual-coordinate tail. No commutation between \(W\) and \(H\) is required. The assumptions behind its extensive heat-ratio bound are the same source heat input already adopted here.

Equations (7)–(8) give
\[
\frac{|e_{\rm pin}|}{N^2}\le C_{m,I}p^{1/4}.
\tag{9}
\]
They also justify finite branch energies in (5). All projections preserve the common positive-mass form domain, and the linear fermion potential is controlled by its first radius moment.

## Pressure and state

The companion theorem proves, at every fixed sufficiently small mass and for all sufficiently large ranks,
\[
p\le\varepsilon_{N,m}
=16(4^{-K}+e^{-N^2/2})
\le80e^{-\alpha_mN^2}.
\tag{10}
\]
The estimate is uniform on any chosen compact low-temperature interval, by taking its cold endpoint in the inherited pressure lower bound. Eventually \(p\le1/2\), so the bulk subspace is nonzero. Applying (5) and (9) proves the first line of (3), since the binary entropy term is smaller than a constant times \(e^{-\alpha_mN^2/4}\) after normalization.

For the state comparison, the exact identity is
\[
\boxed{D(\rho_C\|\rho_H)=\log Z_H-\log Z_C.}
\tag{11}
\]
Indeed, the compressed state has \(\log\rho_C=-\beta C-\log Z_C\) on its support, and its expectation of the full form \(H\) equals its expectation of \(C\). Both energy and entropy traces are finite; a warmer heat bound follows by min–max from the full heat trace. Quantum Pinsker then gives
\[
\|\rho_C-\rho_H\|_1^2\le2(\log Z_H-\log Z_C),
\]
which proves the second line of (3). The reverse relative entropy need not be finite because \(\rho_C\) has a proper support.

## Energy without a limiting differentiability assumption

Trace-norm convergence alone does not control the unbounded Hamiltonian. Instead choose a slightly larger compact interval \(J\Subset(\beta_*,\infty)\) containing \(I\) in its interior, and apply the preceding bounds on \(J\). The small-mass threshold is chosen using the cold endpoint of \(J\).

Write
\[
f_N(\beta)=N^{-2}\log Z_H(\beta),\qquad
q_N(\beta)=N^{-2}\log Z_C(\beta).
\]
The projection \(Q\) depends on \(N,m\), not on \(\beta\). Both functions are therefore convex smooth finite-rank thermodynamic functions, with derivatives equal to the respective negative energy densities. The first line of (3) on \(J\) reads
\[
0\le f_N-q_N\le\delta_N,
\qquad \delta_N=C_{m,J}e^{-\alpha_mN^2/4}.
\tag{12}
\]
A heat-ratio spectral tail at \(\beta/2\) bounds
\(\langle H^2\rangle\le C_{m,J}N^4\), uniformly on \(J\). For completeness, the full heat upper bound and an invariant Gaussian lower trial yield
\[
\Pr_\rho\{H>uN^2\}
\le\min\{1,\exp[(A_{m,J}-\beta u/2)N^2]\};
\]
integrating in \(u\) proves the second-moment assertion. Thus
\[
0\le f_N''(\beta)=N^{-2}\operatorname{Var}_\rho(H)
\le M_{m,J}N^2.
\tag{13}
\]
Convex forward and backward secants for \(q_N\), using only the bound on \(f_N''\), imply for \(\beta\in I\) and \(\beta\pm h\in J\),
\[
|f_N'(\beta)-q_N'(\beta)|
\le\frac{\delta_N}{h}+\frac{M_{m,J}N^2h}{2}.
\tag{14}
\]
Choose \(h=\sqrt{2\delta_N/(M_{m,J}N^2)}\). It lies in the available interval for sufficiently large \(N\), and (14) proves the third line of (3). This is a finite-rank derivative comparison; no planar pressure, differentiability of a planar limit, or exchange of limits is assumed.

## What the reduction accomplishes

At fixed sufficiently small positive mass and sufficiently low temperature, all single-species overcapacity sectors for restriction \(N\to N-1\) lie in the deleted near-filled bands for large \(N\). Their removal now has exponentially small pressure, Gibbs-state, and normalized-energy error, rather than only a dimension estimate or a polynomial bound for the exactly filled endpoint.

This advances the concrete fermion-kernel obstruction while leaving the essential rank problem visible. Occupation-bulk invariant tensors can still lie in the restriction kernel, and neither their Gram control nor transport of the full Hamiltonian has been established here. No full-sequence pressure or energy limit, regulator-removal limit, or matching \(t^{14/5}\) coefficient is concluded.

The result is conditional on the inherited source heat and dilute-block inequalities, as specified in the companion note. The CAR estimate, ambient reference gap deduction, finite-band recurrence, and projection lemma have explicit arguments here. Calibration is computational, not an independent review or a formal proof.
