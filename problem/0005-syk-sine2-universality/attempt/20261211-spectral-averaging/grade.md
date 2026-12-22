# The low Clifford degrees of a spectral window

The [scalar estimate](endpoint.md) can be strengthened to a vector estimate for all observables of any fixed Clifford degree, in the dual of normalized Hilbert–Schmidt norm. We further separate the first nonradial term at grade four. Its squared norm determines the covariance of the eigenvalue gradients averaged against a smooth spectral window. The derivative estimate below uses an ordinary Schatten inequality on **two matrix copies**. It is separate from the single-copy propagation used for long times.

## Statement

Take the original $H=H_N$ and full normalized trace $\tau$. Write $\Pi_l$ for orthogonal projection onto grade $l$ in the Clifford basis, $\|\cdot\|_2$ for normalized Hilbert–Schmidt norm, and $P_I=\mathbf1_I(H)$ for a spectral projection. Put $\rho$ equal to standard Gaussian density, $M=\binom N4$ and
$$
B_4=\Pi_4 H^2,\qquad S=\tau H^2,\qquad
W=B_4-\frac{\tau H^3}{S}H,\qquad
\Pi_4^\perp X=\Pi_4 X-\frac{\tau HX}{S}H .
$$
Use any definition on the null event $S=0$. For each fixed $r\ge1$, all real intervals of length $h$ satisfy simultaneously, with probability at least $1-N^{-A}$ for any fixed $A>0$,
$$
\left\|\Pi_{4r}P_I-
\frac{\Pi_{4r}H^r}{r!}\int_I(-1)^r\rho^{(r)}(x)\,dx\right\|_2
\le C_{r,A,\epsilon}\left(h N^{-1/2+\epsilon}+N^{-5/2}\right).
\tag{1}
$$
Consequently at $hN^{5/2}\to\infty$ the error is $o(h)$ for any fixed $r$. The vector estimate holds simultaneously against all choices of marks in the grade with normalized Hilbert–Schmidt norm at most one, including sample-dependent choices. Other fixed positive grades vanish for $P_I$ unless divisible by four, by evenness and transposition in the common real Clifford basis.

At grade four the more precise estimate after radial subtraction is
$$
\left\|\Pi_4^\perp P_I-
\frac{W}{2}\int_I \rho''(x)\,dx\right\|_2
\le C_{A,\epsilon}\left(h N^{-3/2+\epsilon}+N^{-5/2}\right).
\tag{2}
$$
Thus the $N^{-1}$ scale of the nonradial vector is resolved for sharp windows with $hN^{3/2}\to\infty$. For smooth band-limited windows the additive error can be omitted. Specifically let $\varphi$ be a fixed nonnegative Schwartz function with compact Fourier support and $\int\varphi=1$, and write
$$
P_{E,h}^{\varphi}=\varphi((H-E)/h).
$$
There is a constant $C_\varphi$ such that for $h\ge C_\varphi N^{-5/2}$,
$$
\left\|\Pi_4^\perp P_{E,h}^{\varphi}
-\frac{W}{2}\int\varphi((x-E)/h)\rho''(x)\,dx\right\|_2
\le C_{A,\epsilon,\varphi} h N^{-3/2+\epsilon}
\tag{3}
$$
on the same type of simultaneous event. The result holds also for fixed nonnegative smooth compactly supported $\varphi$ of integral one if $h\ge N^{-5/2+\delta}$ with fixed $\delta>0$. Constants may then depend on $\delta$.

For the quartic coefficient vector in (2)–(3), the full and positive trace conventions agree when $N$ is large. Indeed the parity-exchanging antiunitary preserves every quartic, and the trace of the product of two Hermitian matrices is real. This also works for grade $4r$ with an ordered product of $4r$ Majoranas.

## Bounds on the derivatives of all coefficients

For these estimates $U=e^{iuH}$ uses the unscaled time $u$. If $V_a$ denotes a unitary ordered monomial of length $l$ with the sites distinct and sorted, introduce
$$
\mathcal S_l=\binom Nl^{-1}\sum_a V_a\otimes\overline V_a .
$$
For each fixed $l$ and $q<\infty$,
$$
\|\mathcal S_l\|_{q,\tau\otimes\tau}\le C_{l,q} N^{-l/2}.
\tag{4}
$$
Indeed the $N$ commuting involutions $\gamma_i\otimes\overline{\gamma_i}$ have the joint law of independent uniform signs under $\tau\otimes\tau$. Every nonempty product has zero trace. Thus the $L^2$ norm is $\binom Nl^{-1/2}$ and the Boolean moment inequality proves (4).

