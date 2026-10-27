# Continuation after the tenth batch

Updated: 2026-10-28 (Asia/Shanghai). The full all-odd-$q$, all-$N$ RC proposition remains unresolved. No new complete RC parameter range is claimed. This handoff retains the actual quotient maps and records the new common-weight decomposition, the exact three-cluster first normal, the centered finite-evaluation defect spaces, and the full saturated pencil second class. The immediate open tasks are the corrected collision second normal, rectangle admissibility, and base-dependent pencil transversality.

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

The same note proves $\dim\ker R_\eta=1$ generically. The [new kernel covariant theorem](pencil-kernel-covariant.md) now determines the primitive polynomial generator explicitly and gives the exact degree $d=2s$. Its specified singular nonsymmetric Jack polynomial satisfies the actual Boolean multiplication equation by a proved Dunkl product identity; matrix powers and Pfaffian invariants give a polynomial symplectic extension. The diagonal and global gcd-one statements are proved.

Thus the generic raw pencil has kernel module $\mathbb C[x,y](-2s)$ and degree-$m$ kernel dimension $\max(m-2s+1,0)$. For every $m<2s$ the raw source map is injective. The next quotient question is an intersection of its actual image with the actual eliminated section image; the raw dimension calculation does not establish that intersection vanishes.

### New actual core and cone detection

The [ninth-batch core theorem](pencil-kernel-core.md) now controls a prescribed part of the top source **after** the actual quotient. Put

$$
R_s=\binom{2s}{s-1}\operatorname{Cat}_{s+2},\qquad
\delta_s=\min\left\{\frac{8s+5}{12(4s+3)},
\frac{14s^2+133s+105}{15(4s+3)(4s+5)}\right\},\qquad
M_s=\lfloor\delta_sR_s\rfloor.
$$

For any fixed two-form pair and any prescribed subspace $U\subset X$ of dimension at most $M_s$, generic remaining actual coefficients make every pencil member injective on $H\oplus U$, with the same shared base. This follows from an affine ordered-incidence estimate which retains the higher-critical coefficient's simultaneous action on both source pieces.

The coefficients of $\kappa_s(x\eta_0+y\eta_1)$ are linearly independent, so their span $U_\kappa$ has dimension $2s+1$. The budget contains it for every $s\ge2$. Consequently

$$
0\to(H\oplus U_\kappa)\mathcal O\to\bar T\mathcal O(1)
\to\mathcal Q_\kappa\to0
$$

is an actual quotient sequence, and the remaining degree-one target can be reduced further to

$$
\boxed{(X/U_\kappa)\otimes H^0(\mathcal O(1))
\longrightarrow H^0(\mathcal Q_\kappa(1))\quad\text{injective}.}
$$

Any remaining nonzero degree-one source pair projects to an independent pair in $X/U_\kappa$. The dimension margin remains $3r-2\dim P$. This new quotient depends on the two-form pair; it is not legitimate to fix it and then vary that pair independently. The earlier $\mathcal Q_{\rm top}$ quotient retains that independence and may be preferable for some arguments.

The same theorem detects any prescribed closed cone in $X$ of affine dimension at most $M_s$. In particular, let

$$
\mathcal C_\kappa=\overline{\kappa_s(P_L^2W)},\qquad
e_s=9s(2s+1),\qquad r_s=\lfloor M_s/e_s\rfloor.
$$

No nonzero pointwise actual-pencil kernel can have top projection in the closed $r_s$-secant cone of $\mathcal C_\kappa$. This cone is independent of the actual pair. The bound is nontrivial for every $s\ge4$, with
$r_s\sim7\,16^s/(135\pi s^4)$. This is a source exclusion, not a quotient by a nonlinear cone; arbitrary independent top-source planes outside it remain unhandled.

The next task must control the remaining actual quotient-image intersection. The exact raw kernel theorem alone is still insufficient. A further alternative is to retain the earlier quotient by $P_1$ only, leaving the full critical coefficient pair independent at the cost of a larger residual source. These quotient constructions are exact but preserve different independent parameters.

### The forced first normal and the full second-normal quotient

The [tenth-batch normal theorem](pencil-normal-saturation.md) fixes the actual base and noncritical pencil at order zero and uses

