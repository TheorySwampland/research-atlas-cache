# A one-step local transfer law for a growing number of sites

Consider a single conjugation by a uniformly selected monomial of length $j$. No intermediate measurement is made. We prove a local version of [the operator central limit theorem](column.md), with trace norm on an arbitrarily narrow starting shell within the range of our counts. A separate conclusion below bounds the low Clifford grades of **all** matrices supported on a spectral shell.

## Theorem

Use $B=\sqrt N H$, $P_I=\mathbf1_I(B)$, $\bar\tau=\sqrt N\tau$ with full trace normalized to one, and $\|X\|_{s,b}=(\bar\tau|X|^s)^{1/s}$. Let $S_j$ denote the average of conjugations by $j$ distinct Majoranas and $T=S_1$. For $4\le j\le N-4$ put
$$
m=\min(j,N-j),\qquad
a=(1-2j/N)^4,\qquad V=N(1-a^2)\asymp m.
$$
Let $I,J$ be intervals in $B$ units of lengths $N^{-2}\le h,k\le1$ and centers $x,z$, with $x/\sqrt N$ in a fixed compact set. Write $g_s$ for the centered normal density of standard deviation $s$. On events of probability $1-O(N^{-A})$ for any given $A>0$, uniformly for the indicated choices,
$$
\frac1h\|P_I S_j(P_J/k)P_I\|_{1,b}\le C/\sqrt m .
\tag{1}
$$
The upper bound holds without the condition on $x$. If $m\to\infty$, $kN^2\to\infty$,
$$
\boxed{\quad
\frac1h\left\|P_I\left(S_j(P_J/k)-g_{\sqrt V}(z-a x)\,I_{\rm op}\right)P_I\right\|_{1,b}
=o(m^{-1/2}).
\quad}
\tag{2}
$$
As usual, uniform little-oh is for arbitrary prescribed lower bounds on the diverging quantities. When the terminal test $P_J/k$ is smoothed by the kernel of [the two-endpoint proof](resolution.md) on scale $N^{-2}$, the conclusion does not need $kN^2\to\infty$. The upper and lower ends of the allowed interval lengths correspond to $N^{-1/2}$ and $N^{-5/2}$ in the original energy. For even $j$ the result also holds on the positive block with its own normalization. In particular averaging over an initial interval of length $h\ge C_*N^{-2}$, one may take absolute errors **inside** the average over any orthonormal basis of the interval, by [the lower counts](tilt.md).

Write $\Pi_{[q]}$ for projection to grades at distance $\le q$ from either end of $[0,N]$. For some $\delta>0$, simultaneously for $0\le q\le\delta N$ and every contraction $W=P_I W P_I$, with $x$ unrestricted,
$$
\boxed{\quad
\|\Pi_{[q]}(W/h)\|_{2,b}^2\le C\sqrt{(q+1)/N}.
\quad}
\tag{3}
$$
All constants may depend on $A$. This is a bound on a whole Euclidean space of projections, with no dimension loss. Its order as $q\to\infty$, $q=o(N)$ is attained for $W=P_I$ in the bulk as shown in [the calculation of the projection profile](profile.md).

## Uniform Fourier tails

Choose a small fixed $t_0>0$ valid in the short-time argument of [the band theorem](band.md) and $0<c_0<\pi\rho_4(0)/6$. On our events for all $0\le q\le\delta N$ and $R\ge0$,
$$
\int_{R\le |u|\le c_0 N^{5/2}}
\|\Pi_{[q]}e^{iuH}\|_2\,du
\le C_A e^{C q-c_A R^2}+C e^{-b\sqrt N}.
\tag{4}
$$
Here the norm uses $\tau$, and the exponentially small remainder accounts for $|u|\ge t_0\sqrt N$ by (1) there. For $|u|\le t_0\sqrt N$ the expectation bound in (8) there is $C e^{Cq-c u^2}$, with the negligible high-grade term absorbed by decreasing $c$. For integer $R\ge C'_A\sqrt{\log N}$ up to $t_0\sqrt N$, integrate and apply Markov's inequality, reducing $c$ and using a union bound. On $|u|\le C'_A\sqrt{\log N}$ the integrand is at most its expectation plus $C_A N^{-2}\log N$ simultaneously by the Lipschitz estimate in the same proof, allowing all $N$ choices of grade cutoff in the mesh. The integrated additive error there is absorbed by $e^{-c_A R^2}$ by a further decrease in $c_A$. Integer cutoffs imply the real cutoffs by monotonicity and adjustment of constants. This proves (4). Consequently the full integral from zero is $O_A(\sqrt{q+1})$ by splitting at $C_A''\sqrt{q+1}$ and using the bound one before that.

