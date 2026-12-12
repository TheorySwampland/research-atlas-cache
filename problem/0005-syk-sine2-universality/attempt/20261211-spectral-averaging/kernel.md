# A local limit after repeated quartet measurements

We strengthen [the slow spectrum theorem](chain.md) to a kernel estimate between small sets of levels. Each set may have a stretched exponentially small fraction of the spectrum. The key step uses a high power of an eigenfunction difference localized to the bulk. Its small Dirichlet energy forces that power close to a low-degree function of the energy. This prevents the error from concentrating on very few labels.

## Theorem

Use the notation $K,\mathcal A=N(I-K),\alpha_j,v_j,h_j,D,\lambda$ of [the spectral proof](chain.md). Put
$$
\epsilon=1/100000,\qquad
M_r(x,y)=\frac1{\sqrt{1-r^2}}
\exp\left(\frac{2rxy-r^2(x^2+y^2)}{2(1-r^2)}\right),\qquad 0\le r<1 .
$$
This is the Gaussian transition density with mean $rx$ and variance $1-r^2$, divided by the equilibrium Gaussian density at $y$.

For fixed $R>0$, with probability $1-O(N^{-A})$ for any given $A$, simultaneously for all integers $l\ge N^{1-\epsilon}$ and all probability vectors $u,w$ supported in $|\lambda|\le R$ with largest mass at most $\exp(N^\epsilon)/D$,
$$
\boxed{\quad
\left|D\,u^\top K^l w-\sum_{i,j}u_i w_j
M_{\exp(-32l/N)}(\lambda_i,\lambda_j)\right|
\le C_R N^{-1/2000}.
\quad}
\tag{1}
$$
For example, take uniform weights on two arbitrary spectral intervals in a compact set, each containing at least $D\exp(-N^\epsilon)$ levels. The [lower count](tilt.md) guarantees this for all original widths at least a sufficiently large fixed multiple of $N^{-5/2}$. Formula (1) estimates the transition probability to the second interval divided by its actual fraction of levels. At times $l/N$ bounded below by a positive constant and with both windows shrinking to the center the result is $(1-\exp(-64l/N))^{-1/2}+o(1)$. If $l/N\to0$ the error in (1) is absolute on this normalized scale and does not claim relative precision on exponentially small Gaussian tails.

These are repeated applications of the actual quartet matrix with a measurement in the same energy basis at every step. The number of steps in (1) diverges, so the theorem does not determine the one-step microscopic covariance.

## A norm estimate for the diagonal algebra

We give the details since the diagonal compression in $K$ matters. For $X$ diagonal use the uniform label norm $\|\cdot\|_p$ and grade expansion in [the chain calculation](chain.md). There is an absolute $C$ such that
$$
\operatorname{Ent}(|X|^2)
\le C\big(\mathcal E(X)+\|X\|_2^2\big),\qquad
\mathcal E(X)=\langle X,\mathcal A X\rangle .
\tag{2}
$$
Entropy of $g\ge0$ is the uniform mean of $g\log g$ minus its mean times the logarithm of its mean. To see (2), let $\mathcal N$ be multiplication by grade in the block representative of the matrix space and $\mathcal D$ diagonal projection. For sufficiently large fixed $a$, consider $\mathcal D e^{-a z\mathcal N}X$. On $\Re z=0$ its label $2$-norm is bounded by $\|X\|_2$. On $\Re z=1$ its $4$-norm is at most $C_1\|X\|_2$. Indeed projection to diagonal is contractive by averaging conjugation with diagonal sign matrices. Each homogeneous component of grade $j$ costs at most $2^{1/4}3^{j/2}$ from normalized Hilbert to fourth norm by [the block Boolean bound](rank.md). Sum by Cauchy–Schwarz. Three-lines interpolation gives at $0\le t\le1$
$$
\|\mathcal D e^{-a t\mathcal N}X\|_{p(t)}
\le C_1^t\|X\|_2,\qquad \frac1{p(t)}=\frac12-\frac t4 .
$$
For example apply the scalar three-lines inequality after pairing with a dual unit vector whose absolute coordinates are raised to $p(t)'(1/2+z/4)$, preserving their phases and zero entries, where the prime denotes the Hölder conjugate. Differentiate at zero from the right with $\|X\|_2=1$. The derivative of the left side is $\operatorname{Ent}(|X|^2)/4-a\langle X,\mathcal N X\rangle$. This proves (2) by the lower bound in (4) of the chain calculation.

