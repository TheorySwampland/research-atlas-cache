# Ordered counting, pressure, and energy asymptotics

## Result and role

The earlier [charged effective counting](charged-effective-counting.md) retained a gap between a cumulative state-counting law and the canonical energy coefficient: a Laplace principle and a derivative-limit argument were still required. This note supplies that bridge at the level of **ordered upper and lower envelopes**. Neither a fixed-parameter planar limit nor differentiability of a limiting pressure is assumed.

For a nonnegative family with finite positive-temperature heat traces, a common low-energy counting law with exponent alpha in (0,1) is equivalent to a common low-temperature pressure-envelope law. The latter implies the corresponding energy-envelope coefficient by finite-rank convex secants. An explicit Gibbs concentration bound proves the reverse pressure-to-counting implication without assuming concavity or continuity of a limiting entropy.

A warm-temperature ordered heat bound is needed to exclude an unobserved high-energy contribution in the counting-to-pressure direction. In the BFSS application this remains an inherited source input. The dilute-block lower bound is not needed: the hypothesized positive counting rate supplies its own canonical lower bound.

The theorem is a conversion and comparison result. It does not establish the BFSS counting hypothesis, the existence of the original ordered energy limits at each fixed temperature, or the target coefficient itself.

## Definition and minimal input

Let R be an infinite set of integer ranks. For each N in R and m>0, let H_(N,m)>=0 be self-adjoint with finite heat trace for every beta>0. Set a_N=N^2 and
\[
Z_{N,m}(\beta)=\operatorname{Tr}e^{-\beta H_{N,m}},\qquad
p_{N,m}(\beta)=a_N^{-1}\log Z_{N,m}(\beta),
\]
\[
u_{N,m}(\beta)=a_N^{-1}\operatorname{Tr}(H_{N,m}\rho_{N,m,\beta}),\qquad
\rho_{N,m,\beta}=Z_{N,m}(\beta)^{-1}e^{-\beta H_{N,m}}.
\tag{1}
\]
Write Y=H_(N,m)/a_N when discussing its spectral distribution. Finite heat traces at warmer temperatures justify the finite-rank identities p'=-u and p''=a_N^(-1) Var(H)>=0. There is no statement here about derivatives after taking limits.

For x>=0 define the cumulative physical count and a padded logarithm
\[
\mathcal N_{N,m}(x)=\operatorname{Tr}\mathbf1_{[0,a_Nx]}(H_{N,m}),\qquad
s_{N,m}(x)=a_N^{-1}\log(1+\mathcal N_{N,m}(x)).
\tag{2}
\]
The padding avoids log zero. It neither inserts a physical ground state nor changes Z. Positive extensive counting rates are unchanged by this notation.

For any indexed scalar quantity f, use
\[
\mathcal U_R f=\limsup_{m\downarrow0}\limsup_{N\to\infty,\ N\in R}f_{N,m},\qquad
\mathcal L_R f=\liminf_{m\downarrow0}\liminf_{N\to\infty,\ N\in R}f_{N,m}.
\tag{3}
\]
Denote the resulting count, pressure and energy envelopes by s_+,s_-, p_+,p_-, and u_+,u_-, respectively. All statements below retain exactly the order in (3). In particular m is fixed before the rank limit, and beta or x is fixed before either of those limits.

The extra warm input for the forward implication is only
\[
\boxed{p_+(\beta_0)<\infty\quad\hbox{for some fixed }\beta_0>0.}
\tag{W}
\]
The value can be negative; only an upper bound is used. No uniform estimate along diagonal paths m=m_N is assumed.

Two elementary rules will be used repeatedly. For a finite family of scalar quantities, the upper envelope of their maximum is the maximum of their upper envelopes. Also, when the quantities on the right are finite,
\[
\mathcal L_R(f-g)\ge\mathcal L_R f-\mathcal U_R g,
\qquad
\mathcal U_R(f-g)\le\mathcal U_R f-\mathcal L_R g.
\tag{4}
\]
These follow first for the rank limsup/liminf and then for the mass limsup/liminf. No interchange with an infinite supremum is included in these rules.

