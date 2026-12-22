# An exact all-order cluster reduction and a quadratic double-collision pencil

Date: 2026-10-28 (Asia/Shanghai). Sixth-batch proof note.

**Status.** The block formulas, spectral filter, supercritical injectivity theorem, and double-collision criterion below are proved uniformly. No finite parameter enumeration or numerical rank is used. The generic rank of the critical fixed-cluster blocks is not asserted. In particular, the fifth-batch second-normal residual is not identified with the full fixed-cluster kernel.

This continues the [exact two-cluster calculation](projected-power-two-cluster.md), the [higher-order obstruction](projected-power-normal-order.md), and the pinned source's [Vandermonde identity](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/20261027-projected-power-vandermonde.md).

Throughout, multiplication takes place in the commutative Boolean algebra. Lowering is linear deletion of a variable; it is not a derivation of that quotient algebra. This distinction is essential in the displayed kernel equations.

## 1. One cluster of arbitrary size

Fix $p\ge2$, $m=3p-1$, and

$$
T=T_A\otimes T_B,\qquad |A|=a,\quad |B|=b=m-a.
$$

All weights on $A$ are equal. Translate every weight by their common value, so the weights on $A$ become zero. The actual projected power does not change: terms containing the total raising operator lie in the orthogonal complement of the primitive space. Put

$$
W=\sum_{t\in B}w_tz_t,\qquad
h=\pi_p(W^p),\qquad
M:P_p(T)\to T_{2p},\quad k\mapsto hk.
$$

Write $L_A,L_B$ and $f_A,f_B$ for the ordinary Boolean raising and lowering operators. The notation $(x)_t$ denotes the rising factorial and $x_{\underline t}$ the falling factorial; both are one when $t=0$. The global primitive projector in degree $p$ is

$$
\pi_p=\sum_{q=0}^p
\frac{(-1)^q}{q!(p+1)_q}(L_A+L_B)^q(f_A+f_B)^q.
\tag{1}
$$

The coefficient follows directly from $f\pi_p=0$, using
$fL^q=L^qf+q(m-2p+q+1)L^{q-1}$ on the relevant homogeneous inputs. The constant term is the identity; the remaining terms have image in $LT_{p-1}$. Thus this is the actual orthogonal primitive projector.

The multiplier is invariant under permutations of $A$, so it has a unique expansion

$$
h=\sum_{u=0}^a L_A^u h_u,
\qquad h_u\in(T_B)_{p-u}.
$$

Its complete determination from the constant coefficient is

$$
\boxed{
h_0=S_{a,p}(W^p),\qquad
S_{a,p}=\sum_{q=0}^p\frac{(-1)^q}{q!(p+1)_q}L_B^qf_B^q,
}
\tag{2}
$$

$$
\boxed{
h_u=\frac{(-1)^u}{u!\,a_{\underline u}}f_B^u h_0
\quad(0\le u\le a),\qquad f_B^{a+1}h_0=0.
}
\tag{3}
$$

Terms of impossible homogeneous degree are zero. Although the operator expression in (2) has the same coefficients for different $a$, its Boolean algebra $T_B$ changes with $a$.

Equation (2) follows by extracting the $A$-degree-zero coefficient of (1). Equation (3) follows from $(f_A+f_B)h=0$, because

$$
f_A L_A^{u+1}=(u+1)(a-u)L_A^u
$$

on the symmetric $A$-string.

### The filter has an explicit spectrum

Let $\beta\in P_\ell(T_B)$ and let $t=p-\ell$ be an allowed raising degree, so $L_B^t\beta\in(T_B)_p$. Then

$$
\boxed{
S_{a,p}(L_B^t\beta)
=\frac{a_{\underline t}}{(p+1)_t}L_B^t\beta.
}
\tag{4}
$$

The coefficient is zero for $t>a$, and is strictly positive for $0\le t\le a$. Indeed

$$
f_B^qL_B^t\beta
=t_{\underline q}(b-2\ell-t+1)_qL_B^{t-q}\beta.
$$

