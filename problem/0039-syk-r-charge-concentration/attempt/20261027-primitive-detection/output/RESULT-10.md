# Result

Updated: 2026-10-28 (Asia/Shanghai). Ten batches: Cartan defect, actual symplectic-line maps, and projected powers.

**The exact all-$q$, all-$N$ RC proposition remains neither proved nor refuted. No new complete RC range is claimed.** The results below advance two intermediate routes by general arguments. The Cartan and bundle consequences retain the source's explicitly identified top-injection hypothesis. The latest batch proves a full common-weight decomposition by consecutive projected powers, computes a positive complete first-normal gain at an actual three-cluster point, and bounds higher finite-evaluation kernels by an explicit centered partition ideal. It also identifies a forced actual-pencil first-normal branch, its fully retained second obstruction, and a precise limitation of fixed target tests after the actual base quotient. The remaining collision second normal, rectangle admissibility, and pencil quotient transversality are stated explicitly.

## Proof-status map

| Result | Status | Exact boundary |
|---|---|---|
| Cartan homology in the last two exterior layers; two possible annihilator Betti diagonals | Proved under inherited top injection | The penultimate socle may still be nonzero |
| Socle as sections of an actual kernel sheaf; negative slope | Proved under the same setup | No codimension-one rank failure and semistability are unproved |
| Symplectic-line constant block, for every $s\ge2$ | Generically injective in the full actual coefficient space | Residual pencil still needs a degree-one kernel theorem |
| Scalar Gram criterion for that residual pencil | Proved insufficient, for all compatible metrics | Does not imply an actual kernel exists |
| Projected-power rational-vector action | Exact nonzero formula | Full rectangle injectivity remains open |
| Projected-power two-cluster kernel, for every $p\ge2$ | Exact kernel and generic rank lower bound | Full determinant scalar $c_p$ remains unknown |
| First normal map at every admissible two-cluster split | Complete map and exact generic rank proved; always singular | Positive first-order rank gains leave residual kernel |
| Comparison with every unperturbed two-cluster bound | Strictly stronger generic bound for every $p\ge2$ | Full determinant remains unresolved |
| Rectangle-mode action | Full stable band and strings injected; through $b_n=\max(n+1,\lfloor29n/28\rfloor)$, highest nullity is at most $\operatorname{part}(d-n-1)$, with explicit jointly detected Hall spaces and strings | The degree-$n+1$ preimage line and higher rectangle-admissibility conditions remain unresolved |
| Critical even channel | Two generic actual coefficients detect every source before quotienting; complete common detection now also holds after the actual shared-base quotient | Independent critical-pair degree-one test remains open |
| Actual base quotient | Complete common constant detection; every pencil member injects $H$ together with a prescribed top subspace or closed cone up to an explicit exponential dimension budget; the whole raw kernel core is eliminated | Remaining degree-one projections are independent in $X/U_\kappa$; the new quotient depends on the two-form pair and its degree-one injection is unproved |
| Raw primitive two-form pencil | Explicit global primitive kernel covariant of degree exactly $2s$; generic kernel module $\mathbb C[x,y](-2s)$ | This result does not pass automatically through the actual quotient or a fixed higher-critical contribution |
| Global raw-covariant source cone | All actual pointwise kernel top projections have covariant border rank above an explicit threshold $r_s\sim 7\,16^s/(135\pi s^4)$; nontrivial for every $s\ge4$ | This is a fixed nonlinear cone exclusion, not a quotient by that cone or exclusion of arbitrary top-source planes |
| Weighted-lowering powers | Exact generic rank for all $1\le k\le j\le N/2$, using published Cox–Nagata input; surjective for $N\ge3j-k$ | No all-distinct rank assertion is made |
| Odd two-cluster second normal | Complete B-direction block calculation and exact generic rank; strictly stronger than the fourth-batch witness for odd $p\ge5$ | Positive residual remains; B-only curves retain an A-cluster collision |
| Full Boolean projected-power multiplication | Exact first-power kernel or image forced by primitivity for every $N\ge2a$; all second and higher powers, including multiplication by $L^c$, have generic maximal rank | At $N=3a-1$, primitive transversality inside the full-space kernel remains open |
| Primitive Frobenius form | All nonzero balanced forms $[z_{[N]}]L^cg^kxy$ on $P_r$, $ka+c+2r=N$, are generically nondegenerate; their actual target splits canonically | First-power forms are trace-free and indefinite for every nonzero real primitive multiplier; these auxiliary inverses do not prove the critical determinant |
| All-order cluster and pair splitting | Exact actual coefficient defects; complete common-weight consecutive decomposition for $N\ge3q$; the lowest even source is eliminated with an explicit complementary coordinate system | The remaining square on $P_{q+1}\oplus LP_q$ is not proved invertible; the critical ambient size $3q-1$ is not covered by the decomposition |
| Actual three-cluster first normal | Exact specialized kernel and full generic first-normal rank $R_q>0$, with every old-image correction retained | A nonzero bare highest sector has zero complete first derivative and requires a corrected second normal |
| Actual-pencil normal and base saturation | Forced degree-one first-normal module; exact saturated second class; every fixed target-test space of dimension at most $\binom{4s}{2s+1}$ is absorbed by a generic base | The auxiliary critical-only second-normal detectors do not descend; their actual classes are not proved zero or nonzero |
| Critical ambient annihilator | Its $L$-divisible branch is exactly $\mathbb CL^p$ and its primitive projection is exactly $h^\perp$ | The resulting graph slope may still have a kernel; its invertibility is equivalent to the old determinant target |
| Single symplectic two-form power as a critical coefficient | Generic kernel dimension exactly $\binom{6s+2}{2s-2}$; no specialization in this family is injective | This structured family is a proper part of the full coefficient space and does not refute RC |

## 1. Cartan defect is confined to two layers

Let $q=2s+3\ge7$, $\dim U=6s+4=3q-5$, and

$$
F=\Lambda U/(L^s),\qquad R=F/(a,b,c,d),\qquad
\deg(a,b,c,d)=(q-2,q-1,q-1,q),\qquad t=2q-5.
$$

On the inherited top-injection open, [two-layer-reduction.md](../work/two-layer-reduction.md) proves:

- The coefficient ideal is the direct sum of its four truncated cyclic source modules.
- The entire universal-vector homology of $R$, in every polynomial degree, is supported in exterior degrees $t-1,t$.
- The socle vanishes below $t-1$.
- For $J=\operatorname{Ann}_{\Lambda U}(L^s,a,b,c,d)$, $\beta^{\Lambda U}_{i,j}(J)=0$ unless $j-i=q$ or $q+1$.
- The $q+1$ strand is nonzero in some homological degree, by the positive rank of the penultimate polynomial defect. This does not force a generator in degree $q+1$.

The proof includes the connecting-map grading: if $K=H^{t-1}(R)$ and the terminal Cartan cokernels are denoted $C_I,C_F,C_R$, then

$$
0\longrightarrow K(-1)\longrightarrow C_I\longrightarrow C_F\longrightarrow C_R\longrightarrow0.
$$

Levelness is exactly the injectivity of the explicit polynomial-degree-one map

$$
\Phi_1:
\bigoplus_i\frac{U^*\otimes F_{r_i}}{vF_{r_i-1}}
\longrightarrow
\frac{U^*\otimes F_t}{vF_{t-1}},
\qquad (r_i)=(q-3,q-4,q-4,q-5).
$$

That injectivity remains open. The reduction localizes the possible defect without confusing the forced higher syzygy strand with a penultimate socle generator.

## 2. Exact kernel-sheaf interpretation

The [bundle calculation](../work/symplectic-kernel-bundle.md) gives the exact identification

$$
\operatorname{Soc}(R)_{t-1}
\simeq H^0\!\left(\mathbb P(U),\mathcal K(1)\right),
$$

where $\mathcal K$ is the kernel of the specific four-coefficient map $\mathcal X\to\mathcal T$. Its presentation, ranks and first Chern classes are calculated explicitly. Write

$$
A_0=\binom{6s+5}{2s}-1,\qquad
B_0=\binom{6s+2}{2s+2}-\binom{6s+2}{2s},\qquad
C_0=\binom{6s+4}{2s-1}.
$$

Then $\operatorname{rk}\mathcal X=A_0$, $c_1(\mathcal X)=C_0H$, $\operatorname{rk}\mathcal T=B_0$, and $c_1(\mathcal T)=B_0H$.

If the actual map has no codimension-one rank failure and its kernel is slope-semistable, the computed slope is

$$
\mu(\mathcal K(1))=
\frac{C_0+A_0-2B_0}{A_0-B_0}<0,
$$

so the desired section space vanishes. **Neither geometric hypothesis is proved.** The positive denominator is the source Euler characteristic. No stability statement about unrelated generic matrix maps is imported.

## 3. A uniform theorem for the actual line-base block

The [symplectic-line restriction](../work/symplectic-line-pencil.md) splits the actual bundle map into a constant block and two first-layer maps. The constant block is now proved generically injective for every $s\ge2$ in [symplectic-line-base.md](../work/symplectic-line-base.md).

Precisely, on a symplectic space $V$ of dimension $6s+2$, with four independent actual coefficients of degrees $(2s+1,2s+2,2s+2,2s+3)$, the map

$$
\mathcal C:
\Lambda^{2s-1}V\oplus(\Lambda^{2s-2}V)^2\oplus\Lambda^{2s-3}V
\longrightarrow (\Lambda V/(L^s))_{4s},
$$

$$
(x,y_1,y_2,z)\longmapsto
\alpha x+\beta_1y_1+\beta_2y_2+\gamma z
$$

is injective on a nonempty Zariski-open subset of the full coefficient space.

The proof determines every primitive coupling, gives explicit nonzero Darboux-monomial witnesses, balances the actual tensor using its triangular and staircase supports, and applies a rank-stratum incidence argument. The uniform bound is

$$
\theta_s<\frac14+\frac38=\frac58<1.
$$

This proves a previously missing actual rank statement. The metric rescalings do not replace the multiplication tensor by freely selectable blocks. The new open intersects the inherited top-injection open.

After eliminating $\mathcal C$, write $\bar T=T/\mathcal C Z$ and let $A,B:P\to\bar T$ be the actual quotient first-layer maps. The remaining condition is exactly

$$
A u_0=0,\qquad A u_1+B u_0=0,\qquad B u_1=0
\quad\Longrightarrow\quad u_0=u_1=0.
$$

A single actual witness on a symplectic line suffices by openness in the line family and density of their union. The source and target dimensions permit injectivity: the explicit three-row dimension margin is positive for every $s\ge2$. The line note also gives exact rank-stratum incidence criteria, but the required strata bounds remain unproved.

The [Gram obstruction](../work/line-pencil-gram-obstruction.md) establishes a limitation of the successful base-block method. After normalizing the source Gram, the residual degree-one tensor forces a coefficient Gram norm at least one, for any metrics. For the common-constant-kernel tensor, the sum of coefficient and target Gram bounds is strictly greater than one because $\dim P>\dim\bar T$. Thus the scalar condition $\alpha+\beta<1$ cannot prove either remaining statement. This is a method obstruction, not a kernel construction. Section 16 now proves complete common-kernel vanishing by retaining the ordered block information discarded by that scalar bound; the independent degree-one obstruction remains.

## 4. Projected powers: exact interpolation and two-cluster rank

This branch concerns the actual family

$$
T=\mathbb C[z_1,\ldots,z_{3p-1}]/(z_i^2),\qquad
M(a):P_p(T)\longrightarrow T_{2p},\qquad
k\longmapsto h(a)k,
$$

$$
h(a)=\pi_p\!\left((\sum_i a_i z_i)^p\right),\qquad
p\ge2,\qquad d=\dim P_p(T)=\dim T_{2p}=\binom{3p-1}{p-1}.
$$

For distinct weights, [projected-power-interpolation.md](../work/projected-power-interpolation.md) constructs rational-Vandermonde primitive vectors $R_p(a),R_{p-1}(a)$ and proves

