# A high-probability counting bound at width $N^{-3/2}$

Let $H_N$ and $D$ have the [Atlas normalization](source.md). For the positive sector put $m_N(\zeta)=D^{-1}\operatorname{Tr}_+(H_N-\zeta)^{-1}$. On the whole range $N^{-3/2}\le y\le N^{-1/2}$ and $E\in\mathbb R$ we have

$$
\boxed{\quad
\mathbb E\,\Im m_N(E+iy)\le C,\qquad
\|m_N(E+iy)-\mathbb E m_N(E+iy)\|_{L^p}
\le \frac{C_p}{N^{7/4} y}
\quad (1\le p<\infty).
\quad}
\tag{1}
$$

Consequently for any $A>0$, with probability at least $1-N^{-A}$ at large $N$,

$$
\#\{j:\lambda_j\in I\}\le C D\,|I|
\qquad\text{simultaneously for every interval } |I|\ge N^{-3/2}.
\tag{2}
$$

The constant $C$ can be chosen independent of $A$. This gives an upper bound and concentration about the actual mean. The Gaussian identification in [the local law](local-law.md) is on larger windows.

## Derivative gain

Use the [positive identity](positive-identity.md) with $z=x+i\eta=\sqrt N(E+iy)$, $G=(B-z)^{-1}$ and $\eta\in[1/N,1]$. Thus $m_N(E+iy)=\sqrt N\,\tau G$ and its imaginary part is $U$. Write

$$
q=\frac{1}{N^{5/4}\eta},\qquad b=\frac{1}{N^{7/4}\eta^{3/2}} .
$$

In this range $b\le q\le N^{-1/4}$. We claim the pathwise estimate

$$
\|\nabla_J m_N(E+iy)\|\le C q\sqrt W,\qquad W=\sqrt N\,\tau (T^2\Im G)^2.
\tag{3}
$$

Indeed the squared norm is $N^2 M^{-1}\sum_A|\tau Q_A G^2|^2$. The quartics are orthonormal and $T^2 Q_A=(1-8/N)^2 Q_A$. By self-adjointness and Bessel, the sum is bounded by $C\|T^2(G^2)\|_2^2$ in normalized Hilbert–Schmidt norm. For either Hermitian part $K$ of $G^2$, functional calculus gives $-\eta^{-1} L\le K\le\eta^{-1} L$ with $L=\Im G$. The same order holds after applying $T^2$. If $-Y\le X\le Y$, then $\operatorname{Tr}X^2\le\operatorname{Tr}Y^2$ by taking the trace of $(Y-X)(Y+X)$. Hence the norm squared is at most $2\eta^{-2}W/\sqrt N$, proving (3).

## Moment argument

Let $X$ be the real or imaginary part of $m_N$ and $R=(X-\mathbb E X)/q$. For a fixed $j\ge0$ take $F=(1+R^2)^{j/2}$. Equation (3) implies $\|\nabla F\|\le C_j F\sqrt W$. By (1) of [the positive identity](positive-identity.md),

$$
\mathbb E F V\le C\mathbb E F U + C_j b\,\mathbb E F\sqrt{U W}.
$$

Since $W\le\sqrt{UV}\le (U+V)/2$ and $b\le N^{-1/4}$, the last term can be absorbed at large $N$. We obtain

$$
\mathbb E(1+R^2)^{j/2} W
\le C_j'\mathbb E (1+R^2)^{j/2} U .
\tag{4}
$$

Gaussian Poincaré and (3) first give $\mathbb E R^2\le C\mathbb E W\le C$. For integers $p\ge2$, apply the same inequality to $R^p$ and use (4):

$$
\mathbb E R^{2p}\le(\mathbb E R^p)^2+C_p\mathbb E U(1+R^2)^{p-1}.
\tag{5}
$$

Take the imaginary part first. Then $U=\mathbb E U+qR\le C+|R|$. Induction in $p$ bounds the first term on the right, and the second is at most $C_p'(1+(\mathbb E|R|^{2p})^{1-1/(2p)})$. This proves boundedness of every fixed moment of $R$ and of $U$. For the real part, use Hölder with $\|U\|_p\le C_p$ to bound the second term by $C_p'(1+(\mathbb E|R|^{2p})^{1-1/p})$ and again induct. This proves (1).

## Uniform windows

On $|E|\le 2N^3$ and the range of $y$ in (1), take a net with mesh $N^{-6}$ including the boundary heights. Both the empirical and mean Stieltjes transforms have first derivatives bounded by $y^{-2}\le N^3$. Moment bounds of arbitrarily high fixed order give uniformly bounded imaginary part on this rectangle with failure probability at most $N^{-A}/2$ for large $N$. They give also a simultaneous fluctuation bound $N^\varepsilon/(N^{7/4}y)$ for every fixed $\varepsilon>0$, by raising the moment order. The probability of $\|H_N\|_{\rm op}>N^3$ is at most $N^{-A}/2$ by $\|H_N\|\le\|J\|$ and the Gaussian tail. Every interval of length $N^{-3/2}$ meeting the spectrum can now be bounded using the Poisson kernel centered at its midpoint at height $N^{-3/2}$. A longer interval is covered by at most $2|I|N^{3/2}$ intervals of the minimum length. This proves (2).

At the smallest height the error in (1) is $O_p(N^{-1/4})$. Neither this estimate nor (2) may be extrapolated to a zero regulator at fixed $N$.
