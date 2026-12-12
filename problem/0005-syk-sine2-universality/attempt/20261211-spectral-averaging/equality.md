# An exact Gaussian law at polynomial resolution

The argument compares two positive energy measures obtained by time-dependent marked conjugations. Equality in a weighted conditional second-moment inequality forces a finite complex measure to be invariant under a fixed strictly positive transition kernel. Its sign is then forced by the two-site identity.

## Theorem

Use the Hamiltonian, positive parity block and dimension $D_N$ of [the problem](../../problem.md). Write $\rho$ for the standard Gaussian density, $\nu_N$ for the sample empirical probability measure of the block and $m_N(z)=\int (v-z)^{-1}\nu_N(dv)$.

For every fixed $\delta>0$, on any fixed compact energy set, as $y\to0$ with $y\ge N^{-3/4+\delta}$,

$$
\mathbb E\Im m_N(E+iy)=\pi\rho(E)+o(1).
\tag{1}
$$

The corresponding normalized interval counts satisfy, uniformly for intervals in a compact set with $|I|\ge N^{-3/4+\delta}$,

$$
\nu_N(I)=\int_I\rho(v)\,dv+o(|I|).
\tag{2}
$$

The count estimate holds in expectation and simultaneously with probability at least $1-N^{-A_0}$ for any fixed $A_0>0$. The Poisson estimate holds with the same probability interpretation. No rate of convergence in the deterministic little-oh is specified. This is a mesoscopic local law. Neither the limit at each fixed size nor a spacing-scale limit is taken here.

## Two residual measures

Use the notation and assumptions of [the fourth-degree identity](lag-four.md), in particular $D=B-x$, $[\cdot]=\sqrt N\,\mathbb E\tau(\cdot)$ including reflection of $E$, and $a,b,\alpha,\chi$ as defined there. The scalar mean density is unchanged by reflection. It is enough to prove $m=m_*$ along every extracted subsequence, since larger heights with $\sqrt N y$ bounded below are covered by [the Fourier law](local-law.md).

For a bounded continuous real test $k$ define two finite positive measures by
$$
H_{A,N}(k)=[k(D)\alpha^*(\Im C)\alpha],\qquad
H_{C,N}(k)=[k(D)\chi^*(\Im A)\chi].
$$
The trace makes these positive even though the factors need not commute. The measures are even by reflection, and their total masses are bounded by (6) of [the fourth-degree identity](lag-four.md) and boundedness of $a,b$.