$$
\theta_a(\varepsilon)=L^{s-1}\eta+\varepsilon\tau,
\qquad a=\text{highest primitive component of }\tau.
$$

For every polynomial degree $m\ge1$, the full augmented first normal contains the degree-one generated module $q_\eta\mathbb C[x,y]$, where $q_\eta=L^{s-1}\eta$. Its explicit first correction is $-ap$. In the notation

$$
Y_m=T\otimes\mathbb C[x,y]_{m+1},\quad
W_m=\text{fixed base/noncritical image},\quad
J_m=\operatorname{im}R_m,\quad
\mathcal K_m=R_m^{-1}(W_m),
$$

and with $V_m$ the lower critical source, the complete second obstruction is

$$
\boxed{-[\tau ap]\in
Y_m/(J_m+W_m+\tau V_m+\tau\mathcal K_m).}
$$

All raw preimages of the eliminated image are retained. Omitting $\tau\mathcal K_m$ or delaying base columns in $\varepsilon$ gives an insufficient quotient. Any successful detecting functional must annihilate all four spaces in the displayed denominator.

For any fixed $F\subset T^*$ of dimension at most $\binom{4s}{2s+1}$, a generic actual injective base has $C_\gamma^*|_F$ injective, equivalently $\Pi_F(C_\gamma Z)=F^*$. The new proof uses the actual odd base-channel wedge action and projective incidence. Thus predetermined small target-test spaces generally do not descend to the quotient dual. Base-adapted functionals are not excluded.

The note constructs second-normal detectors of degree-$m$ rank $m$, and rank $5m$ for $s\ge4$, in the auxiliary critical-only pencil. They include its whole first-normal ambiguity, but their fixed high-weight test coordinates are filled by a generic actual base. They are not new actual-quotient detections, and they do not prove that the actual classes vanish.

The next concrete target is the degree-one transversality involving $\mathcal K_1=R_1^{-1}(W_1)$, or a complete analysis of the critical-only first-normal kernel followed by a valid base-dependent extension. The full first-normal kernel is still unknown.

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

### The ambient forced kernel is exact

The [sharp strong Lefschetz theorem](projected-power-strong-lefschetz.md) proves that, for $a\ge1$, $N\ge3a-1$ and generic actual $g=\pi_a(W^a)$, every $g^k:(T_N)_r\to(T_N)_{r+ka}$ has maximal rank. A single $a+(N-a)$ two-cluster witness works for all powers and degrees, using feasible positive rectangular Schur minors. The threshold is sharp: if $2a\le N\le3a-2$, the primitive string gives a nonzero $L^{N-2a+1}$ kernel in the injection range for every $g\in P_a$.

The [new forced-kernel theorem](projected-power-forced-kernel.md) determines exactly what happens below the threshold and after multiplication by $L$. For every $N\ge2a$, put $M=N-2a+1$ and $\alpha=M-c$, where $0\le c<M$. Then

$$
\ker(L^cg|_{T_r})=L^\alpha T_{r-\alpha}
\quad(2r+a+c\le N),
$$

$$
\operatorname{im}(L^cg|_{T_r})=
\ker(L^\alpha|_{T_{r+a+c}})
\quad(2r+a+c\ge N)
$$

for generic actual weights. These are precisely the kernel and image restrictions forced by primitivity. Every $L^cg^k$ with $k\ge2$ has ambient maximal rank for all $N\ge2a$, so the previous threshold is solely a first-power obstruction.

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

### The critical ambient annihilator is a known graph

For $h=\pi_p(W^p)$ on $T_{3p-1}$, the new theorem gives

$$
\ker(Lh:T_{p-1}\to T_{2p})=\mathbb CL^{p-1},\qquad
\operatorname{im}(Lh)=\{x:[z_{[3p-1]}]xL^{p-1}=0\}.
$$

The image is a fixed hyperplane. The [cluster coefficient note](projected-power-cluster-coefficient.md) deduces

$$
0\to\mathbb CL^p\to\operatorname{Ann}_p(h)
\xrightarrow{\pi_p}h^\perp\to0.
$$

