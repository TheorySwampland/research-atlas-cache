# Actual pencil detection of prescribed top spaces and the raw kernel core

Date: 2026-10-28 (Asia/Shanghai).

**Status.** A new general actual-quotient theorem is proved for every $s\ge2$. After fixing an arbitrary primitive two-form coefficient pair and a prescribed sufficiently small subspace of the top primitive source, the remaining actual coefficients generically make the entire pencil injective on that subspace together with all previously eliminated lower and noncritical sources. The same base is retained for every pencil direction.

The admissible dimension bound is explicit and grows exponentially in $s$. In particular, it contains the full $(2s+1)$-dimensional coefficient span of the raw kernel covariant $\kappa_s(x\eta_0+y\eta_1)$. Thus the actual quotient detects the entire distinguished raw kernel core, including all of its osculating vectors. This is stronger than detecting only its pointwise kernel line.

The same incidence estimate applies to fixed closed source cones. It excludes a growing secant cone of the global kernel-covariant image, with a nontrivial uniform conclusion for $s\ge4$. This last assertion is a nonlinear source-complexity exclusion and does not form a quotient bundle.

The full degree-one kernel theorem is not proved. The additional quotient constructed below depends on the primitive two-form pair as well as the other coefficients; no independence of that pair from the new quotient is asserted.

**Dependencies.** The [top primitive reduction](pencil-top-primitive.md) supplies the actual spaces, primitive support and balanced truncated channels. The [ordered Gram theorem](pencil-ordered-gram.md) supplies the underlying two-block tangent argument. The [critical-even theorem](critical-even-detection.md) supplies the Darboux construction, which is strengthened here by retaining all independent weight sectors. The [exact kernel covariant](pencil-kernel-covariant.md) supplies the raw minimal degree $2s$. No new external theorem is imported, and no finite parameter instance or numerical rank calculation is used.

## 1. Actual family and the dimension threshold

Let $W$ be symplectic of dimension $N=6s+2$, with Lefschetz form $L$ and $D=L^s$. Retain
$$
P=P_0\oplus P_1,
\qquad P_0=\Lambda^{2s}W/\mathbb CD,
\qquad P_1=(\Lambda^{2s-1}W)^2\oplus\Lambda^{2s-2}W,
$$
$$
Z=\Lambda^{2s-1}W\oplus(\Lambda^{2s-2}W)^2\oplus\Lambda^{2s-3}W,
\qquad T=(\Lambda W/(D))_{4s}.
\tag{1}
$$
Put
$$
V_< = L\Lambda^{2s-2}W/\mathbb CD,
\qquad H=P_1\oplus V_<,
\qquad X=P_L^{2s}W,
\qquad E=P_L^2W.
\tag{2}
$$
Thus $P=H\oplus X$. The actual shared base is $C_\gamma:Z\to T$. Split the critical component of each actual first coefficient layer as
$$
\theta_{\ell,a}=L^{s-1}\eta_\ell+\theta_{\ell,>},
\qquad \eta_\ell\in E,
\qquad
\theta_{\ell,>}\in A_>
=\bigoplus_{j=2}^{s}L^{s-j}P_L^{2j}W,
\quad \ell=0,1.
\tag{3}
$$
The other first-layer slots and the shared base slots remain the original independent coefficient coordinates. In particular $\theta_{\ell,>}$ is not replaced by an arbitrary matrix.

Define
$$
\boxed{R_s=\binom{2s}{s-1}\operatorname{Cat}_{s+2},}
\tag{4}
$$
$$
\boxed{
\delta_s=
\min\left\{
\frac{8s+5}{12(4s+3)},
\frac{14s^2+133s+105}{15(4s+3)(4s+5)}
\right\},
\qquad M_s=\lfloor\delta_s R_s\rfloor.
}
\tag{5}
$$

