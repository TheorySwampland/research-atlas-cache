# Generic surjectivity of weighted lowering in a stable degree range

Date: 2026-10-28 (Asia/Shanghai). Status: a direct general Boolean Lefschetz proof. No finite parameter enumeration or numerical rank is used.

## Statement

Let

$$
T_n=\mathbb C[z_1,\ldots,z_n]/(z_i^2),\qquad
f=\sum_{\ell=1}^n f_\ell,\qquad
P_j(T_n)=\ker(f:(T_n)_j\to(T_n)_{j-1}).
$$

Here $f_\ell$ deletes $z_\ell$ from a squarefree monomial containing it and vanishes otherwise; it is a linear lowering operator, not a derivation of the quotient algebra.

For $w\in\mathbb C^n$ set $f_w=\sum_\ell w_\ell f_\ell$. Since all lowering operators commute, $f_w$ restricts to

$$
f_w:P_j(T_n)\longrightarrow P_{j-1}(T_n).
$$

**Theorem.** If $j\ge1$ and $n\ge4j-2$, this restriction is surjective for generic $w$. A weight taking the two values one and zero on clusters of sizes $a,b\ge2j-1$ is already a surjective witness.

The case $j=1$ includes any partition with both blocks nonempty. Adding a constant to all weights does not change the map on $P_j$, so the same statement holds on the centered weight space.

## Proof

Partition the sites into $C,D$ with $|C|=a\ge2j-1$, $|D|=b\ge2j-1$. Write $L_C,L_D$ for raising and $f_C,f_D$ for lowering.

Fix $\alpha\in P_r(T_C)$, $\beta\in P_s(T_D)$, and set

$$
A=a-2r,\qquad B=b-2s.
$$

In their tensor product of Lefschetz strings, the total primitive vector at degree $r+s+t$ exists precisely when $0\le t\le\min(A,B)$. Normalize it as

$$
K_t(\alpha\beta)=\sum_{u=0}^t d_u L_C^uL_D^{t-u}\alpha\beta,
\qquad d_0=1.
$$

The lowering recurrence is

$$
d_{u+1}
=-\frac{(t-u)(B-t+u+1)}{(u+1)(A-u)}d_u.
$$

For $t\ge1$, $f_C K_t$ is total primitive, has degree $r+s+t-1$, and remains in the same separate-block string component. Its coefficient of $L_C^0L_D^{t-1}\alpha\beta$ is

$$
A d_1=-t(B-t+1).
$$

The primitive line in that degree is unique, so

$$
\boxed{f_C K_t(\alpha\beta)=-t(B-t+1)K_{t-1}(\alpha\beta).}
$$

The scalar is nonzero throughout the stated range.

Now take any primitive target summand in $P_{j-1}(T_n)$. It has $r+s\le j-1$ and parameter $t'=j-1-r-s$. The source parameter is $t=t'+1=j-r-s$. The bounds on the cluster sizes give

$$
A-t=a-j-r+s\ge j-1-r+s\ge2s\ge0,
$$

$$
B-t=b-j+r-s\ge j-1+r-s\ge2r\ge0.
$$

Thus the source primitive lift $K_t$ exists for every target primitive lift $K_{t-1}$. The displayed nonzero scalar proves surjectivity on every separate-block primitive summand, hence on their direct sum. This proves surjectivity for the witness $f_w=f_C$.

Matrix entries are linear in $w$. A nonzero maximal minor at this witness proves generic surjectivity. The distinct-weight locus meets the resulting nonempty open if distinct weights are desired.

## Consequence for the even projected-power first normal map

For even $p=2j$, the [first-normal calculation](projected-power-first-normal.md) at the split $p+(2p-1)$ identifies the only potentially nonzero block with a nonzero scalar multiple of

$$
\operatorname{id}_{P_j(T_A)}\otimes f_{w_B}:
P_j(T_A)\otimes P_j(T_B)
\longrightarrow
P_j(T_A)\otimes P_{j-1}(T_B).
$$

Here $|A|=2j$, $|B|=4j-1$. The theorem applies to $B$ because $4j-1\ge4j-2$.

Together with that separately proved identification and nonzero scalar, the generic normal rank is exactly

$$
R_{2j}
=
\left[\binom{2j}{j}-\binom{2j}{j-1}\right]
\left[\binom{4j-1}{j-1}-\binom{4j-1}{j-2}\right].
$$

The source subscript below zero denotes a zero binomial coefficient. The usual invertible-block Schur complement then gives a nonempty weight open with

$$
\operatorname{rank}M(a)\ge d-K_{2j}+R_{2j}.
$$

This application uses the actual normal-map derivation, including its nonzero scalar; representation type alone would not imply the rank claim. The [parity-transfer note](projected-power-parity-transfer.md) extends the strict rank gain to every $p$ and compares it with the best previous two-cluster bound.

## Fourth-batch follow-up

The [power version](weighted-lowering-power.md) proves that $f_w^k:P_j(T_n)\to P_{j-k}(T_n)$ is generically surjective for $n\ge4j-2k$, and supplies the exact rank for every two-valued weight without that inequality. The $k=2$ formula gives the simultaneous witness in the [odd second-normal theorem](projected-power-second-normal.md). No generic rank formula outside the proved stable range is asserted.
