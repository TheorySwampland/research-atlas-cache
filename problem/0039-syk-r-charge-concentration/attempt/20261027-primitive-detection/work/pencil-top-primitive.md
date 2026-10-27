# Top primitive reduction and the raw two-form pencil

Date: 2026-10-28 (Asia/Shanghai).

**Status.** Two general results are proved for every $s\ge2$. First, the same actual generic pencil is pointwise injective on the full noncritical source together with every lower critical Lefschetz summand. Its entire polynomial kernel module therefore injects into the highest primitive source $P_L^{2s}W$, and any remaining degree-one kernel has an independent pair in that representation. Second, the unprojected pencil supplied by the remaining primitive two-form coefficient pair has a rank-one polynomial kernel module whose minimum generator degree is an integer $d\ge s$; in particular, it has no degree-one kernel.

**Dependencies.** The argument uses the following proved inputs from this attempt:

- The [symplectic-line reduction](symplectic-line-pencil.md) supplies the actual spaces, the shared base quotient, the independent original coefficient layers and the positive line dimension margin.
- The [base-channel theorem](symplectic-line-base.md) supplies the actual channel metrics. The [ordered Gram theorem](pencil-ordered-gram.md) supplies its two-block rank-stratum lemma, the stronger channel ratios used below, and complete common-constant-kernel vanishing.
- The [critical-even tensor theorem](critical-even-detection.md) supplies the actual primitive support of symmetric critical multiplication.
- The [generic weighted-lowering theorem](weighted-lowering-generic.md) supplies the generic rank and adjacent-range cokernel formula used in Section 8, with its explicitly adopted published Cox–Nagata Hilbert-function input.

**Precise remaining boundary.** The full degree-one test after the actual quotient by the eliminated image remains open. The higher critical coefficients affect the new quotient and cannot be treated as independent of it. Only the lowest primitive two-form coefficient pair remains independently free. The raw pencil theorem is proved before that quotient and before adding the fixed higher-critical contribution; neither operation is asserted to preserve its degree-one injectivity. Four-coefficient levelness and the full RC proposition are not established.

No finite exterior instance, parameter enumeration, numerical rank certificate, arbitrary-matrix replacement, or stability assumption is used.

## 1. Spaces and main theorem

Let $W$ be symplectic of dimension $N=6s+2$, with Lefschetz form $L$, and let $D=L^s$. Write
$$
P_0=\Lambda^{2s}W/\mathbb C D,\qquad
P_1=(\Lambda^{2s-1}W)^2\oplus\Lambda^{2s-2}W,
$$
$$
Z=\Lambda^{2s-1}W\oplus(\Lambda^{2s-2}W)^2
\oplus\Lambda^{2s-3}W,\qquad
T=(\Lambda W/(D))_{4s}\simeq L^{s-1}P_L^{2s+2}W.
\tag{1}
$$
The full line source is $P=P_0\oplus P_1$. Its critical Lefschetz decomposition is
$$
P_0=\bigoplus_{i=1}^s L^{s-i}P_L^{2i}W.
$$
Define
$$
V_{<s}=\bigoplus_{i=1}^{s-1}L^{s-i}P_L^{2i}W
=L\Lambda^{2s-2}W/\mathbb C D,
$$
$$
H=P_1\oplus V_{<s},\qquad V_{\mathrm{top}}=P_L^{2s}W.
\tag{2}
$$
Thus $P=H\oplus V_{\mathrm{top}}$.

For the actual shared base $C_\gamma:Z\to T$ and actual independent first layers $F_{\theta_0},F_{\theta_1}:P\to T$, retain
$$
\bar T=T/C_\gamma Z,\qquad
A=\bar F_{\theta_0},\quad B=\bar F_{\theta_1}.
$$

**Theorem.** A nonempty Zariski-open set of actual triples
$(\gamma,\theta_0,\theta_1)$ has $C_\gamma$ injective and satisfies
$$
\boxed{
\ker(\lambda A+\mu B)\cap H=\{0\}
\quad\text{for every }[\lambda:\mu]\in\mathbb P^1.
}
\tag{3}
$$
No border-rank or complexity restriction is imposed on $V_{<s}$ or $P_1$.

The nonempty open in (3) can be intersected with the previously proved full common-constant-kernel open. On their intersection, every nonzero degree-one kernel has two linearly independent projections into $V_{\mathrm{top}}$.

