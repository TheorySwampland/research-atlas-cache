# A sharp strong Lefschetz threshold for a primitive projected power

Date: 2026-10-28 (Asia/Shanghai). Status: proved by a uniform symbolic two-cluster witness. No finite parameter enumeration or numerical rank computation is used.

This extends the supercritical injection in [the all-order cluster reduction](projected-power-all-order-cluster.md). The primitive restriction of the Frobenius form is proved independently in [the primitive Frobenius note](projected-power-primitive-frobenius.md); ambient maximal rank alone does not give that restriction.

## 1. Statement and boundary

Let

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
L=\sum_i z_i,\qquad f=\sum_i\partial_{z_i},\qquad
P_a=\ker(f|_{(T_N)_a}),
$$

where deletion is linear on squarefree monomials. Let $a\ge1$ and $N\ge2a$. Write $\pi_a$ for coefficient-orthogonal primitive projection and put

$$
g(w)=\pi_a\left((\sum_iw_i z_i)^a\right).
$$

Call a homogeneous degree-$a$ element strong Lefschetz in degree $a$ if every multiplication map by each of its powers,

$$
g^k:(T_N)_r\longrightarrow(T_N)_{r+ka},
\qquad k\ge1,\quad r\ge0,
$$

has maximal rank. Maps to degrees beyond $N$ have zero target and cause no condition.

**Theorem.** If $N\ge3a-1$, the actual projected power $g(w)$ is strong Lefschetz in degree $a$ for generic weights. A single explicit two-cluster configuration witnesses all powers and degrees simultaneously. In particular,

$$
\boxed{
2r+ka\le N\ \Longrightarrow\ g(w)^k:(T_N)_r\to(T_N)_{r+ka}
\text{ is generically injective},
}
\tag{1}
$$

and the reverse inequality gives generic surjectivity.

The threshold is sharp within the nonzero primitive range: if $2a\le N\le3a-2$, no primitive element of degree $a$ is strong Lefschetz in this sense.

For the original critical problem $N=3a-1$, the theorem concerns the full Boolean homogeneous pieces. It gives a surjection $(T_N)_a\to(T_N)_{2a}$ with a nontrivial kernel. It does not show that this kernel misses $P_a$, which is the unresolved square restriction.

## 2. The actual two-cluster projected power

Split the variables into $A,B$ of sizes

$$
|A|=a,\qquad |B|=b=N-a\ge a,
$$

and take weights one on $A$, zero on $B$. The degree-$a$ primitive space in the product of the two symmetric Lefschetz strings is one-dimensional. Its nonzero vector is

$$
G=\sum_{u=0}^a c_uL_A^uL_B^{a-u},\qquad c_0=1,
$$

with primitive recurrence

$$
c_{u+1}
=-\frac{(a-u)(b-a+u+1)}{(u+1)(a-u)}c_u
=-\frac{b-a+u+1}{u+1}c_u.
$$

Set

$$
M=b-a+1=N-2a+1.
$$

Then

$$
\boxed{c_u=(-1)^u\binom{M+u-1}{u}
=(-1)^u h_u(1^M).}
\tag{2}
$$

Here $h_u(1^M)$ is the complete symmetric polynomial evaluated at $M$ ones, with $h_0=1$ and $h_u=0$ for $u<0$.

The actual projected power $\pi_a(L_A^a)$ is a nonzero scalar multiple of $G$. Indeed, both lie in the one-dimensional invariant primitive space, and the pairing of $L_A^a$ with $G$ is $c_a\|L_A^a\|^2\ne0$. Thus proving the assertion for $G$ proves it for the actual projected power at this weight configuration.

## 3. Every power has a positive binomial prefix

Only A-raising exponents at most $a$ can survive in $T_A$. The generating series of the coefficients in (2) agrees through that degree with

$$
\sum_{u\ge0}(-1)^uh_u(1^M)t^u=(1+t)^{-M}.
$$

Consequently, for every $k\ge1$, the coefficient of $L_A^uL_B^{ka-u}$ in $G^k$, whenever $0\le u\le a$, is

$$
\boxed{(-1)^u h_u(1^{kM}).}
\tag{3}
$$

Terms with impossible B-degree vanish in the Boolean algebra. Formula (3) is used only at surviving source and target string positions. It follows from the formal power-series identity $(1+t)^{-kM}$; no finite matrix is constructed.

## 4. A Schur minor on every separate primitive type

Fix primitive factors

$$
\alpha\in P_i(T_A),\qquad \beta\in P_j(T_B),
$$

and write

$$
A_0=a-2i,\qquad B_0=b-2j,\qquad t=r-i-j.
$$

Suppose the degree-$r$ part of this separate primitive type is nonzero and $2r+ka\le N$. Since $r\le(N-a)/2=b/2$, one has $t\le B_0$. Its source basis is therefore

$$
L_A^vL_B^{t-v}\alpha\beta,
\qquad 0\le v\le\min(A_0,t).
$$

Put

