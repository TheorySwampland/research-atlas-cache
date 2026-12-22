# Twisted trace and the centered sextic correction

Date: 2026-10-28 (Asia/Shanghai). Status: new structural deduction for the actual full weighted minimum-selector ring. The proof is complete relative to the source inputs listed below and the preceding [cubic obstruction detector](cubic-obstruction-kernel.md). No finite-base hypothesis is added. The source inputs retain their recorded pending-review status.

## Result

Retain the actual nonfibred minimum-selector source with $V=H^3\ge730$, its full normal section ring $R=P/I$, and

\[
r=\dim R_1,\qquad J=3r-V,\qquad
C_3=R_3/(R_1R_2),\quad \mu_3=\dim C_3,\qquad
W=R_4/(R_1R_3+R_2R_2),\quad w=\dim W.
\tag{1}
\]

Write $E_d=(I/P_+I)_d$ for the minimal equation space and $S_j=\operatorname{Tor}_2^P(R,\mathbf C)_j$ for the minimal first-syzygy space. The polynomial generators have weights one, two, three and four. Choose primitive cubic coordinates $z_1,\ldots,z_{\mu_3}$.

There is a natural surjective constant-coefficient map

\[
\boxed{\rho_6:E_6\twoheadrightarrow\operatorname{Sym}^2 C_3,}
\tag{2}
\]

obtained by keeping only the pure $z_i z_j$ terms of a sextic equation. This map is unchanged by eliminating the actual regular parameters of weights $(1,1,2,2)$.

Put

\[
\tau=V-3r+9=9-J.
\tag{3}
\]

**Theorem.** Suppose $\tau\ne0$. Let $\xi\in K:=\ker[c_3:T_R^1(-3)\to E_3^*]$ have zero primary obstruction. In the fixed first-order presentation its second correction $v$ is uniquely forced, as proved in the preceding note. A uniquely determined translation of the cubic generator lifts, relative to a chosen actual regular parameter sequence, gives a centered first-order gauge. In this gauge its sextic constant component satisfies

\[
\boxed{
v_6=-\tau^{-1}\rho_6^*(\beta_\xi),
\qquad
\beta_\xi\in(\operatorname{Sym}^2 C_3)^*.
}
\tag{4}
\]

The tensor $\beta_\xi$ is the second twisted trace moment of the centered cubic generators in the actual two-jet Artin quotient. In particular,

\[
\boxed{v_6|_{\ker\rho_6}=0.}
\tag{5}
\]

The possible centered sextic corrections therefore lie in a fixed space of dimension

\[
\nu=\frac{\mu_3(\mu_3+1)}2,
\tag{6}
\]

rather than the entire $E_6^*$. Surjectivity in (2) makes $v_6=0$ equivalent to $\beta_\xi=0$ in this centered gauge.

This theorem applies automatically to the genuine quartic/Francia branch $w>0$: the source's quartic budget gives

\[
2w\le10-J
\quad\Longrightarrow\quad
\boxed{\tau\ge2w-1>0.}
\tag{7}
\]

No separate Chern ceiling is imposed. When $w=0$, the explicit exceptional numerical case not covered by this argument is $J=9$.

**Vanishing subcase.** If $\mu_3=0$ and $\tau\ne0$, every primary-zero class in $K$ has

\[
\boxed{v_6=0,\qquad \tau_9=0.}
\tag{8}
\]

Here $\tau_9$ denotes the scalar part of the tertiary obstruction on weight-nine syzygies. The weight-ten linear tuple from the preceding note can still survive. No assertion that this source subcase is nonempty, or that $K\ne0$, is needed for (8).

## Source input and the unchanged parameter quotient

The proof uses these statements at source commit `8fd695b4692cba500887221f9a827c61d0c0cb93`.

1. [The weighted Francia strand](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-francia-top-resolution-strand.md) gives quartic generation, equation weights at most eight, the actual regular parameters of weights $(1,1,2,2)$, and $T_R^2(-m)=0$ for $m\ge12$.
2. [The universal tangent cutoff](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-quartic-negative-tangent-cutoff.md) gives $T_R^1(-m)=0$ for $m\ge4$ and the budget in (7).
3. [The full weighted quotient calculation](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/quintic-weight-linear-integration-kernel.md), equation (17), gives
   \[
   R/(R_1,R_2)\simeq\mathbf C\oplus C_3\oplus W,
   \qquad(C_3\oplus W)^2=0.
   \tag{9}
   \]
