# Powers of weighted lowering

Date: 2026-10-28 (Asia/Shanghai). Status: proved. This extends the [first-power lowering theorem](weighted-lowering.md) and supplies a uniform exact witness for the [second normal map](projected-power-second-normal.md). No finite parameter enumeration or numerical rank is used.

Let $T_n=\mathbb C[z_1,\ldots,z_n]/(z_i^2)$, let $f_i$ delete $z_i$ from a squarefree monomial, and let $P_j(T_n)=\ker(\sum_i f_i)|_{(T_n)_j}$. For weights $w$, put $f_w=\sum_iw_if_i$.

## Stable power surjectivity

**Theorem.** For integers $1\le k\le j$, if $n\ge4j-2k$, then

$$
\boxed{f_w^k:P_j(T_n)\longrightarrow P_{j-k}(T_n)
\text{ is surjective for generic }w.}
\tag{1}
$$

Choose a partition into blocks $C,D$ of sizes $a,b\ge2j-k$, and weights one on $C$, zero on $D$. On a separate-block primitive pair $\alpha\in P_r(T_C)$, $\beta\in P_s(T_D)$, set $A=a-2r$, $B=b-2s$. Its normalized total primitive lift at relative degree $t$ exists precisely when $0\le t\le\min(A,B)$:

$$
K_t(\alpha\beta)=\sum_{u=0}^t d_u L_C^uL_D^{t-u}\alpha\beta,
\qquad d_0=1.
$$

The first-power identity gives

$$
f_CK_t=-t(B-t+1)K_{t-1}.
$$

Iteration yields

$$
\boxed{
f_C^kK_t=(-1)^k t_{\underline k}(B-t+1)_kK_{t-k}
\qquad(k\le t),
}
\tag{2}
$$

and the image is zero for $t<k$. The subscript underline denotes falling factorial, and $(x)_k$ denotes rising factorial.

Every target primitive pair in total degree $j-k$ has $r+s\le j-k$ and relative degree $t'=j-k-r-s$. Set $t=t'+k=j-r-s$. Then

$$
A-t=a-j-r+s\ge a-2j+k+2s\ge0,
$$

$$
B-t=b-j+r-s\ge b-2j+k+2r\ge0.
$$

Thus its source lift exists, and the scalar in (2) is nonzero. This proves surjectivity on every summand for the two-valued witness. A nonzero maximal minor, polynomial in $w$, proves generic surjectivity. Adding a common constant to $w$ does not alter the restriction to $P_j$, since the commuting total lowering operator annihilates this source.

## Exact two-valued rank without the stable-range hypothesis

For arbitrary block sizes $a,b$ and a source degree $j$ with $P_j(T_{a+b})$ defined, the same string calculation gives the exact witness rank:

$$
\boxed{
\operatorname{rank}(f_C^k|_{P_j})
=
\sum_{\substack{
0\le r\le\lfloor a/2\rfloor,\ 0\le s\le\lfloor b/2\rfloor\\
k\le j-r-s\le\min(a-2r,b-2s)
}}
\mu_a(r)\mu_b(s),
}
\tag{3}
$$

where $\mu_n(r)=\binom nr-\binom n{r-1}$. Distinct separate-block primitive types cannot cancel. Its exact kernel consists of those source lifts with relative degree $t<k$.

Formula (3) is a general symbolic decomposition, not an enumeration of tested instances. It supplies a lower bound for the generic rank even when (1) does not apply; no generic surjectivity outside the stable range is inferred.

## Second-order specialization

For odd $p=2s_0+1\ge3$, split a Boolean block of size $2p-1$ into sizes $p-1,p$. For the source degree $j=p-i$ and $k=2$, (3) becomes

$$
J_{p,i}
=
\sum_{\substack{
0\le r\le\lfloor(p-1)/2\rfloor,\ 0\le t\le\lfloor p/2\rfloor\\
r+t\le p-i-2\\
-i\le r-t\le i-1
}}
\mu_{p-1}(r)\mu_p(t).
\tag{4}
$$

Each $1\le i\le(p-1)/2$ gives a positive sum: the term $r=t=0$ is valid. At $i=(p-1)/2$ the stable condition holds, so

$$
J_{p,(p-1)/2}=\mu_{2p-1}((p-3)/2).
$$

This is the uniform witness used in the actual second-normal calculation. Its usefulness depends on the nonzero cokernel block of that calculation, which is proved separately.

## Fifth-batch follow-up

The [generic-rank theorem](weighted-lowering-generic.md) now determines every generic rank of $f_w^k$ in the primitive range, by actual transpose duality and the published Cox–Nagata Hilbert-function theorem. Its surjectivity consequence improves the sufficient range to $N\ge3j-k$, and its reflection sum treats the remaining range exactly. The two-valued ranks above remain exact for that explicit witness; the new result is generic and is not asserted for every distinct weight.
