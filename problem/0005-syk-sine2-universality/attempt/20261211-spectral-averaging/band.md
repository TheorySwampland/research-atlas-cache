# Excluding an extensive band of Clifford grades at late time

This upgrades the deterministic mark in [the propagation estimate](sharpen.md) to the **whole space** of grades up to a positive fraction of the size. We also give a uniform upper density bound for arbitrary products of two low-grade marks, with the optimal square-root dependence on their degrees. The latter assertion has a smaller degree range.

## Theorem

Let $\Pi_{[p]}$ be projection on the Clifford monomials of grades $\le p$ or $\ge N-p$, in the full normalized Hilbert–Schmidt norm $\|\cdot\|_2$ of trace $\tau$. Use $U_t=e^{itB}$, $B=\sqrt N H$ and $\gamma=\pi\rho_4(0)$ as in [the momentum computation](velocity.md). Fix $a>0$ and $0<c_0<\gamma/6$. There are constants $\delta,b>0$ such that
$$
\boxed{\quad
\Pr\left\{\sup_{a\le |t|\le c_0N^2}
\|\Pi_{[\delta N]} U_t\|_2>e^{-b\sqrt N}\right\}
\le C e^{-b\sqrt N}.
\quad}
\tag{1}
$$
Thus every test matrix in this band with normalized Hilbert–Schmidt norm one satisfies the same exponential estimate on its pairing, even if chosen after seeing the couplings and time. The low and high ends are both included to allow multiplication by parity.

Hereafter $P_I=\mathbf1_I(H)$, $h=|I|$ are in **original energy units**. There is an absolute $d>0$ such that for every $A>0$, with probability $1-O(N^{-A})$, simultaneously for integers $0\le p\le d\sqrt N$, all $X=\Pi_{[p]}X$ and all intervals,
$$
\boxed{\qquad
\tau P_I X^*X
\le C_A\sqrt{p+1}\,(h+N^{-5/2})\,\tau X^*X .
\qquad}
\tag{2}
$$
One can also use the positive-sector normalized trace and its Clifford representatives of even grades $\le p$, taking $X$ zero on the other block. In particular at $h\ge N^{-5/2}$, the upper bound on the conditional density for every unit vector of the low-grade **matrix** space is $O(\sqrt{p+1})$. This is different from a uniform estimate on arbitrary unit vectors of the spinor module.

## An elementary energy bound for a grade band

Let $\sigma_i$ denote sign change of the $i$-th generator only, a trace-preserving $*$-automorphism. Write $D_i=(1-\sigma_i)/2$, and let $A$ be Hermitian of pure grade four. For any $X$ of grades $\le p$, we have
$$
\left|\tau X^* A X\right|
\le \frac12\sqrt{p}\left\|\sum_i(D_i A)^2\right\|_{\rm op}^{1/2}\|X\|_2^2 .
\tag{3}
$$
Indeed $\sum_i D_i A=4A$. For $A_i=D_i A$, use $\sigma_i A_i=-A_i$ to write
$$
\tau X^* A_i X
=\tfrac12 \tau\big(X^* A_i X-(\sigma_i X)^* A_i(\sigma_i X)\big)
=\tau\big((D_i X)^* A_i X+(\sigma_i X)^* A_i D_i X\big).
$$
Apply Cauchy–Schwarz to both sums, using $\sum_i\|D_i X\|_2^2\le p\|X\|_2^2$ and $\|A_i\sigma_i X\|_2=\|A_i X\|_2$. This proves (3). On grades $\ge N-p$ first multiply $X$ by the unitary parity operator. The form splits between the two bands if $2p+4<N$.

Apply (3) in momentum space to $A=H(q)/\sqrt N$ with $q$ the Fourier dual of the coupling vector. As in [the escape proof](escape.md) let $Y=L_A$ be left multiplication. On its good region (5) there gives $\|\sum_i(D_i A)^2\|_{\rm op}\le C/N$. By self-adjointness, (3) bounds the compression of $Y$ to the band. Since $Y$ can shift a grade by at most four we get the one-sided bound
$$
\|Y\Pi_{[p]}\|\le C\sqrt{(p+4)/N},\qquad p\le N/4.
\tag{4}
$$
The norm here acts on Hilbert–Schmidt space. For fixed $b_*>0$, choose $\delta>0$ so small that the right side is $\le b_*/2$ through $p\le 2\delta N$. Then for $m=\lfloor\delta N/4\rfloor$,
$$
\|\mathbf1_{\{|Y|\ge b_*\}}\Pi_{[\delta N]}\|
\le b_*^{-m}\|Y^m\Pi_{[\delta N]}\|\le 2^{-m}.
\tag{5}
$$
All these bounds apply pointwise throughout the good region.

