# Transfer from an adaptively selected endpoint

Here the random endpoint may depend on the whole Hamiltonian. Only the size of the selected family of eigenvectors is restricted. The result does not describe individual transitions between neighboring eigenvalues.

## Statement

Use $B_N=\sqrt{N a_N}H_N$ from [the transfer calculation](transfer.md). Let $\{u_i\}$ be any orthonormal eigenbasis, with eigenvalues $b_i$ of $B_N$, respecting parity. For a fixed grade $p\ge1$, put

$$
\pi_{i,p}=\binom Np^{-1}\sum_{|A|=p}\sum_j
|\langle u_i,\gamma_A u_j\rangle|^2\,\delta_{b_j-b_i}.
$$

The inner sum is over the full basis. Even $p$ stays inside the initial sector. In particular at $p=4$ and positive initial parity these are the transition probabilities for the actual quartic noise in the selected block. The limiting measure $\mu^{*p}$ has the [positive analytic density](transfer.md) denoted by $\rho_p$.

For every fixed $A_0,B_0>0$, $\epsilon>0$ and $p$, there is $c>0$ with the following property for large $N$. With probability at least $1-N^{-A_0}$ all but a fraction $N^{-B_0}$ of the eigenvectors in each sector satisfy simultaneously

$$
\sup_{|s|\le c\log N}
|\widehat{\pi}_{i,p}(s)-f(s)^p|\le N^{-1/2+\epsilon},
\qquad
d_{\rm K}(\pi_{i,p},\mu^{*p})\le C/\log N .
\tag{1}
$$

The exceptional subset may depend on the eigenbasis. The event works for all choices of basis respecting parity. Consequently any family of at least $D N^{-b}$ eigenvectors in the positive block, for fixed $b$, has the same $O(1/\log N)$ error for its average transition distribution on this event, by taking $B_0>b+1$. The family can be selected after seeing $H_N$. In particular for $p=4$, any intervals $I$ of scaled differences with $|I|\log N\to\infty$ have transition mass $\int_I\rho_4+o(|I|)$ for such averages. This gives a relative estimate for intervals in a fixed compact set.

## Matrix moments

Take $U_s=e^{isB_N}$ and write $T$ for conjugation averaged over individual Majoranas. Define

$$
R_p(s)=(T^p U_s)U_{-s},\qquad m_p(s)=\mathbb E\tau R_p(s).
$$

Here $\tau$ is the full normalized trace. Adjoints in expressions at complex time will mean analytic continuations of the real-time adjoints. We prove that for each fixed integer $k\ge1$ and each $0<\epsilon<1/2$, after reducing $c>0$ depending on $k,p,\epsilon$,

$$
\sup_{|s|\le c\log N}\mathbb E\tau |R_p(s)-m_p(s)I|^{2k}
\le C_{p,k,\epsilon} N^{-k+k\epsilon}.
\tag{2}
$$

Expand each uncentered factor as the average over $p$ independent indices, with replacement, of $V U_s V^*U_{-s}$ where $V$ is their ordered monomial, or the adjoint $U_s V U_{-s}V^*$ for an adjoint factor. In both cases only one evolved monomial needs to be Taylor expanded, using nested commutators. Consider a trace of a word of $r$ such factors, with specified adjoint signs. For a subset of factors use the moment obtained by keeping their relative order and taking the same normalized trace and disorder expectation. Define scalar joint cumulants of these ordered subwords by the ordinary partition formula on factor labels. This is combinatorial Möbius inversion on all partitions, with no assumption that the operators commute and no use of free cumulants.

For a Taylor coefficient of total order $2m$, Wick pair all the commutator positions in the individual lists. The size factor is $N^{-pr-3m}$ times a constant for each term of the uncentered moment. Treat the $p$ sites of each factor as a single marked edge of size at most $p$, and include a four-site edge for each Wick pair. The normalized trace depends only on the equality pattern of all labels. This holds even when commutators in different factors are paired to each other, since each physical letter occurs an even number of times in the total product. Every first use must meet an already present site, so the number of distinct sites is at most $pr+3m$.

In a product over a partition of the factors, a given global pairing is admissible only when the two positions in every pair belong to factors in a common block. The Taylor factorials belong to the individual lists and do not depend on that partition. If the physical hypergraph is disconnected, admissibility depends only on the restriction of the partition to each connected component. The trace products also have this property. Each factor is even, and the normalized trace over disjoint physical supports factors. In taking products of expectations across blocks, coincident physical labels are allowed. Thus the same Möbius cancellation as in [the form factor argument](form-factor.md) kills all disconnected graphs. A nonzero component contains a marked factor by the first-use condition. In a connected graph the number of sites is at most $1+(p-1)r+3m$ by adding its edges in a connected order. Counting the assignments by falling factorials proves that the joint cumulant coefficient is a polynomial in $1/N$ of degree at most $pr+3m$, divisible by $(1/N)^{r-1}$.