4. The actual mixed Artin Hilbert vector, recorded in [the all-Chern ring interface](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/low-chern-quartic-ring-interface.md), is
   \[
   (1,r-2,V-1,2V-2r+4,V-1,r-2,1).
   \tag{10}
   \]

Let $B=\mathbf C[t]/(t^3)$, $\deg t=3$. A primary-zero $\xi$ has an actual graded flat two-jet

\[
\mathcal R_B=P[t]/(t^3,F_i+t u_i+t^2v_i)_i,
\qquad u_i=0\quad(d_i\le3).
\tag{11}
\]

The ambient variables have weights at most four, so there are no ambient derivations of degree $-6$. The preceding full tangent cutoff makes the second correction unique modulo the fixed equation presentation. None of the following argument assumes a third-order lift or an integrated family.

Choose the actual regular parameters $s_1,s_2,\theta_1,\theta_2$ of weights $1,1,2,2$. Their lifts in (11) are the same polynomials: a correction involving $t$ would require a negative coefficient weight. These lifted parameters remain a relative regular sequence, and

\[
\mathcal Q_B=
\mathcal R_B/(s_1,s_2,\theta_1,\theta_2)
\tag{12}
\]

is finite free over $B$ with special fibre $Q=R/(s_1,s_2,\theta_1,\theta_2)$.

Here is a direct flatness justification. Filter (11) by the powers of the nilpotent parameter $t$. Its associated graded is a direct sum of copies of $R$, shifted by multiples of three. Multiplication by each lifted parameter is injective on the associated graded until it is quotiented out, because the corresponding sequence on $R$ is regular. The filtered kernels consequently vanish, and the filtered quotient has associated graded equal to the corresponding copies of the central quotient. Inducting over the four parameters shows that their quotient is $B$-flat. Lifts of a finite homogeneous basis of $Q$ generate it over $B$; finite flatness over the local Artin ring $B$ gives freeness. This also proves that (10), including its character multiplicities, applies to the actual two-jet quotient.

## The twisted trace annihilator

Fix a primitive cube root $\zeta$. The grading defines a $B$-linear automorphism $g$ of $\mathcal Q_B$ by multiplication by $\zeta^d$ on degree $d$. It fixes $t$, because $\deg t=3$. Define

\[
\Lambda(a)=\operatorname{Tr}_B(g\circ m_a),
\qquad a\in\mathcal Q_B,
\tag{13}
\]

where $m_a$ is multiplication by $a$ on the finite free $B$-module.

**Lemma.** The $B$-linear functional $\Lambda$ annihilates the ideal generated by all nontrivial $g$-eigenvectors.

**Proof.** If $g(b)=\chi b$ with $\chi\ne1$, then $g m_b=\chi m_b g$. For any $a$, cyclic invariance of trace and commutativity of multiplication give

\[
\begin{aligned}
\operatorname{Tr}(g m_bm_a)
&=\operatorname{Tr}(m_a g m_b)\\
&=\chi\operatorname{Tr}(m_a m_b g)
=\chi\operatorname{Tr}(g m_bm_a).
\end{aligned}
\tag{14}
\]

Thus $\Lambda(ba)=0$. Linear combinations prove the lemma. ∎

In particular, every monomial containing a polynomial variable of weight one, two or four has zero twisted trace. This includes products whose *total* character is trivial. It is stronger than merely taking the invariant part of a vector space.

Since the character summands of $\mathcal Q_B$ are finite free and reduce to those of $Q$, the Hilbert vector (10) gives

\[
\begin{aligned}
\Lambda(1)
&=(2V-2r+6)+(V+r-3)(\zeta+\zeta^2)\\
&=V-3r+9=\tau.
\end{aligned}
\tag{15}
\]

This equality holds over $B$, not only after reduction modulo $t$.

## Centering the cubic generator

For a homogeneous cubic generator lift $z_i$, homogeneity of the trace implies

\[
\Lambda(z_i)=t a_i,\qquad a_i\in\mathbf C.
\tag{16}
\]

