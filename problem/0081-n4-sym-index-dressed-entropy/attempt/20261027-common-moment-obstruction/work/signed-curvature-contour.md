# Signed curvature and an enlarged physical phase box

Date: 2026-10-28. Seventh continuation. The complete original SU index is retained. This note replaces a modulus bound on the entire second variation by its signed, distance-two moment quadratic form, and bounds only the remaining exponential tail in absolute value.

## Result

Keep the original fixed moduli and balancing relation
\[
p=e^{-1/17+i\alpha},\quad x_j=e^{-1+i\beta_j},\quad q=x_1x_2x_3/p.
\]
The four physical angles vary independently in the closed box
\[
\Omega_{100}:\quad |\alpha-0.3209109977740863|\le10^{-4},\qquad
|\beta_j+1.6732632256093569|\le10^{-4}\quad(j=1,2,3).
\]
The displayed decimals are exact. Every coordinate half-width is 100 times the previous one; the box volume is therefore $10^8$ times as large. The new bound is
\[
\boxed{|\mathcal I_N(\omega)|\le
\exp\left\{\frac{409}{200}N^2+22N\right\},\qquad
N\ge2,\quad \omega\in\Omega_{100}.}
\tag{1}
\]
The leading pressure cap is $2.045$, versus the earlier $2.053$ on the smaller box. The linear-rank allowance increases from 15 to 22. On the old box both bounds remain available; (1) is numerically the smaller finite-rank bound when $N>875$. No monotonic improvement at every finite rank is asserted.

This is still a local, fixed-modulus canonical estimate. It neither supplies a signed-index lower bound nor improves the original coefficient-window benchmark. The gravitational comparison and universal entropy identity remain unresolved.

## Exact graph and normalization

Use the same type of collective graph as in [the sixth continuation](projected-contour.md), but with the larger displacement
\[
h_\rho(\theta)=\operatorname{Im}(e^{i\theta}\overline{z_1}),\qquad
\zeta_j=\theta_j+i\eta h_{\rho_N}(\theta_j),\qquad
\eta=17/1000,
\]
where $\rho_N=N^{-1}\sum_j\delta_{\theta_j}$ and $z_m=\int e^{im\theta}d\rho$.
The direction has zero empirical mean, preserves the determinant, and is defined even at $z_1=0$. Its real Jacobian matrix is symmetric with row absolute sum at most two. Thus
\[
|\det(I+i\eta Dh)|\le e^{2N\eta^2}.
\]
The homotopy stays inside the complete-source Fourier tube because $2\eta<1/17$. No vector zero is treated as a pole. The original identity
\[
\mathcal I_N=\mathcal C^{-1}\mathbb E_{U(N)}e^{S_N},\qquad
S_N=\sum_{m\ge1}\frac{f_m}{m}P_mP_{-m},\quad
\mathcal C=\exp\sum_{m\ge1}f_m/m
\]
continues to hold after deformation, with holomorphic Laurent traces. The new source computation proves $\log|\mathcal C|^{-1}<-4.22667018<0$ on the enlarged box. The SU factor has not been removed.

## Signed second variation

Write $f_m=A_m+i b_m$. Set
\[
E(\rho)=\sum_{m\ge1}\frac{A_m-1}{m}|z_m|^2,\qquad
D_1=\sum_{m\ge1}b_m(z_mz_{1-m}-\overline{z_m}z_{1+m}),\quad
T=\operatorname{Re}(\overline{z_1}D_1).
\]
As before, infinite logarithmic energy means $E=-\infty$. Define
\[
v_m=\int h_\rho e^{im\theta}d\rho
=\frac{\overline{z_1}z_{m+1}-z_1z_{m-1}}{2i},
\]
\[
w_m=\int h_\rho^2e^{im\theta}d\rho
=\frac{|z_1|^2z_m}{2}
-\frac{\overline{z_1}^{\,2}z_{m+2}+z_1^2z_{m-2}}4,
\]
\[
\boxed{K(\rho)=\sum_{m\ge1}mA_m
\left[\operatorname{Re}(w_m\overline{z_m})-|v_m|^2\right].}
\tag{2}
\]
For the empirical measure, the first two coefficients of $N^{-2}\operatorname{Re}[S_N(\zeta)-S_N(\theta)]$ are $+\eta T+\eta^2K$. To check the normalization, with $d=h(\theta)-h(\phi)$,
\[
K=\frac12\sum_m mA_m\iint d^2\cos(m(\theta-\phi))d\rho(\theta)d\rho(\phi).
\]
The odd sine part cancels under pair exchange. This establishes (2) without assuming an even measure or a real equilibrium.

