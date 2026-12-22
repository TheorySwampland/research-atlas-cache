# Finite angular slope and the bounded current algebra

The gap between fixing a symmetric current vector and fixing its bounded functional calculus is genuine. We use the idea of the earlier [finite-slope theorem][old] and [fixed-point argument][fixed]. Here is a proof with two **finite trace spectral windows**. It avoids evaluating an unbounded congruence weight or differentiating on an assumed invariant operator domain. The physical bound on the slope is proved in [the mixing argument](mixing.md).

## Statement

Let $\varphi$ be a normal state on a von Neumann algebra $M$, let $S$ be self-adjoint affiliated with $M$ and $\varphi(S^2)<\infty$. Set $\alpha_s=\operatorname{Ad}e^{isS}$, $\psi=\varphi\circ\alpha_{-s}$, $p=s(\varphi)$. Use $\mathcal E$ of (2) in [comparison](comparison.md). Suppose for each $s\in\mathbb R$,
$$
 0\le\mathcal E_\varphi(S)-\mathcal E_{(1-t)\varphi+t\psi}(S)
               \le C(s)t+o_s(t)
 \tag{1}
$$
with a locally bounded majorant. Then $p$ commutes with every $e^{isS}$.

For the application one may first reduce by $\bigvee_s\alpha_s(p)$, which commutes with $S$ and is a countable join by strong continuity. Use the continuous core with trace $\tau$ and dual action $\theta_u$ in the [Haagerup convention][hjx],
$$
 \theta_u(h_\omega)=e^{-u}h_\omega,\qquad
 \tau\circ\theta_u=e^{-u}\tau,\qquad
 \tau(h_\omega^{1/2} A h_\omega^{1/2})
     =\omega\left(\int\theta_u(A)\,du\right)
 \quad(A\ge0).
 \tag{2}
$$
Here $h_\omega$ denotes the density of the dual weight. Use $\operatorname{tr}_H$ for the Haagerup trace on homogeneous $L^1$, and $\|\cdot\|_{2,\tau}$ for ordinary semifinite $L^2$. We use Lebesgue measure $du$ in the dual action average, with the corresponding original Haar measure $dt/(2\pi)$. The two traces must not be interchanged. Products of $\tau$-measurable operators below are taken in the measurable-operator algebra. We never assume $S$ is itself $\tau$-measurable.

Put $X=h_\varphi^{1/2}$, $Y=h_\psi$, $S_n=S1_{[-n,n]}(S)$, and
$$
 P=1_{[1,\exp(1)]}(X^2),\qquad
 P_s=1_{[1,\exp(1)]}(Y),\qquad C_s=Y P_s .
$$
All three are bounded with finite trace support. Endpoints make no difference by homogeneity. Since $\int\theta_u(P)du=p$, (2) gives
$$
 \tau(P H P)=\operatorname{tr}_H H
     \quad\text{for }H\in L^1(M)_+,\ s(H)\le p .
 \tag{3}
$$
Also $C_s=e^{isS}C_0e^{-isS}$ and $\tau(C_s a)=\psi(a)$ for $a\in M$. For positive $a$ apply (3) with the window of $Y$ to $H=Y^{1/2}aY^{1/2}$. This gives the claimed order with no commutativity requirement on $a$. In particular $S C_s^{1/2}$ is in ordinary $L^2(\tau)$.

## Estimate on a single resolvent

For $t>0$ put $Z_t=((X^2+tY)^{1/2}-X)/t\ge0$ and $R_\lambda=(X^2+\lambda)^{-1}$. Define the measurable products
$$
 B_{\lambda,n}=X^{1/2}S_n R_\lambda Y^{1/2},\qquad
 B_\lambda=\lim_{n\to\infty} B_{\lambda,n}
       \quad\text{in measure}.
$$
The limit exists, since
$$
 S_n R_\lambda Y^{1/2}
   =\lambda^{-1}\big(S_nY^{1/2}-(S_nX)\,X R_\lambda Y^{1/2}\big).
 \tag{4}
$$
Both $S_nY^{1/2}$ and $S_nX$ converge in Haagerup $L^2$ by the finite second moments, hence in measure. We shall prove
$$
 \|B_1\|_{2,\tau}^2
    \le \frac\pi2 \big(q_\varphi(S,S)+C(s)/2\big) .
 \tag{5}
