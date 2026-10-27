# Ordered Gram incidence: complete constant detection and noncritical elimination

Date: 2026-10-28 (Asia/Shanghai).

Status: a general ordered two-block rank-stratum lemma and two complete actual-pencil theorems, for every $s\ge2$. The generic residual pencil has no common constant kernel in its full source, and every pencil member is injective on the full noncritical source. These close the common-constant-kernel branch and all polynomial kernels supported in the noncritical source. Any remaining degree-one kernel has an independent critical-even source pair. The full independent critical-pair problem remains open.

The actual base is shared by both equations throughout. No finite exterior instance, parameter enumeration, numerical rank certificate, or arbitrary-matrix replacement is used.

## 1. Ordered two-block Gram lemma

Let
$$
m=m_1\oplus m_2:
(A_1\oplus A_2)\otimes(B_1\oplus B_2)\longrightarrow T,
\qquad
m((a_1,a_2),(b_1,b_2))=m_1(a_1,b_1)+m_2(a_2,b_2).
\tag{1}
$$
Cross coefficient-source products vanish. The coefficient slots $A_1,A_2$ and the source slots $B_1,B_2$ are independent direct summands. Suppose the two actual tensors admit Hermitian metrics, with a common metric on $T$, such that
$$
G_{B_i}=I,\qquad G_{A_i}\le\alpha_i I,\qquad
G_{T,i}\le\beta_i I,\qquad i=1,2.
\tag{2}
$$
No general-matrix assumption is imposed.

Set
$$
\boxed{
\Theta=\max\{\alpha_1+\beta_1,\ \alpha_2+\beta_1+\beta_2\}.
}
\tag{3}
$$

**Lemma.** Every affine full evaluation-rank-$\rho$ source stratum has dimension at most $\Theta\rho$. In particular, if $\Theta<1$, a generic actual coefficient $(a_1,a_2)$ makes
$$
B_1\oplus B_2\longrightarrow T
$$
injective. Its closed bad-coefficient locus has codimension strictly greater than one.

### Exact projection of the coefficient kernel

Fix $b_2$, and write
$$
J_2=m_2(A_2,b_2),\qquad r_2=\dim J_2.
$$
On a smooth affine fiber in $b_1$ of constant full rank $\rho$, put
$$
J=m_1(A_1,b_1)+J_2,\qquad
K=\ker[A_1\oplus A_2\to T].
$$
The projection of $K$ to $A_1$ is exactly
$$
K_1^{\mathrm{pr}}
=\{a_1:m_1(a_1,b_1)\in J_2\}.
$$
Therefore
$$
\boxed{\operatorname{codim}_{A_1}K_1^{\mathrm{pr}}=\rho-r_2.}
\tag{4}
$$

A full coefficient-kernel vector extends locally as a kernel section because the full rank is constant. Differentiate such sections while $b_2$ remains fixed. For a source tangent direction $\dot b_1$, this gives
$$
m_1(K_1^{\mathrm{pr}},\dot b_1)\subset J.
\tag{5}
$$
The vanishing tensor component on coefficient kernel, source tangent and $J^\perp$, together with (2), yields
$$
\dim(\text{fiber in }B_1)
\le \alpha_1(\rho-r_2)+\beta_1\rho.
\tag{6}
$$

Separately, the standard rank-stratum tangent argument applied to $m_2$ gives
$$
\dim\{b_2:\operatorname{rank}m_2(-,b_2)=r_2\}
\le(\alpha_2+\beta_2)r_2.
\tag{7}
$$
The argument is valid on smooth strata; a finite algebraic refinement handles every rank locus.

Adding the fiber and base dimensions,
$$
\begin{aligned}
\dim Y_{\rho,r_2}
&\le(\alpha_1+\beta_1)\rho
  +(\alpha_2+\beta_2-\alpha_1)r_2\\
&\le
\max\{\alpha_1+\beta_1,\alpha_2+\beta_1+\beta_2\}\rho,
\end{aligned}
\tag{8}
$$
since $0\le r_2\le\rho$. Taking the finite union of $r_2$ strata proves the source dimension bound.