Substitution in (2) gives the terminating identity

$$
\sum_{q=0}^t
\frac{(-t)_q(b-2\ell-t+1)_q}{q!(p+1)_q}
=\frac{(p+1-b+2\ell+t-1)_t}{(p+1)_t}
=\frac{(a-t+1)_t}{(p+1)_t}.
$$

The last equality uses $b=3p-1-a$, $\ell=p-t$. This is the finite Chu–Vandermonde identity; it is also obtained by expanding $(1-x)^t$ in the beta integral when the parameters are positive and then using the polynomial identity in the parameters. The numerator is $a_{\underline t}$.

Thus (2) is a completely known diagonal filter on the B-Lefschetz components, rather than another unknown projection problem.

## 2. Exact source and target for every A-primitive type

Fix $0\le i\le\lfloor a/2\rfloor$, a vector $\alpha\in P_i(T_A)$, and put

$$
r=a-2i,\qquad j=p-i.
$$

The degree-$p$ global primitive vectors in the corresponding $A$-string are in bijection with

$$
\boxed{E_i=\ker\bigl(f_B^{r+1}:(T_B)_j\to(T_B)_{j-r-1}\bigr).}
\tag{5}
$$

The bijection is the explicit primitive lift

$$
\boxed{
K_i(\alpha,\phi)
=\alpha\sum_{u=0}^r
\frac{(-1)^u}{u!\,r_{\underline u}}L_A^u f_B^u\phi,
\qquad \phi\in E_i.
}
\tag{6}
$$

To verify both directions, write a primitive vector as $\alpha\sum L_A^u\phi_u$. The equation $fK_i=0$ gives

$$
(u+1)(r-u)\phi_{u+1}=-f_B\phi_u.
$$

It determines every coefficient from $\phi_0$; the final equation is exactly $f_B^{r+1}\phi_0=0$.

An explicit range for the B-string decomposition is

$$
E_i=
\bigoplus_{\ell=L_i}^{U_i}
L_B^{j-\ell}P_\ell(T_B),
\qquad
L_i=\max(0,j-r),\quad U_i=\min(j,b-j).
\tag{7}
$$

The space has dimension zero when the lower limit exceeds the upper limit. Otherwise, with binomial coefficients outside $0,\ldots,b$ interpreted as zero, its dimension is

$$
e_i=\binom b{U_i}-\binom b{L_i-1}.
\tag{8}
$$

The corresponding target multiplicity space is

$$
\boxed{F_i=\bigoplus_{v=0}^r(T_B)_{2p-i-v}.}
\tag{9}
$$

Homogeneous pieces outside $[0,b]$ are interpreted as zero. Under B-complementation, the $v$-th target piece has degree $b-2p+i+v$.

## 3. Necessary and sufficient all-order kernel equations

The full multiplier preserves each A-primitive type. Under (6) and (9), its multiplicity map $\mathcal M_i:E_i\to F_i$ has rows

$$
\boxed{
(\mathcal M_i\phi)_v
=(-1)^v\sum_{u=0}^v
\frac{(f_B^u h_0)(f_B^{v-u}\phi)}
{u!\,a_{\underline u}\,(v-u)!\,r_{\underline{v-u}}},
\qquad 0\le v\le r.
}
\tag{10}
$$

These are identities of elements of the actual Boolean algebra $T_B$. They follow simply by multiplying the two lifts (3) and (6), then retaining A-string positions $0\le v\le r$. Multiplication by an A-symmetric polynomial cannot mix distinct primitive A-strings.

In particular,

$$
\boxed{
\ker M\simeq
\bigoplus_i P_i(T_A)\otimes\mathcal Z_i,
\qquad
\mathcal Z_i=
\{\phi\in E_i:(\mathcal M_i\phi)_v=0\text{ for every }0\le v\le r\}.
}
\tag{11}
$$