## The outgoing wave

Write $\Psi_t=\mathcal F_J(gU_t)$ with $g^2$ standard Gaussian density. By the last section of [the strengthened propagation proof](sharpen.md), on $a\le t\le c_0N^2$ the squared mass with $Y<b_*$ is $O(e^{-c\sqrt N})$ for a sufficiently small fixed $b_*>0$. The squared mass outside the good region is $O(e^{-cN})$ by finite propagation. For the remainder use the adjoint of (5). Plancherel, with the grade projection commuting with Fourier transformation, yields
$$
\sup_{a\le|t|\le c_0N^2}\mathbb E\|\Pi_{[\delta N]} U_t\|_2^2\le C e^{-c\sqrt N}.
\tag{6}
$$
Adjunction handles negative times. On the event $\|B\|_{\rm op}\le CN$, of failure probability $O(e^{-cN})$, the projected unitary is $CN$-Lipschitz in time. Using a mesh of spacing $e^{-2b\sqrt N}$ and Markov's inequality in (6), with $b$ sufficiently small, proves (1). No count of the basis elements of the band is needed.

## Short time with a grade weight

We need control of the transition from $t=0$ to a small fixed time without a factor $\sqrt{\log N}$ in (2). Write $V(u)=e^{iuH}$ and $\mathcal N$ for Clifford grade. For a sufficiently small fixed $a>0$,
$$
\mathbb E\|2^{-\mathcal N/2}V(u)\|_2^2\le e^{-c u^2},
\qquad |u|\le a\sqrt N.
\tag{7}
$$
Indeed $2^{-\mathcal N}$ is the average of sign changes $\sigma$ with independent generator signs $\xi_i$ of mean $1/2$. Hence the left side is $\mathbb E_{\xi,J}\tau V(u)^* \sigma V(u)$. Use the Hilbert space of matrices with the state given by the unit matrix as a unit vector. This is the averaged characteristic function in that state of
$$
M^{-1/2}\sum_e J_e(\xi_e R_{Q_e}-L_{Q_e}),\qquad
\xi_e=\prod_{i\in e}\xi_i,\quad M=\tbinom N4.
$$
The second cumulant is $2(1-2^{-4})$. Every word has magnitude bounded by two to its length, and moments of disjoint supports factorize. Indeed the left and right quartics commute between disjoint supports, the normalized matrix trace factors there, and the independent site signs do too. Thus the connected Wick-pair proof of (2) in [the scalar local law](local-law.md) applies verbatim with sign expectation included in the state on each word. In particular the cumulants of even orders $2m\ge4$, divided by $(2m)!$, are bounded by $C^m N^{1-m}$. Odd cumulants vanish by Gaussian symmetry. Summing the series as there proves (7). For the high grades use
$$
\|2^{-(N-\mathcal N)/2}V(u)\|_2^2
\le 2^{-N/2}+\|\mathbf1_{\{\mathcal N>N/2\}}V(u)\|_2^2 .
$$
The second term is $O(e^{-c N})$ in expectation for this range, by truncating the exponential below $N/8$ factors on $\|H\|_{\rm op}\le C\sqrt N$ and decreasing $a$. On the complementary event use unitarity.

