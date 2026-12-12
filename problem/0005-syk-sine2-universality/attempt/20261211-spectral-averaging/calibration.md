# Quantitative bulk calibration on polynomial windows

Let $\rho$ be the standard Gaussian density. Use the [limiting transfer characteristic function](transfer.md) $f$ and set

$$
d=\int_{\mathbb R}\rho_2(v)^2\,dv=\rho_4(0)=\frac1\pi\int_0^\infty f(s)^4\,ds,
\qquad
\kappa=\frac{16\pi d}{\sqrt7},
$$

where $\rho_j$ is the density of $\mu^{*j}$. The following bound is uniform in $E$ on any fixed compact set, in the sense of arbitrary sequences of such energies. Write $m_N$ for the positive-block normalized Stieltjes transform of the original Hamiltonian.

## Theorem

If $y=y_N\to0$ and $yN^{5/2}\to\infty$, then

$$
\kappa-o(1)\le
\frac{\mathbb E\,\Im m_N(E+iy)}{\pi\rho(E)}
\le \kappa^{-1}+o(1),
\qquad \frac{9719}{10000}<\kappa\le1 .
\tag{1}
$$

The same bounds hold for the expected normalized count on intervals of length $h\to0$ with $hN^{5/2}\to\infty$, divided by the Gaussian mass of that interval. For $yN^{7/4}\to\infty$ or $hN^{7/4}\to\infty$ they also hold in probability. The [Fourier law](local-law.md) gives the exact limit one when the width times $\sqrt N\log N$ tends to infinity.

The bounds in (1) allow discrepancies of less than three percent. They do not identify a limit on the whole stated range. In particular they do not bound $c_N$, which takes the other order of limits at each fixed $N$.

## Same-half-plane and mixed-half-plane contractions

Pass to a subsequence with $E\to E_0$, and put $\rho_*=\rho(E_0)$. If $\sqrt N y$ is bounded below, use the Fourier law. Otherwise it suffices to work along subsequences where $\eta=\sqrt N y\to0$ and $N^2\eta\to\infty$. Use $B=\sqrt N H_N$, $x=\sqrt N E$, $G=(B-x-i\eta)^{-1}$, $L=\Im G$, $X=\Re G$, $\bar\tau=\sqrt N\,\tau$, and the [overlap notation](overlap.md). Pass to a further subsequence on which

$$
m=\lim\mathbb E\bar\tau L,\qquad
w=\lim\mathbb E\bar\tau (T^2 L)^2
$$

exist. They are bounded, and $m>0$ by [the lower count argument](lower.md). Equations (7)–(8) of that note imply $\mathbb E\bar\tau|T^2 G|^2=O(1)$ and $\mathbb E\bar\tau G S_4 G=o(1)$. In fact $\mathbb E|\tau G|=O(N^{-1/2}\log N)$ and $|x|=O(\sqrt N)$. With replacement the contributions of $S_2$ and the identity to $\mathbb E\bar\tau G T^4G$ are $O((N\sqrt\eta)^{-1}+(N^2\eta)^{-1})=o(1)$ by the same Cauchy estimates. These bounds also apply to the mixed contractions with either $X$ or $L$ in each slot, because $\bar\tau|T^2 G|^2=\bar\tau(T^2 X)^2+\bar\tau(T^2 L)^2$. Thus

$$
\lim\mathbb E\bar\tau(T^2 X)^2
=\lim\mathbb E\bar\tau L S_4 L=w,
\qquad
\mathbb E\bar\tau G^* S_4 G=O(1).
\tag{2}
$$

## Two lower tests

For a real Schwartz function $h$ with smooth compactly supported Fourier transform set $h_x=h(B-x)$, $g=h*\rho_2$. As in (3)–(5) of [the lower bound](lower.md), conditional transfer and the expected upper count allow $T^2h_x$ to be replaced by $g(B-x)$ in $\mathbb E\bar\tau L T^2 h_x$ and $\mathbb E\bar\tau X T^2 h_x$ at cost $o(1)$. Indeed the uniform diagonal error outside an arbitrarily small inverse-polynomial exceptional fraction is $O_h(N^{-1/3})$, while $\mathbb E\bar\tau |G|=O(\log N)$. The [Fourier law](local-law.md) gives $\mathbb E\bar\tau h_x^2\to\rho_* \int h^2$ by bounded variation.