For real $u$ and any fixed derivative order $j\ge1$ we claim the deterministic estimate
$$
\sum_{e_1,\ldots,e_j}\|\partial_{e_1}\cdots\partial_{e_j}\Pi_l U\|_2^2
\le C_{l,j}|u|^{2j} N^{l/2-2j}.
\tag{5}
$$
Duhamel gives $(iu)^j M^{-j/2}$ times an average over permutations and the probability simplex of products
$U_0 Q_{e_1}U_1\cdots Q_{e_j}U_j$, where all $U_i$ are unitary and independent of the summation labels. The permutations can be put into the labels of the sum. Apply Jensen, expand the projected squared norm in $V_a$ and write the squared absolute trace as a trace on two copies. For fixed times, after the $M^{-j}$ normalization the sum is
$$
\binom Nl(\tau\otimes\tau)
\left[\mathcal S_l^*(U_0\otimes\overline U_0)
\mathcal S_4(U_1\otimes\overline U_1)\cdots
\mathcal S_4(U_j\otimes\overline U_j)\right].
$$
Hölder with exponent $j+1$ on each averaged monomial factor and (4) give (5).

For a Hilbert-valued function of the Gaussian input, the error after projection to the Gaussian chaoses of degrees below $j$ has $L^p$ norm bounded by $C_{p,j}$ times the $L^p$ norm of the Hilbert–Schmidt length of its $j$-th derivative for each fixed $p\ge2$. Indeed the error and its derivatives through order $j-1$ have zero expectation by Gaussian integration by parts. Iterate the vector Poincaré bound in [the endpoint note](endpoint.md), since all derivatives of order $j$ of the subtracted polynomial vanish. The functions here have bounded derivatives at fixed $N,u$.

## The first possible chaos

Sign changes of sites with the corresponding sign changes in the coefficients imply that the Gaussian monomial contributing to a grade-$l$ coefficient must have the same symmetric difference of sites as its mark. This holds for products of Hermite polynomials as well, since each has the parity of its degree. For $l=4r$ at least $r$ quartets are necessary. At chaos $r$ all their sites must be disjoint and their union equal to the given mark. Therefore the projection at chaos $r$ is
$$
b_r(u)\,\Pi_{4r}H^r .
\tag{6}
$$
To see the common scalar, for distinct disjoint quartets their product agrees with $V_a$ up to a sign and commutes under permutation of the factors. By Gaussian integration by parts the coefficient on $\prod_{i=1}^r J_{e_i}$ is the expectation of the corresponding mixed derivative. Relabeling sites preserves the Gaussian law and transforms the product and the marked trace with the same sign. Thus the ratio to the coefficient of $\Pi_{4r}H^r$ is constant, with denominator $r!M^{-r/2}$ times that sign.

In this derivative replace each interspersed exponential by moving it past the intervening quartics to the right. A single swap costs in expected normalized Hilbert–Schmidt norm at most $|u|(\mathbb E\|[H,Q_e]\|_2^2)^{1/2}\le C |u|/\sqrt N$ by the odd-intersection count. Consequently, for $|u|\le L=C_A\sqrt{\log N}$,
$$
b_r(u)=\frac{(iu)^r}{r!}
\left(e^{-u^2/2}+O_r\!\left(N^{-1/2}(1+|u|^8)\right)\right)
\tag{7}
$$
using the mean estimate in [the earlier short-time proof](local-law.md). Also $\|\Pi_{4r}H^r\|_2=O_{p,r}(1)$ in every fixed $L^p$ by Wick pairing and trace Hölder. Apply (5) with $j=r+1$. The error in $\Pi_{4r}U$ from chaoses of order at least $r+1$ is $O_{p,r}(|u|^{r+1} N^{-1})$ in $L^p$.

For $l=4$, chaos one is exactly proportional to $H$ and is removed by $\Pi_4^\perp$. The second chaos is a scalar multiple of $B_4$. Indeed two quartets must intersect in two sites with symmetric difference the mark, so are distinct and commute. Their product is again the mark up to a sign. As above the coefficient is common and (7) applies with $r=2$ to this coefficient because disjointness was used only for identifying the product, the permutations and their signs. The third-derivative estimate (5) gives an $L^p$ norm error $O_p(|u|^3N^{-2})$. Finally
$$
\mathbb E\|B_4\|_2^2=\frac{12\binom{N-4}2}{M}\sim\frac{144}{N^2},
\tag{8}
$$
by pairing the ordered pairs of intersecting quartets with the two possible orders in the second copy. Gaussian hypercontractivity gives $\|\|B_4\|_2\|_{L^p}=O_p(N^{-1})$. Thus the error after retaining just $(iu)^2 e^{-u^2/2} W/2$ in the nonradial projection is $O_p(N^{-3/2}(1+|u|^{10}))$ on $|u|\le L$. The random orthogonal projection is applied after the chaos decomposition and has norm at most one.

