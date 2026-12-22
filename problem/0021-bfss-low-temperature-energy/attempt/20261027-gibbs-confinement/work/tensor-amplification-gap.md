# A positive energy floor for independent tensor amplification

## Result

The source tensor-color construction multiplies entropy by the correct squared rank factor, but its energy error on the **actual low-energy Gibbs state** previously had no established sign. The thermal dilation identity and inversion passivity now resolve that sign: every member of this independent-copy construction has a target energy density at least `1/2`, regardless of the source Gibbs temperature, positive scalar mass, source rank, rank multiplier, or orthonormal auxiliary tensor basis.

The constant is conservative. The result is a restriction on this explicit trial-state construction, **not** a lower bound on the actual target Gibbs energy. The constructed state is ambient, not necessarily a target singlet. Conditioning on the target singlet sector or introducing correlations between copies can change its energy and entropy substantially and is not ruled out.

For a low-energy source this gives a nonvanishing free-entropy deficit. The conclusion remains valid, up to a stretched-exponentially small error, for the single finite-Fock Gibbs approximation from the preceding batch. Thus that approximation does not rescue independent tensor amplification as a proof of the missing multiplier-rank inequality.

## Exact product construction

Let `n>=2` be the source rank and `q>=2` an integer multiplier; the target rank is `qn`. Set `d=n^2-1`. Let `sigma` be an even physical source density matrix invariant under `Spin(9)`, with finite entropy, kinetic energy, and fourth coordinate moment. Gauge invariance and spatial invariance imply
\[
\langle x_I^a\rangle_\sigma=0,\qquad
\langle x_I^a x_J^b\rangle_\sigma=c\delta_{IJ}\delta_{ab},\qquad
s=nc>0.
\tag{1}
\]
Both the full Gibbs state and the total-boson-number compressed Gibbs state have these symmetries. The fermionic space is unchanged and the trace is the ordinary full singlet trace. At each fixed finite rank and positive mass, the earlier [eigenfunction exponential moment](gibbs-radius-tail.md), summed using an elementary finite heat ratio, makes the required fourth coordinate moment finite; this domain assertion does not require an extensive heat bound.

Choose an orthonormal Hermitian basis `s_mu` of `u(q)`, with `s_0=I/sqrt(q)`. Take `q^2` independent copies of `sigma`, with the graded product for their fermions, and put
\[
X_I=q^{-1/2}\sum_{\mu=0}^{q^2-1}A_I^\mu\otimes s_\mu
+I_n\otimes B_I/\sqrt n.
\tag{2}
\]
The `9(q^2-1)` auxiliary coordinates in `B` are pure centered Gaussians with variance `c/q`, and their missing fermions are in the auxiliary exterior vacuum. The scaling in (2) is an actual unitary coordinate dilation. All target coordinates and fermions are present. Denote the resulting ambient density matrix by `Sigma_q(sigma)`.

For source expectations write `T_sigma,V_sigma,F_sigma,M_sigma`, `E_sigma=T_sigma+V_sigma+F_sigma+M_sigma`. Define
\[
A=\frac1q\sum_\mu\operatorname{Tr}s_\mu^4,
\qquad B=\frac1{\sqrt q}\sum_\mu\operatorname{Tr}s_\mu^3,
\]
\[
\mathcal G=36s^2[(q^2-A)n^2+(A-1)],
\qquad
\mathcal A=9(q^2-1)\left(\frac1{8s}+\frac{m^2s}2\right)\ge0.
\tag{3}
\]
The exact construction in the pinned source [tensor color amplification](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/tensor-color-amplification.md), equations (4)--(9), gives
\[
\boxed{\begin{aligned}
S(\Sigma_q(\sigma))&=q^2S(\sigma),\\
E_{\rm amp}:=\operatorname{Tr}\Sigma_q(\sigma)H_{qn,m}^{\rm amb}
&=q^2(T_\sigma+M_\sigma)+A V_\sigma+B F_\sigma
+\mathcal G+\mathcal A.
\end{aligned}}
\tag{4}
\]
The ambient Hamiltonian is the same original differential expression, not a modified interaction or energy subtraction.

