# Continuation after the seventh batch

Updated: 2026-10-28 (Asia/Shanghai). The full all-odd-$q$, all-$N$ RC proposition remains unresolved. No new complete RC parameter range is claimed. This handoff gives the actual remaining maps after the highest primitive reduction, fixed-multiplier completion, sharp ambient strong Lefschetz theorem, primitive Frobenius nondegeneracy, and smaller double-collision reduction.

## 1. Actual four-coefficient levelness

For $q=2s+3\ge7$, retain the inherited top-injection open and the notation of [two-layer reduction](two-layer-reduction.md). All lower Cartan layers are eliminated. The remaining penultimate socle is exactly the degree-one section space of the actual kernel sheaf.

After the [line reduction](symplectic-line-pencil.md) and [proved base injection](symplectic-line-base.md), the required actual-pencil statement is

$$
Au_0=0,\qquad Au_1+Bu_0=0,\qquad Bu_1=0
\quad\Longrightarrow\quad u_0=u_1=0.
$$

The target is the quotient by the same actual base image $CZ$. These are constrained exterior multiplication maps, not freely chosen rectangular matrices.

Let $\dim W=6s+2$, $D=L^s$, and

$$
P=P_0\oplus P_1,\qquad P_0=\Lambda^{2s}W/\mathbb CD,\qquad
P_1=(\Lambda^{2s-1}W)^2\oplus\Lambda^{2s-2}W.
$$

The [ordered Gram theorem](pencil-ordered-gram.md) gives complete common-constant detection:

$$
\ker A\cap\ker B=0\quad\text{on all of }P.
$$

The [top primitive theorem](pencil-top-primitive.md) gives the stronger whole-pencil statement

$$
H=P_1\oplus(L\Lambda^{2s-2}W/\mathbb CD),\qquad
\ker(\lambda A+\mu B)\cap H=0
\quad\forall[\lambda:\mu]\in\mathbb P^1.
$$

Both hold on the same nonempty generic actual triple open, and over a nonempty open of fixed base values. The base is not changed with the pencil direction. No complexity restriction remains on $H$.

The new truncated critical coefficient Gram is less than $1/4$; the ordered thresholds are less than $37/44$ and $137/144$. This comes from actual primitive support and dimensions, with every supported block retained. The common-kernel theorem's previous quantitative codimension bound remains available, although common-constant border-rank restrictions are now superseded.

### The exact remaining highest primitive map

Write

$$
X=P_L^{2s}W,\qquad \bar T=T/CZ,\qquad r=\dim\bar T,\quad h=\dim H.
$$

The actual quotient sequence is

$$
0\longrightarrow H\mathcal O
\longrightarrow\bar T\mathcal O(1)
\longrightarrow\mathcal Q_{\mathrm{top}}\longrightarrow0,
$$

$$
\operatorname{rk}\mathcal Q_{\mathrm{top}}=r-h,\qquad
\deg\mathcal Q_{\mathrm{top}}=r.
$$

The entire polynomial kernel module projects injectively into $X\otimes\mathbb C[x,y]$. The exact degree-one target is

$$
\boxed{
X\otimes H^0(\mathcal O(1))
\longrightarrow H^0(\mathcal Q_{\mathrm{top}}(1))
\quad\text{injective}.}
$$

The dimensions are $2\dim X$ and $3r-2h$. Their difference is the previously positive margin $3r-2\dim P$. Any nonzero degree-one kernel must have two linearly independent projections into $X$.

Split the two actual critical coefficients as

$$
\theta_{\ell,a}=L^{s-1}\eta_\ell+\theta_{\ell,>},
\qquad \eta_\ell\in P_L^2W,\quad \ell=0,1.
$$

Only $(\eta_0,\eta_1)$ remains independent after fixing $\mathcal Q_{\mathrm{top}}$: the higher critical coefficients already act on the eliminated lower layers. The remaining independent tensor, before the target quotient, is

$$
R_\eta:X\longrightarrow P_L^{2s+2}W,\qquad
a\longmapsto\pi(\eta\wedge a).
$$