The theorem concerns the same $C_\gamma$ throughout the pencil. As before, there is a nonempty base open over every member of which generic actual first-layer pairs have the stated properties; it is not asserted for every injective base.

## 2. Uniform growth of the primitive input dimensions

Put $d_i=\dim P_L^{2i}W$. For primitive exterior degree $d\ge2$,
$$
\frac{\dim P_L^dW}{\dim P_L^{d-2}W}
=
\frac{N-2d+2}{N-2d+6}
\frac{(N-d+4)(N-d+3)}{d(d-1)}.
\tag{4}
$$
For $2\le d\le2s$, one has $N\ge3d+2$. Each factor on the right increases with $N$, so it is at least
$$
\frac{(d+4)(2d+6)(2d+5)}{(d+8)d(d-1)}.
$$
The difference between this numerator and four times its denominator is
$$
(d+4)(2d+6)(2d+5)-4(d+8)d(d-1)
=10d^2+150d+120>0.
$$
Consequently
$$
\boxed{d_{i+1}>4d_i\qquad(1\le i<s).}
\tag{5}
$$
Only this general inequality is needed; no parameter values are checked separately.

Set
$$
K=\binom N{2s},\quad
u=\binom N{2s-1},\quad
v=\binom N{2s-2},\quad
w=\binom N{2s-3},\quad
b=\dim T=\frac{3s}{s+1}K.
\tag{6}
$$
Then
$$
d_{<}:=\dim V_{<s}=v-1=\sum_{i=1}^{s-1}d_i,
$$
$$
a_{>}:=\sum_{j=2}^s d_j=K-\binom N2.
\tag{7}
$$
Summing (5) gives
$$
\boxed{\frac{d_<}{a_>}<\frac14.}
\tag{8}
$$

## 3. Actual balancing for the truncated critical tensor

The actual critical multiplication is the symmetric tensor
$$
\mu:P_0\otimes P_0\longrightarrow T,\qquad
\mu(\alpha,u)=[\alpha u].
$$
Its [already proved primitive support](critical-even-detection.md) is
$$
\mu\bigl(L^{s-j}P_L^{2j}W,L^{s-i}P_L^{2i}W\bigr)\ne0
\quad\Longleftrightarrow\quad i+j\ge s+1.
\tag{9}
$$

Restrict the source to $V_{<s}$. The coefficient summand
$L^{s-1}P_L^2W$, corresponding to $j=1$, annihilates this entire source. The effective coefficient space is therefore
$$
A_>=\bigoplus_{j=2}^sL^{s-j}P_L^{2j}W,
\tag{10}
$$
with dimension $a_>$. These are actual independent coefficient coordinates.

**Truncated-channel lemma.** With the same invariant metric on $T$ as in the base-channel argument, the actual restricted tensor
$$
A_>\otimes V_{<s}\longrightarrow T
$$
admits invariant Hermitian metrics with
$$
\boxed{
G_{V_{<s}}=I,\qquad
G_{A_>}=\frac{d_<}{a_>}I,\qquad
G_T=\frac{d_<}{b}I.
}
\tag{11}
$$

Here is the transport verification, including the smallest allowed range. Prescribe source row masses $d_i$, $1\le i\le s-1$, and coefficient column masses
$$
\frac{d_<}{a_>}d_j,\qquad 2\le j\le s.
$$
The row neighborhoods in (9) are nested. A source prefix $1,\ldots,r$ can use precisely the coefficient tail $s+1-r,\ldots,s$. If $r<s-1$, (5) implies
$$
\frac{\sum_{i=1}^r d_i}{d_<}<\frac14,
\qquad
\frac{\sum_{j=s+1-r}^s d_j}{a_>}>\frac34.
\tag{12}
$$
Indeed, in any finite positive sequence growing by a factor greater than four, its last term exceeds three quarters of its total. Every proper source prefix misses that last term; every nonempty coefficient tail contains it.

Every proper Hall cut is therefore strict. To see this also for non-prefix source subsets, take the largest source index $r$ in the subset: its neighborhood is the tail above and its mass is at most the prefix mass. If $r=s-1$, its neighborhood is the full coefficient set, and a proper subset has strictly smaller source mass. For $s=2$, there is one source summand and one coefficient summand and the unique supported block is nonzero; no proper nonempty cut is present.