$$

For each **bounded** $S_n$ use the positive resolvent difference
$$
 D_{\lambda,t}=
 \frac{R_\lambda-(X^2+tY+\lambda)^{-1}}{t}
 =R_\lambda Y^{1/2}(1+tY^{1/2}R_\lambda Y^{1/2})^{-1}Y^{1/2}R_\lambda .
$$
The resolvent identity holds in the measurable algebra, or by multiplying out the two inverses there. On any compact interval of $\lambda>0$, $\int\lambda^{1/2}D_{\lambda,t}\,d\lambda\le\pi Z_t$ by the positive square-root formula. For unbounded $X^2,Y$ use the bounded truncations of the scalar square-root integral at the two ends, then convergence in measure of the two functional calculi. The differences of the partial integrals are positive. Apply congruence by $S_nX^{1/2}P$, which is bounded, and take $\tau$. By (3) and monotone integration,
$$
 \int_0^\infty \lambda^{1/2}
     \|P B_{\lambda,n}(1+tY^{1/2}R_\lambda Y^{1/2})^{-1/2}\|_{2,\tau}^2\,d\lambda
 \ \le\ \pi\,\operatorname{tr}_H
       (X^{1/2}S_n Z_t S_n X^{1/2}).
 \tag{6}
$$
The integral on the left is exactly
$$
 \|B_{1,n}(1+tY^{1/2}R_1Y^{1/2})^{-1/2}\|_{2,\tau}^2.
$$
Indeed $\theta_{\log\lambda}(B_{1,n})=\lambda^{1/4}B_{\lambda,n}$ and the positive factor transforms into the indicated factor at $\lambda$. With trace scaling the integral becomes $d\lambda/\lambda$ against the left spectral window $1_{[1,\exp(1)]}(\lambda X^2)$. This integrates to $p$, which is the identity on the range in question. This window calculation uses only positive integrands. Before square integrability is known, apply normal monotone integration to spectral truncations of $CC^*$ with $C=B_{1,n}(1+tY^{1/2}R_1Y^{1/2})^{-1/2}$, using $\tau(PCC^*P)=\tau((CC^*)^{1/2}P(CC^*)^{1/2})$.

Expand $q_{\varphi+t\psi}(S_n,S_n)$ with the two copies of $X+t Z_t$. The two cross terms are equal to $t$ times the trace on the right of (6), and the quadratic remainder is nonnegative. Therefore (6) is bounded by $\pi(q_{\varphi+t\psi}(S_n,S_n)-q_\varphi(S_n,S_n))/(2t)$. Send $n\to\infty$ by (4), trace Fatou and spectral truncation of the finite moments. Send $t\downarrow0$ by Fatou again. The right factors in (6) at $\lambda=1$ tend to one in measure by measurability of $Y^{1/2}R_1Y^{1/2}$. The slope (1) with mixture fraction $t/(1+t)$, homogeneity and equal $S^2$ moments give (5).

## Testing the derivative on the second window

The same dual scaling now on the **right** gives
$$
 \int_0^\infty\lambda^{1/2}\|B_\lambda P_s\|_{2,\tau}^2\,d\lambda
       =\|B_1\|_{2,\tau}^2 .
 \tag{7}
$$
The integrated window is the support of $Y$, and $B_1=B_1s(Y)$ by (4). Let $r_\epsilon=(X+\epsilon)^{-1}$. The scalar Stieltjes identity and (7) show that
$$
 \begin{split}
 K_\epsilon&=\lim_n X^{1/2}S_n r_\epsilon C_s^{1/2}
       =\frac1\pi\int_0^\infty
            \frac{\lambda^{1/2}}{\lambda+\epsilon^2}\,B_\lambda P_s\,d\lambda,\\
 \|K_\epsilon\|_{2,\tau}^2&\le
          \frac{1}{2\pi\epsilon}\|B_1\|_{2,\tau}^2 .
 \end{split}
 \tag{8}