## Main theorem

Fix 0<alpha<1 and D>0, and put
\[
\nu=\frac{\alpha}{1-\alpha},\qquad
C=(\alpha D)^{1/(1-\alpha)},\qquad
A=\frac{1-\alpha}{\alpha}C=\frac C\nu.
\tag{5}
\]
Under (W), the counting assertion
\[
\boxed{\lim_{x\downarrow0}\frac{s_-(x)}{x^\alpha}
=\lim_{x\downarrow0}\frac{s_+(x)}{x^\alpha}=D}
\tag{6}
\]
is equivalent to the pressure assertion
\[
\boxed{\lim_{\beta\to\infty}\beta^\nu p_-(\beta)
=\lim_{\beta\to\infty}\beta^\nu p_+(\beta)=A.}
\tag{7}
\]
In fact (7) implies a finite warm upper envelope at any sufficiently large fixed beta_0, so that direction needs no additional warm assumption.

Either assertion implies
\[
\boxed{\lim_{\beta\to\infty}\beta^{\nu+1}u_-(\beta)
=\lim_{\beta\to\infty}\beta^{\nu+1}u_+(\beta)=C.}
\tag{8}
\]
The assertion is about envelopes, not about existence of their inner limits. It is therefore weaker than the full BFSS proposition at fixed temperature, but is sufficient for its coefficient once the required existence statements are separately established.

## Counting to pressure: keep the high-energy tail

Fix epsilon in (0,D). By (6), there is delta>0 such that, for 0<x<=delta,
\[
(D-\epsilon)x^\alpha\le s_-(x)\le s_+(x)
\le(D+\epsilon)x^\alpha.
\tag{9}
\]
At any one such fixed x the lower rate is strictly positive. The definition of the lower envelope then makes the count exponentially large for every sufficiently small fixed mass and all sufficiently large ranks. Consequently replacing log(1+N) by log N loses zero at the ordered a_N scale. The elementary inequality
\[
Z_{N,m}(\beta)\ge e^{-\beta a_N x}\mathcal N_{N,m}(x)
\]
gives
\[
p_-(\beta)\ge(D-\epsilon)x^\alpha-\beta x.
\tag{10}
\]
Choose x=[alpha(D-epsilon)/beta]^(1/(1-alpha)), which lies below delta for large beta. The lower bound is A(D-epsilon) beta^(-nu), where A(D')=(1-alpha)(alpha D')^(1/(1-alpha))/alpha.

For the upper bound, partition [0,delta] into finitely many intervals with endpoints 0=x_0<...<x_J=delta and maximum length Delta. The lower-temperature tail obeys the exact finite-rank estimate
\[
\operatorname{Tr}_{Y>\delta}e^{-\beta H}
\le e^{-(\beta-\beta_0)a_N\delta}Z_{N,m}(\beta_0),\qquad\beta>\beta_0.
\tag{11}
\]
The contribution from the j-th low-energy interval is at most exp(-beta a_N x_(j-1)) N_(N,m)(x_j), including the zero-energy level in the first interval. Taking the logarithm of this finite sum and using (3)-(4) therefore gives
\[
p_+(\beta)\le\max\left\{
\max_{1\le j\le J}[s_+(x_j)-\beta x_{j-1}],\quad
p_+(\beta_0)-(\beta-\beta_0)\delta\right\}.
\tag{12}
\]
The logarithm of J+1 divided by a_N disappears at fixed partition. By (9), the first term in (12) is bounded above by
\[
\sup_{x\ge0}\{(D+\epsilon)x^\alpha-\beta x\}+\beta\Delta
=A(D+\epsilon)\beta^{-\nu}+\beta\Delta.
\]
Only after taking the two envelopes, refine the finite partition so Delta tends to zero. The second term in (12) is eventually negative and hence smaller than the positive first bound. This proves
\[
A(D-\epsilon)\le\liminf_{\beta\to\infty}\beta^\nu p_-(\beta)
\le\limsup_{\beta\to\infty}\beta^\nu p_+(\beta)\le A(D+\epsilon).
\tag{13}
\]
Let epsilon decrease to zero. This proves (7), without interchanging a rank limit with an infinite spectral integral or assuming that a fixed-energy entropy limit exists.