For even $h$, the first test has limit $m g(0)$. This follows by continuity on a fixed small interval about zero and the expected $O(\eta/\delta)$ Poisson tail outside each fixed radius $\delta>0$. For odd $h$, the second test has limit $\rho_*\int g(v)/v\,dv$ by the same bounded variation argument as before. Cauchy–Schwarz and (2) therefore give

$$
w\ge d\,\max\{m^2/\rho_*,\ \pi^2\rho_*\}.
\tag{3}
$$

For the first quantity optimize over even $h$ by density in $L^2$. For the second, the functional $h\mapsto\int (h*\rho_2)(v)/v\,dv$ on odd tests has squared $L^2$ norm $\pi^2 d$ because the principal value kernel $1/v$ has Fourier multiplier of modulus $\pi$ almost everywhere. The test class is dense also in the odd subspace. One can equivalently use the sine representation of the test in [the lower bound](lower.md) and Plancherel.

## Removing the variation in one site

For each site $i$ let $Y_i$ denote the mean of $G^e$ over quartets $e$ containing $i$. Work in the real Hilbert space of random matrices indexed by $i$ with the seminorm and pairing

$$
\langle F,H\rangle=\mathbb E\mathbb E_i\Re\bar\tau L F_i H_i^*,\qquad
\|F\|^2=\langle F,F\rangle .
$$

The [overlap identities](overlap.md) imply $\limsup\|Y\|^2\le m/32$. To verify the constant, (3) there with $F=1$ gives $\sqrt N\,\mathbb E K_3=O(1)$ and $\sqrt N\,\mathbb E K_1\to m/32$, since $c_{4,1}\to32$, $c_{4,3}=O(N^{-2})$, and the term with $\eta$ tends to zero by (2). Also $\sqrt N\,\mathbb E K_4=O(1/\eta)$. Apply the upper bound for $H_1$ in the proof of (6) there, using $N^2\eta\to\infty$. By definition $\|Y\|^2=\sqrt N\,\mathbb E H_1$.

Set $D_i=B^i-B$, interpreted as conjugation minus the original matrix. We claim

$$
\|I\|^2\to m,\quad
\langle I,D\rangle\to0,\quad
\|D\|^2\to16m,\quad
\langle D,Y\rangle\to m/4 .
\tag{4}
$$

For the imaginary component use the vector $i_{\mathbb C} I$, with $i_{\mathbb C}=\sqrt{-1}$. Its pairing with $Y$ tends to $w$ by (2). It is exactly orthogonal to $D$, since $\tau L D_i$ is real.

Here is the calculation. The single-site average of $D_i$ is $-8 B/N$, so the first orthogonality also follows from $|x|=O(\sqrt N)$ and $\bar\tau L|B-x|\le\eta\bar\tau |G|$. Further, $\mathbb E_i D_i^2=T(B^2)-2 B T(B)+B^2$. It equals $(16/N)\tau(B^2) I+(8/N)C_4$, where $C_4$ is the grade-four component of $B^2$. Its fourth trace moment about $16 I$ is $O(N^{-4})$ after disorder expectation by the argument for (8) of [the overlap note](overlap.md). Hölder against $L$ gives $\|D\|^2\to16m$, since $\bar\tau L^{4/3}\le\eta^{-1/3}\bar\tau L$ and $N^{1/2}N^{-4}/\eta=o(1)$.

For the final pairing in (4), average first over the four choices $i\in e$. Define, for a set $P$ of size $a$,

$$
B_P=\sqrt{N/M}\sum_{f\supseteq P,\ |f|=4} J_f Q_f.
$$

Checking a single monomial of intersection size $0,1,2,3,4$ gives

$$
\frac14\sum_{i\in e} D_i
=\frac14(B^e-B)+
\sum_{a=2}^4 c_a\sum_{\substack{P\subset e\\|P|=a}} B_P,\qquad
(c_2,c_3,c_4)=(-1,2,-4).
\tag{5}
$$

