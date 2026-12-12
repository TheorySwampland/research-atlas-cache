# Vanishing transfer to a narrow interval from every single vector

We prove an operator-norm bound for the actual quartet covariance, including the worst starting eigenstate. The key is to work on **two** auxiliary sites, where the current differs from an orthogonal projection by $O(1/N)$. The momentum need only be small on the range of that projection. A bounded arctangent test converts this information to a quadratic error in the current.

## Result

Let $B=\sqrt N H$ and $P_I=\mathbf1_I(B)$ for intervals of length $h$ in $B$ units. Let $S_r$ be the average of conjugations by $r$ distinct Majoranas. There are absolute $c,C>0$ such that, with probability at least $1-Ce^{-cN}$, simultaneously for all intervals, all $2\le r\le N-2$ and all unit vectors $v$,
$$
\boxed{\quad
\langle v,S_r(P_I)v\rangle
\le C\big(h\sqrt N+N^{-1/2}\big)^{2/3}.
\quad}
\tag{1}
$$
This includes both $S_2$ and **$S_4$**. The full space and either allowed parity sector give the same bounds. In particular if the original energy window $J$ has length $w$, then in the positive block with orthonormal eigenvectors $u_j$,
$$
\sup_{\|v\|=1}
\frac1M\sum_e\sum_{\lambda_j\in J}|\langle u_j,Q_e v\rangle|^2
\le C(Nw+N^{-1/2})^{2/3}.
\tag{2}
$$
Here $M=\binom N4$. Thus in every original window of length at most $N^{-3/2}$ the transition probability is $O(N^{-1/3})$. There is no exceptional fraction of starting vectors, and $v$ and the interval may both be chosen after observing the sample. The result is an upper bound, without the relative accuracy at a single spacing needed by [the problem](../../problem.md).

More generally, for $1\le m\le N$ and a deterministic complex subspace $\mathcal D$ of dimension $d$, the two-site version on $\mathcal D$ has the bound
$$
C\left[(h\sqrt N+m/N^{3/2})^{2/3}+N^{-1}\right]
\tag{3}
$$
for each specified interval, except for probability at most $d e^{-2m}+C e^{-cN^2}$. Here (3) concerns the physical vectors $v$ in $\mathcal D$ and integral $m$. Our proof below gives (1) by taking $m=N$.

## The pair space

Use the spinor space $\mathcal S$ and an auxiliary Euclidean space complexified with orthonormal basis indexed by unordered pairs $a$ of sites. Write $n_2=\binom N2$, $d_2=\binom{N-2}2$, $\sigma=\sqrt{N/M}$ and $\Gamma_a$ for the ordered product of the two Majoranas. Define the isometry
$$
Vv=\frac1{\sqrt{n_2}}\sum_a |a\rangle\otimes\Gamma_a v .
$$
The real symmetric matrix $D_e$ is the compression of left multiplication by $Q_e$ on the Clifford basis to grade two. In column $a$ there is a nonzero entry exactly when $a\subset e$. It is the sign of $Q_e\Gamma_a$ relative to $\Gamma_{e\setminus a}$, in row $e\setminus a$. In particular each quartet supplies six ordered entries. Put
$$
Y(p)=\frac1{\sigma d_2}\sum_e p_e D_e\otimes I,\qquad
K=\frac1{d_2}\sum_e D_e\otimes Q_e,\qquad P=VV^* .
$$
Both are self-adjoint. We have
$$
\|K-P\|\le C/N,\qquad
\|Y(p)V\|\le C\|p\|_{\ell^2}/N .
\tag{4}
$$
For the first estimate change basis by the block diagonal unitary with blocks $\Gamma_a$. The current becomes the normalized adjacency of disjoint pairs tensored with the identity, and $P$ becomes the constant projection on the pair index. The fraction of omitted columns in each row is $1-d_2/n_2=O(1/N)$. The absolute row and column sums of the difference are at most twice this fraction.