Thus a transport with the prescribed marginals, positive on every supported block, exists. Starting with invariant metrics and the positive squared norms of the actual nonzero blocks, relative-entropy minimization realizes the transport by positive row and column rescalings. Schur's lemma on the multiplicity-free input decompositions makes the source Gram $I$ and the coefficient Gram $(d_</a_>)I$. The target is irreducible, and equality of total traces gives $G_T=(d_</b)I$.

The target metric remains fixed; only the independent input metrics are changed. No multiplication block is replaced by a free matrix.

## 4. One actual layer together with the shared base

Consider
$$
\Upsilon_{\gamma,\theta}^{<s}:Z\oplus H\longrightarrow T,
\qquad (z,h)\longmapsto C_\gamma z+F_\theta h.
\tag{13}
$$
The base and first-layer coefficient slots are independent, and the critical slot in (10) is independent of the noncritical slots.

Recall the effective base coefficient dimensions
$$
a_0=\binom N{2s+1}-N,\quad
b_0=\binom N{2s+2}-\binom N2,\quad
g_0=\binom N{2s+3}-\binom N3.
\tag{14}
$$
The inherited actual base-channel metrics give coefficient bounds
$$
u/a_0<1/4,\qquad v/b_0<1/15,\qquad
w/g_0\le11/144,
\tag{15}
$$
with source Gram $I$ and target Gram equal to source dimension divided by $b$.

Apply the proved ordered two-block lemma to the following actual decomposition.

The first block contains the truncated critical channel (11) and three odd-source channels of dimension $u$:

- the base channel $(\gamma_a,z_a)$;
- the first-layer channels $(\theta_b,h_b)$ and $(\theta_c,h_c)$.

Their coefficient and source summands are independent. Thus
$$
\alpha_1<\frac14,\qquad
\beta_1=\frac{3u+v-1}{b}.
\tag{16}
$$

The second block contains three even-source channels of dimension $v$:
the two base channels $b,c$, and the last first-layer channel $d$.
It also contains the last odd base channel, of source dimension $w$.
Thus
$$
\alpha_2=\max(v/b_0,w/g_0)\le\frac{11}{144},
$$
$$
\beta_1+\beta_2=\frac{3u+4v+w-1}{b}.
\tag{17}
$$
All cross coefficient-source products between the displayed blocks vanish.

The exact useful ratios are
$$
\frac ub=\frac{2(s+1)}{3(4s+3)},\qquad
\frac vb=\frac{2s-1}{6(4s+3)},\qquad
\frac wb=\frac{(2s-1)(s-1)}{3(4s+3)(4s+5)}.
\tag{18}
$$
Consequently
$$
\beta_1=\frac{14s+11}{6(4s+3)}-\frac1b<\frac{13}{22},
$$
because
$$
\frac{13}{22}-\frac{14s+11}{6(4s+3)}
=\frac{s-2}{33(4s+3)}\ge0.
\tag{19}
$$
Also
$$
\beta_1+\beta_2
=\frac{7(s+1)(2s+1)}{(4s+3)(4s+5)}-\frac1b
<\frac78,
\tag{20}
$$
as
$$
\frac78-\frac{7(s+1)(2s+1)}{(4s+3)(4s+5)}
=\frac{7(8s+7)}{8(4s+3)(4s+5)}>0.
$$

The two ordered thresholds satisfy
$$
\alpha_1+\beta_1<\frac{37}{44},
\qquad
\alpha_2+\beta_1+\beta_2<\frac{137}{144}<1.
\tag{21}
$$
Therefore every affine rank-$\rho$ source stratum of (13) has dimension at most $\Theta\rho$, for some
$$
\boxed{\Theta<137/144.}
\tag{22}
$$
The ordered incidence theorem proves generic actual injectivity of (13). Its closed bad-coefficient locus has codimension
$$
\operatorname{codim}(\mathrm{bad})\ge(1-\Theta)\rho+1>1
$$
on every nonzero source rank stratum.

In particular, this is a theorem about the actual shared-base quotient: injection of (13) simultaneously gives $C_\gamma$ injective and $F_\theta(H)\cap C_\gamma Z=0$.

## 5. Every pencil direction with the same base

