# Thermal removal of low boson number

## Statement

The [boson-number barrier](boson-number-barrier.md) controls the whole low-energy spectral space using no thermal assumptions. This note converts it to an estimate for the original, full-singlet Gibbs state and an exponentially accurate auxiliary compression.

Retain the original Hamiltonian, scalar mass, ordinary singlet trace, and energy zero. Put
\[
L=\lfloor N^2/1024\rfloor,\quad k=\lfloor L/2\rfloor,
\quad P=P_k=\mathbf1_{\{\mathcal N\le k\}},\quad Q=1-P,
\quad a_*=2^{-20},
\]
\[
C_{N,m}=H_{N,m}|_{Q\mathcal H_{\rm phys}}^{\rm form},
\qquad \rho_C=e^{-\beta C_{N,m}}/Z_C,
\tag{1}
\]
where `rho_C` is extended by zero. The oscillator number has fixed frequency one, so the projection is independent of inverse temperature and mass.

Adopt the source heat and dilute-block inputs stated below. There is a finite `beta_b` such that, for every compact `I` strictly inside `(beta_b,infinity)`, there exists `m_0(I)>0` with the following property. For every fixed `0<m<m_0(I)`, all sufficiently large ranks satisfy, uniformly for `beta in I`,
\[
\boxed{\operatorname{Tr}(P\rho_H)
\le2^{18}N^2e^{-2a_*N^{3/2}}+e^{-N^2/2},}
\tag{2}
\]
\[
\boxed{\begin{aligned}
0\le N^{-2}(\log Z_H-\log Z_C)
 &\le C_{m,I}N^2e^{-a_*N^{3/2}},\\
\|\rho_H-\rho_C\|_1
 &\le C_{m,I}N^2e^{-a_*N^{3/2}/2},\\
N^{-2}|\langle H\rangle_{\rho_H}-\langle C_{N,m}\rangle_{\rho_C}|
 &\le C_{m,I}N^2e^{-a_*N^{3/2}/2}.
\end{aligned}}
\tag{3}
\]
The numerical constants are deliberately conservative. Polynomial prefactors can be absorbed by slightly reducing the exponential rate. These are errors of the form `exp(-c N^(3/2))`, not `exp(-c N^2)`.

Equation (2) also bounds the actual Gibbs probability of the entire determinant/half-occupied trial subspace from the preceding batch. Its dimension does not multiply the right side. Its low-temperature probability therefore tends to zero in the prescribed rank-first regime.

## Exact inherited assumption

The source is read only, pinned to `104716666422a5bb310d009b335baf713fea58a5` in `TheorySwampland/bfss-matrix-model`.

The [extensive global heat theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/extensive-global-heat.md), equation (2), supplies a finite nonnegative `C_1` such that
\[
\log Z_{N,m}(\gamma)\le C_1N^2+9(N-1)\log(1/m),
\qquad \gamma\ge1,\quad0<m\le1.
\tag{4}
\]
The source [dilute-block construction](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/dilute-block.md) supplies
\[
\liminf_{m\downarrow0}\liminf_{N\to\infty}
N^{-2}\log Z_{N,m}(\beta)
\ge b_\beta:=\frac{16}{531441}\beta^{-6}>0,
\qquad\beta\ge2/9.
\tag{5}
\]
These remain adopted research-record inputs. Their full upstream constructions are not recertified in this batch. The new finite-rank spectral barrier does not depend on them; (2)--(3) do.

The earlier [occupation-bulk transfer](occupation-bulk-transfer.md) proves the general projection variational inequality, the exact relative-entropy identity for a form compression, and a finite-rank convex-secant energy transfer. They are applied below with a different projection and a simpler, bounded cross-energy column. This application is not presented as a new general entropy principle.

## Actual thermal weight

Take
\[
\beta_b=\max\{2,4(C_1+1)\}.
\tag{6}
\]
For a compact inverse-temperature interval `J` in `(beta_b,infinity)`, let `B_J` be its cold endpoint. By the nested-liminf quantifiers in (5), there is `m_0(J)<=1` such that every fixed `0<m<m_0(J)` eventually satisfies
\[
N^{-2}\log Z_{N,m}(B_J)\ge b_{B_J}/4>0,
\qquad 9(N-1)N^{-2}\log(1/m)\le1/2.
\tag{7}
\]
Because `H>=0`, the same lower bound for normalized log partition function holds throughout `J`. The original Hamiltonian's spectral tail above `N^2/2` obeys
\[
\Pr_{\rho_H}(H>N^2/2)
\le e^{-\beta N^2/4}\frac{Z_{N,m}(\beta/2)}{Z_{N,m}(\beta)}
\le e^{-N^2/2},\qquad\beta\in J.
\tag{8}
\]
The first inequality is scalar spectral calculus. The second uses (4), (6), and (7), not a comparison with a compressed heat operator.