The same note proves $\dim\ker R_\eta=1$ generically. Its generic two-form pencil has a free rank-one polynomial kernel module whose primitive generator degree is $d\ge s$. Thus the raw pencil has no degree-one kernel for $s\ge2$. This follows from the actual weighted-lowering transpose, a UFD kernel argument, symplectic equivariance and the highest weight bound. It does not prove $d=s$.

The next task must control the effect of the actual quotient and the fixed higher-critical contributions. The raw statement alone is insufficient. An alternative is to retain the earlier quotient by $P_1$ only, which has a larger residual source but leaves the full critical coefficient pair independent. Both quotient constructions are exact; their available independent parameters differ.

### A structured coefficient family is now excluded as a single witness

The [symplectic-power kernel theorem](symplectic-power-kernel.md) proves

$$
\dim\ker\left[
\mu_{A^s}:P_0\to(\Lambda W/(D))_{4s}
\right]=\binom{6s+2}{2s-2}
$$

for a generic two-form $A$, and at least that dimension for every $A$. A single two-form power therefore cannot give an injective critical coefficient even before the base quotient. This statement uses the exact generic lowering ranks, not finite instances. It does not exclude detection by multiple coefficients, arbitrary critical forms, or a degree-one theorem.

The separate global kernel-bundle route still requires absence of divisorial rank failure and actual slope semistability. Neither is proved. Even four-coefficient levelness would retain the inherited primitive-separation and further coefficient, incidence, normal-variation and propagation obligations before implying full RC.

## 2. Projected-power determinant and the new smaller collision map

Retain

$$
M(a):P_p(T)\to T_{2p},\qquad
T=T_{3p-1},\qquad
M(a)k=\pi_p\bigl((\sum a_i z_i)^p\bigr)k,
$$

and the inherited identity

$$
\det M(a)=c_p\Delta(a)^{\kappa_p}.
$$

The determinant target remains $c_p\ne0$ for every $p\ge2$.

### Ambient maximal rank is settled; primitive transversality is not

The [sharp strong Lefschetz theorem](projected-power-strong-lefschetz.md) proves that, for $a\ge1$, $N\ge3a-1$ and generic actual $g=\pi_a(W^a)$, every $g^k:(T_N)_r\to(T_N)_{r+ka}$ has maximal rank. A single $a+(N-a)$ two-cluster witness works for all powers and degrees, using feasible positive rectangular Schur minors. The threshold is sharp: if $2a\le N\le3a-2$, the primitive string gives a nonzero $L^{N-2a+1}$ kernel in the injection range for every $g\in P_a$.

At $N=3p-1$, the ambient map $g:T_p\to T_{2p}$ is therefore generically surjective, with kernel dimension $\dim P_p$. The original target is still

$$
\boxed{\ker(g:T_p\to T_{2p})\cap P_p=0.}
$$

The two-cluster maximal-rank witness fails this additional primitive condition. Ambient maximal rank must not be substituted for it.

A separate [primitive Frobenius theorem](projected-power-primitive-frobenius.md) proves generic nondegeneracy of

$$
[x\,y\,g^k]_{\mathrm{top}}\quad\text{on }P_r(T_N),
\qquad N\ge2a,\quad N-ka=2r\ge0.
$$

In particular, $g_{p-1}=\pi_{p-1}(W^{p-1})$ gives a nondegenerate auxiliary form on the original $P_p(T_{3p-1})$. The elementary identity

$$
\pi_p(W^p)=\pi_p(Wg_{p-1})
$$

follows because $W^{p-1}-g_{p-1}$ is divisible by $L$ and multiplication by $W$ preserves that ideal. It supplies no factorization of the original multiplication map through an invertible operator: the last primitive projection changes the multiplier, and its effect on products is still to be controlled.

### The exact double-collision square operator

Set $q=p-1$, let the colliding pair have weights $\pm\varepsilon$, and let $B$ contain $3q$ sites with free weights. The [all-order note](projected-power-all-order-cluster.md) gives the entire actual quadratic splitting

$$
h(\varepsilon)=h^{(0)}
+\varepsilon p(z_1-z_2)G+\varepsilon^2h^{(2)},
\qquad G=\pi_q^B(W^q).
$$

