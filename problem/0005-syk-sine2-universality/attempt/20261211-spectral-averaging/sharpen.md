# A square-root exponential in the propagation estimate

Use the notation of [the momentum estimate](velocity.md) and [the original single-wave proof](escape.md). For each $a>0$ and $0<c_0<\gamma/6$, with $\gamma=\pi\rho_4(0)$,
$$
\boxed{\quad
\sup_{a\le |t|\le c_0 N^2}\ \sup_{\|D\|_{\rm op}\le1}
\mathbb E|\tau(D e^{it\sqrt N H})|^2\le C e^{-c\sqrt N}.
\quad}
\tag{1}
$$
The constants may depend on $a,c_0$. The mark is deterministic. As before, extension by zero gives the estimate for positive parity. We give details of both improvements needed to get this exponent throughout the indicated time range.

## The analytic estimate at perturbed momenta

Recall $Y=L_{Y_0}$, $Y_0=H(p)/\sqrt N$, and $Z=N^{-1}\sum_i L_{\gamma_i}R_{\gamma_i}$. In the initial momentum set used in [the escape proof](escape.md) also require the following properties of $p_0$.
* The flattening into two pairs of the alternating tensor $p_0$ has norm at most $CN$.
* For a prescribed fixed $b>0$ one has $\tau\mathbf1_{\{|H(p_0)/\sqrt N|\ge b/4\}}\le e^{-c_b N}$.

The first costs probability $O(e^{-c N^2})$ by [the pair-matrix net estimate](quartet.md). The second costs $O(e^{-c_b N})$ by applying the initial Gaussian Wick moment bound at a sufficiently small fixed multiple of $N$ and then Markov. The initial Gaussian has variance $1/4$ per coordinate. Finite propagation still gives the conclusions of (3) of the escape proof on the expanding neighborhood with complement of wave mass $O(e^{-cN})$. Every momentum there has $p=p_0+w$ with $\|w\|\le C N^{3/2}$.

For an array of matrices write $L(X)=\sqrt N R(X)$ with $R$ the normalized row and column norm in [the time strip argument](strip.md). Put $X_i^{(j)}=\operatorname{ad}_{Y_0}^j\gamma_i$. We claim that throughout the expanded region
$$
L(X^{(j)})\le (C/\sqrt N)^j j!\qquad(j\ge1).
\tag{2}
$$
For $j=0$ the norm is $\sqrt N$. For $j=1$ the claim follows from (5) of [the escape proof](escape.md), since $[Y_0,\gamma_i]=2(D_iY_0)\gamma_i$ and $D_iY_0$ anticommutes with $\gamma_i$.

Use the cubic recursion (4) of [the strip argument](strip.md) now with fixed coefficients. Absorb its constants and signs into the alternating four-tensor of coefficients in the order $i,a,b,c$, and sum over all ordered labels with the appropriate constant multiplicity. For the contribution from $p_0$ this tensor has pair-to-pair operator norm at most $C N^{-3/2}$ in every flattening, by the first initial requirement and the factor $(NM)^{-1/2}$. For the contribution from $w$ its full Euclidean norm is at most $C/N$. For any real tensor $W$ in this recursion the estimate
$$
L\left(\left(\sum_{a,b,c} W_{iabc} A_a B_b C_c\right)_i\right)
\le \max_{\rm pair\ flattening}\|W_{\rm flat}\|_{\rm op}\,L(A)L(B)L(C)
\tag{3}
$$
follows by applying the column with entries $B_b C_c$, then the scalar matrix from $(b,c)$ to $(i,a)$, then the row $A_a$ at each $i$. Apply this also to the adjoint order. When at least one order among the three arrays is positive, the factor from the zero orders is at most $N$. Thus after the $p_0$ coefficient the remaining prefactor is at most $C/\sqrt N$. The same conclusion follows for $w$ by (3) if at least two orders are positive.