### Generic actual injection

For a fixed projective source of full evaluation rank $\rho$, vanishing imposes exactly $\rho$ linear conditions on the actual coefficient space. The rank stratum has projective dimension at most $\Theta\rho-1$. Its bad incidence therefore has codimension at least
$$
(1-\Theta)\rho+1.
\tag{9}
$$
Nonzero sources have $\rho\ge1$, because their source Gram is the identity. If $\Theta<1$, this codimension is strictly greater than one. Source projectivization is proper, so the full bad-coefficient locus is closed, and its complement is a nonempty open.

The improvement over a single maximum-Gram estimate is the exact projected-kernel codimension $\rho-r_2$, not a change to the coefficient family. In general the order of the blocks matters.

## 2. The full actual two-row constant-kernel tensor

Use the [established symplectic-line spaces](symplectic-line-pencil.md) on a symplectic $W$ of dimension $6s+2$, $s\ge2$, with $D=L^s$:
$$
P=(\Lambda^{2s}W/\mathbb C D)\oplus(\Lambda^{2s-1}W)^2
\oplus\Lambda^{2s-2}W,
$$
$$
Z=\Lambda^{2s-1}W\oplus(\Lambda^{2s-2}W)^2
\oplus\Lambda^{2s-3}W,\qquad
T=(\Lambda W/(D))_{4s}.
\tag{10}
$$

Let $C_\gamma:Z\to T$ be the actual base map and $F_{\theta_0},F_{\theta_1}:P\to T$ the two actual first layers. Their effective coefficient slots are exactly those in the [source-border](pencil-source-border.md) and [rank-profile](pencil-rank-profile.md) notes.

Consider the actual bilinear coefficient-source tensor
$$
\boxed{
\Xi_{\gamma,\theta_0,\theta_1}:
P\oplus Z^2\longrightarrow T^2,\qquad
(u,z_0,z_1)\longmapsto
(F_{\theta_0}u-C_\gamma z_0,\,
 F_{\theta_1}u-C_\gamma z_1).
}
\tag{11}
$$
The coefficient $\gamma$ is shared by both rows. Its components are not independently duplicated.

The three actual layers $\gamma,\theta_0,\theta_1$ are independent original coefficient coordinates. Thus (11) ranges over their full actual family.

**Theorem.** For every $s\ge2$, (11) is injective on a nonempty Zariski-open subset of the full actual coefficient space.

This includes injectivity of $C_\gamma$. On its injective open, set
$$
\bar T=T/C_\gamma Z,\qquad
A=\bar F_{\theta_0},\quad B=\bar F_{\theta_1}.
$$
Then the theorem is equivalent to
$$
\boxed{\ker A\cap\ker B=\{0\}\quad\text{in the full source }P.}
\tag{12}
$$

## 3. Dimensions and inherited actual channel metrics

Put
$$
K=\binom{6s+2}{2s},\quad k=K-1,\quad
u=\binom{6s+2}{2s-1},\quad
v=\binom{6s+2}{2s-2},\quad
w=\binom{6s+2}{2s-3},
$$
$$
b=\dim T=\frac{3s}{s+1}K,\qquad
p=\dim P=k+2u+v,\qquad c=\dim Z=u+2v+w.
\tag{13}
$$
Let the effective base coefficient dimensions be
$$
a_0=\binom{6s+2}{2s+1}-(6s+2),\quad
b_0=\binom{6s+2}{2s+2}-\binom{6s+2}{2},\quad
g_0=\binom{6s+2}{2s+3}-\binom{6s+2}{3}.
\tag{14}
$$

The [proved base channel balancing](symplectic-line-base.md) has source Gram $I$, coefficient Gram equal to its source/coefficient dimension ratio, and target Gram equal to its source dimension divided by $b$. In particular,
$$
u/a_0<1/4,\qquad v/b_0<1/4,\qquad w/g_0<1/4.
$$
The [critical-even tensor](critical-even-detection.md) on
$$
P_0=\Lambda^{2s}W/\mathbb C D
$$
has source Gram and coefficient Gram both $I$, with target Gram $(k/b)I$. All these are actual multiplication tensors with their proved primitive support.