Thus the only $L$-divisible annihilator branch is the fixed line $\mathbb CL^p$, and the primitive projection of the full annihilator is exactly $h^\perp$. Its graph is specified by

$$
\Theta_h:h^\perp\to T_{p-1}/\mathbb CL^{p-1},
\qquad Lh\,\Theta_h(k)=hk.
$$

The quotient inverse defining $\Theta_h$ is independently proved to exist. The original primitive kernel is exactly $\ker\Theta_h$, so proving this slope invertible is another exact version of the unresolved determinant target. This description does not itself prove invertibility.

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

Thus $\mathcal T_H$ is invertible exactly when $M_+$ is injective, $M_-$ is surjective and the actual quotient normal is an isomorphism. Under the inherited determinant identity, this is equivalent to $c_p\ne0$. The ninth batch reduces this operator further, as described next; its generic invertibility has not been inferred from any ambient rank.

The splitting $GV\oplus f_BQ$ is independently proved and uses no critical diagonal rank. It does not identify the old even image with $f_BQ$. The remaining weights appear jointly in $G,H,P_G,R_G$ and cannot be varied independently. No truncated Schur-complement claim is used.

### The lowest even source is now eliminated

The [new collision theorem](projected-power-collision-reduction.md) proves the same-weight joint intersection

$$
L^2Ju=Gv,\quad u\in P_{q-1},\quad v\in P_q
\quad\Longrightarrow\quad u=v=0.
$$

At one uniform actual witness it follows from the exact consecutive-primitive identity
$L^2J=(\lambda_J/\lambda_G)G(L_D+2(q+1)L_C/q)$ and the invertible lowering factor
$2(q+2)(1-E_C/q)$ on degree $q-1$.

Common-weight translation then proves that the actual block

$$
\mathcal B_H:P_{q-1}\to Q,\qquad u\mapsto R_Ga_2(L^2u)
$$

is generically injective. Its exact leading coefficient is
$\kappa_q(q+1)(2q+3)R_GL^2J$, with
$\kappa_q=q(q+1)/[(q+2)(q+3)]$; all three terms of $a_2$ are included.

Choose a rational left inverse $\ell_H$ on the proved nonempty open, put
$\Pi_H=I-\mathcal B_H\ell_H$, $K_H=\ker\ell_H$, and define

$$
\iota_H(u)=u-L^2\ell_HR_Ga_2(u),\qquad
E_0=P_{q+1}\oplus LP_q.
$$

The exact remaining square is

$$
\boxed{\mathcal S_H:E_0\to T_{2q+2}\oplus Q\oplus K_H\oplus Q,}
$$

$$
\boxed{\mathcal S_Hu=
(a_0(\iota_Hu),a_1(\iota_Hu),\Pi_HR_Ga_2(u),
HP_Ga_2(\iota_Hu)).}
$$

Every retained row contains the displayed source correction. The theorem gives
$\mathcal T_H\simeq\mathrm{id}_{P_{q-1}}\oplus\mathcal S_H$, with exact kernel and cokernel isomorphisms. The new square has size

$$
2\left[\binom{3q}{q-2}+\binom{3q}{q-1}\right].
$$

Under the inherited determinant criterion, **generic invertibility of $\mathcal S_H$ is now the precise remaining target equivalent to $c_p\ne0$**. The remaining primitive degrees $q+1$ and $q$ are coupled through $\iota_H$, the complement $K_H$, and the same actual $H,G$. The new common-weight coordinates below can hold that complement fixed along common translation on a specified open chart.


The [new cluster coefficient theorem](projected-power-cluster-coefficient.md) proves all-power ambient maximal rank for the actual $H=S_{a,p}(W^p)$ at every nonempty zero-weight cluster for which $|B|\ge p$. At a pair collision, it also proves the corresponding assertion for the actual $f_B^2H$. The restrictions to $P_q$ and $E=\ker f_B^3$ remain separate: the special two-cluster witness has an explicitly computed odd kernel and, for $p\ge3$, odd cokernel dimension at least $p-2$.

There is now an exact common-weight deformation that leaves the known inverse fixed. With
$\mathscr R=\sum w_i-\sum w_i^2\partial_{w_i}$, the note derives