Equations (2), (5), and (10) are a finite, exact, all-order criterion. No inverse of a leading matrix, Taylor truncation, or source-lift approximation occurs. They remain valid when the B weights are arbitrary, including generic distinct values.

One immediate dimension obstruction is

$$
\dim\ker M\ge
\sum_i\mu_a(i)\max(0,e_i-\dim F_i).
\tag{12}
$$

Here $\mu_a(i)=\binom ai-\binom a{i-1}$ is the primitive multiplicity. This is only a necessary lower bound for the kernel; maximal rank in the individual blocks is not inferred.

## 4. The original p-site collision

For $a=p$, $b=2p-1$, the filter (4) is invertible on all of $(T_B)_p$. More explicitly,

$$
\boxed{
S_{p,p}|_{L_B^{p-\ell}P_\ell(B)}
=\frac{(p!)^2}{\ell!(2p-\ell)!}\,\mathrm{id},
\qquad 0\le\ell\le p-1.
}
\tag{13}
$$

It is positive definite for the squarefree-monomial Hermitian inner product, because the Lefschetz components are orthogonal and the displayed scalars are positive. This positivity is a statement about the fixed filter; it does not establish positivity or maximal rank of the product map (10).

The source and target ranges simplify to

$$
E_i=\ker f_B^{p-2i+1}|_{(T_B)_{p-i}},
\qquad
\dim E_i=\binom{2p-1}{p-i}-\binom{2p-1}{i-1},
\tag{14}
$$

$$
F_i=\bigoplus_{v=0}^{p-2i}(T_B)_{2p-i-v},
\qquad
\dim F_i=\sum_{v=0}^{p-2i}\binom{2p-1}{i+v-1}.
\tag{15}
$$

For $i=0$, the first target piece is zero and $E_0=(T_B)_p$. For $i\ge1$, the B-primitive indices in (7) range from $i$ to $p-i$.

Thus a possible continuation can work directly with (10), a known invertible filter of $W^p$, and the explicit spaces (14)–(15). The generic ranks of (10), or an identification of their full kernels with Cox–Nagata spaces, have not been proved here.

## 5. Supercritical projected powers are generically injective

The following uniform fact is useful for the splitting construction below.

**Theorem.** Let $q\ge1$, $N\ge3q$, and set

$$
g(w)=\pi_q\bigl((\sum_{t=1}^Nw_tz_t)^q\bigr)\in P_q(T_N).
$$

Then multiplication

$$
\boxed{P_q(T_N)\longrightarrow(T_N)_{2q},\qquad \beta\longmapsto g(w)\beta}
\tag{16}
$$

is injective for generic $w$.

**Proof.** Choose two clusters of sizes $A=q$, $B=N-q\ge2q$, and take weights one and zero. Their projected power is a nonzero multiple of the unique invariant degree-$q$ primitive

$$
H=\sum_{u=0}^q c_uL_A^uL_B^{q-u},\qquad (-1)^uc_u>0
$$

after choosing its constant coefficient positive. Explicitly, take $c_0=1$ and

$$
c_{u+1}=-\frac{(q-u)(B-q+u+1)}{(u+1)(A-u)}c_u
\quad(0\le u<q).
$$

The projected power is nonzero because its inner product with $H$ is the nonzero coefficient $c_q$ times the squared norm of $L_A^q$.

On a separate primitive pair $\alpha\in P_i(T_A)$, $\beta\in P_j(T_B)$, put

$$
A_0=A-2i,\quad B_0=B-2j,\quad t=q-i-j.
$$

A source lift exists exactly for $0\le t\le\min(A_0,B_0)$. Its coefficients are

$$
K=\sum_{v=0}^t d_vL_A^vL_B^{t-v}\alpha\beta,\quad d_0=1,
\qquad
d_{v+1}=-\frac{(t-v)(B_0-t+v+1)}{(v+1)(A_0-v)}d_v.
$$

