# Concentration of the momentum observable

We compute the location of the outgoing wave used in [the escape estimate](escape.md). This gives an explicit open interval of admissible time constants for inverse-power accuracy. It will also identify the scaled Gaussian degree of a unitary evolution in [the time integral calculation](wave.md).

Use $B=\sqrt N H$, $U_t=e^{itB}$, the full normalized trace $\tau$, $M=\binom N4$ and
$$
\Psi_t=\mathcal F_J(g U_t),\qquad Y=L_{H(p)/\sqrt N},\qquad
\gamma_t=\int_0^t f(s)^4\,ds,\qquad \gamma=\pi\rho_4(0)=\lim_{t\to+\infty}\gamma_t .
$$
Here $g^2$ is standard Gaussian density, $\mathcal F_J$ is the unitary Fourier transform with phase $e^{-ip\cdot J}$ and $f$ is the [single-site characteristic function](transfer.md). Use $\|\cdot\|$ for the Hilbert norm in momentum with trace $\tau$. Spectral projections of $Y$ act on the left, separately at each $p$.

## Result

For any fixed $R,\epsilon>0$ and any fixed $A>0$,
$$
\sup_{0\le t\le R}
\left\|\mathbf1_{\{|Y-\gamma_t|>N^{-1/2+\epsilon}\}}\Psi_t\right\|
=O_{R,A,\epsilon}(N^{-A}).
\tag{1}
$$
For any fixed $\epsilon>0$ there is $R_\epsilon<\infty$ such that
$$
\sup_{R_\epsilon\le t\le N^2}
\left\|\mathbf1_{\{Y\le\gamma-6t/N^2-\epsilon\}}\Psi_t\right\|
=O_{A,\epsilon}(N^{-A}) .
\tag{2}
$$
In particular for every $a>0$ and every $0<c<\gamma/6$,
$$
\sup_{a\le |t|\le cN^2}\ \sup_{\|D\|_{\rm op}\le1}
\mathbb E|\tau(D U_t)|^2=O_{A,a,c}(N^{-A}) ,
\tag{3}
$$
for deterministic $D$. The same holds in the positive sector. Thus one can use any original frequency cutoff $cN^{5/2}$ in this range in the [band-limited scalar estimates](endpoint.md) with inverse-power precision. We do not claim a stretched exponential throughout this enlarged interval or assert that $\gamma/6$ is a physical transition time.

## A polynomial estimate at fixed time

For matrix functions of $J$, write $\|D\|_q=(\mathbb E\tau|D|^q)^{1/q}$. A polynomial of length $L$ here means a matrix polynomial of Gaussian degree at most $L$ with all Clifford grades at most $L$. For $L\le C_0\log N$,
$$
\|D\|_4\le 3^L\|D\|_2,\qquad
\Big\|\sum_e Q_e \partial_{J_e}D\Big\|_2\le\sqrt{M L}\|D\|_2.
\tag{4}
$$
For the first inequality apply the [Boolean comparison](rank.md) pointwise, then Minkowski to sum the squared absolute polynomial coefficients and use scalar Gaussian hypercontractivity up to degree $L$. The scalar fourth norm bound here also follows from the Boolean bound by replacing each Gaussian variable by an independent normalized sum of signs and taking the limit of polynomial moments at fixed size. For the second inequality apply Cauchy to the sum, then use the Gaussian Hermite expansion for the sum of squared derivatives. In particular for any $\sigma>0$, some $b>2$ sufficiently close to two gives $\|D\|_b\le N^\sigma\|D\|_2$ by interpolation. The choice of $b$ may depend on $C_0,\sigma$.

Put $V_e(s)=U_s Q_e U_{-s}$. By differentiating the Fourier input and applying Duhamel, one has exactly
$$
(Y-\gamma_t)\mathcal F_J(g D U_t)
=\mathcal F_J\left(g\,\mathcal R_t(D) U_t\right),
$$
where
$$
\mathcal R_t(D)=
-\frac{i}{\sqrt{NM}}\sum_e Q_e\partial_{J_e}D+
\frac{i}{2\sqrt N}H D+
\int_0^t \mathbb E_e Q_e D V_e(s)\,ds-\gamma_t D .
\tag{5}
$$
In (5), $\mathbb E_e$ is the uniform quartet average. For $0\le t\le R$, $\sigma>0$ and length at most $C_0\log N$ we have
$$
\|\mathcal R_t(D)\|_2\le C_{\sigma,C_0,R} N^{-1/2+\sigma}\|D\|_2 .
\tag{6}
$$
Indeed (4) treats the first term. The fixed moment bounds on $H$ and Hölder with $b$ above treat the second. For the integral, move $D$ past $Q_e$ to the left. The part after moving it, together with the scalar subtraction, is
$$
D\int_0^t (S_4(U_s)U_{-s}-f(s)^4 I)\,ds.
$$
Use the [matrix transfer estimate](conditional-transfer.md) in any fixed high moment and (4), using $\sigma/2$ in each factor. Changing the polynomial normalization there to the exact clock changes the scalar function by $O_R(N^{-1})$. The remaining commutator term costs at most
$$
R\left(\mathbb E_e\|[Q_e,D]\|_2^2\right)^{1/2}
\le 4R\sqrt{L/N}\,\|D\|_2.
$$
In fact conjugation by $Q_e$ changes a Clifford coefficient's sign only on odd intersection with its index set. A set of size at most $L$ is hit with probability at most $4L/N$. This proves (6).