We need slightly stronger elementary estimates for the two later base channels:
$$
\boxed{v/b_0<1/15,\qquad w/g_0\le11/144.}
\tag{15}
$$
For the first,
$$
\frac{\binom{6s+2}{2s+2}}{v}
=\frac{2(4s+3)(4s+1)}{s(2s-1)}
=16+\frac{48s+6}{s(2s-1)}>16.
$$
Since $v\ge\binom{6s+2}{2}$, subtraction of the effective coefficient quotient costs at most one in this ratio. Hence $b_0/v>15$.

For the second, with $N=6s+2\ge14$,
$$
\frac{\binom N3}{\binom N{2s+3}}
\le\frac{\binom N3}{\binom N5}
=\frac{20}{(N-3)(N-4)}\le\frac2{11}.
$$
The four successive binomial ratios from degree $2s-3$ to degree $2s+1$ are all at least two, and $\binom N{2s+3}\ge\binom N{2s+1}$. Thus
$$
g_0/w\ge(9/11)\,16=144/11.
$$
These scalar inequalities are valid for the entire range $s\ge2$.

## 4. Actual ordered block decomposition and normalization

Take the common target to be the orthogonal direct sum $T^2$, with the same invariant metric in both rows.

### First block

Its sources are:

- the critical first component $u_a\in P_0$ of $u$;
- the two first base-source components $(z_{0,a},z_{1,a})\in(\Lambda^{2s-1}W)^2$.

Its coefficients are:

- the two independent critical-even first-layer coefficients $\theta_{0,a},\theta_{1,a}$;
- the single shared odd base coefficient $\gamma_a\in\Lambda^{2s+1}W/(DW)$.

These slots are independent and have no products with source slots in the second block.

For the critical source, duplicating the coefficient into two independent rows gives source Gram $2I$. Choose the two coefficient metrics so that the tensor entries are scaled by $1/\sqrt2$ in orthonormal coefficient coordinates. The normalized source Gram is then $I$, the two coefficient Gram blocks are $\tfrac12 I$, and the target Gram in each row is $k/(2b)\,I$. This is an invertible choice of coefficient metric, not a restriction or replacement of its actual values.

For the shared base odd coefficient, its two source rows have source Gram $I$, its coefficient Gram is $2u/a_0<1/2$, and the target Gram in each row is $u/b$. The factor two on its coefficient Gram is essential.

The first actual block therefore satisfies
$$
\boxed{
\alpha_1=\frac12,\qquad
\beta_1=\frac{k/2+u}{b}.
}
\tag{16}
$$

### Second block

Its sources are all remaining source components of (11):

- the full noncritical source $(u_b,u_c,u_d)$;
- both rows of the two even base sources $z_b,z_c$;
- both rows of the last odd base source $z_d$.

Its coefficients are the corresponding two independent noncritical first layers and the remaining shared base coefficients. They are disjoint from the first block's coefficient slots.

For the noncritical source in the two independent first layers, use the same $1/\sqrt2$ normalization as above. Its coefficient Gram is bounded by
$$
\frac12\max(u/a_0,v/b_0)<\frac18.
$$
For the two-row shared even and last-odd base channels, the coefficient bounds are $2v/b_0$ and $2w/g_0$. Consequently
$$
\boxed{
\alpha_2=
\max\left\{\tfrac12\max(u/a_0,v/b_0),\,2v/b_0,\,2w/g_0\right\}
\le\frac{11}{72}<\frac14.
}
\tag{17}
$$
The independent source and coefficient slots eliminate all cross Gram terms.

The sum of both target Gram bounds is exactly the source/target dimension ratio:
$$
\boxed{
\beta_1+\beta_2
=\frac{p+2c}{2b}.
}
\tag{18}
$$
Equivalently, the second block contributes
$$
\beta_2=\frac{(2u+v)/2+2v+w}{b}.
$$