For transparency, the Gaussian quartic expectation at rank `r` and scalar covariance `z` is `36r^2(r^2-1)z^2`. Independence between copies implies that a non-Gaussian fourth cumulant only contributes when all four fields belong to the same copy; its tensor color contraction is `Tr(s_mu^4)` and its net dilation coefficient is `1/q`. Thus the Gaussian difference in (4) is exactly `mathcal G`. For the Yukawa term only same-copy three-point expectations survive by even fermion parity and the centered bosonic mean; their tensor contraction is `Tr(s_mu^3)/sqrt(q)`. This explains why connected quartic and Yukawa expectations have the two different factors in (4). No factorization within a source copy is assumed.

## A coupled bound on the tensor coefficients

The eigenvalues of a normalized Hermitian basis matrix give
\[
1/q\le\operatorname{Tr}s_\mu^4\le1.
\]
Cauchy--Schwarz applied first to `Tr(s_mu^2 s_mu)` and then to the sum over the `q^2` basis elements gives
\[
\left|\sum_\mu\operatorname{Tr}s_\mu^3\right|^2
\le q^2\sum_\mu\operatorname{Tr}s_\mu^4.
\]
Consequently
\[
\boxed{1\le A\le q,\qquad |B|\le q\sqrt A.}
\tag{5}
\]
The coupled inequality is useful: separately bounding `A` and `B` would lose the positivity below. Set
\[
t=A/q^2,\qquad u=B/q^2,\qquad y=\sqrt t.
\]
Then
\[
0<t\le1/q\le1/2,\qquad |u|\le y\le1/\sqrt2<3/4.
\tag{6}
\]

## Uncertainty and the dilation defect

For each bosonic coordinate, the mixed-state canonical uncertainty relation gives `Var(x) Var(p)>=1/4`. Since its coordinate variance is `c`, summing over the `9d` coordinates yields
\[
\boxed{T_\sigma\ge\frac{9d}{8nc}=\frac{9d}{8s}.}
\tag{7}
\]
This is applied on the ambient coordinate representation of the physical state; individual coordinate operators need not preserve the singlet space. The invariance of the state makes their first moments zero. A nonzero momentum mean would only increase the bound.

Let
\[
\mathcal V_\sigma=2T_\sigma-4V_\sigma-F_\sigma-2M_\sigma.
\]
Combining this definition with the energy identity gives the exact scalar relations
\[
\boxed{V_\sigma=T_\sigma-\frac{E_\sigma+M_\sigma+\mathcal V_\sigma}{3},
\qquad
F_\sigma=\frac{4E_\sigma}{3}-2T_\sigma-\frac{2M_\sigma}{3}
+\frac{\mathcal V_\sigma}{3}.}
\tag{8}
\]
For a full Gibbs state the defect vanishes. For a finite-Fock Gibbs state it is small, not identically zero; see [relative-entropy virial control](relative-entropy-virial.md).

## Quantitative floor

First suppose `F_sigma<=0`. Since `u<=y`, (4) is bounded below by replacing `u F_sigma` with `y F_sigma`. Inserting (8) gives
\[
\begin{aligned}
\frac{E_{\rm amp}}{q^2}
\ge{}&(1-y)^2T_\sigma
+\frac{(1-y)(3+y)}3 M_\sigma
+\frac{y(4-y)}3 E_\sigma\\
&+\frac{y(1-y)}3\mathcal V_\sigma
+\frac{\mathcal G+\mathcal A}{q^2}.
\end{aligned}
\tag{9}
\]
All displayed coefficients of `T_sigma,M_sigma,E_sigma` are nonnegative. `E_sigma>=0` follows from the original physical Hamiltonian. From (5)--(7),
\[
\frac{\mathcal G}{q^2n^2}\ge18s^2,\qquad
\frac{(1-y)^2T_\sigma}{n^2}\ge\frac{27}{512s},\qquad
0\le\frac{y(1-y)}3\le\frac1{12}.
\tag{10}
\]
Here `d/n^2>=3/4`, and `(1-1/sqrt(2))^2>1/16` was used. The positive auxiliary contribution and the nonnegative `(A-1)` part were retained until this lower-bound step.

