# Exact second normal map at the odd original split

Date: 2026-10-28 (Asia/Shanghai). Status: a general second-order calculation for the actual projected-power family. It includes the image-elimination term. No finite parameter enumeration or numerical rank is used.

## Setup and result

Let $p=2s+1\ge3$, and partition the $3p-1$ Boolean variables into $A,B$ with

$$
|A|=p,\qquad |B|=2p-1.
$$

Use the weight configuration $1_A+0_B$ and a centered direction supported on $B$:

$$
W=\sum_{\ell\in B}w_\ell z_\ell,\qquad
\sum_{\ell\in B}w_\ell=0,\qquad
h(\varepsilon)=\pi_p((L_A+\varepsilon W)^p)
=h_0+\varepsilon h_1+\varepsilon^2h_2+O(\varepsilon^3).
$$

Write $M_\ell$ for multiplication by $h_\ell$ on $P_p(T)$. The known kernel is

$$
K=\ker M_0
=\bigoplus_{i=1}^{s}P_i(T_A)\otimes P_{p-i}(T_B).
\tag{1}
$$

The first normal map is identically zero at this odd-odd split. Choose the explicit first lift $R:K\to P_p(T)$ satisfying $M_0R=M_1|_K$. The canonical second normal map is

$$
\boxed{\mathcal Q_w(k)=[M_2k-M_1Rk]\in\operatorname{coker}M_0.}
\tag{2}
$$

It is independent of the chosen lift because $M_1K\subseteq\operatorname{im}M_0$.

**Theorem.** On every summand in (1), put $j=p-i$. There is a fixed nonzero target cokernel vector in the separate string-position multiplicity space, depending only on $p,i$, such that

$$
\boxed{
\mathcal Q_w|_{P_i(T_A)\otimes P_j(T_B)}
 =
\operatorname{id}_{P_i(T_A)}\otimes f_w^2
\quad\text{tensored with that nonzero vector}.
}
\tag{3}
$$

Here the target primitive type is $(i,j-2)$, and
$f_w^2:P_j(T_B)\to P_{j-2}(T_B)$. The normal images from different $i$ lie in distinct direct summands. Therefore, for every centered $w$,

$$
\boxed{
\operatorname{rank}\mathcal Q_w
=
\sum_{i=1}^{s}\mu_p(i)\,
\operatorname{rank}\!\left(f_w^2:P_{p-i}(T_B)\to P_{p-i-2}(T_B)\right),
}
\tag{4}
$$

where $\mu_n(r)=\binom nr-\binom n{r-1}$.

This is an exact reduction of the complete $B$-direction second normal map. The generic ranks of every weighted-lowering factor outside the stable range are not assumed.

## Primitive multiplier and the first lift

Set

$$
\eta_0=\frac{(-1)^p}{2\binom{2p-1}{p}},
\qquad
c_v=(-1)^v\binom{p+v-1}{v}.
$$

Then

$$
h_0=\eta_0\sum_{v=0}^p c_v L_A^vL_B^{p-v}.
$$

For a primitive vector $\xi_\ell\in P_\ell(T_B)$, define the total primitive lift

$$
H_\ell(\xi_\ell)
=
\sum_{v=0}^{p-\ell}d_v^{(\ell)}
L_A^vL_B^{p-\ell-v}\xi_\ell,
\qquad
d_v^{(\ell)}
=(-1)^v\binom{p-\ell}{v}
\frac{(p-\ell)_v}{p_{\underline v}}.
\tag{5}
$$

The rising and falling factorial conventions are as in the first-normal calculation. In particular, $d_v^{(0)}=c_v$. Put

$$
d_v=d_v^{(1)},\qquad e_v=d_v^{(2)},
\qquad
\eta_1=-2p^2\eta_0.
$$

The actual first multiplier is

$$
h_1=\eta_1H_1(W).
\tag{6}
$$

Fix a kernel summand with $i+j=p$, and set

$$
u=2i,\qquad r=p-2i=p-u.
$$

Since $p$ is odd, $r$ is a positive odd integer. For $\alpha\in P_i(T_A)$ and $\beta\in P_j(T_B)$, the exact first lift is

$$
\boxed{
R(\alpha\beta)
=
\frac{p-1}{u+1}
\left(L_B-\frac{u+1}{r}L_A\right)
\alpha f_w\beta.
}
\tag{7}
$$