## Intermediate time with a fixed mark

For each fixed grade $l$ used here there exists $a_l>0$ such that
$$
\mathbb E|\tau(V_a^* U)|^2\le C_l e^{-u^2/2},
\qquad |u|\le a_l\sqrt N .
\tag{9}
$$
We give the fixed-mark variant of the cumulant argument in [the earlier local law](local-law.md). Put $\mathcal H=H\otimes I-I\otimes\overline H$, $P=V_a^*\otimes\overline{V_a^*}$, and consider
$$
\mathcal Z(z,w)=\mathbb E(\tau\otimes\tau)e^{z\mathcal H+w P}.
$$
By cyclicity $\partial_w\mathcal Z(iu,0)$ is the left side of (9). Near zero, $\partial_w\log\mathcal Z(z,0)$ has coefficient at $z^{2m}/(2m)!$ given by the joint scalar cumulant with one marked slot and $2m$ ordinary slots. The marked slot has a fixed position by cyclicity. The odd coefficients vanish by Gaussian symmetry.

As in the unmarked calculation, pair the ordinary slots and sample the $m$ labels independently. Add the marked support as an extra vertex to their intersection graph. The sum over partitions reduces to partitions of the $m$ chords and this vertex, since Wick partners must lie in the same block. On refining into connected parts the trace factors, since disjoint even supports commute and have product trace. The chromatic coefficient and spanning-tree bound there applies to this graph with $m+1$ vertices. The norm bound for a given product is $4^m$, and the sum over connected partitions costs at most $2^m$ times the number of spanning trees. Root each labelled tree at the mark and sum the labels of its leaves successively. Each leaf adjacent to the mark costs at most $4l/N$ in probability and each other leaf at most $16/N$. Thus for $m\ge1$ the coefficient before division by $(2m)!$ has magnitude at most
$$
(2m-1)!!\,8^m(m+1)^{m-1}(C_l/N)^m .
$$
It follows that the ratio $\partial_w\mathcal Z(z,0)/\mathcal Z(z,0)$ extends as a bounded series to $|z|\le a_l\sqrt N$ for small enough $a_l$. The product identity with $\mathcal Z(z,0)$ extends there by analyticity. Use the unmarked second-moment bound for $\mathcal Z(iu,0)$ to obtain (9).

## Frequency integration and removal of smoothing

Choose $T=c N^{5/2}$ according to [the single-copy estimate](escape.md), with $t_0$ at most the smallest $a_l$ in (9) for the finitely many grades required. Then for each fixed $A_0,B_0$ and $L=C_{A_0,B_0,r}\sqrt{\log N}$ with a sufficiently large constant, (9) and that estimate give
$$
\int_{L\le|u|\le T}\|\Pi_l e^{iuH}\|_2\,du\le N^{-B_0}
$$
with failure probability at most $N^{-A_0}$. Sum the coefficient second moments over at most $N^l$ marks, then use Cauchy–Schwarz and Markov. On $[-L,L]$ use the preceding chaos estimates integrated by Minkowski, followed by Markov with a sufficiently large fixed moment. Combining, and using the Gaussian Fourier tails and (8), gives simultaneously
$$
\begin{aligned}
\int_{-T}^T\left\|\Pi_{4r} e^{iuH}-\frac{(iu)^r e^{-u^2/2}}{r!}\Pi_{4r}H^r\right\|_2du
&\le C N^{-1/2+\epsilon},\\
\int_{-T}^T\left\|\Pi_4^\perp e^{iuH}-\frac{(iu)^2 e^{-u^2/2}}2 W\right\|_2du
&\le C N^{-3/2+\epsilon}.
\end{aligned}
\tag{10}
$$
The target power $A_0$ can be chosen arbitrarily. For (3) just invert against the smooth amplitude, whose Fourier transform has supremum at most $h$ and is supported within the controlled range for $C_\varphi$ sufficiently large. For a fixed smooth compactly supported spatial test the Fourier tail beyond $T$ is $O_{\varphi,L_0}((hT)^{-L_0})$ for arbitrarily large fixed $L_0$, and the projected exponential has norm at most one.

For a sharp endpoint one also needs interval control against all marks of normalized Hilbert–Schmidt norm one. Here we use (10) also through grade $8r$, and the scalar estimate. With arbitrary polynomially high probability each $\|\Pi_{4j}H^j\|_2$ for fixed $j$ is bounded by a **fixed** constant. For example $|\tau H^{2j}|$ is bounded by the $2j$-th power of the normalized Schatten $2j$ norm, whose expectation is bounded by Wick pairing. That norm is Lipschitz in $J$ with constant $C_j/\sqrt M$ by Boolean comparison for quartics. Gaussian concentration proves the claim. Consequently the integral of $\|\Pi_l e^{iuH}\|_2$ over $[-T,T]$ stays bounded for all the needed grades.