Write

$$
H=S_{2,p}(W^p),\qquad
E=\ker f_B^3|_{(T_B)_{q+1}},\qquad
V=P_q(T_B),\qquad Q=(T_B)_{2q+1}.
$$

The even source lift is $\phi-L_Af_B\phi/2+L_A^2f_B^2\phi/4$. Preserve its exact product rows

$$
M_+\phi=(a_0,a_1,a_2),\qquad
a_0=H\phi,
$$

$$
a_1=-\tfrac12(Hf_B\phi+(f_BH)\phi),
$$

$$
a_2=\tfrac14(Hf_B^2\phi+(f_BH)(f_B\phi)+(f_B^2H)\phi).
$$

Deletion is linear on squarefree monomials and is not a derivation of their Boolean product. The odd map is $D=M_-:V\to Q$, $\beta\mapsto H\beta$.

Primitive Frobenius nondegeneracy gives the proved generic direct sum

$$
(T_B)_{2q}=GV\oplus f_BQ,\qquad
x=GP_Gx+f_BR_Gx.
$$

The new reduced square map is

$$
\boxed{
\mathcal T_H:E\to(T_B)_{2q+2}\oplus Q^{\oplus3},
\qquad
\phi\mapsto(a_0,a_1,R_Ga_2,HP_Ga_2).}
$$

Its dimension is $\binom{3q}{q-2}+3\binom{3q}{q-1}$. It removes the entire odd primitive source from the old square criterion.

For the actual first normal, rescaled by its nonzero scalar,

$$
N:\ker D\to\operatorname{coker}M_+,\qquad
\beta\mapsto[(0,0,G\beta)],
$$

the new note proves

$$
0\to\ker M_+\to\ker\mathcal T_H\to\ker N\to0,
$$

$$
0\to\operatorname{coker}N\to\operatorname{coker}\mathcal T_H
\to\operatorname{coker}D\to0.
$$

Thus $\mathcal T_H$ is invertible exactly when $M_+$ is injective, $M_-$ is surjective and the actual quotient normal is an isomorphism. Under the inherited determinant identity, this is equivalent to $c_p\ne0$. The new required theorem is generic invertibility of this explicit smaller operator.

The splitting $GV\oplus f_BQ$ is independently proved and uses no critical diagonal rank. It does not identify the old even image with $f_BQ$. The remaining weights appear jointly in $G,H,P_G,R_G$ and cannot be varied independently. No truncated Schur-complement claim is used.

### What remains useful from the higher-order route

The [generic weighted-lowering theorem](weighted-lowering-generic.md) gives exact ranks for every $f_w^k:P_j(T_N)\to P_{j-k}(T_N)$, by the actual quotient duality and the published Cox–Nagata tree count. The kernel is a confined-walk count, with an explicit reflection sum; surjectivity holds for $N\ge3j-k$ and the adjacent defect is one. This is generic, not all-distinct.

Consequently the [odd original-split second-normal theorem](projected-power-second-normal.md), including the source correction $Q_w=[M_2-M_1R]$, has complete generic rank $K_p-\widehat K_p$, with

$$
\widehat K_p=\sum_{i=1}^{(p-1)/2}\mu_p(i)B_{2p-1,p-i,2}>0.
$$

It improves the earlier bound for every odd $p\ge5$, but has a positive residual. A B-only curve retains an A-cluster collision and cannot establish full rank at any order. Even when both original clusters move, the [Smith-order bound](projected-power-normal-order.md) forces orders growing linearly in $p$ for a hypothetical full-rank deformation.

The [all-order block system](projected-power-all-order-cluster.md) remains available for any cluster size. Its exact filter is

$$
S_{a,p}|_{L_B^tP_{p-t}(B)}
=\frac{a_{\underline t}}{(p+1)_t}\,\mathrm{id}.
$$

At $a=p$ this filter is invertible, but the full multiplication block ranks remain open. No equality between their kernels and the second-normal residual is asserted. The single pair collision has its own exact criterion above and is not ruled out by the original split's order bound.

## 3. The fixed rectangle operator

The [resultant reduction](projected-power-rectangle-operator.md) identifies the actual rectangle kernel on every distinct ambient-weight configuration with

