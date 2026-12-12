# Profile of the Clifford projection of a narrow energy interval

We compute the local kernel obtained by truncating the **matrix** of a spectral density to low Clifford grades. This is a deterministic Fourier projection law. Although a sinc function occurs, the two tests are connected by a projection on matrix space, and this calculation does not determine the correlation function of the eigenvalue point process.

## Result

Continue in the $B=\sqrt N H$ units and full-trace convention of [the growing-site calculation](wide.md). Denote the projections on grade $p$, on $p\le q$ and on $p\ge N-q$ by $\Pi_p,\Pi_{\rm lo},\Pi_{\rm hi}$ respectively. Suppose
$$
q\longrightarrow\infty,\qquad q/N\longrightarrow0,\qquad
s=N/q,\qquad
N^{-2}\le h,k\le1,\qquad kN^2\longrightarrow\infty .
$$
Let $I,J$ have centers $x,z$ and lengths $h,k$, with $x/\sqrt N,z/\sqrt N$ in a fixed compact set. Use
$$
Y=\mathbf1_J(B)/k,\qquad
D_s(y)=\frac{1}{2\pi\sqrt s}\operatorname{sinc}\left(\frac{y}{2\sqrt s}\right),
\qquad \operatorname{sinc}(v)=\frac{\sin v}{v},\quad\operatorname{sinc}(0)=1 .
$$
Thus $D_s$ is the inverse Fourier transform of the indicator of $[-1/(2\sqrt s),1/(2\sqrt s)]$. Write $\rho$ for the standard normal density. For any prescribed diverging lower bounds on $q,s,kN^2$ these estimates hold uniformly with probability $1-O(N^{-A})$ for any given $A>0$:
$$
\boxed{\begin{aligned}
\frac1h\|P_I(\Pi_{\rm lo}Y-D_s(x-z)I_{\rm op})P_I\|_{1,b}
+\frac1h\|P_I(\Pi_{\rm hi}Y)P_I\|_{1,b}
&=o(s^{-1/2}),\\
\|\Pi_{\rm lo}Y-D_s(B-z)\|_{2,b}^2+\|\Pi_{\rm hi}Y\|_{2,b}^2
&=o(s^{-1/2}),\\
\|\Pi_{\rm lo}Y\|_{2,b}^2
&=\frac{\rho(z/\sqrt N)+o(1)}{2\pi\sqrt s}.
\end{aligned}}
\tag{1}
$$
Here $P_I=\mathbf1_I(B)$, $\|X\|_{p,b}^p=\sqrt N\tau |X|^p$. For the positive-sector Clifford truncation take the sum of the two projected bands in (1) and restrict to the sector. Complementary monomials agree on the block up to a phase, so this is exactly truncation in the block basis of [the slow spectrum calculation](chain.md). In particular the first two approximations hold in this convention too, and the last follows in block normalization by the second approximation and equality of the two spectral measures.

## Two Laplace transforms

Take $X=W/h$ where $W$ is any contraction supported on $P_I$ on both sides, and fix a sequence of choices on the events of [the growing-site theorem](wide.md). Denote the inner product by $\langle X,Y\rangle_b=\bar\tau X^*Y$, with $\bar\tau=\sqrt N\tau$. Pass to a subsequence on which
$$
\bar\tau X^*\longrightarrow M_0,\qquad (z-x)/\sqrt s\longrightarrow d\in[-\infty,\infty].
$$
The first quantity is bounded by the upper count. For $0<\delta<1/2$ sufficiently small form two complex measures,
$$
\nu_N^-=\sqrt s\sum_{p\le\delta N}\langle X,\Pi_p Y\rangle_b\,\delta_{p/q},
\qquad
\nu_N^+=\sqrt s\sum_{N-p\le\delta N}\langle X,\Pi_p Y\rangle_b\,\delta_{(N-p)/q}.
$$
Their total variations on $[0,R]$ are at most $C\sqrt{R+1/q}$, by (3) there and Cauchy–Schwarz. Extract vague limits $\nu^-,\nu^+$ by weak compactness on compactly supported tests and a diagonal subsequence.

For any fixed $t>0$ choose integers $j$ of prescribed parity with $j/s\to t$. Thus $j\to\infty$, $j=o(N)$. Only even Clifford grades occur in $Y$. For $p\le Rq$,
$$
d_{j,p}=\sum_{\ell\ge0}\frac{(-2)^\ell}{\ell!}
\frac{(j)_\ell (p)_\ell}{(N)_\ell}
=e^{-2t p/q}+o(1)
\tag{2}
$$
uniformly, with falling factorials and the sum stopped at $\min(j,p)$. Indeed expand $(-1)^Z=(1-2)^Z$ for the size $Z$ of the intersection. The absolute terms are bounded by $(2jp/N)^\ell/\ell!$ since $(p)_\ell/(N)_\ell\le(p/N)^\ell$. At fixed order the convergence follows by taking any $p/q$ converging in $[0,R]$, including zero. At the other end $d_{j,N-p}=(-1)^j d_{j,p}$.

