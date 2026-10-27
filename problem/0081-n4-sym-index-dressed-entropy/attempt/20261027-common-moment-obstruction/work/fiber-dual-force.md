# Convex dual certificate for complete pressure and imaginary force

Date: 2026-10-28. Fifth continuation of the existing attempt. This note makes the preceding fixed-first-moment rigidity theorem computationally effective. Its main new ingredient is an all-mode square-completion bound from a finite nonnegative trigonometric polynomial. It certifies the entire high-energy force band without assuming that the unknown measure is a real equilibrium, even, or smooth.

## Physical result

Retain the four independent physical phase box
\[
\Omega_*:\quad |\alpha-0.3209109977740863|\le10^{-6},\qquad
|\beta_j+1.6732632256093569|\le10^{-6}\quad(j=1,2,3),
\]
with exact displayed-decimal center and
\[
p=e^{-1/17+i\alpha},\quad x_j=e^{-1+i\beta_j},\quad q=x_1x_2x_3/p.
\]
Write the **complete** balanced source as
\[
f_m=1-\frac{\prod_j(1-x_j^m)}{(1-p^m)(1-q^m)}=A_m+i b_m.
\]
For a probability measure on the eigenangle circle, let
\[
z_m=\int e^{im\theta}\,d\rho,\quad
E_\omega(\rho)=\sum_{m\ge1}\frac{A_m-1}{m}|z_m|^2,\quad
V(\omega)=\sup_\rho E_\omega(\rho),
\]
\[
v_\rho(\theta)=-2\sum_{m\ge1}b_m\operatorname{Im}(e^{im\theta}\overline{z_m}),
\qquad L_\omega(\rho)=\int v_\rho^2\,d\rho.
\]
Infinite logarithmic Haar energy means $E=-\infty$.

The new certificate proves, uniformly on $\Omega_*$,
\[
\boxed{2.06147<V(\omega)<2.06176,}
\tag{1}
\]
\[
\boxed{E_\omega(\rho)\ge2.06\quad\Longrightarrow\quad
0.923\le|z_1|\le0.938,\qquad L_\omega(\rho)>16.}
\tag{2}
\]
Inserting (2) in the inherited, actual finite-rank signed-contour theorem gives
\[
\boxed{|\mathcal I_N(\omega)|\le
\exp\{N^2[V(\omega)-8\cdot10^{-5}]+187N+185\},\quad N\ge2.}
\tag{3}
\]
Thus a uniform numerical upper exponent is $2.06168$. The scalar normalization, every source mode, and the complete contour remainder are included.

The lower bound in (1) is **only for the real total-variation pressure**, not for the signed index. Equations (1)--(3) concern this fixed-modulus phase box, not the entire physical phase torus or the original coefficient-window entropy. No gravitational crossing is claimed.

## A finite dual with an infinite-dimensional remainder

Let $d_m>0$ for $m\ge2$, with $d_m\asymp1/m$, and set
\[
H_d(\rho)=\sum_{m\ge2}d_m|z_m|^2.
\]
After a common rotation take $z_1=r\ge0$. Let $s_2,\ldots,s_M,a,b$ be real numbers satisfying
\[
Q(\theta):=2\sum_{m=2}^M s_m\cos(m\theta)-a-b\cos\theta\ge0
\quad(\theta\in\mathbb R).
\tag{4}
\]
Define $u_m=s_m/d_m$ for $2\le m\le M$ and $u_m=0$ for $m>M$. Exact completion of squares gives
\[
\boxed{H_d(\rho)\ge a+br-\sum_{m=2}^M\frac{s_m^2}{d_m}
 +\sum_{m\ge2}d_m|z_m-u_m|^2.}
\tag{5}
\]
Indeed the difference between the two sides is $\int Q\,d\rho\ge0$. The formula works for complex moments: $u_m$ is real, so the cross term is $2s_m\operatorname{Re}z_m$. The $u_m$ need not themselves be the moments of any measure.

Suppose that the physical source obeys $A_1-1\le\bar g$ and $(1-A_m)/m\ge d_m$ for every $m\ge2$. For any certified upper bound $c\ge\sum s_m^2/d_m$, put
\[
U(r)=\bar g r^2-a-br+c.
\]
Then the same measure satisfies both
\[
\boxed{E_\omega(\rho)\le U(r),\qquad
\sum_{m\ge2}d_m|z_m-u_m|^2\le U(r)-E_\omega(\rho).}
\tag{6}
\]
This retains the infinite positive tail in the second inequality, even though the dual polynomial has finite degree. It is stronger than merely bounding $P(r)$ from below, and does not insert an unproved density bound on near-maximizers.