Consequently for $p\le d\sqrt N$ and $|u|\le a\sqrt N$,
$$
\mathbb E F_p(u)\le C 2^p e^{-c u^2}+C e^{-cN},
\qquad F_p(u)=\|\Pi_{[2p]} V(u)\|_2 .
\tag{8}
$$
We claim that on a single event of probability $1-O(N^{-A})$,
$$
\int_{|u|\le a\sqrt N}\min(1,C_*3^p F_p(u))\,du\le C'\sqrt{p+1}
\tag{9}
$$
for fixed $C_*>0$ and all these $p$. Choose an absolute large $C_1$ so that (8) multiplied by $C_*3^p$ has integral at most $C e^{-c'(p+1)}$ outside $|u|\le C_1\sqrt{p+1}$ in this range. For $p\ge(\log N)/4$ enlarge $C_1$ depending on $A$ so that Markov and a union bound control the tail by one simultaneously. The central part costs just its length.

For $p\le(\log N)/4$, bound the integral outside $|u|\le C_A\sqrt{\log N}$ by one with the same probability, by (8). Inside, $F_p(u)$ is $|u|/\sqrt M$-Lipschitz in the Gaussian input by Duhamel and orthogonality of the quartics. Gaussian concentration and a mesh of spacing $N^{-5}$ give $F_p(u)\le\mathbb E F_p(u)+C_A N^{-2}\log N$ there. For interpolation in time use the Lipschitz bound $\|H\|_2\le 2$ on the usual norm event, and its expectation bound one for the mean. The additive error remains integrably negligible after multiplication by $3^p$. For the mean split at $C_1\sqrt{p+1}$ as above. This proves (9), with constants allowed to depend on the failure power.

## Uniform density bound and sharpness

For $X=\Pi_{[p]}X$ with $\|X\|_2=1$, $X^*X$ lies in the band $[2p]$ and has Hilbert norm at most $C_*3^p$. Indeed write $X$ as a sum of a low-grade matrix and parity times another, and use the fourth norm [Boolean inequality](rank.md) on each low part. Thus
$$
|\tau X^* X V(u)|\le \min(1,C_*3^p F_p(u)).
$$
At $a\sqrt N\le |u|\le c_0 N^{5/2}$ the bound is exponentially small in $\sqrt N$ by (1), choosing $d$ sufficiently small. Combining with (9), the integral of this absolute characteristic function up to this cutoff is $O_A(\sqrt{p+1})$ uniformly. For intervals of length $1/(c_0 N^{5/2})$ majorize the indicator by a constant times a translate of the squared sinc with triangular Fourier transform supported in this range. The Fourier supremum of the majorant is $O(N^{-5/2})$. Cover general intervals by these to obtain (2).

The square-root dependence cannot be improved uniformly even for windows centered at zero. For $p\ge8$ put $m=\lfloor p/8\rfloor$, and let $T_j$ here denote the Chebyshev polynomial of the first kind. Choose a large absolute $C_2$ and set
$$
X=\frac1{m+1}\sum_{j=0}^{m}(-1)^j T_{2j}(H/(C_2\sqrt m)).
$$
The degree in the Majoranas is at most $8m$. On $|x|\le C_2\sqrt m$ the corresponding scalar polynomial is the average of $\cos(2j\arcsin(x/(C_2\sqrt m)))$. Its modulus is at most $\min(1,C/(\sqrt m |x|))$ by summing a geometric series. It is at least $1/2$ for $|x|\le c/\sqrt m$. Outside this range of definition of the arcsine the polynomial is bounded by $(2|x|/(C_2\sqrt m))^{2m}$. With overwhelming probability, simultaneously for the required $m$ we have $\|H\|_{4m,\tau}\le C_3\sqrt m$ by the scalar Wick upper bound and Gaussian concentration. Here the Schatten norm is $O(N^{-1})$-Lipschitz since the operator norm is so by [the partial transpose estimate](rank.md). Thus the exterior contribution to $\tau X^*X$ is at most $2^{-4m}$ on choosing $C_2\ge4C_3$. In the interior use [the upper counts](tilt.md) on the central interval of length $2/\sqrt m$ and successive dyadic annuli, obtaining $\tau X^* X\le C/\sqrt m$. For a centered interval of length $C_4 N^{-5/2}$ with $C_4$ sufficiently large the lower counts give $\tau P_I X^*X\ge c h$. This proves sharpness, also for the positive-sector version by trace equality. For smaller fixed $p$ use the identity.

## Replacement at ultra-short widths

We record a consequence of (1) for spectrally narrow tests. Use $B$ units again. If two integrable functions have integrable Fourier transforms whose difference is supported on $a\le |t|\le c_0 N^2$, then on the event of (1)
$$
\|\Pi_{[\delta N]}(F(B)-G(B))\|_2
\le \frac{e^{-b\sqrt N}}{2\pi}\|\widehat F-\widehat G\|_1 .
\tag{10}
$$
Use the continuous representatives in Fourier inversion. The estimates permit both functions to be chosen after observation of the sample. In particular, for any positive-sector matrix $X$ of even grades $\le p\le d\sqrt N$ and block Hilbert norm one, their pairings with $X^*X$ agree up to $C e^{-b\sqrt N/2}\|\widehat F-\widehat G\|_1$ after decreasing $d$. This follows by extending by zero and using the same fourth norm inequality as above. At a sharp endpoint there is an additional boundary error, since the frequency range is finite. Nor does (10) control test matrices concentrated on grades near $N/2$.