For fixed $[\lambda:\mu]$, the parameter map
$$
(\gamma,\theta_0,\theta_1)\longmapsto
(\gamma,\lambda\theta_0+\mu\theta_1)
\tag{23}
$$
is surjective onto the active actual parameter space of (13).
The inverse image of its bad locus has codimension greater than one.
Allowing the projective direction to vary adds one dimension, so the bad triples form a proper closed set after incidence projection.

The projective direction is well defined: rescaling the first layer only rescales the $H$ columns of (13) and leaves its rank unchanged. The base $\gamma$ is never varied independently with the direction. This proves (3).

The unused critical coefficient summand $L^{s-1}P_L^2W$ is free in both first layers. Indeed, (13) does not depend on it at all, so the new open is pulled back from the remaining active parameters and is a product with these two unused coefficient spaces.

Intersecting with the existing common-constant-kernel open is legitimate: both are nonempty opens in the same irreducible actual parameter space. The usual nonzero-minor coefficient expansion gives a nonempty open of fixed base values with nonempty open good first-layer fibers. No extra genericity of the quotient space is assumed.

## 6. The entire polynomial kernel injects into the highest primitive layer

Set
$$
r=\dim\bar T=b-(u+2v+w),\qquad
h=\dim H=2u+2v-1,\qquad d_s=\dim V_{\mathrm{top}}=K-v.
\tag{24}
$$
Equation (3) gives an exact sequence of vector bundles on the same line:
$$
0\longrightarrow H\otimes\mathcal O
\xrightarrow{xA|_H+yB|_H}
\bar T\otimes\mathcal O(1)
\longrightarrow\mathcal Q_{\mathrm{top}}\longrightarrow0.
\tag{25}
$$
The new quotient is locally free and has
$$
\operatorname{rk}\mathcal Q_{\mathrm{top}}=r-h,\qquad
\deg\mathcal Q_{\mathrm{top}}=r.
\tag{26}
$$
The rank is positive; (20) gives $r-h>b/8$.

Projection to $V_{\mathrm{top}}$ canonically identifies the full residual kernel sheaf with
$$
\ker\bigl[V_{\mathrm{top}}\otimes\mathcal O
\longrightarrow\mathcal Q_{\mathrm{top}}\bigr].
\tag{27}
$$
The pointwise injection of $H$ makes the compensating $H$ lift unique. This is an exact quotient construction with the actual pencil.

Equivalently, projection of the full polynomial kernel module into
$$
V_{\mathrm{top}}\otimes\mathbb C[x,y]
$$
is injective. This holds in every polynomial degree, not only degree one: a polynomial kernel taking all its values in $H$ vanishes pointwise by (3), hence identically.

After twisting (27) by $\mathcal O(1)$, the remaining test is exactly
$$
\boxed{
V_{\mathrm{top}}\otimes H^0(\mathcal O(1))
\longrightarrow H^0(\mathcal Q_{\mathrm{top}}(1))
\quad\text{injective}.
}
\tag{28}
$$
Its source and target dimensions are
$$
2(K-v),\qquad 3r-2h.
$$
Their difference is unchanged:
$$
3r-2h-2(K-v)=3r-2\dim P>0.
\tag{29}
$$
The positivity is the inherited dimension margin, not a new rank proof.

On the common-constant-kernel open, a nonzero degree-one kernel
$xu_0+yu_1$ has independent full source coefficients. It is therefore nonzero at every point of $\mathbb P^1$. If their two highest primitive projections were dependent, some value would lie in $H$, contradicting (3). Hence
$$
\boxed{
\operatorname{rank}\bigl(
\langle u_0,u_1\rangle\longrightarrow P_L^{2s}W
\bigr)=2.
}
\tag{30}
$$
This strengthens the earlier independence only after projection to the full critical source $P_0$.

## 7. Which coefficient parameters remain independent of the new quotient

Write the critical component of each first layer as
$$
\theta_{\ell,a}
=L^{s-1}\eta_\ell+\theta_{\ell,>},
\qquad
\eta_\ell\in P_L^2W,\quad
\theta_{\ell,>}\in A_>,\qquad \ell=0,1.
\tag{31}
$$
The coefficient pair $(\eta_0,\eta_1)$ does not occur in (25), because its multiplication annihilates $V_{<s}$ and all critical coefficients annihilate the noncritical source slots. Thus $\mathcal Q_{\mathrm{top}}$ depends only on:

- the shared base;
- the two noncritical first-layer parts;
- the higher critical coefficient parts $\theta_{0,>},\theta_{1,>}$.