**Theorem 1 (prescribed top spaces).** Fix any pair $(\eta_0,\eta_1)\in E^2$ and any subspace $U\subset X$ with
$$
\dim U\le M_s.
\tag{6}
$$
Then a nonempty Zariski-open set of the remaining actual coefficient parameters satisfies
$$
\boxed{
Z\oplus(H\oplus U)\longrightarrow T,
\qquad
(z,h+u)\longmapsto C_\gamma z+
F_{\lambda\theta_0+\mu\theta_1}(h+u)
\quad\text{injective}
}
\tag{7}
$$
for every $[\lambda:\mu]\in\mathbb P^1$.

Consequently $C_\gamma$ is injective. Writing $\bar T=T/C_\gamma Z$, $A=\bar F_{\theta_0}$ and $B=\bar F_{\theta_1}$, the same statement gives
$$
\boxed{\ker(\lambda A+\mu B)\cap(H\oplus U)=0
\quad\text{for every }[\lambda:\mu].}
\tag{8}
$$
There is also a nonempty open of fixed base values over which generic remaining first-layer pairs have this property. That base open may depend on the fixed $\eta$ pair and on $U$. There is no assertion uniform over every possible choice of $U$.

The proof first treats one direction with its fixed two-form coefficient as an inhomogeneous term in a linear coefficient-incidence problem. An affine version of the ordered rank-stratum estimate handles the shared higher-critical coefficients acting simultaneously on $V_<$ and $U$.

## 2. A stronger top-source evaluation floor

For every $a\in P_0$ whose projection to $X$ is nonzero,
$$
\boxed{
\operatorname{rank}\bigl[A_>\to T,\ \alpha\mapsto[\alpha a]\bigr]
\ge R_s.
}
\tag{9}
$$
Only the coefficient summand $P_L^{2s}W\subset A_>$ is needed for the bound.