$$
The first limit is in measure. Its existence follows by writing $S_n r_\epsilon=(S_n-S_n X r_\epsilon)/\epsilon$ before multiplying by the window. The integral is in ordinary $L^2(\tau)$ by Cauchy–Schwarz and $\int_0^\infty\lambda^{1/2}(\lambda+\epsilon^2)^{-2}d\lambda=\pi/(2\epsilon)$. To verify the equality take compactly truncated scalar integrals $f(X)$ for $r_\epsilon$. On every such interval use (4), or first multiply the integrand by left spectral cutoffs on $X^{1/2}$ and $S_n X$ replaced by its measure limit. More explicitly the integral of the right side of (4) after multiplication by $X^{1/2}$ and $P_s$ is
$$
 X^{1/2}\left(f(0)\lim_n S_n C_s^{1/2}
       +(\lim_n S_n X)\frac{f(X)-f(0)}{X} C_s^{1/2}\right).
 \tag{9}
$$
One can pull these fixed measurable left factors through the compact integral by first left-cutting the two products $X^{1/2}$ and $X^{1/2}\lim_n S_n X$ to be bounded, on projections increasing to one. The first term already has $L^2(\tau)$ right factor, and the second has bounded continuous multipliers followed by $C_s^{1/2}$. The two cutoffs can be intersected along a sequence with trace complements tending to zero. The cut expressions are continuous in $L^2(\tau)$ on compact $\lambda$ ranges. They converge pointwise in that space to the column whenever its norm is finite, giving strong measurability for the integral by (7). Thus the integral identity holds in measure. As the truncated interval exhausts $(0,\infty)$ the difference quotients of $f$ are uniformly bounded by $\epsilon^{-2}$ and converge pointwise for $X>0$. Their value at zero is immaterial since $(\lim S_nX)1_{\{0\}}(X)=0$. Multiplying on the right by the finite window gives convergence in measure, so (9) proves the asserted identity without a domain assumption on $r_\epsilon$ relative to $S$.

Put $p_\epsilon=Xr_\epsilon$ and $F_\epsilon=\epsilon Xr_\epsilon^2$. The derivative of $\alpha_h(X)$ at zero in Haagerup $L^2$ is $\delta X=i\lim_n(S_nX-XS_n)$ by the two finite moments. The exact resolvent difference gives the weak derivative
$$
 \delta p_\epsilon=\epsilon r_\epsilon\,\delta X\,r_\epsilon
 \tag{10}
$$
when paired with any bounded finite-trace-support operator. Here is an elementary bound for the weak differentiation. A homogeneous Haagerup $L^2$ element $Z$ satisfies $\tau(1_{|Z|>a})=\|Z\|_{2,H}^2/a^2$ by scaling, with constant fixed by applying (3) in the window of $|Z|^2$. Consequently
$$
 |\tau(A Z)|\le a\|A\|_{1,\tau}
      +2\|A\|_\infty \|Z\|_{2,H}^2/a
$$
for bounded trace-class $A$. With test $C$ the resolvent difference quotient pairs the $X$ difference quotient against $A_h=r_\epsilon C\,\alpha_h(r_\epsilon)$ times $\epsilon$. These $A_h$ are uniformly bounded and converge in ordinary trace norm by strong-star convergence of the resolvents. Apply the estimate first with $A_h-A_0$ and the bounded Haagerup-norm difference quotients, taking $h\to0$ and then $a\to\infty$. Apply it next with $A_0$ and the error from $\delta X$, taking $h\to0$ then $a\to0$. This proves (10).

The function $s\mapsto\tau(C_s p_\epsilon)$ is differentiable in the ordinary sense since $S C_s^{1/2}\in L^2(\tau)$. Its derivative up to sign is (10) paired with $C_s$. By (8) this gives
$$
 \left|\frac{d}{ds}\tau(C_s p_\epsilon)\right|
 \le 2\epsilon \|K_\epsilon\|_{2,\tau}
                 \|X^{1/2}r_\epsilon C_s^{1/2}\|_{2,\tau}
 \le \sqrt{q_\varphi(S,S)+C(s)/2}\,
                \sqrt{\tau(C_s F_\epsilon)} .
 \tag{11}
$$
Indeed the sandwiched product $C_s^{1/2}r_\epsilon(\lim S_nX)r_\epsilon C_s^{1/2}$ equals $K_\epsilon^* X^{1/2}r_\epsilon C_s^{1/2}$ by multiplication in measure, first for bounded $S_n$. Its two factors are in ordinary $L^2(\tau)$. The other term is the adjoint. This is the only commutator product needed.