For iteration we need an approximation that stays polynomial. For **every** fixed $K>0$, $\mathcal R_t(D)$ admits a polynomial approximant of length at most $(C_0+C_{K,R,C_0})\log N$ with error $O(N^{-K}\|D\|_2)$ in $\|\cdot\|_2$. Only $V_e(s)$ needs approximation. By [the commutator strip estimate](conditional-transfer.md), the analytic function $V_e$ is bounded in $\|\cdot\|_4$ on a fixed strip independently of $N,e$. Transfer the strip to the disk by a conformal map sending zero to zero. On the compact image of $[-R,R]$ the geometric tail after $C\log N$ terms is $O(N^{-K'})$ in this norm for any prescribed $K'$ by increasing $C$. Each coefficient is a linear combination of nested commutators through that order and hence has both degrees $O(1+C\log N)$. Use (4) and Hölder with $K'$ large compared to $K+C_0\log 3$.

## Iteration with a momentum cutoff

Fix an integer $k$ and $K$ much larger than $k+A$. Starting with $D_0=I$, let $D_{j+1}$ be the approximant just constructed for $\mathcal R_t(D_j)$, $0\le j<k$. All lengths are bounded by fixed multiples of $\log N$ depending on $k,K,R$. By (6),
$$
\|D_j\|_2\le C_{k,K,R,\sigma} N^{-j(1/2-\sigma)},\qquad 0<\sigma<1/2 .
$$
The approximations can be iterated in momentum after applying $P=\mathbf1_{\{\|H(p)/\sqrt N\|_{\rm op}\le B_0\}}$, where $B_0$ is from (3) of [the escape note](escape.md). Since $P$ commutes with $Y$ and $\|(Y-\gamma_t)P\|_{\rm op}\le B_0+R$, a telescoping sum using (5) gives
$$
\|P(Y-\gamma_t)^k\Psi_t\|
\le C_{k,K,R,\sigma}\big(N^{-k(1/2-\sigma)}+N^{-K}\big).
$$
The neglected wave $(1-P)\Psi_t$ has exponentially small norm. Applying the spectral bound with $\sigma<\epsilon$ and then choosing $k$ sufficiently large proves (1). In particular we have not propagated a small unweighted approximation error by an unbounded operator.

## The coefficient in the loss of positivity

In (8) of [the escape note](escape.md) take $\beta=N^{1/8}$ instead. The proof by the commutator series gives, on the good momentum region and for $|s|\le1$,
$$
D_s=e^{s\beta Y}Ze^{-s\beta Y}-Z,\qquad
\|D_s\|=O(N^{-3/4}),\qquad \|[D_s,Z]\|=O(N^{-7/4}) ,
$$
where $Z=N^{-1}\sum L_{\gamma_i}R_{\gamma_i}$. The first order term is $O(\beta/N)$, and the terms starting at second order sum to $O(\beta^2/N)$ by the same ratio and tail bounds. The extra commutator contributes $O(N^{-1})$ to each fixed order with a summable polynomial factor.

Write $a_v=\|Z^2v\|$ for a unit vector in the matrix space at fixed $p$. Then
$$
\|((Z+D_s)^2-Z^2)v\|
\le C(N^{-3/4}\sqrt{a_v}+N^{-3/2})
\le C N^{-1/4}(a_v+1/N)
$$
and the same holds for $D_s^*$. By pairing the squared operators the error in the fourth power is at most $C N^{-1/4}(a_v^2+N^{-2})$ in the quadratic form. With
$$
P_4(z)=\frac{N^4 z^4-(6N-8)N^2z^2+3N(N-2)}{(N)_4}
$$
this gives
$$
\Re\langle v,P_4(Z+D_s)v\rangle
\ge (1-o(1))a_v^2-(6+o(1))a_v/N+(3-o(1))/N^2
\ge -(6+o(1))/N^2 .
\tag{7}
$$
The last constant comes from minimizing $a^2-6a+3$.

For $\epsilon>0$ small fix $R=R_\epsilon$ with $\gamma_R\ge\gamma-\epsilon/8$. Start the moving threshold at $u(R)=\gamma-\epsilon/4$, with slope $-(6+\epsilon/4)N^{-2}$. Equations (10)–(12) of [the escape proof](escape.md) with (7) show that the mass tested against $F(Y-u)$ has derivative bounded above by $O(e^{-c'N})$, where $F(v)=(1-\tanh(\beta v))/2$. At $R$ its value is smaller than every inverse power by (1) and the exponential tail of the scalar cutoff. Throughout $R\le t\le N^2$ the threshold stays above $\gamma-6t/N^2-\epsilon$. This proves (2). Larger $\epsilon$ follows by inclusion.

For $a\le t\le R$ use (1) with $\gamma_a>0$, and up to $cN^2$ use (2) with sufficiently small $\epsilon$. Thus except for inverse-power errors the wave lies above a fixed positive threshold in $Y$. The trace-rank estimate (13) and the last Plancherel pairing of [the escape proof](escape.md) give (3), using adjunction for negative time. Exactly the same replacement of the late-time threshold works in [the moving-mark estimate](dynamic.md), whose short-time argument is unchanged.
