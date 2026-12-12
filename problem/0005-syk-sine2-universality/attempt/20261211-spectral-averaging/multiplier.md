# Hermite degree at a shrinking spectral window

This gives a spectral multiplier consequence of [the overlap flow](overlap-flow.md). It distinguishes the behavior of a matrix spectral observable from that of its normalized trace. A shell in the scaled $B=\sqrt N H$ energy has width $h$, where
$$
h\to0,\qquad h\ge N^{-1+\delta},\qquad x/\sqrt N\to E_0.
$$
Use the positive block, $\bar\tau=\sqrt N\,D_N^{-1}\operatorname{Tr}_+$, the constant $\gamma=\pi\rho_4(0)$ and the same stationary coupling flow. Write $\mathcal N_J$ for the Gaussian Hermite degree operator on matrix-valued functions of all couplings. It is multiplication by $k$ on the $k$-th homogeneous Gaussian chaos. Let
$$
\mathcal A_N=\frac h{2N}\mathcal N_J,\qquad
\mathcal I_N(g)=g\big((B-x)/h\big),\qquad
\|X\|_{\mathcal H_N}^2=\frac1h\mathbb E\bar\tau X^*X.
$$
For Fourier transforms on the real line let $|\partial|$ denote the multiplier $|u|$.

## The measure of Hermite degrees

For continuous compactly supported $g$, or an indicator of any fixed bounded interval of positive length, the finite positive measures
$$
\Sigma_{N,g}=\sum_{k=0}^\infty
\|\mathscr P_k\mathcal I_N(g)\|_{\mathcal H_N}^2\,\delta_{hk/(2N)}
$$
converge weakly to the image of
$$
\frac{\rho(E_0)}{2\pi}|\widehat g(u)|^2\,du
\quad\text{under }u\mapsto\gamma|u|.
\tag{1}
$$
Here $\mathscr P_k$ is the orthogonal projection on the indicated chaos. In particular the mass below any $k=o(N/h)$ and the mass above any $k\gg N/h$ both tend to zero. For each fixed $l\ge0$ the corresponding **strong** estimate is
$$
\left\|e^{-l\mathcal A_N}\mathcal I_N(g)
-\mathcal I_N(e^{-l\gamma|\partial|}g)\right\|_{\mathcal H_N}=o(1).
\tag{2}
$$
The second term uses the Cauchy convolution, evaluated at the original random matrix. Thus conditioning the final window on the starting disorder is expressible in terms of the initial Hamiltonian alone to this accuracy.

### Proof

For a rational resolvent test $g(v)=(v-a-ib)^{-1}$, $a\in\mathbb R$, $b>0$, equation (5) of [the overlap flow](overlap-flow.md) gives an expected $\|\cdot\|_{1,b}$ error $o(h)$ in (2), after the conversion from the $B$ resolvent by multiplying by $h$. The conditional expectation is exactly $e^{-l\mathcal A_N}$ by the Gaussian law of $J(hl)$ given $J(0)$, or by its action on the generating functions of the Hermite polynomials. The operator norms of both terms are at most $1/b$, so (2) follows. The conjugate tests work by adjunction. This covers their finite linear span.

For any of the specified $g$, any finite combination of these resolvent tests, their Cauchy convolutions, or a fixed sum of such functions, we have
$$
\|\mathcal I_N(g)\|_{\mathcal H_N}^2\longrightarrow
\rho(E_0)\int |g(v)|^2\,dv .
\tag{3}
$$
For the compact part use the [sharp interval law](endpoint.md) at fixed multiples of $h/\sqrt N$ in original units, and approximation by step functions with the finitely many discontinuities included as partition points. The possible noncompact functions have $O(1/(1+|v|))$ tails, so the [expected upper count](overlap.md) at unit intervals in $v$ gives uniform convergence of the tails. The span of the two half-plane resolvents is dense in $L^2(\mathbb R)$, since their Poisson differences at all centers and arbitrarily small positive heights form an approximate identity. Both the OU conditional expectation and the Cauchy multiplier are contractions on the respective Hilbert spaces. Thus (3) and approximation prove (2).

