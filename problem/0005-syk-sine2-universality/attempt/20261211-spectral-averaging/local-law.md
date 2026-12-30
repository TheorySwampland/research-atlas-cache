# A mesoscopic law below the transfer width

For the exact [quartic block](source.md), let $\nu_N=D^{-1}\sum_i\delta_{\lambda_i}$, $\widehat\nu_N(u)=F_N(u)=\tau_+ e^{iuH_N}$, and $m_N(z)=\int(x-z)^{-1}\nu_N(dx)$. Write $\rho$ for the standard Gaussian density. Set

$$
\alpha=\frac{4\binom{N-4}3+4\binom{N-4}1}{\binom N4},
\qquad g_N=\rho-\frac{\alpha}{12}\rho^{(4)},\qquad
T=c\sqrt N\log N
$$

with $c>0$ as in [the real-time theorem](form-factor.md). The function $g_N$ is a signed approximation. Use $m_{g_N}$ for its Stieltjes transform.

## Theorem

For every fixed $A>0$, with probability at least $1-N^{-A}$ for large $N$, simultaneously,

$$
\begin{aligned}
\int_{-T}^T |F_N(u)-\widehat g_N(u)|\,du
&\le C_A N^{-2}(\log N)^{3/2},\\
\sup_E|\nu_N((-\infty,E])-\Phi_{\rm G}(E)|&\le C_A/T,\\
\sup_E |m_N(E+i\eta)-m_{g_N}(E+i\eta)|
&\le C_A (N^{-2}(\log N)^{3/2}+e^{-\eta T/4}),\qquad \eta T\ge1 .
\end{aligned}
\tag{1}
$$

Here $\Phi_{\rm G}$ is the standard Gaussian distribution function. In particular the sharp interval count has the Gaussian limit with error $o(Dh)$ for all intervals of length $h$ whenever $h\sqrt N\log N\to\infty$. This includes $h=o(N^{-1/2})$, below the fixed-grade transfer width. For each bounded energy, the smoothed density $\pi^{-1}\Im m_N(E+i\eta)$ approaches $\rho(E)$ when $\eta\downarrow0$ and $\eta\sqrt N\log N\to\infty$. The estimates also apply to expectations, since outside the event one may use $|F_N|\le1$ and $|m_N|\le1/\eta$ and choose $A$ larger.