For the continuous-time Markov semigroup $P_s=e^{-s\mathcal A}$ this implies, for every finite $p\ge2$ with constants independent of $p,N$,
$$
\|P_{t_p} X\|_p\le C_2\|X\|_2,\qquad t_p=C_3\log(p-1)
\tag{3}
$$
with absolute constants. Indeed by positivity take $X>0$ first, vary $q(s)=1+e^{s/C_3}$ and differentiate $\log\|Y\|_q$ for $Y=P_s X$. The derivative is
$$
\frac{q'}{q^2}\frac{\operatorname{Ent}(Y^q)}{\mathbb E_{\rm label}Y^q}
-\frac{\langle Y^{q-1},\mathcal A Y\rangle}{\mathbb E_{\rm label}Y^q}.
$$
Reversibility and Cauchy–Schwarz on an interval of positive scalars give
$\langle Y^{q-1},\mathcal A Y\rangle\ge 4(q-1)\mathcal E(Y^{q/2})/q^2$
by summing the two-point inequality. Use (2) with $C_3$ sufficiently large and integrate the remaining $C q'/q^2$. Approximation and $|P_s X|\le P_s |X|$ finish (3).

## Controlling high powers on the bulk

Intersect the events in [the spectral proof](chain.md) and [the uniform jump bound](column.md). Write
$$
p=\lceil N^\epsilon\rceil,\quad j_0=\lfloor N^{3\epsilon}\rfloor,\quad
m=\lfloor N^{20\epsilon}\rfloor,\quad a=N^{5\epsilon}.
$$
We claim
$$
\boxed{\qquad
\|\mathbf1_{\{|\lambda|\le R\}}(v_j-h_j)\|_{2p}
\le N^{-1/1200}\qquad(0\le j\le j_0).
\qquad}
\tag{4}
$$
All estimates are uniform over these $j$. Denote $X=v_j-h_j$, $Z=(\mathcal A-\alpha_j)h_j$, and put
$$
w_i=\exp(-a\operatorname{dist}(\lambda_i,[-R,R])),\qquad b=\|wX\|_{2p}.
$$
The weights $w_i$ in this part are local cutoffs, not the terminal probabilities in (1).

### Size and residual

First
$$
\|X\|_2\le N^{-1/1000},\qquad
\|X\|_{2p}+\|h_j\|_{2p}+\|Z\|_{2p}
\le \exp(C(1+j)\log N).
$$
The first is (2) of [the chain result](chain.md). For $v_j$ use (3) at exponent $2p$ and $\alpha_j\le32j$. For $h_j$ the generating function for Hermite polynomials and $\|H\|\le C\sqrt N$ give even the stated supremum bound. For $Z$ use $\|\mathcal A\|_{2p\to2p}\le 2N$.

We will use
$$
\sup_{|x|\le R+2}\left|\frac{\operatorname{He}_k(x)}{\sqrt{k!}}\right|
\le C_R(1+k)^{1/4},\qquad
\sup_{|x|\le R+2}\sum_{k\le m}\frac{\operatorname{He}_k(x)^2}{k!}
\le C_R\sqrt{1+m}.
$$
These follow from Mehler's identity at $r=1-1/(m+1)$, stated and justified below, taking $m=k$ in the first inequality. For the normalized polynomial denoted also by $h_j(x)$, use $h_j'=\sqrt j h_{j-1}$, with the derivative of a constant zero.

On $|\lambda_i|\le R+1$ let $\Delta=\lambda_{i'}-\lambda_i$ for one step of $K$. By (1) of [the column calculation](column.md) and the explicit single-step coefficient,
$$
N\mathbb E_i\Delta=-32\lambda_i+O_R(N^{-1}),\qquad
N\mathbb E_i\Delta^2=64+O_R(N^{-1/2}),\qquad
\mathbb E_i e^{c\sqrt N|\Delta|}\le C.
$$
Taylor-expand $h_j$ to order two. The complement $|\Delta|>1$ costs $O(e^{-c'\sqrt N})$ even with the global polynomial bound above since $j\le j_0$. The cubic remainder after multiplication by $N$ costs $O_R((1+j)^{7/4}/\sqrt N)$. Using $x h_j'-h_j''=j h_j$ gives
$$
|Z_i|\le C_R\big(N^{-1/500}(1+j)^{1/4}+N^{-1/2}(1+j)^{7/4}\big).
$$
Outside this region $w\le e^{-a}$, so by the global bounds
$$
\|wZ\|_{2p}\le N^{-1/600},\qquad
\|\mathbf1_{\{|\lambda|> R+1\}}wX\|_{2p}\le e^{-a/2}.
$$

### Energy of a weighted power

Suppose $b\ge N^{-1/800}$, since otherwise (4) follows immediately. Let
$$
Y_i=w_i^p\operatorname{sgn}(X_i)|X_i|^p,\qquad
V_i=w_i^{2p}\operatorname{sgn}(X_i)|X_i|^{2p-1}.
$$
In particular $\|Y\|_2=b^p$. We show
$$
\frac{\mathcal E(Y)}{\|Y\|_2^2}\le C\big(p(\alpha_j+1)+p^4 a^2\big)\le C N^{14\epsilon}.
$$
For this use the scalar inequality, writing $x^{[k]}=\operatorname{sgn}(x)|x|^k$,
$$
(x-y)(s^2 x^{[2p-1]}-t^2 y^{[2p-1]})
\ge \frac c p |s x^{[p]}-t y^{[p]}|^2
-Cp(s-t)^2(|x|^{2p}+|y|^{2p})
$$
for $s,t\ge0$. Indeed split the coefficients into their average $(s^2+t^2)/2$ and half difference. The average part uses Cauchy–Schwarz on the oriented power derivatives, giving $(2p-1)/p^2$ times the squared difference of $p$-powers. For the other term use
$$
|x-y|(|x|^{2p-1}+|y|^{2p-1})
\le 2|x^{[p]}-y^{[p]}|(|x|^p+|y|^p)
$$
by separating equal and opposite signs. Apply Young's inequality and the triangle inequality for the weighted difference. This gives the displayed bound with absolute constants.

Sum the inequality against $NK_{ii'}/(2D)$ with $s=w_i^p,t=w_{i'}^p$. The left side becomes $\langle\mathcal A X,V\rangle\le(\alpha_j+\|wZ\|_{2p}/b)b^{2p}$ by Hölder since $\mathcal A X=\alpha_j X-Z$. For the last error term use reversibility, the log-Lipschitz bound on the weights and
$$
N\sum_{i'}K_{ii'}(1-w_{i'}^p/w_i^p)^2
\le N p^2 a^2\,\mathbb E_i\big[\Delta^2 e^{2pa|\Delta|}\big]\le C p^2 a^2.
$$
Here the exponential moment from [the column theorem](column.md) holds on **every** row, and $pa=o(\sqrt N)$. Rearranging proves the energy bound.

### A small energy forces broad support on the labels

Let $\mathcal W_m$ be the orthogonal sum of the $m+1$ grade lines through $b_{\rm tens}^{\wedge j}$, $0\le j\le m$, in the positive-block representative, where $b_{\rm tens}$ denotes the quartic coefficient tensor. Let $\mathcal V_m$ consist of the polynomials in $H$ of degree at most $m$. The two orthogonal projections are $o(1)$ apart in operator norm on the matrix Hilbert space. Indeed every unit vector of $\mathcal V_m$ has energy at most $32m$ and no grades above $4m$. By (7) of [the chain calculation](chain.md) its squared distance from $\mathcal W_m$ is at most
$$
C m((4m+3)/L)^{1/6}+C N^{-1/3}=o(1),\qquad L=\lfloor N^{1/40}\rfloor .
$$
Both spaces have dimension $m+1$. Equality of the singular values of the forward and reverse orthogonal projections restricted to these two spaces gives the same estimate in the other direction.

Apply (7) there to $Y/\|Y\|_2$ and use (4) there to bound its high-grade squared tail by $C N^{14\epsilon}/m$. We conclude
$$
\operatorname{dist}\left(Y/\|Y\|_2,\mathcal V_m\right)
\le o(1)+C\left(N^{14\epsilon}((4m+3)/L)^{1/6}+N^{14\epsilon}/m\right)^{1/2}
=o(1).
$$
By the Gram estimate (10) there and the Hermite sum bound above, every unit vector in $\mathcal V_m$ is bounded pointwise on $[-R-1,R+1]$ by $C_R(1+m)^{1/4}$. The normalized $Y$ has negligible squared mass outside this region by $b\ge N^{-1/800}$ and the tail bound. Within the region, on any set of fraction at most $c_R/\sqrt{1+m}$, its squared mass is at most $1/4$ for sufficiently small $c_R$ and large $N$, by the polynomial approximation in norm. Thus a fraction at least $c_R/\sqrt{1+m}$ has $|Y_i|\ge\|Y\|_2/2$. On those labels $|X_i|\ge 2^{-1/p} b$, since $w_i\le1$. Consequently
$$
b\le C_R(1+m)^{1/4}\|X\|_2\le C_R N^{5\epsilon-1/1000}\le N^{-1/1200}
$$
at sufficiently large sizes. This proves (4).

## Endpoint pairings

Return to the probability vectors in (1). By weighted Hölder, testing (4) against either probability vector costs a factor at most $\exp(N^\epsilon/(2p))$. Thus replacing $v_j$ by $h_j$ in a pairing costs $O(N^{-1/1200})$. The pairings are bounded individually by $C_R(1+j)^{1/4}$. For $1\le j\le j_0$, $t=l/N$,
$$
|(1-\alpha_j/N)^l-e^{-32jt}|\le C t e^{-cjt}N^{-1/500}
$$
by (1) of [the spectral calculation](chain.md) and Taylor expansion of the logarithm, since $j^2/N=o(N^{-1/500})$. Both terms at $j=0$ equal one. All later eigenvalues of $K^l$ have magnitude at most $C\exp(-c j_0 t)$, including the negative modes. Testing on $D u,D w$ in normalized label Hilbert norm costs at most $\exp(N^\epsilon)$, absorbed by $j_0 t\ge c N^{2\epsilon}$. The Gaussian series beyond $j_0$ is also negligible by the compact polynomial bounds and the exponential decay with $jt$. Summing the errors up to $j_0$ gives at most $C_R(1+j_0)^{3/2}N^{-1/1200}\le C_R N^{-1/2000}$.

We used Mehler's identity
$$
\sum_{j=0}^\infty r^j h_j(x)h_j(y)=M_r(x,y).
$$
For completeness the integral of $M_r(x,\cdot)$ against the standard Gaussian measure times $\exp(zy-z^2/2)$ equals $\exp(rzx-r^2 z^2/2)$ by completing the square. This gives the Hermite coefficients. Absolute locally uniform convergence for fixed $0\le r<1$ follows by Cauchy on $|z|=\sqrt j$ in the generating function and Stirling, giving $|h_j(x)|\le C j^{1/4}e^{|x|\sqrt j}$ for $j\ge1$. The identity thus extends pointwise by continuity from its Gaussian Hilbert expansion. This proves (1).

## Individual endpoints

For any fixed $\epsilon>0$, uniformly over the individual labels and over integers $l$ with $t=l/N\ge C_\epsilon\log N$, one has on the same event
$$
\boxed{\quad
D(K^l)_{ij}
=1+\kappa_4^l\,\frac{\lambda_i\lambda_j}{D^{-1}\sum_k\lambda_k^2}
+O_\epsilon(e^{-(64-\epsilon)t}) .
\quad}
\tag{5}
$$
The constant and linear modes are exact by the gap result. For the remaining modes take $p=N$ in (3) and $a=t_N$. This gives $\|P_a\|_{2\to\infty}\le C$ since $D^{1/N}\le\sqrt2$, and the dual bound from $L^1$ to $L^2$ holds by symmetry. On the orthogonal complement of the displayed modes write $K^l=P_a R P_a$, where the eigenvalue of $R$ at $\alpha$ is $e^{2a\alpha}(1-\alpha/N)^l$. Put $R=0$ on the two removed modes. For $\alpha\le N$ and $\alpha\ge\alpha_2=64+o(1)$ this has magnitude at most $\exp(-(t-2a)\alpha_2)$. For $\alpha>N$ use $|1-\alpha/N|\le C/N^2$ and $\alpha\le N+C/N$. These bounds give $\|R\|_{2\to2}\le C_\epsilon e^{-(64-\epsilon)t}$ after choosing the time constant, which proves (5) by testing on label masses of normalized $L^1$ norm one.

Conversely the entrywise discrepancy cannot be $o(1)$ for $l\le (N/32)\log N+O(N)$. At even $l$ all contributions to a diagonal entry in the spectral expansion are nonnegative, so the discrepancy on the diagonal at an endpoint of maximal absolute energy is at least $\kappa_4^l\max_i\lambda_i^2/(D^{-1}\sum_k\lambda_k^2)$. The denominator tends to one by Gaussian concentration. The numerator without $\kappa_4^l$ is at least $cN$ with probability tending to one. One may use [He, Theorem 1.3(i)](https://arxiv.org/html/2607.18998v4#S1.SS2) for this last statement, or the following direct argument. At fixed $r>0$ the initial wave in (1) of [the momentum calculation](velocity.md) has all but a vanishing mass above the fixed threshold $\gamma_r/2>0$. Hence the initial Gaussian momentum set on which $\|H(p)/\sqrt N\|<\gamma_r/4$ cannot have probability close to one. In fact truncate the starting wave $\widehat g I$ to this set. The truncated part stays below threshold in operator norm of the momentum by [finite propagation](escape.md), since a fixed time changes that norm by at most $Cr/N^2$. The remaining initial mass must tend to one by the projection bound on the evolved wave. As $p$ has per-coordinate variance $1/4$ initially, this gives $\|H(J)\|\ge(\gamma_r/2)\sqrt N$ with probability tending to one. The full norm is that on either parity sector. Now $\kappa_4=1-32/N+O(N^{-2})$ yields the lower bound for even times and double stochasticity gives monotonicity of the maximum discrepancy for all times, including odd ones. Formula (5) does not identify the optimal coefficient in front of $N\log N$ for mixing.
