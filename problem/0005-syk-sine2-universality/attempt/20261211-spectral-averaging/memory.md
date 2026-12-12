# A bound at the central transition frequency for every initial state

We apply [the retarded operator equation](retarded.md). The next estimate is in the **difference of energies**, without selecting a macroscopic initial shell. The estimated quantity is the squared norm of the time averages of all the quartet marks on an arbitrary unit vector. The passage to scalar kernels retains a complex correlation function, even at the center.

## Theorem

Use $B=\sqrt N H$ and $Q_e(t)=e^{itB}Q_e e^{-itB}$. There exist absolute $c,\epsilon>0$ such that, with probability at least $1-O(\exp(-N^\epsilon))$, for all $1\le T\le c\log N$,
$$
\boxed{\quad
\left\|\frac1M\sum_e
\left|\frac1T\int_0^T Q_e(t)\,dt\right|^2\right\|_{\rm op}
\le \frac1T+O(N^{-\epsilon}).
\quad}
\tag{1}
$$
In particular, with $P_I=\mathbf1_I(B)$, on the same event for every interval of length $h$,
$$
\|P_I S_4(P_I)P_I\|_{\rm op}\le C(h+1/\log N).
\tag{2}
$$
This has the expected order for a window shrinking sufficiently slowly in the $B$ units. For very narrow windows [the pair-space estimate](quartet.md) gives an independent power saving. The estimates concern actual four-site transfer, with no assumption that the chosen state is typical. Neither determines the relative transition probabilities at an individual spacing.

## From nearly commuting matrices to scalar correlations

Here is a quantitative reduction used only for products of bounded length. Take the event of [the operator equation](retarded.md) with exponent $\alpha>0$, intersected with the event of [the column estimate](strip.md). Use the whole time interval $[0,T_0]$, $T_0=c\log N$. The kernel $K(t,s)$ there has norm at most one and is Lipschitz in both arguments with an absolute constant by the derivative column bound and Cauchy–Schwarz. For any unit vector $v$ we construct a probability distribution on unit vectors $w$, depending on $v$ and the sample. Set
$$
k_w(t,s)=\langle w,K(t,s)w\rangle,\qquad
r_w=\Re k_w,\qquad a_w=\Re(k_w^3).
$$
Each $k_w$ is a complex positive definite kernel with diagonal one, by the Gram formula for the column of $\gamma_i(t)w$. Each $r_w$ and $a_w$ is a real positive definite kernel with the same diagonal, by tensor products and conjugation.

We claim that for some $\kappa>0$ the following hold, uniformly in the input:
$$
\begin{aligned}
\langle v,K(t,s)^4 v\rangle
 &=\mathbb E_w k_w(t,s)^4+O(N^{-\kappa}),\\
\mathbb E_w\sup_{0\le s\le t\le T_0}
\left|\partial_t r_w(t,s)+16\int_s^t a_w(t,u)r_w(u,s)\,du\right|
&\le C N^{-\kappa}.
\end{aligned}
\tag{3}
$$

### Construction

On a time grid of mesh at most $N^{-\alpha/20}$ list the real and imaginary Hermitian parts of $K(t,s)$ over all pairs of grid points as $H_1,\ldots,H_m$. We may take $m\le C N^{\alpha/8}$ for large $N$. Pairwise commutators have norm $O(N^{-\alpha})$. Put $\delta=N^{-\alpha/4}$. For each $H_j$ use the isometry from the spinor space to square-integrable vectors in one extra real variable $y_j$, given by
$$
W_j w(y_j)=(2\pi\delta^2)^{-1/4}
\exp\left(-(H_j-y_j)^2/(4\delta^2)\right)w .
$$
Apply these isometries in order to $v$, retaining all variables, to get a vector function $q(y)$. Take probability $\|q(y)\|^2\,dy$ and the unit vector $w=q(y)/\|q(y)\|$ off its zero set.

