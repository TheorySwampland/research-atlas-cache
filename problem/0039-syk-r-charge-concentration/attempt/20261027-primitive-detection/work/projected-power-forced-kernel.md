# Forced kernel and higher-power maximal rank

Date: 2026-10-28 (Asia/Shanghai). Status: proved by one uniform two-cluster witness. This determines the entire ambient rank defect forced by primitivity, including the range below the previous strong Lefschetz threshold. It does not determine the critical primitive restriction.

This extends [the sharp strong Lefschetz theorem](projected-power-strong-lefschetz.md) by identifying every forced first-power defect and removing the ambient threshold for higher powers. The critical fixed-image and annihilator-graph consequences are developed in [the cluster coefficient note](projected-power-cluster-coefficient.md). No new external theorem is imported.

## 1. Statement

Let

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
L=\sum_i z_i,\qquad P_a=\ker f|_{(T_N)_a},
$$

and suppose $a\ge1$, $N\ge2a$. Put

$$
M=N-2a+1,\qquad
g(w)=\pi_a\bigl((\sum_iw_i z_i)^a\bigr)\in P_a.
\tag{1}
$$

All binomial coefficients outside their usual range and all negative graded pieces are zero. For $c\ge M$, the multiplier $L^cg$ vanishes for every primitive $g$; the theorem treats the nontrivial range.

**Theorem 1.** Fix $0\le c<M$, and put

$$
\alpha=M-c,\qquad D=a+c.
$$

For generic weights, multiplication by $L^cg$ has the exact kernel

$$
\boxed{
\ker\bigl[L^cg:(T_N)_r\to(T_N)_{r+D}\bigr]
=L^\alpha(T_N)_{r-\alpha}
\quad\text{if }2r+D\le N.
}
\tag{2}
$$

In the other half of the degree range, its exact image is

$$
\boxed{
\operatorname{im}\bigl[L^cg:(T_N)_r\to(T_N)_{r+D}\bigr]
=\ker\bigl[L^\alpha:(T_N)_{r+D}\to(T_N)_{r+D+\alpha}\bigr]
\quad\text{if }2r+D\ge N.
}
\tag{3}
$$

Consequently, for $0\le r\le N-D$, the exact generic rank is

$$
\boxed{
\begin{cases}
\displaystyle\binom Nr-\binom N{r-\alpha},
&2r+D\le N,\\[6pt]
\displaystyle\binom N{r+D}-\binom N{a-1-r},
&2r+D\ge N.
\end{cases}}
\tag{4}
$$

The two formulas agree at equality. All these assertions hold on one nonempty generic open for every allowed $c,r$ simultaneously.

The containment in (2) and the image containment in (3) hold for every primitive $g$, because $L^Mg=0$. The theorem asserts that, for the actual projected-power family, these are the only forced defects in the indicated halves.

**Theorem 2.** For every $k\ge2$ and $c\ge0$, the actual multiplication

$$
\boxed{
L^cg(w)^k:(T_N)_r\to(T_N)_{r+ka+c}
}
\tag{5}
$$

has generic maximal rank in every degree. A single two-cluster configuration witnesses all nonzero cases at once, for every $N\ge2a$. Thus higher powers have ambient maximal rank even in the range where the first power fails the strong Lefschetz property.

When $ka+c>N$, the target in (5) is zero in every nonnegative degree. Those cases add no condition.

## 2. The actual witness and its common coefficient formula

Split the variables into $A,B$ of sizes $a$ and $b=N-a$, and take $W=L_A$. The normalized invariant primitive is

$$
G=\sum_{u=0}^a(-1)^u h_u(1^M)L_A^uL_B^{a-u}.
\tag{6}
$$

The actual projection $\pi_a(L_A^a)$ is a nonzero scalar multiple of $G$. This follows either from its primitive recurrence or from its nonzero coefficient pairing with $L_A^a$, as in [the strong Lefschetz proof](projected-power-strong-lefschetz.md) and [the primitive Frobenius proof](projected-power-primitive-frobenius.md).

