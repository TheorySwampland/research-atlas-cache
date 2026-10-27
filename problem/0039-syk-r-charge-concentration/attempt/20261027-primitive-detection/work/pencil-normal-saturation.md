# The forced first normal and the actual base saturation boundary

Date: 2026-10-28 (Asia/Shanghai).

**Status.** Three general statements are proved. First, deformation away from the lowest-critical two-form pencil has an unavoidable degree-one first-normal kernel, even with the actual base and noncritical pencil fixed. Its complete second-normal class is identified in the saturated actual target. Second, every sufficiently small fixed target-test space is generically injected by the transpose of the actual base. Thus a particular family of high-weight second-normal tests available before the base quotient has no nonzero member descending through a generic actual base. Third, the critical-only auxiliary pencil has explicit nonzero second-normal modules; these are recorded with their limited scope.

The latter test obstruction does **not** show that the actual second-normal vector or its class vanishes. It shows that these predetermined functionals cannot detect that class after the generic base quotient. The complete degree-one first-normal kernel remains unknown. Neither the actual degree-one pencil nor full RC is settled.

**Dependencies.** The actual spaces and independent coefficient slots are those of [the line reduction](symplectic-line-pencil.md). The [ordered Gram theorem](pencil-ordered-gram.md) supplies the generic base injection and simultaneous noncritical-source injection used in Section 3. The [top primitive reduction](pencil-top-primitive.md) supplies the lowest-critical action. The [exact raw kernel covariant](pencil-kernel-covariant.md) supplies its polynomial kernel degree and diagonal construction. All arguments below are general; no finite $(q,N)$ instance or numerical rank certificate is used.

## 1. A low-dimensional fixed target test is absorbed by a generic actual base

Fix $s\ge2$, $\dim W=N=6s+2$, $D=L^s$, and
$$
T=(\Lambda W/(D))_{4s}.
$$
Exterior Poincare duality identifies
$$
T^*\simeq\ker(L^s:\Lambda^{2s+2}W\to\Lambda^{4s+2}W)
=P_L^{2s+2}W.
\tag{1}
$$
The last equality is the actual primitive-string decomposition: the highest primitive summand has string length $s-1$, while all lower primitive summands survive multiplication by $L^s$ at that degree.

Retain the first actual odd base coefficient and its source channel,
$$
\mathcal B_a=\Lambda^{2s+1}W/(DW),
\qquad Z_a=\Lambda^{2s-1}W,
\qquad C_{\gamma_a}(z)=[\gamma_a z].
\tag{2}
$$
For every nonzero $\phi\in T^*$, the actual coefficient-evaluation map has the uniform lower bound
$$
\boxed{
\operatorname{rank}\bigl[
\mathcal B_a\to Z_a^*,\quad
\gamma_a\mapsto C_{\gamma_a}^*\phi
\bigr]
\ge B_s:=\binom{4s}{2s+1}.
}
\tag{3}
$$

To prove it, identify $Z_a^*$ with $\Lambda^{4s+3}W$ through the fixed volume form. The map in (3), up to the harmless exterior sign, is exactly
$$
\gamma_a\longmapsto\phi\wedge\gamma_a.
\tag{4}
$$
It descends through the displayed actual coefficient quotient because $L^s\phi=0$. For a highest primitive vector
$\phi_*=e_1\cdots e_{2s+2}$, multiplication by $\phi_*$ has rank
$$
\binom{N-(2s+2)}{2s+1}=\binom{4s}{2s+1}:
$$
the independent images are its products with all $(2s+1)$-fold wedges from the complementary $4s$ generators. Passing to $\mathcal B_a$ removes only vectors already in the kernel, so it does not change this rank.

The source $T^*=P_L^{2s+2}W$ is irreducible. A generic symplectic translate of any nonzero $\phi$ has a nonzero highest coefficient; a strictly dominant cocharacter then degenerates its projective class to $[\phi_*]$. The actual map (4) is equivariant, rank is constant along the orbit, and it cannot increase at the limit. This proves (3) for every nonzero $\phi$.

**Theorem 1.** Let $F\subset T^*$ be any fixed subspace of dimension $d\le B_s$. For a generic actual base tuple $\gamma$,
$$
\boxed{C_\gamma^*|_F:F\longrightarrow Z^*\quad\text{is injective}.}
\tag{5}
$$
This can be imposed on the same nonempty open where $C_\gamma:Z\to T$ is injective. Equivalently, the canonical projection $\Pi_F:T\to F^*$ satisfies
$$
\boxed{\Pi_F(C_\gamma Z)=F^*.}
\tag{6}
$$