For $w$ and just one positive order we need an extra factor $N^{-1/2}$. The required bound for a word with two initial Majoranas and one array $A$ is $C\sqrt N\|W\|_{\ell^2}L(A)$ for any placement of $A$. For the placement at the right end, combine the two Majoranas at each fixed output and input label into a quadratic combination of norm at most $C\sqrt N$ times its coefficient length as in [the quartet estimate](quartet.md). Denote these blocks by $B_{ia}$. For the column of $\sum_a B_{ia}A_a$ use $\| (B_{ia})\|\le(\sum_{i,a}\|B_{ia}\|^2)^{1/2}$ and the column of $A$. For the reversed order use the row of $A$ separately at each output, summing the resulting squared input bounds over $i$. This proves the estimate for either outer placement. If $A$ is in the middle, the matrix from $(b,c)$ to $i$ with entries $\sum_a W_{iabc}\gamma_a$ has norm at most $\|W\|_{\ell^2}$ by the linear Clifford norm identity and summing squared block norms. The column of $A_b\gamma_c$ has norm at most $\sqrt N L(A)$. Use adjunction for the other bound.

In summary after factoring out the $L$ norms at all positive orders, every term for $X^{(j+1)}$, $j\ge1$, costs at most $C/\sqrt N$ times its multinomial coefficient. With $b_0=1$, $b_j=N^{j/2}L(X^{(j)})/j!$ for $j\ge1$, this gives
$$
b_1\le C,\qquad b_{j+1}\le\frac C{j+1}\sum_{k+l+m=j} b_k b_l b_m .
$$
The analytic scalar majorant solving $b'=C b^3$ proves (2).

Consequently $\|\operatorname{ad}_Y^j Z\|\le N^{-1/2}(C/\sqrt N)^j j!$ for $j\ge1$ by the left and right multiplication row-column bound. The displacement in Clifford grade is at most $4j$. For $\beta=\epsilon\sqrt N$ with sufficiently small fixed $\epsilon$ and $|s|\le1$, summing the conjugation series and using (7) of the escape proof gives
$$
D_s=e^{s\beta Y}Ze^{-s\beta Y}-Z,\qquad
\|D_s\|\le C\epsilon N^{-1/2},\qquad
\|[D_s,Z]\|\le C\epsilon N^{-3/2}.
$$
It follows by exactly the quadratic-form calculation of (7) in [the momentum estimate](velocity.md) that
$$
\Re P_4(Z+D_s)\ge -(6+C\epsilon+O(N^{-1}))N^{-2}I .
\tag{4}
$$
In detail, for a unit $v$ and $a_v=\|Z^2 v\|$ the error in the square on $v$ is $O(\epsilon(a_v+1/N))$ by $\|Zv\|\le\sqrt{a_v}$. This applies also to the adjoint, so the real fourth power has error $O(\epsilon(a_v^2+N^{-2}))$. Minimize the resulting scalar quadratic as before.

For the trace test at any specified threshold $b>0$ we have
$$
\tau\mathbf1_{\{|Y_0|\ge b\}}\le C_b e^{-c_b\sqrt N}
\tag{5}
$$
on this region. Indeed $\|H(w)/\sqrt N\|_{2,\tau}\le C/N$, so the Boolean moment bound in [the escape proof](escape.md) with exponent a small multiple of $\sqrt N$ gives this tail above $b/2$ for the perturbation. Combine with the initial tail condition by the min-max principle for singular values.

## Fixed-time concentration at fixed tolerance