For the second estimate, up to the normalization $(\sigma d_2\sqrt{n_2})^{-1}$, the row indexed by $a$ in $Y(p)Vv$ is
$$
\Gamma_a\sum_{b\cap a=\varnothing} p_{a\cup b} Q_{a\cup b} v .
$$
Indeed the sign of the entry of $D_e$ is recovered by left multiplication by $Q_e$, which commutes with either constituent pair when $e=a\cup b$. For fixed $a$ factor out $\Gamma_a$ from the quartics, with the associated signs. A real quadratic Clifford combination with coefficient vector $q$ has operator norm at most $C\sqrt N\|q\|_{\ell^2}$. This follows by orthogonally reducing its real antisymmetric coefficient matrix to two-dimensional blocks, applying the triangle inequality to the new pair monomials and then Cauchy to their coefficients. Summing squared row bounds uses each $p_e$ six times. Since $\sigma d_2\sqrt{n_2}\asymp N^{3/2}$, this proves (4). The gain from testing on $V$ is essential, as the full operator norm from a coefficient vector can be of order $\|p\|_{\ell^2}/\sqrt N$.

Let $\Omega=\{p:\|Y(p)\|\le C_0\sqrt N\}$. For $g^2$ standard Gaussian density in $J$, under $|\widehat g|^2\,dp$ with unitary Fourier convention,
$$
\Pr(\Omega^c)\le C e^{-cN^2}
\tag{5}
$$
if $C_0$ is sufficiently large. In fact $p_e$ are independent of variance $1/4$. For a fixed real unit vector $w$ of pair coefficients the variance of $\sum p_e w^\top D_e w$ is bounded by an absolute constant. Each quartet has six entries and ordered disjoint pairs occur once, so use Cauchy in each group of six. A $1/4$-net of cardinality at most $9^{n_2}$ then bounds the norm of $\sum p_e D_e$ by $CN$ with the required probability. Divide by $\sigma d_2\asymp\sqrt N$.

## A derivative bounded from below

For $L>0$ set $F_L(y)=L\arctan(y/L)$. We claim the operator inequality
$$
\mathrm D(F_L)_Y[K]\ge
\tfrac12 P-C\left(\|YV\|^2/L^2+1/N\right)I .
\tag{6}
$$
This is not an assumption of operator monotonicity. Write $D=Y/L$ and for $s\ge1$ put
$$
A_s=D(D^2+s^2)^{-1},\qquad B_s=s(D^2+s^2)^{-1}.
$$
By integrating $A_s$ from one to infinity and differentiating the two resolvents in its real part,
$$
\mathrm D(F_L)_Y[K]=
\int_1^\infty (B_s K B_s-A_s K A_s)\,ds .
$$
The derivative integral converges in norm and replacing $K$ by $P$ costs $O(1/N)$ by (4) and the $1/s$ norm bound on both factors. Also
$$
\|V^* A_s\|+\|V^*(B_s-I/s)\|\le C\|D V\|/s^2
$$
by scalar spectral calculus, factoring $D$ on the side of $V$. For each unit input $w$ bound the positive square $\|V^* B_s w\|^2$ below by $\|V^* w\|^2/(2s^2)-C\|D V\|^2/s^4$ and the negative square in magnitude by $C\|DV\|^2/s^4$. This proves (6).

## Smoothing and iteration

We give the time and moment argument to clarify the dependence on the size of the momentum neighborhood. On square-integrable functions of the coefficients with Lebesgue measure and values in the product space, put $\mathcal U_s=I\otimes e^{isB}$. Use the unitary Fourier transform in $J$ with kernel proportional to $e^{-ip\cdot J}$. The [finite propagation proof](escape.md) applies unchanged. Fourier supports expand in Euclidean distance by at most $C|s|/\sqrt N$, by the [rank-one quartic bound](rank.md). In particular an input supported in the Fourier neighborhood $\Omega_R=\Omega+\{\|p\|\le R\}$ remains in $\Omega_{R+C|s|/\sqrt N}$.

For $\Psi_s=\mathcal F\mathcal U_s X$, integration by parts gives
$$
\frac{d}{ds}\langle\Psi_s,F_L(Y)\Psi_s\rangle
=\langle\Psi_s,\mathrm D(F_L)_Y[K]\Psi_s\rangle.
\tag{7}
$$
Indeed $\partial_s\Psi_s=-\sigma\sum (I\otimes Q_e)\partial_{p_e}\Psi_s$, the velocities commute with the auxiliary multipliers and $\sigma\partial_{p_e}Y=D_e\otimes I/d_2$. The identity applies first to smooth compactly Fourier-supported functions and its integrated version extends in norm by boundedness of the two multipliers. For supports in $\Omega_R$ one may approximate with arbitrarily small enlargements.