For a fixed $[\phi]\in\mathbb P(F)$, vanishing of the first channel $C_{\gamma_a}^*\phi$ imposes at least $B_s$ linear conditions on $\gamma_a$. The projective parameter dimension is $d-1$, so the bad coefficient incidence has codimension at least $B_s-d+1\ge1$. Proper projection over $\mathbb P(F)$ gives a closed proper bad locus. If the first component of $C_\gamma^*|_F$ is injective, then the complete transpose is injective as well. Its resulting open intersects the existing actual base-injection open in the same irreducible base parameter space.

The theorem concerns a test space fixed before choosing the generic base. A test space depending on $C_\gamma$, in particular a subspace of $(T/C_\gamma Z)^*$, is not subject to this assertion.

For $S_j=\mathbb C[x,y]_j$, (6) also gives
$$
\Pi_F\bigl((C_\gamma Z)\otimes S_j\bigr)=F^*\otimes S_j
\quad(j\ge0).
\tag{7}
$$
In particular, none of the nonzero functionals in $F$ descends to the actual base quotient. This is stronger than failure of one chosen scalar test.

## 2. The actual fixed-base first normal has a forced kernel

Retain
$$
P=P_0\oplus P_1,
\quad P_0=\Lambda^{2s}W/\mathbb CD,
\quad X=P_L^{2s}W,
\quad V_<=L\Lambda^{2s-2}W/\mathbb CD,
\quad P_0=V_<\oplus X.
$$
Fix the actual base $C_\gamma$ and both noncritical first-layer coefficient tuples. Fix a primitive two-form pencil
$$
\eta(x,y)=x\eta_0+y\eta_1.
$$
Vary only the higher-critical coefficients in the actual family
$$
\boxed{
\theta_a(\varepsilon;x,y)
=L^{s-1}\eta(x,y)+\varepsilon\tau(x,y),
\qquad
\tau\in A_>\otimes S_1,
\quad A_>=\bigoplus_{j=2}^sL^{s-j}P_L^{2j}W.
}
\tag{8}
$$
Let $a(x,y)\in X\otimes S_1$ be the highest primitive component of $\tau$.

For every polynomial degree $m\ge1$, use the complete augmented map
$$
M_\varepsilon:
(P\otimes S_m)\oplus(Z\otimes S_{m+1})
\longrightarrow T\otimes S_{m+1},
\qquad (u,z)\longmapsto F_{\theta(\varepsilon)}u-C_\gamma z.
\tag{9}
$$
Thus $M_\varepsilon=M_0+\varepsilon M_1$. The base is fixed at order zero; no base column is discarded or delayed. Define
$$
K_0=\ker M_0,\qquad
N:K_0\to\operatorname{coker}M_0,
\qquad N(u)=[M_1u].
\tag{10}
$$

Put
$$
q_\eta(x,y)=L^{s-1}\eta(x,y)\in V_<\otimes S_1.
\tag{11}
$$
Then for every $p\in S_{m-1}$,
$$
M_0(q_\eta p)=0,
\qquad M_1(q_\eta p)=M_0(ap).
\tag{12}
$$
The first identity follows from $(L^{s-1}\eta)^2\in(L^s)$ because $2s-2\ge s$. For the second, every lower primitive component of $\tau$ acquires at least $L^s$ when multiplied by $L^{s-1}\eta$; only $a$ remains. The critical-only source in (12) uses no noncritical or base coordinate.

Consequently
$$
\boxed{q_\eta S_{m-1}\subset\ker N.}
\tag{13}
$$
For a nonzero $\eta$ pencil this is an $m$-dimensional subspace. As a graded statement, the first normal has a free rank-one submodule generated in degree one, independently of the remaining actual parameters.

This proves that a proposed first-normal injection at the lowest-critical pencil cannot settle the actual degree-one problem: its kernel is structurally nonzero, with the same actual base already included.

## 3. The complete saturated second class

For $u\in\ker N$, choose $u_1$ satisfying $M_0u_1=-M_1u$. The complete second normal is
$$
Q(u)=[M_1u_1]
\in\frac{T\otimes S_{m+1}}{\operatorname{im}M_0+M_1\ker M_0}.
\tag{14}
$$
Changing $u_1$ adds a vector in $\ker M_0$, so the class is well defined. Vanishing is exactly the condition for extending the source through order two in the linear family (9). On (13), the explicit correction $u_1=-ap$ gives
$$
\boxed{Q(q_\eta p)=-[\tau a p].}
\tag{15}
$$
The brackets here mean the full quotient in (14), not the quotient by the raw image alone.