Write $c=\widehat\nu$ as in (2) of that note. Thus $\nu$ is a finite complex measure, with $\nu(-dv)=\overline{\nu(dv)}$ since $c$ is real. By [the two-site identity](lag-two.md), $H_{A,N}$ converges weakly to a positive measure $H_A$, with
$$
\widehat H_A(s)=-\operatorname{ev}_s\int_0^\infty f(u)c(s+u)\,du.
$$
Indeed the convergence is pointwise including at zero and the limit is continuous. This gives tightness by the continuity theorem, also when the limiting mass vanishes. For now take a vague subsequential limit $H_C$ of $H_{C,N}$. In distributions, by (3) of [the fourth-degree identity](lag-four.md),
$$
\widehat H_C(s)=-\operatorname{ev}_s\left(\frac{c'(s)}{16}+
\int_0^\infty f(u)^3 c(s-u)\,du\right).
$$
Vague convergence with bounded mass suffices for Schwartz tests.

Put $l(v)=\int_0^\infty f(u)e^{-iuv}\,du$ and $l_3(v)=\int_0^\infty f(u)^3 e^{-iuv}\,du$. Then
$$
H_A=-\Re(\bar l\,\nu),\qquad H_C=-\Re((iv/16+l_3)\nu).
$$
These are measure identities, the second initially tested on compact sets. In fact the Fourier transform of $iv\,\nu$ is $c'$ and taking the even part of either real transform takes the real part of its measure. The [Volterra equation](transfer.md) gives $(iv+16 l_3)l=1$. Also $\Re l=\pi\rho_1$ and $\Re l_3=\pi\rho_3$. Consequently
$$
\boxed{\quad H_A=r H_C,\qquad
r(v)=16|l(v)|^2=\frac{\rho_1(v)}{\rho_3(v)}.\quad}
\tag{3}
$$
In particular $r$ is bounded, continuous and tends to zero at infinity. Both densities are strictly positive.

## Equality in the conditional average

Write $K h=\rho_2*h$. For a uniformly sampled ordered pair $P$ of sites with replacement let $X^P$ mean the corresponding conjugation. Thus $\mathbb E_P X^P=T^2 X$. Define
$$
R_P=\alpha^P,\qquad W=\Im A,\qquad
\mathcal N_N(X)^2=\mathbb E_P[ X^* W X ].
$$
Inside $\mathcal N_N$ the argument may depend on $P$. We have
$$
\mathbb E_P R_P=T^2\alpha=\chi+o(1)
\quad\text{in }\mathcal N_N,\qquad
\mathbb E_P[\, k(D^P)R_P^* W R_P\,]=H_{A,N}(k).
\tag{4}
$$
The second equality is exact by conjugating by $P$, since $T^2 W=\Im C$. For the first, $T^2 a(D)$ is approximated by $b(D)$ in the stated norm. Use the integrable half-line formula for $a$, truncate at fixed time, apply [conditional transfer](conditional-transfer.md) in high moments and then let the truncation grow. The cost of the tails is bounded by their operator norms times $[W]^{1/2}$.

We will use the following test rule. For a function $h$ with a smooth compactly supported Fourier transform, or $h=\rho_1$, one may replace $T^2h(D)$ by $(Kh)(D)$ inside
$$
[\,X^* W Y\, T^2 h(D)\,],
\tag{5}
$$
up to $o(1)$, for $X,Y$ chosen from $I,\chi$ times fixed bounded scalar functions of $D$ on the right. For compact frequency support use (5) of [the fourth-degree note](lag-four.md) or its Hölder proof, since at most three singular factors occur. For $\rho_1$ first truncate the integrable Fourier transform $f$. An operator norm error $\epsilon$ costs at most $\epsilon\,\mathcal N_N(X)\mathcal N_N(Y)$ by Cauchy–Schwarz. Thus the replacement also holds for constants plus functions in $C_0(\mathbb R)$ by uniform approximation, provided the stated norms are bounded, as they are here. The operator norm argument for the approximation uses contractivity of both $T^2$ and $K$.

Take $\epsilon>0$ fixed and put
$$
v=\rho_1+\epsilon,\qquad u=Kv=\rho_3+\epsilon,\qquad
J=\chi u(D)^{-1}.
$$
Expanding a nonnegative square gives
$$
\begin{aligned}
0\le d_{N,\epsilon}
&=\mathcal N_N\big(R_P v(D^P)^{-1/2}-J v(D^P)^{1/2}\big)^2\\
&= H_{A,N}(1/v)-H_{C,N}(1/u)+o(1).
\end{aligned}
\tag{6}
$$
Indeed the cross term before its factor $-2$ uses (4) and cyclicity to cancel the two powers of $v$. The final squared term uses (5) with $T^2v(D)$ on the right of $J^*WJ$. All inverses are bounded for fixed $\epsilon$.

Since $H_{A,N}$ is tight, lower semicontinuity of the positive integral against $H_{C,N}$ and (3) give
$$
0\le\limsup_N d_{N,\epsilon}
\le \int\left(\frac r v-\frac1u\right)dH_C
=\int\frac{\epsilon(r-1)}{v u}\,dH_C
\le C\epsilon .
\tag{7}
$$
For the last inequality the set with $r\ge1$ is compact and both densities have strictly positive minima there. The integrand is nonpositive elsewhere. This is why the regularization of the two densities by the **same additive constant** is useful. It avoids any integrability assumption on $H_A/\rho_1$.

## The invariant measure

For $k\in C_0(\mathbb R)$, Cauchy–Schwarz with (6) yields
$$
\left|
\mathbb E_P[W R_P k(D^P)]-\mathbb E_P[W J (v k)(D^P)]
\right|
\le [W]^{1/2}\|v\|_\infty^{1/2}\|k\|_\infty\sqrt{d_{N,\epsilon}} .
\tag{8}
$$
Conjugating by $P$ turns the first term into $[k(D)(\Im C)\alpha]$. The second is $[W\chi u(D)^{-1}K(v k)(D)]+o(1)$ by (5). By (2) of [the fourth-degree note](lag-four.md), the limiting measures of these two mixed projections, in the order $(\Im C)\alpha,(\Im A)\chi$, are $i\nu/2,i\nu^-/2$ where $\nu^-(dv)=\nu(-dv)$. Apply (7), let $\epsilon\downarrow0$ and use $|K(vk)|/u\le\|k\|_\infty$ to obtain
$$
\nu(k)=\nu^-\left(\frac{K(\rho_1 k)}{\rho_3}\right).
\tag{9}
$$

Equivalently $\nu$ is invariant under the probability transition kernel
$$
P(t,ds)=\frac{\rho_2(t+s)\rho_1(s)}{\rho_3(t)}\,ds.
$$
It is strictly positive everywhere and has reversible probability measure
$$
\pi_0(dt)=\rho_1(t)\rho_3(t)\,dt/d,
\qquad d=\int\rho_1\rho_3=\rho_4(0).
$$
Any finite invariant signed real measure is a multiple of $\pi_0$. Subtract its mass times $\pi_0$. If the resulting zero-mass invariant measure is nonzero, its two Jordan parts are nonzero of equal mass. Their images under $P$ both have positive densities almost everywhere. They therefore overlap in positive mass, strictly decreasing total variation, a contradiction. Apply this to both real and imaginary parts. Thus
$$
\nu=c(0)\pi_0,\qquad c(0)\ge0 .
$$
But $H_A=-\Re(\bar l\,\nu)=-\pi c(0)\rho_1\pi_0$ is positive. This forces $c(0)=0$, hence $\nu=0$ and $H_A=H_C=0$. In fact $H_{C,N}(1)\to0$ by (4) and Jensen since $H_{A,N}(1)\to0$.

## Density and count

By the formula for $c(0)$ and the two lower tests in [calibration](calibration.md),
$$
m\pi d=w\ge d\max\{m^2/\rho(E_0),\,\pi^2\rho(E_0)\}.
$$
As $m>0$ this gives $m=m_*=\pi\rho(E_0)$. This proves (1) uniformly by extraction. The same proof gives the vanishing of both residual squared norms for the full sequence under (1) of [the fourth-degree note](lag-four.md), since they are nonnegative and invariant in expectation under the reflection.

For (2) choose a smoothing height $y_0=N^{-3/4+\delta/2}$ for $0<\delta<3/4$. The expectation and simultaneous high-probability upper counts at this height from [the short-window estimates](short-window.md) give a smoothing error $O(y_0(1+\log(|I|/y_0)))=o(|I|)$ as in [calibration](calibration.md). Integrate (1) over $I$ to obtain the expectation. On $y_0\le y\le N^{-1/2}$ use the [fixed-moment concentration bound](fluctuation.md) with arbitrarily large fixed moment and a polynomial mesh in $E,y$. The deterministic derivative bound $1/y_0^2$ for the Stieltjes transform controls interpolation. For larger heights use [the Fourier law](local-law.md). This proves the high-probability statements, with arbitrary fixed failure power. Larger fixed $\delta$ follows from any smaller positive one.
