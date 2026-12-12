# The slow spectrum of the actual quartet transition matrix

On the positive parity block with $D=2^{N/2-1}$, take any orthonormal eigenbasis of the original $H$. Define
$$
K_{ij}=\frac1M\sum_e|\langle u_i,Q_e u_j\rangle|^2,\qquad
\mathcal A=N(I-K),\qquad 0=\alpha_0\le\alpha_1\le\cdots\le\alpha_{D-1},
$$
where $\alpha_j$ are the eigenvalues of $\mathcal A$. Use uniform probability on the labels, with energies $\lambda_i$. Powers of this $K$ describe repeated measurements in the energy basis. The matrix also occurs in the actual resolvent integration by parts, where a single step is used.

## Theorem

Let $J_N=\lfloor N^{1/2000}\rfloor$. With probability $1-O(N^{-A})$ for any fixed $A>0$, at sufficiently large sizes,
$$
\max_{0\le j\le J_N}|\alpha_j-32j|\le N^{-1/500}.
\tag{1}
$$
These eigenvalues are simple. Choosing the sign of the normalized real eigenfunction $v_j$ suitably,
$$
\left\|v_j-h_j\right\|_{\ell^2(D^{-1})}\le N^{-1/1000},\qquad
h_j=\operatorname{He}_j(\lambda)/\sqrt{j!},
\tag{2}
$$
where $\operatorname{He}_j$ is the probabilists' Hermite polynomial. In particular the gap of $K$ is exactly $1-\kappa_4$ with eigenfunction $\lambda$, where $\kappa_p$ is the quartet conjugation eigenvalue at grade $p$ as in [the deterministic bound](rank.md). Here $\kappa_p$ denotes a channel eigenvalue, distinct from scalar cumulants.

For fixed $s>0$ we also have in probability in $\ell^2$ operator norm
$$
\left\|K^{\lfloor sN\rfloor}-\sum_{j=0}^{J_N}e^{-32js}
h_j\langle h_j,\cdot\rangle\right\|\to0.
\tag{3}
$$
An operator norm estimate in this normalization alone does not imply relative accuracy for a single entry with equilibrium value $1/D$.

## Commutation and degree

Identify a label vector with the diagonal operator $X$ in the energy basis. Use the isometry of the block matrix space with the sum of even Clifford grades $0\le p\le n-1$, $n=N/2$, via normalized trace as in [the low-rank note](rank.md). Write $X_p$ for the grade components. Compression of $S_4$ to the diagonal algebra gives $K$, so
$$
\mathcal E(X)=\langle X,\mathcal A X\rangle=\sum_p e_p\|X_p\|^2,\qquad
e_p=N(1-\kappa_p).
$$
We have
$$
c p\le e_p\le 8p,\qquad e_p=8p+O(p^2/N).
\tag{4}
$$
Indeed $1-\kappa_p$ is twice the probability of odd intersection with a uniform quartet, bounded above by twice the expected intersection and below by twice the probability of one hit. Contributions from multiple hits cost $O(p^2/N^2)$. Also $\kappa_p\ge-C/N^2$ by the quartic polynomial in [the escape proof](escape.md).

Use $L,F,C,P_p$ from [the positive commutator calculation](ladder.md). The equation $[B,X]=0$ gives
$$
F X_{p-4}+F^* X_p=0
\quad (2\le p\le L,\ p\text{ even}),
\tag{5}
$$
with missing grades set to zero. The folding of high degrees by complementary supports cannot enter this range since the commutator shifts the degree by two. Put $w_p=\|F X_p\|^2$ and $m_p=\|X_p\|^2$. Then $w_p-w_{p-4}=\langle X_p,[F^*,F]X_p\rangle$, also at zero. Thus (1)–(2) of [that calculation](ladder.md) imply
$$
\begin{aligned}
w_p-w_{p-4}&\ge \frac{2}{3(p+3)}w_p-C_0 N^{-1/3}m_p,\\
w_p-w_{p-4}&\ge \|(I-P_p)X_p\|^2-C_0 N^{-1/3}m_p .
\end{aligned}
\tag{6}
$$
The raising bound there also gives $w_p\le C_1(p+3)p m_p$ for $p\ge2$.