Every factor in both recurrences is positive within its indicated range. Thus $c_u$ and $d_v$ have signs $(-1)^u$ and $(-1)^v$. The coefficient of A-raising degree $v$ in $HK$, before string truncation, is

$$
e_v=\sum_{u+r=v}c_ud_r\ne0,
\qquad 0\le v\le q+t,
$$

because all summands have sign $(-1)^v$, and at least one pair $0\le u\le q$, $0\le r\le t$ exists for every such $v$.

A surviving product position is an integer in the explicit interval

$$
\max(0,q+t-B_0)\le v\le\min(A_0,q+t).
$$

This interval is nonempty exactly when

$$
2q-i-j\le N-2i-2j,
\quad\text{equivalently}\quad i+j\le N-2q.
$$

Equivalently, the available raising length exceeds the required one by $N-3q+t$. Every source pair has $i+j\le q$, and $N-2q\ge q$. Hence each source pair has a nonzero product position. Distinct pairs remain in independent Lefschetz summands. Multiplication is injective at this witness, and a nonzero maximal minor proves generic injectivity. $\square$

## 6. Splitting a double collision gives an exact quadratic pencil

Now take $A=\{1,2\}$, $b=3p-3$, and put

$$
\alpha=z_1-z_2,\qquad L=z_1+z_2,
\qquad \alpha L=0,\quad \alpha^2=-L^2.
$$

Give the two A sites weights $\varepsilon,-\varepsilon$, and retain arbitrary B weights in $W$. The complete actual family is quadratic in $\varepsilon$:

$$
\boxed{h(\varepsilon)=h^{(0)}+\varepsilon p\alpha G+\varepsilon^2h^{(2)},
\qquad G=\pi_{p-1}^B(W^{p-1}).}
\tag{17}
$$

Indeed $\alpha^3=0$, and the odd A-type has zero A-string length. Therefore the global primitive projection of $\alpha W^{p-1}$ is exactly $\alpha\pi_{p-1}^B(W^{p-1})$, with no additional scalar or discarded component.

There is also a closed expression for the quadratic term. Put

$$
J=\pi_{p-2}^B(W^{p-2}),\qquad
c=\frac{p(p-1)}{(p+1)(p+2)}.
$$

Then

$$
\boxed{
h^{(2)}=-c\left[L_B^2-pLL_B+\frac{p(p+1)}2L^2\right]J.
}
\tag{18}
$$

To check its scalar, the quadratic coefficient before projection is $-p(p-1)z_1z_2W^{p-2}$. In (1), its A-degree-zero coefficient is

$$
-\frac{p(p-1)}{(p+1)(p+2)}L_B^2
\sum_{t=0}^{p-2}\frac{(-1)^tL_B^tf_B^t}{t!(p+3)_t}W^{p-2}
=-cL_B^2J.
$$

The sum is the B-primitive projector in degree $p-2$, since $b-2(p-2)+2=p+3$. Formula (3), together with $f_BL_B^2J=2pL_BJ$ and $f_B^2L_B^2J=2p(p+1)J$, now gives (18).

The A-even and A-odd source pieces are respectively

$$
K_2\phi=\phi-\frac L2f_B\phi+\frac{L^2}{4}f_B^2\phi,
\quad \phi\in\ker f_B^3|_{(T_B)_p},
\qquad
\alpha\beta,\quad \beta\in P_{p-1}(T_B).
\tag{19}
$$

The two off-diagonal blocks of the linear coefficient are therefore precisely

$$
\boxed{
K_2\phi\longmapsto p\alpha G\phi,
\qquad
\alpha\beta\longmapsto -pL^2G\beta.
}
\tag{20}
$$

There are no hidden source-lift terms in (17)–(20): these are complete polynomial identities for the original multiplier on the fixed source decomposition. The original matrix is quadratic in $\varepsilon$, but its Schur complement can still have arbitrarily higher coefficients because eliminating the old image requires an inverse series. Quadratic dependence does not assert closure at second Schur order.