Only A-indices at most $a$ survive. Through this degree, the coefficient series of $G$ is $(1+t)^{-M}$. Multiplication by $L^c=(L_A+L_B)^c$ and taking the kth power therefore give

$$
\boxed{
[L_A^uL_B^{ka+c-u}]\,(L^cG^k)
=(-1)^u h_u(1^{kM-c})
\qquad(0\le u\le a),
}
\tag{7}
$$

whenever $kM-c$ is positive. Here the bracket denotes the formal coefficient in the displayed two-string polynomial before deleting impossible B-degrees; only surviving positions are used below.

For $k=1$, the positive parameter in (7) is $\alpha=M-c$. For $k\ge2$ and $ka+c\le N$, one has

$$
c\le N-2a=M-1,
$$

so the parameter $kM-c$ is again positive.

Formula (7) is the finite prefix of a formal power-series identity. It does not construct or test a finite exterior matrix.

## 3. The feasible Schur minor on a separate primitive type

Fix primitive factors $\xi\in P_i(T_A)$, $\eta\in P_j(T_B)$ and let

$$
A_0=a-2i,\qquad B_0=b-2j,\qquad t=r-i-j.
$$

Assume the source of this type is nonzero, and let $d_0\ge a$ be the multiplier degree with $2r+d_0\le N$. Since $r\le b/2$, the source B-bound does not truncate the lower A-index: $t\le B_0$. A basis of the source string part is

$$
L_A^vL_B^{t-v}\xi\eta,
\qquad 0\le v<\ell,\qquad
\ell=\min(A_0,t)+1.
\tag{8}
$$

The available target A-indices run from

$$
d=\max(0,d_0+t-B_0)
$$

to $A_0$. In particular they contain $d,\ldots,d+\ell-1$.

Indeed, if $t\le A_0$, then

$$
(d_0+t-B_0)-(A_0-t)=2r+d_0-N\le0.
$$

If $t\ge A_0$, the inequality $j-i\le r-a$ gives

$$
d_0+t-B_0
=d_0+r-N+a-i+j
\le d_0+2r-N\le0.
$$

Thus the claimed interval is available in both cases.

For any positive integer $\nu$ occurring in (7), and every $q\le\min(\ell,\nu)$, choose the first $q$ source columns and the first $q$ rows of this interval. Removing row and column signs gives determinant

$$
\boxed{
\det[h_{d+u-v}(1^\nu)]_{u,v=0}^{q-1}
=s_{(d^q)}(1^\nu)>0.
}
\tag{9}
$$

This is the transposed Jacobi--Trudi identity. Its nonvanishing follows from $q\le\nu$; for $d=0$ the determinant is one. All nonnegative indices used in this minor are at most $A_0\le a$, so the finite coefficient prefix (7) suffices.

## 4. Exact first-power kernel

Apply the preceding section with $d_0=D=a+c$ and $\nu=\alpha$. It gives rank at least $\min(\ell,\alpha)$ on each separate primitive type.

Primitivity gives $L^Mg=0$, so

$$
L^\alpha(T_N)_{r-\alpha}
\subseteq\ker(L^cg|_{(T_N)_r})
\tag{10}
$$

for every weight. Multiplication by $L^\alpha$ on this lower source is injective, since

$$
2(r-\alpha)+\alpha=2r-\alpha\le N.
$$

In the chosen separate primitive type, the dimension of its lower source is

$$
\beta=\max\{0,\min(A_0,t-\alpha)+1\}.
\tag{11}
$$

The source B-bound is still inactive because $t-\alpha\le t\le B_0$.

If $t\le A_0$, then $\ell=t+1$ and

$$
\ell-\beta=\min(\ell,\alpha).
\tag{12}
$$

If $t\ge A_0$, the injection inequality rewrites as

$$
2t\le A_0+\alpha-1-2j.
$$