### Completeness of the dual hierarchy

For a fixed sequence $d_m$, let
\[
P_M(r)=\min_{z_1=r}\sum_{m=2}^M d_m|z_m|^2,
\qquad P(r)=\min_{z_1=r}H_d(\rho),\quad |r|<1.
\]
The minimum is over actual probability measures. Reflection averaging does not increase the objective and preserves real $z_1$, so an even optimizer exists. Equivalently one may first constrain only $\int\cos\theta\,d\rho=r$: reflection produces an optimizer with zero sine moments and the same or smaller objective.

For each finite $M$ the value $P_M$ is finite, convex and continuous on $(-1,1)$. Choose a supporting slope $b\in\partial P_M(r)$ and an even minimizing measure with real moments $u_m$. It minimizes $H_M-b\int\cos\theta\,d\rho$ without a first-moment constraint. Differentiating along its mixture with a point mass at $\theta$ gives
\[
2\sum_{m=2}^M d_m u_m\cos(m\theta)-b\cos\theta
\ge2\sum_{m=2}^M d_m u_m^2-br.
\]
Thus (4) holds with $s_m=d_m u_m$ and $a=2\sum d_m u_m^2-br$, and its dual value equals $P_M(r)$. This proves the exact finite dual formula
\[
P_M(r)=\sup_{Q\ge0}\left(a+br-\sum_{m=2}^M s_m^2/d_m\right).
\tag{7}
\]
No numerical strong-duality claim is required for the certificate; (5) alone certifies any feasible candidate.

Furthermore $P_M(r)\uparrow P(r)$. To prove the missing direction, take a weakly convergent subsequence of minimizers as $M\to\infty$, compare its penalty at each fixed finite cutoff, and then increase that cutoff. Compactness and positivity of every $d_m$ give $P\le\lim_M P_M$, while the reverse inequality is immediate. The full value $P$ is finite and convex on $(-1,1)$, using a Poisson-kernel trial for finiteness. Therefore this monotone convergence is uniform on compact subintervals by the elementary monotone-continuous compactness argument. It is a complete approximation scheme for the preceding one-dimensional reduction.

## Uniform physical weight and continuous positivity certification

The existing outward source arithmetic is reused unchanged, pinned by its Git blob SHA. This batch recomputes its intervals through mode 257 on the full four-angle box, rather than reading a floating optimizer's source values.

The complete balanced-letter bound for $m\ge2$ is proved directly:
\[
|f_m|\le15P^m,\qquad P=e^{-1/17}.
\tag{8}
\]
In fact division of the elementary numerator majorant by $P^m$, with $X=P^{17}$ and $Q=P^{50}$, gives
\[
\frac{|f_m|}{P^m}\le
\frac{1+3P^{32}+3P^{66}+P^{98}+2P^{100}}
{(1-P^2)(1-P^{100})}<15,
\]
where every exponent and denominator is bounded at $m=2$. The last strict inequality is checked by exact interval arithmetic.

Let $\overline A_m$ denote the computed real upper endpoint. Choose
\[
\bar g=10^{-8}\left\lceil10^8(\overline A_1-1)\right\rceil,
\]
\[
d_m=10^{-12}\left\lfloor10^{12}\frac{1-\overline A_m}{m}\right\rfloor
\ (2\le m\le256),\qquad
d_m=\frac{99999}{100000m}\ (m\ge257).
\tag{9}
\]
The verifier checks positivity for the finite head and $15P^{257}<10^{-5}$ for the entire tail. Thus (9) is a valid lower weight for every physical phase in the box.

There are 23 candidate degree-48 dual polynomials, with all coefficients stored as integers divided by $10^9$. Their discovery used a floating convex quadratic program; no optimizer status or value enters a proof. Each candidate is repaired and certified as follows. Evaluate its exact lower interval at $4097$ points $j\pi/4096$, using rational Machin bounds for $\pi$ and outward dyadic complex powers. If $B_2\ge\|Q''\|_\infty$, then on every grid interval of width $h$,
\[
Q(\theta)\ge \min\{Q(\theta_j),Q(\theta_{j+1})\}-B_2h^2/8.
\tag{10}
\]
This follows by comparing with linear interpolation and its second-derivative remainder. Use $B_2=|b|+2\sum m^2|s_m|$ and lower $a$ by an outward rational amount sufficient to make (10) positive. Evenness covers the other half of the circle. The largest repair is only $5141/500000000$; importantly, the repair is included in every subsequent bound.