For $p\le L/2$ select $L/2\le q\le L$ congruent to $p$ modulo four with $w_q\le C\mathcal E(X)$. This is possible since the sum of $w_q/(q+3)$ is controlled by (4), and the weights on this progression have sum bounded below. Iterate the first inequality in (6) backwards. The product of the factors $1-2/(3(j+3))$ from $j=p+4$ through $q$ in steps of four is at most $C((p+3)/L)^{1/6}$ by a harmonic sum. The error terms have sum at most $C_0 N^{-1/3}\|X\|^2$. Consequently
$$
w_p\le C\left(\frac{p+3}{L}\right)^{1/6}\mathcal E(X)+C N^{-1/3}\|X\|^2 .
$$
Telescoping the second inequality in (6) in both residue classes proves for $4\le l\le L/2$
$$
\boxed{\quad
\sum_{p\le l}\|(I-P_p)X_p\|^2
\le C\left(\frac{l+3}L\right)^{1/6}\mathcal E(X)+C N^{-1/3}\|X\|^2 .
\quad}
\tag{7}
$$
The assertion allows arbitrary diagonal functions depending on the entire sample. Taking $l$ of order $L^{1/7}$ and estimating the higher grades by (4) bounds the total squared distance to the low wedge-power lines by $O((\mathcal E(X)+\|X\|^2)L^{-1/7})$.

## Eigenvalues

The polynomial space $\mathcal V_j=\operatorname{span}(1,H,\ldots,H^j)$ has dimension $j+1$ almost surely in the range considered by [simplicity](compression.md). It has no grades above $4j$, so min-max gives $\alpha_j\le32j$ by (4).

For the reverse bound choose a unit $X$ in the span of the first $j+1$ eigenvectors of $\mathcal A$ orthogonal in the matrix space to $b^{\wedge i}$ for $0\le i<j$. This imposes just $j$ conditions. Then $\mathcal E(X)\le32j$ and the squared mass below grade $4j$ is at most
$$
C\left(j((4j+3)/L)^{1/6}+N^{-1/3}\right)
$$
for $j\ge1$ by (7). At every even $p\ge4j$, (4) gives $e_p\ge32j-O(j^2/N)$ by using the coarse bound above a sufficiently large fixed multiple of $j$. Thus
$$
32j-C\left(j^2((4j+3)/L)^{1/6}+jN^{-1/3}+j^2/N\right)
\le\alpha_j\le32j .
\tag{8}
$$
For $j\le J_N+1$ the error is $O(N^{-3/1000})$ since $2/2000+(1/2000-1/40)/6<-3/1000$. This proves (1), simplicity through $J_N$ and the exact first gap by $S_4 H=\kappa_4 H$. All subsequent eigenvalues of $K$ lie in $[-C/N^2,1-\alpha_{J_N+1}/N]$.

## Eigenfunctions

Let $g_j$ be the orthonormal empirical polynomials with positive leading coefficient. Denote by $E_j$ the orthogonal projection onto the first $j+1$ eigenvectors of $\mathcal A$ in label space. For $j\le J_N$ trace comparison gives
$$
\operatorname{Tr}((I-E_j)P_{\mathcal V_j})
\le \frac{\sum_{i=0}^j (32i-\alpha_i)}{\alpha_{j+1}-\alpha_j}
=O(N^{-1/400}) .
\tag{9}
$$
Indeed $\mathcal E(g_i)\le32i$ by (4). In the eigenbasis of $\mathcal A$ every unit of weight lost below the cutoff is replaced above at a cost at least the denominator in (9). Since the two projections have equal ranks, the squared Hilbert–Schmidt norm of their difference is twice the left side. Comparing the projections at $j$ and $j-1$ now shows $g_j$ is within $O(N^{-1/800})$ of a signed $v_j$ in label norm.