There is a useful exact description of every term in that denominator. Work on the existing generic fixed-base/noncritical open where
$$
B_m:(P_1\otimes S_m)\oplus(Z\otimes S_{m+1})
\longrightarrow T\otimes S_{m+1}
$$
is injective; this follows from the proved pointwise noncritical injection with the same base. Set
$$
Y_m=T\otimes S_{m+1},\quad W_m=\operatorname{im}B_m,
\quad R_m:X\otimes S_m\to Y_m,
\quad R_m v=[L^{s-1}\eta v],
$$
$$
J_m=\operatorname{im}R_m,
\qquad \mathcal K_m=R_m^{-1}(W_m)\subset X\otimes S_m,
\qquad V_m=V_<\otimes S_m.
\tag{16}
$$
No independence between $\mathcal K_m$, $W_m$ and the fixed base is assumed.

The complete kernel of $M_0$ is the direct sum of $V_m$ and the graph of
$k\mapsto-B_m^{-1}R_mk$ for $k\in\mathcal K_m$. This holds also when $R_m$ itself has a kernel; its raw kernel is then included in $\mathcal K_m$. Since the perturbation acts only on the critical source, the graph's eliminated noncritical/base component makes no contribution to $M_1$. Therefore
$$
\boxed{
\operatorname{coker}N
\simeq
\frac{Y_m}{J_m+W_m+\tau(V_m+\mathcal K_m)}.
}
\tag{17}
$$
In particular the actual canonical second obstruction is exactly
$$
\boxed{
-[\tau a p]\in
Y_m\big/\bigl(J_m+W_m+\tau(V_m+\mathcal K_m)\bigr).
}
\tag{18}
$$
The term $\tau\mathcal K_m$ is essential. Merely arranging a target functional to annihilate the fixed base image does not guarantee that it annihilates these raw preimages and their first-order images.

## 4. A critical-only second-normal detector, with an explicit scope

The next construction concerns the auxiliary **critical-only** pencil
$$
P_0\otimes S_m\longrightarrow T\otimes S_{m+1},
\qquad
u\longmapsto[(L^{s-1}\eta+\varepsilon\ell A)u],
\tag{19}
$$
where $\ell\in S_1$ is nonzero. It proves a normal-rank statement before adding the actual base and noncritical image. It is not a claim about (18).

Choose a generic centered diagonal two-form pair
$$
\eta(x,y)=\sum_{i=1}^{3s+1}\alpha_i(x,y)e_if_i.
\tag{20}
$$
Its raw polynomial kernel is still generated in degree $2s$ by the diagonal $\kappa_s$, and that generator has torus weight zero. This follows from the already proved diagonal generic corank one and gcd-one Boolean covariant: a generic projective line in the centered diagonal coefficient space avoids the codimension-at-least-two common zero set, so its restricted generator has degree $2s$ and no common factor. Thus the complete raw kernel in degree $m$ is
$$
V_m\oplus\kappa_s S_{m-2s},
\tag{21}
$$
with negative-degree spaces interpreted as zero.

For a torus weight $w=(w_i)$, use its length $\lVert w\rVert_1=\sum_i|w_i|$. Every weight of $\Lambda^kW$ has length at most k. Split the pair indices into disjoint sets $I,C,D$ of sizes $s-1,s+1,s+1$. Let
$$
u_0=e_Ie_C,\qquad u_1=f_Ie_D,\qquad A=u_0+u_1\in X.
\tag{22}
$$
Both monomials are primitive of exterior degree $2s$. Their product is nonzero and has torus weight $w$ with $2s+2$ nonzero coordinates, supported on $C\cup D$. The corresponding $T$ weight space is one-dimensional: all remaining $s-1$ planes are full pairs. No element of $(L^s)_{4s}$ has this weight, since its source has exterior degree only $2s$.

Projection to this weight annihilates the raw image $J_m$, because the diagonal $\eta$ preserves weight and $X$ has no weight of length greater than $2s$. It also annihilates $A V_m$: the difference between $w$ and either monomial's weight is the other monomial's weight, of length $2s$, whereas $V_<$ has no weight of length greater than $2s-2$. Finally, it annihilates $A\kappa_s S_{m-2s}$, whose weights are those of $u_0,u_1$, both of length $2s$.