Since $0\le F_\epsilon\le1/4$ and $F_\epsilon\to0$ strongly, the derivative tends to zero with a locally integrable majorant. Integrate over a finite angle interval and let $\epsilon\downarrow0$. The result is $\psi(p)=\tau(C_sp)=\tau(C_0p)=1$. Hence $\alpha_s(p)\le p$ and the inverse angle gives equality. This proves the statement for the actual self-adjoint extension, including a nonfaithful state.


## The bounded fixed-point passage

We include the conversion from a fixed symmetric vector to actual unitary groups. Suppose now the state $\varphi$ is faithful on $M$, the hypotheses above hold, and a normal state-preserving UCP map $\Theta$ fixes $\iota_\varphi(S)=h_\varphi^{1/4}S h_\varphi^{1/4}$ in its symmetric implementation. This implementation is a contraction by the interpolation argument following (3) of [comparison](comparison.md). Then
$$
 \Theta(e^{iuS})=e^{iuS}\quad(u\in\mathbb R).
 \tag{12}
$$
Indeed its bounded fixed elements form a von Neumann algebra $B_0$ by Schwarz, faithfulness and the multiplicative-domain criterion. Cesàro averaging gives a normal state-preserving conditional expectation $E_0$ onto it. One may take a point-ultraweak cluster map, normal since any positive monotone-continuity defect has zero faithful state value. On the symmetric Hilbert space the mean-ergodic limit is the projection, so this expectation still fixes $\iota_\varphi(S)$. The expectation commutes with the modular group by [Takesaki's theorem][takesaki]. The orthogonal projection $e_0$ onto $\overline{B_0\xi_\varphi}$ is both its GNS and its symmetric implementation.

In $M_1=\{M,e_0\}''$ the corner $e_0M_1e_0=B_0 e_0$ since $e_0xe_0=E_0(x)e_0$. Its compressed vector state $\vartheta$ has support $e_0$ by faithfulness and restricts to $\varphi$. For bounded $x$ the canonical pairing on that corner gives $q_\vartheta(x,x)=\|e_0\iota_\varphi(x)\|^2$ by modular compatibility. Apply spectral truncation to $S$. The assumed fixed-vector property now gives $\mathcal E_\vartheta(S)=\mathcal E_\varphi(S)$. The restriction of the mixture with its actual $S$-orbit is exactly the corresponding mixture for $\varphi$. By the channel inequality of [comparison](comparison.md), the left side of (1) for $\vartheta$ is no larger than for $\varphi$. Thus the support theorem applied to $\vartheta$ gives $[e_0,e^{iuS}]=0$. For $x\in M$ commutation with $e_0$ implies $x\xi_\varphi=E_0(x)\xi_\varphi$, hence $x\in B_0$. This proves (12). It avoids an inference from a symmetric restriction of $S$ to a particular self-adjoint extension.

## Application to the joining

For the two marginals of any tangent joining in (11) of [comparison](comparison.md), [the mixing lemma](mixing.md) gives (1) for every smooth current in a fixed real direction. Such packets generate the current algebras. The first theorem gives reduction of both supports $p_i$ by the actual local current unitaries. Use the faithful direct sum of the two corners with the mean state, and on it put the two oppositely oriented maps from (3) of [comparison](comparison.md) in the off-diagonal entries of $\Theta$. It is a normal unital state-preserving CP map by the two marginals. The common current $S$ now means the direct sum of the two restrictions. Equality in (4) there means exactly that the real part of the inner product of $\iota(S)$ and its image equals its squared norm. Contractivity gives the fixed-vector hypothesis. The slope bound on the direct sum is the mean of the two slope bounds. Hence (12) proves
$$
 \mathcal J(p_2 b)=p_1 b\qquad(b\in B)
 \tag{13}
$$
by the multiplicative domain and local normality. The supports and the map are translation and color covariant by uniqueness in the marginal pairing. This is the bounded current statement required in [the charged bound](charged-bound.md).

[old]: https://github.com/TheorySwampland/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/current-jensen-support.md
[fixed]: https://github.com/TheorySwampland/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/current-fixed-algebra.md
[hjx]: https://arxiv.org/pdf/0806.3635
[takesaki]: https://doi.org/10.1016/0022-1236(72)90004-3
