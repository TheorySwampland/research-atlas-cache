# The first odd fluctuation of the central counting function

This note determines a coherent random displacement of the center with accuracy finer than the width of the smoothing kernel. The displacement is defined by a smoothed counting function. No assertion about a particular central ordered eigenvalue, or about conditioning on the displacement at mean spacing, is required.

## A uniform fluctuation formula

Use the [original positive spectrum](../../problem.md), the normalized empirical measure $\nu_N$, $M=\binom N4$, $S=\tau H^2$, and put
$$
C=\tau H^3,\qquad
g_1=\rho+\frac{\kappa_4}{24}\rho^{(4)},\qquad
r_1(x)=-\tfrac12 (x g_1(x))'.
$$
Here $\rho$ is standard Gaussian density and $\kappa_4$ is from [the scalar law](endpoint.md). Use $F_N(u)=\tau e^{iuH}$ with the full normalized trace, identical to that of the positive block. For the random signed measure
$$
\omega_N=\nu_N-\mathbb E\nu_N-(S-1)r_1(x)\,dx+
\frac C6 \rho'''(x)\,dx
$$
and $T=c_0N^{5/2}$ as in [the escape theorem](escape.md), taking $c_0$ sufficiently small, we have
$$
\int_{-T}^T (1+|u|^{-1})|\widehat\omega_N(u)|\,du
\le N^{-4+\epsilon}
\tag{1}
$$
with probability at least $1-N^{-A}$ for each fixed $A,\epsilon>0$. The sign convention is $\widehat f(u)=\int e^{iux}f(x)\,dx$.

To prove this, write $\phi(u)=\mathbb EF_N(u)$ and project in Gaussian chaos at frequencies $|u|\le L=C_A\sqrt{\log N}$. Sign changes of the generators force the symmetric difference of the quartets in any surviving chaos monomial to be empty.

* The degree-one component is zero. The degree-two component is proportional to $S-1$ by relabeling. Since $\mathbb E(S-1)^2=2/M$ and Gaussian integration by parts gives $\mathbb E[(S-1) F_N(u)]=u\phi'(u)/M$, the multiplier is $u\phi'(u)/2$. By the convergent cumulant series of [the short-time proof](local-law.md), on this interval
$$
|u\phi'(u)-u\widehat g_1'(u)|
\le C N^{-2} |u|^2(1+|u|^{10}) .
$$
Indeed differentiate the logarithmic series with coefficients bounded by $C^j N^{1-j}$ at order $2j$, and expand its exponential to first order in $\kappa_4$. Also $\widehat r_1=u\widehat g_1'/2$.
* At degree three the only surviving monomials have three distinct quartets, each pair intersecting in two sites, with empty total symmetric difference. Their matrices commute pairwise and their triple product is a signed identity. As in [the grade computation](grade.md), relabeling shows that the entire component is a scalar multiple of $C$. The coefficient of one fixed triple is the expectation of its mixed derivative, since the variables are distinct. The scalar multiplier of $C$ is
$$
\frac{(iu)^3}{6}\left(e^{-u^2/2}+O\left(N^{-1}(1+|u|^8)\right)\right).
\tag{2}
$$
To verify the order of the error, the differentiated trace is $(iu)^3 M^{-3/2}$ times the simplex and permutation average of the three marked products with exponential factors between them. Move all marked products to one side using the exact sign conjugations. This leaves the sign times the trace of at most four exponentials $e^{iu t_j(H+D_j)}$, where $\sum t_j=1$, $t_j\ge0$, and $D_j$ is $-2$ times the part of $H$ on quartets meeting a fixed bounded set oddly. In particular $\mathbb E\tau D_j^2=O(N^{-1})$. Introduce a common scalar factor $\theta$ multiplying all $D_j$ and expand this trace through first order at $\theta=0$. The second derivative is bounded in expectation by $C u^2/N$ by Duhamel, unitarity and Cauchy–Schwarz on the two insertions. The first derivative after expectation is $iu\sum_j t_j\mathbb E\tau D_j e^{iuH}$. For each $D_j$ its expectation in this pairing is $-2$ times the corresponding fraction of quartets times $\mathbb E\tau H e^{iuH}$, by permutation symmetry. Thus it costs $O(|u|/N)$ after the factor $iu$. The degree-three coefficient of $C$ for this triple is six times its sign times $M^{-3/2}$. Use the short-time mean estimate to obtain (2).
* The remainder after degree three has fixed $L^p$ norm at most $C_p |u|^4 N^{-4}$. Indeed the squared Euclidean norm of the fourth derivative of $F_N$ is at most $|u|^8\|\mathcal S_4\|_{4,\tau\otimes\tau}^4$ by the two-copy Duhamel–Hölder argument of [the grade note](grade.md), (4)–(5), now without a mark. Use its iterated Gaussian Poincaré bound on the remainder.

The fixed $L^p$ sizes of $S-1,C$ are $O_p(N^{-2}),O_p(N^{-3})$ by the Gaussian moments and [the quartic projection bounds](grade.md). This gives (1) through $L$ by Minkowski and sufficiently high moments. On the complement through $T$ use [the Fourier tails](endpoint.md) with any desired inverse power. This proves (1). The same proof by integration against $\widehat\omega_N(u)/u$ applies to the cumulative function of a smooth spectral measure.

## A Gaussian displacement and its normalization

Let $\varphi$ be an even nonnegative Schwartz density with Fourier support in $[-1,1]$. Use $\varphi_h(x)=h^{-1}\varphi(x/h)$, and let $m_h$ be the median of $\nu_N*\varphi_h$. This measure has continuous density, and every interval has positive mass by analyticity and nonvanishing of $\varphi$. For every deterministic $h\to0$ with $h\ge1/T$,
$$
m_h=-C/6+o_{\mathbb P}(N^{-3}),\qquad
\left(N^2(S-1),\,N^3 m_h\right)
\ \Longrightarrow\
\mathcal N\!\left(0,\begin{pmatrix}48&0\\0&288\end{pmatrix}\right).
\tag{3}
$$
In fact the centered count at zero of the smoothed law is
$$
(\nu_N*\varphi_h)((-\infty,0])-\tfrac12
=-\tfrac C6(\rho''*\varphi_h)(0)+O(N^{-4+\epsilon})
$$
with the probability of (1). The base measure and $r_1$ are even, with respective mass one and zero. Fourier inversion of (1) controls the remaining primitive. The density at energies tending to zero tends uniformly to $\rho(0)$ by [the endpoint law](endpoint.md) using its integral bound. The smoothed median tends to zero since the density tends uniformly to $\rho$ in a fixed neighborhood of zero and the centered count there tends to zero. Apply the mean value theorem and $\rho''(0)=-\rho(0)$.

For completeness the central limit calculation can be obtained directly from the two homogeneous Gaussian chaoses. Their variances are
$$
\mathbb E(S-1)^2=2/M,\qquad
\mathbb E C^2=6\ell/M^2,\qquad \ell=6\binom{N-4}2 .
$$
The second formula counts the six orderings of every admissible triple against each of $M\ell$ ordered triples. With $V_1=N^2(S-1)$ and $V_2=N^3 C$ the covariance matrix tends to $\operatorname{diag}(48,10368)$. Moreover
$$
\frac{\|\nabla V_1\|^2}{2}=\frac{2N^4}{M} S,\qquad
\frac{\|\nabla V_2\|^2}{3}=\frac{3N^6}{M}\|\Pi_4 H^2\|_2^2,\qquad
\nabla V_1\cdot\nabla V_2=\frac{6N^5}{M} C .
$$
Here $\|\cdot\|_2$ is normalized Hilbert–Schmidt norm. By [the last section of the grade note](grade.md) these three quantities converge in $L^1$ to $48,10368,0$. If $d_1=2,d_2=3$, Gaussian integration by parts against the Ornstein–Uhlenbeck eigenfunctions $V_j$ gives
$$
\mathbb E V_j e^{i t\cdot V}
=\frac i{d_j}\sum_l t_l\,\mathbb E\big[(\nabla V_j\cdot\nabla V_l)e^{it\cdot V}\big],
$$
where the exponential is inside the expectation on the right. Along each radial segment in $t$ the characteristic function consequently solves the limiting Gaussian first-order equation up to an error uniformly tending to zero. This proves the joint normal limit. Dividing the second component by $-6$ gives (3).

The random displacement in (3) is smaller than any permitted smoothing width. The estimate does not place an actual level within $o(N^{-3})$ of a given deterministic position. Its relevance to microscopic unfolding is that the first odd coherent translation is detected, with its variance, before examining the much finer residual fluctuations.

## A growing chaos cutoff for the marked trace

There is a useful upgrade which avoids having to enumerate the coherent polynomials at higher orders. Let $\mathscr P_{<k}$ denote projection onto Gaussian polynomials of total chaos degree less than $k$ in $J$, and let $A$ be any deterministic contraction. We have
$$
\left\|(1-\mathscr P_{<k})\tau(Ae^{iuH})\right\|_{L^2}
\le \min\left(1,\left(\frac{C|u|\sqrt{k}}{N}\right)^k\right)
\qquad(k\ge1).
\tag{4}
$$
For any $k$ the sum of squared absolute values of all ordered $k$-th derivatives is bounded by
$$
|u|^{2k}\,\|\mathcal S_4\|_{k,\tau\otimes\tau}^k
\le |u|^{2k} \left(C k^2/N^2\right)^k .
$$
This is the same two-copy Hölder inequality with $A\otimes\overline A$ in operator norm, using the all-order Boolean bound $(k-1)^2/\sqrt M$ for $k\ge2$ and Cauchy–Schwarz for $k=1$. Orthogonality of multivariate Hermite polynomials shows that the integrated derivative sum dominates $k!$ times the squared tail, since chaos $l\ge k$ contributes with factor $(l)_k$. This can also be seen by projecting each derivative on finitely many Hermite degrees and applying Gaussian integration by parts before increasing the cutoff. The factorial bound proves (4).

For $A=I$, throughout the interval $[-T,T]$, (4) implies
$$
\left\|\int_{-T}^T(1+|u|^{-1})
\left|(1-\mathscr P_{<k})F_N(u)\right|\,du\right\|_{L^2}
\le C e^{-c N^{1/4}},
\qquad k=\lceil N^{1/4}\rceil .
\tag{5}
$$
On $|u|\le N^{1/8}$ integrate (4), retaining the vanishing power at zero. Outside use the short-time Gaussian second-moment bound up to $a\sqrt N$ and [the escape estimate](escape.md) thereafter, by contractivity of orthogonal projection onto the tail. The same conclusion holds for any fixed Clifford monomial with the short-time bound (9) of [the grade note](grade.md), reducing the fixed multiple in $T$ if needed. In particular the smoothed central count used in (3) is exponentially well approximated in $L^2$ by its projection on this growing chaos space. No estimate in (5) suppresses the high frequencies of a sharp microscopic counting test beyond the cutoff $T$.
