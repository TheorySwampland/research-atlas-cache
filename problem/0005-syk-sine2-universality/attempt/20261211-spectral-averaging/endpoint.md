# The scalar law and its correction at the quadratic time endpoint

We combine [single-copy escape](escape.md) with the short-time argument of [the earlier local law](local-law.md). We include an estimate on the random second derivative of the normalized trace in the Gaussian couplings. It isolates the random contribution to the density profile through order $N^{-2}$.

## Statement

Use the normalized positive-block empirical measure $\nu_N$, $F_N(u)=\tau_+ e^{iuH_N}=\tau e^{iuH_N}$, and $m_N$ in original units. For $\kappa_j$ the $j$-th scalar cumulant of the deterministic probability measure $\mathbb E\nu_N$ and $\rho$ the standard Gaussian density, define
$$
S=\tau H_N^2=\frac{\|J\|^2}{M},\qquad
g=\rho+\frac{S-1}{2}\rho''+
\frac{\kappa_4}{24}\rho^{(4)}+
\frac{\kappa_6}{720}\rho^{(6)}+
\frac{\kappa_4^2}{1152}\rho^{(8)} .
$$
Here $M=\binom N4$ and $g$ is a random signed density of mass one. In the notation of [the short-time calculation](local-law.md), $\kappa_4=-2\alpha=O(N^{-1})$, $\kappa_6=O(N^{-2})$. For some fixed $c_0>0$ put $T=c_0 N^{5/2}$. For every $A_0>0$ and $\epsilon>0$ the following estimates hold simultaneously with probability at least $1-N^{-A_0}$ at all sufficiently large $N$.
$$
\begin{aligned}
\int_{-T}^T(1+|u|^{-1})|F_N(u)-\widehat g(u)|\,du
&\le N^{-3+\epsilon},\\
\sup_E\left|\nu_N((-\infty,E])-\int_{-\infty}^E g(v)\,dv\right|
&\le C N^{-5/2},\\
\sup_E|m_N(E+iy)-m_g(E+iy)|
&\le C(N^{-3+\epsilon}+e^{-yT/4}),\qquad yT\ge1 .
\end{aligned}
\tag{1}
$$
Here $m_g(z)=\int (v-z)^{-1}g(v)\,dv$. In particular for all intervals $I$ of lengths $h$ with $h N^{5/2}\to\infty$, and Poisson heights $y\to0$ with $y N^{5/2}\to\infty$,
$$
\frac{\nu_N(I)}{h}=\frac1h\int_I\rho(v)\,dv+o(1),
\qquad
\pi^{-1}\Im m_N(E+iy)=\rho(E)+o(1)
\tag{2}
$$
uniformly on the real line with the same probability interpretation and in expectation. The estimates include the center of the block in [the problem](../../problem.md). They leave a bounded-factor transition at $h,y\asymp N^{-5/2}$. At a sufficiently large fixed factor the two-sided order bounds in [the tilted estimate](tilt.md) still apply. The result concerns scalar spectral statistics, and does not automatically improve the terminal width in [the compressed transfer law](shell.md).

## A fluctuation estimate through second derivatives

Let $U=e^{iuH_N}$ and put
$$
R(u)=F_N(u)-\mathbb EF_N(u)+\frac{u^2}2 e^{-u^2/2}(S-1).
$$
We claim for every fixed $p\ge2$,
$$
\|R(u)\|_{L^p}\le C_p N^{-3} u^2(1+|u|^8),
\qquad |u|\le a\sqrt N ,
\tag{3}
$$
using the constant $a$ of [the short-time calculation](local-law.md). Both $\mathbb E R$ and $\mathbb E\nabla R$ vanish. The latter follows by changing the sign of any one Majorana and the corresponding Gaussian coefficients, using the full trace. Each coordinate changes sign under some such transformation. The rotation proof of the Gaussian $L^p$ Poincaré inequality in [the shell note](shell.md) gives
$$
\|R\|_{L^p}\le C_p\big\|\,\|\nabla^2 R\|_{\rm HS}\,\big\|_{L^p}.
$$
Apply the first-derivative bound twice, the second time to a vector. The $L^p$ norm of the image of a standard Gaussian vector by a fixed linear map is bounded by $C_p$ times its Hilbert–Schmidt norm by the triangle inequality in $L^{p/2}$ on the sum of squared coordinates.