An elementary AM--GM estimate gives, for every `s>0`,
\[
18s^2+\frac{27}{512s}
\ge3\left(\frac{6561}{524288}\right)^{1/3}
>\frac12.
\tag{11}
\]
Thus the first finite-rank theorem is
\[
\boxed{F_\sigma\le0\quad\Longrightarrow\quad
\frac{E_{\rm amp}}{(qn)^2}
\ge\frac12-\frac{|\mathcal V_\sigma|}{12n^2}.}
\tag{12}
\]
All constants are uniform in `n,q,m`, conditional only on the stated source moments and signs; no asymptotic limit has entered.

More generally let `mathfrak d=D(sigma||rho_(n,beta,m))<infinity`. Inversion passivity in the companion note gives `F_sigma<=mathfrak d/(2 beta)`. Replacing `u` by `y` can then cost at most `y mathfrak d/beta <=3 mathfrak d/(4 beta)`. Therefore
\[
\boxed{
\frac{E_{\rm amp}}{(qn)^2}
\ge\frac12-\frac{\zeta_\sigma}{12}
-\frac{3\delta_\sigma}{4\beta},
\qquad
\zeta_\sigma=|\mathcal V_\sigma|/n^2,
\quad\delta_\sigma=\mathfrak d/n^2.}
\tag{13}
\]
Using the companion relative-entropy estimate, whenever its smallness condition holds,
\[
\frac{E_{\rm amp}}{(qn)^2}
\ge\frac12-\frac43
\sqrt{(e_\sigma+32/m^2)\delta_\sigma/\beta}
-\frac{3\delta_\sigma}{4\beta}.
\tag{14}
\]
No conjecture about higher-point planar correlations was needed to obtain the sign. The lower floor comes from the preserved kinetic uncertainty and the unavoidable cross-copy Gaussian quartic contribution, after the weakened Yukawa contribution is eliminated with the dilation identity.

## Full and finite-window Gibbs application

For the actual source Gibbs state, the two exact facts are `mathcal V_rho=0` and `F_rho<=0`. Hence
\[
\boxed{\frac{\operatorname{Tr}\Sigma_q(\rho_{n,\beta,m})H_{qn,m}^{\rm amb}}{(qn)^2}
\ge\frac12,
\qquad n,q\ge2,\quad\beta,m>0.}
\tag{15}
\]
This is an all-temperature trial-state floor, not an all-temperature lower bound for the target model.

For a sufficient fixed Fock cutoff and its exact compressed Gibbs state `rho_C`, inversion still gives `F_(rho_C)<=0` exactly. The sixth-batch pressure approximation and the new entropy-stable virial bound give
\[
\boxed{\frac{E_{\rm amp}(\rho_C)}{(qn)^2}
\ge\frac12-C_{m,I}e^{-c_{m,I}n^{3/2}}.}
\tag{16}
\]
For `0<m<=1`, this holds uniformly on a fixed compact positive inverse-temperature interval, for all sufficiently large source ranks and all multipliers `q>=2`. The exponent may be decreased to absorb the square root of the preceding pressure error. Uniformity in `q` does not imply uniformity as `m downarrow 0`.

## Free-entropy deficit and averaging

Write `mathcal F_(r,beta)(tau)=S(tau)-beta <H_(r,m)^amb>_tau` when the state is ambient; this is just an evaluated variational functional, not a physical Gibbs trace. For the full source Gibbs state, (4) and (15) give
\[
\boxed{
\frac{\mathcal F_{qn,\beta}(\Sigma_q(\rho))}{(qn)^2}
\le p_{n,m}(\beta)-\beta\left(\frac12-e_{n,m}(\beta)\right),
\qquad e_{n,m}(\beta)=\langle H_{n,m}\rangle_\rho/n^2.}
\tag{17}
\]
In particular, if the actual source energy density is at most `1/4`, the independent amplifier loses at least `beta/4` in normalized free entropy. This is a nonvanishing loss even for the multipliers two and three, not a geometrically summable rank error.