For each repaired dual, round $\sum s_m^2/d_m$ upward at scale $10^{12}$. Partition $0\le r\le1$ into 1000 intervals. Since $\bar g>0$, every $U_i$ is convex, so
\[
\sup_{r\in[l,h]}E\le\min_i\max\{U_i(l),U_i(h)\}.
\tag{11}
\]
The zero polynomial is also allowed. Exact arithmetic bounds (11) by $2.061756453<2.06176$ on every interval. This proves the upper half of (1) over **all** probability measures, not only those in the discovery grid.

## Complete-force control from the dual gap

Write $c_m=b_{m+1}-b_m$. Absolute convergence gives the exact telescoping identity
\[
D_1:=\sum_{m\ge1}b_m(z_m z_{1-m}-\overline{z_m}z_{1+m})
=b_1r+\sum_{m\ge1}c_m\overline{z_m}z_{m+1}.
\tag{12}
\]
The full source has zero mean force and $\int e^{i\theta}v_\rho\,d\rho=-iD_1$; in particular
\[
L_\omega(\rho)\ge\frac{2(\operatorname{Re}D_1)^2}{1-\operatorname{Re}z_2}.
\tag{13}
\]
This is Cauchy--Schwarz with the real test function $\sin\theta$. If its denominator were zero, the nonzero certified $D_1$ below would be impossible. No evenness of the actual measure is assumed.

For one dual set $u_1=r$, $u_{m>M}=0$ and $\delta_m=z_m-u_m$, so $\delta_1=0$. The real part of (12) expands as
\[
\operatorname{Re}D_1=D_0(r)+\sum_{m=2}^{M+1}\ell_m(r)\operatorname{Re}\delta_m
+\operatorname{Re}\sum_{m\ge2}c_m\overline{\delta_m}\delta_{m+1},
\]
\[
D_0(r)=b_1r+c_1r u_2+\sum_{m=2}^{M-1}c_m u_m u_{m+1},
\quad \ell_m=c_{m-1}u_{m-1}+c_m u_{m+1}.
\tag{14}
\]
All coefficients still come from the same physical source.

The exact finite source intervals verify
\[
\frac{|c_{m-1}|+|c_m|}{2d_m}<3\quad(3\le m\le256),
\qquad \frac{|c_2|}{2d_2}<3.
\tag{15}
\]
For all $m\ge257$, (8)--(9) bound the left side by
\[
\frac{15mP^{m-1}(1+P)^2}{2(99999/100000)}.
\]
It decreases for $m\ge257$ and its initial value is below $0.002099$. Hence the weighted nearest-neighbor quadratic form in (14) has absolute value at most $3\sum_{m\ge2}d_m|\delta_m|^2$. The finite-head maximum is below $2.686908$.

Suppose $E\ge a_*=103/50$. On a first-moment interval let $U_*$ be its selected bound (11). If $U_*<a_*$ the entire interval is impossible. Otherwise put $q_*=U_*-a_*$. Equations (6), (14)--(15) give
\[
\operatorname{Re}D_1\le
\sup_{r\in[l,h]}D_0(r)
+\sqrt{q_*\sup_{r\in[l,h]}\sum_{m=2}^{M+1}\ell_m(r)^2/d_m}+3q_*,
\tag{16}
\]
\[
\operatorname{Re}z_2\ge u_2-\sqrt{q_*/d_2}.
\tag{17}
\]
The verifier encloses (16)--(17) with outward interval arithmetic and rational upper square roots, keeping all four source phases independent. Exactly 15 of the 1000 intervals survive, all within $[0.923,0.938]$. On them $q_*<0.001756454$, $\operatorname{Re}D_1\le-1.545420312$, and substitution into (13) gives a lower bound above $16.318901$, hence the safer uniform $L>16$. These are certified interval statements, not a scan of test measures. They prove (2).

## A positive finite-density pressure witness

The lower half of (1) comes from a genuine nonnegative trigonometric density, not from an atomic quadrature measure. Define
\[
J_M(\theta)=\frac{|\sum_{k=0}^{M-1}e^{ik\theta}|^4}{M(2M^2+1)/3},\qquad M=128.
\]
It has normalized circle mean one and degree 254. Put $a_j=M-|j|$ for $|j|<M$, zero otherwise, and $B_m=\sum_j a_j a_{m-j}$. Its Fourier moments are $\kappa_m=B_m/B_0$ for $0\le m\le254$ and zero thereafter.

