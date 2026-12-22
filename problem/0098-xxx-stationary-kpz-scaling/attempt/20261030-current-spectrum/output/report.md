# Current-spectrum research report

Started: 2026-10-30; latest batch completed: 2026-10-31, Asia/Shanghai. **Verdict: the fixed XXX stationary KPZ conjecture remains unresolved.** This attempt supplies analytic transport and current bounds, explicit control for growing target labels, and sharp restrictions on several proposed continuation routes. In particular the actual classical norming-source Gram form diverges with volume, so the reference's suggested bounded-Gram route cannot hold. The derivations use the exact source inputs recorded in each proof; the complete batch awaits independent review.

## Target and reference

The [unchanged problem](../../../problem.md) fixes the spin-1/2 XXX interaction, the full infinite-temperature product trace at zero field, the thermodynamic-first limit, and the variance-one Prähofer–Spohn stationary two-point shape. The desired conclusion is

\[
4\sum_x C(x,t)\varphi\!\left(\frac{x}{a t^{2/3}}\right)
\longrightarrow\int f_{\mathrm{KPZ}}(u)\varphi(u)\,du
\qquad(\varphi\in\mathcal S),
\]

with one positive, time-independent constant \(a\).

The reference was read at [commit 7b7fd2ff9a22eb2d646826bff4c6f459dd502062](https://github.com/TheorySwampland/xxx-spin-chain/tree/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling), including its entry, problem, report, handoff, and the derivations used below. Its broad route reduces the profile to a fundamental-to-giant resolvent comparison and the long-time profile of a selected stationary Ishimori flow. Both remain open. The source report's microscopic second-moment bounds are adopted with their stated scope; the large carrier-algebra proof is not repeated here.

## Pointwise microscopic transport

The [two-frequency argument](../work/pointwise-transport.md) combines the reference estimates

\[
c z^{-1/7}[\log(1/z)]^{-1/7}
\leq\widetilde G(z)\leq Cz^{-5/7}
\]

for the physical zero-momentum spin-current response. If \(\mu\) is its positive spectral measure, then for every \(r,z>0\),

\[
\mu([-r,r])\geq z\widetilde G(z)-\frac{2z^2}{r}\widetilde G(r).
\]

Taking \(z=\eta r^{3/2}[\log(1/r)]^{-1/8}\) with a sufficiently small fixed \(\eta\) gives

\[
\mu([-r,r])\geq c r^{9/7}[\log(1/r)]^{-1/4}.
\]

The exact current variance identity now implies

\[
\boxed{M_2(t)\geq c t^{5/7}(\log t)^{-1/4}
\quad\text{for every sufficiently large }t.}
\]

The existing stronger bound on a dyadic time average, of order \(T^{8/7}(\log T)^{-1/7}\), is retained. The new result has a weaker exponent and a stronger time quantifier. It excludes late returns below a quantitative scale without assuming a sign for spatial correlations.

A positive, even, bounded-support spectral measure with geometrically accelerating gaps supplies an analytic limitation: it obeys even the stronger log-free lower response \(cz^{-1/7}\) and the same upper response \(Cz^{-5/7}\), while its integrated-current variance is \(O(T_n^{5/7})\) along infinitely many times. Its total mass is \(1/8\), it has no zero atom, and all frequency moments are finite. Thus no larger universal pointwise power follows from these scalar spectral inputs alone. This is a countermodel to a proposed abstract implication, not a model of XXX or a counterexample to KPZ. The logarithmic loss is not claimed optimal.

## Stronger difference-current response

The [weighted carrier argument](../work/pauli-weight-absorption.md) proves, for an operator of minimum Pauli weight \(m\) on \(L\) sites and \(r\) fresh carrier rows of size \(c\),

\[
\|\Gamma_{r,c,I}(P)\|_2^2
\leq C_m(L^4r/c^2)^m\|P\|_2^2.
\]

The operator-state recursion retains every coherence within a physical parity sector. Each fresh row resets its auxiliary-rank cutoff, so the estimate does not require \(r\leq c\). A second degree filtration separates collective one-body spin from its orthogonal complement and gives

\[
\|(\mathcal E_{r,c}-I)R_{r,c}^\alpha\|_2
\leq C r^{3/2}/c^3,
\]

improving the reference's \(r^{5/2}/c^3\) estimate.

Apply this to the calibrated quadratic cancellation in \(j_{D_a}\), sum the higher-weight exact-span pieces, and retain the complete overlap/contact sector using the reference's finite-interval rank-one contraction. The full current average satisfies

\[
\left\|N^{-1}\sum_{r<N}\theta_c(k)^rj_{D_a}(k)\right\|_k^2
\leq C_a\left[N^{-1}+N^3c^{-6}+k^2Nc^{-2}
+e^{-\gamma_a\sqrt c}+k^2\right].
\]

Choosing \(c\asymp N^{2/3}\), then optimizing the exact current-height primitive, yields

\[
\boxed{zG_{D_a}(0,z)\leq C_a z^{6/17},}
\qquad
\left\|\int_0^t e^{s\delta_{D_a}}j_{D_a}\,ds\right\|_0^2
=O_a(t^{28/17}).
\]

This is a quantitative improvement for the **difference dynamics**. It does not replace the original Hamiltonian's second-moment upper exponent \(12/7\). It closes a previously separate source/contact estimate, but the resulting freezing length \(t^{14/17}\) still exceeds \(t^{2/3}\). On the target corner scale its bound is \(O_a(\delta^{-16/17})\), which does not tend to zero.

## Explicit control of a growing target

The [uniform target calculation](../work/uniform-target-response.md) now replaces the unspecified \(C_a\). Put \(h_a=1+\log(2a)\). Quantitative scalar-charge locality, the exact current norm, and clipping the overlap covariance before summing the lag give

\[
\boxed{
zG_{D_a}(0,z)\leq
C\min\{1,a^{48/17}h_a^4z^{6/17}\},
}
\]

with an absolute constant. At finite physical momentum a conservative additional term is \(Ca^8h_a^8k^2\). The associated integrated-current bound is

\[
\left\|\int_0^t\alpha_s^{D_a}(j_{D_a})\,ds\right\|_0^2
\leq C\min\{t^2,a^{48/17}h_a^4t^{28/17}\}.
\]

The source estimate uses carrier size \(c\asymp a^4h_a^{9/2}N^{2/3}\), yielding a complete current-average error \(Ch_a/N\) and primitive cost \(Ca^{16}h_a^{18}N^{14/3}\). Their optimization gives the displayed bound.

In particular,
\[
a(z)^8h_{a(z)}^{34/3}z\longrightarrow0
\quad\Longrightarrow\quad
zG_{D_{a(z)}}(0,z)\longrightarrow0.
\]
This is genuine control along a growing-label diagonal. For instance a power \(a(z)\asymp z^{-\beta}\) with \(0<\beta<1/8\) satisfies the condition. It does not reach the stronger critical corner estimate: the frequency exponent is still insufficient before any growing-label loss is introduced.

## The positive averaging frontier

The [inhomogeneous carrier theorem](../work/carrier-averaging-frontier.md) extends absorption to unequal fresh carrier sizes. The relevant budget on a row interval is
\[
T_{i,j}=\sum_{s=i}^{j-1}c_s^{-2},
\qquad
\|\Gamma_{i,j}(P)\|_2^2\leq C_m(L^4T_{i,j})^m\|P\|_2^2.
\]
The collective-spin cancellation retains degree three, and the full contact estimate extends to arbitrary convex weights on successive transformation prefixes.

This larger class has a sharp optimization constraint. For weights \(\alpha_r\geq0\), \(\sum_r\alpha_r=1\), set
\[
\beta_s=\sum_{r>s}\alpha_r,\qquad
S=\sum_s\beta_sc_s^2.
\]
Then
\[
\sum_i\alpha_i^2+
\sum_{i<j}\alpha_i\alpha_jT_{i,j}^m\leq\varepsilon
\quad\Longrightarrow\quad
\boxed{S^2\geq c_m\varepsilon^{-4-2/m}.}
\]
Two probability quantiles and Cauchy–Schwarz prove the lower bound; equal weights and equal sizes attain its power.

The exact primitive before conserved-spin subtraction has norm comparable to \(S\), so this is an actual norm obstruction for that primitive. After subtraction it is a limitation of the separate-height triangle estimate; it does not lower-bound the unknown centered primitive norm. Combining this certificate with the current variational principle gives the best available response power
\[
\frac{2}{5+2/m},
\]
which is \(6/17\) at \(m=3\) and remains below \(2/5\) at every finite \(m\). Positive nonuniform schedules cannot improve that power within this certificate. Signed cancellation, the centered cross covariance, and fixed-probe constructions are not excluded.

## Complete static contact coefficient

For the calibrated giant charge \(K_a\), put \(D_a=H-K_a\), and let \(\mathcal C_D(a)\) denote the complete spin–scalar transfer-charge contact capacity of its spin current, with the reference normalization. The [matched-label calculation](../work/sharp-contact-capacity.md) sharpens the reference's \(\Theta(\log a)\) estimate to

\[
\boxed{\mathcal C_D(a)=\frac{25}{288}\log a+o(\log a).}
\]

Two disjoint label regions contribute. Labels far below \(a\) retain coefficient \(1/18\). Labels \(b=a-d\), \(1\ll d\ll a\), contribute an additional \(1/32\). The second coefficient follows from the exact innovation limit

\[
w_{K,a,2b-1}(v/d)\longrightarrow\frac34 v e^{-v},
\]

with half-integer label spacing. The reference's uniform envelopes bound the intermediate region and the entire tail, so the proof retains all scalar labels and rapidities.

This is a static susceptibility result. It does not upper-bound the positive dynamical current response, nor establish the selected-scale Poisson estimate required by the corner comparison.

The [current-corrector calculation](../work/discrete-current-corrector.md) identifies the missing part precisely. For a conserved charge vector \(q\), let \(U(k)=\theta_{2,0}(k)\), \(Q=-iU(0)^*U'(0)\), and \(P\) project onto the \(U(0)\)-invariant subspace. The full current in the frame of velocity five obeys

\[
\|c_q^{\rm mov}\|^2
=\|(PQP-5)q\|^2+\|(I-P)Qq\|^2.
\]

A dressed phase estimate cannot remove the second, nonnegative term. The optimal density-corrector cost is an exact positive resolvent of \(2-U(0)-U(0)^*\), giving a concrete additional spectral target for the new contact layer. Its rate and locality remain unproved.

## Critical classical current fluctuation

For independent uniform spins of the selected stationary chain, write

\[
g_j=\frac{n_j\times n_{j+1}}{1+n_j\cdot n_{j+1}}.
\]

The [joint fluctuation theorem](../work/critical-current-field.md) proves, on every finite set of compactly supported smooth tests,

\[
\left(
\sqrt{\frac3N}\sum_j f(j/N)n_j,
\sqrt{\frac3{N\log N}}\sum_j f(j/N)g_j
\right)
\Longrightarrow(W_0(f),W_1(f)),
\]

where \(W_0,W_1\) are independent standard three-component white-noise fields. All absolute moments of scalar combinations of order strictly below two converge. The proof uses the exact radius tail \(\mathbb P(|g_j|>R)=(1+R^2)^{-1}\), zero adjacent covariances after radial truncation, and an independent-block argument that explicitly preserves the dependence between adjacent currents.

For the actual selected-flow generator \(A n_j=\kappa(g_j-g_{j-1})\), this gives

\[
\frac{N}{\kappa\sqrt{\log N}}A S_N(f)
\Longrightarrow-W_1(f'),
\qquad S_N(f)=\sqrt{3/N}\sum_jf(j/N)n_j.
\]

At the proposed KPZ clock \(N^{3/2}\), these bare packet generator norms diverge as \(\kappa\sqrt{N\log N}\) in every \(L^p\), \(1\leq p<2\). At every fixed nontrivial packet size the second moment is already infinite. An exact finite-sum tail formula records the latter statement:

\[
\lim_{R\to\infty}R^2\mathbb P\left(\left|\sum_j a_j\cdot g_j\right|>R\right)
=\frac13\sum_j|a_j|^2.
\]

The Gaussian limit is spatial and instantaneous. It proves neither temporal white noise nor the long-time spin profile. It specifies a singular current contribution that a valid dynamical derivation must regularize in time.

## Exact classical short-time cusp

The [localized dynamical argument](../work/critical-spin-cusp.md) advances from the static current tail to an actual time-correlation theorem. For any finite real packet \(X=\sum_j v_j\cdot n_j\), set \(a_j=v_j-v_{j+1}\). Then

\[
\boxed{
\|G_tX-X\|_2^2
\sim\frac{2\kappa^2}{3}\sum_j|a_j|^2\,
t^2\log(1/|t|),\qquad t\to0.
}
\]

In particular,

\[
1-3\mathbb E[n_0^z(t)n_0^z(0)]
\sim2\kappa^2t^2\log(1/|t|).
\]

The sharp upper coefficient follows from the exact weak-second-moment derivative tail, stationarity, and the bounded spin increment. For the lower coefficient, isolate one nearly antiparallel bond and use the exact cancellation

\[
\frac{d}{dt}(n_j+n_{j+1})=\kappa(g_{j+1}-g_{j-1}).
\]

It keeps the central current stable on times shorter than its inverse magnitude. A finite-interval stopping argument and stationary \(L^p\) bounds, \(p<2\), control the boundary event. This proves both sides without a temporal mixing assumption.

The positive spin spectral measure consequently has the sharp truncated-moment law

\[
\int_{|\omega|\leq R}\omega^2\nu_X(d\omega)
\sim\frac{2\kappa^2}{3}\sum_j|a_j|^2\log R.
\]

Thus finite spin packets lie in \(D(|H|^s)\) for every \(0<s<1\), and nonzero packets are outside \(D(H)\). The leading local covariance is a discrete Laplacian at distances zero and one. No uniform remainder in the growing packet width, pointwise frequency density, or long-time scaling law is inferred.

## Divergence of the actual norming-source Gram form

The [conditional-prefix argument](../work/norming-source-gram.md) supplies the cross-pole step left open by the reference. For a compactly supported real bounded-variation test, define the actual physical trial
\[
F_L(f)=\sum_a f(\lambda_a)\alpha_am_a^z,\qquad
A_f=\int\frac{|f(\lambda)|^2}{1+\lambda^2}\,d\lambda,
\]
where \(\alpha_am_a^z\) is the reference's conditional projection of \(n_0^z\) onto the spectrum and one residue. If \(P_1\) projects onto all linear one-spin observables, then
\[
\boxed{
\liminf_{L\to\infty}L^{-1/2}\|(I-P_1)F_L(f)\|_2^2
\geq\frac1{9\pi^2}\sqrt{\frac\pi3}\,A_f.
}
\]
Meanwhile
\[
\sum_a\|f(\lambda_a)\alpha_am_a^z\|_2^2
\longrightarrow\frac{A_f}{9\pi},
\quad
\langle n_0^z,F_L(f)\rangle
\longrightarrow\frac1{9\pi}\int\frac{f(\lambda)}{1+\lambda^2}\,d\lambda.
\]

The proof conditions on a macroscopic physical-spin prefix, integrates the remaining iid transported axes using their terminal-group moment densities, and obtains a conditional projection onto the coherent field \(Y_M\). Its exact spectral-parameter covariance has variance of order \(\sqrt M\). The deterministic phase oscillation is negligible even for hard bands: the random Fourier modes are orthogonal, and bounded variation controls the frequency gap. Its one-spin component has bounded norm, which proves that removing the conserved total spin cannot remove the divergence.

For any fixed nonempty bounded band \(B\), take \(f=\mathbf1_B\). The proposed volume-uniform Gram inequality for \(F_B\) is false; its norm-to-direct-sum-mass ratio grows at least as \(\sqrt{L/(3\pi)}\). The static source-over-norm trial efficiency is \(O(L^{-1/2})\). The reference's positive direct-sum slow-frequency measure remains valid, but it cannot be treated as a sum of orthogonal physical modes. No assertion about the exact full Gram asymptotic or a covariance-weighted replacement is made.

## Classical gauge optimum and a remaining low-frequency bridge

The [linear gauge theorem](../work/linear-current-gauge.md) determines the sharp source cost for every finite real packet \(b=\sum_jb_jn_j^z\), including signed and nonuniform coefficients. For \(1<p<2\), with \(M=\kappa^2\sum_jb_j^2\),
\[
\boxed{
\|g_0^z-Ab\|_p\geq
c_p\sqrt{\frac{\log(e+M)}{1+M}}.
}
\]
A triangular gauge attains the order. Conditional expectation first locates a short interval with nonzero residual weight and then isolates disjoint current pairs; the iid heavy-tail CLT and convexity provide the lower bound. Thus the certificate \(2\|b\|_2+T\|g_0^z-Ab\|_p\) has optimum of order \(\sqrt T(\log T)^{1/4}\) at fixed \(\kappa\). This does not lower-bound the actual time-integrated current.

There is also a domain obstruction: no smooth finite-cylinder correction \(B\) can make \(g_0^z-AB\) square integrable. At the outermost occupied site, its exterior singular bond forces a tangential gradient condition; successive removal of sites ultimately leaves an uncanceled boundary current. The same argument shows that smooth finite-cylinder functions in the \(L^2\) generator domain are constant. A random cluster with unbounded support is outside this theorem, but controlling the derivative of its changing boundary remains necessary.

A suitable finite-variance nonlocal residual already exists. With \(I_t=\int_0^tG_sg_0^z\,ds\), set
\[
B_h=-h^{-1}\int_0^hI_s\,ds,\qquad R_h=I_h/h,
\qquad g_0^z=AB_h+R_h.
\]
The existing time-integrated-current theorem gives \(B_h,R_h\in L^2\). The exact additional estimate needed by a spatial averaging argument is
\[
K_h=\sup_{n\geq1}
n\left\|\frac1n\sum_{j=1}^n R_{h,j}\right\|_2^2<\infty
\]
for some fixed \(h>0\). This condition would imply \(\|I_T\|_2^2=O(T)\). It is equivalent to a uniform bound on the zero-momentum Fejér averages of the spatial density
\[
\rho_h(k)=\frac{2[1-\operatorname{Re}F(k,h)]}
{3\kappa^2h^2|1-e^{ik}|^2}.
\]
A pointwise quadratic bound on \(1-\operatorname{Re}F(k,h)\) is sufficient, but is not asserted to be equivalent. Neither \(K_h<\infty\) nor an improvement of the actual \(T\sqrt{\log T}\) variance bound is proved here. The finite-packet short-time cusp has no uniform remainder that would supply this missing spatial estimate.

## Continuation

The most useful remaining objects are positive dynamical responses, retaining physical momentum:

1. Bound the joint covariance of carrier heights after subtracting conserved spin, or prove a fixed-probe current estimate with a more efficient primitive. Target-label growth is now explicit, and positive scheduling cannot repair the current exponent inside the existing certificate. The exact centered covariance in the averaging note is the remaining primitive quantity.
2. Construct a physical norming-source trial with controlled covariance and temporal cost. The original unmodified spectral-band sum has a divergent Gram norm, even after total-spin subtraction. A covariance-weighted or spatially localized replacement needs its own estimate; the direct-sum slow measure alone is insufficient.
3. Prove a uniform spatial Fejér bound for the selected flow's time-regularized current, or a stronger joint low-frequency, low-momentum estimate. This could improve a genuine long-time current bound. The stationary KPZ shape still requires further dynamical information.
4. Analyze the positive discrete-current spectral cost of the near-diagonal contact layer. The exact leakage and corrector formulas remain available; a dispersion-only argument does not control them.

No numerical simulation was performed. External literature search was attempted but the web tool returned errors; consequently this batch makes no updated claim about the literature beyond the retrieved reference snapshot. All asserted new results above have self-contained derivations after their explicitly cited source inputs. No other problem, attempt, or reference file was modified.