The warm input is essential to this argument. Low-energy counts alone do not bound an arbitrary high-energy part of an infinite-dimensional spectrum. In the BFSS application the source heat upper bound supplies precisely (11) at the ordered scale, not an unregulated heat trace.

## Pressure to actual Gibbs concentration

Assume (7), now writing C=nu A and
\[
x_\beta=C\beta^{-(\nu+1)},\qquad
\alpha=\frac\nu{\nu+1},\qquad
J_\nu(a)=1+\nu a-(\nu+1)a^{\nu/(\nu+1)}.
\tag{14}
\]
Strict concavity of a^alpha gives J_nu(a)>0 for a>0, a!=1, and J_nu(1)=0.

For a>1 choose z=a^(-1/(nu+1))<1. Spectral Markov comparison gives
\[
\Pr_\rho\{Y\ge a x_\beta\}
\le\exp[-(1-z)\beta a_N a x_\beta]\,
\frac{Z_{N,m}(z\beta)}{Z_{N,m}(\beta)}.
\tag{15}
\]
For 0<a<1 use the same z>1 and obtain
\[
\Pr_\rho\{Y\le a x_\beta\}
\le\exp[(z-1)\beta a_N a x_\beta]\,
\frac{Z_{N,m}(z\beta)}{Z_{N,m}(\beta)}.
\tag{16}
\]
After taking the upper envelope of a_N^(-1) times the logarithm, both right sides are bounded by
\[
p_+(z\beta)-p_-(\beta)+(z-1)\beta a x_\beta.
\]
Since beta and z beta both tend to infinity at a fixed ratio, (7) proves the tail-rate bound
\[
\boxed{\limsup_{\beta\to\infty}\beta^\nu\,
\mathcal U_R\!\left[a_N^{-1}\log\Pr_\rho\{Y\gtreqless a x_\beta\}\right]
\le-AJ_\nu(a),}
\tag{17}
\]
where the upper event is used for a>1 and the lower event for a<1. Log zero is interpreted as minus infinity. No lower probability-rate equality is asserted.

In particular, for each fixed eta in (0,1), there are beta_eta<infinity and c_eta>0, with the permissible choice
\[
c_\eta=\frac A2\min\{J_\nu(1-\eta),J_\nu(1+\eta)\},
\]
such that for every fixed beta>=beta_eta, every sufficiently small fixed m, and all sufficiently large N in R,
\[
\boxed{\Pr_\rho\{|Y/x_\beta-1|>\eta\}
\le2\exp[-c_\eta\beta^{-\nu}N^2].}
\tag{18}
\]
To obtain this quantifier from (17), first leave a strict margin between its asymptotic bound and c_eta. Then use the outer mass limsup followed by the inner rank limsup for the two finite events. The mass and rank thresholds may depend on beta and eta. No estimate for an arbitrary joint low-temperature/rank/regulator path is claimed.

## Pressure back to cumulative counting

The elementary upper bound N_(N,m)(x)<=exp(beta a_N x) Z_(N,m)(beta) implies
\[
s_+(x)\le\max\{0,p_+(\beta)+\beta x\}.
\tag{19}
\]
Choose beta=(nu A/x)^(1/(nu+1)). Under (7), (19) gives
\[
\limsup_{x\downarrow0}s_+(x)/x^\alpha
\le D_A,\qquad
D_A=\frac{(\nu+1)A}{(\nu A)^\alpha}.
\tag{20}
\]
The maximum with zero causes no loss because the optimized bound is positive. This handles the padding exactly rather than interpreting it as an extra contribution to Z.

