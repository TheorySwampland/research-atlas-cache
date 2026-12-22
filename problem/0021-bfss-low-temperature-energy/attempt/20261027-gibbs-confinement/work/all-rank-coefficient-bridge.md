# An all-integer-rank bridge for the BFSS coefficient

## Result and research decision

The previous effective models were constructed at target ranks M=qn. Their same-rank spectral accuracy did not by itself supply all-integer-rank thermodynamics, and the earlier count-to-energy discussion left an ensemble/derivative hypothesis open.

Two existing ingredients and the new [ordered counting-pressure theorem](ordered-counting-pressure.md) now give a sharper route. The source's one-sided relative-rank recovery already identifies the pressure upper and lower rank envelopes on all integers with those on any fixed-multiplier sequence. A common low-energy counting asymptotic on one such effective sequence is consequently equivalent to the same counting asymptotic of the original model on **all** integer ranks, and implies the corresponding all-rank energy-envelope coefficient. No differentiability of a limiting pressure is required for this asymptotic implication.

This separates two tasks rather than conflating them. For the leading coefficient, one may estimate the low-energy count of a fixed-q effective model and use the bridge here. For existence of the requested energy limits at every fixed small mass and temperature, the successful cross-rank interaction/entropy map, or an independent uniqueness argument, is still missing. This batch constructs neither that map nor the needed count asymptotic.

## Pinned input

The starting cache main was `4c43a42ab6612c763045dd576a772baa3cc99fb9`. The attempt entry remained the eleventh-batch blob `581556bd167cf7803a07808bc29527b6ba2f624f`, published in `d5ca64857fa04e55ac5a356febac4eb634513a8f`. The source main was checked and remains `104716666422a5bb310d009b335baf713fea58a5`.

Keep the original H_(N,m), the complete ordinary SU(N)-singlet trace, g_N^2=1/N, the positive scalar mass and the unsubtracted energy zero. Put
\[
p_{N,m}(\beta)=N^{-2}\log Z_{N,m}(\beta),\qquad
u_{N,m}(\beta)=E_{N,m}(1/\beta).
\tag{1}
\]
The three inherited mathematical inputs are explicit.