First use the highest source $a_*=e_1\cdots e_{2s}$ in a Darboux basis. Let $W'$ be the symplectic complement of the first $2s$ complete Darboux planes; its symplectic rank is $s+1$. For every subset
$$
J\subset\{1,\ldots,2s\},\qquad |J|=s-1,
$$
consider the actual coefficient subspace
$$
f_J P_L^{s+1}(W')\subset P_L^{2s}W.
\tag{10}
$$
Multiplication by $a_*$, followed by the actual quotient to $T$, is a nonzero $\operatorname{Sp}(W')$-equivariant map on this irreducible subspace. Nonvanishing follows by taking an isotropic highest monomial in $P_L^{s+1}(W')$: the product has $s-1$ full Darboux pairs and $2s+2$ singleton factors, and is a nonzero multiple of its surviving $L^{s-1}P_L^{2s+2}$ component. Hence the map is injective on (10).

Its dimension is
$$
\dim P_L^{s+1}(W')
=\binom{2s+2}{s+1}-\binom{2s+2}{s-1}
=\operatorname{Cat}_{s+2}.
\tag{11}
$$
The images for distinct $J$ are independent. Indeed, under the torus scaling the first $2s$ Darboux planes, their weights have coordinate zero precisely at $J$ and coordinate one at its complement. These torus characters are distinct, while the $W'$ factor contributes no weight on those planes. Retaining all $\binom{2s}{s-1}$ choices proves (9) at $a_*$.

For general $a$ with nonzero top projection, a generic symplectic translate has a nonzero coefficient at the highest line of $X$. A strictly dominant cocharacter degenerates its projective class to $[a_*]$: the top fundamental highest weight dominates every lower primitive highest weight in $P_0$. The coefficient space $A_>$ and the target are symplectic modules, so the evaluation rank is constant along the orbit and cannot increase at the limit. This proves (9).

The coefficient spaces in (10) themselves have distinct torus weights, so the construction also shows $R_s\le\dim X$. This observation will ensure that the subsequent quotient retains positive rank.

## 3. Affine fibers in the ordered rank estimate

We record the precise variation of the prior ordered lemma needed here. Suppose actual tensors
$$
m_i:A_i\otimes B_i\to T,\qquad i=1,2,
$$
have source Grams $I$, coefficient Grams bounded by $\alpha_i I$, and target Grams bounded by $\beta_i I$. Let $Q$ be a parameter space, and let
$$
N_x:A_1\to T\qquad(x\in Q)
$$
be a family of linear maps. Consider coefficient evaluation at a source $(x,b_1,b_2)$:
$$
\mathcal M_{x,b_1,b_2}(a_1,a_2)
=N_x(a_1)+m_1(a_1,b_1)+m_2(a_2,b_2).
\tag{12}
$$
For each fixed $x$, every affine rank-$\rho$ source stratum in $B_1\oplus B_2$ has dimension at most
$$
\boxed{
\Theta\rho,
\qquad
\Theta=\max\{\alpha_1+\beta_1,
\alpha_2+\beta_1+\beta_2\}.
}
\tag{13}
$$
Thus allowing $x$ to vary in a $d$-dimensional algebraic family adds at most $d$ to this bound.

To prove this, fix $x$ and $b_2$, put $J_2=m_2(A_2,b_2)$ and $r_2=\dim J_2$, and work on a smooth constant-rank fiber in $b_1$. Let $J$ and $K$ be the image and kernel of (12). The projection of $K$ to $A_1$ is exactly
$$
K_1^{\rm pr}
=\{a_1:(N_x+m_1(-,b_1))(a_1)\in J_2\}.
$$
Therefore
$$
\operatorname{codim}_{A_1}K_1^{\rm pr}=\rho-r_2.
\tag{14}
$$
Differentiating local sections of the full coefficient kernel along a $b_1$ tangent direction gives
$$
m_1(K_1^{\rm pr},\dot b_1)\subset J.
\tag{15}
$$
The affine offset $N_x$ has no derivative in that direction. The same three-slot norm estimate as in the ordered lemma gives the fiber bound
$$
\dim(\text{$b_1$ fiber})
\le\alpha_1(\rho-r_2)+\beta_1\rho.
\tag{16}
$$
The independent $b_2$ rank stratum has dimension at most $(\alpha_2+\beta_2)r_2$. Addition, and $0\le r_2\le\rho$, give (13). A finite smooth algebraic refinement handles all rank loci. No randomness or arbitrary-matrix replacement occurs in this argument.

An additional fixed term in the desired output equation does not affect these rank estimates. For fixed source, an inhomogeneous equation in the coefficient variables has either no solution or an affine solution space of codimension exactly its coefficient-evaluation rank.

## 4. Apply the affine estimate to the actual channels

Use the dimension notation
$$
K=\binom N{2s},\quad u=\binom N{2s-1},\quad
v=\binom N{2s-2},\quad w=\binom N{2s-3},
\quad b=\dim T=\frac{3s}{s+1}K.
$$
The effective base coefficient dimensions are
$$
a_0=\binom N{2s+1}-N,\quad
b_0=\binom N{2s+2}-\binom N2,\quad
g_0=\binom N{2s+3}-\binom N3.
\tag{17}
$$
For one pencil direction, fix its two-form coefficient $\eta$ and consider
$$
C_\gamma z+F_\theta(h+x),\qquad h\in H,\ x\in U.
\tag{18}
$$
The fixed term is $L^{s-1}\pi(\eta x)$. It vanishes on $H$. All the other coefficient coordinates remain free.

Use the exact ordered blocks from the top primitive theorem. The first source block contains $V_<$ and the three odd channels of dimension $u$; its coefficient block contains the higher critical coefficient and the three corresponding odd coefficient slots. The second block contains the three even source channels of dimension $v$ and the last odd base source of dimension $w$. Their coefficient slots are disjoint from the first block.

At fixed $x$, its higher-critical product is the offset
$$
N_x(\theta_>)=[\theta_>x]
$$
in the first coefficient block only. Thus (12) applies without changing the actual coefficients which already act on $V_<$. This is the point at which treating $U$ as an extra freely independent tensor channel would have been incorrect.

The established balancing gives
$$
\alpha_1<\frac14,
\qquad
\beta_1=\frac{3u+v-1}{b}
=\frac{14s+11}{6(4s+3)}-\frac1b,
$$
$$
\alpha_2=\max\{v/b_0,w/g_0\},
\qquad
\beta_1+\beta_2
=\frac{3u+4v+w-1}{b}
=\frac{7(s+1)(2s+1)}{(4s+3)(4s+5)}-\frac1b.
\tag{19}
$$
We sharpen the earlier harmless upper bound on $\alpha_2$ to
$$
\boxed{\alpha_2<1/15.}
\tag{20}
$$
The inequality $v/b_0<1/15$ is already proved. For the other ratio, pair the six consecutive binomial factors to obtain
$$
\frac{\binom N{2s+3}}{w}
=\frac{(4s+5)(4s)}{(2s-2)(2s+3)}
\frac{(4s+4)(4s+1)}{(2s-1)(2s+2)}
\frac{(4s+3)(4s+2)}{(2s)(2s+1)}>64.
\tag{21}
$$
Each displayed factor is greater than four. Since $7\le2s+3\le N/2$ and $N\ge14$,
$$
\frac{\binom N3}{\binom N{2s+3}}
\le\frac{\binom N3}{\binom N7}
=\frac{840}{(N-3)(N-4)(N-5)(N-6)}
\le\frac7{66}.
$$
It follows that $g_0/w>64\cdot59/66=1888/33>15$, proving (20).

Equations (19)--(20) imply
$$
\boxed{\Theta<1-\delta_s}
\tag{22}
$$
for $\delta_s$ in (5). Indeed, the two complementary upper bounds are precisely
$$
\frac34-\frac{14s+11}{6(4s+3)}
=\frac{8s+5}{12(4s+3)},
$$
$$
\frac{14}{15}-
\frac{7(s+1)(2s+1)}{(4s+3)(4s+5)}
=\frac{14s^2+133s+105}{15(4s+3)(4s+5)}.
$$

## 5. Same-base incidence for the whole actual pencil

Let $d=\dim U$. On the sources in (18) with $x\ne0$, the rank-$\rho$ stratum in $Z\oplus H\oplus U$ has affine dimension at most
$$
\Theta\rho+d
\tag{23}
$$
by Section 3. Its coefficient-evaluation rank is at least $R_s$: restricting the free coefficients to $A_>$ gives multiplication by $x+v_<$, whose top projection is $x\ne0$, so (9) applies.

Projectivizing the source subtracts one dimension. At each fixed projective source, equation (18) is an inhomogeneous linear condition in the remaining coefficient variables, of codimension $\rho$ when consistent. Therefore the bad coefficient incidence has codimension at least
$$
(1-\Theta)\rho-d+1
>\delta_s R_s-d+1.
\tag{24}
$$
If $d\le M_s$, this is strictly greater than one. For sources with $x=0$, the previous ordered theorem already gives codimension strictly greater than one; alternatively (23) with $d=0$ gives the same conclusion directly.

For fixed $[\lambda:\mu]$, the map from the two remaining first-layer parameter tuples to their combination $\lambda\theta_0+\mu\theta_1$ is surjective. The base $\gamma$ is unchanged. Its two-form component is the already fixed $\lambda\eta_0+\mu\eta_1$, and hence the fixed inhomogeneous term in (18) is permitted. Thus the preceding codimension bound holds for every direction.

Allowing the projective direction to vary costs one dimension. The strict codimension in (24) leaves a proper bad locus. Projection over the projective direction and the projectivized full source is proper, so the complete bad locus is closed. Its complement is a nonempty Zariski open, proving Theorem 1.

For completeness, the assertion about a fixed generic base follows by projecting this nonempty open in the product of base and remaining first-layer parameters. Equivalently, expand a nonzero defining minor in the first-layer variables; the base values where its coefficient polynomials do not all vanish form a nonempty base open. The same base is used throughout every pencil direction. Neither the base nor its image is selected separately for a source or a direction.

## 6. The threshold contains the entire raw kernel core

The following elementary estimates hold throughout $s\ge2$:
$$
\boxed{\delta_s>\frac1{3(s+1)},\qquad
R_s>6(s+1)^2.}
\tag{25}
$$
For the first, subtract $1/[3(s+1)]$ from each term in (5). After positive denominators are removed, the numerators are respectively
$$
8s^2-3s-7,
\qquad 14s^3+67s^2+78s+30.
$$
The first becomes $8t^2+29t+19$ at $s=t+2$, and the second has positive coefficients.

For the second, binomial unimodality gives $\binom{2s}{s-1}\ge2s$. Also $\operatorname{Cat}_{s+2}\ge7s$: start with $\operatorname{Cat}_4=14$ and use the Catalan ratio $(4s+10)/(s+4)>1+1/s$ for $s\ge2$. Hence $R_s\ge14s^2$, while
$$
14s^2-6(s+1)^2=8s^2-12s-6>0
$$
for $s\ge2$. This proves (25), and in particular
$$
\delta_sR_s>2s+2.
\tag{26}
$$

Now fix a generic primitive two-form pair in the open of the exact covariant theorem, and expand
$$
\kappa_s(x\eta_0+y\eta_1)
=\sum_{i=0}^{2s}x^{2s-i}y^i k_i.
\tag{27}
$$
Its coefficient span
$$
U_\kappa=\operatorname{span}\{k_0,\ldots,k_{2s}\}\subset X
\tag{28}
$$
has dimension exactly $2s+1$, as proved next. Equations (6) and (26) therefore apply.

**Theorem 2 (actual detection of the raw core).** For a generic actual full coefficient triple, with the same shared base,
$$
\boxed{\ker(\lambda A+\mu B)\cap(H\oplus U_\kappa)=0
\quad\text{for every }[\lambda:\mu].}
\tag{29}
$$
More precisely, for every fixed pair in the raw covariant open, a nonempty open of remaining actual coefficients has (29). The construction of $U_\kappa$ is algebraic on that open, so these open conditions also define a nonempty open in the combined actual parameter family.

The admissible fixed-space threshold is substantially larger than the core dimension. Stirling's formula gives
$$
R_s\sim\frac{16}{\pi}\frac{16^s}{s^2},
\qquad \delta_s\longrightarrow\frac7{120},
\qquad
M_s\sim\frac{14}{15\pi}\frac{16^s}{s^2}.
\tag{30}
$$
Thus prescribed collections of raw core or jet vectors can also be included when the dimension of their total fixed span is at most $M_s$. This is a statement for each prescribed span, not simultaneous detection of all subspaces of that dimension.

## 7. The raw covariant is a rational normal kernel curve

Here is an elementary consequence of a minimal linear-pencil kernel which also identifies the full core in (28). Let a linear pencil $xR_0+yR_1$ have no nonzero polynomial kernel of degree below $d$, and let
$$
K(x,y)=\sum_{i=0}^d x^{d-i}y^i k_i
$$
be a nonzero degree-$d$ kernel. Then the $k_i$ are linearly independent.

Indeed, let $q$ be their span dimension and restrict the pencil to that span. Its rational rank is some $r<q$. Choose an $r$-row independent submatrix and an invertible $r$-column minor. Adding one more column gives, by signed maximal minors, a nonzero polynomial kernel vector of homogeneous degree $r$. The remaining rows are rational linear combinations of the chosen rows, so the same vector is a kernel of the full pencil. The case $r=0$ gives a constant kernel directly. Minimality therefore implies
$$
d\le r\le q-1\le d,
$$
so $q=d+1$ and $r=d$.

The coefficient equations are
$$
R_0k_0=0,\qquad
R_0k_i=-R_1k_{i-1}=:v_i\ (1\le i\le d),
\qquad R_1k_d=0.
\tag{31}
$$
The vectors $v_1,\ldots,v_d$ are independent: they span every image of the restricted pencil, whose rational rank is $d$. Thus its restriction to the core has the explicit form
$$
\boxed{
(xR_0+yR_1)k_i=xv_i-yv_{i+1},
\qquad v_0=v_{d+1}=0.
}
\tag{32}
$$
No assertion about the remaining raw Kronecker blocks is needed.

Apply this with $d=2s$ and the exact raw covariant. The map
$$
[x:y]\longmapsto[\kappa_s(x\eta_0+y\eta_1)]\in\mathbb P(U_\kappa)
$$
is a rational normal curve of degree $2s$. In any local affine parameter its derivatives through order $2s$ span the same $U_\kappa$, because the change from its monomial coefficients to its jets is triangular and invertible. The actual theorem (29) therefore detects all these vectors even after allowing compensation by the entire eliminated source $H$ and the same base image.

## 8. The further actual quotient and its precise boundary

Put $r=\dim\bar T$, $h=\dim H$, and $d=2s+1$. Equation (29) gives an actual locally free quotient
$$
0\longrightarrow(H\oplus U_\kappa)\otimes\mathcal O
\xrightarrow{xA+yB}\bar T\otimes\mathcal O(1)
\longrightarrow\mathcal Q_\kappa\longrightarrow0,
\tag{33}
$$
with
$$
\operatorname{rk}\mathcal Q_\kappa=r-h-d,
\qquad \deg\mathcal Q_\kappa=r.
\tag{34}
$$
Its rank is positive. In fact $R_s\le\dim X\le K$, $\delta_s<1/6$, while the earlier bound gives $r-h>b/8\ge K/4$; the same observation works for any allowed prescribed $U$.

Projection of the full polynomial kernel module is injective into
$$
(X/U_\kappa)\otimes\mathbb C[x,y].
\tag{35}
$$
At the sheaf level the full kernel is canonically identified with the kernel of the induced map
$$
(X/U_\kappa)\otimes\mathcal O\longrightarrow\mathcal Q_\kappa.
\tag{36}
$$
The pointwise injection in (33) makes the compensating eliminated-source lift unique. This is the same actual quotient mechanism as before, now removing the whole raw covariant core as well.

The remaining degree-one question is consequently
$$
\boxed{
(X/U_\kappa)\otimes H^0(\mathcal O(1))
\longrightarrow H^0(\mathcal Q_\kappa(1))
\quad\text{injective}.
}
\tag{37}
$$
Its source and target dimensions are $2(\dim X-d)$ and $3r-2h-2d$, so their positive difference remains exactly the earlier line margin $3r-2\dim P$.

On the previously proved common-constant-kernel open, any remaining nonzero degree-one source pair projects to an independent pair in $X/U_\kappa$. Indeed its full pencil value is nonzero at every projective point, and a dependent projected pair would put one nonzero value inside $H\oplus U_\kappa$, contrary to (29).

This does not exclude an arbitrary independent source plane in $X/U_\kappa$, and does not prove (37). It also does not permit varying $\eta_0,\eta_1$ independently after fixing $\mathcal Q_\kappa$: the source core and its actual image now depend on them. The preceding $\mathcal Q_{\rm top}$ quotient remains useful when retaining that independence is more important than the extra source reduction.

No new complete RC range is claimed. The new established content is the affine ordered-incidence theorem for prescribed top spaces, the explicit exponential dimension allowance, the actual detection of the full raw kernel core, and the consequent exact further quotient.

## 9. A fixed-cone extension and global covariant border rank

The incidence proof also gives a useful nonlinear source statement. Let $\mathcal C\subset X$ be any fixed closed algebraic cone with
$$
\dim\mathcal C\le M_s.
\tag{38}
$$
For every fixed two-form coefficient pair, generic remaining actual coefficients satisfy
$$
\boxed{
\ker(\lambda A+\mu B)\cap(H\oplus\mathcal C)=\{0\}
\quad\text{for every }[\lambda:\mu].
}
\tag{39}
$$
Here $H\oplus\mathcal C$ denotes the closed cone of sources whose top projection belongs to $\mathcal C$; it is not asserted to be a vector space. To prove (39), replace $x\in U$ in Sections 3--5 by $x\in\mathcal C$. The fiber argument adds at most $\dim\mathcal C$, every nonzero $x$ still has the rank floor (9), and projectivization of the closed cone still makes incidence projection proper. Every inequality and the same-base quantifiers are unchanged. No vector-bundle quotient is formed from a nonlinear cone.

Apply this to the global covariant cone
$$
\mathcal C_\kappa=\overline{\kappa_s(E)}\subset X.
\tag{40}
$$
It is conical because $\kappa_s$ is homogeneous over $\mathbb C$. Its affine dimension is at most
$$
e_s=\dim E=\binom{6s+2}{2}-1=9s(2s+1).
\tag{41}
$$
Its linear span is all of $X$, since that span is a nonzero symplectic submodule of the irreducible $X$. For $r\ge1$, let $\Sigma_r(\mathcal C_\kappa)$ be the closure of sums of $r$ elements of $\mathcal C_\kappa$. Then
$$
\dim\Sigma_r(\mathcal C_\kappa)\le r e_s.
$$
Define
$$
\boxed{r_s=\left\lfloor\frac{\delta_s R_s}{9s(2s+1)}\right\rfloor
=\left\lfloor\frac{M_s}{9s(2s+1)}\right\rfloor.}
\tag{42}
$$
For $r_s\ge1$, (39) applies to $\Sigma_{r_s}(\mathcal C_\kappa)$. Thus every nonzero top projection of every pointwise actual pencil kernel has covariant border rank strictly greater than $r_s$:
$$
\boxed{
\ker(\lambda A+\mu B)\cap
\bigl(H\oplus\Sigma_{r_s}(\mathcal C_\kappa)\bigr)=0
\quad\text{for every }[\lambda:\mu].
}
\tag{43}
$$
This cone is fixed independently of the actual two-form pair. Consequently (43) excludes all raw kernel-covariant values at all two-forms, and their indicated secant limits, rather than only the core of the two-form pair occurring in the pencil.

The threshold is nontrivial uniformly for $s\ge4$. Subtracting $7/120$ from the two terms defining $\delta_s$ gives, respectively,
$$
\frac{52s+29}{120(4s+3)},
\qquad
\frac{840s+735}{120(4s+3)(4s+5)},
$$
so both are strictly positive. Also, for $s\ge4$, binomial unimodality and Catalan monotonicity give
$$
R_s\ge\binom{2s}{3}\operatorname{Cat}_6
=88s(s-1)(2s-1).
$$
Hence
$$
\delta_sR_s>
\frac{77}{15}s(s-1)(2s-1)>9s(2s+1)=e_s.
\tag{44}
$$
The last strict inequality, after multiplication by $15/s$, has numerator
$$
154s^2-501s-58
=154t^2+731t+402\quad(s=t+4),
$$
which is positive throughout the range. Therefore $r_s\ge1$ for every $s\ge4$. Asymptotically,
$$
r_s\sim\frac7{135\pi}\frac{16^s}{s^4}.
\tag{45}
$$
The linear-core theorem remains valid for all $s\ge2$, independently of whether this coarser global-cone budget is nonzero. Neither conclusion excludes general independent top-source planes outside the displayed fixed cones. The complete degree-one pencil and RC questions remain open.


## Tenth-batch normal and saturation boundary

The [normal-saturation note](pencil-normal-saturation.md) keeps the actual base fixed and identifies a forced first-normal module when varying the higher-critical coefficient. Its second class retains every raw preimage of the eliminated image. It also proves that a generic base absorbs every predetermined target-test space of dimension at most $\binom{4s}{2s+1}$. Auxiliary critical-only weight detectors therefore do not descend automatically. These results do not alter the actual core/cone exclusions proved here or establish the remaining degree-one quotient injection.
