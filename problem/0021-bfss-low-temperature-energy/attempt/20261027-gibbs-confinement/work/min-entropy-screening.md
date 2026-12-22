# Min-entropy screening and actual spectral multiplicity

## Result and distinction

The preceding [vanishing-Casimir screening](vanishing-casimir-screening.md) compared canonical traces by recovering a charged Gibbs density at a slightly larger physical rank. Its von Neumann entropy bound alone does not give a microcanonical counting comparison: a small high-energy part could carry much of that entropy.

Here the same geometric recovery is used with an additional, explicit operator-norm estimate on its output density. Charge pairing removes a representation factor, but each subsequent branch is an isometry after its exact Gram normalization. There are only subexponentially many representation/branch degrees of freedom at the charge cutoff of interest. Consequently the recovery loses only o(N^2) **min-entropy**, including for a uniform density on an exponentially large spectral subspace. Combining that estimate with the recovered mean energy gives an actual eigenvalue-counting inequality, with a vanishing energy-density shift. This is not a count inferred from a Legendre transform or from assumed equivalence of ensembles.

The construction inherits the source moment-screen recovery geometry. Its isometries, charge-dependent frequencies, localization partition, and energy estimate are used with precisely their recorded hypotheses. They are not independently recertified here. The new norm/counting deductions below are analytic and have not received independent review.

## Fixed convention

Fix 0<m<=1, 0<=a<1/5, and c in a compact interval [c_-,c_+] with c_->0. On the full ambient rank-N space put
\[
\widehat H_N=H_{N,m}^{\mathrm{amb}}+cN^{-a}\mathcal C_N,
\qquad \mathcal C_N=\sum_A(G_N^A)^2.
\tag{1}
\]
The Casimir contains both bosonic and fermionic Gauss generators. It strongly commutes with H^amb, is nonnegative, and vanishes exactly on the original physical singlets. All couplings, the scalar regulator, and the energy zero are those of the problem.

Use energy-density counts
\[
\widehat{\mathcal N}_N(x)=\operatorname{Tr}_{\mathrm{amb}}
 \mathbf1_{[0,xN^2]}(\widehat H_N),\qquad
\mathcal N_N^s(x)=\operatorname{Tr}_{\mathrm{singlet}}
 \mathbf1_{[0,xN^2]}(H_{N,m}).
\tag{2}
\]
They are finite at fixed positive mass. No statement about a finite massless full-space count is made.

Fix an arbitrary finite upper density E_*>0. Choose
\[
R\ge\max\{1,(E_*+1)/c_-\},\qquad
q_N=\left\lceil\sqrt{R+1}\,N^{(1+a)/2}\right\rceil,
\qquad M_N=N+q_N,
\qquad \gamma=\frac{1-5a}{14}>0.
\tag{3}
\]
Eventually 9q_N<=N. There are constants C and N_0, depending on the fixed parameters but not on x in [0,E_*], such that, with
\[
\Delta_N=CN^{-\gamma},\qquad T_N=RN^{1+a},\qquad
J_N=\left\lceil256N/q_N\right\rceil,
\]
\[
\mathcal A_N=J_N(2\lfloor T_N\rfloor+1)^N
 N^{2\lfloor T_N\rfloor},
\qquad \epsilon_N=2e^{-4N^2},
\tag{4}
\]
one has, for all N>=N_0 and all 0<=x<=E_*,
\[
\boxed{
\mathcal N_N^s(x)\le\widehat{\mathcal N}_N(x),\qquad
\mathcal N_{M_N}^s\!\left[
 \left(\frac{N}{M_N}\right)^2(x+2\Delta_N)\right]
\ge
\frac{(1-\epsilon_N)\Delta_N}
 {\mathcal A_N(x+2\Delta_N)}\,
\widehat{\mathcal N}_N(x).
}
\tag{5}
\]
The second inequality is an inequality between real numbers and integer counts; no floor is necessary. It is trivial when the source count is zero. In particular a positive right side implies at least one target eigenstate.