Rotate for calculation only so $z_1=r\ge0$, and put $a_m=mA_m$. Equation (2) has the useful signed form $K=r^2J/4$, where
\[
\begin{aligned}
J={}&-a_1+(a_1-a_2)r^2+(2a_1-a_2)\operatorname{Re}z_2
 +(2a_2-a_1-a_3)r\operatorname{Re}z_3\\
&+\sum_{n\ge2}D_n|z_n|^2
 +\sum_{n\ge2}C_n\operatorname{Re}(\overline{z_n}z_{n+2}),\\
D_n={}&2a_n-a_{n-1}-a_{n+1},\qquad
C_n=2a_{n+1}-a_n-a_{n+2}.
\end{aligned}
\tag{3}
\]
Here $D_n$ denotes a Hessian diagonal coefficient, not the earlier imaginary-force residual $D_1$. All series converge absolutely. In particular the negative diagonal contributions in (3) are retained.

## Resummed higher-order remainder

Define
\[
\mathfrak R_\eta=\frac14\sum_{m\ge1}\frac{|f_m|}{m}
\left(e^{2m\eta}-1-2m\eta-2m^2\eta^2\right),
\quad F_3(\rho)=r^3-r\operatorname{Re}(\overline{z_1}^{\,2}z_2).
\]
After rotation, $F_3=r^3(1-\operatorname{Re}z_2)\ge0$; at $r=0$ its invariant definition gives zero. The exact exponential series and $|d|\le2r$ imply, for every $k\ge3$,
\[
\iint |d|^k d\rho d\rho\le(2r)^{k-2}\iint d^2d\rho d\rho
=2^{k-2}r^k(1-\operatorname{Re}z_2).
\]
Since $r^k\le r^3$, the complete source remainder obeys
\[
\boxed{N^{-2}\operatorname{Re}[S_N(\zeta)-S_N(\theta)]
\le\eta T+\eta^2K+\mathfrak R_\eta F_3.}
\tag{4}
\]
The infinite sum is not replaced by a third derivative at the edge of the tube. This distinction is quantitatively important.

The verifier proves, uniformly on $\Omega_{100}$,
\[
\mathfrak R_\eta<\mathfrak r:=2978293/10^8=0.02978293,
\qquad e^{2\eta}<e_*:=103458461/10^8.
\tag{5}
\]
It encloses modes 1 through 1024. With $P=e^{-1/17}$, the complete balanced numerator gives $|f_m|\le15P^m$ for $m\ge2$, by checking
\[
\frac{1+3P^{32}+3P^{66}+P^{98}+2P^{100}}
{(1-P^2)(1-P^{100})}<15.
\]
For $q_\eta=Pe^{2\eta}<1$, all omitted terms in (5) are bounded by
\[
\frac{15q_\eta^{1025}}{4\cdot1025(1-q_\eta)}<1.3292\times10^{-12}.
\]
The original interval module is unchanged. Beyond its short head, centered Adams powers are recomputed by binary powering, avoiding interval-width growth from a long recurrence. The balanced numerator is evaluated directly, avoiding subtraction of almost equal numbers. Very small source norms use rational endpoint squares and fine rational square roots, rather than a fixed absolute $10^{-12}$ square-root rounding floor. These are arithmetic safeguards, not changes to the physical source.

