# Compression of the quartet transfer to a spectral interval

We obtain a deterministic profile for the actual covariance operator of the quartic Gaussian perturbations between two small intervals. The conclusion controls all diagonal directions on the **starting** interval in average absolute error and, more generally, a compressed trace norm. The terminal interval has to be wider than the starting interval's minimum allowed width.

## Statement

Use the full normalized trace $\tau$, $B=\sqrt N H_N$, $\bar\tau=\sqrt N\tau$ and $\|Z\|_{p,b}=(\bar\tau |Z|^p)^{1/p}$. Write $S_j$ for the average of conjugations by products of $j$ distinct Majoranas. In particular
$$
S_4(Z)=\frac1{\binom N4}\sum_{|e|=4} Q_e Z Q_e
$$
uses exactly the covariance directions of $H_N$. Use $\rho_j$ for the density with characteristic function $f^j$ in [the transfer note](transfer.md), and let
$$
a_j(v)=i\int_0^\infty f(u)^j e^{-iuv}\,du.
$$
Fix $\delta>0$, $j\ge4$ fixed, and compact sets for $x/\sqrt N,z/\sqrt N$. In **$B$ units** let $I,J$ be intervals centered at $x,z$ of lengths $h,k$ with
$$
h,k\to0,\quad h\ge N^{-2},\qquad k\ge N^{-1+\delta}.
$$
Denote their spectral projections by $P_I,P_J$. With probability at least $1-N^{-A_0}$ for any fixed $A_0>0$, simultaneously on these ranges,
$$
\begin{aligned}
\|P_I (S_j(P_J/k)-\rho_j(x-z)I_{\rm op})P_I\|_{1,b}&=o(h),\\
\|P_I(S_j((B-z-ik)^{-1})-a_j(x-z) I_{\rm op})P_I\|_{1,b}&=o(h).
\end{aligned}
\tag{1}
$$
The letter $I_{\rm op}$ denotes the identity. For uniform assertions, the widths have any prescribed upper bounds tending to zero. In the second line changing $J$ only changes the real parameter $z$ and height $k$.

For even $j$ the same estimates hold on the positive block with its own normalized trace. With $j=4$ and $h\ge C N^{-2}$, [the two-sided counts](tilt.md) permit division by the rank of $P_I$. For any orthonormal basis $u_i$ of this shell, any eigenbasis $u_l$ of the target shell in the same block, one has
$$
\frac1{\operatorname{rank}P_I}
\sum_{i\in I}
\left|
\frac1{k\binom N4}
\sum_{l\in J}\sum_{|e|=4}
|\langle u_i,Q_e u_l\rangle|^2-\rho_4(x-z)
\right|=o(1).
\tag{2}
$$
Indeed the sum of absolute diagonal entries is bounded by the trace norm. If both centers coincide this identifies the constant $d=\rho_4(0)$ entering [calibration](calibration.md). For a target interval of length $\ell$ in original units the predicted transfer probability is $\sqrt N\,\ell\,\rho_4(x-z)$. No rate here permits selecting one individual starting vector in a typical exponentially large shell.

## Two conjugations in squared norm

Set $D=B-z$, $G=(D-ik)^{-1}$ and $T=S_1$. We first show
$$
\mathbb E\,\mathcal D\to0,\qquad
\mathcal D=\|T^2G-a_2(D)\|_{2,b}^2.
\tag{3}
$$
Along any sequence with $z/\sqrt N\to E_0$, [the polynomial local law and its proof](block.md) give
$$
\mathbb E\bar\tau\Im G\to\pi\rho(E_0),\qquad
\mathbb E\bar\tau |T^2G|^2\to2\pi^2\rho(E_0)d.
$$
Indeed the fourth-degree residual at zero vanishes and the same-half-plane contraction is negligible. The deterministic squared test has the same limit,
$$
\mathbb E\bar\tau |a_2(D)|^2
\ \to\ \rho(E_0)\int |a_2(v)|^2\,dv
=2\pi^2\rho(E_0)d .
$$
For this use [the Fourier law](local-law.md) on bounded intervals and the unit-interval bound with $|a_2(v)|\le C/(1+|v|)$. The decay follows by integration by parts since $(f^2)'$ is integrable by exponential damping and the Volterra equation.

Finally, for the real and imaginary parts separately, the mixed inner products with $a_2(D)$ tend to their respective deterministic squared tests. Indeed $\Im a_2=\pi\rho_2$ is even and $\Re a_2$ is odd. For band-limited Schwartz approximants of the same parity use precisely the real and imaginary test limits of [calibration](calibration.md), (3), before Cauchy–Schwarz. The principal-value convolution there equals $\Re a_2$, by the half-line formula with a positive regulator followed by dominated convergence in time. Pass to $L^2$ approximants by the bounded squared norms and the unit-interval argument for each fixed difference. This proves (3).