By differentiation under the trace, the Hessian has entries
$$
-\frac{u^2}{M}\left(\tau Q_e\int_0^1 e^{isuH_N}Q_l e^{i(1-s)uH_N}\,ds
-e^{-u^2/2}\delta_{el}\right).
\tag{4}
$$
For each $l$, replacing the integral by the average of its two endpoint values incurs normalized Hilbert–Schmidt error at most
$C u^2\|\operatorname{ad}_{H_N}^2 Q_l\|_{2,\tau}$ by the trapezoidal rule in this Hilbert space. This last norm is $O_p(N^{-1})$ in each fixed $L^p$ norm. Its second moment is a fourth commutator moment bounded by [the fixed-grade estimate](transfer.md), (2), after rescaling time back to $H_N$. Each Clifford coefficient of the double commutator is a Gaussian polynomial of degree at most two, so Gaussian hypercontractivity and the $L^{p/2}$ triangle inequality give the fixed moments. By Bessel in $e$ and then summation in $l$, the Hessian error in (4) costs $O_p(u^4/(N\sqrt M))$.

After the replacement the trace is $\tau (Q_e Q_l+Q_l Q_e)U/2$. The diagonal contributes $F_N-e^{-u^2/2}$ after subtraction. Its $L^p$ norm is at most $C_p N^{-1}(1+|u|^8)$ by (3) of [the short-time calculation](local-law.md) and Gaussian concentration with Lipschitz constant $|u|/\sqrt M$. This costs at most $C_p u^2 N^{-3}(1+|u|^8)$ in the Hessian norm.

Off the diagonal only intersections of size zero or two survive. Their products are up to sign single monomials of grade eight or four. Each eight-set has $O(1)$ representations and each four-set $O(N^2)$, since the latter requires a common pair and a partition of the remaining four sites. Thus the sum of absolute squares of all off-diagonal trace entries before the prefactor in (4) is at most $C N^2\tau U^*U=C N^2$ by Bessel. This costs $O(u^2 N/M)$ in the Hessian norm, proving (3).

## Fourier estimate

The cumulant proof in [the earlier local law](local-law.md) shows that the logarithm of $\mathbb EF_N$ on $|u|\le L=C_{A_0}\sqrt{\log N}$ equals
$$
-u^2/2+\kappa_4(iu)^4/24+\kappa_6(iu)^6/720+O(N^{-3}|u|^8).
$$
Indeed $\kappa_{2j}/(2j)!$ is bounded by $C^j N^{1-j}$ for $j\ge2$. Expanding the exponential through order $N^{-2}$ gives the displayed deterministic terms in $\widehat g$ with error bounded by $C N^{-3}(|u|^8+|u|^{12})e^{-u^2/4}$ on this interval. The remaining term in $\widehat g$ is precisely the fluctuation subtracted in $R$. Minkowski with (3), then Markov with a sufficiently high fixed moment, gives the first estimate of (1) on $[-L,L]$. Logarithmic factors are absorbed by decreasing $\epsilon$ first.

For $L\le |u|\le a\sqrt N$, use $\mathbb E|F_N(u)|^2\le e^{-u^2/2}$ from the same short-time calculation. For $a\sqrt N\le |u|\le T$ use [the escape estimate](escape.md) with $t_0=a$ and the identity mark. Their integrated tails are smaller than the required inverse power in expectation when $C_{A_0}$ is sufficiently large. Markov proves the needed probability bound. The Gaussian derivatives have negligible tails as well, since $|S-1|\le C_{A_0}\sqrt{\log N}/N^2$ with the stated probability by the chi-square bound. This completes the first line of (1).

## Smoothing and the regulator

For precision, the comparison in (1) allows a signed profile. Use a nonnegative Schwartz function $\phi$ of integral one with Fourier support in $[-1,1]$, positive on $[-1,1]$ in the spatial variable. One can square a sufficiently slowly varying real band-limited Schwartz function and normalize. Write $\phi_T(v)=T\phi(Tv)$. The first estimate in (1) shows that $\phi_T*\nu_N$ and $\phi_T*g$ differ uniformly by $O(N^{-3+\epsilon})$ and the same holds for their cumulative integrals by Fourier division by $iu$ (both have equal mass). Since $g$ is bounded, the first estimate and positivity of the smoothing kernel give $\nu_N(I)\le C/T$ on intervals of length $1/T$. The same holds with $|g|$ in place of $\nu_N$. By summing these interval bounds, removing the smoothing changes each cumulative integral by $O(1/T)$ since $\phi$ has finite first absolute moment. Use $\epsilon<1/2$ to get the second line of (1).

For the Stieltjes estimate use the smooth cutoff on $[0,T]$ and the complementary kernel bound proved at the end of [the earlier local law](local-law.md). The same length-$1/T$ mass bounds justify the identical tail sum, and the first line of (1) controls the main integral. This proves (1) and (2), using uniform convergence of the Gaussian's Poisson extension to its boundary values and the vanishing higher derivative coefficients. Expectations follow by the deterministic bounds $1/h,1/y$ and arbitrary failure powers. The order of limits remains different from that of the canonical $c_N$.