For each $R,\delta>0$ the notation $\Psi_t=\mathcal F_J(gU_t)$ and $\gamma_t=\int_0^t f^4$ gives
$$
\sup_{0\le t\le R}\|\mathbf1_{\{|Y-\gamma_t|>\delta\}}\Psi_t\|
\le C_{\delta,R} e^{-c_{\delta,R}\sqrt N}.
\tag{6}
$$
We use (5) of [the momentum proof](velocity.md) for its exact remainder $\mathcal R_t(D)$. For each fixed small $\delta>0$ there exists $\theta>0$ such that for all polynomials $D$ of both Gaussian and Clifford degree at most $\theta N$,
$$
\|\mathcal R_t(D)\|_2\le(\delta/4)\|D\|_2
\qquad(0\le t\le R)
\tag{7}
$$
for sufficiently large $N$. Here $\|\cdot\|_p$ uses $\mathbb E\tau$. In the proof of (6) of that note the derivative and the commutator term now cost $O_R(\sqrt\theta)\|D\|_2$. For the term $HD/(2\sqrt N)$ and the transfer remainder use
$$
\|D\|_{2p/(p-2)}\le 3^{4\theta N/p}\|D\|_2\qquad(p\ge4)
$$
by (4) there and interpolation. The Boolean and Gaussian inequalities giving (4) hold at every degree, so this use with degree $\theta N$ keeps the displayed dependence on the degree explicitly. Take $p=\epsilon_1 N$ for sufficiently small fixed $\epsilon_1>0$. The Gaussian Wick bound gives $\|H\|_p\le C\sqrt p$, and [the growing-moment estimate](entropy.md) bounds $\|S_4(U_s)U_{-s}-f(s)^4 I\|_p$ by $C_R\sqrt{\epsilon_1}$ on this fixed interval at large size. Choose $\epsilon_1$ first and then $\theta\ll\epsilon_1$ to obtain (7).

Approximate $V_e(s)=U_s Q_e U_{-s}$ on this time interval by a disk polynomial of degree $\lceil\sqrt N\rceil$ as in [the retarded proof](retarded.md). On the event of [the strip bound](strip.md) its error in operator norm is at most $C_R e^{-c_R\sqrt N}$ since the strip norm is at most a fixed power of $N$. On the complementary event the polynomial itself has absolute operator norm bounded by $N^{C\sqrt N}(1+\|J\|)^{C\sqrt N}$, with $L^8$ norm at most $e^{O(\sqrt N\log N)}$. For the product with $D$ use Hölder with exponents $4,8,8$ on $D$, the error and the indicator of that event. The last factor costs $O(e^{-cN})$ and $\|D\|_4\le3^{\theta N}\|D\|_2$, so decreasing $\theta$ suffices. Thus the approximated step in (7) adds at most $C\sqrt N$ to both degrees and incurs $O(e^{-c_R\sqrt N})\|D\|_2$ error. These constants can depend on $R,\delta$.

Iterate the approximated step from the identity for $k=\lfloor c_3\sqrt N\rfloor$ steps, with $c_3$ small enough to keep the degree cap. The polynomial norm contracts at each step by at least the factor in the bound $\delta/3$, taking $\delta<1$. As in the iteration in [the momentum proof](velocity.md) restrict in Fourier space to $\|H(p)/\sqrt N\|\le B_0$, where the complementary wave is exponentially small. There the exact operator $Y-\gamma_t$ has norm at most $B_0+R$, so the telescoping error is bounded by $k(1+B_0+R)^k O(e^{-c_R\sqrt N})$. After dividing by $\delta^k$ this still decays at the required rate by further decreasing $c_3$. The contracted term contributes at most $3^{-k}$. This proves (6).

## Propagation

Choose $R>a$ so large that $\gamma_R>6c_0$, and then $\epsilon,\delta>0$ small so that $\gamma_R-3\delta-(6+2C\epsilon)c_0>0$. Use (6) up to $R$ and start the cutoff $F(Y-u)$ of [the escape proof](escape.md) at $R$ with $u(R)=\gamma_R-2\delta$, derivative $-(6+2C\epsilon)N^{-2}$ and $\beta=\epsilon\sqrt N$. By (4) and the divided-difference formula there, its mass has derivative at most $O(e^{-cN})$ up to time $c_0N^2$. Its initial mass is $O(e^{-c'\sqrt N})$ by (6) and the scalar tail of $F$. Thus from $a$ to $c_0N^2$ all but this order of squared mass lies above a fixed positive threshold, using $\gamma_a>0$ and (6) also with smaller tolerance if needed. The fixed threshold can be specified in advance in the good set for (5). The trace-rank Cauchy bound and scalar Plancherel from [the original estimate](escape.md) now prove (1). Negative times follow by adjunction.