Therefore $t\le\alpha-1-2j$, so $\beta=0$ and $\ell\le\alpha$. Equation (12) again holds.

The universal kernel (10) consequently limits the rank to $\min(\ell,\alpha)$, and the explicit nonzero minor (9) attains that limit. Thus the kernel equals the universal subspace in every separate primitive type. Summing their independent multiplicity factors proves (2) at this single witness.

For fixed symbolic $N,a$, the universal inclusion (10) bounds the rank at every weight, while the witness attains the bound in every allowed degree and every $c$. A finite intersection of the corresponding nonvanishing minor opens is nonempty. This proves the simultaneous generic assertion without enumerating parameter instances.

## 5. The other half and the rank formula

Top-degree multiplication is a perfect Frobenius pairing, and multiplication by $L^cg$ is self-transpose under it. For $r+D\le N$, its transpose is the same multiplication at source degree

$$
r'=N-r-D.
$$

When $2r+D\ge N$, this transposed source is in the range of (2). Its kernel is $L^\alpha(T_N)_{r'-\alpha}$. The annihilator of that subspace is exactly the right side of (3), proving the asserted image.

The source of $L^\alpha$ in (2) has dimension $\binom N{r-\alpha}$, giving the first rank formula in (4). For the second, the transposed kernel has dimension

$$
\binom N{r'-\alpha}
=\binom N{N-r-a-c-(M-c)}
=\binom N{a-1-r}.
$$

Subtracting this from the original target dimension proves the second formula.

If $2r+D=N$, the Frobenius form

$$
(x,y)\longmapsto[z_{[N]}]\,L^c gxy
\quad\text{on }(T_N)_r
$$

therefore has exact generic radical $L^\alpha(T_N)_{r-\alpha}$. The induced form on the corresponding quotient is nondegenerate. This is an actual quotient form, not an assumed positivity statement.

## 6. All higher powers have maximal rank

Now let $k\ge2$, $c\ge0$, and $ka+c\le N$. Set $\alpha=M-c\ge1$. In the injection half,

$$
2r+ka+c\le N,
$$

one has

$$
2r\le N-2a-c=M-1-c=\alpha-1.
$$

Thus

$$
\ell\le r+1\le\alpha\le kM-c.
\tag{13}
$$

Use (9) with $q=\ell$ and $\nu=kM-c$. Every separate primitive source type is injected. Frobenius transposition gives surjectivity in the opposite half.

The same A/B weight configuration works for every $k,c,r$ in the finite nonzero degree range. Consequently a nonempty generic weight open satisfies all these maximal-rank conditions simultaneously, proving Theorem 2.

In particular, the threshold $N\ge3a-1$ for the original degree-$a$ strong Lefschetz property is entirely a first-power obstruction. Below that threshold, the first power has exactly the kernel (2) with $c=0$ in its injection half, while every second and higher power still has maximal rank.

## 7. Critical consequence and boundary

For $a\ge2$ and $N=3a-1$, one has $M=a$. Taking $c=1$, $r=a-1$ gives

$$
\ker[Lg:(T_N)_{a-1}\to(T_N)_{2a}]
=\mathbb C L^{a-1},
$$

$$
\operatorname{im}[Lg:(T_N)_{a-1}\to(T_N)_{2a}]
=\{v:[z_{[N]}]vL^{a-1}=0\}.
\tag{14}
$$

The image is a fixed hyperplane, independent of the generic weights. The [cluster coefficient note](projected-power-cluster-coefficient.md) develops the resulting exact graph for the critical ambient kernel.

For the original multiplier $g:(T_N)_a\to(T_N)_{2a}$, formula (3) gives full ambient surjectivity, but says nothing further about

$$
\ker(g|_{(T_N)_a})\cap P_a.
$$

This remains the original critical determinant question. Neither the exact universal-defect theorem nor the maximal rank of higher powers proves that intersection vanishes. No new complete RC range is claimed.