$$
H=\pi_{q+1}W^{q+1}
+\frac{2(q+1)}{q(q+2)}L\mathscr RG
+\frac{q}{(q+2)^2(q+3)}L^2\mathscr R^2J,\qquad
J=\pi_{q-1}W^{q-1}.
$$

All B-weight translation $w\mapsto w+t$ fixes $G,J,P_G,R_G$ and makes $H$ quadratic, with leading coefficient
$q(q+1)L^2J/[(q+2)(q+3)]$. The first three rows of $\mathcal T_H(t)$ have degree at most two, and the last row degree at most four. Their leading blocks can be singular, so controlling the coupled lower coefficients remains necessary. The note supplies the full linear and quadratic coefficients; no independent variation of $H,G,J$ is permitted.

The ninth batch uses this coherent translation only where its leading block is proved injective, namely the lowest even block just eliminated. It also proves the full raising defect of the actual cluster coefficient. For a zero cluster of size $a$ and $n_B=3p-1-a\ge p$,

$$
L^pH=0,\qquad
\ker(L^cH|_{T_r})=L^{p-c}T_{r-p+c}
\quad(2r+p+c\le n_B,\ 0\le c<p),
$$

with the exact dual image in the other half. Every $L^cH^k$, $k\ge2$, has generic ambient maximal rank. In particular
$L^{a-1}H:T_{p-a}\to T_{2p-1}$ is an isomorphism for $1\le a\le p$.

At the pair collision, the resulting $LH:T_{q-1}\to Q$ inverse gives

$$
T_q=\operatorname{Ann}_q(H)\oplus LT_{q-1},\qquad
\pi_q:\operatorname{Ann}_q(H)\xrightarrow{\sim}P_q.
$$

The odd restriction is the graph slope $(LH)^{-1}H|_{P_q}$; its surjectivity is still unproved. A second auxiliary inverse comes from the nondegenerate primitive form of $fH$:
$T_{2q}=(fH)P_q\oplus fQ$. This follows by the same-weight translation and the balanced $LJ$ form below. Neither auxiliary inverse is silently substituted for the $G$ inverse in $\mathcal S_H$.

### Complete common-weight quotient coordinates

The [consecutive decomposition theorem](projected-power-consecutive-decomposition.md) now proves, for every $N\ge3q$ and generic common weights,

$$
(T_N)_{N-q}
=\bigoplus_{r=0}^qL^{N-3q+2r}\pi_{q-r}(W^{q-r})P_{q-r}.
$$

It uses one actual $q+(N-q)$ cluster witness. After cancelling the known ambient isomorphism $L^{N-3q}G$, the entire coefficient determinant is an explicit nonzero Vandermonde product. This proves joint independence of all lower images; it is stronger than separate intersections with the top one.

In the collision at $N=3q$, set $J_r=\pi_{q-r}W^{q-r}$ and $B_r=R_G L^{2r}J_r|_{P_{q-r}}$. Then

$$
Q=\bigoplus_{r=1}^qB_rP_{q-r},\qquad
K_0=\bigoplus_{r=2}^qB_rP_{q-r},\qquad\dim K_0=\dim A.
$$

If $\ell_0$ is the first coordinate projection, the actual choice
$\ell_H=(\ell_0\mathcal B_H)^{-1}\ell_0$ is valid on a proved nonempty open. It gives $K_H=K_0$, fixed along common weight translation, with all old source corrections unchanged. This chart is not asserted regular at every special point; any regular left inverse can still be used for local normals. These coordinates do not prove the residual square invertible, and the decomposition does not cover $N=3q-1$.

### Exact three-cluster first normal and its remaining second-order sector

The [new normal note](projected-power-three-cluster-normal.md) takes $q\ge2$, $|C|=q$, $|D|=2q$, and the actual weights

$$
w_C=q/(q+2),\qquad w_D=-2/(q+2),\qquad
H=\sigma_qLG,\quad\sigma_q=-4(q+1)/(q+2)^2.
$$

After fixed scalar normalization, the exact kernel is

$$
\ker\mathcal S_{H_0}
=\ker(G|_{P_{q+1}})\oplus L\ker(LG|_{P_q}).
$$

