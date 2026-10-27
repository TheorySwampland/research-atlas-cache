# Scalar Gram obstruction for the residual line pencil

Date: 2026-10-27. Status: proved obstruction to one proposed proof method. It neither constructs a pencil kernel nor disproves the four-coefficient levelness statement or RC.

This is a focused continuation of the [symplectic-line reduction](symplectic-line-pencil.md) in the present attempt. The [new base-block theorem](symplectic-line-base.md) makes the constant block generically injective for every $s\ge2$. The following argument shows why its successful scalar three-slot Gram criterion cannot be applied directly to the residual pencil, even after optimizing its Hermitian metrics.

No finite exterior instance, enumeration, or numerical matrix was used.

## Retained actual map

Use a symplectic space $W$ of dimension $6s+2$, $s\ge2$, and let $D=L_W^s$. Put

$$
\begin{aligned}
P&=(\Lambda^{2s}W/\mathbb C D)
\oplus(\Lambda^{2s-1}W)^{\oplus2}
\oplus\Lambda^{2s-2}W,\\
Z&=\Lambda^{2s-1}W
\oplus(\Lambda^{2s-2}W)^{\oplus2}
\oplus\Lambda^{2s-3}W,\\
T&=(\Lambda W/(D))_{4s}.
\end{aligned}
$$

Fix one actual base tuple on the proved open where $C:Z\to T$ is injective, and retain

$$
\bar T=T/CZ.
$$

The first coefficient layers range independently in the effective space

$$
\mathcal A=
(\Lambda^{2s}W/\mathbb C D)
\oplus\bigl(\Lambda^{2s+1}W/DW\bigr)^{\oplus2}
\oplus\bigl(\Lambda^{2s+2}W/D\Lambda^2W\bigr).
\tag{1}
$$

They act by the actual products followed by the same projection to $\bar T$. Denote that map by

$$
m:\mathcal A\otimes P\longrightarrow\bar T.
$$

Two independent layers $\theta_0,\theta_1\in\mathcal A$ define the pencil

$$
x\,m(\theta_0,-)+y\,m(\theta_1,-).
$$

Its common constant kernel is the kernel of

$$
u\longmapsto
\bigl(m(\theta_0,u),m(\theta_1,u)\bigr).
\tag{2}
$$

Its homogeneous degree-one polynomial kernel is the kernel of

$$
(u_0,u_1)\longmapsto
\bigl(
m(\theta_0,u_0),\,
m(\theta_0,u_1)+m(\theta_1,u_0),\,
m(\theta_1,u_1)
\bigr).
\tag{3}
$$

Both use the same $C$ and the same quotient. No source-dependent choice of $C$, and no arbitrary matrix-pencil replacement, is made.

## A metric-independent channel bound

Let a bilinear tensor be written as $M:A\otimes B\to T_0$. Suppose there are subspaces $B_0\subset B$ and $A_{\mathrm{null}}\subset A$ such that

$$
M(A_{\mathrm{null}},B_0)=0.
\tag{4}
$$

Let $a_0=\operatorname{codim}A_{\mathrm{null}}$, $b_0=\dim B_0$, and suppose $a_0>0$. For any Hermitian metrics for which the source Gram operator is

$$
G_B=I,
$$

one necessarily has

$$
\boxed{\quad
\|G_A\|_{\mathrm{op}}\ge \frac{b_0}{a_0}.
\quad}
\tag{5}
$$

Indeed, orthogonally project the tensor onto the source slot $B_0$. Its squared norm is $\operatorname{tr}(P_{B_0}G_B)=b_0$. Condition (4) places this projected tensor entirely in the coefficient support $A_{\mathrm{null}}^\perp$, which has dimension $a_0$. Orthogonal projections in different tensor slots commute, so

$$
b_0
\le \operatorname{tr}(P_{A_{\mathrm{null}}^\perp}G_A)
\le a_0\|G_A\|_{\mathrm{op}}.
$$

This argument permits arbitrary metrics, including metrics that do not make the originally displayed direct-sum decompositions orthogonal. If source Gram normalization is impossible because the tensor already has a universal source radical, the proposed injection criterion is unavailable for that reason instead.