The [first-normal calculation](projected-power-first-normal.md) proves $M_0R(\alpha\beta)=M_1(\alpha\beta)$, including its scalar normalization.

## The actual second multiplier

Decompose the Boolean quadratic $W^2$ as

$$
W^2=\chi_2+L_B\chi_1+L_B^2\chi_0,
\qquad \chi_\ell\in P_\ell(T_B).
\tag{8}
$$

The two-string primitive-projector norm formula gives

$$
\boxed{
h_2
=\eta_0\binom p2
\sum_{\ell=0}^2\binom{2p}{\ell}H_\ell(\chi_\ell).
}
\tag{9}
$$

This is the coefficient of $\varepsilon^2$, not the second derivative without its factorial.

To check the normalization, the input for its $\ell$ component is
$L_A^{p-2}L_B^{2-\ell}\chi_\ell$. In the two-string lift of relative degree $p-\ell$, its orthogonal projection coefficient is

$$
(-1)^{p-2}\frac{p_{\underline{p-\ell}}}
{(2p-\ell)_{\underline{p-\ell}}}
=
(-1)^p\frac{(p!)^2}{\ell!(2p-\ell)!}.
$$

Multiplication by $\binom p2$ and comparison with
$\eta_0=(-1)^p(p!)^2/(2p)!$ gives (9).

The $\ell=0$ term is proportional to $h_0$ and vanishes on $K$. The $\ell=1$ term has zero normal image by the first-normal theorem. Thus only the $\chi_2$ term remains in (2), with coefficient

$$
\eta_2=
\eta_0\,\frac{p^2(p-1)(2p-1)}2.
\tag{10}
$$

## Lowest primitive product component

The Boolean lowering operators commute. For multiplication by a squarefree quadratic $\chi$, the fourth iterated commutator with $f_B$ is

$$
\operatorname{ad}_{f_B}^4(M_\chi)=24f_\chi,
$$

where $f_\chi$ is obtained by replacing each $z_\ell$ by $f_\ell$. For a primitive $\beta$, this gives

$$
f_B^4(\chi_2\beta)=24f_{\chi_2}\beta=24f_w^2\beta.
$$

The last equality follows from (8): the other terms contain $f_B$, which annihilates $\beta$. The fifth iterated commutator vanishes, so no primitive degree below $j-2$ occurs.

The primitive degree $j-2$ component is therefore

$$
\boxed{
(\chi_2\beta)_{j-2}
=
\frac{L_B^4 f_w^2\beta}{u(u+1)(u+2)(u+3)}.
}
\tag{11}
$$

Indeed, a primitive vector of degree $j-2$ has remaining $B$ string length
$2p-1-2(j-2)=u+3$, and applying $f_B^4$ to its fourth raise multiplies it by
$4!(u+3)_{\underline4}$.

Similarly, the primitive degree $j-2$ component of $Wf_w\beta$ is

$$
\boxed{
(Wf_w\beta)_{j-2}
=-\frac{L_B^2 f_w^2\beta}{(u+2)(u+3)}.
}
\tag{12}
$$

All product components of primitive degree $j$ or higher have zero degree-$2p$ target. The degree-$j-1$ components lie in $\operatorname{im}M_0$, as in the first-normal calculation. Hence (11)-(12) capture the complete second normal image.

## The two target positions and the eliminated image

For target primitive type $(i,j-2)$, the separate remaining string lengths are $r$ on $A$ and $u+3$ on $B$. Degree $2p$ requires $p+2$ raises, one less than their combined remaining length $p+3$. Thus its two positions are

$$
v_-=
L_A^{r-1}\alpha\,L_B^{u+3}\zeta,
\qquad
v_+=
L_A^{r}\alpha\,L_B^{u+2}\zeta,
\qquad \zeta\in P_{j-2}(T_B).
\tag{13}
$$

If $r=1$, there is no degree-$p$ primitive source of this type: it would need relative degree two but the $A$ string has length one. Therefore both positions survive in the cokernel.

If $r\ge3$, the source has the unique relative-degree-two primitive lift

$$
K_2(\alpha\zeta)
=
\left[
L_B^2-\frac{2(u+2)}rL_AL_B
+\frac{(u+2)(u+3)}{r(r-1)}L_A^2
\right]\alpha\zeta.
\tag{14}
$$

