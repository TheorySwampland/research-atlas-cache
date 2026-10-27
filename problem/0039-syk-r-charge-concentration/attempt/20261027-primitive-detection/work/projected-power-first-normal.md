# Exact first normal map at a two-cluster projected power

Date: 2026-10-28 (Asia/Shanghai). Status: a direct general calculation for the actual primitive projector, valid for every $p\ge2$ and every split below. No finite parameter enumeration or numerical rank is used.

This continues the [exact two-cluster kernel](projected-power-two-cluster.md). It determines the complete first normal map, not only its determinant. Together with the separately proved stable weighted-lowering theorem, it gives a strict generic rank improvement for every $p$ by a suitable cluster parity.

## Setup

Let

$$
T=\mathbb C[z_1,\ldots,z_{3p-1}]/(z_i^2),\qquad
P_r(T)=\ker(f:T_r\to T_{r-1}),\qquad f=\sum_i f_i.
$$

Here $f_i$ deletes $z_i$ from a squarefree monomial containing it; it is a linear lowering operator, not a derivation of the quotient algebra. The monomials are orthonormal, so multiplication by $L=\sum_i z_i$ is adjoint to $f$, and $\pi_p$ denotes orthogonal projection to $P_p(T)$.

Fix a partition $A\sqcup B$ with

$$
a=|A|\ge p,\qquad b=|B|\ge p,\qquad a+b=3p-1.
$$

At the weights $a^*=1_A+0_B$, set

$$
h_0=\pi_p(L_A^p),\qquad
M_0:P_p(T)\to T_{2p},\quad k\mapsto h_0k.
$$

The exact two-cluster theorem gives

$$
\ker M_0=\bigoplus_{i+j=p}P_i(T_A)\otimes P_j(T_B).
\tag{1}
$$

The admissible terms have $0\le i\le\lfloor a/2\rfloor$ and $0\le j\le\lfloor b/2\rfloor$. In fact $i,j\ge1$, because $a,b\le2p-1$.

For a weight direction $w$, let