Thus this projection annihilates the entire first-normal image from (21), not merely selected source corrections. In the full critical-only second-normal cokernel,
$$
\boxed{Q(q_\eta p)=-2\ell^2p\,[u_0u_1]\ne0\quad(p\ne0).}
\tag{23}
$$
For every $s\ge2$ and every $m\ge1$, the second normal therefore injects the free module $q_\eta\mathbb C[x,y]$, with degree-$m$ rank $m$. This establishes that the canonical first-normal branch is not an intrinsic all-order Koszul kernel of the critical-only pencil. It does not identify the remainder of the first-normal kernel.

## 5. A five-cycle critical-only module

For $s\ge4$, the preceding construction can detect five independently prescribed first-normal branches at once. Partition the $3s+1$ pair indices into six groups
$$
|A|=|B|=s-1,\qquad |C|=|D|=|E|=2,\qquad |F|=s-3.
$$
Define complement sets of size $s+1$ by
$$
C_0=A\cup D,\quad C_1=B\cup E,\quad
C_2=A\cup C,\quad C_3=B\cup D,\quad
C_4=C\cup E\cup F.
\tag{24}
$$
Consecutive sets are disjoint, including $C_4,C_0$, and nonconsecutive sets intersect. Their disjointness graph is a five-cycle.

Choose the primitive monomial $u_i$ with one singleton on every plane outside $C_i$, with the following signs. A plus means $e$, a minus means $f$, and zero means no generator from that group; the convention applies to every index in the group.

| Monomial | $A$ | $B$ | $C$ | $D$ | $E$ | $F$ |
|---|---:|---:|---:|---:|---:|---:|
| $u_0$ | $0$ | $-$ | $+$ | $0$ | $+$ | $+$ |
| $u_1$ | $+$ | $0$ | $-$ | $+$ | $0$ | $-$ |
| $u_2$ | $0$ | $-$ | $0$ | $-$ | $+$ | $+$ |
| $u_3$ | $+$ | $0$ | $+$ | $0$ | $-$ | $-$ |
| $u_4$ | $-$ | $+$ | $0$ | $+$ | $0$ | $0$ |

Set $A_*=\sum_{i=0}^4u_i$ and use (19) with $A=A_*$. The consecutive products
$$
t_i=u_iu_{i+1}\quad(i\bmod5)
$$
are nonzero, have distinct weights $w_i$ of length $2s+2$, and span five one-dimensional target weight spaces. Their zero-coordinate sets are respectively $C\cup F$, $D\cup F$, $E\cup F$, $A$, and $B$.

Let $\lambda_j$ be the weight of $u_j$. Directly from the displayed signs, the lengths of $w_i-\lambda_j$ are

| $i\backslash j$ | $0$ | $1$ | $2$ | $3$ | $4$ |
|---|---:|---:|---:|---:|---:|
| $0$ | $2s$ | $2s$ | $2s$ | $2s+4$ | $4s-2$ |
| $1$ | $2s$ | $2s$ | $2s$ | $2s+4$ | $4s+2$ |
| $2$ | $2s$ | $2s+4$ | $2s$ | $2s$ | $4s+2$ |
| $3$ | $4s-2$ | $2s+4$ | $4s+2$ | $2s$ | $2s$ |
| $4$ | $2s$ | $4s-2$ | $2s+4$ | $4s-2$ | $2s$ |

All are greater than $2s-2$. Hence projection to these five weights annihilates $A_*V_m$. As before it annihilates the entire raw image and $A_*\kappa_s S_{m-2s}$. Thus it annihilates the complete critical-only first-normal image for every $m$.

We construct five independent degree-one first-normal sources. Write $z_j=e_jf_j$. For each $i$, use degree-$(s-1)$ squarefree monomials $z_K$ with $K\subset C_i$ which are not contained in any other $C_j$. Their restrictions to every other $C_j$ vanish. The map
$$
q\longmapsto L_{C_i}q
\quad\text{into }(T_{C_i})_s/\mathbb C L_{C_i}^s
\tag{25}
$$
is surjective on this allowed span.

Here is the full verification. For $i=0,1,2,3$, the allowed $K$ are all $(s-1)$-subsets except the single large group $A$ or $B$. Since $s-1\ge3$, they cannot be contained in the other intersection group of size two. Complementing $K$ inside $C_i$ turns $L_{C_i}z_K$ into $e_a+e_b$ in the basis of missing-one-site monomials, for every edge of the complete graph on $s+1$ vertices except one edge. That graph is connected and contains a triangle, so these vectors span: an annihilating covector would satisfy $v_a+v_b=0$ along every edge, forcing zero on the triangle and then everywhere. For $i=4$, every $(s-1)$-subset is allowed because all other intersections have size at most two; the complete graph gives the same conclusion. Quotienting by $L_{C_i}^s$ preserves surjectivity.

