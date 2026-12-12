# Uniform transfer out of any vector by a growing number of sites

A different auxiliary space in the [momentum smoothing argument](smoothing.md) gives an estimate in ordinary operator norm on the spinors. Here the initial vector may be an arbitrary function of the sample and the interval. The number of sites in the transition must grow for a vanishing error. In particular this does not supply the operator bound one would want for four fixed sites.

## Statement

Write $B=\sqrt N H$, $\Gamma_A$ for ordered products of distinct Majoranas and
$$
S_r(X)=\binom Nr^{-1}\sum_{|A|=r}\Gamma_A^* X\Gamma_A .
$$
For all fixed $A_0>0$, with probability at least $1-N^{-A_0}$, simultaneously for every interval $I$ of length $h$ in $B$ units, every $2\le r\le N/2$ and every unit vector $v$ of the full spinor space,
$$
\boxed{\quad
\binom Nr^{-1}\sum_{|A|=r}\|\mathbf1_I(B)\Gamma_A v\|^2
\le C_{A_0}\left(
h\sqrt{\frac{N\log(eN/r)}{r}}+\frac1r
\right).
\quad}
\tag{1}
$$
There is no parity restriction in this version. Even $r$ preserves the original sector. For $r>N/2$ one can replace $r$ on the right by $N-r$ when $N-r\ge2$, by taking complements since parity commutes with $B$.

For a predetermined complex vector subspace of dimension $d$ the last summand of (1) may be replaced, uniformly over its unit vectors, by
$$
\frac1{r^2}+\frac{\log d+\log N}{Nr}.
\tag{2}
$$
For $r\asymp N$ the full-space estimate is $O(h+1/N)$. In particular the estimate concerns the probability of transition from a single energy eigenstate, without any lower bound on the number of eigenstates in $I$. It is an upper bound only.

## An auxiliary momentum on exterior powers