The entropy loss in (5) is bounded by
\[
\log\mathcal A_N+
\log\frac{E_*+2\Delta_N}{(1-\epsilon_N)\Delta_N}
=O(N^{1+a}\log N)=o(N^2).
\tag{6}
\]
The target is the **actual** uncut, complete singlet Hamiltonian at rank M_N, with coupling 1/M_N and the same m. This is not an auxiliary compressed Hamiltonian, and no BFSS eigenvalue has been numerically evaluated.

## The recovery map has a controlled norm gain

Read the source [moment screen recovery](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/moment-screen-recovery.md), particularly its carrier/branch construction, equation (10), and equations (20)-(21). Fix its geometric parameters and a finite set of allowed charges \(\mathscr L\). Its input invariant Hilbert-space decomposition is
\[
\mathcal H_{\mathscr L}=\bigoplus_{\lambda\in\mathscr L}
 V_\lambda\otimes\mathcal M_\lambda,
\qquad
\sigma=\bigoplus_\lambda\frac{I_{V_\lambda}}{d_\lambda}
 \otimes\tau_\lambda,
\quad \sum_\lambda\operatorname{Tr}\tau_\lambda=1.
\tag{7}
\]
Here the \(\tau_\lambda\) are unnormalized. The initial radial support condition is imposed on this input; it commutes with the charge decomposition.

The source's invariant localization cutoffs act on multiplicity space as contractions \(f_{\lambda j}\), with
\[
\sum_{j=1}^Jf_{\lambda j}^*f_{\lambda j}=I,
\qquad J\le256N/q.
\tag{8}
\]
After pairing the representation factor with its conjugate carrier, exact pointwise Gram normalization and the tube half-density/orbit map give, for each branch and flavor u, an isometry \(V_{\lambda j u}\) on the branch domain. More precisely, extend it as a partial isometry outside that domain; it remains a contraction and is isometric on the range of \(f_{\lambda j}\). This is exactly where the isometry, rather than an unnormalized Haar projection, is needed.

Keeping the full probability flavor average used in the source, the recovered density has the unnormalized-branch expression
\[
\Phi(\sigma)=\sum_{\lambda\in\mathscr L}\sum_{j=1}^J
 \int V_{\lambda j u}f_{\lambda j}\tau_\lambda
 f_{\lambda j}^*V_{\lambda j u}^*\,d\mu_{\lambda j}(u).
\tag{9}
\]
Each measure is a probability measure. This is a completely positive trace-preserving map on the block-invariant trace-class algebra: take the representation partial trace first, then the localization/isometric branches. It can equivalently be preceded by the compact-group twirl on arbitrary inputs. No favorable input-dependent flavor is selected. The full average retains the source energy bound. Images for different charges or branches are not assumed orthogonal.

If \(\sigma\preceq sI\), then
\(\tau_\lambda\preceq d_\lambda sI\). Every integrand in (9) is therefore at most \(d_\lambda sI\). Summing the finite charge and localization sets proves
\[
\boxed{
\|\Phi(\sigma)\|_\infty
\le J\left(\sum_{\lambda\in\mathscr L}d_\lambda\right)
 \|\sigma\|_\infty.
}
\tag{10}
\]
The factor is d_lambda, not d_lambda squared. The normalized singlet pairing removes the maximally mixed representation factor and is isometric on the multiplicity space; that removal is the sole source of this factor. The continuous flavor average introduces no cardinality factor. Trace-class integration follows from positivity and the preserved total trace. Formula (10) also defines a bounded regular extension on increasing positive finite-rank inputs; an infinite-dimensional identity is not being treated as a trace-class state.

With natural logarithms and \(S_\infty(\rho)=-\log\|\rho\|_\infty\),
\[
S_\infty(\Phi(\sigma))
\ge S_\infty(\sigma)-
 \log\left[J\sum_{\lambda\in\mathscr L}d_\lambda\right].
\tag{11}
\]
This stronger norm statement is derived from the actual branch construction, not from the source's von Neumann entropy inequality. No general channel entropy theorem is required for (10).

## Charge and energy budget for the spectral input