$$
\star\bigl(h(a)R_p(a)\bigr)
=-\frac{p!p}{2p-1}R_{p-1}(a)\ne0.
$$

A larger rectangle family gives independent primitive inputs, but its image independence is not proved.

The stronger rank result follows from a different actual specialization, proved in [projected-power-two-cluster.md](../work/projected-power-two-cluster.md). Split the sites into clusters of sizes $a,b\ge p$, $a+b=3p-1$, and use weights one and zero respectively. Then

$$
\ker M(a^*)
=\ker f_A\cap\ker f_B\cap P_p(T)
=\bigoplus_{i+j=p}P_i(T_A)\otimes P_j(T_B).
$$

In particular, define

$$
K_{p;a,b}=
\sum_{\substack{i+j=p\\0\le i\le\lfloor a/2\rfloor\\0\le j\le\lfloor b/2\rfloor}}
\left[\binom ai-\binom a{i-1}\right]
\left[\binom bj-\binom b{j-1}\right].
$$

The specialized rank is exactly $d-K_{p;a,b}$, and the generic distinct-weight rank is at least this value. The proof uses the two separate Boolean Lefschetz decompositions. All product coefficients on a surviving string have the same sign, so none cancel; the killed strings are exactly those with $i+j=p$.

For the split $p+(2p-1)$, the block-invariant primitive subspace gives an explicit nonzero square minor of size $\binom{2p-1}{p}$. The exact kernel formula is stronger. Writing $K_p=K_{p;p,2p-1}$, the [normal-order note](../work/projected-power-normal-order.md) proves

$$
K_p<\frac23d,\qquad
\operatorname{rank}M(a)\ge d-K_p>\frac13d
$$

on a nonempty distinct-weight open, for every $p\ge2$. This is a uniform positive fraction of the full rank; it still leaves a genuine full-determinant problem.

## 5. Why the two-cluster witness cannot be repaired at first order

The pinned source determinant identity is

$$
\det M(a)=c_p\Delta(a)^{\kappa_p},\qquad
\kappa_p=\frac1{2p-1}\binom{3p-3}{p-1}.
$$

The scalar $c_p$ remains undetermined. At the split $p+(2p-1)$, any linear weight perturbation has determinant vanishing order at least

$$
\nu_p=\kappa_p\left[\binom p2+\binom{2p-1}{2}\right],\qquad
\frac{\nu_p}{d}=
\frac{p(p-1)(5p-2)}{(3p-1)(3p-2)}>\frac23.
$$

Consequently $\nu_p>K_p$. An invertible first normal map from the $K_p$-dimensional kernel to the cokernel would force determinant order exactly $K_p$ by the Schur complement. Therefore **every first normal map at this split is singular for every weight direction**, whether or not $c_p$ vanishes.

This rules out a one-step first-order repair at this particular specialization. It does not rule out higher-order rank recovery, perturbations outside the weight family, or the source's separate pair-collision route. The full proof is [projected-power-normal-order.md](../work/projected-power-normal-order.md).

## 6. Complete first normal rank and strict improvement for every parameter

The third batch computes the actual first normal map at every split $a+b=3p-1$ with $a,b\ge p$, in [projected-power-first-normal.md](../work/projected-power-first-normal.md). Write $\mu_n(j)=\binom nj-\binom n{j-1}$. The only surviving normal blocks occur when a cluster's primitive degree saturates half of its size. For example, if $a$ is even, $i=a/2$ and $j=p-a/2$, the block is

$$
\alpha\beta\longmapsto
\gamma_B\,\alpha L_B^{p+1}f_{w_B}\beta,
\qquad
\gamma_B=(-1)^p\frac{a_{\underline{p-1}}}{(p+1)(2p-1)_{\underline{p-1}}}\ne0.
$$

All nonsaturated derivative components lie in the original image. The symmetric boundary on the other cluster is also calculated explicitly.

The [weighted-lowering theorem](../work/weighted-lowering.md) proves that $f_w:P_j(T_n)\to P_{j-1}(T_n)$ is generically surjective whenever $n\ge4j-2$, using a uniform two-string witness. Every boundary block above lies in that range. Consequently the exact generic first-normal rank is

$$
R_{p;a,b}
=\mathbf1_{2\mid a}\mu_a(a/2)\mu_b(p-a/2-1)
+\mathbf1_{2\mid b}\mu_b(b/2)\mu_a(p-b/2-1).
$$

The actual family therefore satisfies

$$
\operatorname{rank}M_{\mathrm{gen}}
\ge d-\min_{a+b=3p-1,\ a,b\ge p}(K_{p;a,b}-R_{p;a,b}).
$$

The [parity-transfer identity](../work/projected-power-parity-transfer.md) proves the strict comparison

$$
\min_{a,b}(K_{p;a,b}-R_{p;a,b})<\min_{a,b}K_{p;a,b}
\qquad\text{for every }p\ge2.
$$

Thus the result improves the best of all previous unperturbed two-cluster bounds, not only one chosen specialization. For an odd-odd minimizing split, moving one site creates two even clusters; an exact binomial convolution identity shows that the new normal rank more than compensates for the change in specialized kernel.

More explicitly, with $K_p=K_{p;p,2p-1}$,

$$
\operatorname{rank}M_{\mathrm{gen}}\ge d-K_p+G_p>\frac d3+G_p,
$$

where the positive integer gain is

$$
G_p=
\begin{cases}
\mu_p(p/2)\mu_{2p-1}(p/2-1),&p\text{ even},\\
\mu_{p+1}((p+1)/2)\mu_{2p-2}((p-3)/2),&p\text{ odd}.
\end{cases}
$$

The calculation also proves $R_{p;a,b}<K_{p;a,b}$ for every admissible split, independently of the source Vandermonde identity. Every two-cluster first normal map is therefore singular. When both clusters are odd it is identically zero; when an even cluster is present it has a positive but incomplete rank. Explicit first-order source corrections are recorded for the nonsaturated blocks of the original split, providing data for a further Schur-complement calculation without asserting second-order recovery.

## 7. An exact weight-independent rectangle operator

The [resultant reduction](../work/projected-power-rectangle-operator.md) removes the entire complementary-weight dependence from the structured input family. Let $\mathscr P_p$ consist of symmetric polynomials in $p$ variables, separately of degree at most $p-1$. For $Y=(y_1,\ldots,y_{p-1})$, define

$$
\Psi_pP(Y)
=\sum_{r=0}^{p-1}\frac{e_r(Y\sqcup Y)}{\binom{2p-2}{r}}[x^r]P(Y,x).
$$

For every distinct-weight configuration and every $(p-1)$-subset $J$, the actual multiplier satisfies

$$
[\star(hR_p[P])]_J
=-\frac{p!p}{2p-1}[R_{p-1}]_J\,\Psi_pP(a_J).
$$

The proof uses pure-power polarization, a Sylvester resultant with explicit nominal degrees, and elementary beta integration. The output has separate degree at most $p+1$. Its evaluation on all $(p-1)$-subsets is injective for every distinct weight configuration, by a Vandermonde exterior-power argument. It follows exactly that

$$
\ker(M(a)|_{R_p[\mathscr P_p](a)})=R_p[\ker\Psi_p](a),\qquad
\operatorname{rank}(M(a)|_{R_p[\mathscr P_p](a)})=\operatorname{rank}\Psi_p.
$$

The structured restriction's rank is therefore constant on the entire distinct locus, after the explicit rational identification. The previous tentative moment profile is now a proved actual-operator formula. Injectivity of $\Psi_p$ remains open; its input dimension is smaller than the full source, so even injectivity would not alone prove $c_p\ne0$. A nonzero kernel of $\Psi_p$, by contrast, would give a full-family kernel and force $c_p=0$ for that parameter. No such kernel is claimed.

The note also identifies the precise polar of a squared binary form that supplies these moments and proves an actual SL2-covariant family containing $\Psi_p$. Its translation relation makes the kernel invariant under total differentiation. Consequently injectivity is equivalent to injectivity on translation-invariant inputs. This is a concrete further reduction; no injectivity follows merely from the representation notation.

## 8. Actual critical-even detection and the residual regular chart

The [critical-even note](../work/critical-even-detection.md) proves that two generic actual coefficients detect every nonzero source in

$$
V_0=\Lambda^{2s}W/\mathbb C L^s
$$

under multiplication into the full target $T=(\Lambda W/(L^s))_{4s}$. If $k=\dim V_0$ and $b=\dim T$, the bad coefficient-pair locus has codimension at least

$$
\left(1-\frac kb\right)\operatorname{Cat}_{s+2}+1
>\frac12\operatorname{Cat}_{s+2}+1.
$$

The proof keeps the actual symmetric tensor. Exact primitive support permits symmetric balancing; a highest-weight coefficient slice gives a uniform evaluation-rank floor $\operatorname{Cat}_{s+2}$; the rank-stratum bound then suffices for two independent coefficients. This theorem is **before quotienting by the base image**. The target irreducibility used in its proof is generally lost after that quotient, and no transfer is asserted.

Separately, for every actual injective base $C$, the residual evaluation map has a nonempty full-rank source chart: the last source component $L^{s-1}$ already evaluates onto $T/CZ$. Generic coefficient pairs have no common kernel on this chart, with bad-pair closure of codimension at least $2\dim(T/CZ)-\dim P+1>0$. This earlier chart argument confined possible common kernels to the lower evaluation-rank locus. Section 16 now excludes that remaining locus as well for a generic actual base and pair.

For proportional degree-one source pairs, their $\mathbb P^1$ ratio lies entirely in an incidence fiber and imposes no extra coefficient condition. The sufficient bound in the line note is sharpened to $\dim S_\rho<2\rho$. Independent source pairs and the lower-rank quotient strata remain open.

## 9. A growing injective degree band for the fixed operator

The [Schur-positive degree-band theorem](../work/projected-power-degree-band.md) proves

$$
\boxed{\Psi_p|_{\mathscr P_{p,d}}\text{ is injective for }
0\le d\le\left\lceil\frac p2\right\rceil,\qquad p\ge2.}
$$

Here $d$ is total polynomial degree and the original separate-degree bound is retained. The statement is uniform in $p$, and the exact rectangle action transfers it to every distinct-weight configuration.

Set $n=p-1$. In this band both homogeneous spaces identify with the stable Schur space. In positive degree, the actual operator has the form $I+T$, where $T$ is entrywise Schur-positive and every diagonal entry is at least $1/n$. With weights $s_\lambda(1^n)$, its column sums satisfy the exact bound

$$
\frac{s_\lambda(1^{n+1})}{s_\lambda(1^n)}-1
\le\frac{d}{n+1-d},
$$

with equality only at the column partition. Subtracting $I/n$ leaves an entrywise nonnegative remainder. Its norm gives a positive inverse estimate for $2d<n+2$; the unique equality column rules out a kernel at the remaining endpoint. No finite matrix has been constructed to obtain this conclusion.

A nonzero rectangle kernel would therefore contain a nonzero translation-invariant homogeneous vector of degree at least $\lceil p/2\rceil+1$. This excludes a whole parameter-dependent degree band, while leaving the higher-degree Cartan multiplicity maps unresolved.

## 10. Complete second-normal blocks for the odd original split

For odd $p=2s+1\ge3$ at the original split $p+(2p-1)$, the first normal map vanishes. The [new second-normal theorem](../work/projected-power-second-normal.md) computes the actual next map in a centered direction supported on the larger cluster:

$$
\mathcal Q_w=[M_2-M_1R],\qquad M_0R=M_1|_{\ker M_0}.
$$

The image-elimination term $M_1R$ is essential and is included throughout. On every original kernel type $P_i(T_A)\otimes P_{p-i}(T_B)$, the answer is a nonzero cokernel-position vector times

$$
\operatorname{id}\otimes f_w^2:
P_i(T_A)\otimes P_{p-i}(T_B)
\longrightarrow P_i(T_A)\otimes P_{p-i-2}(T_B).
$$

