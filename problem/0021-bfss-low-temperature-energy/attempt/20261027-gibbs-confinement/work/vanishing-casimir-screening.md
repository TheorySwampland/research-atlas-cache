# Vanishing-Casimir screening of the ambient Gibbs state

## Result

There is an actual additive-rank comparison for a concrete unconstrained thermal model, rather than an unproved map between inverse-moment forms. Add a positive multiple of the **total** Gauss Casimir to the complete ambient BFSS Hamiltonian. The coefficient may decrease as N^(-a), for any fixed 0 <= a < 1/5. At fixed positive mass and temperature, the resulting full ambient trace is bounded above by the prescribed physical trace after adding only O(N^((1+a)/2)) colors, with a vanishing normalized logarithmic error.

The proof verifies the shape, charge-moment, entropy and spatial-support hypotheses of the source's moment-screen recovery theorem for this particular Gibbs state. It does not assume that typical charges are singlets, that a planar pressure exists, or that a Gram matrix is invertible. The recovery theorem is an inherited research result, with its stated source status; it is not independently reaudited here.

The companion [pressure-envelope consequence](casimir-pressure-envelope.md) proves equality of all-rank pressure upper and lower limits, and a density-one thermodynamic comparison. Neither note asserts trace-norm convergence to the physical Gibbs state or proves the requested fixed-parameter energy limits.

## Convention and theorem

On the complete ambient rank-N Hilbert space, retain the original Hamiltonian
\[
H_{N,m}^{\rm amb}=H_{N,0}^{\rm amb}+m^2W_N,
\qquad W_N=N|X|^2/2,
\qquad g_N^2=1/N.
\tag{1}
\]
All nine bosonic matrices and sixteen real adjoint fermions are present. In the prescribed trace-orthonormal color basis, put
\[
G_N^A=f^{ABC}\left(x_I^B p_I^C-\frac{i}{2}\psi_\alpha^B\psi_\alpha^C\right),
\qquad \mathcal C_N=\sum_A(G_N^A)^2.
\tag{2}
\]
The nonnegative Casimir is defined through the unitary color representation. The ambient Hamiltonian strongly commutes with that representation and its Casimir. Its singlet restriction is exactly the operator in the problem. The spin-traced supercharge identity gives H_(N,0)^amb >= 0, before imposing Gauss' law.

Fix a in [0,1/5), a positive c, and define
\[
\widehat H_{N,m}^{a,c}=H_{N,m}^{\rm amb}+cN^{-a}\mathcal C_N,
\qquad
\widehat Z_{N,m}^{a,c}(\beta)=\operatorname{Tr}_{\rm amb}
 e^{-\beta\widehat H_{N,m}^{a,c}}.
\tag{3}
\]
The sum is the nonnegative joint form sum. At positive mass it has compact resolvent and finite positive-time heat trace. Let Z_(N,m)^s denote the original ordinary full-singlet trace, and write
\[
p_N=N^{-2}\log Z_{N,m}^s,\qquad
\widehat p_N(c)=N^{-2}\log\widehat Z_{N,m}^{a,c},\qquad
\gamma_a=\frac{1-5a}{14}>0.
\tag{4}
\]
The dependence on the fixed m and beta is suppressed in pressure notation only.

**Theorem.** Fix 0 < m <= 1, a compact positive inverse-temperature interval I, and 0 < c_- <= c_+ < infinity. There are constants R >= 1 and C < infinity such that, with
\[
q_N=\left\lceil\sqrt{R+1}\,N^{(1+a)/2}\right\rceil,
\tag{5}
\]
all sufficiently large N satisfy, uniformly for beta in I and c in [c_-,c_+],
\[
\boxed{
 Z_{N,m}^s(\beta)\le\widehat Z_{N,m}^{a,c}(\beta),\qquad
 \log\widehat Z_{N,m}^{a,c}(\beta)
 \le\log Z_{N+q_N,m}^s(\beta)+CN^{2-\gamma_a}.
}
\tag{6}
\]
Equivalently, after absorbing the rank-normalization correction,
\[
\boxed{
0\le\widehat p_N(c)-p_N
\le p_{N+q_N}-p_N+CN^{-\gamma_a}.
}
\tag{7}
\]
The buffer q_N is additive, not the fixed tensor multiplier used in earlier batches. The recovered target uses the original coupling 1/(N+q_N), the same scalar mass m, and the same beta. In particular q_N/N tends to zero.

For 0 < a < 1/5 the penalty coefficient tends to zero. This is **not** a small-operator-norm perturbation and is not a statement about setting the coefficient equal to zero. A nontrivial center-neutral representation has Casimir at least 2N, so its minimum added energy is 2cN^(1-a), which still diverges.

## Source dependency

The source repository is read only at commit `104716666422a5bb310d009b335baf713fea58a5`.

