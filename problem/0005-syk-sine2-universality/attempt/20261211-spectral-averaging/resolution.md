# Two narrow endpoints after a growing number of measurements

The low-grade exclusion in [the band estimate](band.md) removes the larger terminal width in [the local limit](bridge.md) as soon as the number of steps diverges. The estimate is independent of the relative rates of the step and size limits. In particular it also applies far below the [spectral relaxation time](kernel.md).

## Statement

Use $B=\sqrt N H$ and all the notation of [the two-window proof](bridge.md), including $K$, $d=\kappa_4$, $v_l$, $L_l=1+\min(l,N)$, $g_s$ the normal density of standard deviation $s$, and $\bar\tau=\sqrt N\,\tau_+$ on positive-sector labels. In $B$ units let the two intervals $I,J$ have centers $x,z$ in a fixed compact set after division by $\sqrt N$, and lengths $h,k$ with $C N^{-2}\le h,k\le1$. Take $C$ sufficiently large for the lower count. On events of probability $1-O(N^{-A})$ for any fixed $A>0$, simultaneously for these intervals and all $l\ge4$,
$$
\boxed{\quad
\frac1{\#I}\sum_{b_i\in I}
\left|
\frac1k\sum_{b_j\in J}(K^l)_{ij}
-g_{\sqrt{v_l}}(d^l x-z)
\right|
\le
\frac{C'}{\sqrt{L_l}}
\left(L_l^{-1/4}+\frac1{N^2 k}\right).
\quad}
\tag{1}
$$
Thus for $l\to\infty$ it suffices to require $k N^2\to\infty$ in $B$ units, equivalently terminal length times $N^{5/2}$ tending to infinity in $H$ units. The $1/(N^2 k)$ term drops out entirely when the terminal indicator divided by its length is smoothed at width $N^{-2}$ with the fixed band-limited kernel used below. The result has absolute precision, including when the two centers are widely separated.

## A consequence of dissipation

Let $w$ be any real vector dominated in absolute value by $a_I=\mathbf1_I/h$. Interpret it as a diagonal matrix and write $\|X\|_{2,b}^2=\bar\tau X^* X$. For $l\ge4$ put $X=K^{l-1}w$. Then
$$
\|X\|_{2,b}\le C L_l^{-1/4},\qquad
\langle X,(I-K)X\rangle_{\bar\tau}\le C L_l^{-3/2}.
\tag{2}
$$
Indeed for any $m\ge1$, the double-window upper bound in [the local limit](bridge.md) gives
$$
\|K^m w\|_{2,b}^2\le\bar\tau a_I K^{2m}a_I\le C L_m^{-1/2}.
$$
The upper bound there works without change for widths through one. For the second estimate in (2) use the last inequality at $m=\lfloor(l-1)/2\rfloor$ and the spectral theorem. Every eigenvalue $\lambda$ of $K$ lies in $[-C/N^2,1]$ by the grade polynomial of [the escape calculation](escape.md). Hence $(1-\lambda)\lambda^{2(l-1-m)}\le C/l$.

Identify the block matrix with its extension by zero to the full Clifford space, using twice full trace for identities on that block. Write $\Pi=\Pi_{[\delta N]}$ as in [the band theorem](band.md), for any sufficiently small fixed $\delta>0$. On the complement of this band $1-S_4$ has a fixed positive lower bound by the quartic polynomial. The diagonal compression of $S_4$ is $K$. Thus
$$
\|(I-\Pi)X\|_{2,\sqrt N\tau}\le C_\delta L_l^{-3/4}.
\tag{3}
$$
In particular, the relevant error after testing one more step against a matrix of bounded norm in this normalization is already smaller than the desired $L_l^{-1/2}$.

## High frequencies of the target

Choose $a,c_0$ allowed in [the band theorem](band.md), and use its $\delta$. Let $\phi$ be a nonnegative even Schwartz probability density with Fourier support in $[-c_0,c_0]$. One can square the real inverse transform of a smooth even bump supported on half that interval and normalize. Put $\sigma=N^{-2}$, $\phi_\sigma(y)=\phi(y/\sigma)/\sigma$. Choose a real even smooth cutoff $\chi$ equal to one on $[-a,a]$, zero outside $[-2a,2a]$, and put
$$
F=a_J*\phi_\sigma,\qquad G=F*\check\chi,\qquad \Delta=F-G .
$$
We use the continuous functions of energy on the full space, then restrict to the positive block when needed. Since $\|\widehat F\|_\infty\le1$, (10) of the band estimate gives
$$
\|\Pi\Delta(B)\|_{2,\sqrt N\tau}\le C e^{-b'\sqrt N}.
\tag{4}
$$
We also have
$$
\|S_4\Delta(B)\|_{2,\sqrt N\tau}\le C .
\tag{5}
$$
To verify (5), for all intervals $J'$ of width $s\in[N^{-2},1]$ one has $\|T^2(\mathbf1_{J'}(B)/s)\|_{2,\sqrt N\tau}\le C$ by [the tilted estimate](tilt.md), uniformly on the whole real line. By positivity $S_4$ is dominated on positive inputs by a constant times $T^4$, and $T^2$ is contractive in the Hilbert norm. Thus the same bound holds for $S_4$. Both $F$ and $G$ are integrable mixtures of translates of $a_J$ with bounded total variation, which proves (5).

As $S_4$ preserves grades, (2)–(5) imply
$$
\left|\bar\tau w K^l \Delta(b)\right|
= \left|2\sqrt N\,\tau X^* S_4(\Delta(B))\right|
\le C L_l^{-3/4}.
\tag{6}
$$
There is no factor growing like the dimension of the Clifford band.

## Short frequencies and the error rate

For the smooth $G$ we show directly, uniformly in the same $w$,
$$
\bar\tau w K^l G(b)
=(\bar\tau w) g_{\sqrt{v_l}}(d^l x-z)+O(L_l^{-3/4}).
\tag{7}
$$
The proof uses a block of $r=\lfloor\sqrt{L_l}\rfloor$ steps nearest the target. We can take $L_l$ larger than an absolute constant and $r\le l/2$, as the bounded range follows by uniform boundedness of $G$.

Let $f$ be the one-site characteristic function and $F_4=f^4$. Put $G_j=G*\rho_{4j}$ with $G_0=G$. A label is good if the difference
$$
D_i(t)=\sum_s K_{is} e^{it(b_s-b_i)}-F_4(t)
$$
has modulus $\le C N^{-1/2+1/100}$ on $[-2a-1,2a+1]$. The [conditional transfer bound](conditional-transfer.md) gives this for all but an $N^{-20}$ fraction of labels with the stated probability. To pass from the units there, replace time by $t/\sqrt{a_N}$, which changes the limiting function by $O(1/N)$ on this compact set. All derivatives through order twenty of each $D_i$ are uniformly bounded there by (2) of [the transition bound](bridge.md) and the exponential moments of $\mu$. Hence on $[-2a,2a]$,
$$
|D_i^{(q)}(t)|\le C N^{-1/3},\qquad q=2,3,4
\tag{8}
$$
for every good label. Indeed interpolate the degree-nineteen Taylor polynomial at twenty nodes spaced $N^{-1/40}$ starting at $t$. The error and size after taking the derivative at the first node are $O(N^{-(20-q)/40}+N^{-1/2+1/100+q/40})$. Also $D_i(0)=0$ and $D_i'(0)=i(d-1)b_i$ exactly.

With $s=\sqrt{j+1}$ and $0\le j<r$, for good labels we now have
$$
|(K G_j)(b_i)-G_{j+1}(b_i)|
\le C\left(\frac{|b_i|}{N s^2}+\frac{N^{-1/3}}{s^3}\right)
(1+|b_i-z|/s)^{-4}.
\tag{9}
$$
Here $K G_j$ denotes application to the sampled vector. To verify this use Fourier inversion and $t=u/s$. The multiplier before the error factor is the product of the centered transform of $G$ at $u/s$ and $F_4(u/s)^j$. It and its first four $u$ derivatives are bounded by $C(1+|u|)^C e^{-c u^2}$. Indeed on the fixed compact support $|F_4(t)|\le e^{-c t^2}$ by strict nonlattice decay and the variance, $F_4'(t)=O(t)$, and remaining derivatives are bounded. These bounds follow by the product rule, also for the bounded $j$ cases. The centered transform of $G$ has fixed support and every fixed derivative bounded uniformly since $k\le1$. By (8) and the exact values at zero the derivatives through order four including order zero of $D_i(\pm u/s)$ are bounded by
$$
C(1+|u|^2)\big(|b_i|/(Ns)+N^{-1/3}/s^2\big).
$$
Use the Fourier integral either directly or integrated by parts four times, including the measure factor $1/s$, to get (9).

For any vector dominated by a nonnegative envelope in $b$, after $l-1-j$ steps from $I$ its expected absolute value is bounded by $C/\sqrt{L_l}$ times the sum of the suprema of the envelope on unit intervals, by (4) of [the transition bound](bridge.md). In (9) use $|b_i|\le|z|+|b_i-z|$ and $s\le C N^{1/4}$. The resulting sum is bounded by
$$
C\left(\frac{N^{-1/2}}s+\frac{N^{-1/3}}{s^2}\right).
$$
On bad labels the difference is uniformly bounded by contraction and the Fourier integral. Their contribution after testing against $w$ is at most $C\sqrt N h^{-1}N^{-20}$ at every step by double stochasticity. Summing the good-label costs over $0\le j<r$ gives $O(N^{-1/2}\sqrt r+N^{-1/3}\log N)=O(N^{-1/4})$ before the factor $1/\sqrt{L_l}$. Telescoping thus gives
$$
\bar\tau w\left(K^l G(b)-K^{l-r}G_r(b)\right)=O(L_l^{-3/4}).
\tag{10}
$$

The sum over unit intervals of suprema of
$|G_r(b)-g_{8\sqrt r}(b-z)|$ is $O(1/r)$. Here are details of this rate. For $u=t\sqrt r$ the centered transform of $G$ is $1+O(u^2/r)$, with derivative errors $O(|u|/r)$ and $O(1/r)$, by symmetry, unit mass and the uniform absolute second moment. Near $t=0$,
$\log F_4(t)=-32t^2+O(t^4)$ with the corresponding differentiated bounds. Thus the transform difference and its first two $u$ derivatives have $L^1(du)$ norms $O(1/r)$, using a polynomial times $e^{-c u^2}/r$ as majorant on this neighborhood. Off the neighborhood use strict decay on the fixed transform support and the Gaussian tail. Fourier inversion and two integrations by parts give the pointwise bound $C r^{-3/2}(1+(b-z)^2/r)^{-1}$. So replacing $G_r$ in (10) by the normal density costs $O(1/(r\sqrt{L_l}))$.

Apply (5) of [the single-label argument](bridge.md) to the last density with $l-r$ steps. The error is $O(1/\sqrt{r L_l})=O(L_l^{-3/4})$. The variance $64r+v_{l-r}$ differs from $v_l$ by $O(r)$, and on $I$ the mean $d^{l-r}b_i$ differs from $d^l x$ by $O(h+r/\sqrt N)=O(1)$. Gaussian differentiation gives a further $O(L_l^{-1})$ cost. This proves (7).

## Sharp terminal interval

Combining (6) and (7), taking signs on $I$ and using $\bar\tau a_I\ge c$ proves (1) for $F$ with error at most $C L_l^{-3/4}$. For the sharp version translate $J$ by $y$ in the convolution defining $F$. When $|y|\le1/2$ the change of indicator is dominated by two intervals, each of length at most $C N^{-2}+|y|$ and at least $C N^{-2}$, near the endpoints. The two-window upper bound of [the transition proof](bridge.md) therefore gives
$$
|\bar\tau w K^l(a_J-F)(b)|
\le \frac{C'}{k\sqrt{L_l}}\int (N^{-2}+|y|)\phi_\sigma(y)\,dy+O(N^{-10})
\le \frac{C''}{k N^2\sqrt{L_l}}+O(N^{-10}).
$$
In the tail use the supremum bound $1/k$ and rapid decay. This establishes the claimed sharp estimate. Neither version gives the one-step microscopic transition to the next label.