Consider $F(B)$ for $\|\widehat F\|_\infty\le C$ supported on $|t|\le c_0 N^2$ in $B$ units. Then
$$
\|\Pi_{[q]} F(B)\|_{2,b}\le C_A ((q+1)/N)^{1/4}.
\tag{5}
$$
Indeed cut off the inverse Fourier integral smoothly at $t$ of order $L=C_A''\sqrt{(q+1)/N}$ with a plateau through $L$. For the omitted part (4) costs $O(N^{-1/4})$ since $u=\sqrt N t$ and the change of trace contributes $N^{1/4}$. The retained part $G$ has Fourier support on $|t|\le2L$ and $\int |G(y)|^2dy\le C L$. For every such band-limited function with this support we have
$$
\bar\tau |G(B)|^2\le C\int |G(y)|^2dy .
$$
To see it, reproduce $G$ by convolution with a Schwartz kernel with transform one on the support and fixed larger compact support, since $L$ is bounded. Cauchy–Schwarz in that convolution and the uniform bound on $\bar\tau$ counts of all unit intervals give the estimate by summing the rapidly decreasing kernel. This proves (5). We use continuous representatives throughout.

## Sharp intervals and arbitrary starting matrices

Write $a_I=\mathbf1_I/h$, $\sigma=N^{-2}$, and choose $\phi_\sigma$ as in [the endpoint comparison](resolution.md), with transform supported on $|t|\le c_0N^2$ and $\phi(0)>0$. The function $F_I=a_I*\phi_\sigma$ dominates $c a_I$ everywhere since $h\ge\sigma$. Besides (5) we have
$$
\|T^2 F_I(B)\|_{2,b}\le C,\qquad
\|F_I(B)\|_{2,b}\le C h^{-1/2}.
\tag{6}
$$
These follow by averaging the corresponding sharp estimates over translations. The sharp ones are [the tilted estimate](tilt.md) using a Poisson majorant and the upper count. More generally the bounds (5)–(6) persist for a mixture of such functions over translations with bounded total variation.

The modulus of the multiplier of $T$ on grade $p$ is $t_p=1-2d_p/N$ with $d_p=\min(p,N-p)$. For integers $2\le s\le N$, (5)–(6) imply
$$
\|T^s F_I(B)\|_{2,b}^2\le C/\sqrt s .
\tag{7}
$$
Indeed on $d_p>\delta N$ use $t_p^{2s}\le e^{-c(s-2)}t_p^4$. On $d_p\le\delta N$ group by $n N/s\le d_p<(n+1)N/s$, $n=0,1,\ldots$. The multiplier is bounded by $e^{-4n}$ in the squared norm, and the cumulative mass to this upper endpoint, truncated at $\delta N$, is bounded by $C\sqrt{(n+1)/s}$ by (5). Sum the bounds.

For a Hermitian contraction $W=P_I W P_I$ use $-C F_I(B)\le W/h\le C F_I(B)$ and apply the positive map $T^s$. The Hilbert norm is monotone for this two-sided comparison since $-D\le X\le D$ implies $\operatorname{Tr}(D-X)(D+X)\ge0$. For general contractions take the real and imaginary parts. Thus (7) holds for $W/h$ as well. Taking $s=\lfloor N/(q+1)\rfloor$, decreasing $\delta$ if necessary, gives $t_p^{2s}\ge c$ on $d_p\le q$ and proves (3). For later use, (6) holds for $W/h$ by the same comparison.

## Bounds on the multipliers

The multiplier of $S_j$ at grade $p$ equals $(-1)^{jp}d_{j,p}$ where
$$
d_{j,p}=\binom Nj^{-1}[z^j](1-z)^p(1+z)^{N-p}.
$$
Only even grades occur in functions of $B$. Replacing $j$ by $N-j$ or $p$ by $N-p$ preserves the absolute value. We use
$$
\begin{aligned}
|d_{j,p}|&\le C e^{-c m d_p/N},\\
|d_{j,p}|&\le C_\delta e^{-c_\delta m}(t_p^4+N^{-2})
\quad(d_p\ge\delta N,\ m\ge4).
\end{aligned}
\tag{8}
$$
For the first assume $1\le j,p\le N/2$. Bound the absolute coefficient by that of $(1+z^2)^p(1+z)^{N-2p}$. Evaluate at $r=j/(N-j)$. The ratio of this evaluation to $(1+r)^N$ is
$(1-2j(N-j)/N^2)^p\le e^{-jp/N}$.
To obtain the coefficient ratio one also multiplies by the ratio of two probabilities of landing at $j$. In the numerator take the sum of a binomial of parameters $N-2p,j/N$ and twice an independent binomial of parameters $p,r^2/(1+r^2)$. In the denominator take a binomial of parameters $N,j/N$. The latter mass is $\ge c/\sqrt j$ by the mode formula and Chebyshev's inequality. If $p\le N/4$, the first binomial in the numerator has maximum mass $\le C/\sqrt j$ by Stirling, so this ratio costs a constant. Otherwise absorb the factor $\sqrt j$ by decreasing the exponential rate. The zero-index cases are immediate.