The scalar nonvanishing is proved directly at the boundary. In every interior block, the actual second-normal representative and the one-dimensional old image have a nonzero two-by-two determinant. Its normalization and polynomial simplifications are given explicitly and checked in independent indeterminates.

The [weighted-lowering-power theorem](../work/weighted-lowering-power.md) proves generic surjectivity of $f_w^k:P_j(T_n)\to P_{j-k}(T_n)$ when $n\ge4j-2k$. It also gives the exact rank at any two-valued weight without that stable-range assumption.

Taking the same further split of $B$ into $p-1,p$ for every block yields an exact second-normal witness rank

$$
H_p=\sum_{i=1}^{(p-1)/2}\mu_p(i)J_{p,i}>0,
$$

where $J_{p,i}$ is the explicit two-string sum in the proof. Hence

$$
\boxed{\operatorname{rank}M_{\mathrm{gen}}\ge d-K_p+H_p
\quad\text{for every odd }p\ge3.}
$$

Every original kernel type contributes positively. For all odd $p\ge5$, $H_p$ is strictly larger than the preceding explicit odd gain $G_p$. The comparison is not asserted against the optimized bound over all first-normal-corrected splits.

The exact residual for this witness consists of the internal two-string degrees zero and one, so $H_p<K_p$. This is a witness residual, not a formula for the generic second-normal kernel. Full determinant nonvanishing is still open.

## 11. Detection after the same actual base quotient

The [source-border theorem](../work/pencil-source-border.md) now makes a positive advance through the actual $CZ$ quotient, using joint incidence in the base and layer coefficients. No balancing or semistability of the quotient tensor is assumed.

For the full four-slot source $P$, every nonzero vector has unprojected coefficient-evaluation rank at least

$$
\mathcal R_s=\frac{4^{s-1}}s\operatorname{Cat}_{s+2}.
$$

The proof uses many independent torus-weight coefficient slices in every source slot. Let $\beta_s=\dim Z/\dim T<3/8$. For any closed source cone $X\subset P$, the bad actual coefficient triples with a common quotient kernel in $X\setminus\{0\}$ have closure of codimension at least

$$
2(1-\beta_s)\mathcal R_s-\dim X+1.
$$

The shared-base equation rank is exactly $2\rho+\sigma$, not the rank of two independently chosen bases. A tangent estimate for the original base tensor controls the additional $z$-source dimensions after projecting modulo the first-layer evaluation image.

Define $\Sigma_h$ as the closure of sums of $h$ isotropic primitive highest-weight atoms in their specified source slots. This is the border rank used here; it is not ordinary matrix rank. Each atom cone has dimension at most

$$
g_s=6s^2+5s+1.
$$

Consequently, with

$$
H_s^{(2)}=\left\lfloor\frac{5\mathcal R_s}{4g_s}\right\rfloor\ge1,
$$

a generic actual triple, with base injective, satisfies

$$
\boxed{\ker A\cap\ker B\cap\Sigma_{H_s^{(2)}}=\{0\}.}
$$

A one-layer version gives the threshold

$$
H_s^{(1)}=\left\lfloor\frac{5\mathcal R_s}{8g_s}\right\rfloor,
$$

which is nontrivial for every $s\ge3$. Its bad locus has codimension greater than one, enough to allow the entire pencil parameter. Thus, for the same generic base and layers,

$$
\ker(\lambda A+\mu B)\cap\Sigma_{H_s^{(1)}}=\{0\}
\quad\text{for every }[\lambda:\mu]\in\mathbb P^1.
$$

Any independent degree-one kernel source plane must therefore have its whole projective line disjoint from $\mathbb P(\Sigma_{H_s^{(1)}})$. A proportional kernel has the stronger common-vector threshold $H_s^{(2)}$. These thresholds grow exponentially without claiming to reach every source vector. Section 16 supersedes the common-vector restriction by complete vanishing; its independent critical-plane problem still retains the whole-pencil restriction here.

## 12. A specific representation-theoretic shortcut is excluded

The [symmetrization obstruction](../work/rectangle-symmetrization-obstruction.md) proves that the complete actual SL2-covariant rectangle family does not factor through ordinary symmetric multiplication for any $p\ge3$, even followed by an arbitrary target linear map. An explicit source-slot interchange gives a nonzero variance polynomial. Abstract Hermite reciprocity therefore cannot supply that particular injection argument.

The same note gives a faithful centered-evaluation comparison map under the separate-degree bound. Its connection to the actual moment operator is not proved. The degree-band theorem above remains the established positive result for the fixed operator.

## 13. Exact generic weighted-power ranks and a further second-order gain

The [generic weighted-lowering theorem](../work/weighted-lowering-generic.md) closes the previously unresolved factor-rank question. Its external input is the published Sturmfels–Xu Cox–Nagata tree-decoration theorem, after checking the actual operator duality and the generic configuration required by that theorem.

For $1\le k\le j\le N/2$, put

$$
h=N-2j,\qquad \rho=N-2j+k-1,\qquad
D_{N,j,k}=\rho+2=N-2j+k+1.
$$

For generic $w$, the kernel of $f_w^k:P_j(T_N)\to P_{j-k}(T_N)$ has dimension

$$
\boxed{
B_{N,j,k}=
\sum_{m\in\mathbb Z}
\left[
\binom N{j+mD_{N,j,k}}-
\binom N{j-1+mD_{N,j,k}}
\right].
}
$$

Equivalently, it counts length-$N$ walks from zero to $h$, with steps $\pm1$, confined to $[0,\rho]$. The sums are finite by the zero-binomial convention; no parameter enumeration is used.

The actual transpose identifies the kernel dual with $(T_N/(L,W^k))_j$. Eliminating $L$ gives $N+1$ powered linear forms in $N-1$ variables, with exponent data $(2,\ldots,2,k)$. A coordinate-and-scaling normalization shows that varying $w$ reaches the general configuration. Thus the literature theorem applies to the actual map, including after centering $w$.

Writing $\mu_N(t)=\binom Nt-\binom N{t-1}$ in the primitive range and setting negative indices to zero, the exact generic cokernel dimension is

$$
\sum_{a\ge1}
\left[\mu_N(j-aD_{N,j,k})-
\mu_N(j-k-aD_{N,j,k})\right].
$$

Consequently $N\ge3j-k$ implies generic surjectivity, improving the direct two-valued sufficient range $N\ge4j-2k$. At the adjacent boundary $N=3j-k-1\ge2j$, the generic cokernel is exactly one-dimensional.

For the original odd split $p=2s+1$, define

$$
\kappa_{p,i}=B_{2p-1,p-i,2},\qquad
\widehat K_p=\sum_{i=1}^s\mu_p(i)\kappa_{p,i}.
$$

Combining these exact generic factors with the already computed actual map $[M_2-M_1R]$ proves

$$
\boxed{\operatorname{rank}Q_{\rm gen}=K_p-\widehat K_p,\qquad
\operatorname{rank}M_{\rm gen}\ge d-\widehat K_p.}
$$

One generic centered B-direction realizes all factors simultaneously. For every odd $p\ge5$, this strictly improves the fourth-batch second-order gain $H_p$:

$$
(K_p-\widehat K_p)-H_p
\ge(p-1)\left[\operatorname{Cat}_{s+1}^2-4^s\right]>0.
$$

The proof compares the exact top-block kernels: the old two-valued witness had $\operatorname{Cat}_{s+1}^2$, whereas the generic level-two walk count is $4^s$.

Every $\kappa_{p,i}$ is positive, so the second-normal residual is still nonzero. Moreover, every B-only curve keeps the A weights equal; the inherited Vandermonde identity makes its full determinant identically zero. A full-rank witness must also split A, or use a different family.

There is a stronger obstruction even when both clusters move. The [new Smith-order consequence](../work/projected-power-normal-order.md) proves that a hypothetical full-rank formal deformation from this split has largest positive Smith exponent at least $\lceil\nu_p/K_p\rceil$. In particular, full elimination through every order

$$
h\le
\left\lfloor\frac{3p(p-1)(5p-2)}
{2(3p-1)(3p-2)}\right\rfloor
$$

is impossible. This cutoff grows linearly with $p$; for all $p\ge3$, second order cannot suffice. Thus mixed-cluster second-order work may improve ranks, but a uniform determinant proof from this collision point requires higher-order control or a different witness.

## 14. The actual quotient now excludes unrestricted noncritical complexity

The [new rank-profile theorem](../work/pencil-rank-profile.md) writes the source as

$$
P=P_0\oplus P_1,\qquad
P_0=\Lambda^{2s}W/\mathbb CL^s,\qquad
P_1=Y_b\oplus Y_c\oplus E
=(\Lambda^{2s-1}W)^2\oplus\Lambda^{2s-2}W.
$$

For a vector $(a,v)$, let $r_0,r_1$ be its critical and noncritical coefficient-evaluation ranks before quotienting, and let $\rho$ be the dimension of their combined image. For a generic actual base and two layers, every nonzero common quotient kernel satisfies

$$
\boxed{r_1<\rho/4,\qquad r_1<r_0/3.}
$$

In particular, the entire $P_1$ contains no common kernel, with no border-rank restriction.

The key new argument fixes one source component and differentiates the full coefficient kernel along the other component. Its projection has exact codimension $\rho-r_{\rm other}$. The original balanced channel tensors therefore bound affine source fibers, which are then inserted into the same shared-base incidence. The base image is retained throughout.

For any critical closed cone $X\subset P_0$, a common kernel in the whole cylinder $X\oplus P_1$ has bad-locus codimension at least

$$
\varepsilon_s\mathcal R_s-\dim X+1,\qquad
\varepsilon_s=2(1-\beta_{\rm base})-\beta_{\rm rest}>\frac56.
$$

Thus critical atomic border rank up to

$$
J_s=\left\lfloor\frac{5\mathcal R_s}{6g_s}\right\rfloor
$$

is excluded even when the remaining components have arbitrary complexity. The threshold is nontrivial for $s\ge3$; the zero-critical branch is covered for every $s\ge2$.

There is also a whole-pencil theorem without any border-rank bound. For the same generic actual base and layers, every member $\lambda A+\mu B$ is injective on each of

$$
Y_b\oplus Y_c,\qquad Y_b\oplus E,\qquad Y_c\oplus E.
$$

The direct actual joint map with $C$ has Gram sum less than $23/24$ or $7/8$; its bad-locus codimension exceeds one and therefore permits the full projective pencil parameter.

These fifth-batch subspaces contain no polynomial kernel with all source coefficients inside them. Section 16 strengthens their whole-pencil injection to the full $P_1$ and eliminates every common constant kernel. Only independent critical-plane degree-one sources remain to be controlled.

## 15. Detected highest weights of quadratic degree and full source strings

Put $n=p-1$, $D=n(n+1)$ and $b=\lceil p/2\rceil$. The [new symbolic witnesses](../work/projected-power-centered-witnesses.md) prove nonzero actual images for three families of translation-invariant symmetric inputs:

- Centered power sums $C_m^\ell$, with $m\ell\le n$.
- Subdiscriminant powers $\mathfrak D_{k+1}^{\,\ell}$, with $2k\ell\le n$.
- Mixed products $\mathfrak D_{k+1}^{\,\ell}C_k^j$, with $k\ge2$, $\ell,j\ge1$, and $k(2\ell+j)\le n$.

Here $\mathfrak D_r=\sum_{|I|=r}\Delta(X_I)^2$. The subdiscriminant family reaches highest-weight degree $\lfloor n/2\rfloor(\lfloor n/2\rfloor+1)$, which is quadratic in the parameter. The mixed family also supplies higher odd degrees. The proof evaluates the fixed polynomial operator on a symbolic roots-of-unity alphabet with zeros; the exact moment contraction has an explicit positive scalar bound. It is not a numerical physical instance.

The [string-injection lemma](../work/projected-power-string-injection.md) uses only degree preservation and $e_Y\Psi_p=\Psi_pe_X$. Any source submodule whose highest-weight space is detected is entirely detected: a nonzero derivative-invariant kernel would contain a highest vector. Thus the previous low-degree theorem extends to the full SL2 submodule generated in degrees at most $b$, and also proves injectivity in the reflected high band