The old multiplier fills one line in the two-dimensional multiplicity space. At $a=r-1,r$, its coefficients are

$$
V_a=
\eta_0
\left[
c_a-\frac{2(u+2)}r c_{a-1}
+\frac{(u+2)(u+3)}{r(r-1)}c_{a-2}
\right].
\tag{15}
$$

Here any coefficient with negative subscript is zero. Multiplication by $h_0$ preserves the separate primitive types, so no other source type contributes to these positions.

Equations (6)-(12), including the subtraction in (2), give the actual second-normal representative:

$$
\boxed{
Q_a=
\frac{\eta_2e_a}{u(u+1)(u+2)(u+3)}
+
\frac{\eta_1(p-1)}{(u+1)(u+2)(u+3)}
\left[d_a-\frac{u+1}{r}d_{a-1}\right],
\quad a=r-1,r.
}
\tag{16}
$$

The sign of the second term includes both the negative primitive-product coefficient in (12) and the subtraction of $M_1R$.

## Nonzero quotient vector in every summand

At the boundary $r=1$, the coefficient at the $A$-degree-zero position is

$$
\boxed{
Q_0=-\eta_0\,\frac{p(2p-3)}{2(p+1)(p+2)}\ne0.
}
\tag{17}
$$

This already proves nonzero second normal action on that entire primitive type.

For $r\ge3$, set

$$
T_a=\frac{\eta_0c_a}{(p+a-2)(p+a-1)},
\qquad
C=\frac{p(p-1)}{(u+1)(u+2)(u+3)}.
$$

The two vectors simplify to

$$
V_a=T_aG_a,\qquad Q_a=T_aCF_a.
$$

Writing $+$ for $a=r$ and $-$ for $a=r-1$, their scalar factors are

$$
G_+=2p(2p+1),\qquad
G_-=2p\left[(2p-1)-\frac{2(u+2)}r\right],
$$

$$
F_+
=\frac{(-6p^2+3p+2)u-(2p^2-p-2)}2,
$$

$$
F_-=
\frac{u+1}{2}
\left[-(2p-1)(3p-2)+\frac{4(p-1)(u+2)}r\right].
$$

Using $u=p-r$ gives the exact identity

$$
\boxed{
F_-G_+-F_+G_-
=-\frac{2p^2(2p-1)(p-1)(p+r+2)}r\ne0.
}
\tag{18}
$$

All factors $T_{r-1},T_r,C$ are nonzero. Thus the actual vector $(Q_-,Q_+)$ is not in the line filled by $M_0$. This proves the nonzero quotient vector for every interior summand.

The [dependency-free exact check](../check/second_normal.py), with [saved output](../check/second_normal.json), verifies the raw coefficient reductions to $F_\pm,G_\pm$ and equation (18) as a polynomial identity in the independent indeterminates $p,r$, after clearing the denominator:

$$
2r(F_-G_+-F_+G_-)
=-4p^2(2p-1)(p-1)(p+r+2).
$$

No parameter value was substituted. Equations (11)-(18) prove (3), and the distinct target primitive types prove (4).

## A simultaneous exact lowering witness

Split the $B$ variables further into $C,D$ with

$$
|C|=p-1,\qquad |D|=p.
$$

Choose $w=1_C$ and then center it on $B$; centering does not change $f_w^2$ on primitive inputs. In the separate primitive type $(a,b)$ on $C,D$, put

$$
t=p-i-a-b.
$$

The two-string identity gives

$$
f_C^2K_t
=t(t-1)(|D|-2b-t+1)(|D|-2b-t+2)K_{t-2}.
$$

It is nonzero exactly when

$$
2\le t\le\min(p-1-2a,p-2b).
$$

Consequently the exact rank of this single weighted-lowering witness on the factor belonging to $i$ is

$$
\boxed{
J_{p,i}
=
\sum_{\substack{
0\le a,b\le s\\
a+b\le p-i-2\\
-i\le a-b\le i-1}}
\mu_{p-1}(a)\mu_p(b).
}
\tag{19}
$$

The term $a=b=0$ is valid for every $1\le i\le s$, so $J_{p,i}>0$ uniformly. For the boundary $i=s$, the [stable weighted-lowering-power theorem](weighted-lowering-power.md) gives

$$
J_{p,s}=\mu_{2p-1}(s-1).
\tag{20}
$$