Let `S=1_[0,N^2/2](H)`. The operator estimate (2) of the companion note implies
`S P S <= (512N)^2 exp(-2a_* N^(3/2)) S`. Since `rho_H` commutes with `S`, its cross blocks have zero trace. On the complementary spectral space simply use `P<=1`. This proves (2). It is a measurement probability in the full original Gibbs state, not the partition function of the low-number compression.

The bounds are uniform for each chosen fixed small mass and for all inverse temperatures in `J`. The rank threshold can depend on that mass. No arbitrary diagonal mass sequence is licensed by (5).

## Pressure and state transfer

Write `p=Tr(P rho_H)`. Although `H` is unbounded, its column on `P` is bounded:
\[
\|H P\|\le128N^3
\tag{9}
\]
by the companion proof, since `k<=L`. Hence the energy change from pinching satisfies
\[
\begin{aligned}
e_{\rm pin}
&=\operatorname{Tr}[(P\rho_HP+Q\rho_HQ)H]
-\operatorname{Tr}(\rho_HH),\\
|e_{\rm pin}|
&=|\operatorname{Tr}\rho_H(PHQ+QHP)|
\le2\|QHP\|\sqrt{p(1-p)}
\le256N^3\sqrt p.
\end{aligned}
\tag{10}
\]
For the middle inequality use Hilbert--Schmidt Cauchy--Schwarz in
`(QHP)(P rho_H^(1/2))` and `Q rho_H^(1/2)`. The branch energies are finite: the `P` branch is finite rank in the operator domain, and (9) makes its cross energy bounded, so the finite original thermal energy controls the `Q` branch as well.

The general projection lemma therefore gives
\[
0\le\log Z_H-\log Z_C
\le\frac{h_2(p)+256\beta N^3\sqrt p}{1-p}.
\tag{11}
\]
Eventually `p<=1/2`. Equation (2) implies
`p <= 2^19 N^2 exp(-2a_* N^(3/2))`; the high-energy tail is smaller than the same exponential for `N>=256`. Use, for example, `h_2(p)<=2 sqrt(p)`. Dividing (11) by `N^2` proves the first line of (3).

For the actual compressed Gibbs state, the form identity yields exactly
\[
D(\rho_C\|\rho_H)=\log Z_H-\log Z_C.
\tag{12}
\]
Both energies and entropies are finite; min-max bounds the warmer compressed heat trace by the full one. Quantum Pinsker then proves the second line of (3). The normalized postselected state `Q rho_H Q/(1-p)` is used only as a variational trial; it is not identified with `rho_C`.

## Energy transfer

Take `J` slightly larger than `I`, still inside `(beta_b,infinity)`, and use `m_0(J)` as the mass threshold. On `J` define
\[
f_N=N^{-2}\log Z_H,\qquad q_N=N^{-2}\log Z_C.
\]
The first line of (3) gives
`0<=f_N-q_N<=delta_N=C_{m,J}N^2 exp(-a_* N^(3/2))`.
At fixed positive mass, the adopted heat upper bound and the invariant Gaussian lower trial bound the full second energy moment by `M_{m,J}N^4`. Consequently
\[
0\le f_N''(\beta)=N^{-2}\operatorname{Var}_{\rho_H}(H)
\le M_{m,J}N^2.
\tag{13}
\]
Forward and backward convex secants of `q_N`, using only (13) for `f_N`, imply
\[
|f_N'-q_N'|\le\delta_N/h+M_{m,J}N^2h/2
\tag{14}
\]
whenever `beta +/- h` remain in `J`. With
`h=sqrt(2 delta_N/(M_{m,J}N^2))`, this proves the last line of (3). The derivatives are the exact finite-rank negative energy densities because the projection is temperature independent. Neither differentiability of an unknown planar pressure nor a trace-norm argument for an unbounded observable is used.

## The previous kernel witness and the remaining target

The preceding determinant witness has exactly `N` bosonic quanta. For every `N>=2048`, `k>=N`. Thus its orthogonal projection `P_mid` satisfies `P_mid<=P`, and (2) gives
\[
\operatorname{Tr}(P_{\rm mid}\rho_H)
\le2^{18}N^2e^{-2a_*N^{3/2}}+e^{-N^2/2}.
\tag{15}
\]
Its large algebraic dimension and exact trial energy formula remain correct. The new conclusion is an actual thermal suppression, derived from an operator estimate rather than an inference from trial energy.

The previous fermion-bulk projection commutes with `P`, because it acts on a different Fock factor. The spectral estimates can therefore be used together to locate low-energy states away from both occupation edges. This statement does not claim that the two compressed Gibbs states factorize or that the original Hamiltonian commutes with either projection.

The remaining adjacent-rank restriction kernel includes determinant multiples and tensor relations at bosonic occupation proportional to `N^2`. Their thermal contribution and the Hamiltonian error of a true cross-rank replacement remain unbounded by this batch. No full-sequence planar energy limit, zero-mass energy limit, or `t^(14/5)` coefficient is established.

All thermal conclusions retain the evidence status of (4)--(5). The new spectral calculation and this conditional transfer have explicit proofs but have not received independent or formal verification.