$$
D-b\le d\le D.
$$

If $\operatorname{part}(d)$ counts partitions, that canonical detected submodule has dimension

$$
L_p=(D-2b+1)\operatorname{part}(b)
+2\sum_{d=0}^{b-1}\operatorname{part}(d).
$$

For each distinct additional highest degree supplied by the three families, one may add a whole string of dimension $D-2d+1$. The central power sums alone add $(n-b)(n^2-b)$ dimensions. That fifth-batch proof states the complete degree set and counts at most one chosen line per additional degree; individual nonvanishing is not treated as image independence. Section 17 now proves joint independence of a much larger specified monomial family at each even degree.

These are injective source submodules for the actual rectangle restriction at every distinct-weight configuration. Undetected highest-weight multiplicities and the full determinant scalar remain open.

## 16. Complete common detection and elimination of the noncritical source

The [ordered-Gram theorem](../work/pencil-ordered-gram.md) closes the entire common-constant-kernel problem for the actual symplectic-line pencil, for every $s\ge2$:

$$
\boxed{\ker A\cap\ker B=\{0\}\quad\text{on the full source }P.}
$$

The base $C$ is shared throughout. More precisely, the actual joint map

$$
\Xi:P\oplus Z^2\longrightarrow T^2,\qquad
(u,z_0,z_1)\longmapsto
(F_{\theta_0}u-C_\gamma z_0,\ F_{\theta_1}u-C_\gamma z_1)
$$

is generically injective in the full actual triple coefficient space. There is a nonempty open of fixed base values over which good first-layer pairs form a nonempty open. This is not an assertion for every base merely known to be injective.

The new general lemma treats two independent coefficient/source blocks with a common target. If their source Grams are identities, coefficient bounds are $\alpha_1,\alpha_2$, and target bounds are $\beta_1,\beta_2$, then a full coefficient-evaluation rank-$\rho$ source stratum has dimension at most

$$
\Theta\rho,\qquad
\Theta=\max\{\alpha_1+\beta_1,\ \alpha_2+\beta_1+\beta_2\}.
$$

Fixing the second source makes the projection of the full coefficient kernel to the first coefficient block have exact codimension $\rho-r_2$. That exact fiber estimate produces the ordered bound. It does not require an invariant metric on the actual quotient.

For $\Xi$, put the critical first-layer source and the first odd base channel in block one. The remaining actual slots form block two. The two independent first layers and the shared base have different repetition factors, all retained in the proof. This gives

$$
\Theta<\frac{41}{44}.
$$

On the base-injection open, the bad common-kernel locus in the actual triple parameter space has the quantitative bound

$$
\operatorname{codim}>\frac3{22}\mathcal R_s+1,
\qquad \mathcal R_s=\frac{4^{s-1}}s\operatorname{Cat}_{s+2}.
$$

The same ordered lemma proves a second theorem, strengthening the fifth-batch three-coordinate result to the whole noncritical source:

$$
\boxed{
\ker(\lambda A+\mu B)\cap P_1=\{0\}
\quad\text{for every }[\lambda:\mu]\in\mathbb P^1.
}
$$

Here $P_1=(\Lambda^{2s-1}W)^2\oplus\Lambda^{2s-2}W$. The one-layer actual joint map $[C,F_\theta|_{P_1}]$ has ordered bounds below $35/44$ and $125/144$. Its bad-locus codimension exceeds one, which permits all projective pencil directions with the same base.

Let $r=\dim(T/CZ)$, $p_1=\dim P_1$ and $k=\dim P_0$. This gives an actual vector-bundle sequence

$$
0\longrightarrow P_1\mathcal O
\longrightarrow (T/CZ)\mathcal O(1)
\longrightarrow\mathcal Q\longrightarrow0,
\qquad
\operatorname{rk}\mathcal Q=r-p_1,\quad\deg\mathcal Q=r.
$$

The full pencil kernel sheaf is canonically the kernel of $P_0\mathcal O\to\mathcal Q$. Thus the remaining degree-one test is exactly

$$
\boxed{
P_0\otimes H^0(\mathcal O(1))
\longrightarrow H^0(\mathcal Q(1))
\quad\text{injective},
}
$$

with dimensions $2k$ and $3r-2p_1$. Every remaining nonzero degree-one kernel has two independent critical-even source coefficients. The quotient bundle and its map retain the actual base and noncritical layers; no generic-bundle substitution or stability assertion is made.

## 17. Independent subdiscriminant monomials in one highest degree

The [same-degree triangle](../work/projected-power-same-degree.md) first detects independent images of $\mathfrak D_{k+1}^{a}H^\ell$, where $H=C_2=\mathfrak D_2$. The [general monomial theorem](../work/projected-power-subdiscriminant-algebra.md) extends this to every product

$$
P=H^\ell\prod_{j\ge3}\mathfrak D_j^{a_j},
\qquad \sum_{j\ge3}a_j>0,
$$

at a fixed even total degree $d$, subject to the original source bounds

$$
2\ell+\sum_{j\ge3}j(j-1)a_j=d,
\qquad
2\ell+2\sum_{j\ge3}(j-1)a_j\le n,
\qquad n=p-1.
$$

**All these actual $\Psi_p$ images are jointly linearly independent.** The proof uses three exact triangular steps: distinct-value strata isolate the largest subdiscriminant; collision coefficients separate monomials in weighted subdiscriminants through their different lexicographic leading monomials; the remaining $\mathfrak D_3$ powers are separated by falling-factorial capacity. The moment functional is not assumed positive on arbitrary nonnegative polynomials.

Write $S_{n,d}$ for the exact number of allowed monomials. The note provides its two-variable generating function. At $d_n=2\lfloor n/2\rfloor$, the separate-degree bound is automatic, and

$$
S_{n,d_n}
=[z^{\lfloor n/2\rfloor}]
\frac1{1-z}\prod_{k\ge2}\frac1{1-z^{k(k+1)/2}}-1,
$$

$$
S_{n,d_n}+1\ge 2^{(3n)^{1/3}-4}.
$$

A different uniform construction gives a larger independent family at a higher single degree. For $n\ge14$, put

$$
K=\left\lfloor\sqrt{\lfloor n/2\rfloor+9}\right\rfloor-1,
\qquad
d_K=2\left[\frac{K(K+1)(K+2)}3+K-10\right].
$$

For each $k=3,\ldots,K$, choose either $\mathfrak D_k\mathfrak D_{k+2}$ or $H\mathfrak D_{k+1}^2$ and multiply all choices. The two alternatives have equal total degree, and the maximal total separate degree is $2(K^2+2K-8)\le n$. The highest subdiscriminant index distinguishes every choice pattern. Therefore

$$
\boxed{S_{n,d_K}\ge2^{K-2}.}
$$

This explicit same-degree family has size exponential in $\sqrt n$, at degree $d_K\sim n^{3/2}/(3\sqrt2)$. The already proved source-string lemma makes the actual operator injective on a source submodule of dimension

$$
\boxed{(n(n+1)-2d_K+1)\,2^{K-2}.}
$$

These contributions hold for every distinct ambient-weight configuration through the exact rectangle evaluation map. At each degree, the bound takes the larger of the old detected line and the new monomial space unless their joint independence is proved. This sixth-batch theorem excluded a pure $H$ power; Section 20 removes that exclusion and adds fixed multiplier sectors. Full highest-weight detection and full rectangle injectivity remain open.

## 18. Exact collision blocks and an injective supercritical coupling

The [all-order cluster note](../work/projected-power-all-order-cluster.md) supplies a complete actual kernel reduction when a cluster $A$ of size $a$ has equal weights. After translating those weights to zero and writing $W=\sum_{t\in B}w_tz_t$, the constant A-degree coefficient of $h$ is

$$
h_0=S_{a,p}(W^p),\qquad
S_{a,p}=\sum_{q=0}^p
\frac{(-1)^qL_B^qf_B^q}{q!(p+1)_q}.
$$

On a B-Lefschetz component $L_B^tP_{p-t}(B)$, this filter has the exact scalar

$$
\frac{a_{\underline t}}{(p+1)_t}.
$$

For the original $a=p$ collision, it is invertible and positive. Every A-primitive source type has an explicit lift from

$$
E_i=\ker f_B^{a-2i+1}|_{(T_B)_{p-i}},
$$

and all output equations are displayed in the note. These characterize the complete kernel at arbitrary B weights, without a Taylor truncation or an unproved identification with the second-normal residual.

A new uniform auxiliary theorem proves generic injection of the actual projected-power multiplication

$$
\boxed{
P_q(T_N)\xrightarrow{\;\pi_q(W^q)\;}(T_N)_{2q}
\quad\text{whenever }N\ge3q.
}
$$

The proof uses clusters of sizes $q$ and $N-q$. The primitive coefficient recurrences have alternating signs, so the terms at each target string position all have one sign and cannot cancel. The exact available-position inequality holds for every source type when $N\ge3q$. This leaves the original critical value $N=3q-1$ unresolved.

For a double collision, take $A=\{1,2\}$, weights $\varepsilon,-\varepsilon$, and $|B|=3p-3$. With $\alpha=z_1-z_2$ and $L_A=z_1+z_2$, the complete family is

$$
h(\varepsilon)=h^{(0)}+\varepsilon p\alpha G+\varepsilon^2h^{(2)},
\qquad G=\pi_{p-1}^B(W^{p-1}),
$$

and the quadratic term is explicit. The off-diagonal linear action from the odd source is $\beta\mapsto-pL_A^2G\beta$. The auxiliary theorem proves this unquotiented map generically injective, because $|B|=3(p-1)$.

Let $M_+,M_-$ be the even and odd diagonal blocks at the collision. The odd source exceeds its target by exactly the inherited Vandermonde exponent $\kappa_p$. Consequently the inherited determinant identity gives an exact remaining criterion for $c_p\ne0$: at a generic double collision, $M_+$ is injective, $M_-$ is surjective, and

$$
\boxed{
\ker M_-\longrightarrow\operatorname{coker}M_+,
\qquad\beta\longmapsto[-pL_A^2G\beta]
\quad\text{is an isomorphism}.
}
$$

The two maximal-rank statements and this quotient isomorphism remain unproved. Injection of $G$ before quotienting does not settle them. Also, a quadratic original matrix can have a Schur complement of arbitrarily high order; the new formulas do not contradict the earlier Smith-exponent obstruction.

## 19. The actual residual source is one highest primitive representation

The [top primitive reduction](../work/pencil-top-primitive.md) strengthens the whole-pencil theorem. For $\dim W=6s+2$, $D=L^s$, and $s\ge2$, set

$$
H=P_1\oplus\bigl(L\Lambda^{2s-2}W/\mathbb CD\bigr),
\qquad X=P_L^{2s}W.
$$

On a nonempty generic open of the same actual shared-base triples,

$$
\boxed{\ker(\lambda A+\mu B)\cap H=0
\quad\text{for every }[\lambda:\mu]\in\mathbb P^1.}
$$

There is no source-complexity restriction. Primitive dimensions grow by a factor greater than four, allowing the truncated critical tensor to be balanced with coefficient Gram less than $1/4$. The two ordered incidence thresholds are less than $37/44$ and $137/144$. The bad locus has codimension greater than one, so one generic triple works for the whole projective pencil.

All polynomial kernels therefore project injectively into $X\otimes\mathbb C[x,y]$. Together with complete common-constant detection, this means that every nonzero degree-one kernel has two independent projections into this one irreducible representation.

The actual quotient sequence is

$$
0\longrightarrow H\mathcal O\longrightarrow
\bar T\mathcal O(1)\longrightarrow\mathcal Q_{\mathrm{top}}
\longrightarrow0,\qquad \bar T=T/CZ.
$$

The exact remaining test is