The data file contains 93 positive integer weights $W_j$, totaling $9999999996$, at the rational unit-circle nodes
\[
e^{i\theta_j}=\frac{256^2-j^2+512ij}{256^2+j^2}.
\]
The symmetrized mixture
\[
w(\theta)=\frac1{\sum_jW_j}\sum_j\frac{W_j}{2}
[J_{128}(\theta-\theta_j)+J_{128}(\theta+\theta_j)]
\tag{18}
\]
is manifestly nonnegative and normalized. Its moments are computed from exact Gaussian-integer powers of these rational nodes, then enclosed outward; repeated interval angle multiplication is not needed.

Every source and Haar contribution to its energy vanishes after mode 254. The full four-angle-box certificate yields
\[
2.06147800086349<E_\omega(w)<2.06155214929515,
\]
with the exact endpoints stored in the output. In particular $V>2.06147$ throughout $\Omega_*$. The first moment is approximately $0.9305582019840667$, consistent with (2), but that decimal is not used as a proof input.

## Actual signed-index bound and finite-rank constant

The pinned source's batch-58 theorem, equations (25)--(26), bounds the original signed SU index by
\[
|\mathcal I_N|\le |\mathcal C|^{-1}
\exp\{N^2[\sup_\rho(E-\epsilon L)+\epsilon^2C(\epsilon)]+NK_\epsilon\},
\]
\[
C(\epsilon)=\tfrac12B_1^2[\sinh(\epsilon B_0)/(\epsilon B_0)]^2
+2B_0^2\sum_{m\ge1}m|f_m|e^{2m\epsilon B_0},
\]
\[
B_0=2\sum|b_m|,
\quad B_1=2\sum m|b_m|,
\quad K_\epsilon=\tfrac32+D_++4\epsilon B_0B_1+2\epsilon^2B_1^2,
\quad \mathcal C=\exp\sum f_m/m.
\tag{19}
\]
The complete source recomputation gives $\sum m|A_m|<185$, $B_0<28$ and $B_1<372$. Choose $\epsilon=10^{-5}$. The required strict Fourier strip condition $2\epsilon B_0<1/17$ holds.

The complete tilted source sum is bounded by a 256-mode head and an infinite geometric tail:
\[
\sum_{m\ge1}m|f_m|e^{2m\epsilon B_0}
<371e^{256\cdot56\epsilon}
+15\sum_{m=257}^\infty m(19/20)^m<429.
\]
Here $P e^{56\epsilon}<e^{-1/19}<19/20$. The elementary rational bound $e^x\le(1+x/2)/(1-x/2)$ for $0\le x<2$ certifies the head and the squared hyperbolic-sine factor. Thus
\[
C(\epsilon)<\tfrac12(372)^2(1001/1000)+2(28)^2(429)
=741933.192<750000.
\tag{20}
\]
On $E\ge2.06$, (2) gives
\[
E-\epsilon L+\epsilon^2C<V-16\cdot10^{-5}+750000\cdot10^{-10}
=V-8.5\cdot10^{-5}<V-8\cdot10^{-5}.
\]
On $E<2.06$, (18) gives $V>2.06147$, so even after adding the entire remainder the same safe bound holds. Finally $K_\epsilon<187$ and $\log|\mathcal C|^{-1}\le\sum |A_m|/m<185$. This proves (3) for every integer $N\ge2$, with no exchange of limits and no loss of the SU subtraction.

## Verification and scope

Run from the attempt directory:

```sh
uv run --no-project python script/fiber_dual_certificate.py
```

The program imports the unchanged `interval_source.py`, checks its blob SHA, verifies the integer data, recomputes the complete physical source head with outward arithmetic, certifies every continuum positivity interval and first-moment interval, proves the infinite tail estimates, and writes `output/fiber-dual-certificate.json`. The executed result is PASS. The proof arithmetic uses only Python integers, fractions, integer square roots and the previously published outward dyadic implementation. Floating optimization appears only in candidate discovery.

The previous fixed-first-moment theorem is in [fiber-pressure-rigidity.md](fiber-pressure-rigidity.md). This note supplies a finite certificate that does not need an exactly computed optimizer or its smoothness. The source's contour deformation, homology, collision and Jacobian arguments remain explicitly inherited, not checked by a finite arithmetic script. The original signed coefficient-window claim and the complete coefficient bound 8.133312 are unchanged. A whole-phase-domain or finite-step contour estimate is still needed for the original target.