It consists of the middle pairs $i+j=q$, the admissible one-step highest pairs $i+j=q$, and the bare highest pairs $i+j=q+1$. Their dimensions are $M_q,Y_q,Z_q$ in the new note, and $\mathcal K_q=M_q+Y_q+Z_q$.

The complete first normal has exact generic rank

$$
R_{2s}=\mu_{2s}(s)\mu_{4s}(s-1),\qquad
R_{2s+1}=\mu_{2s+1}(s)\mu_{4s+2}(s),
$$

where $\mu_m(j)=\binom mj-\binom m{j-1}$ in the primitive range. All old-image terms, particularly $-(\partial G)\beta$, are included. Only the parity-boundary D-lowering type survives in the cokernel. The exact even residual is the kernel of $\mathrm{id}\otimes f_w$; the odd residual is

$$
\{(v,u):(\mathrm{id}\otimes f_w)(\mu(q)v+\nu(q)u)=0\},
\qquad\nu(q)\ne0\quad(q\ge3).
$$

This gives the valid general bounds
$\operatorname{rank}_{\rm gen}\mathcal S_H\ge s_q-\mathcal K_q+R_q$ and
$\operatorname{rank}_{\rm gen}M\ge\binom{3q+2}{q}-\mathcal K_q+R_q$.
No comparison claiming superiority over every earlier bound has been made.

The entire nonzero bare highest sector

$$
\mathcal Z_q=\bigoplus_{i+j=q+1}P_i(C)\otimes P_j(D)
$$

has zero **complete first derivative** of $\mathcal S_H$ in every B-weight direction, including its source corrections. Its columns start at order at least two. In particular
$\operatorname{ord}\det\mathcal S_H\ge\mathcal K_q+Z_q$ along any actual curve through this point.

The next collision task is the corrected second normal on $\mathcal Z_q$ and the remaining boundary combinations. The uncorrected second coefficient of the augmented map is insufficient: its first bottom coefficient can be an old odd-source image and must be eliminated before taking the second normal. A D-only curve gives the proved gain but keeps the C collision, so both groups must eventually split for a complete witness.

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

Put $n=p-1$ and $D=n(n+1)$. The [new full-band theorem](projected-power-stable-accretivity.md) proves injection for every entire source degree $0\le d\le n$, superseding the earlier half-band. On the stable symmetric-function space, the actual operator has the uniform estimate

$$
\operatorname{Re}\langle F,\mathcal T_nF\rangle_{1/2}
\ge\tfrac18\|F\|_{1/2}^2\qquad(d\le n),
\qquad
\langle p_\lambda,p_\mu\rangle_{1/2}
=\delta_{\lambda\mu}2^{-\ell(\lambda)}z_\lambda.
$$

It controls even modes by an exact positive-minus-negative square identity and a weighted Fock bound, not by a positive moment measure. The full source submodule $U_n$ generated by all highest spaces through degree $n$ is injected by the existing string lemma. Its exact total dimension and degree profile are

$$
\dim U_n=(D-2n+1)\operatorname{part}(n)
+2\sum_{d=0}^{n-1}\operatorname{part}(d),\qquad
\dim(U_n\cap V_j)=\operatorname{part}(\min\{n,j,D-j\}).
$$

Thus the reflected complete band is $D-n\le d\le D$. These arguments use derivative covariance only; $\Psi_p$ is not assumed to be a full SL2 intertwiner. Earlier low-degree spaces contained in this larger module must not be counted again.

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

### Positive compression gives a large independent mixed space

The [odd compression theorem](projected-power-odd-compression.md) identifies the actual stable operator as

$$
\mathcal T_n=\sum_{r=0}^n
\binom{2n}{r}^{-1}M_{e_r[2X]}h_r^\perp.
$$

On $\Gamma=\mathbb C[p_1,p_3,\ldots]$, project away the even power sums and use the positive norm $\langle p_\lambda,p_\mu\rangle_\Gamma=\delta_{\lambda\mu}2^{-\ell(\lambda)}z_\lambda$. The actual compressed quadratic form is

$$
\langle F,\rho\mathcal T_nF\rangle_\Gamma
=\sum_{r=0}^n\binom{2n}{r}^{-1}\|h_r^\perp F\|_\Gamma^2
\ge\|F\|_\Gamma^2.
$$

