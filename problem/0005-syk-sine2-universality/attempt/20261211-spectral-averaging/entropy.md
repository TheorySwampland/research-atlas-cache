# Exponential accuracy for the exceptional fraction in fixed-grade transfer

The averaged Markov transition of a fixed number of sites has a universal profile for **every selection of a subexponentially small fraction of the levels**. We quantify this by growing Schatten moments. The argument also applies to a subspace chosen after seeing the Hamiltonian, in compressed trace norm. It does not give this profile uniformly on individual eigenstates.

## Statement

With $B=\sqrt N H$, $U_t=e^{itB}$ and the normalized full trace $\tau$, let
$$
D_j(t)=S_j(U_t)U_{-t}-f(t)^j I .
$$
The characteristic function $f$ is as in [the transfer law](transfer.md). For fixed $j\ge1$, absolute $c>0$ sufficiently small and constants $C_j,C$,
$$
\boxed{\quad
(\mathbb E\tau |D_j(t)|^p)^{1/p}
\le C_j e^{C|t|}\frac{\sqrt p+\log N}{\sqrt N},
\qquad 2\le p\le N,\quad |t|\le c\log N.
\quad}
\tag{1}
$$
In particular for each fixed $R,\epsilon>0$ there is $b>0$ such that with probability $1-O(e^{-bN})$, simultaneously over $|t|\le R$ the fraction of singular values of $D_j(t)$ exceeding $\epsilon$ is $O(e^{-bN})$.

For any sequence $a_N\ge \log N$ with $a_N=o(N)$, take all orthogonal projections $P$ of normalized rank at least $e^{-a_N}$. With probability at least $1-O(e^{-a_N})$,
$$
\sup_P\frac{\tau |P D_j(t)P|}{\tau P}
\le C_j e^{C|t|}\sqrt{\frac{a_N+\log^2 N}{N}}
\qquad(|t|\le c\log N)
\tag{2}
$$
simultaneously. The same bound holds for the average of absolute diagonal entries on any such list of orthonormal vectors. For any selection of at least this fraction of the eigenstates form the probability measure by starting uniformly on the selection and taking the $S_j$ jump, in $B$ units. Its cumulative function has distance at most
$$
\frac{C_j}{\log\left(N/(a_N+\log^2 N)\right)}
\tag{3}
$$
from that of $\mu^{*j}$, on the same event for sufficiently large $N$. The estimates also work in one parity block for the even-site jumps with its own normalization. This replaces the polynomial-size selection threshold in [the earlier result](conditional-transfer.md). It leaves the possibility of exponentially rare exceptions.

## Divergence without symmetrization

Use
$$
K(t,s)=\mathbb E_i\gamma_i(t)\gamma_i(s)
$$
as in [the retarded equation](retarded.md). For $T=S_1$ we have $K(t,0)=U_t T(U_{-t})$, so $K(t,0)^*=T(U_t)U_{-t}$. We estimate the unsymmetrized divergence
$$
\mathcal R(t)=\sum_e (J_e-\partial_e)D_e^0(t),
\qquad
D_e^0(t)=\frac{2i\sigma}{N}\sum_{i\in e}s_{i,e\setminus i}
\Gamma_{e\setminus i}(t)\gamma_i ,
\tag{4}
$$
where the signs are from (4) of [the strip note](strip.md), $\sigma=\sqrt{N/M}$. In particular $\sum J_e D_e^0(t)=\partial_t K(t,0)$. We use the good event $\mathcal G$ of that note, of probability at least $1-Ce^{-c_0N}$, including $\|B\|\le C N$ and $\|J\|\le C N^2$.