For fixed values of these parameters in the new open, $(\eta_0,\eta_1)$ remains a freely varying actual pair independent of $\mathcal Q_{\mathrm{top}}$.

Its action on the remaining source is explicitly
$$
(\eta,a)\longmapsto
L^{s-1}\pi_{P_L^{2s+2}}\bigl(\eta\wedge a\bigr),
\qquad
\eta\in P_L^2W,\quad a\in P_L^{2s}W,
\tag{32}
$$
followed by the actual quotient maps. Terms divisible by $L$ in $\eta\wedge a$ disappear after multiplication by $L^{s-1}$ modulo $D$. Formula (32) retains the actual constrained product and supplies no arbitrary-matrix parameters.

The remaining map (28) is therefore an affine family in this independent pair of primitive two-form slots, with the other contributions fixed. Its rank is not established here.

In contrast, all higher critical coefficients used in (11) already affect $\mathcal Q_{\mathrm{top}}$. They cannot be varied as independent coefficients of a fixed new quotient. The preceding quotient by $P_1$ alone retains independence of the full critical first-layer space and remains a valid alternative for further incidence arguments.

## 8. The free primitive two-form pencil has no low-degree kernel before the quotient

There is a separate positive result for the exact product left free in (32). Its target in this section is the unprojected $P_L^{2s+2}W$; no conclusion is transferred through $\mathcal Q_{\mathrm{top}}$.

Put
$$
E=P_L^2W,\qquad X=P_L^{2s}W,\qquad Y=P_L^{2s+2}W,
$$
$$
R_\eta:X\longrightarrow Y,\qquad
R_\eta(a)=\pi_Y(\eta\wedge a).
\tag{33}
$$

**Second theorem.** For every $s\ge2$, a generic $\eta\in E$ has
$$
\dim\ker R_\eta=1.
\tag{34}
$$
There is an integer $d\ge s$ such that, for a generic actual pair
$(\eta_0,\eta_1)\in E^2$, the complete homogeneous polynomial kernel of
$$
xR_{\eta_0}+yR_{\eta_1}
\tag{35}
$$
is a free rank-one $\mathbb C[x,y]$-module generated in degree $d$.
In particular, (35) has no nonzero polynomial kernel of degree less than $s$, and no nonzero degree-one kernel.

### Generic corank one from the actual Boolean blocks

An alternating form $\eta$ defines a symplectically self-adjoint endomorphism relative to $L$. On a dense open it has $n=3s+1$ distinct eigenvalues, each with a two-dimensional nondegenerate symplectic eigenspace. Choosing Darboux bases in these eigenspaces puts the pair in the form
$$
L=\sum_{i=1}^n e_i f_i,\qquad
\eta=\sum_{i=1}^n a_i e_i f_i,\qquad
\sum_i a_i=0.
\tag{36}
$$
This is a dense family of actual primitive two-forms, not a restriction of an arbitrary even form to powers.

Fix a singleton set of size $2j$, with one $e_i$ or $f_i$ chosen at each of these indices, where $0\le j\le s$. The remaining full-pair variables form the Boolean algebra
$$
T_m=\mathbb C[z_1,\ldots,z_m]/(z_i^2),\qquad
m=3s+1-2j.
$$
In this sector, the source primitive degree is $r=s-j$ and the target primitive degree is $r+1$. The actual map (33) is projected multiplication by the restricted weighted linear form. Its transpose under the squarefree-monomial pairing is exactly
$$
f_a:P_{r+1}(T_m)\longrightarrow P_r(T_m).
\tag{37}
$$
The individual deletion operators commute with total lowering, so (37) indeed has the stated primitive target.

Use the [already adopted generic weighted-lowering theorem](weighted-lowering-generic.md), with exponent one. It says that (37) is generically surjective when
$$
m\ge3(r+1)-1=3r+2,
$$
and has a one-dimensional generic cokernel at $m=3r+1$.
Here
$$
m-(3r+2)=j-1.
\tag{38}
$$
Thus every sector with $j\ge1$ contributes no kernel to (33), whereas the unique zero-singleton sector $j=0$ contributes exactly one.

All restricted weight genericity conditions hold at one generic centered weight vector: the proper subset projections of the centered weight space are dominant, and the full-subset theorem is itself invariant under common translation of the weights. Taking their finite intersection for a fixed $s$ does not enumerate any parameter instances. Since (36) is dense, this proves (34).