The same normalization always gives the independent trace bound

$$
\boxed{\quad
\|G_{T_0}\|_{\mathrm{op}}
\ge \frac{\dim B}{\dim T_0}.
\quad}
\tag{6}
$$

It follows from equality of the total traces of all three Gram operators.

## Degree-one kernel test

Let

$$
P_0=\Lambda^{2s}W/\mathbb C D,
\qquad k=\dim P_0=\binom{6s+2}{2s}-1.
$$

In the tensor defining (3), take

$$
B_0=P_0\oplus P_0\subset P\oplus P.
$$

This source channel couples only to the first coefficient summand $P_0$ in each of $\theta_0,\theta_1$. Therefore the annihilating parameter subspace in (4) has codimension $2k$, while $\dim B_0=2k$. Formula (5) forces

$$
\boxed{\quad \alpha:=\|G_{\mathrm{coefficient}}\|_{\mathrm{op}}\ge1.\quad}
\tag{7}
$$

The target Gram norm is positive. Consequently

$$
\alpha+\beta<1
$$

is impossible for this residual degree-one tensor under every allowed metric normalization.

The successful base-block proof uses exactly that strict scalar inequality as its sufficient hypothesis. Thus it cannot be carried over to (3) by additional primitive rescaling, a different invariant metric, or a better estimate of the same scalar Gram norms. A new use of actual product structure or a genuinely stronger incidence inequality is required.

This conclusion remains valid if (1) contains coefficient directions made redundant by the projection to $\bar T$: retaining them gives the bound (7), and removing them can only decrease the effective coefficient-channel dimension.

## Common constant kernel test

Even the weaker goal (2) cannot be settled by the same scalar Gram criterion.

Set

$$
p=\dim P=\binom{6s+4}{2s}-1,\qquad
c=\dim Z=\binom{6s+4}{2s-1},
$$

$$
b=\dim T=
\binom{6s+2}{2s+2}-\binom{6s+2}{2s},\qquad
r=\dim\bar T=b-c.
$$

The base-block theorem gives $r>0$.

For (2), the source channel $P_0$ has dimension $k$ and couples to two coefficient copies of $P_0$, of total dimension $2k$. Thus (5) gives

$$
\alpha\ge\frac12.
\tag{8}
$$

The full source has dimension $p$, and the target $\bar T^{\oplus2}$ has dimension $2r$. By (6),

$$
\beta\ge \frac{p}{2r}.
\tag{9}
$$

The four-coefficient Euler formula gives the exact positive difference

$$
\boxed{
p-r=p+c-b
=
\frac{\binom{6s+3}{2s}}{2s+1}
+\binom{6s+3}{2s-2}-1
>0.
}
\tag{10}
$$

In particular,

$$
\boxed{\quad
\alpha+\beta
\ge \frac12+\frac{p}{2r}
=1+\frac{p-r}{2r}>1.
\quad}
\tag{11}
$$

Thus the same scalar criterion fails for the common constant kernel before the additional mixed equation in (3) is even considered.

The identity (10) is the original four-coefficient Euler characteristic on dimension $6s+4$, expressed through the line spaces. It is not a new numerical instance or an assumption about the actual ranks of the two residual layers.

## Scope and next obligation

The base block $C$ is proved generically injective. The [sixth-batch ordered Gram theorem](pencil-ordered-gram.md) now also proves injectivity of the full actual two-row common-kernel tensor and detects the entire noncritical source in every pencil direction. The independent degree-one branch remains open.

The obstruction above is to the sufficient inequality $\alpha+\beta<1$, not to injectivity of (2) or (3). Both residual maps may still be injective for generic actual coefficients. Their positive source-target dimension margins remain valid. There is no contradiction between those margins and (7)--(11): the exterior coefficient space is constrained, and one isolated even channel has as many degree-one source directions as effective coefficient directions.

The later ordered argument uses information discarded by this scalar estimate: the exact projection of a full coefficient kernel onto one block has codimension equal to the additional evaluation rank. It works with the actual shared base and does not change any inequality proved above. After that advance, only the independent critical-pair degree-one test remains; no complete degree-one pencil witness is claimed.