Take $m\ge1$ and a width $h>0$. In the following steps every Fourier support used lies within Euclidean distance $C_1 m/(h\sqrt N)$ of $\Omega$, with $C_1$ a sufficiently large absolute constant. On this neighborhood (4)–(5) give the **deterministic** bound
$$
\|Y(p)V\|\le A=C_2(\sqrt N+m/(N^{3/2}h)).
\tag{8}
$$
Indeed write $p=p_0+w$ with $p_0\in\Omega$ and apply the second bound of (4) only to $w$. Integrating (7) for $|s|\le1/h$ with (6) gives
$$
\int_{-1/h}^{1/h}\|V^*\mathcal U_s X\|^2\,ds
\le C\left(L+h^{-1}(A^2/L^2+1/N)\right)\|X\|^2
\tag{9}
$$
for all inputs whose evolved supports stay in this neighborhood. Both endpoints are controlled by $\|F_L\|_\infty\le\pi L/2$.

Fix a real band-limited Schwartz function $\varphi$ with Fourier support $[-1,1]$ or smaller and $|\varphi|\ge1$ on $[-1,1]$. Put $F=\varphi((B-x)/h)$ for the interval center $x$. As in [the matrix smoothing proof](smoothing.md), $I\otimes F$ is a superposition of $\mathcal U_s$ for $|s|\le1/h$ with time weight of squared integral $C_\varphi h$. Consequently
$$
\langle W,S_2(F^2)W\rangle
=\|(I\otimes F)V W\|^2
\le C(hL+A^2/L^2+1/N)\|W\|^2
\tag{10}
$$
for all spinor-valued functions $W$ supported in Fourier distance at most $C_1 m/(2h\sqrt N)$ of $\Omega$. To see this, test the vector on the right of the equality against unit inputs in its support band, enlarged from that of $W$ by $C/(h\sqrt N)$. Apply Cauchy in time and (9) to the backward evolutions of the test inputs. Their support expansion costs one more such increment. This fits within (8). Minimize up to constants by taking $L=(A^2/h)^{1/3}$.

Let $\Pi$ denote projection to the band in (10), $P_{\mathcal D}$ projection onto the prescribed spinor subspace, and $K_0=P_{\mathcal D}S_2(F^2)P_{\mathcal D}$. Then $\|\Pi K_0\Pi\|\le C[(hA)^{2/3}+1/N]$ by positivity. Take $g_0=\mathcal F^{-1}(\mathbf1_\Omega\widehat g)$. Starting with $g_0v$, all $m$ iterates of $K_0$ remain in the band of $\Pi$, since the time bandwidth of $F^2$ is at most $2/h$ and $C_1$ was taken large. Thus the iterates are unchanged by compressing every factor by $\Pi$. Sum the squared bounds for an orthonormal basis $v$ of $\mathcal D$ to get
$$
\int |g_0|^2\operatorname{Tr}_{\mathcal D}K_0^{2m}\,dJ
\le d\,\big[C((hA)^{2/3}+1/N)\big]^{2m}.
$$
Use Markov's inequality at $e$ times the base in brackets for the operator norm. Change the measure on the exceptional event to $g^2dJ$ with variation cost $C e^{-c N^2}$ by (5). As $P_I\le F^2$, this proves (3).

For (1) take the whole spinor space, $d=2^{N/2}$ and $m=N$. The failure bound is exponentially small. As in [the smoothing proof](smoothing.md), sum over a polynomial mesh of dyadic scales and centers down to $N^{-3}$ on $[-2N^3,2N^3]$. Enlarge smaller intervals to the mesh scale, use positivity and use the Gaussian tail for $\|B\|>N^3$. This proves (1) for two sites. For $2\le r\le N/2$ the composition $S_{r-2} S_2$ has the disjoint term $S_r$ with probability $\binom{N-r+2}2/\binom N2$ bounded below by a positive constant. All other terms preserve positivity, and $S_{r-2}$ is unital. For $r>N/2$ take complements using parity. This proves (1) and hence (2).