The coefficient recursion, obtained by differentiating the generating polynomial, is
$$
d_{j,p}=\frac{N-2p}{N-j+1}d_{j-1,p}
-\frac{j-1}{N-j+1}d_{j-2,p}.
$$
For $4\le j\le N/2$ expand until the total decrease is at least four. Each step of size one costs $2t_p$, and each step of size two costs $2j/N$. Use the first bound on the remaining terms, with at most five lost steps. This gives the second line after using $(t_p+\sqrt{j/N})^4\le C(t_p^4+j^2/N^2)$ and absorbing the polynomial in $j$.

## Upper bound and the high-frequency error

Pair $X=W/h$ with $S_j(Y)$ in the $\bar\tau$ inner product. Take $Y=a_J(B)$ or $F_J(B)$, also allowing bounded mixtures of their translations. On each range
$nN/m\le d_p<(n+1)N/m$ restricted to $d_p\le\delta N$, Cauchy–Schwarz and (3), (5) bound the contribution by
$$
C e^{-c n}\sqrt{(n+1)/m}.
\tag{9}
$$
For $d_p>\delta N$ the second bound of (8), (6) and its extension to $X,Y$ give
$$
C e^{-c m}\big(\|T^2 X\|_{2,b}\|T^2Y\|_{2,b}
+N^{-2}\|X\|_{2,b}\|Y\|_{2,b}\big)
\le C e^{-c m}.
\tag{10}
$$
Summing and using trace norm duality proves (1).

For the limit first take $Y=F_J(B)$. Let $\chi$ be smooth even, one on $[-1,1]$ and zero off $[-2,2]$. Split $F_J$ by the low-frequency multiplier $\chi(t\sqrt m/R)$ and its complement for $R$ large but fixed. The high-frequency part $Y_{\rm hi}$ is still a mixture as above with total variation bounded uniformly, since the rescaled convolution kernel has fixed $L^1$ norm. We claim
$$
\limsup_{N\to\infty}\sqrt m\,|\bar\tau X^* S_j(Y_{\rm hi})|
\le C e^{-c_A R^2}
\quad\text{along }m\to\infty .
\tag{11}
$$
Indeed set $q=\lfloor c_1 R^2 N/m\rfloor$, so $q\le\delta N$ eventually. On $d_p\le q$, Fourier inversion and (4) give
$$
\|\Pi_{[q]}Y_{\rm hi}\|_{2,b}
\le C_A N^{-1/4}\big(e^{-c'_A R^2 N/m}+ e^{-b\sqrt N}\big)
$$
by taking $c_1>0$ sufficiently small. Pair with the corresponding part of $X$ of norm at most $C((q+1)/N)^{1/4}$ by (3). On $d_p>q$ sum (9) starting at $n\ge c_1 R^2-1$ and use (10), proving (11).

## The main term

On the low-frequency part $|t|\le2R/\sqrt m$ we use [the operator Gaussian approximation](column.md) at argument $t\sqrt V$. This argument is in a fixed compact set, and the correction $\theta B^2/N^2$ on $I$ is $O(1/N)$. Hence
$$
\left\|P_I\big(S_j(U_t)-e^{iat x-Vt^2/2}I_{\rm op}\big)P_I\right\|_{\rm op}=o(1)
$$
uniformly there, also using $|t|h=o(1)$. The multiplier in the centered Fourier transform of $F_J$ tends uniformly to one on this interval, because $k,\sigma\le1$. The integral of errors after pairing with $X$ is $o_R(1/\sqrt m)$ since $\|X\|_{1,b}\le C$. After extending the Gaussian integral to the full line at cost $C e^{-cR^2}/\sqrt m$, the main term is $(\bar\tau X^*)g_{\sqrt V}(z-a x)$. Let $R\to\infty$ in (11) and use trace norm duality. This proves (2) with smoothed terminal test.

To remove smoothing compare $J$ with a translate by $y$. For $|y|\le1/2$ the change in the unnormalized indicator is bounded by two interval indicators of lengths at least $N^{-2}$ and at most $N^{-2}+|y|$. Apply positivity, (1), and integrate against $\phi_\sigma(y)$. The cost in (2) is at most $C/(kN^2\sqrt m)$ plus an arbitrarily small inverse power from larger translations by rapid decay. This proves the sharp assertion. Either block may be used for the starting projection by extending the test by zero and changing the trace normalization. When $j$ is odd the terminal energies then belong to the opposite block. The $m\to\infty$ requirement in (2) leaves the case $j=4$ with its separate one-step width condition in [the fixed-site law](shell.md).