This application imports precisely the existing weighted-lowering theorem and its published Hilbert-function input; it does not require a new maximal-rank conjecture.

### The kernel is a primitive equivariant polynomial covariant

Let $S=\mathbb C[E]$, a polynomial UFD, and view $R$ as a matrix over $S$ whose entries are linear in $\eta$. Its rank over $\operatorname{Frac}(S)$ is $\dim X-1$. The signed maximal minors of a rank-$(\dim X-1)$ row submatrix give a nonzero polynomial vector in its one-dimensional rational kernel. Dividing its coordinates by their common homogeneous gcd gives a homogeneous vector
$$
\kappa(\eta)\in X\otimes S_d
\tag{39}
$$
whose coordinates have gcd one.

In fact
$$
\ker_S R=S\,\kappa.
\tag{40}
$$
To verify this elementary UFD assertion, any polynomial kernel vector is $h\kappa$ for a rational function $h=a/b$ with coprime numerator and denominator. Polynomiality implies that $b$ divides every coordinate of $\kappa$; since those coordinates have gcd one, $b$ is constant. The cofactor construction and gcd division also show that all coordinates in (39) have the same degree.

The actual tensor (33) is $\operatorname{Sp}(W)$-equivariant. Transporting $\kappa$ by this group gives another primitive generator of (40), so it differs by a nonzero constant. These constants give an algebraic character of the connected semisimple group $\operatorname{Sp}(W)$, hence are all one. After a fixed scalar choice,
$$
\kappa(g\eta)=g\kappa(\eta).
\tag{41}
$$

Because $X=P_L^{2s}W$ is irreducible, the nonzero image of this covariant spans $X$. Consider the cocharacter which multiplies every $e_i$ by $t$ and every $f_i$ by $t^{-1}$. Every weight of $E=P_L^2W$ is at most two for this cocharacter, whereas the highest vector $e_1\cdots e_{2s}$ of $X$ has weight $2s$. The corresponding nonzero component of the homogeneous degree-$d$ covariant (39) therefore requires
$$
\boxed{2d\ge2s,\qquad d\ge s.}
\tag{42}
$$

### Restricting to a general actual coefficient line preserves the degree

The projective common-zero locus of the coordinates of $\kappa$ has codimension at least two in $\mathbb P(E)$, because their gcd is one. A general projective line avoids that locus. It also meets the open where (34) holds.

For a pair spanning such a line, the coordinates of
$$
\kappa(x\eta_0+y\eta_1)
\tag{43}
$$
are homogeneous degree-$d$ polynomials in $x,y$ with no common factor. The specialized matrix has rational kernel dimension one, and the same UFD argument as for (40) proves that (43) generates its entire polynomial kernel. This proves the second theorem.

Thus an actual primitive two-form pencil does not itself create a degree-one kernel in the remaining highest primitive representation, even though each of its generic members has a one-dimensional kernel. This is an unprojected statement. Adding the fixed higher-critical contribution and quotienting by the actual eliminated image are additional operations; their effect on the degree-one kernel is not controlled by this theorem.

## 9. Scope

The first theorem removes every lower critical Lefschetz summand, with arbitrary high-complexity vectors in those summands, from the kernel of every member of the same actual pencil. It also removes all polynomial kernels supported in their sum with $P_1$, in every degree.

The second theorem treats the actual product supplied by the still independent primitive two-form slots: before projection through the eliminated image, its generic pencil has no kernel in degrees below $s$. It is not a theorem for that pencil after the quotient.

It does not prove the full pencil has no degree-one kernel. The remaining two source projections are independent vectors in a single irreducible representation $P_L^{2s}W$. The higher critical coefficients and the new quotient remain coupled, while only the primitive two-form coefficient pair is independently free after fixing the new quotient.

Four-coefficient levelness and the full RC proposition remain unresolved. No new complete RC parameter range follows from the theorem alone.

## Follow-up

The [eighth-batch kernel covariant](pencil-kernel-covariant.md) determines the unspecified degree in Section 8 exactly: $d=2s$. It constructs a primitive global polynomial generator using a specified singular nonsymmetric Jack polynomial, proves its actual Boolean multiplication equation, and extends it polynomially to all primitive symplectic two-forms. The actual quotient and fixed higher-critical contributions remain outside that raw-pencil theorem.
