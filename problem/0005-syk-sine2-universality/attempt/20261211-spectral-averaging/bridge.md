# A local transition law from one step through the relaxation time

We connect [the one-step transfer law](shell.md) and [the long chain estimate](kernel.md). This gives a local limit for every number of steps with two spectral windows. At least one window needs the sharper matrix approximation. The other one can have the smallest width at which we have the sharp order of the count.

## Statement

Write $B=\sqrt N H$, with positive-sector energies $b_i=\sqrt N\lambda_i$, and use
$$
K_{ij}=\frac1M\sum_e|\langle u_i,Q_e u_j\rangle|^2,\qquad
d=\kappa_4=1-\frac{32}N+O(N^{-2}),\qquad
v_l=64\sum_{j=0}^{l-1}d^{2j},\quad c_l=\sqrt{64l/v_l}.
$$
In particular $v_l\asymp\min(l,N)$ for positive integers $l$. Let $\rho_j$ be the density of $\mu^{*j}$ in [the transfer calculation](transfer.md), so $\rho_4$ has variance 64. Let $I,J$ have centers $x,z$ and lengths $h,k$ in $B$ units, with $x/\sqrt N,z/\sqrt N$ in a fixed compact set. Use $\# I$ for the number of starting labels in $I$.

For every fixed $\delta>0$ and failure power $A>0$, assume $h,k$ have prescribed upper bounds tending to zero, with $h\ge C N^{-2}$ and $k\ge N^{-1+\delta}$. The constant $C$ is sufficiently large for [the uniform lower count](tilt.md). Then with probability at least $1-O(N^{-A})$, simultaneously over these choices and all integers $l\ge1$,
$$
\boxed{\qquad
\frac{\sum_{b_i\in I, b_j\in J}(K^l)_{ij}}{k\,\# I}
=c_l\,\rho_{4l}\big(c_l(z-d^l x)\big)+o(v_l^{-1/2}).
\qquad}
\tag{1}
$$
At any fixed $l$ the profile can instead be written $\rho_{4l}(z-x)$. Along any $l\to\infty$ it may be replaced by the normal density of variance $v_l$ evaluated at $z-d^l x$. All errors are absolute on the indicated scale. One can exchange the windows by symmetry if one also exchanges the normalizing count and width. For **both** widths at least $C N^{-2}$, without the larger terminal minimum, the left side is at most $C'/\sqrt{v_l}$.

In fact the error in (1) remains $o(v_l^{-1/2})$ if we subtract the profile from $\sum_{j\in J}(K^l)_{ij}/k$ and take the **absolute value before averaging** over $i\in I$. Here and below an index in a spectral interval means its energy belongs to that interval.

The widths $N^{-2}$ and $N^{-1+\delta}$ become $N^{-5/2}$ and $N^{-3/2+\delta}$ in original energy. In particular (1) does not specify a transition to a single adjacent level.

## An upper bound from the first three jump moments

On [the column event](column.md), for one step from any label with energy $b$, denote the next energy by $b'$. Uniformly on the full spectrum,
$$
\mathbb E_b b'=db,\qquad
|\mathbb E_b (b'-db)^2-64|\le C(N^{-1/2}+b^2/N^2),
\qquad \mathbb E_b e^{c|b'-db|}\le C.
\tag{2}
$$
The last bound uses $|b|\le C N$. Thus from any initial label $i$ with $|b_i|\le R_0\sqrt N$, at any later step $q$ we have $\mathbb E_i b_q^2\le C_{R_0}N$ by iterating the mean and variance identities. Throughout the proof $\mathbb E_i$ refers to the chain with the sample fixed.

Let $g_r$ be the Gaussian density of standard deviation $r$, and $G$ the single-step operator on functions of a continuous energy taking $b$ to $db$ plus an independent $g_8$ variable. For $f(b)=g_r(b-z)$, $r\ge1$, one has $G^j f(b)=g_{s_j}(d^j b-z)$ with $s_j=(r^2+v_j)^{1/2}$ and $v_0=0$. Restrict these functions to the sample energies when applying $K$. For $j\ge0$ Taylor expansion at $db$ with (2) gives
$$
\left|(K-G)G^j f(b)\right|\le
C d^{2j}s_j^{-3}(N^{-1/2}+b^2/N^2)
+C d^{3j}s_j^{-4}\big(1+|d^{j+1} b-z|/s_j\big)^{-4}.
\tag{3}
$$
The first derivative cancels. Use the supremum of the second derivative for the variance error and the Gaussian derivative bound along each Taylor segment for the third-order term. Translating the last weight by an increment $y$ costs at most $(1+|y|)^4$ since $s_j\ge1$. The moments in (2) therefore give (3).

Put $L_l=1+\min(l,N)$. We claim for the same starting labels, $l\ge0$, and any interval $J'$ in $B$ units,
$$
\Pr_i(b_l\in J')\le \frac{C_{R_0}(1+|J'|)}{\sqrt{L_l}}.
\tag{4}
$$
Take $r=R$ a large fixed number and let $A_N$ be the supremum over these starting labels, $l\ge0$ and centers $z$ of $\sqrt{L_l}\Pr_i(|b_l-z|\le R)/R$. It is finite and $\Pr_i(|b_l-z|\le R)/R\le C K^l g_R(\cdot-z)(b_i)$. Since $d^j$ stays bounded below by an absolute constant through $N+1$, covering the line by intervals of length $2R$ and summing the fourth-power weight in (3) for $j<N$ bounds its expectation at step $q$ by $C A_N s_j/\sqrt{L_q}$. The estimate is uniform in $R\ge1$ since $s_j\ge R$. Telescope
$$
K^l f-G^l f=\sum_{j=0}^{l-1} K^{l-1-j}(K-G)G^j f .
$$
The main Gaussian is $O(1/\sqrt{L_l})$. For $j\ge N$ use (2) and the trivial bound one for the weight. The two error terms together then sum to at most
$$
C_{R_0}\left(\sqrt N(R^2+N)^{-3/2}+N(R^2+N)^{-2}\right)
\le C_{R_0}/(R\sqrt N),
$$
by geometric summation. For $j<N$ the first error term sums to at most $C_{R_0}N^{-1/2}/R$. For the last term use
$$
\sum_{j=0}^{\min(l,N)-1}\frac{1}{(R^2+j)^{3/2}\sqrt{L_{l-1-j}}}
\le\frac{C}{R\sqrt{L_l}} .
$$
This follows by replacing $l$ in the left denominator by $m=\min(l,N)$, then splitting at $m/2$, bounding the second half by $C\sqrt m/(R^2+m)^{3/2}$. Thus $A_N\le C_{R_0}+C A_N/R$, which closes for large fixed $R$. Covering gives (4), including all starting labels in the specified region. Repeating the telescope with (4) established gives, now for arbitrary $r\ge1$,
$$
\sup_z\left|K^l g_r(\cdot-z)(b_i)-g_{\sqrt{r^2+v_l}}(d^l b_i-z)\right|
\le\frac{C_{R_0}}{r\sqrt{L_l}},\qquad l\ge0 .
\tag{5}
$$
Here the weighted covering can use unit intervals. The estimates in (3)–(5) have constants independent of $r$.

## The endpoints in a sum of local Hilbert norms

Use $\bar\tau=\sqrt N\,\tau_+$ for energy vectors. Denote by $\|f\|_{\mathcal B}$ the sum over unit intervals $[j,j+1)$ of the $\bar\tau$ Hilbert norms of the restrictions of $f$. By (4), reversibility and the row-column sum bound on a nonnegative matrix, for functions $f,g$ supported in $|b|\le R_0\sqrt N$,
$$
|\bar\tau \bar f\, K^l g|\le
\frac{C_{R_0}}{\sqrt{L_l}}\|f\|_{\mathcal B}\|g\|_{\mathcal B},\qquad l\ge0 .
\tag{6}
$$
Indeed apply the row and column bounds to each block between two unit intervals, then sum. We use $\bar\tau \bar f\, K^l g$ to mean the inner product of $f$ with $K^l g$. Truncation beyond the enlarged compact range below will be estimated separately in the global Hilbert norm.

Set $a_I=\mathbf1_I/h$. Uniformly for $h\ge C N^{-2}$,
$$
\|(1+(b-x)^2) K a_I\|_{2,\bar\tau}\le C,\qquad
\|K a_I\|_{\mathcal B}\le C .
\tag{7}
$$
To see this, first use the full Clifford space and $\sqrt N\tau$. The upper count and the weighted bound of [the uniform estimate](tilt.md) give
$\|a_I(B)\|_{2,\bar\tau}\le C h^{-1/2}$ and $\|T^2 a_I(B)\|_{2,\bar\tau}\le C$, by a Poisson majorant of the interval. The same bounds hold upon multiplying $a_I$ by $(b-x)^j$ for $j=1,2$ since $h\le1$ and $T^2$ is positive. We claim the second estimate still holds with $T^4$ and with weight $(B-x)^2$ on its **output**.

On matrix Hilbert space let $\partial=[L_B,\cdot]$ with $L_B$ left multiplication by $B$. For $j=0,1,2$ the operators
$$
\partial^j T=\frac1N\sum_i L_{\operatorname{ad}_B^j\gamma_i}R_{\gamma_i}
$$
have norm $O(1)$ by [the row-column theorem](strip.md). They preserve grade parity and move grades by at most a fixed number. Therefore $[T,\partial^j T]$ has norm $O(1/N)$ by the grade displacement estimate (7) of [the escape proof](escape.md). Each product in $\partial^j(T^4)$ has at least two untouched copies of $T$. Commute two to the input side, at cost $O(1/N)$ in operator norm. Applied to the inputs above the error costs at most $C/(N\sqrt h)=O(1)$. Now expand $(L_B-x)^2 T^4$ by the product rule, proving the claim. Finally $T^4$ is an average including $S_4$ with probability $1-O(1/N)$ and the other channels are positive. Thus the diagonal of $S_4(a_I(B))$, including its restriction to positive parity, satisfies (7). The second bound follows by Cauchy–Schwarz in the intervals, with tail beyond distance $R$ of order $O((1+R)^{-3/2})$. The global Hilbert norm tail is $O((1+R)^{-2})$.

For $k\ge N^{-1+\delta}$ and any fixed positive integer $r$ we have uniformly
$$
\|K^r a_J-\rho_{4r}(b-z)\|_{\mathcal B}=o(1).
\tag{8}
$$
These vectors also satisfy the first bound of (7) centered at $z$, with a constant depending on $r$. For the latter assertion apply (2) and reversibility. Conjugating $K$ by multiplication by $1+(b-z)^2$ gives a nonnegative kernel with both row and column sums bounded, since the weight ratio is at most $C(1+|b-b'|)^2$. The densities have rapidly decreasing tails for fixed $r$, using smoothness of $f_1^{4r}$ with exponentially decreasing derivatives from the [Volterra equation](transfer.md), where $f_1$ denotes the one-site characteristic function. One may differentiate its convolution recursively using a slightly smaller exponent at each fixed order. The uniform unit-interval count in [the scalar law](endpoint.md) handles the empirical norm of the tails.

For $r=1$, (5) of [the shell calculation](shell.md) gives $T^2 a_J(B)=\rho_2(B-z)+o(1)$ in global Hilbert norm with $\sqrt N\tau$. Apply $T^2$, and use $T^4-S_4=O(1/N)$ in Hilbert operator norm against $\|a_J(B)\|_2=O(k^{-1/2})$ in that normalization. For the smooth term $T^2\rho_2(B-z)$, the fixed-time transfer law with Fourier truncation yields $\rho_4(B-z)$ locally in the required norm. In more detail, on each fixed $B$-interval the diagonal errors tend uniformly to zero outside an arbitrarily small inverse-polynomial fraction of labels by [the conditional transfer bound](conditional-transfer.md), using bounded variation of $\rho_2$ and the cumulative estimate there. The exceptional fraction costs $o(1)$ after multiplying the trace by $\sqrt N$, and all diagonal errors are bounded. The factor $\sqrt{a_N}=1+O(1/N)$ in the transfer note can be removed by rescaling its cumulative variable, since the limiting density has bounded product with the energy. The repeated-site correction on the smooth test costs $O(1/N)$ in supremum norm. Together with the tails from (7) this gives (8). The same argument on the smooth test and global Hilbert contraction of $K$ give (8) by induction for fixed $r$.

## Finishing the local limit

We first verify
$$
\sum_{m\in\mathbb Z}\sup_{y\in[m,m+1]}
\left|\rho_{4r}(y)-g_{8\sqrt r}(y)\right|\longrightarrow0
\qquad(r\to\infty).
\tag{9}
$$
Near zero $f_1(t)=1-8t^2+O(t^4)$, with modulus strictly less than one away from zero by the positive density. Fourier inversion with $t=u/\sqrt r$ gives a uniform $o(r^{-1/2})$ difference. Indeed on a fixed small neighborhood use Gaussian domination in $u$, and off it use exponential damping and the strict modulus bound. The same split, using $f_1'(t)=O(t)$ near zero, gives $\|(f_1^{4r})''\|_1=O(\sqrt r)$. Integrating twice by parts bounds both densities by $C r^{-1/2}(1+y^2/r)^{-1}$. The sum outside $|m|\le R\sqrt r$ is $O(1/R)$, proving (9). In particular the difference in (9), translated by any $z$ and evaluated on the spectrum, has $\mathcal B$ norm $o_r(1)$ by the unit counts, uniformly on our events.

Write $m_I=\bar\tau a_I$ so that $c\le m_I\le C$, and let $w$ be any real vector with $|w|\le a_I$. We estimate $\bar\tau w K^l a_J$ with an error uniform over $w$. Taking $w=a_I$ and dividing by $m_I$ gives the formula for the average. Taking signs of the individual differences times $a_I$ gives the assertion with absolute values. By positivity $K w$ satisfies (7).

For the upper bound only, $l=1$ follows by majorizing $S_4$ by a constant multiple of $T^4$ on positive inputs and using Cauchy–Schwarz on $T^2 a_I(B)$ and $T^2 a_J(B)$ in full trace, at cost at most a factor two for the sector. For $l\ge2$ apply (6) to $K w,K a_J$ with $l-2$ intermediate steps. Truncate both endpoints to a compact original energy region enlarged by one on either side. By (7) and global Hilbert contraction the lost terms cost $O(N^{-1})$. This proves the upper bound even for two minimum widths.

Now suppose $k\ge N^{-1+\delta}$. For $l=1$ use (2) of [the compression theorem](shell.md). For each fixed $l\ge2$ use (8) in the pairing of $K w$ and $K^{l-1}a_J$, then transfer the smooth function $\rho_{4(l-1)}(b-z)$ by one step of $K$ against $w$. The conditional cumulative estimate used after (8) applies since the starting fraction is at least $cN^{-5/2}$ and the smooth test has bounded variation. This gives
$$
\bar\tau w K^l a_J=(\bar\tau w)\rho_{4l}(x-z)+o(1).
$$
For fixed $l$, $(1-d^l)x=O_l(N^{-1/2})$ and $c_l\to1$, so the formula agrees with (1) by continuity and decay.

For $l\to\infty$, keep $r\ge1$ fixed and take $l>2r+1$. In the pairing
$$
\bar\tau (K w)\, K^{l-1-r}(K^r a_J)
$$
replace $K^r a_J$ by $g_{8\sqrt r}(b-z)$. Equations (6)–(9) bound the cost by
$$
C\big(o_{N\to\infty;r}(1)+o_{r\to\infty}(1)\big)/\sqrt{L_l}+O_r(N^{-1}).
$$
Here the same truncation applies, as both terminal terms have the weighted norm bound for fixed $r$. Move the first $K$ back and use (5) at time $l-r$. The result is
$$
(\bar\tau w)\,g_{\sqrt{64r+v_{l-r}}}(d^{l-r}x-z)
+O\left((r L_l)^{-1/2}+h/L_l\right).
$$
The variance differs from $v_l$ by $O(r)$, and the mean from $d^l x$ by $O(r/\sqrt N)$. Thus at fixed $r$ the density may be replaced by $g_{\sqrt{v_l}}(d^l x-z)$ at cost $o(L_l^{-1/2})$. Send $r\to\infty$ and apply the uniform density part of (9) with $r=l$ and the rescaling $c_l$. This proves (1). For the simultaneous probability statement, for each desired fixed error tolerance choose $r$, then the large-step cutoff, then $N$. Only finitely many fixed-step approximations are used. Decrease the tolerance along a deterministic sequence of increasing thresholds for $N$, using one extra failure power to absorb constants. This yields the asserted uniform little-oh.

## A single starting label

For **every** label $i$ in a compact original energy region, (4)–(5) also imply the following local statement with no starting average. For $l\to\infty$ and a terminal interval of length $k\to\infty$ in $B$ units with $k=o(\sqrt{L_l})$, uniformly in its center $z$,
$$
\frac{\Pr_i(b_l\in J)}{k}=
g_{\sqrt{v_l}}(d^l b_i-z)
+O\left(\frac{k^{-1/2}+k/\sqrt{L_l}}{\sqrt{L_l}}\right).
\tag{10}
$$
Indeed convolve the interval indicator with $g_{\sqrt k}$. By (4), shifting the indicator by $y$ costs at most $C(1+|y|)/\sqrt{L_l}$ in expectation. Integrating (5) over the interval then proves (10) by the Gaussian derivative bounds. The terminal width in this last statement exceeds the one-step fluctuation scale.