$$
\ell=\min(A_0,t)+1,\qquad
 d=\max(0,ka+t-B_0).
\tag{4}
$$

The available target A-indices run from $d$ to $A_0$, because $ka\ge a\ge A_0$. They contain the consecutive indices

$$
d,d+1,\ldots,d+\ell-1.
\tag{5}
$$

Here is the exact feasibility check. If $t\le A_0$, then

$$
(ka+t-B_0)-(A_0-t)=2r+ka-N\le0.
$$

If $t\ge A_0$, then $j-i\le r-a$, and hence

$$
ka+t-B_0=(k+1)a+r-N-i+j\le ka+2r-N\le0.
$$

Thus (5) holds in both cases.

In the rows (5) and the full source columns, the multiplication matrix has entries

$$
(-1)^{d+u-v}h_{d+u-v}(1^{kM}),
\qquad 0\le u,v<\ell.
$$

After multiplying rows and columns by signs, its determinant is

$$
\boxed{
\det\bigl[h_{d+u-v}(1^{kM})\bigr]_{u,v=0}^{\ell-1}
=s_{(d^\ell)}(1^{kM}).
}
\tag{6}
$$

This is the transposed Jacobi--Trudi determinant for the rectangular partition $(d^\ell)$. It is strictly positive when $\ell\le kM$; a tableau with row $i$ filled by $i$ already supplies a positive term. For $d=0$, the determinant is one.

All nonnegative indices required in (6) are at most $A_0\le a$; negative indices are interpreted as zero. Therefore they belong to the proven prefix (3), even for a large power $k$.

If $N\ge3a$, then $M\ge a+1$ and $\ell\le a+1\le kM$. At the remaining boundary $N=3a-1$, one has $M=a$. For $k=1$, the injection inequality forces $r\le a-1$, so $\ell\le r+1\le a=M$. For $k\ge2$, one has $kM\ge2a\ge a+1\ge\ell$. Thus (6) is nonzero throughout the stated range.

Multiplication by $G^k$ acts identically on the primitive multiplicity factor $P_i(T_A)\otimes P_j(T_B)$ and by the displayed string matrix. Different separate primitive types lie in independent direct summands. Consequently every source type is injected, proving (1) at the common two-cluster witness.

## 5. Surjectivity, simultaneous genericity, and sharpness

Boolean top-degree multiplication gives a perfect Frobenius pairing. The transpose of multiplication by $G^k:(T_N)_r\to(T_N)_{r+ka}$ is multiplication by the same element on

$$
(T_N)_{N-r-ka}\longrightarrow(T_N)_{N-r}.
$$

If $2r+ka\ge N$, this transposed map lies in the injection range already proved. Thus the original map is surjective.

For each fixed symbolic pair $N,a$, there are only finitely many nonzero degrees and powers. The two-cluster point satisfies every required maximal-rank condition at once. Their intersection is therefore a nonempty Zariski-open subset of the actual weight space, and also meets the distinct-weight open. This is an openness argument, not a parameter-instance enumeration.

For necessity, let $g\in P_a$ with $2a\le N\le3a-2$ and put

$$
r_0=N-2a+1.
$$

The primitive Lefschetz string has length $N-2a$, so

$$
L^{r_0}g=0.
$$

The source vector $L^{r_0}$ is nonzero, and

$$
2r_0+a=2N-3a+2\le N.
$$

Thus multiplication by $g$ has a nonzero kernel in a range in which maximal rank would require injection. No such primitive $g$ can be strong Lefschetz. This proves the sharp threshold.

## 6. Consequence and remaining critical intersection

At $N=3a$, the theorem gives an actual generic isomorphism

$$
\boxed{g:(T_{3a})_a\xrightarrow{\sim}(T_{3a})_{2a}.}
\tag{7}
$$

This strengthens the preceding injection restricted to $P_a$. It is complementary to, but does not by itself imply, the nondegeneracy of the form restricted to $P_a$; that primitive restriction is proved separately in [the primitive Frobenius note](projected-power-primitive-frobenius.md).

At $N=3a-1$, the generic full-space map $(T_N)_a\to(T_N)_{2a}$ is surjective and its kernel has dimension

$$
\binom{3a-1}{a}-\binom{3a-1}{a-1}
=\binom{3a-1}{a-1}=\dim P_a.
$$

Hence the original determinant problem is still the actual transversality of two equal-dimensional subspaces in $(T_N)_a$:

$$
\ker(\text{multiplication by }g)\cap P_a=0.
$$

The two-cluster witness proves ambient maximal rank but does not satisfy this additional primitive transversality. Nothing here determines the critical determinant scalar.

## Follow-up

The [eighth-batch forced-kernel theorem](projected-power-forced-kernel.md) removes the threshold for second and higher powers: all $L^cg^k$ with $k\ge2$ have generic maximal rank for every $N\ge2a$. For the first power, it determines the exact kernel forced by primitivity below the threshold, and more generally the kernel or image of each $L^cg$. These remain ambient statements; the critical primitive intersection is still open.