We upgrade (3) to a uniform high-probability statement. For any real unit coefficient direction $b$, set $X_b=\sum b_eQ_e$ and $\sigma=\sqrt{N/\binom N4}$. Let
$$
U=\bar\tau\Im G,\quad W=\bar\tau(T^2\Im G)^2,\qquad
Z=T^4G-T^2 a_2(D).
$$
By the chain rule, the resolvent contribution to the derivative of $\mathcal D$ has magnitude at most
$$
2\sigma |\bar\tau Z^* G X_b G|
\le \frac{2\sigma}{k}
(\bar\tau(\Im G) X_b^2)^{1/2}
(\bar\tau(\Im G)Z^* Z)^{1/2}.
$$
One may also use $ZZ^*$ by transposition of the real-symmetric components. By the positive-map Schwarz inequality
$$
(T^4G)^*T^4G\le k^{-1} T^4(\Im G),
\qquad
\bar\tau(\Im G)Z^* Z\le 2W/k+C U .
$$
The derivative of $a_2(D)$ in $\|\cdot\|_{2,b}$ costs at most
$\sigma N^{1/4}\int_0^\infty u f(u)^2\,du=O(N^{-5/4})$
by Duhamel and $\tau X_b^2=1$. Apply (5) and (1) of [the uniform bounds](tilt.md). For $\mathcal R=(1+\mathcal D)^{1/2}$ we obtain, for every fixed $p$ and every $\epsilon>0$,
$$
\big\|\,\|\nabla\mathcal R\|\,\big\|_{L^p}
\le C_{p,\epsilon}\big(N^{-3/2+\epsilon}k^{-3/2}+N^{-5/4}\big).
\tag{4}
$$
The exceptional events can be assigned arbitrarily large fixed failure powers, since all factors have deterministic polynomial bounds. In (4) the first term decays by a fixed power of $N$.

For clarity, the Gaussian $L^p$ fluctuation bound by the gradient follows by taking an independent Gaussian copy $J'$ and rotating the input along $J_\theta=J\cos\theta+J'\sin\theta$. Its derivative is a standard Gaussian independent of $J_\theta$. Jensen against $J'$ and Minkowski along this path give the fluctuation bound with constant $(\pi/2)\|g\|_{L^p}$ for a scalar standard Gaussian $g$. By (3), $\mathbb E\mathcal R\to1$ uniformly by sequence extraction. Taking $p$ sufficiently large in (4) and applying a polynomial mesh gives $\mathcal D=o(1)$ simultaneously with the stated high probability. All first derivatives with respect to $z,k$ are polynomially bounded on this range, by the resolvent norm and the integrable first time moment of $f^2$. We may use a slightly smaller fixed $\delta$ to include neighboring mesh points.

## Passing to a sharp terminal interval

We claim that with the same probability interpretation
$$
\|T^2(P_J/k)-\rho_2(D)\|_{2,b}=o(1).
\tag{5}
$$
Use $\varepsilon=N^{-1+\delta/2}$ for Poisson smoothing. The smoothed assertion follows by averaging the imaginary part of (3) in its uniform version over $J$ at height $\varepsilon$ and dividing by $\pi$. Center translates of $\rho_2$ within distance $k$ have vanishing difference in $\|\cdot\|_{2,b}$ by the uniform unit-interval bound, continuity and the $O(1/(1+v^2))$ tail. This tail also follows from two integrations by parts, since $f'$ and $f''$ are integrable by the Volterra equation.

To bound the smoothing error, on any interval $J'$ of length $\varepsilon\le t\le1$ the estimate
$$
\|T^2 P_{J'}\|_{2,b}\le C t
$$
holds simultaneously by the scalar Poisson majorant and (1) of [the uniform bounds](tilt.md). A point at distance $r$ from the nearest endpoint of $J$ has absolute error at most $\min(1,C\varepsilon/r)$, and outside $J$ at distance $r\ge k$ the error is at most $Ck\varepsilon/r^2$. Use endpoint strips of width $\varepsilon$ and dyadic intervals out to unit scale, then unit intervals. The absolute error after $T^2$ has norm at most $C\varepsilon(1+\log(k/\varepsilon))$, using positivity to bound the norm of a signed error by that of its absolute majorant. Division by $k$ proves (5).

## Compression

Let $V$ be any operator of norm at most one, supported between two copies of $P_I$. By (1) of [the uniform bounds](tilt.md) and positivity,
$$
\bar\tau P_I=O(h),\qquad
\|T^2 V\|_{2,b}\le2\|T^2 P_I\|_{2,b}=O(h).
\tag{6}
$$
Use the real and imaginary parts individually, each between $\pm P_I$. This argument uses only the upper bounds, including if $I$ is empty.

Apply (3) in its uniform version or (5) to the target $Y=G$ or $Y=P_J/k$. Write $b_2=a_2$ or $b_2=\rho_2$, respectively. Self-adjointness of $T$ and (6) give
$$
|\bar\tau V (T^jY-T^{j-2} b_2(D))|
\le \|T^{j-2}V\|_{2,b}\|T^2Y-b_2(D)\|_{2,b}
=o(h).
$$
By [conditional transfer](conditional-transfer.md), $T^{j-2} b_2(D)$ can be replaced in this pairing by $b_j(D)$ with $b_j=a_j$ or $\rho_j$. Indeed truncate the integrable Fourier representation at fixed time. On that interval the transfer error is $O(N^{-1/2+\epsilon})$ in any sufficiently high fixed normalized Schatten moment, with high probability after increasing the moment. One can obtain this uniformly in time by a polynomial mesh and the norm bound on $B$. The scalar phase due to $z$ costs nothing. Hölder against $V$ and division by $h$ cost at most $C(\sqrt N/h)^{1/p}$ with that moment $p$, harmless by (6) and $h\ge N^{-2}$. The omitted Fourier tails cost at most a constant times $h$ times their $L^1$ norms. Let the cutoff grow after taking the size limit, or use the logarithmic-time version of conditional transfer directly.

On the support of $P_I$ replace $b_j(D)$ by $b_j(x-z)$ by uniform continuity. Replacing $T^jY$ by $S_jY$ costs at most $C_j/(Nk)=o(1)$ in operator norm, by the probability of a repeated site. Taking the supremum over $V$ proves (1). Restriction to one parity for even $j$ costs at most a factor two in normalized trace norm, and the interval counts of that block are the full normalized ones. This proves (2).
