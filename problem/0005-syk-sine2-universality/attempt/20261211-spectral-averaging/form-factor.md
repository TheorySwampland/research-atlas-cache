# A real-time bound beyond the square-root scale

Consider the Hamiltonian and block in [Atlas #5](source.md). Write $\tau_\pm=D^{-1}\operatorname{Tr}_\pm$ and $\tau=(\tau_++\tau_-)/2$. For $u$ in the original units put $F_{N,\pm}(u)=\tau_\pm e^{iuH_N}$. The following estimates are for this normalized trace. No time average or energy average enters the form factor.

## Theorem

There is an absolute $c>0$ such that for every fixed $a>0$ and all sufficiently large target sizes,

$$
\sup_{a\sqrt N\le |u|\le c\sqrt N\log N}
\mathbb E |F_{N,\pm}(u)|^2
\ \le\ \exp(-c' N^{1/32}\log N).
\tag{1}
$$

The constant $c'>0$ can depend on $a$. The same estimate holds for the expectation of the supremum after reducing $c'$. We prove (1) by controlling the degree of a random Clifford monomial sampled from the squared coefficients of the propagator. This uses time analyticity of commutator moments and **polynomial dependence on reciprocal system size**. No analytic logarithm of the spectral characteristic function is needed on this window.

## A probability measure on monomials

Use $B_N=\sqrt{N a_N}H_N$ and the [transfer notation](transfer.md). Expand $U=e^{is B_N}$ in the orthonormal monomial basis of the full matrix algebra for normalized trace,

$$
U=\sum_{C\subset[N]} u_C\gamma_C,\qquad
\gamma_C=\prod_{j\in C}^{\nearrow}\gamma_j .
$$

At real $s$ the weights $\mathbb E|u_C|^2$ sum to one, and only even $C$ occur. Sample $C$ with these probabilities and put $Y=1-2|C|/N$. Then

$$
M_k(s)=\mathbb E Y^k
=N^{-k}\sum_{i_1,\ldots,i_k=1}^N
\mathbb E\tau(U V U^* V^*),
\qquad V=\gamma_{i_1}\cdots\gamma_{i_k}.
\tag{2}
$$

In fact conjugating an even monomial by $\gamma_i$ multiplies it by $(-1)^{\mathbf1_{i\in C}}$. Average the $k$ signs with replacement. In particular $M_1=\Phi_{N,1}$. Also

$$
\mathbb E|\tau_\pm U|^2\le2\Pr(|Y|=1).
\tag{3}
$$

Indeed $\tau_\pm U=\tau U\pm\tau(P_N U)$ involves just the empty and full monomials with unit-modulus coefficients.

## Divisibility in reciprocal size

Treat the functions in (2) as analytic using $U^*=e^{-is B_N}$ in the continuation. Let $x=1/N$. We show the following statements about their Taylor coefficients at $s=0$.

* The coefficient of $s^{2m}$ in $M_k$ is a polynomial in $x$ of degree at most $k+3m$, independent of the size at which it is evaluated. Odd powers vanish.
* For $k\ge1$, the coefficient of $s^{2m}$ in the ordinary $k$th cumulant of $Y$ is divisible by $x^{k-1}$.
* The coefficient of $s^{2m}$ in $C_{2k}(s)=\mathbb E(Y-M_1(s))^{2k}$ is divisible by $x^k$ and has degree at most $2k+3m$.

For the first statement expand the nested commutators of $V$ with $B_N$. A Wick pairing of the $2m$ positions introduces $m$ quartet labels. Use ordered quadruples of distinct sites, dividing by $4!$ for each pair. The ordering has no effect because changing the sign of a monomial changes both its occurrences. The overall size factor is $N^{-k-3m}$ times a size-independent factor. Make a hypergraph on the sites used, with $k$ marked singleton sites (the roots $i_j$, possibly coincident) and the $m$ quartets. A nonzero first occurrence of an edge must hit the union already seen, so every component has a root and the number $v$ of distinct sites is at most $k+3m$. A fixed equality pattern gives $(N)_v=N(N-1)\cdots(N-v+1)$ assignments. Its normalized trace and all commutator signs depend only on the pattern. Indeed one can simultaneously relabel the Majoranas, and all letters end paired after multiplication by $V^*$. These statements hold also when there are too few sites, since the falling factorial then vanishes. This proves the degree bound.

Here are details of the cumulant cancellation. Sum over partitions $\pi$ of the $k$ distinguishable roots with coefficients $(-1)^{|\pi|-1}(|\pi|-1)!$. In the product of moments for a partition, interleave the ordered commutator lists of its blocks in all possible ways. The common Taylor denominator $(2m)!$ and the number of interleavings give precisely the product of the separate Taylor denominators. Thus one may fix a global ordered pairing and all the physical labels, and then assign each Wick pair wholly to a block of $\pi$. The contribution for a block uses just its own subsequence and its own ordered product of roots. Pair labels in different blocks may coincide. They must not be forced distinct.

If the global incidence hypergraph is disconnected, let $\sigma$ be the partition of root labels by its components. A component having no root gives zero for every block assignment by the first commutator in that component. Otherwise, after summing over assignments of pairs to blocks, the contribution depends on $\pi$ only through $\pi\wedge\sigma$. To verify this, a pair in a component can use only a block containing a root of that component, since otherwise the first commutator for that block there vanishes. The assignments within a component now depend only on the restriction of $\pi$. Disjoint components commute through one another's even quartics. The commutator on the product of the root words acts exactly on the corresponding component, and the root reordering signs cancel against the adjoint root product. Each paired component returns a scalar times its original word. The contribution therefore factors over components.

For a proper partition $\sigma$, the sum of the cumulant coefficients against any function of $\pi\wedge\sigma$ is zero. Indeed such functions are spanned by $\mathbf1_{\theta\le\pi\wedge\sigma}$ with $\theta\le\sigma$ in refinement order. The sum over $\pi\ge\theta$ of the coefficients is zero for $\theta$ strictly below the one-block partition, by partition-lattice Möbius inversion. Only connected hypergraphs survive. They use $v\le1+3m$ sites, including the case of a single site with no edges. Each resulting factor $N^{-k-3m}(N)_v$ is divisible by $x^{k-1}$.

Finally the moment-cumulant formula for the centered variable uses no singleton blocks. A partition of $2k$ roots therefore has at most $k$ blocks, so the product of its cumulants has divisibility at least $x^k$. This proves all three statements without a bound on the number of diagrams as $k$ grows.

## Recovering a small factor from the physical sizes

We use a scalar polynomial observation. Suppose $P$ has degree $\le l$ and $|P(1/N)|\le B$ on the entire progression $N=8j+2$, $j\ge1$. Choose $R$ in this progression with $64(l+1)^2\le R\le64(l+1)^2+8$. On $[0,1/R]$ the nodes and their limit $0$ have mesh at most $8/R^2$. Markov's polynomial inequality gives

$$
\|P'\|_\infty\le 2l^2R\|P\|_\infty ,
$$

also for complex coefficients by rotating to take the real part at a maximizing point. Approximating a maximum by a node shows $\|P\|_\infty\le 2B$. If $x^b$ divides $P$, iteration and Taylor's theorem yield for $N\ge R$

$$
|P(1/N)|\le 2B\left(\frac{C(l+1)^4}{N}\right)^b .
\tag{4}
$$

We have discarded a possible factor $1/b!$. The same inequality for $P(1/N)-P(0)$ with $b=1$ follows by using $P-P(0)$.

By (2) of [the transfer note](transfer.md), all $M_j$ are bounded by $C e^{j/3}$ on $|\Im s|<h=1/16$. The binomial expansion bounds $C_{2k}$ by $C_0^{2k}$ there for an absolute $C_0$. Use

$$
\zeta=\tanh(\pi s/(4h)),\qquad
s=(4h/\pi)\operatorname{artanh}\zeta .
$$

This sends the strip onto the unit disk. The coefficient of $\zeta^j$ in the centered function is still a polynomial in $x$ divisible by $x^k$ of degree $\le 2k+3\lfloor j/2\rfloor$, as it is a finite triangular combination of Taylor coefficients in $s$. Cauchy's inequality bounds its values on all physical nodes by $C_0^{2k}$. This is the reason for using the auxiliary normalization $B_N$ and for keeping a strip width independent of $k$.

Take $L=\lfloor N^{1/8}\rfloor$, $k=\lfloor N^{1/32}\rfloor$ and $|s|\le(\log N)/(256\pi)$. For real $s$, $1-|\zeta|\ge N^{-1/32}$. Apply (4) to each of the first $L+1$ coefficients, with degree $\le4L$ for large $N$. The remainder is bounded by a geometric series. Thus

$$
|C_{2k}(s)|
\le 2(L+1) C_0^{2k}\left(C_1 N^{-1/2}\right)^k
+C_0^{2k} N^{1/32}\exp(-L N^{-1/32})
\le \exp(-c_1 N^{1/32}\log N).
\tag{5}
$$

For $M_1$ the polynomial constant terms in $x$ give the Taylor coefficients in $\zeta$ of the limiting $f$, by the moment computation. Applying the same argument to the difference gives

$$
\sup_{|s|\le(\log N)/(256\pi)} |M_1(s)-f(s)|=O(N^{-3/8}).
\tag{6}
$$

For every fixed grade $p$ it also gives $|\Phi_{N,p}(s)-f(s)^p|=O_p(N^{-3/8})$ on this range. Indeed in the moment calculation with $p$ fixed distinct initial sites, only labels outside these sites are summed, giving $(N-p)_v N^{-3m}$ for $v\le3m$ new sites. Use $l=4L$ uniformly for these first coefficients at the target size, so all nodes with $N\ge R$ in (4) are eventually large enough for grade $p$.

## From the degree to the trace

By [the transfer theorem](transfer.md), $|f|$ is uniformly below one away from every fixed interval around zero. Equations (5)–(6) show that $\Pr(|Y|=1)$ is bounded by the right side of (5) times $C_a^{2k}$ for $a\le |s|\le(\log N)/(256\pi)$. Apply (3) and pass to $u=s\sqrt{N a_N}$, decreasing the constant at the upper endpoint. This proves (1).

For the uniform-in-time version, $|F_{N,\pm}'(u)|\le(\tau_\pm H_N^2)^{1/2}=\|J\|/\sqrt M$, by trace orthogonality. Except on an event of probability $e^{-c M}$ this is at most two. Use a net of mesh $\exp(-c' N^{1/32}\log N/4)$ and bound the expected maximum of the squared values by the sum over the net. The squared trace is always at most one. This proves the claimed improvement from pointwise expectations to the expected supremum.

The interval now reaches a growing multiple of $\sqrt N$. It is still much shorter than the inverse mean spacing if $c_N$ is of order one. In particular a small normalized form factor alone cannot identify the limiting point process.