A Hall test with $G=\sigma_{1/2}F$ controls the kernel of finite-variable evaluation. Here $\sigma_2$ duplicates the alphabet and is not ordinary variable scaling. The resulting actual source space

$$
\mathcal A_n=
\operatorname{span}\{\operatorname{ev}_{n+1}\sigma_2Q_\lambda:
\lambda\text{ strict},\ \lambda_1+\lambda_2\le n\}
$$

is jointly injected. Its dimension is $2^{M+1}-1$ for $n=2M$ and $3\cdot2^M-1$ for $n=2M+1$. The theorem includes arbitrary mixtures within this whole displayed space, rather than one fixed centered multiplier.

An explicit single-degree family has degree $r_0(2h_0+1)$ and dimension at least $\binom{h_0}{r_0}\ge2^{h_0}/(h_0+1)$, where $h_0=\lfloor n/4\rfloor$, $r_0=\lfloor h_0/2\rfloor$. These are general source vectors, not claimed highest vectors.

For any detected $U\subseteq V_d$, $d\le D/2$, the new legitimate lift

$$
\mathcal L_{j,d}=f^{j-d}(e^{j-d}f^{j-d}|_{V_d})^{-1},
\qquad d\le j\le D-d,
$$

preserves injectivity by derivative covariance. It gives a graded injective space of dimension $(D-2d+1)\dim U$, without claiming that space is an SL2 submodule. The exact degree enumerator and the safe degreewise maximum rule are in the note. Neither different lifts with overlapping degrees nor the old centered families are added without a joint-independence proof.

### The remaining fixed-operator target

Every nonzero kernel contains a translation-invariant highest vector, now necessarily of degree at least $n+1=p$. The full stable lift is also strictly accretive at degree $n+1$, where the finite-evaluation kernel is $\mathbb Ce_{n+1}$. The explicit Hall-test source hyperplane

$$
K_{n+1}=\{F\in V_{n+1}:
\langle\sigma_{1/2}F,e_{n+1}\rangle_{\mathrm H}=0\}
$$

is injected. Hence the entire actual kernel at this degree has dimension at most one and, if present, is highest. The detected highest space $H_{n+1}\cap K_{n+1}$ has dimension at least
$\max\{\operatorname{part}(n+1)-\operatorname{part}(n)-2,0\}$; its strings can be safely added to $U_n$ because the highest degrees differ.

The immediate targets are to remove that possible final line and to handle higher-degree highest spaces. The high-degree Schur-Q space and fixed-multiplier families remain useful, but their overlapping dimensions are not added without a joint-independence theorem. Centering does not commute with the old odd compression, and the new full-mode accretivity alone does not remove the finite-evaluation kernel above the stable band. Neither the full highest-weight space nor the full rectangle source is certified.

The [ordinary-symmetrization obstruction](rectangle-symmetrization-obstruction.md) remains: the complete actual covariant family does not factor through ordinary symmetric multiplication. A faithful centered restriction is known, but no invertible comparison with the actual moment contraction is established. An abstract Hermite isomorphism or unproved Jack diagonalization does not supply that map.

### The higher highest-evaluation reduction

The [new highest-evaluation theorem](projected-power-highest-evaluation.md) provides a larger uniform accretive cutoff

$$
b_n=\max\{n+1,\lfloor29n/28\rfloor\},\qquad n\ge2.
$$

It proves the stable identity

$$
\mathsf e_n\mathcal T_nF-\mathcal T_n\mathsf e_{n+1}F
=-(n+1)\mu_nD_{n+1}F,
$$

whose boundary vanishes on every actual admissible source. Centering at formal dimension $n$ gives

$$
c_j=\tau_{-p_1/n}e_j,\qquad
J_n=(c_{n+1},c_{n+2},\ldots)\subset\mathbb C[c_2,c_3,\ldots].
$$

For $d\le b_n$, the remaining highest kernel is exactly

$$
\boxed{V_d\cap\mathcal T_{n,d}^{-1}((J_n)_d),}
$$