For any bounded matrix $D$,
$$
\|D W_j-W_j D\|\le C\delta^{-1}\|[D,H_j]\|.
$$
Indeed Fourier transformation of the extra variable gives the product of a normalized scalar Gaussian wave and $e^{-i\xi H_j}$, with second frequency moment $O(\delta^{-2})$. Use Duhamel on the commutator. By telescoping isometries,
$$
|\mathbb E_w\langle w,Dw\rangle-\langle v,Dv\rangle|
\le C m\delta^{-1}\max_j\|[D,H_j]\|.
\tag{4}
$$
Moreover
$$
\left(\int\|(H_j-y_j)q(y)\|^2dy\right)^{1/2}
\le \delta+C m N^{-\alpha}/\delta .
$$
At its own step this norm is exactly $\delta$, by the Gaussian variance. Each subsequent step incurs at most the commutator cost above. Centering at $\langle w,H_j w\rangle$ only decreases the conditional squared error. Summing squares and taking a square root gives an expected maximum over $j$ of at most $\sqrt m(\delta+C mN^{-\alpha}/\delta)$ for the centered errors on $w$. Pass to all times by Lipschitz continuity. Thus for some $\kappa'>0$,
$$
\mathbb E_w\sup_{t,s}\|(K(t,s)-k_w(t,s))w\|
\le C N^{-\kappa'}.
$$
This includes adjoints by swapping $t,s$. In matrix elements on $w$ replace bounded products of a fixed number of these kernels by scalar products, one factor at a time from the right. Use (4) on $D=K(t,s)^4$ to obtain the first line of (3). For the second, take the matrix element of the retarded equation directly on $w$ and replace the products under the integral. The time factor is at most logarithmic. This proves (3), without asserting norm approximation by exactly commuting matrices.

## A scalar integral inequality

Fix a continuous positive definite kernel $k$ as above, and write $r=\Re k$, $a=\Re(k^3)$. Suppose
$$
\partial_t r(t,s)=-16\int_s^t a(t,u) r(u,s)\,du+e(t,s),
\qquad |e(t,s)|\le d
\tag{5}
$$
for $0\le s\le t\le T$. Then
$$
0\le\int_0^T\int_0^T k(t,s)^4\,dt\,ds
\le T+2T^3 d .
\tag{6}
$$

To prove this take real unit vectors $z_t$ with Gram kernel $a$. One construction uses formal finite linear combinations of time labels, factors out the null space and completes. The vectors are norm-continuous by continuity of $a$. Call their real Hilbert space $\mathcal B$. On $\mathbb R\oplus\mathcal B$ solve the orthogonal evolution
$$
U'(t)=
\begin{pmatrix}
0&-4z_t^*\\
4z_t&0
\end{pmatrix} U(t),\qquad U(0)=I .
$$
Existence follows from bounded continuous coefficients by iteration. Write $e_0=(1,0)$, $y_t=U(t)^*e_0$ and $\tilde r(t,s)=\langle y_t,y_s\rangle$. Starting at time $s$ with $e_0$, integration of the second component of $U(t)U(s)^*e_0$ and substitution into the first shows that $\tilde r$ solves (5) with zero error. Duhamel with forcing $e(t,s)e_0$ in this same system gives
$$
|r(t,s)-\tilde r(t,s)|\le T d
$$
on the square by symmetry, using the common initial value one. For example the second component for the forced solution is $4\int_s^t z_u r(u,s)\,du$.

The operator $C_T=\int_0^T z_t y_t^*\,dt$ has trace norm at most $T$ by integration of rank-one operators. Its operator norm is at most $1/2$ since $4C_T$ is exactly the second block row of $U(T)-U(0)$. Therefore
$$
\int_0^T\int_0^T a(t,s)\tilde r(t,s)\,dt\,ds
=\|C_T\|_{\rm HS}^2\le T/2 .
$$
Finally $2ar=\Re(k^4)+\Re(k^3\bar k)$. Both $k^4$ and $k^3\bar k$ are positive definite kernels, so their integrals over the square are real and nonnegative. This proves (6). The use of both positive kernels permits a nonzero imaginary part in $k$.

## Return to spinor operators

Apply (6) conditional on $w$ with the supremum error from (3). Equation (2) of [the retarded estimate](retarded.md) with $j=4$ and the first line of (3) then give (1) by expansion of the square and the arbitrary starting unit vector $v$. The losses after normalized integration are bounded by $O((1+T_0)N^{-\kappa})$ plus the retarded approximation error. Decrease $\epsilon$ to absorb them.

To prove (2) choose $T=\min(c\log N,1/h)$ when $h\le1$, allowing $h=0$ by taking the first argument. The time average in (1) multiplies each matrix element in the $B$ basis by
$$
m(T(b_i-b_j)),\qquad m(x)=\int_0^1 e^{itx}\,dt .
$$
Take a smooth compactly supported function $\psi$ equal to $1/m$ on $[-1,1]$, possible because $m$ has no zero there. For $b_i,b_j$ in $I$ the inverse multiplier is $\psi(T(b_i-b_j))$. By Fourier inversion it applies as an absolutely integrable superposition of unitary conjugations. These unitaries commute with $P_I$. Thus the norm of the column with entries $M^{-1/2}P_I Q_e P_I$ is at most $\|\widehat\psi\|_1/(2\pi)$ times the column norm in (1) before squaring. Squaring proves (2). The case $h>1$ follows by contraction. Restricting to positive parity preserves both estimates.

## A frequency shift

Put $L_{T,\omega}=M^{-1}\sum_e|T^{-1}\int_0^T e^{i\omega t}Q_e(t)\,dt|^2$. One also has
$$
\left\|\frac{L_{T,\omega}+L_{T,-\omega}}2\right\|_{\rm op}
\le \frac1T+\frac{|\omega|}2+O(N^{-\epsilon})
$$
on the same event, uniformly in frequency. In the scalar proof replace $C_T$ by $\int_0^T e^{i\omega t}z_t y_t^*dt$, allowing complex scalars. Its trace norm is at most $T$ and integration by parts in the block row of the orthogonal evolution bounds its operator norm by $(2+T|\omega|)/4$. The Hilbert–Schmidt square involves the weight $\cos(\omega(t-s))$ on the real kernel $a\tilde r$. Both positive kernels at the end of the proof give nonnegative integrals with the cosine weight, which is the mean of the two modulation tests. All error estimates are unchanged. For one sign alone positivity gives twice the bound. For an interval average between two nearby energies an estimate of the same order also follows by simply using the convex hull of the two windows in (2).