For the dominant integral zero-sum weights of the center-neutral ambient representation, define
\[
\ell_\lambda=\frac12\sum_i|\lambda_i|.
\]
The preceding batch proved directly
\[
C_\lambda\ge N\ell_\lambda,
\qquad d_\lambda\le N^{2\ell_\lambda}.
\tag{12}
\]
On a source spectral subspace of (1) below E_*N^2, ambient positivity and strong commutation imply
\(C_\lambda\le(E_*/c_-)N^{2+a}\le RN^{2+a}\).
Consequently \(\ell_\lambda\le T_N\). There are at most
\((2\lfloor T_N\rfloor+1)^N\) possible dominant weights. Equations (10) and (12) give the uniform norm gain \(\mathcal A_N\) in (4).

The same charge support verifies every hypothesis of the inherited recovery energy estimate. For clarity the relevant checks are retained. If \(\lambda_{4q_N+1}>8q_N\), its positive sum exceeds \(32q_N^2>T_N\), a contradiction; the negative shape condition is identical. For the clipped screen degree \(L_\lambda=\sum_i(|\lambda_i|-8q_N)_+\),
\[
\overline L\le2T_N,\quad
\overline{L^2}\le4T_N^2,\quad
\overline C\le RN^{2+a}.
\]
Thus the source moment parameter obeys
\[
\mathfrak B=1+\overline L/N+
 \overline C/(Nq_N^2)+\overline{L^2}/(N^2q_N)
\le C_RN^a,
\]
\[
(q_N/N)(N^a)^2=O(N^{-(1-5a)/2}).
\tag{13}
\]
Its equation (23), with these fixed budgets, yields an increase of at most
\(C N^{2-\gamma}\) in actual physical energy. The construction can be fixed using E_* and these worst-case budgets, uniformly over all the source energy thresholds in (5).

## Spatial localization of a uniform spectral density

Suppose \(d_x=\widehat{\mathcal N}_N(x)>0\), and take
\[
\rho_x=d_x^{-1}\mathbf1_{[0,xN^2]}(\widehat H_N).
\tag{14}
\]
This density is invariant and \(\|\rho_x\|_\infty=1/d_x\). Choose a joint eigenbasis of H^amb and its Casimir inside this finite spectral subspace. Every unpenalized eigenvalue in that basis is at most E_*N^2.

The finite-rank eigenfunction estimate in [Gibbs radius tail](gibbs-radius-tail.md), at theta=1/2, is
\[
\left\langle e^{Nm|X|^2/2}\right\rangle_{\psi_E}
\le2e^{8E/(3m)}.
\tag{15}
\]
Its proof uses the ambient spin-traced positivity and the scalar kinetic IMS identity, not a singlet heat theorem. Averaging (15) in the normalized density (14) gives
\[
\operatorname{Tr}\rho_x\mathbf1_{\{|X|^2>KN\}}
\le2\exp\left[N^2\left(-mK/2+8E_*/(3m)\right)\right].
\]
Choose once
\[
K\ge\max\{1,16E_*/(3m^2)+8/m\}.
\tag{16}
\]
The resulting bound is \(\epsilon_N=2e^{-4N^2}\), independently of d_x. This is an average in a uniform spectral density; no unproved whole-subspace spatial operator estimate is inferred from individual eigenfunctions.

Let f,g be the invariant scalar radial IMS pair, f=1 on |X|^2<=KN, f=0 on |X|^2>=2KN, and f^2+g^2=1. Put \(\epsilon_x=\operatorname{Tr}(g^2\rho_x)\le\epsilon_N\) and
\[
\sigma_x=f\rho_x f/(1-\epsilon_x).
\]
Then
\[
\|\sigma_x\|_\infty\le\frac1{(1-\epsilon_N)d_x},
\quad \operatorname{supp}\sigma_x\subset\{|X|^2\le2KN\},
\]
\[
\operatorname{Tr}H_{N,m}^{\mathrm{amb}}\sigma_x
\le\frac{xN^2+C/(KN^2)}{1-\epsilon_x}.
\tag{17}
\]
Indeed \(fHf+gHg=H+W_{\mathrm{IMS}}\),
\(0\le W_{\mathrm{IMS}}\le C/(KN^2)\), and \(gHg\ge0\). The scalar cutoff commutes with the Casimir, so the charge bound is unchanged. Positive mass and the polynomial form domain ensure that all branch energies are finite; \(\sigma_x\) itself has finite rank.