The second map in (20), before passing to the cokernel of the even diagonal block, is generically injective on its entire source. Apply (16) with $q=p-1$ and $N=3p-3=3q$. This does **not** by itself prove injectivity after quotienting by the old image.

### Exact dimension defect and a concrete remaining criterion

At $\varepsilon=0$, the odd block is simply

$$
M_-:P_{p-1}(T_B)\to(T_B)_{2p-1},
\qquad \beta\mapsto H\beta,
\quad H=(h^{(0)})_0=S_{2,p}(W^p).
$$

Its source dimension exceeds its target dimension by

$$
\begin{aligned}
\mu_{3p-3}(p-1)-\binom{3p-3}{p-2}
&=\binom{3p-3}{p-1}-2\binom{3p-3}{p-2}\\
&=\frac1{2p-1}\binom{3p-3}{p-1}
=\kappa_p.
\end{aligned}
\tag{21}
$$

The even block has the opposite dimension difference, because the full matrix is square. Thus the representation-theoretic forced corank already equals the inherited Vandermonde exponent for a single pair collision.

For B weights distinct from each other and from zero, the inherited identity

$$
\det M(a)=c_p\Delta(a)^{\kappa_p}
$$

gives the following equivalent analytic-witness criterion for $c_p\ne0$: at a generic double-collision point, the even block $M_+$ is injective, the odd block $M_-$ is surjective, and

$$
\boxed{
\ker M_-\longrightarrow\operatorname{coker}M_+,
\qquad \beta\longmapsto[-pL^2G\beta]
}
\tag{22}
$$

is an isomorphism. Both spaces in (22) then have dimension $\kappa_p$.

Sufficiency is the usual leading Schur-complement determinant calculation, now with the actual linear coefficient (20). For necessity, if $c_p\ne0$, the determinant along this splitting has exact order $\kappa_p$. Matrix corank is at most its determinant order, while (21) forces corank at least $\kappa_p$. Hence both diagonal blocks have maximal rank. Exact order equal to corank then forces the first normal map to be an isomorphism, and (20) identifies it with (22).

This is a concrete all-order continuation point: the entire splitting family is known, the off-diagonal multiplier comes from an independently proved injective supercritical family, and the remaining obstruction is explicitly the old-image quotient in (22). Neither maximal rank of the two critical diagonal blocks nor invertibility of (22) is proved in this note.

## 7. Scope of the continuation

For a p-site collision, moving only B keeps the Vandermonde identically zero. Equations (2)–(15) characterize its complete actual kernel without implying that a B-only deformation could prove full determinant nonvanishing.

The double-collision splitting (17) genuinely moves the colliding A weights apart. It supplies an exact quadratic pencil and the necessary and sufficient criterion (22), rather than another finite-order rank gain along a curve whose determinant is forced to vanish identically.

## Follow-up

The [sharp strong Lefschetz theorem](projected-power-strong-lefschetz.md) extends the supercritical injection to all full Boolean homogeneous pieces and all powers, down to the sharp ambient threshold $N=3a-1$. It does not establish the critical primitive intersection.

The [primitive Frobenius theorem](projected-power-primitive-frobenius.md) separately proves that the actual multiplier $G$ gives a nondegenerate form on $P_{p-1}(T_B)$. Its resulting decomposition $(T_B)_{2p-2}=GP_{p-1}(T_B)\oplus f_B(T_B)_{2p-1}$ turns the three conditions in (22) into invertibility of one explicitly smaller square operator. The old even image is not identified with the lowering image, and the new square operator's invertibility remains unproved.

The [eighth-batch cluster coefficient theorem](projected-power-cluster-coefficient.md) proves ambient maximal rank for every power of the actual constant coefficient $H=S_{a,p}(W^p)$ at any nonempty zero-weight cluster. At a pair collision, it also gives the precise same-weight relation between $H,G,J$ and a quadratic common-translation family that fixes the already proved primitive inverse. The restrictions to the actual primitive and $\ker f_B^3$ sources remain distinct questions.