Map a fixed smaller strip to the disk with real coordinate $\zeta=\tanh(c_1 t)$. Let $D_{e,k}$ and $R_k$ denote the coefficients of $\zeta^k$ in $D_e^0$ and $\mathcal R$. We prove
$$
\big(\mathbb E\mathbf1_{\mathcal G}\tau |R_k|^p\big)^{1/p}
\le C(1+k)^2 \sqrt{p/N}\quad (k\ge0,\ p\ge2).
\tag{5}
$$
First, on $\mathcal G$ the column and row of the $N^3$ time-translated ordered triple products, normalized by $N^{3/2}$, have norm bounded by an absolute constant on the strip. Indeed successive use of [the column estimate](strip.md) bounds the sums of squares. The same holds for every disk coefficient by Cauchy's formula. Restricting to distinct sorted triples only decreases both sums of squares. Thus the maximum $B_k$ of the two unnormalized row and column norms for $(D_{e,k})_e$ satisfies
$$
B_k\le C/\sqrt N\quad\text{on }\mathcal G.
\tag{6}
$$
For this, split the four-term sum by the ordinary square bound for four summands. In one adjoint order the factor $\gamma_i$ disappears, in the other use the triple sum of squares at each fixed $i$ followed by unitary conjugation. The normalization is $O(\sigma N^2/N)$.

There is also an unconditional bound
$$
\|B_k\|_{L^q}\le C_2^{k+1}/\sqrt N
\qquad(q\ge1,\ kq\le N)
\tag{7}
$$
for $k\ge1$. Indeed in a Taylor coefficient of order $l\le k$ of $\Gamma_a(t)$ in $t$, a term with three individual orders $l_i$ has normalized row and column bounds at most $\prod_i R(X^{(l_i)})/l_i!$ by successive contractions. By the proof of (7) of [the strip note](strip.md) and Hölder the $L^q$ norm of this product is bounded by $C^l$ when $lq\le N$. The number of triples of orders is at most exponential in $l$ for $l\ge1$. Substitution of the inverse disk coordinate costs at most an additional $C^{k+1}$ by the scalar Cauchy bound for its powers on a fixed smaller circle. This proves (7). For $k=0$ (6) holds without requiring the event.

It follows from (6)–(7) by Hölder on the bad event that $\|B_k\|_{L^p}\le C/\sqrt N$ if $(k+1)p\le c_2 N$, for a sufficiently small absolute $c_2$. Here the bad-event contribution is bounded by $C_2^{k+1}N^{-1/2} O(e^{-c_0N/(2p)})$. Apply (3) of [the strip note](strip.md) with the matrix norm from normalized Schatten $p$ to the degree-$k$ coefficients of $D_e^0$. Conditionally on the coefficients the independent Gaussian series has normalized Schatten $p$ moment norm at most $C\sqrt p B_k$. To see this use the Hermitian dilation with the two off-diagonal blocks adjoint to each other, and the Gaussian trace estimate of [the auxiliary calculation](auxiliary.md) with the next even moment and variance bound $B_k^2$. The normalized trace of the dilation's absolute power agrees with that on the original space. This gives (5) in the small $(k+1)p$ range with just one power of $k+1$.

For the complementary range we give an operator bound on $\mathcal G$ for $R_k$ itself. The analytic function $\partial_t K(t,0)$ is uniformly bounded on a smaller strip by the column bound and the Cauchy formula. The derivative sum $\sum_e\partial_e D_e^0(t)$ is $O(|t|)$ in operator norm there. Indeed use (3) of [the retarded note](retarded.md). The two full words in the integral are products of time-translated single sites, each of the four labels occurring exactly twice. The orientation signs cancel. Impose distinctness by the four-color trick and use the row-column contraction rule in [the strip proof](strip.md), now at complex times. The factor $\sigma^2 N^4/N$ is bounded. This proves $\|\mathcal R(t)\|\le C(1+|t|)$ on the strip. Choose the disk map above for a strip on which these bounds hold. On the circle $|\zeta|=1-1/(k+2)$ the inverse coordinate is $O(\log(k+2))$, so $\|R_k\|\le C\log(k+2)$ on $\mathcal G$. This implies (5) when $(k+1)p>c_2 N$. Summing the disk series gives
$$
\|\mathbf1_{\mathcal G}\mathcal R(t)\|_{L^p(\mathbb E\tau)}
\le C e^{C|t|}\sqrt{p/N}
\tag{8}
$$
on the real axis by $1-|\tanh(c_1 t)|\ge e^{-2c_1|t|}$.

## The equation for the full kernel