1. The [source singlet rank continuity, equation (20)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/singlet-rank-continuity.md#actual-gibbs-modulus) states that for fixed m>0 and compact I in (0,infinity),
\[
(p_{n,m}(\beta)-p_{n+r,m}(\beta))_+
\le C_{m,I}(r/n)^{1/7}
+\frac{\log(256n/r)}{(n+r)^2},
\quad 1\le9r\le n,\quad\beta\in I.
\tag{2}
\]
It is a comparison of the actual physical pressures at the prescribed common m and beta. It does not assume a pressure limit. This batch reads and uses its stated conclusion and retains the proof status of its physical recovery construction.

2. The [source extensive global heat, equation (2)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/extensive-global-heat.md#physical-theorem) supplies, at a fixed beta_0>0,
\[
\log Z_{N,m}(\beta_0)
\le C_{\beta_0}N^2+9(N-1)\log(1/m),\qquad0<m\le1.
\tag{3}
\]
Its long heat-covering proof is not recertified here. Equation (3) is used only for the warm ordered heat bound. Its infrared term disappears when N tends to infinity with m fixed first. Thus
\[
\limsup_{m\downarrow0}\limsup_{N\to\infty}p_{N,m}(\beta_0)
\le C_{\beta_0}<\infty.
\tag{4}
\]
The sixth-batch elementary oscillator bound is sufficient at a fixed mass, but cannot replace (3) in (4) without additional information because its constant diverges as mass is removed.

3. The tenth-batch [charged effective counting, equations (17)-(18)](charged-effective-counting.md#state-counting-comparison-without-continuity-assumptions) gives the buffered physical/effective count comparison at M=qn and each fixed positive mass. Its full-space transfer adopts the sixth-batch high-number spectral approximation, with its original fixed-mass scope. These estimates are restated below rather than silently upgrading a finite-window result to m=0.

No dilute-block lower bound is used in this batch. A positive counting coefficient will itself give the positive canonical lower bound needed for the coefficient implication. All claims below using (2)-(3) remain deductions from those inherited research-record inequalities, not independent audits of their upstream proofs.

## A fixed multiplier does not lose pressure envelopes

For each fixed m,beta define
\[
\underline p_m(\beta)=\liminf_{N\to\infty}p_{N,m}(\beta),\qquad
\overline p_m(\beta)=\limsup_{N\to\infty}p_{N,m}(\beta),
\]
\[
\underline p_m^{(q)}(\beta)=\liminf_{n\to\infty}p_{qn,m}(\beta),\qquad
\overline p_m^{(q)}(\beta)=\limsup_{n\to\infty}p_{qn,m}(\beta).
\tag{5}
\]
For every fixed integer q>=2,
\[
\boxed{\underline p_m=\underline p_m^{(q)},\qquad
\overline p_m=\overline p_m^{(q)}.}
\tag{6}
\]
This statement is unconditional on pressure convergence, conditional only on the already established source modulus (2).

Indeed, for a large N not itself divisible by q let
\[
N_-=q\lfloor N/q\rfloor,\qquad N_+=q\lceil N/q\rceil.
\]
Each difference N-N_- and N_+-N is in {1,...,q-1}. Apply (2) first from N_- to N and then from N to N_+. It gives
\[
\boxed{p_{N_-,m}(\beta)-\epsilon_N
\le p_{N,m}(\beta)
\le p_{N_+,m}(\beta)+\epsilon_N,}
\tag{7}
\]
\[
\epsilon_N\le C_{m,I,q}N^{-1/7}
+C_q\frac{\log N}{N^2}\longrightarrow0,
\qquad\beta\in I.
\]
For divisible N use N_-=N_+=N and zero error. Taking lower or upper limits in (7) and using inclusion of the subsequence proves (6).

Only one-sided recovery was needed: the *next* multiple bounds a possibly upward jump at the intervening rank, while the previous multiple bounds a downward one. This is not a claim that adjacent pressures differ in absolute value by a small amount. The same argument works for any increasing rank sequence whose consecutive ratio tends to one, using (2) when the intervening gap is eventually less than one ninth of the smaller rank.

In particular, convergence of physical pressure on any one fixed-q sequence, at fixed m,beta, would imply convergence on the full rank sequence. No such convergence has been established here. Matching subsequence and full-sequence upper/lower envelopes still permits the two envelopes to differ.

Taking the mass envelopes **after** (6) gives
\[
\boxed{p_-^{\rm all}(\beta)=p_-^{(q)}(\beta),\qquad
p_+^{\rm all}(\beta)=p_+^{(q)}(\beta),}
\tag{8}
\]
with the notation of the companion theorem. The m-dependence of C_(m,I,q) causes no loss because the rank limit was taken first. Neither (7) nor (8) asserts equality of energy envelopes at an individual fixed beta.

## Regulator monotonicity and an optional residual entropy

The scalar mass form is positive. Hence the ordered physical eigenvalues are nondecreasing in m, their cumulative counts and partition functions are nonincreasing in m, and so are each of their rank upper/lower envelopes. Thus the outer mass limits of the physical pressure and padded count envelopes actually exist as monotone limits. Equations (3)-(4), together with N(x)<=exp(beta_0 N^2 x)Z(beta_0), make their upper values finite. For pressure a uniform finite lower value at m<=1 also follows from the invariant Gaussian trial. No analogous monotonicity of the Gibbs energy in m is asserted.

It is useful not to assume vanishing residual entropy unnecessarily. Let s_0>=0 be a finite constant. The companion theorem remains valid with
\[
s_\pm(x)=s_0+D x^\alpha+o(x^\alpha)
\quad\Longleftrightarrow\quad
p_\pm(\beta)=s_0+A\beta^{-\nu}+o(\beta^{-\nu}).
\tag{9}
\]
Here alpha,nu,D,A,C have the meanings there. To verify this extension, subtract s_0 from both count and pressure expressions in the finite-mesh bounds. In the Gibbs ratio bounds and the finite-rank pressure secants, s_0 cancels. In the reverse count upper bound the maximum with zero is inactive at the optimizing large beta, since s_0>=0 and the power correction is strictly positive. The annular lower bound picks up exactly one s_0 from the pressure. These are all steps in the proof, so the energy coefficient and concentration rate are unchanged.

This subtraction is a comparison of entropy rates, **not** a change of Hamiltonian, a vacuum-energy subtraction or a change of trace. An energy power law alone does not determine s_0. Therefore the bridge must not be described as an equivalence between the full original energy proposition and a zero-residual-entropy counting law.

## From a charged effective count to all ranks

Fix one multiplier q>=2. Let kappa=kappa_q be the local gap used in the [Gauss-compatible Schur construction](gauss-penalized-schur-reduction.md). For every fixed 0<m<=1 choose the sufficiently large fixed Fock coefficient K(m) from its full-spectrum comparison, with a fixed buffered density window below kappa. Define its positive ordinary effective operator
\[
h_{\rm eff}=Z^{-1/2}(C-BA^{-1}B^*)Z^{-1/2},\qquad
Z=I+BA^{-2}B^*.
\tag{10}
\]
Here C denotes the lower block, not the energy-law coefficient, and Z is a metric, not a partition function. The true target Gauss projector remains inside A,B,C. All counts below are ordinary spectral multiplicities of this specified operator.

Let N_eff,(qn,m)(x) count its eigenvalue densities at most x, and let s_eff be log(1+N_eff)/(qn)^2. Its upper and lower envelopes take n to infinity, then m down to zero. The cutoff K(m) is chosen before either limit and is independent of x in the fixed buffered window.

For any fixed zeta in (0,1), sufficiently small fixed x>0 and sufficiently large n at each fixed m, the inherited buffered comparison is
\[
\mathcal N_{qn,m}^{\rm full}((1-\zeta)f_\kappa(x))
\le\mathcal N_{qn,m}^{\rm eff}(x)
\le\mathcal N_{qn,m}^{\rm full}(x),
\tag{11}
\]
\[
\mathcal N_{qn,m}^{\rm full}(x)
\le\mathcal N_{qn,m}^{\rm eff}(g_\kappa((1+\zeta)x)),
\qquad
f_\kappa(x)=\frac{\kappa x}{\kappa+x},\quad
g_\kappa(x)=\frac{\kappa x}{\kappa-x}.
\tag{12}
\]
The thresholds must remain in the buffered interval. The small full-space Fock error has been absorbed using fixed zeta, not deleted at a discontinuous count threshold. Since f_kappa(x)/x and g_kappa(x)/x tend to one as x decreases to zero, (11)-(12) give equivalence of common counting asymptotics on the q-multiple sequence, including the same residual constant s_0. The proof takes n first, m second, x third, and zeta last.

Combining (11)-(12), the companion theorem and (8) now proves the following **conditional equivalence**, for any 0<alpha<1, D>0 and finite s_0>=0:
\[
\boxed{\begin{aligned}
&s_{{\rm eff},\pm}^{(q)}(x)=s_0+D x^\alpha+o(x^\alpha)\\
&\qquad\Longleftrightarrow\quad
s_{{\rm full},\pm}^{\rm all}(x)=s_0+D x^\alpha+o(x^\alpha)\\
&\qquad\Longleftrightarrow\quad
p_\pm^{\rm all}(\beta)=s_0+A\beta^{-\nu}+o(\beta^{-\nu}),
\end{aligned}}
\tag{13}
\]
\[
\nu=\frac\alpha{1-\alpha},\qquad
C_{\rm law}=(\alpha D)^{1/(1-\alpha)},\qquad
A=\frac{1-\alpha}{\alpha}C_{\rm law}.
\]
Both signs in each line mean that the same asymptotic coefficient holds for the upper and lower envelopes. The implication to the actual all-rank energy is
\[
\boxed{u_\pm^{\rm all}(\beta)
=C_{\rm law}\beta^{-1/(1-\alpha)}
+o(\beta^{-1/(1-\alpha)}).}
\tag{14}
\]
This closes the previously unimplemented all-integer-rank and ensemble bridges for a **common leading counting asymptotic**. It does not identify count envelopes at every fixed x, or energy envelopes at every fixed beta, and does not establish the hypothesis in the first line of (13).

For clarity, the forward chain is effective count -> full count on q multiples -> pressure on q multiples -> all-rank pressure -> all-rank energy. The reverse counting implication uses all-rank pressure -> pressure on q multiples -> the companion's tilted-annulus counting lower bound -> (11)-(12). No full spectral cross-rank map is substituted into this chain.

## Exact target coefficient and Gibbs energy scale

For the specified proposition set
\[
\alpha=\frac9{14},\qquad\nu=\frac95,\qquad
C_{\rm target}=\frac9{14}\,4^{13/5}15^{2/5}(\pi/7)^{14/5},
\]
\[
D_{\rm target}=\frac{14}{9}C_{\rm target}^{5/14},\qquad
A_{\rm target}=\frac59 C_{\rm target}.
\tag{15}
\]
If, for one fixed multiplier and some finite s_0, the first line of (13) is proved with alpha=9/14 and D=D_target, then
\[
p_\pm^{\rm all}(\beta)
=s_0+\frac59C_{\rm target}\beta^{-9/5}+o(\beta^{-9/5}),
\]
\[
\boxed{u_\pm^{\rm all}(\beta)
=C_{\rm target}\beta^{-14/5}+o(\beta^{-14/5}).}
\tag{16}
\]
The actual Gibbs energy is then concentrated in a relative eta-window around C_target beta^(-14/5) at the conditional large-deviation speed N^2 beta^(-9/5): for each fixed eta in (0,1), sufficiently large fixed beta, sufficiently small fixed positive mass, and sufficiently large N,
\[
\Pr_\rho\left\{\left|\frac{H_{N,m}/N^2}
{C_{\rm target}\beta^{-14/5}}-1\right|>\eta\right\}
\le2\exp[-c_\eta N^2\beta^{-9/5}],
\tag{17}
\]
with c_eta=(A_target/2) min{J_(9/5)(1-eta),J_(9/5)(1+eta)} as defined in the companion. This is a conditional statement about the original full Gibbs spectral distribution, not a simulation, a hypothesis of eigenstate thermalization, or a new estimate along arbitrary diagonal limits.

One fixed multiplier, for example q=2, suffices for this coefficient bridge because the existing small additive-rank recovery fills the pressure envelopes. This does not remove the need for the two-multiplier or another uniqueness mechanism in the different task of proving fixed-parameter planar convergence from suitable amplification inequalities.

## Remaining task and evidence boundary

The genuinely unknown count estimate is still
\[
s_{{\rm eff},-}^{(q)}(x),\ s_{{\rm eff},+}^{(q)}(x)
=s_0+D_{\rm target}x^{9/14}+o(x^{9/14}).
\tag{18}
\]
No bound of this matching strength was obtained in this batch. The inverse moments still contain the full target interaction and the target Gauss projection. Likewise, the eleventh-batch cross-rank Gram/energy certificate has no constructed BFSS map yet.

The continuation should now distinguish coefficient work from existence work. Further improving a same-rank truncation rate is not needed merely to preserve the leading coefficient: the already proved x+O(x^2) spectral distortion suffices. Effort should instead address the leading count of the metric-corrected self-energy operator, or an actual cross-rank comparison selecting a unique fixed-parameter thermal limit. These are alternative substantive targets, not conclusions of a formal saddle calculation.

The original requirement that each sufficiently small fixed positive m and every sufficiently low fixed temperature have a full-sequence energy limit, followed by a mass-removal energy limit, remains unproved. Even (16), if established, would allow a smaller-order width between upper and lower envelopes at each finite beta. It must not be reported as the full original proposition.

This batch is analytic only. No example, numerical calibration, parameter scan, old-script rerun, independent subagent review, or formal verification was performed. Equation (6) is an application of the inherited one-sided rank modulus, not a newly constructed physical rank map. The companion gives self-contained spectral sum, finite-mesh, tilting and secant proofs. The source heat bound, source recovery geometry and earlier effective spectral comparison retain their stated research-record evidence status. Only this attempt's directory is changed.