Choose $q_i(x,y)$ in that allowed span, linearly in the two coefficient coordinates, so that
$$
L_{C_i}q_i\equiv L_{C_i}^{s-1}\eta|_{C_i}
\pmod{\mathbb C L_{C_i}^s}.
$$
Put $h_i=Lq_i\in V_<\otimes S_1$. All other restrictions vanish. Consequently
$$
M_1h_i=M_0(\ell u_i),\qquad N(h_i)=0.
\tag{26}
$$
The five $h_i$ are independent even over $\mathbb C[x,y]$: restricting a relation to each $C_i$ gives its corresponding polynomial coefficient times the nonzero vector $L_{C_i}^{s-1}\eta|_{C_i}$ modulo $L_{C_i}^s$.

The first corrections $-\ell u_i$ give second-normal classes $-\ell^2 A_*u_i$. Products of nonconsecutive monomials either vanish or have weight length at most $2s$, because their complement sets intersect. Therefore the five selected projections of the complete second normal are exactly
$$
\boxed{
\Pi_i Q\left(\sum_{j=0}^4 h_jp_j\right)
=-\ell^2(p_i+p_{i+1})t_i,
\qquad p_j\in S_{m-1}.
}
\tag{27}
$$
The unsigned incidence of an odd cycle is invertible: $p_i+p_{i+1}=0$ around the five-cycle gives $p_0=-p_0$, hence every $p_i=0$ in characteristic zero. Thus the critical-only second normal injects a free rank-five module generated in degree one, giving rank $5m$ in degree $m$ for all $m\ge1$.

This statement includes every allowed first-order correction in the critical-only problem through (21). It does not assert that this five-dimensional space is the entire degree-one first-normal kernel.

## 6. Why these tests do not descend through a generic actual base

Let $F\subset T^*$ be the span of the one functional in Section 4 or the five weight functionals in Section 5. These are fixed once the diagonal construction is fixed. Their dimensions satisfy $\dim F\le5\le B_s$ for every relevant $s$; for example binomial unimodality gives $B_s\ge4s\ge8$ when $s\ge2$.

Theorem 1 applies. For a generic actual injective base,
$$
\boxed{\Pi_F(C_\gamma Z)=F^*.}
\tag{28}
$$
Thus no nonzero fixed functional in that span annihilates the actual base image. In every polynomial degree, the base already fills all selected test coordinates by (7). The high-weight proof of (23) or (27) cannot simply be projected to the actual base quotient.

This does **not** prove $Q(q_\eta p)=0$ in (18), nor that the five second-normal classes vanish in the complete actual quotient. Other, necessarily base-adapted, functionals may detect them. The result precisely defeats the displayed predetermined weight-coordinate detector.

Replacing $C_\gamma$ by $\varepsilon^r C_\gamma$ does not repair this issue. For $\varepsilon\ne0$ its image is unchanged, and over formal power series the saturated image is again $C_\gamma Z$. Laurent rescaling of the base source can bring that image into an earlier apparent normal order. An unsaturated augmented-matrix rank gain is a valid rank statement about that presentation, but does not by itself exclude a primitive source after the actual base quotient. The same caution applies to delayed independent noncritical source columns.

The exact retained test is (18). In particular a proposed detecting functional must annihilate all of
$$
J_m,\qquad W_m,\qquad \tau V_m,\qquad \tau\mathcal K_m,
$$
while being nonzero on the proposed second-normal vector. The last two spaces encode the full first-normal ambiguity; retaining only the first two is insufficient.

## 7. Remaining targets

The new actual statement is the forced first-normal module (13), its saturated second class (18), and the generic absorption theorem (5)--(7) for fixed target-test spaces. The critical-only constructions show that the forced branch can have a genuine second-order obstruction, and supply an explicit odd-cycle normal module. They do not solve the complete critical-only first-normal kernel, and are not claimed to strengthen the already proved generic actual $H$-source injection.

A useful next step is either to identify the full degree-one kernel of the critical-only first normal and its second map, or to construct a base-adapted detector satisfying the four annihilation conditions above. Establishing the needed actual transversality for $\mathcal K_1=R_1^{-1}(W_1)$ would address the dependence that the fixed high-weight test cannot avoid. No new complete RC range is claimed.