$$
\ker\Psi_p,\qquad
\Psi_pP(Y)=\sum_{r=0}^{p-1}
\frac{e_r(Y\sqcup Y)}{\binom{2p-2}{r}}[x^r]P(Y,x).
$$

Both actual evaluation maps are injective. A nonzero fixed-operator kernel would force $c_p=0$ for that parameter. Full rectangle injection would still concern a proper subspace of the complete primitive source.

Put $n=p-1$, $D=n(n+1)$ and $b=\lceil p/2\rceil$. The [degree-band theorem](projected-power-degree-band.md) proves injection for total degree at most $b$. The [string lemma](projected-power-string-injection.md) detects the entire source module generated by those highest spaces and the reflected band $D-b\le d\le D$. It uses derivative covariance only; $\Psi_p$ is not assumed to be a full SL2 intertwiner.

### The completed monomial sector

The [fixed-multiplier theorem](projected-power-multiplier-sector.md) completes the [non-pure algebra theorem](projected-power-subdiscriminant-algebra.md). For any one fixed

$$
Q=\prod_{t\ge2}C_t^{b_t},\qquad q_0=\sum tb_t,
$$

the actual images of

$$
QH^\ell\prod_{j\ge3}\mathfrak D_j^{a_j}
$$

are jointly independent in each fixed total degree under the original source budget

$$
q_0+2\ell+2\sum_{j\ge3}(j-1)a_j\le n.
$$

All $a_j=0$ is now allowed. The non-pure proof only needs the multiplier's nonzero binary endpoint on the capacity rows. The pure completion uses a degree-at-most-$n$ polynomial in a binary multiplicity, justified by interpolation at the actual $n+1$ integer alphabets before its formal expansion. The previous pure-$H$ gap is closed.

Taking $Q=1$ and $Q=J=C_3$ gives the full displayed even and odd monomial sectors. Their exact multiplicity generating functions and source-string dimensions are in the new note. Both include explicit single-degree families of size exponential in $\sqrt n$. For the odd family, $n\ge17$ and

$$
K=\left\lfloor\sqrt{\lfloor(n-3)/2\rfloor+9}\right\rfloor-1
$$

give $2^{K-2}$ independent images at degree
$3+2[K(K+1)(K+2)/3+K-10]$. Source-string propagation and distinct-weight evaluation apply.

Different fixed $Q$ sectors at the same degree are not known jointly independent. Their dimensions must not be added. The new even sector contains the old subdiscriminant sector, so those counts also must not be added.

### The remaining fixed-operator target

Every nonzero kernel contains a translation-invariant highest vector. The remaining problem is injection on highest spaces outside the proved fixed-multiplier spans, including possible relations mixing different multiplier sectors. The next proof could extend the collision-capacity triangle to such mixed families or identify a genuine highest kernel. Neither an entire highest-weight space nor the full rectangle source is certified by the current monomial theorem.

The [ordinary-symmetrization obstruction](rectangle-symmetrization-obstruction.md) remains: the complete actual covariant family does not factor through ordinary symmetric multiplication. A faithful centered restriction is known, but no invertible comparison with the actual moment contraction is established. An abstract Hermite isomorphism or unproved Jack diagonalization does not supply that map.

## Validation boundary

All new results are general-parameter proofs. No finite $(q,N)$ enumeration, numerical rank certificate or finite exterior-matrix search was used. The repeated alphabets, finite symbolic sums and invariant-sector decompositions are analytic proof constructions.

The only adopted external rank theorem remains the published Sturmfels–Xu Cox–Nagata result recorded in [source.md](../source.md) and [the generic lowering note](weighted-lowering-generic.md). The new raw two-form corank and exact power-family kernel use it explicitly. The strong Lefschetz and primitive Frobenius proofs are direct and independent of that external rank theorem.

The [existing scalar check](../check/identity.py) and [second-normal coefficient check](../check/second_normal.py), with their saved outputs, were not rerun in this batch because their inputs did not change. New actual-map steps were checked where they changed the conclusion. Further work should prioritize the displayed remaining maps over repeating settled input checks.