The common source $u$ in the two rows is retained; the two base sources $z_0,z_1$ are independent; the shared coefficient $\gamma$ is retained. Equations (16)--(18) account for these three different repetition patterns explicitly.

## 5. Both ordered thresholds are strictly below one

For the first threshold,
$$
b-k-2u
=
\frac{4s^2-2s-3}{(s+1)(4s+3)}K+1>0.
\tag{19}
$$
The numerator becomes $4z^2+14z+9$ after $s=z+2$. Therefore
$$
\alpha_1+\beta_1
=\frac12+\frac{k/2+u}{b}<1.
\tag{20}
$$

For the second threshold, the exact scalar identity is
$$
\boxed{
\frac34-\frac{p+2c}{2b}
=
\frac{5s^2-3s-5}{2s(4s+5)(4s+3)}
+\frac1{2b}>0.
}
\tag{21}
$$
Its numerator becomes $5z^2+17z+9$ after $s=z+2$. Equations (17)--(18) give
$$
\alpha_2+\beta_1+\beta_2
<\frac{11}{72}+\frac34
=\frac{65}{72}<1.
\tag{22}
$$

Both quantities in the ordered lemma are strictly below one. The actual full tensor (11) therefore has a nonempty generic injection open, proving the theorem.

A uniform quantitative version is also available. Since
$$
\beta_1=\frac{(s+1)(8s+3)}{6s(4s+3)}-\frac1{2b},
$$
the identity
$$
\frac{19}{44}-\frac{(s+1)(8s+3)}{6s(4s+3)}
=\frac{(s-2)(52s+33)}{132s(4s+3)}\ge0
$$
gives
$$
\alpha_1+\beta_1<\frac{41}{44}.
$$
The other ordered threshold is below $65/72<41/44$. Therefore the actual full tensor has
$$
\boxed{\Theta<\frac{41}{44}.}
\tag{22a}
$$

On the base-injection open, a kernel source $(u,z_0,z_1)\ne0$ necessarily has $u\ne0$. The independent first-layer coefficient slots give coefficient-evaluation image $J_u^2$, where
$$
\dim J_u\ge\mathcal R_s
=\frac{4^{s-1}}s\operatorname{Cat}_{s+2}
$$
by the [already proved full-source floor](pencil-source-border.md). Thus the full coefficient-evaluation rank for this kernel source is at least $2\mathcal R_s$. The incidence bound (9) consequently gives
$$
\boxed{
\operatorname{codim}(\text{actual common-kernel bad locus on the base open})
>\frac{3}{22}\mathcal R_s+1.
}
\tag{22b}
$$
This is a codimension statement in the actual triple parameter space restricted to the base-injection open. The rank floor is used without a new finite-instance calculation.

This proof bypasses the [earlier scalar Gram obstruction](line-pencil-gram-obstruction.md) by an exact rank-fiber estimate. It does not assert that the single scalar maximum-Gram sum has become less than one.

## 6. Fixed generic base and original coefficient space

The bad locus of (11) is a closed maximal-minor locus in
$$
\mathcal B\oplus\mathcal A\oplus\mathcal A.
$$
Its complement is a nonempty open. In particular, there is a maximal minor
$$
f(\gamma,\theta_0,\theta_1)
$$
which is not the zero polynomial.

Expand $f$ in the two first-layer coefficient variables. The base values for which not all of its coefficient polynomials vanish form a nonempty Zariski-open subset $\mathcal B^\circ$. For every fixed $\gamma\in\mathcal B^\circ$, the polynomial $f(\gamma,-,-)$ is nonzero, so the good pairs of actual first layers contain a nonempty open in $\mathcal A^2$. Such a base is automatically injective: a base kernel would give a kernel in (11) for every pair.

