# Exact two-cluster kernel and a generic rank bound

Date: 2026-10-27. This continues the [rational interpolation calculation](projected-power-interpolation.md).

Status: proved by a uniform Boolean sl2 argument. For every $p\ge2$, the actual projected-power multiplier has an explicitly computed kernel at every two-cluster specialization whose clusters both have at least p sites. This yields a nonempty Zariski-open distinct-weight rank bound, including rank at least binom(2p-1,p). It does not prove injectivity on the rational-Vandermonde rectangle modes or full determinant nonvanishing.

No finite parameter instances, enumeration, numerical ranks, or numerical certificates enter the argument.

## Setup and statement

Let $m=3p-1$, and let

$$
T=\mathbb C[z_1,\ldots,z_m]/(z_i^2),\quad
f=\sum_i\partial_{z_i},\quad V=P_p(T)=\ker(f|_{T_p}),
$$

and retain the actual family

$$
h(a)=\pi_p\left((\sum_i a_i z_i)^p\right),
\qquad M(a):V\to T_{2p},\quad k\mapsto h(a)k.
$$

Partition the sites into A and B with |A|=a, |B|=b, where

$$
a+b=3p-1,\qquad a,b\ge p.
$$

Write $L_A=\sum_{i\in A}z_i$, $L_B=\sum_{i\in B}z_i$, and $f_A,f_B$ for the separate lowering operators. Set the weight configuration $a^*$ to one on $A$ and zero on $B$; then $h(a^*)=\pi_p(L_A^p)$.

The exact specialized kernel is

$$
\boxed{\ker M(a^*)
=P_p(T)\cap\ker f_A\cap\ker f_B
=\bigoplus_{i+j=p}P_i(T_A)\otimes P_j(T_B).}
\tag{1}
$$

Only primitive degrees with 0 <= i <= floor(a/2) and 0 <= j <= floor(b/2) occur. Define

$$
K_{p;a,b}=
\sum_{\substack{i+j=p\\0\le i\le\lfloor a/2\rfloor\\0\le j\le\lfloor b/2\rfloor}}
\left[\binom ai-\binom a{i-1}\right]
\left[\binom bj-\binom b{j-1}\right].
\tag{2}
$$

Then, with $d=\dim V=\binom{3p-1}{p-1}$,

$$
\boxed{\operatorname{rank}M(a^*)=d-K_{p;a,b}.}
\tag{3}
$$

Consequently, for each p there is a nonempty Zariski-open subset of pairwise-distinct weight configurations on which

$$
\boxed{\operatorname{rank}M(a)\ge d-K_{p;a,b}.}
\tag{4}
$$

The same open may be chosen for every admissible split, since there are finitely many splits for each p and each corresponding minor is nonzero. Thus the strongest bound supplied by these specializations is

$$
\operatorname{rank}M(a)
\ge d-\min_{\substack{a+b=3p-1\\a,b\ge p}}K_{p;a,b}
\tag{5}
$$

on a nonempty rank open. Formula (5) is a uniform symbolic statement, not a prescription to enumerate physical instances.

## Boolean sl2 decomposition

For a Boolean algebra on n variables, let L be multiplication by their sum and f the sum of lowering operators. For a primitive vector alpha in degree i,

$$
f(L^r\alpha)=r(n-2i-r+1)L^{r-1}\alpha,
\qquad 0\le r\le n-2i,
\tag{6}
$$

and L^r alpha is nonzero throughout that range if alpha is nonzero. The algebra is the direct sum of these Lefschetz strings.

Fix primitive degrees i on A and j on B. Put

$$
A_0=a-2i,\qquad B_0=b-2j,\qquad t=p-i-j.
$$

The tensor product of an A-string and a B-string has a primitive vector of total degree p exactly when

$$
0\le t\le\min(A_0,B_0).
\tag{7}
$$

There is one such primitive lift for each alpha in P_i(T_A), beta in P_j(T_B). Normalize it by

$$
K_{i,j}(\alpha\beta)
=\sum_{r=0}^{t}d_r L_A^rL_B^{t-r}\alpha\beta,
\qquad d_0=1.
\tag{8}
$$

The lowering identity (6) gives

$$
d_{r+1}
=-\frac{(t-r)(B_0-t+r+1)}{(r+1)(A_0-r)}d_r
\quad(0\le r<t).
\tag{9}
$$