For the lower bound fix eta in (0,1), and use the annulus
\[
(1-\eta)x_\beta\le Y\le(1+\eta)x_\beta.
\]
Its Gibbs probability tends to one in the ordered sense of (18), at every sufficiently large fixed beta. On this annulus,
\[
\mathcal N_{N,m}((1+\eta)x_\beta)
\ge Z_{N,m}(\beta)\,
 e^{\beta a_N(1-\eta)x_\beta}
\Pr_\rho\{(1-\eta)x_\beta\le Y\le(1+\eta)x_\beta\}.
\tag{21}
\]
The logarithm of the last factor divided by a_N has ordered lower envelope zero. Hence
\[
s_-((1+\eta)x_\beta)
\ge p_-(\beta)+\beta(1-\eta)x_\beta.
\tag{22}
\]
Let beta tend to infinity with eta fixed. Since x_beta parametrizes all sufficiently small positive x, (22) yields
\[
\liminf_{x\downarrow0}s_-(x)/x^\alpha
\ge\frac{A+(1-\eta)\nu A}{[(1+\eta)\nu A]^\alpha}.
\tag{23}
\]
Send eta to zero after these limits. Together with (20) this proves (6) with D=D_A, exactly the inverse of the constant relation (5).

This proof does not assume a concave limiting entropy or ensemble equivalence at each fixed positive energy. The strictly concave power law enters only as the common asymptotic envelope; the finite-rank tilted Gibbs estimate supplies the needed energy shell.

## Energy by finite-rank secants, not a derivative-limit interchange

For any fixed lambda>1, convexity of p_(N,m) gives
\[
\frac{p_{N,m}(\beta)-p_{N,m}(\lambda\beta)}{(\lambda-1)\beta}
\le u_{N,m}(\beta)
\le\frac{p_{N,m}(\beta/\lambda)-p_{N,m}(\beta)}{(1-1/\lambda)\beta}.
\tag{24}
\]
Use (4) before taking beta to infinity. Under (7),
\[
\liminf_{\beta\to\infty}\beta^{\nu+1}u_-(\beta)
\ge A\frac{1-\lambda^{-\nu}}{\lambda-1},
\]
\[
\limsup_{\beta\to\infty}\beta^{\nu+1}u_+(\beta)
\le A\frac{\lambda^\nu-1}{1-1/\lambda}.
\tag{25}
\]
Finally send lambda down to one. Both bounds tend to nu A=C, proving (8). There is no assumed differentiability of p_+, p_-, or an unidentified planar pressure. The argument does not make p_+=p_- at an individual fixed beta; it identifies their leading low-temperature coefficient and that of the actual energy envelopes.

Equation (24) also supplies quantitative energy bounds from nonmatching pressure-envelope estimates. Thus future upper and lower counting estimates can be propagated without first asserting an exact equation of state.

## Source and evidence boundary

Laplace optimization, exponential tilting and convex thermodynamic secants are standard. Background primary sources checked for this continuation are J. Voss, [Upper and Lower Bounds in Exponential Tauberian Theorems](https://arxiv.org/abs/0908.0642), and H. Touchette, [The large deviation approach to statistical mechanics](https://arxiv.org/abs/0804.0327). Their general methods are not claimed as new. In particular the fixed-random-variable small-deviation setting of the former is not silently identified with this rank-first, mass-second spectral family; the needed envelope argument is proved here.

No large-deviation principle for BFSS, differentiability theorem, or numerical gravity prediction is imported from those papers. The new use within this attempt is the complete ordered-envelope bridge, its reverse implication, the explicit Gibbs tail scale, and the removal of an unnecessary derivative-limit hypothesis from the coefficient calculation.

No examples, parameter scans, numerical calibration, old-script reruns, independent subagent audit, or formal verification were performed. The BFSS warm bound and the separate all-rank transfer are specified in [all-rank coefficient bridge](all-rank-coefficient-bridge.md). The counting hypothesis itself and the original fixed-parameter convergence requirements remain open research targets.