Thus the quantifier is precise:
$$
\boxed{
\text{For every fixed base }\gamma\text{ in a nonempty base open, generic actual }
(\theta_0,\theta_1)\text{ satisfy (12).}
}
\tag{23}
$$
No assertion is made for every base merely known to be injective.

The original four coefficients on the full symplectic space have independent base and first-layer components. Their projection onto the effective parameter space above is surjective. Pulling back the open preserves its nonemptiness, and it can be intersected with the inherited original top-injection open. The omitted two-plane coefficient components remain free.

## 7. The entire actual pencil detects the full noncritical source

Let
$$
P_1=(\Lambda^{2s-1}W)^2\oplus\Lambda^{2s-2}W,\qquad
p_1=\dim P_1=2u+v.
$$

**Second theorem.** On a nonempty open of the same actual coefficient triple space, with the same base $C_\gamma$, one has
$$
\boxed{
\ker(\lambda A+\mu B)\cap P_1=\{0\}
\quad\text{for every }[\lambda:\mu]\in\mathbb P^1.
}
\tag{24}
$$
No primitive-degree or border-rank restriction is imposed on $P_1$.

### One actual layer: ordered joint injection

For one first layer consider
$$
\Upsilon_{\gamma,\theta}:Z\oplus P_1\longrightarrow T,
\qquad (z,w)\longmapsto C_\gamma z+F_\theta w.
\tag{25}
$$
Its coefficient and source slots have the following ordered decomposition.

The first block consists of three copies of the odd-source channel of dimensions $u,a_0$:

- the base pair $(\gamma_a,z_a)$;
- the first-layer pair $(\theta_b,w_b)$;
- the first-layer pair $(\theta_c,w_c)$.

All three coefficients are independent. Its bounds are
$$
\alpha_1'=u/a_0<1/4,\qquad
\beta_1'=3u/b=\frac{2(s+1)}{4s+3}\le\frac6{11}.
$$
The last inequality follows from
$$
\frac6{11}-\frac{2(s+1)}{4s+3}
=\frac{2(s-2)}{11(4s+3)}\ge0.
$$
Thus the first ordered threshold is less than $35/44<1$.

The second block consists of the three even-source channels
$$
(\gamma_b,z_b),\quad(\gamma_c,z_c),\quad(\theta_d,w_d)
$$
of dimensions $v,b_0$, and the last odd base channel $(\gamma_d,z_d)$ of dimensions $w,g_0$. Its coefficient bound is
$$
\alpha_2'=\max(v/b_0,w/g_0)\le11/144.
$$
The total target Gram is
$$
\beta_1'+\beta_2'
=\frac{c+p_1}{b}.
$$
The exact ratios already established for the base and noncritical source give
$$
\frac cb<\frac38,\qquad
\frac{p_1}{b}
=\frac{10s+7}{6(4s+3)}<\frac5{12}.
$$
Consequently the second ordered threshold satisfies
$$
\alpha_2'+\beta_1'+\beta_2'
<\frac{11}{144}+\frac{19}{24}
=\frac{125}{144}<1.
\tag{26}
$$

The ordered lemma proves that (25) is injective on a nonempty open of the actual $(\gamma,\theta)$ space, and its closed bad locus has codimension strictly greater than one. The unused critical coefficient slot of $\theta$ remains free.

This proves injection of the actual base and detection of the entire noncritical source modulo that same base image simultaneously.

### Every direction, with a shared fixed base

For fixed $[\lambda:\mu]$, the map
$$
(\gamma,\theta_0,\theta_1)\longmapsto
(\gamma,\lambda\theta_0+\mu\theta_1)
$$
is surjective onto the active joint coefficient space of (25). The inverse image of its bad locus therefore has the same codimension. The condition depends only on the projective direction, because rescaling the first layer scales the $P_1$ columns of (25) and does not change its rank.

Allowing $[\lambda:\mu]$ to vary adds only one parameter dimension. The strict codimension greater than one therefore leaves a proper closed bad locus after incidence projection and closure. This proves (24).