All factors in the fraction are strictly positive under (7). Therefore

$$
\boxed{d_r=(-1)^r|d_r|\ne0.}
\tag{10}
$$

The direct sum of the lifted spaces (8), over all admissible pairs (i,j), is V. This is the usual two-string Clebsch-Gordan decomposition, or follows directly by solving the recurrence and comparing the primitive dimensions in each tensor product.

## The actual projected power

The space of degree-p primitive vectors invariant under permutations within A and B is one-dimensional: it is the primitive lift for i=j=0. Write its generator as

$$
H=\sum_{u=0}^{p}c_uL_A^uL_B^{p-u},\qquad c_0=1.
$$

Its recurrence is

$$
c_{u+1}
=-\frac{(p-u)(b-p+u+1)}{(u+1)(a-u)}c_u.
\tag{11}
$$

Since a,b >= p, all coefficients are nonzero and have signs

$$
c_u=(-1)^u|c_u|.
\tag{12}
$$

The orthogonal projection pi_p commutes with the two block permutation groups. Thus pi_p(L_A^p)=eta H. The scalar eta is nonzero: the coefficient inner product of L_A^p with H is c_p times the nonzero squared norm of L_A^p, and c_p is nonzero. Hence this is the actual projected power, up to a nonzero scalar that does not change rank.

## No cancellation in every surviving summand

The product H K_(i,j)(alpha beta), before string truncation, equals

$$
\sum_{v=0}^{p+t} e_v L_A^vL_B^{p+t-v}\alpha\beta,
\qquad
 e_v=\sum_{\substack{u+r=v\\0\le u\le p\\0\le r\le t}}c_ud_r.
\tag{13}
$$

Every summand in e_v has sign (-1)^v. For every 0 <= v <= p+t the convolution has at least one term, so

$$
\boxed{e_v=(-1)^v|e_v|\ne0.}
\tag{14}
$$

String truncation retains the term indexed by v exactly when

$$
0\le v\le A_0,\qquad 0\le p+t-v\le B_0.
\tag{15}
$$

Some integer v satisfies (15) if and only if

$$
p+t\le A_0+B_0.
$$

Using m=3p-1 and t=p-i-j, this is equivalent to

$$
2p-i-j\le3p-1-2i-2j,
\qquad\text{or}\qquad i+j\le p-1.
\tag{16}
$$

For every admissible source summand with i+j <= p-1, choose one surviving v. The coefficient extraction to that string position is the nonzero scalar e_v times the injective map alpha beta -> L_A^v L_B^(p+t-v) alpha beta. Therefore multiplication is injective on that entire lifted primitive summand.

Distinct pairs (i,j) belong to distinct summands of the full separate-block Lefschetz decomposition, and multiplication by H, a polynomial in L_A,L_B, preserves that decomposition. Their images cannot cancel against one another.

If i+j=p, then t=0 and p exceeds the combined remaining raising length A_0+B_0=p-1. All terms vanish. These, and only these, are the kernel summands. Their vectors alpha beta are killed separately by f_A and f_B. This proves (1)-(3).

## A binomial lower bound

Choose a=p and b=2p-1. The subspace V^(S_A) fixed by permutations of the p-site block A consists of the source summands i=0 and j=0,...,p-1. All survive (16). Its dimension telescopes:

$$
\dim V^{S_A}
=\sum_{j=0}^{p-1}\left[\binom{2p-1}{j}-\binom{2p-1}{j-1}\right]
=\binom{2p-1}{p-1}
=\binom{2p-1}{p}.
\tag{17}
$$

Thus M(a*) is injective on this explicitly specified subspace, and

$$
\boxed{\operatorname{rank}M(a)\ge\binom{2p-1}{p}}
\tag{18}
$$

on a nonempty Zariski-open subset of pairwise-distinct weights, for every p >= 2. The stronger bound (4) for this same split is

$$
\operatorname{rank}M(a)\ge d-K_p,
\quad
K_p=\sum_{i=1}^{\lfloor p/2\rfloor}
\left[\binom pi-\binom p{i-1}\right]
\left[\binom{2p-1}{p-i}-\binom{2p-1}{p-i-1}\right].
\tag{19}
$$

No assertion is made that (18) or (19) holds at every distinct-weight configuration.

### An explicit square block

The binomial rank witness can be made more concrete. For a=p, b=2p-1,