and $(J_n)_d$ has basis
$c_{n+1+m_1(\nu)}\prod_{a\ge2}c_a^{m_a(\nu)}$ indexed by $\nu\vdash d-n-1$. Thus highest nullity is at most $\operatorname{part}(d-n-1)$, and whole-degree nullity is at most $\sum_{j=0}^{d-n-1}\operatorname{part}(j)$.

The explicit highest Hall-test spaces annihilating this basis are injected. Their guaranteed multiplicity at $n<d\le b_n$ is

$$
\max\{\operatorname{part}(d)-\operatorname{part}(d-1)
-2\operatorname{part}(d-n-1)-\operatorname{part}(d-n-2),0\}.
$$

Their complete strings are jointly detected with the full old stable-band module; the new note gives total and degreewise counts without duplicating that module. The possible degree-$n+1$ kernel remains precisely the admissible part of $\mathbb C\mathcal T_{n,n+1}^{-1}e_{n+1}$. Its separate-degree admissibility, and the small explicit higher preimage spaces, are the concrete unresolved targets. Stable invertibility does not itself answer them.

## 4. Balanced primitive inverses and their positivity boundary

The [balanced-form theorem](projected-power-balanced-frobenius.md) extends the earlier primitive Frobenius result to

$$
[z_{[N]}]L^cg^kxy\quad\text{on }P_r(T_N),
\qquad g=\pi_aW^a,\quad N\ge2a,\quad ka+c+2r=N.
$$

For $k=1,a>2r$, its multiplier vanishes universally. In every other allowed case the form is generically nondegenerate. A single actual two-cluster witness proves all cases simultaneously, with coefficient parameter $k(N-2a+1)-c>0$. It gives the canonical actual target splitting

$$
(T_N)_{N-r}=L^cg^kP_r\oplus f(T_N)_{N-r+1}.
$$

At the witness the sign on the separate primitive pair $(i,j)$ is
$(-1)^{(k+1)a+i+j}$. For the first power there is a uniform stronger boundary: $v\mapsto\pi_r\star M_{L^cv}|_{P_r}$ is faithful and trace-free on $P_a$, so every nonzero real primitive multiplier gives an indefinite form. Changing the real weights cannot turn these first-power auxiliary forms into positive definite forms.

The useful current specializations are $LJ$ on $P_q(T_{3q})$ and $Lh$ on $P_{p-1}(T_{3p-1})$. They supply independently justified inverses; neither proves the remaining critical primitive intersection.

## Validation boundary

All new results are general-parameter proofs. No finite $(q,N)$ enumeration, numerical rank certificate or finite exterior-matrix search was used. The repeated alphabets, finite symbolic sums and invariant-sector decompositions are analytic proof constructions.

The adopted external inputs are recorded in [source.md](../source.md). The published Sturmfels–Xu Cox–Nagata theorem still supplies the established generic weighted-lowering rank and raw corank one. The eighth-batch exact raw covariant additionally uses two explicitly specialized singular-polynomial statements of Dunkl. Standard Schur-P/Q basis and dominance facts identify the explicit positive-compression source basis. The actual polynomial extension, Hall test, degree lifting, forced-kernel calculation and common-weight identities are proved here.

The [existing scalar check](../check/identity.py) and [second-normal coefficient check](../check/second_normal.py), with their saved outputs, were not rerun because their inputs did not change. New actual-map steps and the newly adopted primary statements were checked where they changed the conclusion. Further work should prioritize the displayed remaining maps over repeating settled input checks.

The ninth batch adopts no new external theorem. Its new affine offset, fixed-cone argument, actual consecutive-primitive intersection, full source correction, balanced pairing and weighted Fock/Hall test are proved in the four new notes. Existing scripts and unchanged input proofs were not rerun. The next work should concentrate on the displayed remaining quotient map, reduced square and possible next-degree kernel line.


The tenth batch adopts no new external theorem. Its new scalar check [collision_normal.py](../check/collision_normal.py), with [saved output](../check/collision_normal.json), verifies ten rational-function identities without any finite parameter value. The new proofs address the all-column joint determinant, complete actual first normal, stable centered evaluation ideal and full saturated pencil quotient. Future work should use these exact remaining maps and avoid repeating settled scalar checks or treating a generic-base-obstructed fixed weight test as an actual quotient detector.