Exchange of different sites in averaged paired words on $\mathcal G$ costs $O(e^{C|t|}\log N/\sqrt N)$ for times in $[0,t]$, $0\le t\le c\log N$. Use the proof of (4) of [the retarded note](retarded.md) with degree cutoff $\lceil C' e^{C|t|}\log N\rceil$. The disk tail for every individual single-site unitary is smaller than $N^{-10}$ in norm on the real segment by choosing $C,C'$ sufficiently large, since its strip norm on $\mathcal G$ is at most $2\sqrt N$. The anticommutator sum and row-column proof there give the indicated error. In particular (2) there holds with this error on $\mathcal G$.

For $t\ge0$ insert the derivatives from (4) using (3) of [the retarded note](retarded.md). Reorder the terms in the average. The inner commutator $[\gamma_i(v)\Gamma_a(v),\Gamma_a(t)]$ gives $\gamma_i(v)\{\Gamma_a(v),\Gamma_a(t)\}$ up to the exchange error. Move the rightmost $\gamma_i$ next to $\gamma_i(v)$, crossing six letters. The triple average gives $-2\Re(K(t,v)^3)$, as in that proof. With the factor $2\sigma^2 N^{-1}\sum_{i,a}1=8$, the unsymmetrized formula becomes
$$
\partial_t K(t,0)=
-16\int_0^t K(v,0)\Re(K(t,v)^3)\,dv
+\mathcal R(t)+O(e^{Ct}\log N/\sqrt N)
\tag{9}
$$
on $\mathcal G$. No term is being declared small in operator norm on the basis of (8).

Write $u(t)=\|\mathbf1_{\mathcal G}(K(t,0)-f(t)I)\|_{L^p(\mathbb E\tau)}$. All factors in the integral are contractions and the error at $(t,v)$ has the norm $u(t-v)$ by conjugation. Subtract the [scalar Volterra equation](transfer.md) and use (8)–(9). With $b=(\sqrt p+\log N)/\sqrt N$, one obtains
$$
u(t)\le C e^{Ct} b+64\int_0^t(t-v)u(v)\,dv .
$$
This gives $u(t)\le C'e^{C't}b$ by taking the supremum after multiplication by $e^{-C't}$ and using $64/(C')^2<1/2$. Removing the event costs at most $C e^{-c_0 N/p}\le C\sqrt{p/N}$ by unitarity. Adjoints and time translation cover the negative times. For fixed $j$ use (2) of the retarded note with the improved exchange bound and telescope the powers of contractions. Specifically its left side at $(0,t)$ equals $S_j(U_t)U_{-t}$, since each $\Gamma_a$ equals its adjoint up to a fixed sign. This proves (1).

## Selecting levels

At fixed $R,\epsilon$ choose $p=c_{R,\epsilon}N$ with a sufficiently small positive coefficient. The expected normalized number of singular values larger than $\epsilon/2$ is exponentially small by (1). Use Markov and a polynomial mesh, with the operator derivative bounded by $2\|B\|+O_j(1)$ except on the exponentially small bad event. This proves the fixed-threshold assertion.

For (2) take $p=\lceil a_N+20\log N\rceil\le N$ for large $N$. Use (1), Markov at a fixed factor $e^2$ times its right side and a mesh of size $N^{-5}$, using the same derivative estimate. On the resulting event, for every projection in (2), Schatten Hölder yields
$$
\tau |P D_j(t)P|/(\tau P)\le
(\tau P)^{-1/p}(\tau|D_j(t)|^p)^{1/p}.
$$
The first factor is at most $e$. The sum of absolute diagonal entries in any basis of $P$ is bounded by the unnormalized trace norm of the compression. This proves (2).

Let $r_N=(a_N+\log^2 N)/N$, and take the Fourier cutoff $c'\log(1/r_N)$ with sufficiently small fixed $c'>0$. Equation (2) bounds the absolute difference of the two characteristic functions there by $C_j r_N^{1/4}$. Near zero one can also use $C_j |t|$ by [the uniform first moment](column.md). Fourier smoothing as in [the earlier conditional transfer proof](conditional-transfer.md) gives (3), since the limit density is bounded and the integral of the minimum of these two bounds divided by $|t|$ is $O_j(r_N^{1/4}(1+|\log r_N|))$. The same proof permits a probability vector of starting labels with largest weight at most $e^{a_N}$ divided by the block dimension, by weighted Hölder.