Let $X$ be a Hermitian matrix of grades at most $4r$ with $\|X\|_2\le1$. The same Boolean comparison gives $\|X^2\|_2\le C_r$, and its degree is at most $8r$. Thus
$$
\int_{-T}^T|\tau X^2 e^{iuH}|\,du\le C_r'
$$
simultaneously for all such $X$. The positive measure $\tau X^2 \mathbf1_{dE}(H)$ therefore has mass at most $C_r''/T$ on every interval of length $1/T$, using the nonnegative Fourier smoothing kernel of [the endpoint proof](endpoint.md). The absolute variation of $\tau X\mathbf1_{dE}(H)$ on each such interval is also $O_r(1/T)$ by Cauchy–Schwarz with the scalar count there. This extends to general $X$ by Hermitian and skew-Hermitian parts.

Use the same smoothing kernel for $\mathbf1_I$ and remove it at a cost $O_r(1/T)$ per endpoint against every such $X$, by summing the interval variation bounds. For the smoothed indicator invert (10), with Fourier transform bounded by $h$. The deterministic derivative profiles can also have the smoothing removed with $O_r(1/T)$ cost because the coefficient norms stay bounded. Taking the supremum over the grade test space, or its nonradial subspace, proves (1)–(2).

## The coherent covariance and the size of the error

Use $\tau=\tau_+$ in the following scalar eigenvalue averages. Write $q_{ie}=\langle u_i,Q_e u_i\rangle$ for an orthonormal eigenbasis and define
$$
K_{ij}=\frac1M\sum_e q_{ie}q_{je},\qquad
K^{\rm rad}_{ij}=\frac{\lambda_i\lambda_j}{M S}.
$$
These agree with the Gaussian coupling covariance of the eigenvalue gradients and its radial part. For nonnegative spectral weights $f,g$ of nonzero sample means, normalize $p_i(f)=f(\lambda_i)/\sum_j f(\lambda_j)$. Then
$$
p(f)^\top(K-K^{\rm rad})p(g)=
\frac{\tau\big[(\Pi_4^\perp f(H))(\Pi_4^\perp g(H))\big]}
{M\,\tau f(H)\,\tau g(H)}.
\tag{11}
$$
The right side is a vector pairing, by orthogonality of the quartics and subtraction along $H$.

For fixed $p\ge2$, the gradient of $\|B_4\|_2^2$ has $L^p$ norm $O_p(N^{-3})$. Indeed the derivative of $B_4$ in a unit real direction has Hilbert–Schmidt norm at most $C\|H\|_2/\sqrt M$ by differentiating the square, using Hölder with two fourth moments and Boolean comparison on each quartic factor. Now use (8). Also $\tau H^3$ has mean zero and gradient length $3\|B_4\|_2/\sqrt M$. Gaussian Poincaré in fixed high moments and concentration of $S$ give
$$
\|W\|_2^2=(144+o(1))N^{-2}
$$
with arbitrary polynomially high probability.

For either of two windows use the sharp weights with $hN^{3/2}\to\infty$, or the smooth weights in (3) in the ranges there. Take $h\to0$ in each case, with respective centers $E,F$ on a fixed compact set. The scalar masses are asymptotic to $h\rho(E)$ and the corresponding expression for $F$, by [the endpoint theorem](endpoint.md). For band-limited smooth tests at a fixed multiple of $N^{-5/2}$ use the first line of (1) there directly, with Fourier multiplier bounded by $h$. Equations (2)–(3) and (11) imply simultaneously
$$
\boxed{\quad
p(f)^\top(K-K^{\rm rad})p(g)=
\frac{864}{N^6}(E^2-1)(F^2-1)+o(N^{-6}).
\quad}
\tag{12}
$$
The errors hold in probability with arbitrary fixed failure power as above. In fact the normalized grade vector itself differs from $(E^2-1)W/2$ by $o(1/N)$ in Hilbert–Schmidt norm. Thus the leading nonradial covariance on these window averages is rank one.

The [earlier quartic insertion calculation](https://github.com/TheorySwampland/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/work/quartic-insertion.md) gave the central lower bound with the same constant on smooth widths $N^{-\delta}$, $0<\delta<1/5$. Here we obtain equality for pairs of smoothed or sharp windows on the ranges above. Equation (12) does not resolve the much smaller covariance remaining after coherent subtraction on individual microscopic levels. In particular it supplies no diagonal independence assertion on those levels.