## Two signed banded quadratic forms

Recompute the positive lower weights
\[
d_n=10^{-12}\left\lfloor10^{12}(1-\overline A_n)/n\right\rfloor>0
\quad(2\le n\le256),\qquad d_n=\gamma/n\ (n\ge257),\quad
\gamma=99999/100000,
\]
and $\bar g=10^{-8}\lceil10^8(\overline A_1-1)\rceil$. Here $\overline A_n$ is the new enlarged-box interval endpoint; the small-box weights are not reused unchanged.

Thirteen degree-48 candidate dual polynomials are re-certified on the entire eigenangle circle, including the second-derivative interpolation allowance. Their coefficients are stored as rational integer data. Each gives, as in [the full dual proof](fiber-dual-force.md),
\[
E\le U(r)-Q,\quad U(r)=\bar g r^2-a-br+c,\quad
Q=\sum_{n\ge2}d_n|z_n-u_n|^2,
\quad u_n=s_n/d_n\ (2\le n\le48),\quad u_{n>48}=0.
\tag{6}
\]
The infinite positive tail remains in $Q$, and the finite reference $u$ need not be a probability measure.

Let $c_n=b_{n+1}-b_n$ and $\delta_n=z_n-u_n$. Direct interval row checks and the full geometric tail prove
\[
\left|\sum_{n\ge2}c_n\overline{\delta_n}\delta_{n+1}\right|\le3Q,
\]
\[
\boxed{\sum_{n\ge2}D_n|\delta_n|^2
 +\sum_{n\ge2}C_n\operatorname{Re}(\overline{\delta_n}\delta_{n+2})\le36Q.}
\tag{7}
\]
For the second inequality the tested row is
\[
\frac{D_n+|C_n|/2+\boldsymbol1_{n\ge4}|C_{n-2}|/2}{d_n}<36.
\]
Its finite-head maximum is below $34.090237096$. For $n\ge257$ its absolute majorant is
\[
\frac{15n(n+2)P^{n-2}(1+P)^4}{2\gamma}.
\]
This decreases from a value below $2.176000775$; its successive ratio is bounded by the checked ratio at 257. The force row's finite maximum is below $2.724110406$ and its infinite-tail bound below $0.002098571$. Thus no source or Hessian tail is deleted.

## Continuous one-variable certificate

The Haar chord estimate from the preceding graph proof gives the full majorant
\[
\Phi=E+\eta T+\eta^2K+\mathfrak r F_3+\eta^2 e_*G,
\qquad G=(r^2+r^4)/4.
\tag{8}
\]
Write, after expansion about $u$,
\[
\operatorname{Re}D_1=D_0(r)+\sum_{n=2}^{49}\ell_n(r)\operatorname{Re}\delta_n
+\operatorname{Re}\sum_{n\ge2}c_n\overline{\delta_n}\delta_{n+1},
\]
\[
D_0=(b_1+c_1u_2)r+\sum_{n=2}^{47}c_nu_nu_{n+1},\quad
\ell_2=c_1r+c_2u_3,\quad \ell_n=c_{n-1}u_{n-1}+c_nu_{n+1}\ (n\ge3).
\]
Let $J_0(r)$ be (3) with all $z_{n\ge2}$ replaced by $u_n$. Its linear coefficients are
\[
j_n=2D_nu_n+C_nu_{n+2}+\boldsymbol1_{n\ge4}C_{n-2}u_{n-2}
+\boldsymbol1_{n=2}(2a_1-a_2)
+\boldsymbol1_{n=3}(2a_2-a_1-a_3)r.
\]
They vanish beyond 50. Combining (6)--(8) gives
\[
\Phi\le B(r)-\alpha(r)Q+\sum_{n=2}^{50}t_n(r)\operatorname{Re}\delta_n,
\]
\[
\begin{aligned}
B={}&U+\eta rD_0+\eta^2r^2J_0/4+\mathfrak r r^3(1-u_2)+\eta^2e_*(r^2+r^4)/4,\\
\alpha={}&1-3\eta r-9\eta^2r^2>0,\\
t_n={}&\eta r\ell_n+\eta^2r^2j_n/4-\boldsymbol1_{n=2}\mathfrak r r^3.
\end{aligned}
\]
A second exact square completion proves
\[
\Phi\le B(r)+\frac{\sum_{n=2}^{50}t_n(r)^2/d_n}{4\alpha(r)}.
\tag{9}
\]
For target $409/200$, clear the positive denominator in (9). The resulting polynomial has degree six. The verifier covers every $r\in[0,1]$ by 1000 rational panels and, on each panel, checks all seven Bernstein coefficients of one valid dual's polynomial. All 7000 lower endpoints are positive; their minimum is larger than the safe rational bound
\[
6669381/62500000000>0.
\]
Midpoint-based candidate selection is merely a search step. Positivity of the Bernstein coefficients proves the full continuous panel statement, with all four physical angles still independent. Consequently $\sup_\rho\Phi<409/200$.