The ambient positivity, color normalization and elementary oscillator confinement estimate are those of [operator audit](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/operator-audit.md). The finite-rank radial weighted estimate is the operator part of this attempt's [Gibbs radius tail](gibbs-radius-tail.md). Only an elementary ambient heat bound is used below, not its later extensive physical heat application.

The essential geometric input is [moment screen recovery](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/moment-screen-recovery.md), equations (1)-(4) and (23). In the notation needed here it states: an invariant ambient rank-N density sigma with finite entropy and energy, support |X|^2 <= K N, energy at most E_0 N^2, and center-neutral charges lambda can be recovered at rank N+q when 9q <= N and
\[
\lambda_{4q+1}\le8q,\qquad -\lambda_{N-4q}\le8q.
\tag{8}
\]
Writing
\[
L_\lambda=\sum_i(|\lambda_i|-8q)_+,\qquad
\mathfrak B=1+\frac{\overline L}{N}
 +\frac{\overline C}{Nq^2}
 +\frac{\overline{L^2}}{N^2q},
\tag{9}
\]
if b >= 1, mathfrak B <= C_0 b, and z_b=(q/N)b^2 <= 1, its physical output omega obeys
\[
\begin{aligned}
\operatorname{Tr}(H_{N+q,m}\omega)
 &\le\operatorname{Tr}(H_{N,m}^{\rm amb}\sigma)
       +C_{m,K,E_0,C_0}N^2z_b^{1/7},\\
S(\omega)&\ge S(\sigma)-H(p_\lambda)
                  -\sum_\lambda p_\lambda\log d_\lambda
                  -\log(256N/q).
\end{aligned}
\tag{10}
\]
The original corner interaction, including its Yukawa term, is retained by that construction. The application below verifies every displayed hypothesis. The source's independent-review record is inherited, not newly certified. No long extensive heat-covering theorem or dilute-block pressure lower bound is needed in this batch.

## Charge size and representation entropy

Every charge in the ambient BFSS representation is center neutral: bosons transform by conjugation and the fermion representation is the exterior algebra of eight complex adjoints. Its dominant weights can therefore be written as decreasing integral vectors
\[
\lambda_1\ge\cdots\ge\lambda_N,\qquad\sum_i\lambda_i=0.
\]
Define
\[
\ell_\lambda=\sum_{\lambda_i>0}\lambda_i
             =\frac12\sum_i|\lambda_i|,
\qquad
C_\lambda=\sum_i\lambda_i^2+
           \sum_i(N+1-2i)\lambda_i.
\tag{11}
\]
These are the trace-normalized Casimir eigenvalues; the adjoint has C=2N.

Two elementary all-rank bounds are
\[
\boxed{C_\lambda\ge N\ell_\lambda,\qquad
       \log d_\lambda\le2\ell_\lambda\log N.}
\tag{12}
\]
For the first, the linear part of C equals sum_(i<j)(lambda_i-lambda_j). If there are p positive entries, r negative entries and z zero entries, the positive-negative and nonzero-zero pairs alone contribute
(p+r+2z)ell=(N+z)ell >= N ell. All other differences and the quadratic part are nonnegative.

For the dimension bound, let mu and nu be the positive and reversed negative partitions of lambda; both have size ell. The representation with highest weight lambda is the Cartan component of S_mu(C^N) tensor S_nu((C^N)^*). This tensor product is contained in (C^N)^(tensor ell) tensor ((C^N)^*)^(tensor ell), of dimension N^(2ell). The assertion also holds for ell=0.

If C_lambda <= R N^(2+a), put T_N=R N^(1+a). Then ell_lambda <= T_N. The number of possible dominant integral vectors is at most (2 floor(T_N)+1)^N. Consequently every probability distribution supported on these charges satisfies
\[
\boxed{
H(p_\lambda)+\sum_\lambda p_\lambda\log d_\lambda
\le N\log(2\lfloor T_N\rfloor+1)+2T_N\log N
\le C_R N^{1+a}\log N.
}
\tag{13}
\]
This controls the actual two entropy losses in (10), not only the number of charge labels.

For completeness, the Casimir gap used in the scope discussion follows directly from (11). For a nonzero dominant integral zero-sum vector every partial sum S_j=sum_(i<=j)lambda_i, 1 <= j < N, is a positive integer. A zero interior partial sum would, by monotonicity and the total zero sum, force every entry to vanish. Hence the linear part equals 2 sum_j S_j >= 2(N-1), while sum_i lambda_i^2 >= 2. Thus C_lambda >= 2N, with equality at the adjoint weight (1,0,...,0,-1).

## Elementary thermal budget