Intersect this open with the first theorem's open. Both are nonempty opens of the same irreducible actual triple space, so their intersection is nonempty. The base remains the same in all statements. As in Section 6, projection of this combined open gives a nonempty open of fixed base values over which the good first-layer pairs form a nonempty open.

## 8. Exact elimination of the noncritical source

Let $r=\dim\bar T=b-c$. Equation (24) gives an actual short exact sequence of vector bundles on the symplectic projective line:
$$
0\longrightarrow P_1\otimes\mathcal O
\xrightarrow{xA|_{P_1}+yB|_{P_1}}
\bar T\otimes\mathcal O(1)
\longrightarrow\mathcal Q\longrightarrow0.
\tag{27}
$$
Pointwise injection ensures that the cokernel is locally free. Its invariants are
$$
\operatorname{rk}\mathcal Q=r-p_1,\qquad
\deg\mathcal Q=r.
$$
In particular the rank is positive, since $(c+p_1)/b<19/24$.

The remaining critical coefficients induce the actual map
$$
P_0\otimes\mathcal O\longrightarrow\mathcal Q.
\tag{28}
$$
Projection to $P_0$ identifies its kernel sheaf canonically with the kernel sheaf of the full residual pencil. Indeed, the noncritical injection in (27) makes the noncritical lift of a critical kernel section unique, locally and hence globally. The quotient bundle is determined by the same base and the same noncritical first layers; no independent generic bundle map is substituted in (28).

After twisting by $\mathcal O(1)$, the exact remaining degree-one test is
$$
\boxed{
P_0\otimes H^0(\mathcal O(1))
\longrightarrow H^0(\mathcal Q(1))
\quad\text{injective}.
}
\tag{29}
$$
Here the source has dimension $2k$, and (27), together with $H^1(\mathcal O(1))=0$, gives
$$
h^0(\mathcal Q(1))=3r-2p_1.
$$
The target-minus-source dimension is the already proved positive line margin $3r-2p$. Its positivity is not a rank proof for (29).

No polynomial kernel vector of any degree can have all coefficients in $P_1$, because (24) would make its value zero at every nonzero polynomial parameter. Equivalently, projection of the full polynomial kernel module to its critical $P_0$ component is injective.

## 9. Precise remaining degree-one branch

A proportional homogeneous degree-one source pair
$$
(u_0,u_1)=(\lambda u,\mu u)
$$
solves
$$
Au_0=0,\qquad Au_1+Bu_0=0,\qquad Bu_1=0
$$
if and only if $Au=Bu=0$. The first theorem excludes every such nonzero pair, without a source border-rank or rank-profile restriction.

A remaining nonzero degree-one kernel must therefore have independent source coefficients $u_0,u_1$. Its entire projective source line is evaluated by the polynomial kernel section. By (24), this line is disjoint from $\mathbb P(P_1)$. Consequently
$$
\boxed{
\operatorname{rank}\bigl(
\langle u_0,u_1\rangle\longrightarrow P_0
\bigr)=2.
}
\tag{30}
$$
Thus the two critical-even source coefficients must themselves be linearly independent.

The full Toeplitz critical channel still has as many effective coefficient directions as degree-one critical source directions. Its earlier scalar Gram obstruction is unchanged. Neither theorem proves injection of (29), four-coefficient levelness, or a new complete RC range.

The preceding border-rank and rank-profile restrictions on common constant kernels are superseded by their complete vanishing. The preceding three-coordinate noncritical subspace theorem is strengthened to the entire $P_1$ in every pencil direction. Independent critical-plane constraints from earlier notes remain relevant to the exact residual problem (29).

## Follow-up

The [seventh-batch top primitive reduction](pencil-top-primitive.md) strengthens the pointwise subspace injection from $P_1$ to $P_1\oplus(L\Lambda^{2s-2}W/\mathbb CD)$, with no source-complexity restriction. The residual source is then the single irreducible $P_L^{2s}W$. The quotient in the present note remains useful because it keeps the full critical coefficient pair independent; the smaller new quotient keeps only the primitive two-form slots independent.
