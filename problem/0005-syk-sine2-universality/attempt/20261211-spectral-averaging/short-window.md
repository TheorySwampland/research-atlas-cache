# Polynomially narrow windows

Combine [the overlap calculation](overlap.md) with the [Stieltjes derivative estimate](fluctuation.md). Write $m_N$ for the normalized positive-parity transform in the original Hamiltonian units. Throughout this note $y=\eta/\sqrt N$, with $N^{-2}\le\eta\le1$.

## Result

* For $N^{-5/2}\le y\le N^{-1/2}$, $\mathbb E\,\Im m_N(E+iy)\le C$ and $\|m_N(E+iy)-\mathbb E m_N(E+iy)\|_2\le C/(N^{7/4} y)$.
* The fluctuation bound holds with any fixed $L^p$ norm and constant $C_p$ for $N^{-2}\le y\le N^{-1/2}$. It is small when $N^{7/4}y\to\infty$.
* For every fixed $A>0$, with probability at least $1-N^{-A}$ at large $N$, every interval $I$ of length at least $N^{-2}\sqrt{\log N}$ has
    $$
    \#\{j:\lambda_j\in I\}\le C_A D|I|.
    \tag{1}
    $$
    For the expectation of this count the same conclusion holds for all $|I|\ge N^{-5/2}$ with an absolute constant.

All these bounds are upper bounds. No convergence to a specified density on these narrower scales is assumed.

## Notation and fixed moments

Let $U=\Im m_N(E+iy)$, $W=\sqrt N\,\tau(T^2L)^2$ as before. Define

$$
q=N^{-5/4}\eta^{-1}=(N^{7/4}y)^{-1},
\qquad b=N^{-7/4}\eta^{-1},
\qquad b q=N^{-4} y^{-2}.
$$

The previous computations give $\mathbb E(U+W)\le C$ and

$$
\|\nabla m_N\|\le C q\sqrt W,\qquad
\mathbb E F W\le C\mathbb E F U+C b\,\mathbb E(\sqrt U+\sqrt W)\|\nabla F\| .
\tag{2}
$$

Gaussian Poincaré proves the second moment assertion on the full range. To repeat the [fixed moment induction](fluctuation.md), take $R$ to be either real component of $(m_N-\mathbb E m_N)/q$. For $F=(1+R^2)^{j/2}$, $j$ fixed, the derivative contribution in (2) is bounded by $C_j b\,\mathbb E F (U+W)$. For $y\ge N^{-2}$ one has $b\le N^{-1/4}$. Hence $\mathbb E F W\le C_j'\mathbb E F U$. Below we prove bounded moments of $U$ at these heights. Then (5) of [the fluctuation note](fluctuation.md) applies to both real components, with Hölder's inequality using the moments of $U$. This does not require $q\le1$.

## A pathwise localization estimate

For fixed $E$ and $y$ in the full range we have

$$
U^2\le C(1+W)
\tag{3}
$$

except on an event of probability at most $C e^{-c N^\delta}$, with absolute $\delta>0$. To check this, first observe that all unit intervals in the $B=\sqrt N H_N$ variable have empirical mass $O(N^{-1/2})$ outside such an event. It suffices to test the Stieltjes transform at height $1/\sqrt N$ in $H_N$ units. Its expected imaginary part is bounded as above, and the Lipschitz constant in $J$ is at most $C N/\sqrt M\le C'/N$ by differentiating the trace and applying Bessel. Gaussian concentration at centers on the unit lattice in the $B$ variable within $[-N^4,N^4]$ suffices. The complement has negligible probability of containing spectrum by $\|H_N\|\le\|J\|$.

Next $\tau|\mathcal V-32I|^4\le N^{-3}$ outside such an event, where $\mathcal V$ is the row variance operator. Indeed this nonnegative Gaussian polynomial $P$ has degree at most eight, and $\mathbb E P=O(N^{-4})$ by (8) of [the overlap note](overlap.md). Gaussian polynomial hypercontractivity gives $\|P\|_p\le(p-1)^4\|P\|_2$ for $p\ge2$. Interpolating $\|P\|_2\le\|P\|_1^{1/3}\|P\|_4^{2/3}$ and using this estimate at $p=4$ yields $\|P\|_2\le C\|P\|_1$. Taking $p=\lfloor N^{1/8}\rfloor$ proves the tail bound.

On the intersection repeat the previous localization pointwise. With $L_0=L\mathbf1_{\{|B-x|\le1\}}$, $P_R=\mathbf1_{\{|B-x|\le R\}}$, $x=\sqrt N E$, we have

$$
\begin{aligned}
\tau(L-L_0)&\le C\eta/\sqrt N,\\
\tau(I-P_R) T^2 L_0
&\le \frac4{R^2}(32l+N^{-3/4}l^{3/4}\eta^{-1/4}),\\
\tau P_R T^2 L_0&\le C_R \sqrt W/\sqrt N .
\end{aligned}
$$

The mixed term in the second line is bounded, before the prefactor, by $l+C N^{-3}/\eta\le l+C/N$. Multiplying by $\sqrt N$ and absorbing for fixed large $R$ proves (3).

## Growing moment order

Let $j\ge1$ be an integer at most $C_0\log N$ for any fixed $C_0$. Choose $K=1+C_1 j b q$ with $C_1$ a sufficiently large absolute constant. For $F=(K+U)^j$, (2) gives

$$
\mathbb E F W\le C\mathbb E F U+
\frac{C j b q}{K}\mathbb E F(U+W).
$$

Thus $\mathbb E F W\le C'\mathbb E F U$ with an absolute constant. Write $X=K+U$. In the entire range $U\le \sqrt N/\eta$, $W\le \sqrt N/\eta^2$ and $K$ is polynomially bounded. The exceptional set in (3) therefore costs $o(1)$ even with the growing power. Using (3) and (2) gives

$$
\mathbb E X^{j+2}\le C K^2\mathbb E X^j+C\mathbb E X^{j+1}+o(1).
$$

By Hölder,

$$
\|U\|_{j+2}\le C(1+j b q)=C\left(1+\frac{j}{N^4 y^2}\right).
\tag{4}
$$

This proves the fixed-moment input needed above. At $y=N^{-2}\sqrt{\log N}$ take $j=\lceil\log N\rceil$. The right side of (4) is bounded uniformly. Markov's inequality at a sufficiently large constant $C_A$ gives failure probability at most $N^{-A-10}$. Apply this at the lattice of mesh $y$ in $[-2N^3,2N^3]$. The Poisson kernel at a nearby lattice point bounds interval counts of length $y$, since every point of such an interval lies within $y$ of that lattice point. The spectral norm bound and a covering by intervals of length $y$ prove (1). For expected counts use $\mathbb E U\le C$ at height $N^{-5/2}$ and the same deterministic kernel comparison.

These arguments stop at polynomial widths. In particular the term $K_4=\tau L S_4L/\eta$ in (6) of [the overlap note](overlap.md) still carries an inverse regulator. The signed identities supply no uniform bound at fixed $N$ as $y\downarrow0$.