Indeed, in a homogeneous $B$-basis the diagonal entries of an endomorphism of degree three have degree three in $B$, and so are scalar multiples of $t$. Only the first-order deformation contributes to this coefficient. In a fixed linear family of first-order representatives, $a_i$ is linear in the tangent coordinates.

Assuming $\tau\ne0$, set

\[
\boxed{\widehat z_i=z_i-t a_i/\tau.}
\tag{17}
\]

Then $\Lambda(\widehat z_i)=0$. This is the unique translation by a scalar multiple of $t$ which centers that lift. Re-express the defining equations and their uniquely forced second correction in these coordinates.

For completeness, replacing the primitive quartic coordinates by weight-compatible shifts $w_a\mapsto w_a+t\ell_a$, $\ell_a\in R_1$, does not change the sextic constant correction: a sextic polynomial has no monomial containing two quartic coordinates, or a quartic and a cubic coordinate, while its first-order value has degree three. Thus the centering uses exactly the gauge freedom which can affect that constant correction. The construction is relative to the chosen actual parameter sequence; no independence of the trace moments from changing that sequence is required.

Define the centered second moment by

\[
\Lambda(\widehat z_i\widehat z_j)
=t^2\beta_\xi(\widehat z_i\widehat z_j).
\tag{18}
\]

It is a symmetric bilinear form on the primitive cubic space. Neither its sign nor its vanishing is imposed by trace cyclicity.

## The pure sextic map and the full-ring correction

Kill the variables of weights one and two in $P$. The resulting polynomial algebra is $\mathbf C[z_i,w_a]$. Its quotient by the image of $I$ is the square-zero algebra (9). In degree six, its entire relation space is therefore $\operatorname{Sym}^2 C_3$. There are no relations of smaller degree in this quotient: the surviving generators in degrees three and four are minimal and independent, and their first products have degree six.

It follows that taking the pure $z_i z_j$ part of an actual sextic relation descends through $I/P_+I$ and gives the surjection (2). Multiples of lower equations cannot acquire a pure $z_i z_j$ term. The actual parameters of weights one and two contain no cubic coordinate, so killing them has no effect on this same constant matrix. This explains why the following calculation is a statement about $v_6$ on the original $E_6$, not only about an Artin presentation.

For an actual sextic equation $F$, its two-jet equation in the centered coordinates reads

\[
F+t u(F)+t^2v_6(F)=0.
\tag{19}
\]

The polynomial $u(F)$ has degree three. Its pure part is a linear combination of the centered cubic generators, and every other term contains a nontrivial-character variable. Thus $\Lambda(u(F))=0$. The pure part of $F$ is $\rho_6(F)$, while all its other monomials likewise have zero trace. Applying (13) to (19) gives

\[
0=t^2\bigl(\beta_\xi(\rho_6(F))+\tau v_6(F)\bigr).
\tag{20}
\]

The parenthesized coefficient is a complex scalar and $t^2\ne0$ in $B$. Therefore it is zero. This proves (4)–(5) for the actual full-ring sextic constant cochain. Surjectivity of $\rho_6$ gives the equivalence $v_6=0\Longleftrightarrow\beta_\xi=0$.

If $\mu_3=0$, no cubic coordinates or moments remain, so (20) forces every actual $v_6(F)$ to vanish. This proves the first assertion of (8) without any generic-fibre or fixed-point argument.

## The scalar tertiary obstruction

