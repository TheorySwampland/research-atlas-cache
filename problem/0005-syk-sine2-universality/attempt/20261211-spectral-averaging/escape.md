# A single-copy estimate up to a fixed multiple of the quadratic transfer time

## Input and contribution

The Fourier transform in the Gaussian coefficients, the velocity observable linear in momentum, the quartic Krawtchouk polynomial and the hyperbolic tangent cutoff used below were communicated by the atlas-63 session on 2026-12-12 at 05:35 UTC, attributed to commit `23be99a4`. Its reported two-copy theorem bounds the marked form factor by every inverse power up to $N^{2-\epsilon}$ in $\sqrt N H_N$ time. The paper-5 session independently pointed out the match of trace, parity and normalization. This note gives a self-contained single-copy argument in the model of [Atlas #5](../../problem.md). It uses Plancherel on the **scalar marked trace** after an escape estimate on one matrix-valued wave. No estimate for a cross term with a second copy is needed. The exact-power endpoint and stretched exponential in the following statement are derived here. The argument does not use the reported theorem as a black box.

Use the full normalized trace $\tau$ and
$$
M=\binom N4,\qquad Q_e=-\gamma_e,\qquad
H(J)=\frac1{\sqrt M}\sum_e J_e Q_e,\qquad U_t(J)=e^{it\sqrt N H(J)}.
$$
For every fixed $t_0>0$ there exist $c_0,c_1>0$ such that for all sufficiently large $N$
$$
\boxed{\displaystyle
\sup_{t_0\le |t|\le c_0 N^2}\,
\sup_{\|A\|_{\rm op}\le1}
\mathbb E|\tau(A U_t)|^2
\le e^{-c_1 N^{1/4}} .}
\tag{1}
$$
Here $A$ is deterministic. Extending a positive-block mark by zero and multiplying the full trace by two proves the same conclusion with a changed constant. The time of the original $H_N$ is $\sqrt N t$.

## The wave and its momentum support

Write $g(J)^2$ for standard Gaussian density on the coefficient space. Let $\Psi(t,p)$ be the unitary Fourier transform in $J$ of $g(J) U_t(J)$ with exponential $e^{-ip\cdot J}$. Values lie in the full Clifford matrix space with scalar product $\tau X^*Y$. Use $L_V,R_V$ for left and right multiplication by $V$. Then $\|\Psi\|_{L^2(dp;\tau)}=1$ and
$$
\partial_t\Psi=-\sqrt{N/M}\sum_e R_{Q_e}\partial_{p_e}\Psi.
\tag{2}
$$
Define the matrix $Y_0=H(p)/\sqrt N$ and the operator $Y=L_{Y_0}$. This subscript distinguishes the matrix from the operator, with no time dependence.

There is a constant $B_0$ for which, uniformly for $0\le t\le N^2$,
$$
\int_{\{\|p\|>B_0 N^2\ \text{or}\ \|Y_0\|_{\rm op}>B_0\}}
\|\Psi(t,p)\|_{2,\tau}^2\,dp\le C e^{-cN}.
\tag{3}
$$
Here and below $c,C$ may change. We detail the propagation argument. The [partial-transpose bound](rank.md) at rank one gives
$\|\sum b_e Q_e\|_{\rm op}\le C N\|b\|$ for real $b$. Indeed the sum of the squares of the quartic expectations in any unit vector is at most $C M/N^2$. Its proof works on the full module, or use the bound in each parity by the real structure. Hence the maximal speed in (2), the norm of its coefficient along any unit normal, is at most $C/\sqrt N$. The Lipschitz constant of $Y_0$ in operator norm is at most $C N^{-3/2}$.

At time zero $\Psi=\widehat g(p) I$. Under $|\widehat g|^2 dp$, $p$ is Gaussian with per-coordinate variance $1/4$. It lies in
$\mathcal G=\{\|p\|\le C_0 N^2,\ \|Y_0\|_{\rm op}\le C_0\}$ except for probability at most $C e^{-cN}$. For the matrix bound expand the $2N$-th trace moment, bounding each Wick diagram by its scalar absolute value, to get
$\mathbb E\tau Y_0^{2N}\le(2N-1)!!/(4N)^N$. Multiply by $2^{N/2}$ to bound the operator moment and choose $C_0$ large. The vector bound follows from the scalar Gaussian norm. Impose also on $\mathcal G$ the condition
$$
\|(Y_0^2)_4\|_{2,\tau}\le C_0/N^2,
$$
where the subscript denotes Clifford grade. Indeed the expectation of its squared left side is $O(N^{-4})$. In the Wick expansion only cross pairings of quartets intersecting in two sites survive, with intersection probability $O(N^{-2})$ and overall factor $O(N^{-2})$ from the scaling. On the ball above its left side is $O_{C_0}(N^{-3})$-Lipschitz. To see this, factor the difference of squares into two ordered products, use trace Hölder and $\|V\|_{4,\tau}\le C\|V\|_{2,\tau}$ for quartics by [Boolean comparison](overlap.md), and note that the Lipschitz constant of $Y_0$ in $\|\cdot\|_{2,\tau}$ is $1/\sqrt{NM}$. Compose the norm with radial projection onto the ball, which is nonexpanding. Its median is $O(N^{-2})$ by the moment estimate and the small probability of leaving the ball. Gaussian Lipschitz concentration about the median gives the additional condition with the required probability by increasing the constant.

For a bounded smooth nondecreasing cutoff vanishing at nonpositive values, integrate the energy of (2) against that cutoff of $\operatorname{dist}(p,\mathcal G)-Ct/\sqrt N$. The time derivative is nonpositive by integration by parts since the distance is 1-Lipschitz and the normal speed satisfies the preceding bound. This can first be done with mollified distance and then by a limit. Approximating the step function proves that the energy outside the expanding neighborhood is at most the initial mass outside $\mathcal G$. The two Lipschitz estimates prove (3). We call the expanding neighborhood itself the good region. In particular, every good $p$ can be written $p=p_0+w$ with $p_0\in\mathcal G$ and $\|w\|\le C N^{3/2}$.

## A graded commutator estimate

For a matrix $X$ use the homogeneous decomposition in the basis of all ordered Clifford monomials. Let $\mathcal N$ be multiplication by degree, $D_i$ the projection retaining monomials containing the site $i$. For $0\le r\le1$ the map $r^{\mathcal N}$ is an operator-norm contraction. In fact it averages the independent sign changes of the generators with mean sign $r$, which act by $*$-automorphisms.

We prove on the good region that, for $X$ homogeneous of degree $k$, the commutator $[Y_0,X]$ has only degrees $k+2,k-2$ and the sum of their operator norms is bounded by
$$
C (k+1)^2 N^{-1/2}\|X\|_{\rm op}.
\tag{4}
$$
The commutator is zero in degree zero. For a homogeneous $X$, checking pairs of monomials gives
$$
\sum_i (D_iX)^*D_iX=k X^*X-\tfrac12\mathcal N(X^*X)
$$
and the corresponding formula with the factors reversed. Indeed the common site count of two $k$-sets is $k$ minus half their symmetric difference. Since $r^{\mathcal N}(X^*X)$ is a polynomial of degree at most $2k$ bounded on $[0,1]$ in operator norm, the scalar Markov inequality on matrix coefficients bounds the right side by $C(k+1)^2\|X\|_{\rm op}^2$.

For $Y_0$ the estimate improves to
$$
\left\|\sum_i (D_iY_0)^2\right\|_{\rm op}
=\|4\tau(Y_0^2)I+2(Y_0^2)_4\|_{\rm op}\le C/N ,
\tag{5}
$$
where the subscript denotes Clifford grade. Only grades $0,4,8$ occur in the square. To prove the inequality first take $p_0\in\mathcal G$. Its scalar quadratic term is $O(1/N)$ and the grade-four term has operator norm at most $CN$ times its normalized Hilbert–Schmidt norm by the rank-one estimate, hence $O(1/N)$. For the perturbation $w$ the corresponding matrix has normalized Hilbert–Schmidt norm $O(N^{-1})$. Its square has grade-four term of normalized Hilbert–Schmidt norm $O(N^{-2})$ already by Boolean comparison. Apply the same bound and then $(R+S)^2\le 2R^2+2S^2$ to the differentiated Hermitian matrices to conclude (5).

For a quartet and a $k$-set their commutator is zero unless the intersection size is one or three. The two possible grades of the commutator are $k+2,k-2$, respectively. Thus
$$
\sum_i[D_i Y_0,D_i X]=[Y_0,X]_{k+2}+3[Y_0,X]_{k-2}.
$$
The operator norm of the left side is at most $C(k+1)N^{-1/2}\|X\|_{\rm op}$ by row-column Cauchy and (5). To separate the two grades apply $r^{\mathcal N}$ with $r=e^{-1/(k+2)}$. When both grades are present the two multipliers differ by at least $c/(k+1)$. Solving the two scalar linear equations gives (4).

Define
$$
Z=\frac1N\sum_i L_{\gamma_i}R_{\gamma_i},
\qquad
P_4(z)=\frac{N^4 z^4-(6N-8)N^2 z^2+3N(N-2)}{(N)_4}.
$$
Here $(N)_4$ is the falling factorial. The commuting involutions in $Z$ give
$$
\frac1M\sum_e L_{Q_e}R_{Q_e}=P_4(Z)
\tag{6}
$$
by the elementary symmetric polynomial formula. On a grade $k$ monomial $Z$ acts by the scalar $(-1)^k(1-2k/N)$. The operator $Y$ preserves grade parity and changes grade by at most four. It follows that $\|[Y,Z]\|\le C/N$ on the good region. More generally, if $K$ preserves grade parity and moves grades by at most $b$, then
$$
\|[K,Z]\|\le C(b+1)^2\|K\|/N .
\tag{7}
$$
Indeed the part with a fixed grade displacement has norm at most $\|K\|$ by orthogonality of the blocks, and its commutator has norm at most $2b\|K\|/N$. Norms of operators on the matrix space here use $\tau X^*X$.

Choose $\beta=c_2 N^{1/4}$ with a sufficiently small positive constant. For $|s|\le1$ put
$$
D_s=e^{s\beta Y} Z e^{-s\beta Y}-Z .
$$
We claim
$$
\|D_s\|\le C N^{-1/2},\qquad \|[D_s,Z]\|\le C N^{-3/2}.
\tag{8}
$$
In fact $\operatorname{ad}_Y^n Z$ is the average of
$L_{\operatorname{ad}_{Y_0}^n\gamma_i}R_{\gamma_i}$. Starting at degree one, apply (4) recursively, summing the operator norms of the homogeneous pieces. At step $j$ the current degree is at most $1+2j$, so
$$
\|\operatorname{ad}_Y^n Z\|\le (C/\sqrt N)^n (n!)^2 .
$$
Use the better $C/N$ bound at $n=1$. In the exponential series sum up to $n\le K_0\beta$ with a large fixed $K_0$ depending on $B_0$. The majorants for $n\ge2$ are $(C\beta/\sqrt N)^n n!$. Their ratio is bounded by $1/2$ in this range if $c_2$ is sufficiently small. The tail at $n>K_0\beta$ is $O(e^{-c\beta})$ by $\|\operatorname{ad}_Y^n Z\|\le(2B_0)^n$ and the exponential factorial. This proves the first estimate. For the second use (7) with $b=4n$ on the initial series and note that the extra factor $(4n+1)^2$ is summable against the geometric bound starting at $n=2$.

By (8), uniformly in $s$,
$$
\Re\, P_4(Z+D_s)\ \ge\ c_3 Z^4-C_3 N^{-2} I
\tag{9}
$$
as Hermitian forms. To verify this without requiring normality, for a unit vector $v$ set $a=\|Z^2v\|$, so $\|Zv\|\le\sqrt a$. Then
$$
\|((Z+D_s)^2-Z^2)v\|
\le C N^{-1/2}\sqrt a+C/N
\le \epsilon a+C_\epsilon/N .
$$
The first estimate commutes one $Z$ past $D_s$ using (8), and holds for $D_s^*$ as well. Pair the two squared operators to estimate the real fourth moment from below by $(1-C\epsilon)a^2-C_\epsilon/N^2$. The quadratic term in $P_4$ costs at most $C(a+N^{-1})/N$, absorbed by Young's inequality. This proves (9) with constants independent of time and $N$.

## Escape in the good region

Let $F(v)=(1-\tanh(\beta v))/2$ and $\chi(v)=\sqrt{\beta/2}/\cosh(\beta v)$, so $\chi^2=-F'$. For a scalar threshold $u=u(t)$ define
$$
\mathcal B(t)=\int \langle\Psi,F(Y-u)\Psi\rangle\,dp .
$$
By (2), the left multiplication observable commutes with the velocities on the right. Integration by parts in $p$ gives
$$
\mathcal B'(t)=\int\langle\Psi,
\{u'\chi^2(Y-u)+\mathrm D F_{Y-u}[P_4(Z)]\}\Psi\rangle\,dp .
\tag{10}
$$
Here $\mathrm D F$ is the matrix derivative. The factor $\sqrt{N/M}$ from (2) times $1/\sqrt{NM}$ from $Y$ is exactly $1/M$, giving (6). The derivative in (10) is uniformly bounded in operator norm by $C\beta$, even outside the good region. For this use the divided difference as an integral of $F'$ on a line segment, then Fourier inversion of $F'$. The absolute Fourier integral is $O(\beta)$ by scaling, and the exponentials on either side of the direction are unitary. All the integrations can first be done with compact cutoffs in $p$ since the wave at fixed $N,t$ is Schwartz.

For self-adjoint $X$ and any matrix $K$, the scalar hyperbolic tangent divided difference gives
$$
-\mathrm D F_X[K]=
\chi(X)\left(\frac12\int_{-1}^1 e^{s\beta X}K e^{-s\beta X}\,ds\right)\chi(X).
\tag{11}
$$
Indeed the middle coefficient on an entry in an eigenbasis is $\sinh(\beta(x-y))/(\beta(x-y))$. Combining (9)–(11) bounds $\mathcal B'$ above by
$$
\int_{\rm good}
\left((u'+C_3/N^2)\|\chi(Y-u)\Psi\|^2
-c_3\|Z^2\chi(Y-u)\Psi\|^2\right)dp+O(e^{-cN})
\tag{12}
$$
for bounded $u'$.

During a short fixed interval $0\le t\le t_1\le t_0$, with $t_1>0$ small enough, the wave has exponentially small squared norm outside Clifford grades $\le N/8$. In fact except on a Gaussian event of probability $O(e^{-cN})$ one has $\|\sqrt N H(J)\|_{\rm op}\le C N$ by the moment bound used for (3). Truncate the exponential after $\lfloor N/32\rfloor$ factors. Its tail on this event has norm $O(e^{-cN})$ by taking $t_1$ small, and the polynomial lies in the claimed grade band. On the exception bound the original wave by unitarity, and use Plancherel for the orthogonal grade projection. Only even grades occur. Thus $Z\ge3/4$ on the retained subspace.

For $|u|\le1$, the multiplier $\chi(Y-u)$ moves a negligible amount of this wave to $Z<1/2$ on the good region. To verify the assertion, approximate the scalar function $\chi(v-u)$ on $[-B_0,B_0]$ by a polynomial of degree $\lfloor N/64\rfloor$. The error is at most $C\beta^{3/2}\exp(-c N/\beta)$ uniformly. Indeed substitute $v=B_0\cos\theta$ and shift the Fourier contour of this even periodic function by distance $c/\beta$, where the function stays bounded by $C\sqrt\beta$. Summing the tail gives this bound, and the cosine polynomial is a polynomial in $v$. Its displacement of grades is at most $4\lfloor N/64\rfloor$, so it cannot take grades $\le N/8$ above $N/4$. The preceding wave bound, (3), and $\|\chi\|_\infty\le C\sqrt\beta$ prove the assertion.

Take a small fixed $v_0>0$ less than $c_3/32$, with $v_0 t_1<1$. Set $u(0)=-v_0 t_1/2$ and $u'=v_0$ until $t_1$. Since $Z^4\ge1/16$ on $Z\ge1/2$, (12) gives $\mathcal B'(t)\le C\exp(-cN/\beta)$ there. For $t\ge t_1$ take $u'=-C_3/N^2$. Equation (12) gives $\mathcal B'(t)\le C e^{-cN}$ for the rest of the time interval. Choose $0<c_0\le1$ small so $u(t)\ge u_*:=v_0 t_1/4>0$ whenever $t_1\le t\le c_0 N^2$.

## The trace test

A final feature of the single-copy proof is that on the good region, for any fixed $b>0$,
$$
\tau \mathbf1_{\{|Y_0|\ge b\}}\le C_b e^{-c_b N^{1/4}}.
\tag{13}
$$
Indeed $\|Y_0\|_{2,\tau}\le C/\sqrt N$. The same absolute-value comparison of Clifford words with Boolean polynomials as in (5) of [the tilted bound](tilt.md) gives $\|Y_0\|_{2p,\tau}\le (2p-1)^2\|Y_0\|_{2,\tau}$. Choose $p$ a sufficiently small positive constant times $N^{1/4}$ and use Markov's inequality.

At time zero (13) and (3) give $\mathcal B(0)\le C e^{-c N^{1/4}}$ by splitting at $|u(0)|/2$ and using the scalar tail of $F$. By (12) the same bound holds up to $c_0N^2$. For $t\ge t_1$ the squared $L^2$ mass of $\Psi$ on the left spectral subspace $Y\le u_*$ is at most $2\mathcal B(t)$, since $F(Y-u)\ge1/2$ there. On the complementary subspace put $P=\mathbf1_{\{Y_0>u_*\}}$. Uniformly for any deterministic contraction $A$,
$$
|\tau(A P\Psi)|^2\le \tau(P)\,\tau(\Psi^*\Psi).
$$
Integrate, using (13) on the good region and the energy bound on its complement. Finally scalar Plancherel gives
$$
\mathbb E|\tau(A U_t)|^2=\int |\tau(A\Psi(t,p))|^2\,dp .
$$
This proves (1) for positive time, and adjunction gives negative time. The argument even bounds the integral of the pointwise supremum over contractions on the Fourier side. It does not allow a disorder-dependent mark on the original side.

The fixed multiple in (1) comes from the loss $C_3/N^2$ in (9). This positivity estimate does not propagate to arbitrary times at fixed $N$.
