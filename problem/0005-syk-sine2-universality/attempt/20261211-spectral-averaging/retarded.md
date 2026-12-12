# A retarded equation in operator norm

Use $B=\sqrt N H$, $\sigma=\sqrt{N/M}$, $U_t=e^{itB}$, $\gamma_i(t)=U_t\gamma_i U_{-t}$, and set
$$
K(t,s)=\frac1N\sum_i\gamma_i(t)\gamma_i(s),\qquad
R(t,s)=\Re K(t,s),\qquad A(t,s)=\Re\big(K(t,s)^3\big),
$$
where $\Re X=(X+X^*)/2$. In particular $K(s,t)=K(t,s)^*$ and $R(t,s)=R(s,t)$. The **real part of the cube** in this formula can differ from the cube of the real part. The imaginary part is not assumed to vanish. The estimates here hold in operator norm on the full spinor space.

## Result

There are absolute $c,\alpha>0$ such that with probability at least $1-O(\exp(-N^\alpha))$, simultaneously on $0\le s\le t\le c\log N$,
$$
\boxed{\qquad
\partial_t R(t,s)=-16\int_s^t A(t,v)R(v,s)\,dv+O(N^{-\alpha}).
\qquad}
\tag{1}
$$
On this same interval all $K(t,s)$, including either order of their arguments, have pairwise commutators of norm $O(N^{-\alpha})$. Also for every fixed $j$,
$$
\binom Nj^{-1}\sum_{|a|=j}\Gamma_a(t)\Gamma_a(s)^*
=K(t,s)^j+O_j(N^{-\alpha})
\tag{2}
$$
for the ordered products $\Gamma_a$. Here $\Gamma_a(t)=U_t\Gamma_a U_{-t}$. The constants in the event may be chosen for any given finite list of $j$. The error in (1) is an error for each sample in the event, with no averaging of its matrix entries over eigenvectors. A consequence for the original quartets will be derived in [the integrated estimate](memory.md).

## Polynomial approximation and the exchange of different sites

Use the event of [the column strip bound](strip.md), together with $\|B\|\le CN$ and $\|J\|\le CN^2$. Each $\gamma_i(z)$ then has norm at most $2\sqrt N$ on a fixed strip. Products $\Gamma_a(z)$ of a fixed number of sites are bounded there by a fixed power of $N$. So are all their first partial derivatives in the couplings, uniformly up to an extra factor $1+|z|$. Indeed
$$
\partial_{J_e}\Gamma_a(z)
=i\sigma\int_0^z [Q_e(v),\Gamma_a(z)]\,dv
\tag{3}
$$
on the straight segment, by differentiation of the conjugations.