In $\sqrt s\langle X,S_jY\rangle_b$, the central grades contribute $o(1)$ by (10) of [the same theorem](wide.md). The ranges $Rq\le\min(p,N-p)\le\delta N$ have contributions tending uniformly to zero as $R\to\infty$, by (8) there and the variation bound just given. Thus (2) and cutoff approximation in the vague convergence give the Laplace transform of $\nu^-+(-1)^j\nu^+$. By (2) of the growing-site theorem its value is
$$
\int_0^\infty e^{-2t y}\,d(\nu^-+(-1)^j\nu^+)(y)
=\frac{M_0}{4\sqrt{2\pi t}}\,e^{-d^2/(32t)} .
\tag{3}
$$
Here $V/s\to16t$ and $(1-a)x/\sqrt s=O(\sqrt{s/N})=o(1)$. The right side is zero for infinite $|d|$.

By using both parities, (3) determines the two limits separately. They are
$$
\nu^+=0,\qquad
d\nu^-(y)=\frac{M_0}{4\pi}\cos(d\sqrt y/2)\,\frac{dy}{\sqrt y}
\tag{4}
$$
for finite $d$, and both zero for infinite $|d|$. Verify the transform by the Gaussian integral after $y=v^2$. For uniqueness multiply each measure by $e^{-2y}$ to make it finite, push forward by $y\mapsto e^{-2y}$ to $[0,1]$, and use polynomial approximation and the values at positive integer $t$.

## Cutting at a definite grade

For complex measures vague convergence alone need not imply convergence on $[0,1]$. First apply the preceding calculation to $I=J$, $X=Y$, so both measures are positive. In this case $M_0$ has the limit of $\rho(z/\sqrt N)$ by [the scalar count](endpoint.md), passing to a subsequence in the compact set if necessary. The limits (4) have no atom at one. Consequently integration on $[0,1]$ is valid and gives
$$
\sqrt s\|\Pi_{\rm lo}Y\|_{2,b}^2
=\rho(z/\sqrt N)/(2\pi)+o(1),\qquad
\sqrt s\|\Pi_{\rm hi}Y\|_{2,b}^2=o(1).
\tag{5}
$$
For general $X$, the variation on $[1-\epsilon,1+\epsilon]$ is at most the geometric mean of the two positive self-pairings on that interval. The $X$ factor is bounded by (3) of [the grade bound](wide.md) and the $Y$ factor has limsup $O(\epsilon)$ by (4). The variation of this transition strip is therefore negligible in the iterated limit. This justifies integrating the complex measures too. The mass of $\nu^-$ on $[0,1]$ is $M_0\operatorname{sinc}(d/2)/(2\pi)$, with zero for infinite $|d|$. Trace norm duality and sequence extraction now give the first line of (1).

## Global Hilbert norm

By the uniform unit counts and $|D_s(y)|\le C\min(s^{-1/2},1/|y|)$ the squared Hilbert norm of $D_s(B-z)$ outside $|B-z|\le R\sqrt s$ is $O(1/(R\sqrt s))$ for $R\ge1$. Inside, approximate by values at centers of unit intervals using $|D_s'|\le C/s$. The counts on these intervals equal $\rho(z/\sqrt N)+o(1)$ in $\bar\tau$ normalization, uniformly for each fixed $R$, since $\sqrt{s/N}\to0$. Thus
$$
\|D_s(B-z)\|_{2,b}^2
=\rho(z/\sqrt N)\int_{\mathbb R}|D_s(y)|^2dy+o(s^{-1/2})
=\frac{\rho(z/\sqrt N)+o(1)}{2\pi\sqrt s}.
$$
The last equality is Parseval. For the inner product with $\Pi_{\rm lo}Y$ apply the first line of (1) on the same unit intervals. Use complete bins through the cut, allowing an extra unit on either side. The error per bin after pairing against $D_s(B-z)$ is $o(s^{-1})$ by the supremum and derivative bounds. For the remaining bins, Cauchy–Schwarz and (5) give $O(1/\sqrt{Rs})$. Taking $R\to\infty$ after the size limit gives the identical leading inner product. Expanding the square proves (1).

The distance scale of this Fourier kernel in original energy is $1/\sqrt q$. It is much larger than $1/D_N$. In particular the calculation cannot identify a microscopic determinantal process.