## Finite-rank transfer

Do not apply $E$ directly to an atomic empirical measure. Instead use $s=1-1/N$ and Poisson smoothing $\nu_m=s^{m/2}z_m$. The Haar/Weyl term costs at most $3N/2$, as proved in the preceding note. The real source replacement costs $ND_+$ with the complete new bound $D_+<9.611119211$.

The new signed curvature has the explicit smoothing estimate
\[
|K(\rho_N)-K(\nu)|\le C_K/N,
\quad C_K=2\sum_m m^2|A_m|+2\sum_m m|A_m|+|A_1|/4
<13116.81468.
\tag{10}
\]
Indeed expand (2) into quartic moment monomials. For $m\ge2$, the sum of their absolute coefficients times their Poisson powers is $2m+2$; the $m=1$ term adds $1/4$. Every power is an integer, so $1-s^k\le k/N$ proves (10).

The other smoothing costs are
\[
|T(\rho_N)-T(\nu)|<387.320722/N,\quad
|F_3(\rho_N)-F_3(\nu)|\le4/N,\quad
|G(\rho_N)-G(\nu)|\le3/(4N).
\]
For $F_3$ use its factors $s^{3/2}$ and $s^{5/2}$ and $1-s^a\le a/N$ for $a\ge1$. The full source tails are included in both constants in (10) and the $T$ bound.

After adding the Jacobian cost, the entire linear-rank allowance is bounded by
\[
\frac32+D_++\eta C_T+\eta^2C_K+4\mathfrak r
+\eta^2(3e_*/4+2)
\le\frac{8642506273093687}{400000000000000}<22.
\]
Together with $|\mathcal C|^{-1}<1$ and (9), this proves (1) for every integer $N\ge2$.

## Verification and scope

[The standard-library verifier](../script/signed_curvature_certificate.py) and its [executed output](../output/signed-curvature-certificate.json) are preserved. It recomputes the enlarged source box, both infinite banded-form bounds, the exponential remainder, continuous dual positivity, every first-moment panel, the SU factor and the finite-rank smoothing constant. It checks the unchanged interval module's Git blob. The [candidate data](../script/curvature-dual-data.json) are feasible-test inputs, not presumed optimizer outputs.

A separate [Gaussian-rational identity check](../script/signed_curvature_identity_check.py) verifies 60 finite fixtures, including 30 with real first moment and no required reflection symmetry. It checks determinant preservation, first-variation sign, the second-variation factor, the distance-two identity and the smoothing estimate. Its [output](../output/signed-curvature-identity-check.json) reports PASS. This finite regression is not a substitute for the analytic proof above. No external independent review is claimed.

The source repository remains read-only at the pinned commit. The original universal coefficient-window entropy identity is neither proved nor refuted. The larger box is still far from a full physical phase-torus cover, and its $2.045$ canonical cap is above the inherited gravitational comparison near $0.306827$.