Take $L=\lfloor N^{1/20}\rfloor$. Map a fixed smaller strip to the unit disk with zero sent to zero. For $|t|\le c\log N$ the disk radius is at most $1-N^{-1/40}$ with $c$ small enough. On the circle of radius $1-N^{-1/40}/2$, the inverse map is in the strip with real part bounded by $C\log N$. Thus the Taylor polynomial in the disk variable through degree $L$ approximates $\Gamma_a(t)$ and its first coupling derivatives to error $O(\exp(-c' N^{1/40}))$ in operator norm. The coefficients involve only iterated commutators through order $L$. Hence the approximant is a polynomial in $J$ of degree at most $L$, with Clifford grades at most $|a|+2L$ of the same parity as $|a|$. At real times its operator norm is at most two on the chosen event.

For an odd Clifford polynomial $X$ of grades at most $l$, let $D_j$ retain monomials containing $j$ and let $\mathcal N$ be the Clifford degree operator. One has
$$
\{\gamma_j,X\}=2\gamma_j D_j X,\qquad
2\sum_j(D_j X)^*D_j X
=(\mathcal N X)^*X+X^*\mathcal N X-\mathcal N(X^*X).
$$
The second identity follows by testing on monomial pairs. By independent sign averaging, $r^{\mathcal N}$ is an operator-norm contraction for $0\le r\le1$. The scalar Markov polynomial inequality applied to matrix coefficients gives $\|\mathcal N X\|\le C l^2\|X\|$, also with $2l$ for $X^*X$. Applying the formula to $X$ and $X^*$ and using the polynomial approximation of a single evolved site gives
$$
\left\|\sum_j |\{\gamma_i(t),\gamma_j(s)\}|^2\right\|_{\rm op}
\le C L^2 .
\tag{4}
$$
There is the same bound in reversed adjoint order. Use a common time shift to reduce to $s=0$. It also holds with a fixed triple in place of $i$ by the same proof.

Consequently, in a uniformly averaged product of monomials in which each site label occurs twice, exchanging two adjacent Majoranas of distinct labels with a minus sign costs $O(L/\sqrt N)$ in norm. To verify this, write the error as $X\{\gamma_i(t),\gamma_j(s)\}Z$ with unitary products $X,Z$. One of the outside factors is independent of at least one of $i,j$, for example of $j$. Hold the other labels fixed, and use Cauchy for the sum over $j$ putting the anticommutator square next to this independent factor. Equation (4) applies also when excluding a bounded list of labels, by positivity. Restrictions that a bounded number of labels be distinct can be imposed or removed on unitary words at cost $O(1/N)$. In particular exchanging two blocks of two letters costs four such exchanges with an overall positive sign, proving the commutator assertion. Reordering the two copies of a $j$-site product into $j$ pairs costs an even number of exchanges because the second product is adjointed, proving (2).

## A small Gaussian divergence

It suffices for (1) to take $s=0$, since simultaneous translation of all times conjugates each formula. Write $e=\{i\}\cup a$, $|a|=3$, $i\notin a$, and $Q_e=-s_{ia}\gamma_i\Gamma_a$ with $s_{ia}=\pm1$. Then
$$
\partial_t R(t,0)
=\frac{i\sigma}{N}\sum_{i,a} s_{ia} J_e\,\{\Gamma_a(t),\gamma_i\}.
\tag{5}
$$
We can replace $J_e$ in (5) by the partial derivative $\partial_{J_e}$ applied to the adjacent anticommutator, with operator-norm error $O(N^{-\alpha})$ on the stated event. This requires controlling the Gaussian divergence as a random matrix, beyond an identity in expectation.

Let $P_a$ be the triple approximant above. For one fixed time put
$$
D_e=\frac{i\sigma}{N}\sum_{i\in e}s_{i,e\setminus i}
\{P_{e\setminus i},\gamma_i\}.
$$
These matrices are Hermitian at real times, using the disk coordinate real on the real interval. On the good event the derivative-degree calculation in (4) gives
$$
\left\|\sum_e D_e^2\right\|\le C\frac{\sigma^2}{N^2} N^3 L^2\le C L^2/N^2 .
\tag{6}
$$
Indeed sum first over the free single site for each triple, and use the four-term square bound at each quartet. The square root of the norm in (6) has $L^p$ bound $C L/N$ at $p=\lfloor N^{1/4}\rfloor$ including off the event. To check this, a deterministic bound for that square root is
$$
N^{C_1 L}(1+\|J\|)^{C_1 L}.
$$
This follows by bounding the first $L$ coefficients of the inverse disk substitution on a fixed smaller circle and using $\|\mathcal L^k\Gamma_a\|\le(2\sqrt N\|J\|)^k$ for the nested commutators. Its $L^{2p}$ norm is at most $N^{C_2 L}$ by Gaussian moments. Hölder against the exceptional probability $O(e^{-cN})$ gives the claim.

Now apply the decoupling estimate (3) of [the strip proof](strip.md) with degree parameter $L+1$ and matrix operator norm. Conditionally on $J$ the independent Gaussian series is bounded in $L^p$ by $C\sqrt N\|\sum D_e^2\|^{1/2}$, by the trace moment of order $2N$ as in [the column calculation](column.md). We obtain
$$
\left\|\left\|\sum_e(J_e-\partial_{J_e})D_e\right\|_{\rm op}\right\|_{L^p}
\le C L^2/\sqrt N .
$$
Markov therefore gives error at most $N^{-1/4}$ except on probability $O(\exp(-c'N^{1/4}))$ at each fixed time. Returning to the actual triples and their derivatives costs a negligible amount by (3) and the disk approximation. Use a polynomial mesh for simultaneity. The actual expressions and their first time derivatives have polynomial operator bounds on the good event by (3), $\|B\|\le CN$ and real-time unitarity, so a sufficiently fine fixed-power mesh suffices. This proves the replacement in (5).

## Evaluation of the contraction

Use (3) after the replacement. The two factors of $i$ and the sign in $Q_e$ give
$$
\partial_t R(t,0)=\frac{\sigma^2}N
\sum_{i,a}\int_0^t
\{[\gamma_i(v)\Gamma_a(v),\Gamma_a(t)],\gamma_i\}\,dv
+O(N^{-1/4}).
$$
Move the two occurrences of the single site past distinct letters using (4). The resulting integrand in the normalized average is
$$
\{\gamma_i(v),\gamma_i\}\,\{\Gamma_a(v),\Gamma_a(t)\}
$$
up to $O(L/\sqrt N)$ in norm after averaging. The sign in the inner commutator changes because the triple is odd. The distinctness condition between $i,a$ can now be dropped. The first mean is $2R(v,0)$ and the second is $-2 A(t,v)+O(L/\sqrt N)$ by (2), since a triple is anti-Hermitian. Finally $(\sigma^2/N)\sum_{i,a}1=4$. This proves (1), exchanging the order of the resulting two means by the commutator bound and absorbing the logarithmic factor by decreasing $\alpha$.