Put d=N^2-1. On the ambient space,
\[
H_{N,m}^{\rm amb}\succeq T+(m^2/2)W_N-32d/m^2.
\tag{14}
\]
The comparison oscillator has frequency m/sqrt(2). Its full fermionic multiplicity and the physical invariant Gaussian trial give
\[
\begin{aligned}
Z_{N,m}^{\rm amb}(\beta)
 &\le2^{8d}e^{32\beta d/m^2}
      [2\sinh(\beta m/(2\sqrt2))]^{-9d},\\
Z_{N,m}^s(\beta)&\ge e^{-\beta c_m d},
\qquad c_m=(45+9m^2)/4.
\end{aligned}
\tag{15}
\]
The lower trial is the frequency-one invariant bosonic Gaussian times the complex-fermion exterior vacuum. Its Yukawa expectation is zero by bosonic parity. The upper inequality is the oscillator eigenvalue comparison followed by the ambient trace.

The added Casimir is nonnegative and vanishes on every singlet. Thus
\[
Z_{N,m}^s\le\widehat Z_{N,m}^{a,c}\le Z_{N,m}^{\rm amb}.
\tag{16}
\]
On any fixed compact positive interval, including the warmer inverse temperatures needed below, (15)-(16) imply rank-uniform normalized logarithm bounds. They also imply
\[
\log\frac{\widehat Z(\beta/2)}{\widehat Z(\beta)}\le A N^2,
\quad
\Pr_{\widehat\rho}\{\widehat H>uN^2\}
\le\min\{1,e^{(A-\beta u/2)N^2}\}.
\tag{17}
\]
In particular the first and second moments of widehat H are at most C N^2 and C N^4. These bounds are uniform even over all nonnegative penalty strengths. They do not require a low-temperature assumption.

Choose a fixed R >= 1, sufficiently large on I and the c interval. Since H and the Casimir commute, the exact Casimir cutoff
\[
\mathscr R_N=\mathbf1_{[0,RN^{2+a}]}(\mathcal C_N)
\tag{18}
\]
satisfies
\[
\operatorname{Tr}(\widehat\rho(1-\mathscr R_N))
\le e^{-\beta cR N^2}
       \frac{Z_{N,m}^{\rm amb}(\beta)}{Z_{N,m}^s(\beta)}
\le e^{-2N^2}.
\tag{19}
\]
For example it suffices to take beta c_- R larger than the uniform normalized logarithm of the ratio in (19), by at least two. R is independent of rank. The normalized restricted Gibbs state rho_R has free entropy log Z_R for widehat H, where
\[
\log Z_R\ge\log\widehat Z-2e^{-2N^2}.
\tag{20}
\]
It still contains all singlets, is invariant, and has mean widehat H at most C N^2.

## Spatial localization without a physical heat-covering input

The scalar radius commutes with the color action and its Casimir. The radial weighted eigenfunction argument therefore applies in every charge sector. One can see this without any new angular differential estimate: choose a simultaneous eigenbasis of H and the Casimir. The weighted bound for an H eigenvector uses its unpenalized energy E, which is no larger than its penalized energy. Summing it with the penalized Boltzmann weights gives
\[
\left\langle e^{a_\beta m^2W_N}\right\rangle_{\rho_R}
\le2\frac{Z_R(\beta/2)}{Z_R(\beta)},
\qquad a_\beta=\min\{1,3\beta/16\}.
\tag{21}
\]
The operator proof of the radial bound uses ambient H_(N,0) >= 0 and the scalar kinetic IMS identity; neither requires singlet support. Here Z_R(beta/2) <= Z^amb(beta/2), whereas Z_R(beta) >= Z^s(beta). Equations (15) and (21) yield a fixed K such that
\[
\operatorname{Tr}\rho_R\mathbf1_{\{|X|^2>KN\}}\le2e^{-3N^2}
\tag{22}
\]
throughout the chosen parameter intervals. K may depend on the fixed mass, and is not asserted uniform as m goes to zero.

Choose the usual real radial IMS pair f,g with f^2+g^2=1, f=1 on |X|^2 <= K N, f=0 on |X|^2 >= 2K N, and derivatives supported in between. The extra Casimir commutes with f and g exactly. Hence the localization error for widehat H is still
\[
f\widehat Hf+g\widehat Hg-\widehat H
=\frac{|\nabla f|^2+|\nabla g|^2}{2N},
\quad 0\le W_{\rm IMS}\le C/(KN^2),
\tag{23}
\]
with support in the exponentially unlikely annulus.

Let epsilon=Tr(rho_R g^2), sigma=f rho_R f/(1-epsilon), and define the exterior branch when epsilon>0. The isometry psi -> (f psi,g psi), followed by dephasing its two-dimensional flag, gives
S(rho_R) <= h_2(epsilon)+(1-epsilon)S(sigma)+epsilon S(exterior).
The variational upper bound for the exterior branch uses the same Casimir-restricted ambient Hamiltonian and partition function Z_R. Combining it with (23) gives
\[
\mathcal F_{\widehat H}(\sigma)
\ge\log Z_R-
 \frac{h_2(\epsilon)+\beta\operatorname{Tr}(\rho_R W_{\rm IMS})}{1-\epsilon}.
\tag{24}
\]
This is a free-entropy bound for the localized trial state, not an identification with a hard-wall Gibbs state.