Pair (2) with $\mathcal I_N(g)$, and use (3) by polarization and ordinary Plancherel. The resulting Laplace transforms converge to those of (1). At zero the total masses converge as well. This proves (1), for example by polynomial approximation in $e^{-v}$ on the compactified positive half-line and the absence of mass at infinity in the stated limit.

More generally let $\omega$ be any bounded Borel function on $[0,\infty)$ whose discontinuity set has zero measure for (1). Then
$$
\mathscr P_{\omega,N}=\omega(\mathcal A_N)\mathcal I_N(g)
$$
can be approximated, up to arbitrarily small limiting $\mathcal H_N$ error, by functions $\mathcal I_N(p(e^{-\gamma|\partial|})g)$ for fixed polynomials $p$. Indeed by (1) the limiting squared error of replacing $\omega$ by $p(e^{-\cdot})$ on the left is the $L^2$ error for the limiting measure. This may be made arbitrarily small by density. For fixed $p$ apply (2). No evaluation on pointwise representatives of an arbitrary $L^2$ function of energy is required.

## The individual projections have a different scale

Let $P_i(J)$ be the rank-one spectral projection of the $i$-th ordered level, defined arbitrarily on the null set of collisions. For a fixed bounded interval $I$ put $X_i(J)=\mathbf1_{\{(b_i-x)/h\in I\}}P_i(J)$ with $b_i$ the ordered eigenvalues of $B$. For every fixed $C<\infty$,
$$
\boxed{\quad
\sum_i \sum_{k\le C N/h}\|\mathscr P_k X_i\|_{\mathcal H_N}^2=o(1).
\quad}
\tag{4}
$$
In comparison the unrestricted sum of squares converges to $\rho(E_0)|I|$. The same conclusion holds if the projections are partitioned into any deterministic list of disjoint subintervals of $I$ of maximum length tending to zero, and the $X_i$ are replaced by the resulting shell projections indexed by subinterval.

To see this, the overlap kernel of [the flow result](overlap-flow.md) has, for any fixed $l>0$,
$$
\frac{1}{|\mathcal I|}\sum_{i\in\mathcal I}\max_j K_{ij}(0,hl)\to0
$$
in probability for the starting label set $\mathcal I$. Indeed the maximum mass of any atom is at most twice the cumulative error from the continuous Cauchy law. More generally the maximum mass of any interval of length $\epsilon_N\to0$ is bounded by that same twice-error plus $\epsilon_N/(\pi\gamma l)$. Consequently
$$
\sum_i\langle X_i,e^{-l\mathcal A_N}X_i\rangle_{\mathcal H_N}
=\frac1h\mathbb E\bar\tau\sum_i X_i(J(0))X_i(J(hl))=o(1)
$$
for either list of observables. Use $\sqrt N |\mathcal I|/(D_N h)=O(1)$ with arbitrary polynomially high probability to pass from the bounded random averages to the expectation, with the exceptional set negligible by the deterministic polynomial bound. On the left every degree $k\le C N/h$ has factor at least $e^{-Cl/2}$, proving (4).

For a global unweighted formulation, for every fixed $\epsilon>0$,
$$
\frac1{D_N}\sum_{i=1}^{D_N}\sum_{k\le N^{2-\epsilon}}
\mathbb E\operatorname{Tr}_+|\mathscr P_k P_i|^2\longrightarrow0 .
\tag{5}
$$
Indeed take $h=N^{-1+\delta}$ for $0<\delta<\min(1,\epsilon)$ and use the same proof without the final indicator, partitioning the initial energy into disjoint intervals of $B$ width $h$ over any fixed compact set of $H$ energies. On each starting interval the sum of expected overlaps divided by $D_N$ is $o(h/\sqrt N)$, uniformly by sequence extraction. There are $O(\sqrt N/h)$ such intervals. The total omitted mass is at most the expected spectral tail outside the compact set, uniformly small as that set grows by $\mathbb E\tau_+H^2=1$. The same positive Laplace transform argument yields (5).

These estimates concern squared Hilbert–Schmidt error averaged over the levels. For instance (5) says that even the best approximation of the individual projectors by Gaussian polynomials of the indicated degree captures a vanishing fraction of their total squared norm. It does not control an exponentially small part of that norm along the quartic basis or determine individual gap probabilities.

## Generator convergence and the bilinear derivative

