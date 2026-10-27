# A strict improvement over every unperturbed two-cluster rank bound

Date: 2026-10-28 (Asia/Shanghai). Status: proved using the [exact two-cluster kernel](projected-power-two-cluster.md) and the [exact first-normal rank](projected-power-first-normal.md). No finite instance is enumerated.

## Notation

For $p\ge2$, put $d=\binom{3p-1}{p-1}$ and

$$
\mu_n(r)=\binom nr-\binom n{r-1}
\quad(0\le r\le\lfloor n/2\rfloor).
$$

The notation $\mu_n(-1)=0$ is used below. For an admissible split $a+b=3p-1$, $a,b\ge p$, the previous exact specialization has kernel dimension

$$
K_{p;a,b}
=\sum_{\substack{i+j=p\\i\le\lfloor a/2\rfloor\\j\le\lfloor b/2\rfloor}}
\mu_a(i)\mu_b(j).
$$

The first-normal calculation gives generic rank

$$
R_{p;a,b}
=\mathbf 1_{2\mid a}\mu_a(a/2)\mu_b(p-a/2-1)
+\mathbf 1_{2\mid b}\mu_b(b/2)\mu_a(p-b/2-1).
$$

The actual projected-power family therefore has a nonempty distinct-weight open with

$$
\operatorname{rank}M\ge d-K_{p;a,b}+R_{p;a,b}.
$$

In this note, all uses of that rank formula refer to the actual normal-map theorem and its weighted-lowering proof.

## Parity-transfer identity

Suppose $p\ge3$ is odd and an admissible split has both $a,b$ odd. Relabel the blocks so that $b\ge p+2$; this is possible because $a+b=3p-1>2p$. Then

$$
a'=a+1,\qquad b'=b-1
$$

are even and still admissible. Write

$$
a=2u+1,\quad b=2v+1,\quad k=p-v-1.
$$

Here $0\le k\le u$. The exact kernel change is

$$
\boxed{K_{p;a',b'}-K_{p;a,b}
=\mu_a(k)\mu_{b'}(v).}
\tag{1}
$$

To prove this, set $x_i=\mu_a(i)$ for $0\le i\le u$, extended by zero outside this range, and $y_j=\mu_{b'}(j)$ for $0\le j\le v$, extended by zero outside that range.

Pascal's identity gives

$$
\mu_{a'}(i)=x_i+x_{i-1}\quad(0\le i\le u+1),
$$

including the endpoint because $\binom a{u+1}=\binom au$. It also gives

$$
\mu_b(j)=y_j+y_{j-1}\quad(0\le j\le v).
$$

Thus the two convolution sums have the same first term. In their second terms, shifting the source index identifies every contribution except $x_{p-v-1}y_v$, which appears only for the even split. This proves (1).

Let

$$
R_A=\mu_{a'}(a'/2)\mu_{b'}(p-a'/2-1)>0
$$

be the normal rank from saturation of the new $A$ block. The other boundary rank is

$$
R_B=\mu_{b'}(v)\mu_{a'}(k)
=\mu_{b'}(v)[\mu_a(k)+\mu_a(k-1)].
$$

Combining these identities yields the exact improvement formula

$$
\boxed{
K_{p;a',b'}-R_{p;a',b'}
=K_{p;a,b}
-R_A
-\mu_{b'}(v)\mu_a(k-1)
<K_{p;a,b}.
}
\tag{2}
$$

The strict sign uses only $R_A>0$. Its primitive indices are valid: since $p+1\le a'\le2p-2$, the index $p-a'/2-1$ is nonnegative and lies below $b'/2$.

## Improvement over the best unperturbed split

For each $p$, all relevant nonzero rank minors define nonempty opens in the same irreducible weight space, so their finite intersection is nonempty. No enumeration is required to state

$$
\boxed{
\operatorname{rank}M_{\mathrm{gen}}
\ge
d-\min_{\substack{a+b=3p-1\\a,b\ge p}}
\bigl(K_{p;a,b}-R_{p;a,b}\bigr).
}
\tag{3}
$$

This bound is strictly stronger than the previously available best unperturbed two-cluster bound:

$$
\boxed{
\min_{a,b}(K_{p;a,b}-R_{p;a,b})
<
\min_{a,b}K_{p;a,b}
\qquad(p\ge2).
}
\tag{4}
$$

Indeed, take any split attaining the old minimum. If it has an even cluster, its normal rank is positive and the same split gives strict improvement. If both clusters are odd, then $p$ is odd and (2) supplies a neighboring even split with a strictly smaller corrected kernel bound.

This is an exact comparison of symbolic families, not an empirical claim about a set of tested parameters.

## An explicit all-parameter gain over the original split

Let $K_p=K_{p;p,2p-1}$. Define the strictly positive integer

$$
G_p=
\begin{cases}
\mu_p(p/2)\mu_{2p-1}(p/2-1),&p\ \text{even},\\[3pt]
\mu_{p+1}((p+1)/2)\mu_{2p-2}((p-3)/2),&p\ \text{odd}.
\end{cases}
$$

For even $p$, this is the normal rank at the original split. For odd $p$, apply (2) to $a=p,b=2p-1$. Then $v=p-1$, $k=0$, so the last term in (2) vanishes and the gain is exactly the displayed $G_p$.

Consequently

$$
\boxed{
\operatorname{rank}M_{\mathrm{gen}}
\ge d-K_p+G_p
>\frac d3+G_p
\qquad(p\ge2).
}
\tag{5}
$$

The last inequality uses the [earlier uniform bound](projected-power-normal-order.md) $K_p<2d/3$. The first inequality is the stronger quantitative statement.

The complete first-normal theorem also proves $R_{p;a,b}<K_{p;a,b}$ for every split. Thus (3)-(5) leave a positive residual kernel bound. They do not establish $c_p\ne0$ in the full Vandermonde determinant identity.