Below we prove on the stated event that
$$
\sum_{i,l\le J_N}|\langle h_i,h_l\rangle-\mathbf1_{i=l}|=O(N^{-1/6}).
\tag{10}
$$
Inverting the Gram matrix below $j$ to project $h_j$ off $\mathcal V_{j-1}$ and normalizing then gives $\|h_j-g_j\|=O(N^{-1/6})$. This completes (2) by (9). Finally (3) follows by spectral calculus using (1)–(2), the bound on the complementary eigenvalues and the summability of $e^{-32js}$.

## The empirical Hermite Gram matrix

For any fixed positive integer $k$, consider $k$ conditionally independent uniform spectral samples of the same matrix. Their joint moment generating function is
$$
\mathbb E\prod_{\nu=1}^k\tau_+ e^{z_\nu H}
=\exp\left(\tfrac12\sum_{\nu} z_\nu^2+R(z)\right).
$$
The formal series $R$ has terms of even degree $2m\ge4$ only. The sum of absolute coefficients at each such degree is bounded by $C_k^m N^{1-m}$. Indeed replace all the individual positive traces by the full normalized ones by the parity-exchanging antiunitary. The [connected-chord proof](local-law.md) applies to the sum of the $k$ tensor copies with coefficients $z_\nu$. For specificity give each position a color indicating its trace. The subword expectation of disjoint components of the chord graph factors within each trace since disjoint Clifford supports cannot cancel and the subword of a component in a given trace must have empty symmetric difference. Each quartet is even, so the components with disjoint supports commute in each trace, including for chords whose ends have different colors. The same partition cancellation and spanning-tree bound as in that proof now apply for each coloring separately, with $k^{2m}$ choices. The quadratic term displayed above uses $\tau H=0$ identically and $\mathbb E\tau H^2=1$.

Take an even fixed $k$ and $0\le i,l\le J_N$. In the product of $k$ copies of the generating function for the two Hermite factors in a single trace, substitute $z_\nu=s_\nu+t_\nu$ and multiply by $\exp(-\sum_\nu(s_\nu^2+t_\nu^2)/2)$. The result is
$$
\exp\left(\sum_\nu s_\nu t_\nu\right)\exp R(s+t) .
$$
Subtracting $\mathbf1_{i=l}$ from each Gram entry before taking its $k$-th moment deletes all terms where some color is absent from $R$ factors. This follows by inclusion-exclusion, since the coefficient supplied by $\exp(s_\nu t_\nu)$ alone is exactly $\mathbf1_{i=l}$ after the normalizations. The desired term has exponents $(i,l)$ in each pair of variables with multiplier $(i!l!)^{1/2}$ per color. If $R$ factors supply exponents $(a,b)$ at a color, the remaining powers must both equal $q=i-a=l-b\ge0$, and the normalization cost is $\sqrt{i!l!}/q!\le J_N^{(a+b)/2}$. At total degree $d$ the needed terms have $d\ge k$. The sum of absolute coefficients of $R(s+t)$ of degree $2m\ge4$ costs at most $C_k^m N^{-m/2}$. Thus after exponentiating, the normalized contribution of degree $d$ is at most $(C'_k\sqrt{J_N}N^{-1/4})^d$, by summing ordered compositions of $d$ and dropping factorial denominators. It follows that
$$
\mathbb E|\langle h_i,h_l\rangle-\mathbf1_{i=l}|^k
\le C''_k(\sqrt{J_N}N^{-1/4})^k .
$$
Markov at $N^{-1/5}$ with a sufficiently large fixed even $k$, then the union bound, proves (10). This step only controls the sampled polynomial basis and is not a joint law of the ordered points.