$$
H=\sum_{u=0}^p(-1)^u\binom{p+u-1}{u}L_A^uL_B^{p-u},
\qquad
h(a^*)=\frac{(-1)^p}{2\binom{2p-1}{p}}H.
\tag{20}
$$

The normalization follows from the diagonal coefficient 1/2 of the primitive projector. For beta in P_j(T_B), use K_(0,j) of (8). Extracting the coefficient of L_A^p in h(a*)K_(0,j)(beta) gives

$$
\boxed{
\lambda_{p,j}L_B^{p-j}\beta,
\qquad
\lambda_{p,j}=
\frac{(3p-j-1)!(p+j-1)!}{2((2p-1)!)^2}>0.
}
\tag{21}
$$

One may use positivity in (13) alone; the closed formula follows from the finite Chu-Vandermonde identity

$$
{}_2F_1(-(p-j),p-j;1-2p;1)
=\frac{(1-3p+j)_{p-j}}{(1-2p)_{p-j}},
$$

whose denominators are nonzero throughout the terminating range. Thus the composite

$$
V^{S_A}\xrightarrow{\ M(a^*)\ }T_{2p}
\xrightarrow{\text{top coefficient on A}}T_p(T_B)
$$

is an isomorphism: the source lifts map diagonally, with nonzero coefficients (21), to the Lefschetz decomposition of T_p(T_B). This exhibits an actual square minor of size binom(2p-1,p) with a nonzero specialization.

## Transfer and limitation

The entries of M(a) are polynomials in the weights. Each nonzero rank minor at a* remains nonzero on a nonempty Zariski-open set. Intersecting with the distinct-weight locus remains nonempty because the weight space is irreducible. This is the only transfer used in (4), (5), and (18).

The rational-Vandermonde rectangle-mode subspace in the preceding note is a different, weight-dependent subspace. Its image independence has not been established by this argument. The new result obtains the binomial rank lower bound through an explicit block-invariant subspace at a collision specialization, and in fact supplies the larger exact-rank bound (4).

The earlier source `20261027-normal-boolean-coordinate-rank.md` studies a different actual normal operator with a constrained projection; the present theorem concerns the very same projected-power family appearing in the unresolved Vandermonde determinant. The source `20261027-primitive-square-coordinate-plane.md` concerns coordinate planes in the full primitive-square image, with unrestricted primitive coefficients. Neither result alone states the two-cluster kernel calculation above. No claim of improving unrelated operator bounds is made.

Finally, the full scalar c_p in det M(a)=c_p Delta(a)^kappa_p remains unresolved. The two-cluster specialization necessarily has a nonzero forced kernel when the sum (2) is positive, and a lower-rank nonzero minor does not decide the full determinant.

## Moment-map branch: retained boundary

The tentative moment profile from the rectangle-mode divided symmetrization is

$$
t_r(Y)=\frac{e_r(Y\sqcup Y)}{\binom{2p-2}{r}}.
$$

It comes from a square of a degree-(p-1) binary form. An abstract Hermite reciprocity isomorphism does not establish injectivity of the actual operator. In particular, Raicu--Sam--Weyman--Yang prove that the ideal of the square locus first has generators in degree p when the binary form has degree p-1; this is precisely a degree where a careless identification could conceal a kernel. Their Theorem 1.1 and Theorem 1.4 are in arXiv:2602.15175v2, https://arxiv.org/html/2602.15175v2. No application of those theorems to the actual mode action is asserted. The rank theorem above avoids this unresolved identification entirely.

## Further consequence

The [normal-order calculation](projected-power-normal-order.md) proves the uniform fraction bound $\operatorname{rank}M>d/3$ on a nonempty distinct-weight open, and proves that every first normal map at the split $p+(2p-1)$ is singular. The latter follows from the forced Vandermonde vanishing order and does not rule out higher-order rank recovery.

## Complete first-normal follow-up

The [first-normal theorem](projected-power-first-normal.md) computes the entire normal map at every admissible two-cluster point and its exact generic rank $R_{p;a,b}$. The [parity-transfer theorem](projected-power-parity-transfer.md) proves a strict improvement over the best of the unperturbed ranks in this note for every $p$. Every first normal map still has a nonzero kernel.

The moment profile in the historical paragraph above is now proved to be the exact actual rectangle operator by the [resultant calculation](projected-power-rectangle-operator.md). Its injectivity, rather than its identification, is the remaining obligation.