For a general approximate Gibbs source, (13) gives
\[
\frac{\mathcal F_{qn,\beta}(\Sigma_q(\sigma))}{(qn)^2}
\le p_{n,m}(\beta)-\beta\left(\frac12-e_\sigma-\frac{\zeta_\sigma}{12}\right)
-\frac{\delta_\sigma}{4}.
\tag{18}
\]
For a finite-window Gibbs source with exact inversion sign, the last term can be strengthened from `-delta_sigma/4` to `-delta_sigma` by using (12).

This also controls a finite probabilistic mixture of basis choices. Let `bar Sigma=sum_(j=1)^J w_j Sigma_(q,j)(sigma)`, all with the same source. The entropy upper bound for a finite mixture is
\[
S(\overline\Sigma)\le\sum_jw_jS(\Sigma_j)+H(w)\le q^2S(\sigma)+\log J,
\]
while energy is affine. Therefore (17) or (18) applies with the additional term `log J/(qn)^2`. Averaging a subexponential number of independent amplifiers cannot repair a fixed free-entropy deficit. No claim is made for an unrestricted continuous mixture without a bound on its entropy gain, or for correlated source copies.

## Relation to the prescribed low-temperature regime

The conclusions (12)--(18) themselves do not use the source global heat covering or dilute-block construction. To ensure that the actual source energy is small throughout an ordered low-temperature, small-mass regime, one may additionally adopt precisely the two previously recorded inputs:
\[
\log Z_{n,m}(\gamma)\le C_1n^2+9(n-1)\log(1/m),
\qquad \gamma\ge1,\quad0<m\le1,
\tag{19}
\]
\[
\liminf_{m\downarrow0}\liminf_{n\to\infty}p_{n,m}(\beta)
\ge\frac{16}{531441}\beta^{-6}>0,\qquad\beta\ge2/9.
\tag{20}
\]
Their dependencies and research-record evidence status are retained from [low-temperature extreme weight](low-temperature-extreme-weight.md) and [source record](source.md); they are not independently recertified here.

Set `beta_d=max{2,72(C_1+1)}`. For each fixed `beta>=beta_d`, (20) supplies `m_0(beta)>0` such that, for each fixed `0<m<m_0(beta)`, eventually `p_(n,m)(beta)>=0`. Convex inverse-temperature secants and (19), applied at `beta/2`, give
\[
0\le e_{n,m}(\beta)
\le\frac2\beta[p_{n,m}(\beta/2)-p_{n,m}(\beta)]
\le\frac{2C_1}{\beta}
+\frac{18(n-1)}{\beta n^2}\log(1/m).
\tag{21}
\]
The first term is at most `1/36`; at the fixed mass the second is eventually at most `1/36`. Thus `e_(n,m)(beta)<=1/18` for all sufficiently large `n`, and (17) loses at least `4 beta/9`. The finite-window source has the same energy density up to a vanishing error and obeys (16); in particular it eventually loses at least `beta/4` as well.

This is an ordered fixed-parameter conclusion. There is no diagonal mass-path assertion, and no existence assumption for the planar pressure or energy. Invoking (19)--(20) only for this corollary does not change the elementary status of the all-temperature product floor (15).

## Boundary and next direction

The earlier source note displayed a potentially signed actual-Gibbs interaction error and examples with both signs for arbitrary physical source states. Those examples are consistent with the present result: arbitrary states need not be passive under inversion or stationary under dilation. The new conclusion fixes the low-energy Gibbs sign, uniformly over the tensor basis and multiplier, and proves its stability under the finite-Fock approximation.

The gap does not forbid the desired BFSS multiplier comparison. It identifies why this particular entropy-amplifying product trial cannot establish it without a substantial change: between-copy correlations, a quantitatively controlled singlet projection, or another interaction-preserving construction are still needed. Gauge averaging produces an invariant ambient density, not a density supported on singlets; it cannot be used to bypass that distinction. A singlet postselection is not covered by the mixture bound above.

No source file is modified. The new deduction is not externally peer reviewed or formally verified. [Lin--Zheng, arXiv:2410.14647v2](https://arxiv.org/html/2410.14647v2) was checked for the original BFSS convention; none of its large-rank bootstrap or factorization claims is used. The original full-sequence energy limit, regulator removal, and `t^(14/5)` coefficient remain unresolved here.