$$
\boxed{
X\otimes H^0(\mathcal O(1))
\longrightarrow H^0(\mathcal Q_{\mathrm{top}}(1))
\quad\text{injective}.}
$$

The source dimension is $2[\binom{6s+2}{2s}-\binom{6s+2}{2s-2}]$. The target-minus-source dimension remains the previous positive line margin; this is not a rank proof.

The critical slots $L^{s-1}\eta_0,L^{s-1}\eta_1$, with $\eta_i\in P_L^2W$, annihilate $H$ and remain independent of the new quotient. The higher critical slots do affect it. Before quotienting, their remaining tensor is

$$
R_\eta:X\to P_L^{2s+2}W,\qquad
a\longmapsto\pi(\eta\wedge a).
$$

Its generic kernel is exactly one-dimensional, by the actual singleton-sector transpose to weighted lowering. A primitive polynomial kernel generator is $\operatorname{Sp}(W)$-equivariant; its weights force its homogeneous degree $d$ to satisfy $d\ge s$. A generic projective coefficient line avoids its codimension-at-least-two common-zero locus. Thus the raw pencil has a free rank-one polynomial kernel module generated in degree $d\ge s$, and has no degree-one kernel. Neither $d=s$ nor transfer through $\mathcal Q_{\mathrm{top}}$ is asserted.

## 20. Pure terms and a fixed multiplier sector are jointly detected

Put $n=p-1$, $H=C_2=\mathfrak D_2$, and $J=C_3$. The [multiplier theorem](../work/projected-power-multiplier-sector.md) proves that, for any one fixed product

$$
Q=\prod_{t\ge2}C_t^{b_t},\qquad
q_0=\sum_{t\ge2}t b_t,
$$

all actual images of

$$
\boxed{QH^\ell\prod_{j\ge3}\mathfrak D_j^{a_j}}
$$

are jointly independent in each fixed total degree, **including the pure term with all $a_j=0$**, whenever

$$
q_0+2\ell+2\sum_{j\ge3}(j-1)a_j\le n.
$$

A more general non-pure theorem only requires a fixed symmetric translation-invariant multiplier of separate degree at most $c$ to have nonzero binary endpoints

$$
Q(0^m,1^{n-m+1})\ne0,\qquad
1\le m\le\left\lfloor\frac{n-c-2}{2}\right\rfloor.
$$

At the diagonal capacity row, the exact Bernstein moment retains only this endpoint. Centered-power products satisfy the condition; positivity of every coefficient is unnecessary.

The pure-term completion uses actual binary output alphabets at integer multiplicities $m=0,\ldots,n$. If a pure term is admissible, its total degree $d$ is at most $n$. The binary output has a polynomial extension in $m$ of degree at most $d$, so interpolation first makes any relation a formal polynomial identity. Its pure term has a nonzero constant or linear term, while every surviving $\mathfrak D_3^a$ term has exact zero order $a+1\ge2$. This isolates the pure coefficient without assigning noninteger multiplicities to an alphabet.

In particular, the even and odd sectors

$$
J^\epsilon H^\ell\prod_{j\ge3}\mathfrak D_j^{a_j},
\qquad \epsilon\in\{0,1\},
$$

have jointly independent actual images at each degree under the cost
$3\epsilon+2\ell+2\sum(j-1)a_j\le n$. For $n\ge17$, put

$$
K=\left\lfloor\sqrt{\lfloor(n-3)/2\rfloor+9}\right\rfloor-1.
$$

Multiplying each equal-degree exchange product in Section 17 by $J$ gives at least $2^{K-2}$ independent highest images at the single odd degree

$$
3+2\left[\frac{K(K+1)(K+2)}3+K-10\right].
$$

The note supplies exact counting and full-string dimension formulas. The theorem completes each specified fixed multiplier sector; it does not prove joint independence between arbitrary different $Q$ in the same degree, nor identify the detected space with the full highest-weight space.

## 21. A sharp ambient strong Lefschetz threshold

Let $a\ge1$, $N\ge2a$, and $g(w)=\pi_a((\sum w_i z_i)^a)$ in the Boolean algebra $T_N$. The [strong Lefschetz theorem](../work/projected-power-strong-lefschetz.md) proves

$$
\boxed{
N\ge3a-1\quad\Longrightarrow\quad
g(w)^k:(T_N)_r\to(T_N)_{r+ka}
\text{ has generic maximal rank for every }k,r.}
$$

For $2r+ka\le N$ the map is injective, and for $2r+ka\ge N$ it is surjective. One $a+(N-a)$ two-cluster configuration witnesses all conditions simultaneously.

At that witness the normalized primitive coefficients are
$(-1)^u h_u(1^M)$, where $M=N-2a+1$. The surviving prefix of every kth power is $(-1)^u h_u(1^{kM})$. On each separate primitive type, a feasible consecutive minor is the positive rectangular Schur value $s_{(d^\ell)}(1^{kM})$. The proof checks the row interval and $\ell\le kM$, including the boundary $N=3a-1$. Frobenius duality supplies the surjective half.

The threshold is sharp for all primitive coefficients, not only projected powers. If $2a\le N\le3a-2$, then $L^{N-2a+1}g=0$, while
$2(N-2a+1)+a\le N$. Thus a nonzero source lies in a range requiring injection, and no primitive degree-$a$ element can have this property.

At $N=3a$, multiplication gives an ambient isomorphism $(T_N)_a\simeq(T_N)_{2a}$. At the original critical value $N=3a-1$, it gives an ambient surjection with

$$
\dim\ker(g:(T_N)_a\to(T_N)_{2a})
=\binom{3a-1}{a-1}=\dim P_a(T_N).
$$

The critical determinant still asks whether this kernel intersects $P_a$ trivially. Ambient maximal rank does not answer that transversality question, and the two-cluster witness does not satisfy it.

## 22. Primitive Frobenius nondegeneracy and a smaller collision matrix

The [primitive Frobenius theorem](../work/projected-power-primitive-frobenius.md) separately proves: if $a,k\ge1$, $N\ge2a$, and $N-ka=2r\ge0$, then

$$
\boxed{(x,y)\longmapsto[z_{[N]}]\,g(w)^kxy
\quad\text{on }P_r(T_N)\times P_r(T_N)}
$$

is generically nondegenerate. It uses a uniform two-cluster witness: every top-degree term on each separate primitive type has the same sign, and one explicit term is nonzero. This primitive restriction is not inferred merely from ambient nondegeneracy.

In particular, $(N,a,k,r)=(3p-1,p-1,1,p)$ gives a nondegenerate auxiliary form on the original primitive source. Its multiplier has degree $p-1$ and is not identified with the original degree-$p$ multiplier.

For the double collision put $q=p-1$, $|B|=3q$, $G=\pi_q^B(W^q)$, $V=P_q(T_B)$, and $Q=(T_B)_{2q+1}$. The theorem gives the actual direct sum

$$
\boxed{(T_B)_{2q}=GV\oplus f_BQ.}
$$

Define $P_G,R_G$ by $x=GP_Gx+f_BR_Gx$. Their only weight-dependent inverse comes from the independently proved nondegenerate primitive form. Keep the actual even source $E=\ker f_B^3|_{(T_B)_{q+1}}$ and its three multiplication rows $M_+\phi=(a_0,a_1,a_2)$. With $H=S_{2,p}(W^p)$ and $D=M_-:V\to Q$, $D\beta=H\beta$, define

$$
\boxed{
\mathcal T_H\phi=(a_0,a_1,R_Ga_2,HP_Ga_2):
E\longrightarrow(T_B)_{2q+2}\oplus Q^{\oplus3}.}
$$

This map is square, of dimension
$\binom{3q}{q-2}+3\binom{3q}{q-1}$; it eliminates the entire odd source $V$ from the original square test. For the normalized actual first normal
$N:\ker D\to\operatorname{coker}M_+$, there are exact sequences

$$
0\to\ker M_+\to\ker\mathcal T_H\to\ker N\to0,
$$

$$
0\to\operatorname{coker}N\to\operatorname{coker}\mathcal T_H
\to\operatorname{coker}D\to0.
$$

Hence the original three requirements—injectivity of $M_+$, surjectivity of $M_-$, and invertibility of the actual quotient normal—are equivalent to invertibility of $\mathcal T_H$. No diagonal rank is assumed in deriving these sequences.

The direct sum does not identify the old even image with $f_BQ$. The remaining generic invertibility of $\mathcal T_H$, and therefore $c_p\ne0$, is unproved.

## 23. The exact obstruction for a single symplectic two-form power

The [symplectic-power kernel theorem](../work/symplectic-power-kernel.md) records a limitation of a natural structured coefficient family. For $s\ge2$, $\dim W=6s+2$, $D=L^s$, and generic $A\in\Lambda^2W$,

$$
\boxed{
\dim\ker\left[
\mu_{A^s}:\Lambda^{2s}W/\mathbb CD
\longrightarrow(\Lambda W/(D))_{4s}
\right]
=\binom{6s+2}{2s-2}.}
$$

Every two-form specialization has at least this kernel dimension. Thus this family cannot supply an injective single critical-even coefficient, even before the base quotient.

The proof uses a generic simultaneous Darboux form for $L,A$ and decomposes into singleton sectors. The actual joint-map cokernel is dual to
$f_{w^{-1}}:P_r(T_N)\to P_{r-1}(T_N)$, with $N-3r=j-2$ in the sector with $2j$ singletons. The established generic weighted-lowering theorem gives the exact rank, including the one-dimensional zero-singleton defect. The source quotient by $\mathbb CD$ cancels that exceptional dimension. The remaining sector multiplicities sum to the displayed binomial coefficient by
$(1+2x+x^2)^{3s+1}=(1+x)^{6s+2}$.

This is a theorem about two-form powers, a proper subfamily of the full critical coefficient space. It asserts neither a common kernel for two coefficients nor a degree-one pencil kernel, and it is not a counterexample to RC.

## 24. The raw kernel covariant has exact degree $2s$

The [kernel covariant theorem](../work/pencil-kernel-covariant.md) strengthens the degree bound in Section 19 to an equality. For $E=P_L^2W$, $X=P_L^{2s}W$ and $\dim W=6s+2$, it explicitly constructs

$$
\kappa_s:E\to X,\qquad \deg\kappa_s=2s,
\qquad \pi(\eta\wedge\kappa_s(\eta))=0,
$$

with coordinate gcd one. The whole polynomial kernel of the universal raw tensor is generated by this covariant.

The construction uses the specified singular nonsymmetric Jack polynomial indexed by $(2^s,0^{2s+1})$ at Dunkl parameter $-1/(s+1)$. Its subset orbit gives a Boolean primitive vector. An actual multiplication/Dunkl product identity, followed by the exclusion of the adjacent singular isotype, proves its kernel equation. Matrix powers of the relative symplectic endomorphism and Pfaffian characteristic coefficients then give a polynomial extension to all primitive two-forms. Both the diagonal and full-space gcd arguments are proved; no rational extension across a discriminant is presumed.

For a generic actual pair,

$$
\boxed{
\ker_{\mathbb C[x,y]}(xR_{\eta_0}+yR_{\eta_1})
=\mathbb C[x,y]\kappa_s(x\eta_0+y\eta_1)
\simeq\mathbb C[x,y](-2s).
}
$$

Thus its degree-$m$ homogeneous kernel dimension is exactly
$\max(m-2s+1,0)$. This is a complete raw source-kernel count in every polynomial degree. The independent inputs of Dunkl and their parameter hypotheses are identified in the proof and source manifest.

The actual eliminated-image intersection is still unproved. The raw result cannot be passed through $\mathcal Q_{\mathrm{top}}$, and the fixed higher-critical contribution cannot be omitted.

## 25. The ambient forced kernel is exact, even below the threshold

Let $a\ge1$, $N\ge2a$, $M=N-2a+1$, and $g=\pi_a(W^a)$. The [forced-kernel theorem](../work/projected-power-forced-kernel.md) proves, for $0\le c<M$ and $\alpha=M-c$,