All branch energies and entropies are finite: localization preserves the original positive-mass form domain, commutes with the Casimir, and the oscillator entropy-energy bound applies. Equations (17), (22)-(24) show that sigma is invariant, has support |X|^2 <= 2K N and Casimir at most R N^(2+a), and obeys
\[
\begin{aligned}
\operatorname{Tr}(H_{N,m}^{\rm amb}\sigma)&\le E_0 N^2,\\
S(\sigma)-\beta\operatorname{Tr}(H_{N,m}^{\rm amb}\sigma)
&\ge\log\widehat Z-CN^2e^{-c_0N^2}.
\end{aligned}
\tag{25}
\]
For the second inequality, subtracting the positive Casimir penalty only increases the free entropy. Its possible favorable contribution is discarded. This verifies the spatial, energetic and entropic requirements of the geometric recovery input.

## Verification of the screening budget

Use q=q_N from (5). Eventually 9q <= N. If lambda_(4q+1)>8q, then ell_lambda>(4q+1)8q>32q^2, contradicting ell_lambda <= R N^(1+a) <= q^2. The same argument applies to the negative partition. Thus both shape conditions (8) hold for every occupied charge.

The clipped degree and Casimir moments obey
\[
\overline L\le2R N^{1+a},\qquad
\overline{L^2}\le4R^2N^{2+2a},\qquad
\overline C\le R N^{2+a}.
\tag{26}
\]
Consequently
\[
\mathfrak B
\le1+2R N^a+\frac{R N^{1+a}}{q^2}
                   +\frac{4R^2N^{2a}}q
\le C_R N^a.
\tag{27}
\]
In the last term q is of order N^((1+a)/2); its exponent (3a-1)/2 is smaller than a. Set b_N=N^a, so b_N>=1. The small parameter in (10) is
\[
z_{b_N}=\frac{q_N}{N}N^{2a}
\le C_R N^{-(1-5a)/2},
\qquad
z_{b_N}^{1/7}\le C_R N^{-\gamma_a}.
\tag{28}
\]
This is precisely the origin of the range a<1/5. The endpoint is not covered by a vanishing-error estimate.

Apply (10) to sigma. Equation (13), and the logarithmic localization loss in (10), give an actual physical rank-(N+q_N) density omega with
\[
\begin{aligned}
\langle H_{N+q_N,m}\rangle_\omega
&\le\langle H_{N,m}^{\rm amb}\rangle_\sigma+CN^{2-\gamma_a},\\
S(\omega)&\ge S(\sigma)-C_RN^{1+a}\log N.
\end{aligned}
\tag{29}
\]
The entropy loss divided by N^2 is o(N^(-gamma_a)). Combining (25), (29) and the target physical Gibbs variational principle proves the upper inequality in (6). The lower inequality is already (16). Uniform bounds on |p_(N+q_N)| from (15), and q_N/N=O(N^(-(1-a)/2)), absorb the normalization correction and prove (7).

This application uses the source theorem on the actual charge distribution of a localized ambient Gibbs state. No unproved cross-rank coefficient map, assumed factorization, or assumed small Gram eigenvalue is inserted.

## Scope and research consequence

The auxiliary operator (3) is an explicit canonical polynomial differential operator of degree at most four, acting on the full tensor-product ambient Hilbert space. Its definition requires no Haar integral or singlet basis. That does not make its spectral computation efficient, nor does the vanishing coefficient make the penalty's operator norm small.

The new inequality has an additive, sublinear rank buffer. It is not the squared-entropy multiplier inequality for independent smaller-rank copies, and it does not rescue the previously excluded locally singlet tensor amplification. The recovered state is produced by charged screening, not by keeping all source factors in their own singlet spaces.

Gauge-Casimir energy penalties are established tools; for background see Halimeh, Lang and Hauke, [Gauge protection in non-Abelian lattice gauge theories](https://arxiv.org/abs/2106.09032). That work is not being used as a BFSS large-rank theorem. The new content here is the thermal application of the pinned BFSS screening theorem, the verified representation/entropy budget, and the resulting vanishing-coefficient cross-rank estimate.

This batch contains analytic deductions only. No numerical example, parameter scan, old-script rerun, independent subagent audit, or formal verification was performed. The original fixed-parameter energy limits and the 14/5 coefficient are not proved. The comparison preserves the original order by fixing positive mass first; no bound uniform on arbitrary diagonal mass paths is asserted.
