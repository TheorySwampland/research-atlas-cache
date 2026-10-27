# Result

Updated: 2026-10-28 (Asia/Shanghai). Three batches: Cartan defect, actual symplectic-line maps, and projected powers.

**The exact all-$q$, all-$N$ RC proposition remains neither proved nor refuted. No new complete RC range is claimed.** The results below advance two intermediate routes by general arguments. The Cartan and bundle consequences retain the source's explicitly identified top-injection hypothesis; the new line-base theorem and two-cluster calculation have full proofs in this attempt.

## Proof-status map

| Result | Status | Exact boundary |
|---|---|---|
| Cartan homology in the last two exterior layers; two possible annihilator Betti diagonals | Proved under inherited top injection | The penultimate socle may still be nonzero |
| Socle as sections of an actual kernel sheaf; negative slope | Proved under the same setup | No codimension-one rank failure and semistability are unproved |
| Symplectic-line constant block, for every $s\ge2$ | Generically injective in the full actual coefficient space | Residual pencil still needs a degree-one kernel theorem |
| Scalar Gram criterion for that residual pencil | Proved insufficient, for all compatible metrics | Does not imply an actual kernel exists |
| Projected-power rational-vector action | Exact nonzero formula | Images of the larger rectangle family are not known independent |
| Projected-power two-cluster kernel, for every $p\ge2$ | Exact kernel and generic rank lower bound | Full determinant scalar $c_p$ remains unknown |
| First normal map at every admissible two-cluster split | Complete map and exact generic rank proved; always singular | Positive first-order rank gains leave residual kernel |
| Comparison with every unperturbed two-cluster bound | Strictly stronger generic bound for every $p\ge2$ | Full determinant remains unresolved |
| Rectangle-mode action | Exact weight-independent operator and kernel identification on the entire distinct locus | Injectivity of the fixed operator is open |
| Critical even channel | Two generic actual coefficients detect every source before the base-image quotient | No transfer through the actual quotient is claimed |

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

The [Gram obstruction](../work/line-pencil-gram-obstruction.md) establishes a limitation of the successful base-block method. After normalizing the source Gram, the residual degree-one tensor forces a coefficient Gram norm at least one, for any metrics. For the common-constant-kernel tensor, the sum of coefficient and target Gram bounds is strictly greater than one because $\dim P>\dim\bar T$. Thus the scalar condition $\alpha+\beta<1$ cannot prove either remaining statement. This is a method obstruction, not a kernel construction.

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

Separately, for every actual injective base $C$, the residual evaluation map has a nonempty full-rank source chart: the last source component $L^{s-1}$ already evaluates onto $T/CZ$. Generic coefficient pairs have no common kernel on this chart, with bad-pair closure of codimension at least $2\dim(T/CZ)-\dim P+1>0$. Thus any remaining common kernel lies in the lower evaluation-rank locus.

For proportional degree-one source pairs, their $\mathbb P^1$ ratio lies entirely in an incidence fiber and imposes no extra coefficient condition. The sufficient bound in the line note is sharpened to $\dim S_\rho<2\rho$. Independent source pairs and the lower-rank quotient strata remain open.

## Validation and next step

The [dependency-free exact check](../check/identity.py), with its [saved output](../check/identity.json), verifies polynomial identities and positivity rewritings in indeterminates. It verifies scalar algebra only. It builds no finite exterior instance and performs no numerical rank computation. Proofs were cross-checked at the actual coefficient-space, projection, grading and rank-stratum steps; this is not a claim of formal verification.

The [source manifest](../source.md) pins all adopted inputs and records their inherited proof status. The [continuation note](../work/continuation.md) records the unresolved actual pencil, the residual higher-order projected-power map, and the newly isolated $\Psi_p$ injectivity question; the full determinant target is still $c_p\ne0$. Neither is silently promoted to the original all-$q$, all-$N$ RC proposition.