To avoid losing a power of the regulator, average $B_P^2$ first. Its mean over $P$ is exactly

$$
\mathbb E_P B_P^2=
\frac{\binom4a b_0 I+\binom2a C_4}{\binom Na},
\qquad b_0=\tau B^2 .
$$

Indeed cross terms must have intersection containing $P$, and only size two survives besides the diagonal. The fourth-moment bound on $C_4$ just used gives $\mathbb E\mathbb E_P\bar\tau L B_P^2=O(N^{1-a})$ without a loss.

Pair each error in (5) with $G^e$ under $\mathbb E\mathbb E_e\Re\bar\tau L\,\cdot\,(G^e)^*$. Conditioning first on $P$ bounds its absolute contribution by a constant times

$$
\left(N^{1-a}\sqrt N\,\mathbb E H_a\right)^{1/2}.
$$

For $a=2,3$, $\sqrt N\,\mathbb E H_a\le\sqrt N\,\mathbb E H_3=O(1+1/(N\eta))$. For $a=4$, $\sqrt N\,\mathbb E H_4=O(1/\eta)$. These errors vanish. Finally $(B^e-x)(G^e)^*=I-i_{\mathbb C}\eta (G^e)^*$ and $L(B-x)=\eta X$. Thus the leading term in (5) gives $m/4$ in the limit, using (2), boundedness of $\mathbb E\bar\tau X S_4 X$ and Cauchy–Schwarz for the term multiplied by $\eta$. This proves (4).

Project $Y$ onto the two orthogonal directions $i_{\mathbb C}I,D$. We conclude

$$
\frac{w^2}{m}+\frac{m}{256}
\le \liminf\|Y\|^2\le\limsup\|Y\|^2\le\frac{m}{32}.
\tag{6}
$$

Combining $w\le m\sqrt7/16$ with (3) gives (1), including $\kappa\le1$.

## A rational certificate

The lower bound for $\kappa$ uses only the moments from [the first-return formula](transfer.md). Let $m_j$ denote the $2j$th moment of $\mu$ and $k=41$. The cosine Taylor polynomial ending at degree $2k$ is a lower bound on the real line. This follows inductively by integrating the inequality for the preceding truncation twice from zero, starting with $\cos t\le1$. Thus

$$
f(t)\ge P(t)=\sum_{j=0}^k(-1)^j m_j t^{2j}/(2j)! .
$$

On $[0,43/100]$ this polynomial is positive, and $16\int_0^{43/100}P(t)^4\,dt>(9719/10000)\sqrt7$. The short [integer and rational certificate](constant.py) checks both inequalities with `uv run --no-project constant.py`. Positivity uses the Bernstein basis in $(100t/43)^2$ on $[0,1]$, where all coefficients are positive. The integral test squares two positive rationals after moving $\sqrt7$ to the other side. Since $d=\pi^{-1}\int_0^\infty f^4$, this proves the stated bound. The certificate checks a deterministic polynomial inequality, with no sampled spectra.

## Intervals and probability

For $h\to0$, $h N^{5/2}\to\infty$, choose $N^{-5/2}\ll y\ll h$. Integration over the interval of the expected Poisson transform divided by $\pi$ differs from its expected empirical mass by $O(y[1+\log(h/y)])$. To see this, the two boundary strips of width $y$ cost $O(y)$ by [the count bound](short-window.md). At distance $r$ from an endpoint between $y$ and $h$, use the Poisson tail $O(y/r)$ in dyadic strips of mass $O(r)$. For more distant exterior points the integrated kernel is $O(yh/r^2)$, summable by the same bound. This gives $o(h)$ and the asserted bracket for sharp windows.

For $y N^{7/4}\to\infty$ on the small-height range the normalized fluctuation tends to zero in $L^2$ by [the fluctuation improvement](short-window.md). The same argument applies to the integrated error divided by $h$ if $N^{-7/4}\ll y\ll h$. The absolute smoothing error has expectation $o(h)$ by the preceding positive bounds, so it is $o(h)$ in probability. Larger heights and intervals are covered by the Fourier law.