We prove this using the long-time bound from [the form factor note](form-factor.md) and the following short-time estimate. The short-time calculation extends the [single-trace cumulant bound](https://github.com/TheorySwampland/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/work/growing-order-control.md) to the second moment without assuming independence of the two traces.

## Two copies and a connected bound

The two parity spectra agree for every sample. Indeed the antiunitary $T_0$ constructed as the product of all odd Majoranas followed by conjugation in [the real structure calculation](size26.md) works for every $N=8k+2$. It commutes with $H_N$ and exchanges the two sectors. Thus $F_N(u)$ is also the normalized full trace. With $\tau$ the full trace normalized to one, the two functions $\mathbb E F_N(u)$ and $\mathbb E|F_N(u)|^2$ on the real line are characteristic functions of the averaged spectral laws of

$$
M^{-1/2}\sum_A J_A R_A,\qquad
R_A=Q_A\quad\text{or}\quad R_A=Q_A\otimes I-I\otimes Q_A ,
$$

with traces $\tau$ or $\tau^{\otimes2}$. Both have $\|R_A\|_{\rm op}\le2$. Products supported in disjoint sets of Majorana indices commute and their normalized traces factorize. To see factorization expand separately in each copy. A nonempty monomial has full trace zero, and disjoint supports cannot cancel each other.

Let $\kappa_{2m}$ denote the classical cumulant of either averaged law and $\theta$ the probability that two independent uniform quartets intersect. For $m\ge2$,

$$
|\kappa_{2m}|\le(2m-1)!!\,4^m 2^{m-1} m^{m-2}\theta^{m-1},
\qquad\theta\le16/N.
\tag{2}
$$

Fix a Wick pairing of $2m$ positions, with one independent quartet sampled for each chord. The partition formula for the cumulant now sums over partitions $\pi$ of the $m$ chords. In fact a partition of positions can contribute this pairing only when every pair lies in a block. For each block take the normalized trace of its ordered subword. Write $G$ for the graph of intersections of the chord labels. Within a block the trace factors over the connected components of its induced graph. Refining each block accordingly gives a partition $\sigma$ into connected sets. The trace product for each refinement has absolute value at most $4^m$.

For fixed $\sigma$, all coarsenings yielding it group the vertices of the simple quotient $G/\sigma$ into independent sets. Thus the sum of their coefficients $(-1)^{|\pi|-1}(|\pi|-1)!$ equals the coefficient of $z$ in the chromatic polynomial of that quotient, by counting proper colorings in falling factorials. Inclusion-exclusion over edges also expresses this coefficient as the signed sum over connected spanning subgraphs. Its absolute value is bounded by the number of spanning trees. For example, run Kruskal's algorithm in a fixed strict order on each connected subgraph. For each possible tree the subgraphs giving that tree form a Boolean interval, since an extra edge is allowed precisely when it comes after all tree edges on its path. Their signed sum has absolute value at most one.

The sum of these tree bounds over connected partitions $\sigma$ is at most $2^{m-1}$ times the number of spanning trees of $G$. Choose canonically a spanning tree inside each part and a representative original edge of each quotient-tree edge. The resulting tree of $G$ with its inter-part edges marked recovers the partition and quotient tree. Finally each fixed labelled tree occurs in $G$ with probability $\theta^{m-1}$ by summing leaf labels first. Cayley's tree count and the Wick pairing count prove (2).

Both laws are symmetric. Their second cumulants are respectively $1$ and $2$. For the first law the fourth moment is $2+(1-2\alpha)$ by the three pairings and the sign of a crossing, so $\kappa_4=-2\alpha$. By (2), $|\kappa_{2m}|/(2m)!\le C^m N^{1-m}$, for an absolute $C$. The moment generating functions are entire by the finite Gaussian operator bound, and the exponential of the convergent cumulant series agrees with them near zero, hence on the whole disk of convergence. For small enough absolute $a>0$ this gives

$$
\mathbb E|F_N(u)|^2\le e^{-u^2/2},\qquad
|\mathbb EF_N(u)-\widehat g_N(u)|
\le C N^{-2}(u^6+u^8)e^{-u^2/4},\qquad |u|\le a\sqrt N .
\tag{3}
$$

For the second estimate the exponent is $-u^2/2-\alpha u^4/12+O(N^{-2}u^6)$ and the sum of all terms of order at least four has magnitude at most $u^2/4$. Expanding the exponential to first order in the quartic gives (3).

## Fourier control on the full interval

Choose $L=C_A'\sqrt{\log N}$. By (3) and the [long-time bound](form-factor.md), the expected integral of $|F_N|$ from $L$ to $T$ is $O(N^{-A-5})$ if $C_A'$ is large enough. The same estimate holds for $|\widehat g_N|$. Markov's inequality controls this tail with sufficient probability.

For $|u|\le L$ the real and imaginary parts of $F_N(u)$ are Lipschitz functions of $J$ with constant at most $|u|/\sqrt M$. Differentiate the traced exponential and use Bessel's inequality for the orthonormal quartics. Gaussian concentration on a mesh of spacing $N^{-5}$ and the bound $|F_N'|\le\|J\|/\sqrt M$ in the frequency variable give, with failure probability at most $N^{-A}/2$ after adjusting constants,

$$
|F_N(u)-\mathbb EF_N(u)|
\le C_A\left(\frac{|u|\sqrt{\log N}}{\sqrt M}+N^{-5}\right),\qquad |u|\le L .
$$

Here the frequency derivative is at most two except on a set of probability $e^{-cM}$, and its expectation is at most one. Integrating, using (3) and symmetry, proves the first line of (1).

The same estimates with a factor $1/|u|$ and with $\rho$ in place of $g_N$ give

$$
\int_{-T}^T\left|\frac{F_N(u)-e^{-u^2/2}}{u}\right|du
=O_A(N^{-1}).
$$

For $|u|\le N^{-5}$ use the frequency derivative instead of the mesh error. The integrated quartic correction costs $O(\alpha)$. The usual Esseen smoothing inequality against the Gaussian density gives the second line of (1).

## Resolvent including the Fourier tail

Take a smooth $\chi$ on the positive axis equal to one up to $1/2$ and zero from $1$ on, with values in $[0,1]$. In the Fourier representation of the Stieltjes transform the part with $\chi(u/T)$ is controlled by the first line of (1). For the remaining kernel put $b=\eta T\ge1$. Twice integrating by parts gives

$$
\left|T\int_0^\infty e^{-b v} (1-\chi(v)) e^{iTyv}\,dv\right|
\le \frac{C T e^{-b/4}}{1+T^2 y^2}.
$$

Indeed the integrand before the oscillation and its second derivative have $L^1$ norms bounded by $C(1+b)^2e^{-b/2}$. Every interval of length $T^{-1}$ has $\nu_N$-mass at most $C_A/T$ by (1), and the absolute signed density $|g_N|$ obeys the same bound on such intervals. Sum over unit intervals in $T(x-E)$ to obtain the last line of (1).

The scales in this note do not imply that the fixed-$N$ boundary value $c_N$ is finite. They also leave the mean spacing regime untreated.