$$
\boxed{
\ker(L^cg:(T_N)_r\to(T_N)_{r+a+c})
=L^\alpha(T_N)_{r-\alpha}
\quad\text{if }2r+a+c\le N.
}
$$

In the opposite half, the exact generic image is

$$
\boxed{
\operatorname{im}(L^cg)
=\ker[L^\alpha:(T_N)_{r+a+c}\to(T_N)_{r+a+c+\alpha}].
}
$$

The generic ranks are therefore respectively

$$
\binom Nr-\binom N{r-\alpha},
\qquad
\binom N{r+a+c}-\binom N{a-1-r}.
$$

Primitivity forces the displayed inclusions for every coefficient. At one actual two-cluster witness, the multiplier's coefficient prefix becomes
$(-1)^u h_u(1^\alpha)$. A Schur minor of size $\min(\ell,\alpha)$ attains exactly the rank remaining after the universal kernel on every separate primitive type. This proves equality and simultaneous genericity.

The same argument also proves the stronger higher-power assertion

$$
\boxed{
L^cg^k:(T_N)_r\to(T_N)_{r+ka+c}
\text{ has generic maximal rank for all }k\ge2,\ c\ge0,
}
$$

for every $N\ge2a$. In its injection half, the source width is automatically at most $kM-c$, so the full Schur minor is nonzero. Consequently the earlier strong Lefschetz threshold is entirely a first-power obstruction. These ambient results do not determine the original critical primitive intersection.

## 26. The actual cluster coefficient and the critical annihilator graph

For a nonempty zero-weight cluster $A$ in the original $3p-1$ sites, the [cluster coefficient theorem](../work/projected-power-cluster-coefficient.md) proves that the actual

$$
H=S_{a,p}(W^p),\qquad a=|A|\ge1,
$$

has generic maximal rank in every ambient multiplication degree and every power on $T_B$, whenever $|B|\ge p$. This uses the actual filtered coefficient; it is not replaced by a primitive element of $T_B$.

At a pair collision, set $q=p-1$, $|B|=3q$, $G=\pi_qW^q$, $J=\pi_{q-1}W^{q-1}$, and
$\mathscr R=\sum w_i-\sum w_i^2\partial_{w_i}$. The exact same-weight identity is

$$
H=\pi_{q+1}W^{q+1}
+\frac{2(q+1)}{q(q+2)}L\mathscr RG
+\frac{q}{(q+2)^2(q+3)}L^2\mathscr R^2J,
$$

with the first primitive term interpreted as zero at $q=1$. Common translation of all B weights fixes $G,J,P_G,R_G$ and makes $H$ a specified quadratic polynomial in the translation parameter. Its leading term is

$$
\frac{q(q+1)}{(q+2)(q+3)}t^2L^2J.
$$

The corresponding leading term of $f_B^2H$ is a nonzero scalar times $t^2J$. This proves ambient all-power maximal rank and the permitted primitive Frobenius nondegeneracy for the actual $f_B^2H$, while keeping every coefficient tied to the same weights.

Return to $N=3p-1$ and $h=\pi_p(W^p)$. Section 25 gives

$$
\ker(Lh:T_{p-1}\to T_{2p})=\mathbb CL^{p-1},
$$

$$
\operatorname{im}(Lh)
=\{x:[z_{[N]}]xL^{p-1}=0\}.
$$

The latter is a fixed hyperplane. All branches $hL^j:T_{p-j}\to T_{2p}$, $1\le j\le p-1$, have the exact kernel $\mathbb CL^{p-j}$. Combining the first statement with ambient surjectivity determines the actual primitive projection:

$$
\boxed{
0\to\mathbb CL^p\to\operatorname{Ann}_p(h)
\xrightarrow{\pi_p}h^\perp\to0.
}
$$

The remaining primitive kernel is precisely the kernel of

$$
\Theta_h:h^\perp\to T_{p-1}/\mathbb CL^{p-1},
\qquad Lh\,\Theta_h(k)=hk.
$$

This graph slope uses an independently proved nondegenerate quotient form. Its invertibility remains unproved and is equivalent to the original critical determinant target.

The note also computes the odd collision block's exact kernel at the two-cluster witness. For $p\ge3$, that witness has odd cokernel dimension at least $p-2$, despite its ambient maximal ranks. Thus the new ambient theorems do not silently establish the restricted collision conditions.

## 27. Positive compression detects an exponential Schur-Q space

The [odd-algebra compression theorem](../work/projected-power-odd-compression.md) gives a new mechanism for the actual fixed rectangle operator. In stable symmetric-function notation its exact lift is

$$
\mathcal T_nF=\sum_{r=0}^n
\frac{e_r[2X]h_r^\perp F}{\binom{2n}{r}},
\qquad n=p-1.
$$

Let $\Gamma=\mathbb C[p_1,p_3,p_5,\ldots]$, let $\rho$ discard even-indexed power sums, and give it the positive Hermitian norm
$\langle p_\lambda,p_\mu\rangle_\Gamma
=\delta_{\lambda\mu}2^{-\ell(\lambda)}z_\lambda$. The actual normalization yields

$$
\boxed{
\langle F,\rho\mathcal T_nF\rangle_\Gamma
=\sum_{r=0}^n\binom{2n}{r}^{-1}
\|h_r^\perp F\|_\Gamma^2
\ge\|F\|_\Gamma^2,\qquad F\in\Gamma.
}
$$

This is positivity of a compression. To use it beyond stable total degree, the proof tests with $G=\sigma_{1/2}F$ in the Hall inner product and requires $G$ to be orthogonal to the finite-variable evaluation kernel. Here $\sigma_2$ duplicates an alphabet, so $\sigma_2(p_j)=2p_j$.

The criterion proves joint injectivity on the actual source space

$$
\boxed{
\mathcal A_n=\operatorname{span}\{
\operatorname{ev}_{n+1}\sigma_2Q_\lambda:
\lambda\text{ strict},\ \lambda_1+\lambda_2\le n\}.
}
$$

The empty partition is included, and $\lambda_2=0$ for a one-part partition. Schur dominance bounds the duplicated separate degree by $\lambda_1+\lambda_2$; odd-mode involution invariance bounds the Hall test's Schur length. Both finite-variable requirements are therefore proved, rather than inferred from stable injectivity.

Its exact dimension is

$$
\boxed{
\dim\mathcal A_n=
\begin{cases}
2^{M+1}-1,&n=2M,\\
3\cdot2^M-1,&n=2M+1.
\end{cases}
}
$$

The proof gives an exact degree enumerator and an explicit common-degree family. Put $h_0=\lfloor n/4\rfloor$ and $r_0=\lfloor h_0/2\rfloor$. Choose $r_0$ of the disjoint pairs $\{i,2h_0+1-i\}$, $1\le i\le h_0$, as the parts of $\lambda$. Every resulting source has degree $r_0(2h_0+1)$, and their actual images are jointly independent. Their number satisfies

$$
\boxed{\binom{h_0}{r_0}\ge\frac{2^{h_0}}{h_0+1}.}
$$

This is exponential growth in $n$ at a specified single degree. **These are detected source vectors, not claimed highest-weight vectors.**

For any detected $U\subseteq V_d$ with $d\le D/2$, $D=n(n+1)$, the proof supplies the valid degree lift

$$
\mathcal L_{j,d}
=f^{j-d}(e^{j-d}f^{j-d}|_{V_d})^{-1},
\qquad d\le j\le D-d.
$$

Derivative covariance proves injectivity on each $\mathcal L_{j,d}U$. Their graded sum has dimension $(D-2d+1)\dim U$, but is not asserted to be an SL2 submodule. Overlaps between lifts from different initial degrees or between older families are handled by a degreewise maximum, not by adding dimensions. Full rectangle injectivity and the remaining highest-weight spaces remain open.

## 28. The actual pencil detects the raw kernel core and covariant secant cones

The [actual-core theorem](../work/pencil-kernel-core.md) goes beyond the raw minimal-index calculation. Retain $X=P_L^{2s}W$, the eliminated source $H$, and the same actual base image. Set

$$
R_s=\binom{2s}{s-1}\operatorname{Cat}_{s+2},\qquad
\delta_s=\min\left\{
\frac{8s+5}{12(4s+3)},
\frac{14s^2+133s+105}{15(4s+3)(4s+5)}
\right\},\qquad M_s=\lfloor\delta_sR_s\rfloor.
$$

For **any fixed** primitive two-form coefficient pair and any prescribed $U\subset X$ with $\dim U\le M_s$, generic remaining actual coefficients satisfy

$$
\ker(\lambda A+\mu B)\cap(H\oplus U)=0
\quad\text{for every }[\lambda:\mu]\in\mathbb P^1.
$$

The same base is used in every direction. The proof strengthens the top evaluation-rank floor by retaining all independent Darboux weight sectors, then applies an affine version of the ordered incidence estimate. The higher critical coefficients remain shared between $H$ and $U$; their action on a fixed top source is an affine offset, not a new independently variable tensor.

The coefficient vectors of

$$
\kappa_s(x\eta_0+y\eta_1)=\sum_{i=0}^{2s}x^{2s-i}y^ik_i
$$

are now proved linearly independent. Their span $U_\kappa$ has dimension $2s+1$, the raw kernel curve is rational normal, and the explicit budget contains this whole span for every $s\ge2$. Thus the actual pencil detects the full raw kernel core, including its osculating vectors, even after compensation by $H$ and the same base image.

There is a further actual quotient

$$
0\to(H\oplus U_\kappa)\mathcal O
\to\bar T\mathcal O(1)\to\mathcal Q_\kappa\to0.
$$

Writing $r=\dim\bar T$, $h=\dim H$, its rank is $r-h-(2s+1)$ and its degree is $r$. The remaining degree-one map is exactly

$$
(X/U_\kappa)\otimes H^0(\mathcal O(1))
\longrightarrow H^0(\mathcal Q_\kappa(1)).
$$

It remains unproved. The new quotient depends on the two-form pair, so the pair is no longer independent after this quotient is fixed. The earlier $\mathcal Q_{\rm top}$ reduction remains an alternative when that independence is needed.

The same incidence proof applies to any prescribed closed cone of affine dimension at most $M_s$. For

$$
\mathcal C_\kappa=\overline{\kappa_s(P_L^2W)},\qquad
e_s=9s(2s+1),\qquad r_s=\left\lfloor\frac{M_s}{e_s}\right\rfloor,
$$

it excludes the entire $r_s$-secant cone of $\mathcal C_\kappa$ from all nonzero pointwise kernel top projections, with arbitrary $H$ compensation. This cone is independent of the actual two-form pair. The threshold is nonzero for every $s\ge4$, and

$$
M_s\sim\frac{14}{15\pi}\frac{16^s}{s^2},\qquad
r_s\sim\frac7{135\pi}\frac{16^s}{s^4}.
$$

The nonlinear cone exclusion does not form a quotient bundle and does not exclude arbitrary independent top-source planes.

## 29. Balanced primitive forms are nondegenerate, with a precise positivity boundary

The [balanced Frobenius theorem](../work/projected-power-balanced-frobenius.md) treats

$$
g=\pi_a(W^a)\in P_a(T_N),\qquad N\ge2a,\qquad
ka+c+2r=N,
$$

and the form

$$
\mathcal B_{k,c}(x,y)=[z_{[N]}]L^cg^kxy,\qquad x,y\in P_r.
$$

For $k=1,a>2r$, the multiplier itself vanishes by the primitive string. In every other permitted case the form is generically nondegenerate. One actual two-cluster witness works simultaneously for all permitted exponents, and the nondegeneracy open meets the distinct real locus.

The proof uses the exact coefficient prefix

$$
[L_C^uL_D^{ka+c-u}]L^cG^k
=(-1)^u h_u(1^{k(N-2a+1)-c})
$$

and noncancellation on every separate primitive pair. Its exact signature at the witness has sign $(-1)^{(k+1)a+i+j}$ on the $(i,j)$ pair type. The nondegenerate form yields the actual splitting