$$
h'_w=p\,\pi_p\!\left(L_A^{p-1}\sum_\ell w_\ell z_\ell\right),
\qquad
\mathcal N_w(k)=[h'_wk]\in\operatorname{coker}M_0.
\tag{2}
$$

Define $f_{w_A}=\sum_{\ell\in A}w_\ell f_\ell$ and similarly on $B$. Adding a constant to weights within a block does not change these operators on that block's primitive subspace.

## The complete normal map

Write $x_{\underline t}=x(x-1)\cdots(x-t+1)$, with $x_{\underline0}=1$. The only possibly nonzero normal blocks are as follows.

**A saturated block.** If $a$ is even, put

$$
i=\frac a2,\qquad j=p-\frac a2.
$$

The indicated source summand in (1) maps to the actual cokernel summand

$$
P_{a/2}(T_A)\otimes L_B^{p+1}P_{j-1}(T_B)
\subset T_{2p}/\operatorname{im}M_0
$$

by the exact formula

$$
\boxed{
\mathcal N_w(\alpha\beta)
 =
\gamma_B\,\alpha L_B^{p+1}f_{w_B}\beta,\qquad
\gamma_B=
(-1)^p\frac{a_{\underline{p-1}}}
{(p+1)(2p-1)_{\underline{p-1}}}.
}
\tag{3}
$$

**A saturated block on the other side.** If $b$ is even, put

$$
j=\frac b2,\qquad i=p-\frac b2.
$$

This source summand maps to the actual cokernel summand

$$
L_A^{p+1}P_{i-1}(T_A)\otimes P_{b/2}(T_B)
$$

by

$$
\boxed{
\mathcal N_w(\alpha\beta)
 =
\gamma_A\,L_A^{p+1}f_{w_A}\alpha\,\beta,\qquad
\gamma_A=
-\frac{b_{\underline{p-1}}}
{(p+1)(2p-1)_{\underline{p-1}}}.
}
\tag{4}
$$

Both scalars are nonzero. All other source summands in (1) have zero normal image. If both displayed blocks occur, their sources and target primitive types are distinct, so their ranks add.

In particular, if both cluster sizes are odd then the complete first normal map is identically zero for every direction. This is stronger than its determinant being zero.

## Primitive product calculation

Let $W=\sum_{\ell\in B}w_\ell z_\ell$, with centered weights $\sum_{\ell\in B}w_\ell=0$, and take $\beta\in P_j(T_B)$. Commutation of the Boolean lowering operators gives

$$
f_B^2(W\beta)=-2f_{w_B}\beta,\qquad f_B^3(W\beta)=0.
\tag{5}
$$

One way to check (5) is to use

$$
[f_B,W]=-2\sum_{\ell\in B}w_\ell z_\ell f_\ell,
\qquad
\left[f_B,\sum_{\ell\in B}w_\ell z_\ell f_\ell\right]=f_{w_B},
$$

and $f_B\beta=0$. Thus $W\beta$ has primitive components only in degrees $j+1,j,j-1$. Its lowest component is exactly

$$
(W\beta)_{\text{primitive degree }j-1}
 =
-\frac{L_B^2f_{w_B}\beta}
{(b-2j+1)(b-2j+2)}.
\tag{6}
$$

Indeed, for a primitive vector $\zeta$ of degree $j-1$,

$$
f_B^2(L_B^2\zeta)
=2(b-2j+1)(b-2j+2)\zeta.
$$

The same formulas hold with $A$ and $B$ interchanged.

## The derivative primitive lift and its normalization

For primitive vectors in two Boolean strings of lengths $A_0,B_0$, the total primitive lift at relative degree $t$ is

$$
H_t=\sum_{r=0}^t d_r L_A^rL_B^{t-r}(\alpha\beta),
\qquad
d_r=(-1)^r\binom tr
\frac{(B_0-t+1)_r}{(A_0)_{\underline r}},
\qquad d_0=1.
\tag{7}
$$

Here $(x)_r$ is the rising factorial. Assume $0\le t\le\min(A_0,B_0)$ and normalize $\|\alpha\beta\|=1$. Orthogonality of separate block degrees gives

$$
\|H_t\|^2
=t!(B_0)_{\underline t}
\frac{(A_0+B_0-t+1)_{\underline t}}
{(A_0)_{\underline t}}.
\tag{8}
$$

For completeness, after inserting (7), the required scalar sum is

$$
\sum_{r=0}^t\binom tr
\frac{(B_0-t+1)_r}{(A_0)_{\underline r}}
=
\frac{(A_0+B_0-t+1)_{\underline t}}
{(A_0)_{\underline t}}.
$$

After multiplying by $(A_0)_{\underline t}/t!$, this becomes

$$
\sum_{r=0}^t
\binom{B_0-t+r}{r}\binom{A_0-r}{t-r}
=\binom{A_0+B_0-t+1}{t}.
$$

It follows by taking the coefficient of $z^t$ in

$$
(1+z)^{A_0}
\sum_{r\ge0}\binom{B_0-t+r}{r}
\left(\frac z{1+z}\right)^r
=(1+z)^{A_0+B_0-t+1}.
$$

For centered $W_B\in P_1(T_B)$, the derivative component has primitive type $(0,1)$. If $b=p$, there is no degree-$p$ primitive lift of this type and this component is zero. If $b\ge p+1$, take

$$
A_0=a,\qquad B_0=b-2,\qquad t=p-1.
$$

The primitive line inside the string representation is unique. Equations (7)-(8), or the inner product of the last term with the input, give

$$
p\,\pi_p(L_A^{p-1}W_B)=\eta_B H_{p-1}(W_B),
\qquad
\eta_B=(-1)^{p-1}p\,
\frac{a_{\underline{p-1}}}
{(2p-1)_{\underline{p-1}}}.
\tag{9}
$$

For a centered $W_A\in P_1(T_A)$, the derivative component has type $(1,0)$. It vanishes if $a=p$. If $a\ge p+1$, the analogous parameters are

$$
A_0=a-2,\qquad B_0=b,\qquad t=p-1.
$$

Its coefficient of $L_A^{p-1}W_A$, after projection and the derivative factor $p$, is

$$
\eta_A d_{p-1}
 =
p\,\frac{b_{\underline{p-1}}}
{(2p-1)_{\underline{p-1}}}.
\tag{10}
$$

The two block means contribute no normal map. Indeed, $\pi_p$ kills $LT_{p-1}$, so

$$
\pi_p((xL_A+yL_B)^p)=(x-y)^p h_0.
$$

Their derivative is $p(\bar w_A-\bar w_B)h_0$, which annihilates $\ker M_0$.

## Which derivative terms survive in the cokernel

Fix a kernel type $(i,j)$ with $i+j=p$. Set

$$
r_A=a-2i,\qquad r_B=b-2j,\qquad r_A+r_B=p-1.
$$

The centered $B$ derivative is a polynomial in $L_A,L_B$ times $W_B$. It preserves the primitive degree $i$ on $A$, while (5) allows primitive degrees $j-1,j,j+1$ on $B$.

The target $T_{2p}$ has no component whose separate primitive degree sum is at least $p$: its total remaining raising length would be at most $p-1$, while degree $2p$ would require at least $p$ raises. Therefore only the component $(i,j-1)$ can survive.

For that target component the required raising degree and the total available raising length are both $p+1$. Hence its string position is unique:

$$
L_A^{r_A}P_i(T_A)\otimes
L_B^{r_B+2}P_{j-1}(T_B).
\tag{11}
$$

If $r_A\ge1$, there is also a degree-$p$ source primitive lift of the same separate type $(i,j-1)$, with relative degree one. The exact two-cluster multiplication theorem says that $M_0$ maps that lift injectively to the unique position (11). Thus the entire position lies in $\operatorname{im}M_0$, and the normal image is zero.

If $r_A=0$, no such degree-one source lift exists, so (11) is an actual cokernel summand. This is exactly the saturated condition $a=2i$. Then $r_B=p-1$, all terms with a positive $L_A$ power vanish, and (6), (9) give

$$
h'_{w_B}(\alpha\beta)
=-\frac{\eta_B}{p(p+1)}
\alpha L_B^{p+1}f_{w_B}\beta.
$$

This is (3). Saturation implies $b\ge p+1$, so (9) is applicable and its scalar is nonzero.

Interchanging the two blocks proves that the centered $A$ derivative survives only if $r_B=0$. Combining (6) on $A$ with the last-term coefficient (10) gives (4).

The two boundary source types cannot coincide, since that would force $r_A=r_B=0$ and hence $p-1=0$. The two boundary target types also cannot coincide: one is saturated on $A$ and the other on $B$, whereas their total available raising length is $p+1>0$. This proves the complete normal-map classification.

## Generic rank and strict improvement

Write

$$
\mu_n(r)=\binom nr-\binom n{r-1},
$$

with the binomial coefficient zero at negative lower index. The [weighted-lowering theorem](weighted-lowering.md) proves that

$$
f_w:P_j(T_n)\to P_{j-1}(T_n)
$$

is generically surjective when $n\ge4j-2$. It has an explicit two-block witness with both block sizes at least $2j-1$.

For a saturated $A$ block, $j=p-a/2$ and

$$
b=p-1+2j,\qquad
b-(4j-2)=p+1-2j\ge1.
$$

Thus weighted lowering is generically surjective on the varying $B$ factor. The analogous statement holds for a saturated $B$ block. The two weight components vary independently, so simultaneous surjectivity occurs on a nonempty open when both blocks exist.

Consequently the exact generic first-normal rank is

$$
\boxed{
R_{p;a,b}
=
\mathbf1_{2\mid a}\,
\mu_a(a/2)\,\mu_b(p-a/2-1)
\;+\;
\mathbf1_{2\mid b}\,
\mu_b(b/2)\,\mu_a(p-b/2-1).
}
\tag{12}
$$

If $K_{p;a,b}$ is the exact kernel dimension from (1), then a nonempty distinct-weight open satisfies

$$
\boxed{\operatorname{rank}M(a)\ge d-K_{p;a,b}+R_{p;a,b},
\qquad d=\binom{3p-1}{p-1}.}
\tag{13}
$$

To see the rank gain, take fixed source and target complements for $M_0$. The corresponding large invertible block can be eliminated, leaving Schur complement $\varepsilon\mathcal N_w+O(\varepsilon^2)$. A nonzero rank-$R$ minor of $\mathcal N_w$ produces a nonzero rank-$(d-K+R)$ minor of the full family, with leading term of order $\varepsilon^R$. Polynomial openness then transfers the bound to a nonempty distinct-weight locus.

For even $p$, the split $p+(2p-1)$ has one even cluster and therefore $R>0$. For odd $p\ge3$, the split $(p+1)+(2p-2)$ has two even clusters and also $R>0$. Thus every $p\ge2$ admits a two-cluster specialization whose actual first normal map gives a strict improvement over its exact specialized rank.

For the earlier split $p+(2p-1)$ with odd $p$, both clusters are odd and $\mathcal N_w=0$ for every direction. The all-direction singularity previously proved from Vandermonde order is consistent with this sharper result.

The new rank theorem does not prove full determinant nonvanishing. Any remaining kernel after the first normal block requires a further argument; no higher-order recovery is inferred merely from the nonzero first-order rank.

In fact, the first normal map is singular at **every** admissible two-cluster split, independently of the Vandermonde determinant identity. If both clusters are odd it is zero. Otherwise, take any saturated boundary block and denote its varying primitive degree by $j$. The varying cluster size is $n=p-1+2j\ge4j-1$. Its dimensions satisfy

$$
\frac{\mu_n(j)}{\mu_n(j-1)}
=\frac{(n-2j+1)(n-j+2)}{j(n-2j+3)}>1.
$$

With $x=n-2j+1\ge2j$, the cross-multiplied difference is $x^2+x-2j>0$. Thus the boundary block already has a positive-dimensional kernel for every direction. Therefore

$$
\boxed{R_{p;a,b}<K_{p;a,b}}
$$

for every admissible split. The positive rank gain (13) and unavoidable first-order residual kernel hold simultaneously.

## Optional first-order correction at the original split

There is also a useful exact lift of the zero normal image at $a=p,b=2p-1$. Let $1\le i<p/2$, $j=p-i$, and take a centered $B$ direction. Normalize the degree-one primitive lift of type $(i,j-1)$ as

$$
K_1(\alpha\zeta)=
\left(L_B-\frac{2i+1}{p-2i}L_A\right)\alpha\zeta.
$$

Direct substitution of the coefficients (7) and of the original two-cluster multiplier gives

$$
\boxed{
h'_{w_B}(\alpha\beta)
=M_0\!\left[
\frac{p-1}{2i+1}K_1(\alpha f_{w_B}\beta)
\right].
}
\tag{14}
$$

Here is the scalar verification. Put $r=p-2i$. The original multiplier has coefficients

$$
h_0=\eta_0\sum_{u=0}^p c_uL_A^uL_B^{p-u},\qquad
c_u=(-1)^u\binom{p+u-1}{u}.
$$

The coefficient of the unique surviving target position in $M_0K_1$ is

$$
\eta_0\left(c_r-\frac{2i+1}{r}c_{r-1}\right)
=\eta_0 c_r\frac{2p}{2p-2i-1}.
$$

For the $B$ derivative, $\eta_B=-2p^2\eta_0$, and the lift coefficients obey

$$
\frac{d_r}{c_r}
=\frac{2i(p-1)}{p(2p-2i-1)}.
$$

Equation (6) therefore gives the derivative coefficient

$$
-\frac{\eta_Bd_r}{2i(2i+1)}.
$$

Its ratio to the preceding coefficient is exactly $(p-1)/(2i+1)$, proving (14).

Thus the first correction $k_1=-(p-1)K_1(\alpha f_{w_B}\beta)/(2i+1)$ explicitly cancels the linear term along this direction. In odd $p$, every kernel summand satisfies this nonsaturated condition. Formula (14) gives an actual starting point for a second-order Schur-complement calculation, but no second-order rank claim is made here.

## Comparison with the previous bound

The [parity-transfer identity](projected-power-parity-transfer.md) proves that the corrected minimum $\min_{a,b}(K_{p;a,b}-R_{p;a,b})$ is strictly less than $\min_{a,b}K_{p;a,b}$ for every $p\ge2$. Thus the new theorem strictly improves the best of all the unperturbed two-cluster rank bounds, not only the bound at one chosen even split.

## Fourth-batch follow-up

The [second-normal calculation](projected-power-second-normal.md) now uses (14) to compute $[M_2-M_1R]$ on every original kernel block for odd $p$, in directions supported on the larger cluster. Each block is a nonzero cokernel-position vector times weighted lowering squared. A simultaneous symbolic witness gives a further rank bound and displays its remaining two-string degrees zero and one. This advances the higher-order calculation while leaving full determinant nonvanishing open.