In the notation of the preceding [complete cubic obstruction formula](cubic-obstruction-kernel.md#the-third-order-formula), the first-error map on weight-nine syzygies is

\[
B_{9,\xi}:S_9\longrightarrow E_6,
\qquad
B_{9,\xi}(\sigma)=\left[\sum_i a_i u_i\right].
\tag{21}
\]

For the centered first-order representative, its scalar tertiary value becomes

\[
\boxed{
\tau_9(\xi)=\tau^{-1}\beta_\xi\circ\rho_6\circ B_{9,\xi}.
}
\tag{22}
\]

Thus a fixed linear map $\rho_6$ compresses the relevant sextic part. The remaining map $B_{9,\xi}$ still depends on $\xi$. Equation (22) by itself does **not** justify replacing all scalar cubic equations by $\nu$ cubic equations: their coefficient map varies with the tangent.

A valid stronger sufficient condition is $\beta_\xi=0$. It imposes at most $\nu$ *quadratic* equations and forces $v_6=0$, hence $\tau_9=0$. For $\mu_3=0$ it imposes no condition, yielding the second assertion of (8). The weight-ten linear tuple

\[
\tau_{10}=-\sum_{d_i=6}b_iv_i
-\sum_{d_i=7}b_iv_i
-\sum_{d_i=4}c_i u_i
\tag{23}
\]

remains. On the $\beta=0$ sublocus its first sum is zero, but the other terms are not removed by the trace argument.

## A stronger sufficient slice and its dimension test

Fix the presentation, the actual parameter sequence and a linear space of conormal representatives for $K$. The first moments in (16) are linear, so centering by (17) still gives a linear first-order gauge. The preceding note constructs the forced second correction by a fixed linear inverse of the injective map $\Delta_6$; extending that inverse off its image makes $v$ quadratic on all of $K$. It agrees with the actual correction on the primary-zero locus.

Choose a linear right inverse of the surjective constant matrix $\rho_6$. Pulling $-\tau v_6$ back by this section gives $\nu$ quadratic polynomials on all of $K$. By (4), on the primary-zero locus they are exactly the coordinates of $\beta_\xi$. This gives legitimate global polynomial choices for the stronger condition $\beta=0$.

Let $p$ be the dimension of the span of the actual primary obstruction values, as in the preceding note, and put

\[
q=\dim T_R^2(-9),\qquad
q_0=\dim\ker\bigl[\sigma_9:T_R^2(-9)\to S_9^*\bigr].
\tag{24}
\]

The two-degree detector proved there injects this kernel into $\operatorname{Hom}(S_{10},R_1)$, so $q_0\le r\dim S_{10}$. On the locus where the $p$ primary quadratics and the $\nu$ second-moment quadratics vanish, (22) makes the whole tertiary obstruction lie in this fixed $q_0$-dimensional kernel.

The polynomial tertiary tuple can be projected linearly onto the image of that kernel in $\operatorname{Hom}(S_{10},R_1)$. This supplies $q_0$ cubic polynomials on all of $K$, which detect the actual remaining obstruction on the just specified locus. The homogeneous dimension theorem over $\mathbf C$ now gives

\[
\boxed{
\dim K>p+\nu+q_0
\quad\Longrightarrow\quad
\text{a nonzero integrated cubic tangent}.
}
\tag{25}
\]

This uses a **sufficient stronger slice**: $\beta=0$ can exclude integrated directions for which $\beta\ne0$ but the contraction in (22) vanishes. The new slice is not claimed to equal the full integration locus.

Combining (25) with the preceding sufficient inequality $\dim K>p+q$ gives

\[
\boxed{
\dim K>p+\min\{q,\nu+q_0\}
\quad\Longrightarrow\quad
\text{a nonzero integrated cubic tangent}.
}
\tag{26}
\]

The new count is strictly smaller precisely when $\nu<\operatorname{rank}\sigma_9$. In the $\mu_3=0$, $\tau\ne0$ subcase it becomes $\dim K>p+q_0$. Under the source's intrinsic extension hypotheses, a nonzero integrated class again gives $27V\le V_4$.

No positive lower bound for $\dim K$, and no absolute upper bound for $p$, $q_0$ or $\mu_3$, is proved here. The reduction is structural: the centered sextic correction has only a symmetric primitive-cubic tensor's worth of data, and its absence removes the entire scalar tertiary obstruction.

## The route that does not suffice

For an already integrated finite flat Artin family, a nonzero $\mu_3$-character trace can force a fixed point on a general fibre. At such a point, translating the cubic coordinates can remove the sextic constants. That argument cannot be applied to (11): $t$ is nilpotent, and there is no fibre $t=1$. Using it to establish third-order integration would assume the desired extension.

The proof here uses only cyclicity of trace on the actual $B$-free two-jet. It proves factorization (4), not general vanishing of the centered moment $\beta_\xi$. In particular, $\tau\ne0$ alone does not give $v_6=0$ when primitive cubics are present. This is the remaining limitation of this route.