$$
(T_N)_{N-r}=L^cg^kP_r\oplus f(T_N)_{N-r+1},
$$

with an explicit rational projection using only the proved primitive inverse.

For the first power, the linear map

$$
v\longmapsto B_v=\pi_r\star M_{L^cv}|_{P_r},
\qquad v\in P_a,\quad a\le2r,
$$

is faithful and has trace zero. Hence **every nonzero real primitive $v$ gives an indefinite form**, including nongeneric values. Choosing different real weights or multiplying the form by a nonzero real scalar cannot make it positive definite. This boundary does not prevent the proved nondegeneracy.

In the actual pair collision, this supplies the additional nondegenerate form with multiplier $LJ$ on $P_q(T_{3q})$. In the original critical dimension it supplies the nondegenerate form with multiplier $Lh$ on $P_{p-1}(T_{3p-1})$. Neither is a replacement for the unresolved multiplication by $h$ on $P_p$.

## 30. A same-weight intersection removes the entire lowest even collision source

The [new collision reduction](../work/projected-power-collision-reduction.md) proves, on $T_{3q}$ with the original common weights,

$$
L^2Ju=Gv,\qquad
u\in P_{q-1},\quad v\in P_q
\quad\Longrightarrow\quad u=v=0.
$$

This is a joint intersection theorem. At a uniform $q+2q$ cluster witness, the exact consecutive-primitive identity is

$$
L^2J=\frac{\lambda_J}{\lambda_G}\,
G\left(L_D+\frac{2(q+1)}qL_C\right).
$$

The known ambient isomorphism for $G$ reduces a putative intersection to primitivity of the last linear factor times $u$. Its lowering is

$$
2(q+2)(1-E_C/q)u,
$$

which is invertible on degree $q-1$. Therefore $R_GL^2J:P_{q-1}\to Q$ is injective.

Along the actual common-weight translation, $G,J,P_G,R_G$ are fixed, and all three terms of $a_2$ give

$$
R_Ga_2(L^2u;w+t)
=\kappa_q(q+1)(2q+3)t^2R_G(L^2Ju)+O(t),
\qquad
\kappa_q=\frac{q(q+1)}{(q+2)(q+3)}.
$$

Thus the actual block $\mathcal B_H=R_Ga_2(L^2\,\cdot)$ is generically injective. Choose a proved rational left inverse $\ell_H$, set

$$
\Pi_H=I-\mathcal B_H\ell_H,\qquad
K_H=\ker\ell_H,\qquad
\iota_H(u)=u-L^2\ell_HR_Ga_2(u),
$$

and put $E_0=P_{q+1}\oplus LP_q$. The new square is

$$
\mathcal S_H:E_0\to T_{2q+2}\oplus Q\oplus K_H\oplus Q,
$$

$$
\mathcal S_Hu=
\bigl(a_0(\iota_Hu),\ a_1(\iota_Hu),\
\Pi_HR_Ga_2(u),\ HP_Ga_2(\iota_Hu)\bigr).
$$

Every retained row includes its actual source correction. Exact invertible row and column operations prove

$$
\boxed{\mathcal T_H\simeq
\mathrm{id}_{P_{q-1}}\oplus\mathcal S_H.}
$$

The residual square dimension is

$$
2\left[\binom{3q}{q-2}+\binom{3q}{q-1}\right],
$$

so a whole source of dimension $\binom{3q}{q-1}-\binom{3q}{q-2}$ has been removed. Under the inherited collision criterion, $c_p\ne0$ is equivalent to generic invertibility of this smaller $\mathcal S_H$, which is not yet proved.

The same note also proves the exact forced kernels and images of the actual cluster coefficient:

$$
L^pH=0,\qquad
\ker(L^cH|_{T_r})=L^{p-c}T_{r-p+c}
\quad(2r+p+c\le3p-1-a,\ 0\le c<p),
$$

with the dual image formula in the other half and maximal ranks for all second and higher powers. In particular, $LH:T_{q-1}\to T_{2q+1}$ is an actual generic isomorphism, and the primitive form of $fH$ on $P_q$ is generically nondegenerate. These additional inverses retain the same weights; they do not establish the remaining odd restriction or the final square's invertibility.

## 31. Uniform accretivity extends the complete degree band to $p-1$

The [full stable-band theorem](../work/projected-power-stable-accretivity.md) now controls all even modes as well as the odd algebra. Put $n=p-1$ and use the positive Hermitian norm

$$
\langle p_\lambda,p_\mu\rangle_{1/2}
=\delta_{\lambda\mu}2^{-\ell(\lambda)}z_\lambda
$$

on all symmetric functions. For the exact actual stable operator,

$$
\mathcal T_n=\sum_{r=0}^n\binom{2n}{r}^{-1}
M_{e_r[2X]}h_r^\perp,
$$

the theorem proves

$$
\boxed{\operatorname{Re}\langle F,\mathcal T_nF\rangle_{1/2}
\ge\frac18\|F\|_{1/2}^2\qquad(F\in\Lambda_d,\ d\le n).}
$$

The proof writes $q_r=h_r[2X]$, $q_r^\pm=(q_r\pm\omega q_r)/2$. The Hermitian part is the exact difference of the squared norms of the two adjoint multiplications. The weighted Fock estimate

$$
\|M_g^*|_{\Lambda_d}\|^2\le\binom dr\|g\|^2
\quad(g\in\Lambda_r)
$$

and

$$
\|q_r^-\|^2=\frac{r+1-\binom2r}{2}
$$

bound the entire negative contribution by $7/8$. This is positivity of the operator's Hermitian part, not a positive real moment measure.

Faithful finite-variable evaluation in these degrees proves injection of the **entire** actual source component for $d\le n=p-1$. Let $D=n(n+1)$. The full source submodule $U_n$ generated by all highest spaces through degree $n$ is jointly detected by derivative covariance, with

$$
\dim U_n=(D-2n+1)\operatorname{part}(n)
+2\sum_{d=0}^{n-1}\operatorname{part}(d),
$$

$$
\dim(U_n\cap V_j)
=\operatorname{part}(\min\{n,j,D-j\}).
$$

Thus the whole reflected degree band $j\ge D-n$ is injected as well. These counts supersede the old complete half-band and include the previous low-degree odd modes; they are not added to those overlapping counts.

At degree $n+1$, the stable operator remains strictly accretive, although finite-variable evaluation now has the one-dimensional kernel $\mathbb Ce_{n+1}$. The Hall test detects the explicit source hyperplane

$$
K_{n+1}=\left\{F\in V_{n+1}:
\langle\sigma_{1/2}F,e_{n+1}\rangle_{\rm H}=0\right\}.
$$

Consequently

$$
\boxed{\dim\ker(\Psi_p|_{V_{n+1}})\le1.}
$$

Any surviving kernel in that degree must be highest, since its derivative lies in the already injected degree $n$. The highest subspace $H_{n+1}\cap K_{n+1}$ and its complete strings can also be added safely to $U_n$. The possible final line, all higher undetected highest spaces, full rectangle injection and the critical determinant remain open.


## 32. All consecutive projected powers jointly decompose the balanced target

The [common-weight decomposition](../work/projected-power-consecutive-decomposition.md) strengthens the single intersection from Section 30 to a complete square isomorphism. For $N\ge3q$, put

$$
c=N-3q,\qquad J_r=\pi_{q-r}(W^{q-r}),\quad0\le r\le q,
\qquad G=J_0.
$$

On a nonempty generic open in the **same** weight space,

$$
\boxed{
(T_N)_{N-q}
=\bigoplus_{r=0}^qL^{N-3q+2r}J_rP_{q-r}.}
$$

The source dimensions telescope to $\binom Nq$. One actual witness $W=L_C$, $|C|=q$, proves all columns jointly independent. With $X=L_C$, $Y=L_D$, $M=N-2q+1$, its exact identity is

$$
L^{2r}J_r=(\lambda_{q-r}/\lambda_q)G S_r,
\qquad
S_r=\sum_{\ell=0}^r\binom r\ell
\frac{(N-q+r+1)^{\underline\ell}}{q^{\underline\ell}}X^\ell Y^{r-\ell}.
$$

On a separate primitive pair $(i,j)$, set
$A=q-2i$, $B=N-q-2j$, $T=q-i-j$, $m=\min(A,T)$. All source columns are $S_{T-t}K_t$, $0\le t\le m$, where $K_t$ is the normalized primitive lift. Their complete coefficient determinant is

$$
\boxed{
(-1)^{m(m+1)/2}
\prod_{k=1}^m
\frac{(q+A-k+1)^{\underline k}(A+B+1-k)^{\underline k}}
{q^{\underline k}A^{\underline k}}\ne0.}
$$

A finite fractional-linear substitution turns coefficient row $k$ into a degree-$k$ polynomial in $\lambda_r=r(r+M)$ with positive leading coefficient. The resulting Vandermonde determinant proves the formula, including every separate type. This is a joint determinant argument; pairwise intersections alone would not suffice.

Using the independently proved balanced splitting along $L^cGP_q$, the result also gives

$$
\boxed{
\bigoplus_{r=1}^qP_{q-r}\overset\sim\longrightarrow(T_N)_{N-q+1},
\qquad(u_r)\longmapsto\sum_{r=1}^qR_{L^cG}L^{c+2r}J_ru_r.}
$$

For the actual collision at $N=3q$, this supplies the exact complement

$$
Q=R_GL^2J_1P_{q-1}\oplus K_0,
\qquad K_0=\bigoplus_{r=2}^qR_GL^{2r}J_rP_{q-r},
\qquad\dim K_0=\binom{3q}{q-2}.
$$

All these projected powers and quotient coordinates remain fixed under common weight translation. If $\ell_0$ is the first coordinate projection and $\mathcal B_H$ is the actual lowest even block, then $\ell_0\mathcal B_H$ is generically invertible by its proved scalar-identity leading term. Choosing

$$
\ell_H=(\ell_0\mathcal B_H)^{-1}\ell_0
$$

makes the residual target $K_H=K_0$ fixed along that family, while retaining every source correction in $\mathcal S_H$. This is an improved coordinate system for the remaining square, not its inverse. The critical case $N=3q-1$ lacks the ambient cancellation isomorphism used here and is not covered.

## 33. An actual three-cluster point has a computable positive first-normal gain

The [new complete first-normal calculation](../work/projected-power-three-cluster-normal.md) uses the actual $q+2q$ split of B and its common translation

$$
w_C=q/(q+2),\qquad w_D=-2/(q+2),\qquad
H=\sigma_qLG,\quad \sigma_q=-4(q+1)/(q+2)^2,
\qquad q\ge2.
$$

The original colliding pair still has weight zero. After a fixed harmless scalar normalization, $H_0=LG$. The complete augmented square is

$$
\mathfrak A_H(\phi,\beta)
=(a_0,a_1,a_2-G\beta,H\beta).
$$

At this actual point its kernel, and hence the reduced square's kernel, is exactly

$$
\{(u+Lv,q^2v/4):Gu=0,\ LGv=0\},
\qquad u\in P_{q+1},\ v\in P_q.
$$

Write $\mu_m(i)=\binom mi-\binom m{i-1}$ in the primitive range, zero outside it, and set

$$
M_q=\sum_{i=0}^{\lfloor q/2\rfloor}\mu_q(i)\mu_{2q}(q-i),
\qquad
Y_q=\sum_{i=1}^{\lfloor(q-1)/2\rfloor}\mu_q(i)\mu_{2q}(q-i),
$$

$$
Z_q=\sum_{i=1}^{\lfloor q/2\rfloor}\mu_q(i)\mu_{2q}(q+1-i),
\qquad\mathcal K_q=M_q+Y_q+Z_q.
$$

Then $\mathcal K_q$ is the entire specialized kernel dimension. The full first normal in all actual B-weight directions has exact generic rank

$$
\boxed{
R_{2s}=\mu_{2s}(s)\mu_{4s}(s-1),\qquad
R_{2s+1}=\mu_{2s+1}(s)\mu_{4s+2}(s).}
$$