Centering the individual factors by their scalar means deletes singleton blocks, by the partition formula for ordered moments (a scalar multiple of the identity in any slot has zero joint cumulant of order at least two). At real times the means of both orientations agree, since $m_p$ is the real characteristic function in (2) of [the form factor note](form-factor.md). The $2k$ centered factors in the trace of the $2k$-th absolute power therefore give coefficients of degree $\le 2pk+3m$ divisible by $(1/N)^k$.

## A uniform analytic strip

For fixed $p,k$ there is a strip of positive width on which the analytic moments just used are uniformly bounded. Here is a direct proof. Use the noncommutative $L^{2k}$ norm $(\mathbb E\tau |X|^{2k})^{1/(2k)}$. For any monomial $V$ of grade at most $p$ and any integer $j\ge1$,

$$
\|\operatorname{ad}_{B_N}^j V\|_{2k}^{2k}
\le(2kj-1)!![16(p+3kj)]^{kj}.
$$

This is the Wick counting bound of [the transfer note](transfer.md) with $2k$ lists instead of one. The first use of each pair must touch the current support in its own list. The union of sites used across all lists remains of size at most $p+3kj$ because the initial monomial is common. Take conjugate lists in their commutator application order. Each nonzero term is bounded by the product of the commutator factors. Consequently $\|\operatorname{ad}_{B_N}^j V\|_{2k}\le j! C_{p,k}^j$. For complex $s$ the imaginary-time series thus converges with uniformly bounded norm on $|\Im s|\le1/(2 C_{p,k})$, and the real part acts by isometric conjugation. Hölder's inequality bounds the trace of a product of up to $2k$ factors there, including the centered versions.

Map this fixed strip to the disk as in [the polynomial estimate](form-factor.md). For $L=\lfloor N^\delta\rfloor$, $0<\delta<\epsilon/10$, the first $L+1$ coefficients have degree at most $C_{p,k}L$ in $1/N$, and are divisible by $(1/N)^k$. Their values at all physical sizes are bounded by a constant from the strip. Equation (4) of that note bounds their sum at the selected size by $C L (C L^4/N)^k$. Reducing $c$ in (2) makes the remaining geometric tail smaller than any inverse power of $N$, because $1-|\zeta|\ge N^{-\delta/2}$ on this shorter logarithmic time interval. This proves (2). The same degree estimate applied to $m_p(s)$ minus its constant-in-$1/N$ limit gives an error $O_{p,k}(L^5/N)$ there. The limit is $f(s)^p$, since repeated root sites have probability $O_p(1/N)$ and the fixed-grade transfer calculation applies. Here and in the displayed bound $p,k$ in subscripts indicate dependence of constants only.

## Spectral selection

Let $S_p$ denote the average over distinct sites. The norm difference between $(S_pU_s)U_{-s}$ and $R_p(s)$ is at most $p(p-1)/N$ at real times by the probability of repeated indices and unitarity. The diagonal entries of the former in the chosen eigenbasis are $\widehat\pi_{i,p}(s)$. For any matrix $X$,

$$
\frac{1}{2D}\sum_{i=1}^{2D}|\langle u_i,Xu_i\rangle|^{2k}
\le\tau |X|^{2k}
$$

by Cauchy–Schwarz and scalar Jensen in the spectral measure of $X^*X$. This holds for every eigenbasis. Use a mesh of step $N^{-6}$ in $|s|\le c\log N$. The derivative of $(S_p U_s)U_{-s}$ is bounded in operator norm by $2\|B_N\|$, which is at most $2N^3$ outside a Gaussian exceptional set of probability smaller than every inverse power of $N$, since $\|B_N\|\le\sqrt N\|J\|$. The limit has bounded derivative by its finite first moment. At a mesh point the expected upper bound on the fraction exceeding $\frac12 N^{-1/2+\epsilon}$ is $O_{p,k,\epsilon}(N^{-k\epsilon})$ by (2). Sum the deterministic trace bounds for the exceptional fractions over all mesh points, then apply Markov's inequality once to their sum. Choosing $k\epsilon>A_0+B_0+10$ proves the first part of (1), including the simultaneous choice of the family. One may decrease $\epsilon$ initially if necessary.

Finally apply Esseen smoothing against the bounded density $\rho_p$. For $|s|\le N^{-5}$ the difference of characteristic functions is bounded by $C N^3|s|$ on the norm event. From $N^{-5}$ to $c\log N$ the weighted integral of the first bound in (1) is $O(N^{-1/2+\epsilon}\log N)$ with $\epsilon<1/2$. The remaining smoothing error is $O(1/\log N)$. This proves the second bound.

Even this selection result permits a single exceptional eigenvector in a microscopic window. The $O(1/\log N)$ error also does not resolve exponentially small transfer probabilities.