For $g$ smooth compactly supported or a rational function vanishing at infinity with poles off the real line, there is also convergence of the unbounded generator itself,
$$
\|\mathcal A_N\mathcal I_N(g)-\mathcal I_N(\gamma|\partial|g)\|_{\mathcal H_N}\to0 .
\tag{6}
$$
We first check $g(v)=(v-a-ib)^{-1}$ with $b>0$, and put $z=x+h(a+ib)$, $G=(B-z)^{-1}$, $L=\Im G$ and $V=S_4 G$. By the Gaussian generator formula of [the overlap calculation](overlap-flow.md),
$$
\mathcal A_N(hG)=-h^2 G V G-\frac{h^2}{2N}B G^2,\qquad
\mathcal I_N(\gamma|\partial|g)=-i\gamma h^2 G^2.
$$
The sign on the right follows by differentiating the Cauchy convolution at time zero. By one operator norm bound and one resolvent square,
$$
\|h^2 G(V-i\gamma)G\|_{\mathcal H_N}^2
\le b^{-3}\mathbb E\bar\tau L|V-i\gamma|^2=o(1).
$$
The last equality uses (1) of [the response estimate](response.md) on the positive block. The term with $B$ costs $O_{a,b}(N^{-1/2})$ by the expected count, using $B G^2=G+zG^2$. Lower poles follow by conjugation. Higher orders of poles follow by the Cauchy integral formula in the pole variable, since the estimates are uniform on compact sets off the real line.

For smooth compactly supported $g$ use the almost-analytic integral as in [the response estimate](response.md). For $N^{-\delta/2}\le |b|\le1$ the bound above is $O(|b|^{-3/2})$ in norm, and converges pointwise to zero. The $B$ term has the same bound. For $|b|<N^{-\delta/2}$ the elementary operator estimates give a bound by $C N^{C'} |b|^{-3}$ in $\mathcal H_N$ for an absolute $C'$, since $1/h$ is polynomially bounded, $\|G\|\le1/(h|b|)$ and $\|V\|\le\|G\|$. One may use the identity for $B G^2$ to remove the unbounded $B$. Choose extension order larger than $3+2C'/\delta$. Absolute convergence in these estimates justifies applying the closed generator under the integral, by truncation away from the axis and convergence in graph norm. The same reasoning in scalar $L^2$ for $|\partial|$ uses the explicit resolvent formula and its $O(|b|^{-3/2})$ norm. The resulting scalar functions are continuous, so equality also holds on evaluation at real spectral arguments.

In particular the convergence in (1) includes the second moment for these tests. Indeed the left second moment is the squared norm of $\mathcal A_N\mathcal I_N(g)$, and $|\partial|g$ has $O((1+|v|)^{-2})$ tails for the compact tests by the integral formula below. Use (3), (6) and Plancherel. For the test $(v-a-ib)^{-1}$ the limiting Hermite degree law, normalized to mass one, is exponential with mean $\gamma/(2|b|)$.

For two such tests $g_1,g_2$, the matrix-valued bilinear derivative
$$
\frac hN\sum_e \partial_{J_e}\mathcal I_N(g_1)\,
                    \partial_{J_e}\mathcal I_N(g_2)
$$
differs by $o(1)$ in $\mathcal H_N$ from $\mathcal I_N(\mathcal C(g_1,g_2))$, where
$$
\begin{aligned}
\mathcal C(g_1,g_2)(v)
&=\gamma\left[(|\partial| g_1)g_2+
g_1(|\partial| g_2)-|\partial|(g_1g_2)\right](v)\\
&=\frac{\gamma}{\pi}\int_{\mathbb R}
\frac{(g_1(v)-g_1(u))(g_2(v)-g_2(u))}{(v-u)^2}\,du .
\end{aligned}
\tag{7}
$$
The first equality governing the approximation is exactly the product rule for the negative OU generator and (6), with bounded test multipliers. Products of two rational tests or two compact tests stay in the corresponding class, and mixed products are smooth and compactly supported. The scalar integral follows by differentiating the Poisson kernel at zero, with the first-order odd singularities canceled in the bilinear expression. In particular the actual sum of squares for a real spectral observable has this deterministic leading profile as an operator in the scaled Hilbert norm. The result does not claim that the Gaussian derivatives are entrywise independent.