Define

$$
H_p=\sum_{i=1}^{s}\mu_p(i)J_{p,i}.
$$

This is the exact rank of the second normal map at the specified single direction. It supplies the all-parameter rank lower bound

$$
\boxed{
\operatorname{rank}M_{\rm gen}\ge d-K_p+H_p,
\qquad d=\binom{3p-1}{p-1},
}
\tag{21}
$$

on a nonempty distinct-weight open. Indeed, after eliminating the old invertible block, the Schur complement starts as $\varepsilon^2\mathcal Q_w+O(\varepsilon^3)$. A nonzero rank-$H_p$ minor has leading order $2H_p$, so it yields a nonzero full-family minor of size $d-K_p+H_p$. Polynomial openness then gives the distinct-weight statement.

Formula (19) is a symbolic sum derived from the complete string decomposition; it is not an enumeration of finite physical instances. It does not assert that the witness already has the largest possible second-normal rank.

### Exact residual for this witness

The components killed by $f_C^2$ in the same decomposition are precisely the internal $B$ relative degrees $t=0,1$. Consequently

$$
\begin{aligned}
K_p-H_p
={}&
\sum_{\substack{i+a+b=p\\0\le i,a,b\le s}}
\mu_p(i)\mu_{p-1}(a)\mu_p(b)\\
&+
\sum_{\substack{i+a+b=p-1\\0\le i,b\le s\\0\le a\le s-1}}
\mu_p(i)\mu_{p-1}(a)\mu_p(b).
\end{aligned}
\tag{22}
$$

The additional bound $a\le s-1$ in the second sum expresses that the $C$ string of length $p-1-2a$ must admit one raise. The $D$ string has odd length parameter $p-2b\ge1$ throughout its primitive range. Terms with $i=0$ cannot meet the indicated degree sums, so allowing that endpoint does not add a spurious kernel summand.

The first sum contains the valid term $i=s,a=s,b=1$ for every $s\ge1$. Hence $H_p<K_p$ uniformly for this witness. Formula (22) identifies its unremoved representation types; it is not a formula for the generic second-normal kernel.

## Comparison with the previous explicit odd gain

The boundary contribution alone is

$$
R_p^{(2)}
=\mu_p(s)\mu_{2p-1}(s-1).
$$

The [parity-transfer theorem](projected-power-parity-transfer.md) gave the explicit odd gain

$$
G_p=\mu_{p+1}(s+1)\mu_{2p-2}(s-1).
$$

Pascal's identity at the odd-to-even primitive endpoint gives

$$
\mu_p(s)=\mu_{p+1}(s+1),
$$

so

$$
\boxed{
R_p^{(2)}-G_p
=\mu_p(s)\mu_{2p-2}(s-2).
}
\tag{23}
$$

This is positive for odd $p\ge5$, and zero at the lower endpoint by the convention $\mu_n(-1)=0$. Moreover, every interior summand in $H_p$ is positive. Hence the full witness gain $H_p$ strictly exceeds the previous explicit $G_p$ for every odd $p\ge5$.

This comparison concerns the previously stated explicit odd gain, not the minimum over all first-normal-corrected splits. No claim about that stronger optimization is made.

## Boundary

The calculation treats $B$-supported directions at the original odd-odd split. It proves the full second normal classification for these directions, including the image-elimination term, and gives a simultaneous symbolic witness for its rank.

Generic weighted-lowering ranks outside the stable range remain open here. The new rank bound does not establish the full projected-power determinant or RC. Higher-order terms and possible improvements from directions that also split $A$ remain separate questions.

## Fifth-batch follow-up

The [generic weighted-power calculation](weighted-lowering-generic.md) determines all factor ranks in the block formula above. It gives the full generic B-direction rank, and for every odd $p\ge5$ it strictly improves the simultaneous two-valued witness by at least $(p-1)(\operatorname{Cat}_{(p+1)/2}^2-2^{p-1})>0$. Its positive generic residual and the persistent A-weight collision are recorded explicitly.

The [Smith-order obstruction](projected-power-normal-order.md) further proves that even allowing both clusters to move cannot complete elimination at second order for any $p\ge3$. The required order of any full-rank deformation from the original split grows with the parameter. The second-normal calculation remains a genuine rank gain, not a prospective complete determinant argument at fixed order.
