# Current-spectrum research report

Started: 2026-10-30; completed: 2026-10-31, Asia/Shanghai. **Verdict: the fixed XXX stationary KPZ conjecture remains unresolved.** This attempt supplies five analytic advances beyond the reference snapshot, together with an exact current-corrector diagnosis. The new derivations await independent review; their exact source dependencies are recorded in each proof.

## Target and reference

The [unchanged problem](../../../problem.md) fixes the spin-1/2 XXX interaction, the full infinite-temperature product trace at zero field, the thermodynamic-first limit, and the variance-one Prähofer–Spohn stationary two-point shape. The desired conclusion is

\[
4\sum_x C(x,t)\varphi\!\left(\frac{x}{a t^{2/3}}\right)
\longrightarrow\int f_{\mathrm{KPZ}}(u)\varphi(u)\,du
\qquad(\varphi\in\mathcal S),
\]

with one positive, time-independent constant \(a\).

The reference was read at [commit 7b7fd2ff9a22eb2d646826bff4c6f459dd502062](https://github.com/ACACIA0047/xxx-spin-chain/tree/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling), including its entry, problem, report, handoff, and the derivations used below. Its broad route reduces the profile to a fundamental-to-giant resolvent comparison and the long-time profile of a selected stationary Ishimori flow. Both remain open. The source report's microscopic second-moment bounds are adopted with their stated scope; the large carrier-algebra proof is not repeated here.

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

This is a quantitative improvement for the **difference dynamics**. It does not replace the original Hamiltonian's second-moment upper exponent \(12/7\). It closes a previously separate source/contact estimate, but the resulting freezing length \(t^{14/17}\) still exceeds \(t^{2/3}\). On the target corner scale its bound is \(O_a(\delta^{-16/17})\), which does not tend to zero. Control uniform in the target label \(a\) is also missing.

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

## Continuation

The most useful remaining objects are positive dynamical responses, retaining physical momentum:

1. Improve the selected-scale current response for \(D_a\) beyond the new exponent \(6/17\), or reduce its primitive cost, on a diagonal compatible with quantum-to-classical matching. The new degree-three absorption estimate is available in the regime \(r>c\), and the full contact sector is controlled. Its fixed-target constants still need quantitative growth bounds.
2. Analyze the actual discrete-current spectral cost of the near-diagonal contact layer. The exact positive leakage and corrector formulas specify what a dispersion-only argument omits.
3. Control a temporally regularized current field for the selected Ishimori flow at frequency of order \(N^{-3/2}\). The spatial CLT and the sharp short-time cusp now fix its instantaneous and high-frequency behavior. Their proofs do not control the low-frequency temporal cancellation or an asymptotic stationary KPZ shape.

No numerical simulation was performed. External literature search was attempted but the web tool returned errors; consequently this batch makes no updated claim about the literature beyond the retrieved reference snapshot. All asserted new results above have self-contained derivations after their explicitly cited source inputs. No other problem, attempt, or reference file was modified.