The calculation differentiates the complete augmented third row as
$\partial a_2-(\partial G)\beta$. It retains this cross term, the old-image cokernel, and both previous eliminations. Only the parity-boundary pair types can reach a first-normal cokernel. On them the actual map is a nonzero scalar vector times $\mathrm{id}\otimes f_w$, so the established generic weighted-lowering theorem gives the exact displayed ranks.

With $s_q=2[\binom{3q}{q-2}+\binom{3q}{q-1}]$, this proves

$$
\boxed{
\operatorname{rank}_{\rm gen}\mathcal S_H\ge s_q-\mathcal K_q+R_q,
\qquad
\operatorname{rank}_{\rm gen}M\ge\binom{3q+2}{q}-\mathcal K_q+R_q.}
$$

The second bound uses an explicit rescaling of the original pair-splitting matrix to the augmented triangular limit. No diagonal maximal-rank assumption is inserted. These are strict gains over this degeneration, not claimed to dominate every previous rank bound.

For odd $q\ge3$, the two surviving boundary source copies have normal

$$
g_0(\mathrm{id}\otimes f_w)(\mu(q)v+\nu(q)u),
\qquad
\nu(q)=\frac{(q-1)(12q^5+12q^4-51q^3-87q^2-46q-8)}{32(q+1)^3}\ne0.
$$

The note gives both scalar formulas and a positive-coefficient expansion in $q-3$. The remaining boundary kernel is therefore exactly the kernel of that displayed linear combination under $f_w$.

The bare highest source

$$
\mathcal Z_q=\bigoplus_{i+j=q+1}P_i(C)\otimes P_j(D),
\qquad\dim\mathcal Z_q=Z_q>0,
$$

has **zero complete first derivative** under every actual B-weight direction, including the source corrections. Consequently every actual analytic curve through this point satisfies

$$
\operatorname{ord}\det\mathcal S_H\ge\mathcal K_q+Z_q.
$$

The next task is its corrected second normal, together with the surviving parity-boundary combinations. A D-only direction realizes the first-normal gain but leaves a C collision and does not give a complete determinant witness.

## 34. Higher finite-evaluation defects are governed by a small centered ideal

The [highest evaluation theorem](../work/projected-power-highest-evaluation.md) passes the established stable accretivity through finite evaluation in a larger uniform range. Put

$$
n=p-1\ge2,\quad D=n(n+1),\qquad
b_n=\max\{n+1,\lfloor29n/28\rfloor\}.
$$

The stable operator $\mathcal T_n$ is strictly accretive and invertible through degree $b_n$. This uses the existing exact loss estimate; at $d/(2n)\le29/56$ its remaining positive margin is at least $4817/4572288$, with $d=n+1$ covered by the earlier sharper calculation. This cutoff is explicit and is not claimed sharp.

For the formal translation derivation $\mathsf e_a$, the new exact identity is

$$
\mathsf e_n\mathcal T_nF-\mathcal T_n\mathsf e_{n+1}F
=-(n+1)\mu_nD_{n+1}F.
$$

The boundary term vanishes on the actual rectangle source, because its separate degree is at most $n$. Thus a highest admissible source has a highest **stable** output before evaluation.

Let $I_n=\ker\operatorname{ev}_n$, and center the stable elementary coordinates at formal dimension $n$:

$$
c_j=\tau_{-p_1/n}(e_j),\qquad
J_n=I_n\cap\ker\mathsf e_n.
$$

The note proves

$$
\Lambda=\mathbb C[p_1,c_2,c_3,\ldots],\qquad
J_n=(c_{n+1},c_{n+2},\ldots)\subset\mathbb C[c_2,c_3,\ldots],
\qquad I_n=\mathbb C[p_1]\otimes J_n.
$$

For $d\le2n+1$, a basis of $(J_n)_d$ is

$$
j_\nu=c_{n+1+m_1(\nu)}\prod_{a\ge2}c_a^{m_a(\nu)},
\qquad\nu\vdash d-n-1.
$$

With the partition function zero at negative arguments, the actual highest and whole-degree kernel bounds are

$$
\boxed{
\dim(\ker\Psi_p\cap H_d)\le\operatorname{part}(d-n-1),
\qquad
\dim(\ker\Psi_p\cap V_d)\le\sum_{j=0}^{d-n-1}\operatorname{part}(j)
\quad(d\le b_n).}
$$

There is an exact remaining-kernel test, not just a dimension estimate:

$$
\boxed{\ker\Psi_p\cap H_d
=V_d\cap\mathcal T_{n,d}^{-1}((J_n)_d).}
$$

The explicitly defined highest Hall-test space annihilating every $j_\nu$ under $\langle\sigma_{1/2}F,j_\nu\rangle_{\rm H}$ is injected. For $n<d\le b_n$, its guaranteed dimension is

$$
m_{n,d}=\max\{\operatorname{part}(d)-\operatorname{part}(d-1)
-2\operatorname{part}(d-n-1)-\operatorname{part}(d-n-2),0\}.
$$

For $d\le n$, use $m_{n,d}=\operatorname{part}(d)-\operatorname{part}(d-1)$. These highest spaces propagate jointly to full source strings, giving total dimension at least

$$
\sum_{d=0}^{b_n}(D-2d+1)m_{n,d}
$$

and degree-$j$ profile $\sum_{d\le\min(b_n,j,D-j)}m_{n,d}$. The old complete stable-band module is already included, so it is not added again.

At the first new degree the remaining condition is still

$$
\ker\Psi_p\cap H_{n+1}
=V_{n+1}\cap\mathbb C\mathcal T_{n,n+1}^{-1}e_{n+1}.
$$

The possible line has not been removed. Above it, the original rectangle-admissibility question is reduced to the displayed small partition space. Full rectangle injection and the critical primitive determinant remain unresolved.

## 35. The actual pencil has a forced first-normal branch and a base-saturation obstruction

The [normal and saturation note](../work/pencil-normal-saturation.md) retains the actual base and noncritical pencil at order zero and varies only the higher-critical coefficient:

$$
\theta_a(\varepsilon)=L^{s-1}\eta+\varepsilon\tau,
\qquad a=\text{highest primitive component of }\tau.
$$

For polynomial degree $m\ge1$, its complete augmented map is $M_\varepsilon=M_0+\varepsilon M_1$. The degree-one source $q_\eta=L^{s-1}\eta$ satisfies

$$
M_0(q_\eta p)=0,\qquad M_1(q_\eta p)=M_0(ap),
\qquad p\in\mathbb C[x,y]_{m-1}.
$$

Thus the actual first normal has a forced free rank-one kernel module. The complete second class is $-[\tau ap]$ modulo $\operatorname{im}M_0+M_1\ker M_0$.

This denominator can be written exactly. Let $Y_m$ be the full target, $W_m$ the fixed actual base and noncritical image, $R_m$ the raw top primitive two-form action, $J_m=\operatorname{im}R_m$, $V_m$ the lower critical source, and

$$
\mathcal K_m=R_m^{-1}(W_m).
$$

Then the retained actual second obstruction is

$$
\boxed{
-[\tau ap]\in
Y_m\big/\bigl(J_m+W_m+\tau(V_m+\mathcal K_m)\bigr).}
$$

The raw preimages $\mathcal K_m$ and their first-order images cannot be omitted. Delaying base columns to a higher power of $\varepsilon$ does not change their saturated image or justify deleting these terms.

There is also a new uniform limitation on fixed target tests. For every fixed $F\subset T^*$ with

$$
\dim F\le B_s=\binom{4s}{2s+1},
$$

a generic actual base satisfies

$$
\boxed{C_\gamma^*|_F\text{ injective},\qquad
\Pi_F(C_\gamma Z)=F^*.}
$$

The proof identifies the odd base-channel transpose with actual wedge multiplication by a primitive dual vector, computes the highest-weight rank, obtains the uniform floor by symplectic degeneration, and applies projective incidence. It retains the $D=L^s$ quotient throughout.

In the auxiliary critical-only pencil, explicit torus-weight tests prove second-normal injection on one free degree-one module, and a five-cycle construction gives a free rank-five module for $s\ge4$, hence degree-$m$ rank $5m$. These calculations include the auxiliary problem's full first-normal ambiguity. But the generic actual base fills all of those fixed test coordinates by the theorem just stated. The tests have no nonzero functional descending to the actual quotient.

This does not prove that the actual second-normal classes vanish. It identifies why this particular detection argument fails and gives the exact base-dependent quotient that a successful second-normal proof must control. The complete first-normal kernel, the actual degree-one injection, and full RC remain open.


## Validation and next step

The [dependency-free exact check](../check/identity.py), with its [saved output](../check/identity.json), verifies polynomial identities and positivity rewritings in indeterminates. It verifies scalar algebra only. It builds no finite exterior instance and performs no numerical rank computation. The [new bivariate check](../check/second_normal.py), with [saved output](../check/second_normal.json), also verifies all four interior coefficient reductions and the nonzero second-normal determinant identity in independent $p,r$, without substituting parameter values. Proofs were cross-checked at the actual coefficient-space, projection, grading and rank-stratum steps; this is not a claim of formal verification.

The fifth batch uses direct all-parameter derivations and a newly adopted published theorem, with its exact duality, parameter normalization, exponent data and version recorded in [the generic-rank note](../work/weighted-lowering-generic.md). No finite exterior instances, numerical ranks or parameter tables were generated. Prior checks were not repeated without a changed premise.

The sixth batch adds direct general-parameter proofs of complete constant detection, full noncritical elimination, joint subdiscriminant-image independence, exact all-order collision blocks, and supercritical projected-power injection. The new actual coefficient grouping, quotient-bundle map, triangular image proof, spectral factors and pair-splitting coefficients were checked; unchanged inputs and scalar scripts were not rerun.

The seventh batch adds the five proofs in Sections 19–23. Its checks address the new actual coefficient independence, primitive covariant, interpolation degree bound, Schur minor, Frobenius restriction, collision exact sequence and sector duality. No finite parameter enumeration or numerical rank computation was performed. No new external theorem is adopted; the raw two-form corank and exact power-family obstruction use the already recorded weighted-lowering theorem and its published input.

The eighth batch adds Sections 24–27. It adopts precisely identified singular-polynomial facts of Dunkl and standard Schur-P/Q basis facts, with primary-text locations and parameter checks recorded in the new proof notes. The actual Dunkl/multiplication connection, polynomial symplectic extension, Hall-test positivity, finite-variable bounds, general forced-kernel calculation and common-weight identities are derived here. No finite parameter enumeration or numerical rank certificate was used; unchanged scalar scripts were not rerun.

The ninth batch adds Sections 28–31. The changed actual-map steps were checked at the affine incidence offset, independent Darboux sectors, closed-cone quantifiers, same-weight consecutive-primitive identity, full source correction, weighted Fock norm and finite-evaluation Hall test. The balanced forms retain their primitive and degree hypotheses; their first-power indefiniteness is stated explicitly. No new external theorem is adopted, no finite physical instance or numerical rank was computed, and unchanged scripts were not rerun.

The tenth batch adds Sections 32–35 and four complete proof notes. The new [rational-function check](../check/collision_normal.py), with [saved output](../check/collision_normal.json), verifies ten scalar identities for the actual three-cluster first normal in $\mathbb Q(q)$, including its quotient covector, both parity branches and the positive-coefficient expansion. It makes no finite parameter substitution. The actual-map derivations, all-column Vandermonde factorization, full first-normal corrections, centered evaluation ideal and saturated pencil denominator are proved in the notes. No new external theorem is adopted, and unchanged scripts were not rerun.

The [source manifest](../source.md) pins all adopted inputs and records their inherited proof status. The [continuation note](../work/continuation.md) records both actual highest primitive quotient maps, the saturated second-normal class, the common-weight quotient coordinates, the three-cluster residual second-normal task, and the explicit rectangle-admissibility spaces. The full determinant target is still $c_p\ne0$. These intermediate results are not promoted to the original all-$q$, all-$N$ RC proposition.