View the full Clifford matrix Hilbert space as $\bigwedge^*\mathbb C^N$ by the orthonormal basis $\Gamma_A$. Left multiplication by $\gamma_i$ acts as exterior creation plus annihilation at $i$. On $\mathcal E_r=\bigwedge^r\mathbb C^N$ let $D_e$ be the orthogonal compression of left multiplication by $Q_e=-\Gamma_e$. With
$$
M=\binom N4,\quad \sigma=\sqrt{N/M},\quad
d_r=\binom r2\binom{N-r}2
$$
we have
$$
\sum_e D_e^2=d_r I,\qquad
\left\|\sum_e b_e D_e\right\|_{\rm op}\le C r\|b\|_{\ell^2}
\quad\text{for real }b.
\tag{3}
$$
Indeed $D_e$ is the signed flip of two occupied and two unoccupied sites, zero unless exactly two are occupied. For the second bound use [Christiansen, Hilbert-Schmidt Estimates for Fermionic 2-Body Operators, v2](https://arxiv.org/abs/2305.00834v2), the two-body Hilbert–Schmidt bound $\|\gamma_2^\xi\|_{\rm HS}\le\sqrt5\,r$ for a unit $r$-particle vector $\xi$. In the paper's convention the entries in the product basis are expectations of two creations followed by two annihilations, with trace $r(r-1)$. Each $\langle\xi,D_e\xi\rangle$ is a signed sum of six such entries with distinct sites, since normal ordering introduces no contractions. Each selected entry identifies its quartet, and the six choices have distinct creation sets. Thus the sum over $e$ of the squared absolute expectations is at most $6\|\gamma_2^\xi\|_{\rm HS}^2$. Take Cauchy–Schwarz and the supremum over $\xi$. This is the only external many-particle estimate used here.

Set
$$
Y_r(p)=\frac1{\sigma d_r}\sum_e p_e D_e .
$$
It is $C/(\sqrt N r)$-Lipschitz in operator norm by (3). For $p$ Gaussian with per-coordinate variance $1/4$, outside probability $O(N^{-A})$ for arbitrary fixed $A$,
$$
\|Y_r(p)\|_{\rm op}\le b_r=C_A\sqrt{N\log(eN/r)/r}.
\tag{4}
$$
For a direct moment proof, let $W=\sum p_e D_e$. Gaussian integration by parts gives
$$
\mathbb E\operatorname{Tr} W^{2m}
=\frac14\sum_{j=0}^{2m-2}\sum_e
\mathbb E\operatorname{Tr} D_e W^j D_e W^{2m-2-j}
\le \frac{(2m-1)d_r}4\mathbb E\operatorname{Tr} W^{2m-2}.
$$
To see the inequality, diagonalize $W$ and dominate the product of two absolute eigenvalue powers by the weighted mean of their powers $2m-2$. Then sum the matrix entries of the $D_e$ using (3), treating $m=1$ directly. Use $m=\lceil C'_A r\log(eN/r)\rceil$ to absorb the dimension and obtain (4) by Markov, since $\sigma^2d_r\asymp r^2/N$.

## The current on the product space

Let $\mathcal S$ denote the spinor space and use the evolution $\mathcal U_s=I_{\mathcal E_r}\otimes e^{isB}$ on $\mathcal E_r\otimes\mathcal S$ over Lebesgue measure in $J$. In the momentum identity for $Y_r\otimes I$, the current is the constant matrix
$$
\mathcal K_r=\frac1{d_r}\sum_e D_e\otimes Q_e .
$$
Define the isometry $V_r:\mathcal S\to\mathcal E_r\otimes\mathcal S$ by
$$
V_r v=\binom Nr^{-1/2}\sum_{|A|=r}|A\rangle\otimes\Gamma_A v .
$$
Then
$$
\mathcal K_r\ge V_r V_r^*-\frac C{r^2}I .
\tag{5}
$$
In fact conjugate by the unitary with diagonal blocks $\Gamma_A$. Every nonzero sign in $D_e$ is exactly the sign of $Q_e\Gamma_A$ relative to $\Gamma_{A\triangle e}$. It therefore occurs twice and disappears. The current becomes $A_2/d_r$ tensored with the identity, with $A_j$ the adjacency matrix on $r$-sets differing in $j$ sites removed and $j$ added. The isometry becomes the constant embedding. Counting the intermediate neighbor gives
$$
A_1^2=r(N-r) I+(N-2)A_1+4A_2 .
$$
The eigenvalue on the constants of $A_2/d_r$ is one, and completing the square gives a lower bound $-C N^2/d_r$ on the orthogonal complement. This proves (5).

## Spectral localization

Use the same Fourier projection as in [the smoothing argument](smoothing.md), now with band $\|Y_r(p)\|_{\rm op}\le b$. During a time $s$ its parameter increases by at most $C|s|/(Nr)$, since the physical wave has speed $O(N^{-1/2})$ and (3) bounds the Lipschitz constant. In the Hilbert space of square-integrable functions of $J$, (5) and the current identity imply
$$
\int_{-L}^L\|V_r^*\mathcal U_s X\|^2\,ds
\le C(b+L/r^2)\|X\|^2
$$
for inputs in that band. Indeed the two endpoints cost $2b+CL/(Nr)$ and the loss in (5) costs $CL/r^2$.

For the same real band-limited majorant $F=\varphi((B-x)/h)$ as in [the duality calculation](smoothing.md), this gives
$$
\big\langle W,V_r^*(I\otimes F^2)V_r W\big\rangle
\le C(hb+r^{-2})\|W\|^2
$$
for spinor-valued $W$ in that band. Test $(I\otimes F)V_r W$ against inputs with band $b+C/(hNr)$, and use Cauchy–Schwarz in time as in (8) there. The operator in the quadratic form is precisely $S_r(F^2)$.

For completeness, take any deterministic orthogonal projection $P$ of rank $d$ on $\mathcal S$. Each multiplication by $P S_r(F^2)P$ costs $C/(hNr)$ in band width. Start with the Fourier truncation of $g$ to the band $b_r$ in (4), where $g^2$ is Gaussian density. Its square modulus differs in total variation from Gaussian density by $O(N^{-A/2})$ by (4) and Cauchy–Schwarz. At power $m$ the enlarged band parameter is at most $b_r+C m/(hNr)$. As in (9)–(10) of [the smoothing argument](smoothing.md), the trace of power $2m$ integrated against the truncated density is at most
$$
d\,[C(h b_r+r^{-2}+m/(Nr))]^{2m}.
$$
Take $m=\lceil \log d+(A_0+25)\log N\rceil$ and $A>2(A_0+25)$. Transfer the exceptional event after Markov's inequality. Sum over $r$ and over a polynomial mesh of intervals down to length $N^{-4}$ as there. The extra cost $N^{-4} b_r$ is absorbed by $r^{-2}$. This proves (2), and (1) follows from $\log\dim\mathcal S=O(N)$.