Apply the fixed recovery to \(\sigma_x\), producing a genuine rank-M_N singlet density \(\omega_x\). Increasing C in (4) once to absorb the localization error gives simultaneously
\[
\boxed{
\operatorname{Tr}H_{M_N,m}\omega_x\le N^2(x+\Delta_N),
\qquad
\|\omega_x\|_\infty
\le\frac{\mathcal A_N}{(1-\epsilon_N)d_x}.
}
\tag{18}
\]
The original Yukawa term, energy zero and target-rank coupling are retained. Neither the recovered density nor the source density is asserted to be a Gibbs state.

## From mean energy and norm to a true count

For any positive self-adjoint H with finite count at U, and any density \(\omega\) of mean energy at most E<U,
\[
\operatorname{Tr}\omega\mathbf1_{[0,U]}(H)\ge1-E/U,
\qquad
\operatorname{Tr}\omega\mathbf1_{[0,U]}(H)
\le\|\omega\|_\infty\operatorname{Tr}\mathbf1_{[0,U]}(H).
\tag{19}
\]
These are respectively the spectral Markov inequality and the elementary projection trace bound. Set \(U=N^2(x+2\Delta_N)\) in (18)-(19). The probability retained below U is at least \(\Delta_N/(x+2\Delta_N)\), and the second inequality gives exactly (5). No spacing between eigenvalues, semiclassical approximation, or entropy maximizer is assumed.

The first inequality in (5) follows because the penalized operator is exactly H on its singlet subspace. At each rank these singlet eigenvalues are part of the ambient penalized spectrum with their original multiplicities.

The estimate loses a subexponential factor in the **number** of levels, not a small absolute number of levels. It is not a level-by-level isometry or a claim that the entire source spectrum is preserved with the same multiplicity. That distinction is important when the source count has no positive extensive entropy.

## Provenance and an alternative not used

The pinned source geometry is [moment screen recovery](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/moment-screen-recovery.md). The inherited parameter verification is [vanishing-Casimir screening](vanishing-casimir-screening.md). Only the operator part of [Gibbs radius tail](gibbs-radius-tail.md) is needed. The new count theorem does not use the long extensive physical heat-covering theorem, the dilute-block pressure lower bound, or planar factorization.

Standard channel-norm/entropy background is A. S. Holevo, [The entropy gain of infinite-dimensional quantum channels](https://arxiv.org/abs/1003.5765), section 2, especially the bounded extension Phi[I] and Proposition 1. The elementary bound (10) is proved here for the actual recovery map, rather than imported from that general theorem. For min-entropy terminology see R. Koenig, R. Renner and C. Schaffner, [The operational meaning of min- and max-entropy](https://arxiv.org/abs/0807.1338), section I.1; only the unconditional quantity -log||rho|| is used here.

A possible shortcut through a nonnegative gauge-twisted path-integral integrand was considered but is not an input. G. Batra, H. W. Lin and H. Tang, [An effective field theory approach to the sign problem in BFSS](https://arxiv.org/abs/2606.18396), report a continuum Pfaffian phase effect persisting in the large-N regime in their high-temperature expansion. This does not by itself disprove positivity of an already integrated twisted trace, but it does rule out treating pointwise positivity of the fermion-integrated path measure as automatic. No such positivity or phase-quenching assumption enters this spectral argument.

No example, numerical calibration, parameter scan, old-script rerun, independent subagent audit or formal verification was performed. The all-rank and ordered-limit consequences, including the necessary threshold buffering, are in [Casimir spectral counting](casimir-spectral-counting.md). The matching BFSS low-energy density of states and fixed-parameter thermal-limit existence remain unproved.
