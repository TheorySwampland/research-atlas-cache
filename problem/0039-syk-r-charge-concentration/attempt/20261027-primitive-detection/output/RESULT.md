# Result

Updated: 2026-10-28 (Asia/Shanghai). Five batches: Cartan defect, actual symplectic-line maps, and projected powers.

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
| Rectangle-mode action | Exact fixed operator; low and reflected high bands, full detected SL2 strings, and explicit highest-weight families of quadratic degree | Undetected highest-weight multiplicities remain open |
| Critical even channel | Two generic actual coefficients detect every source before the base-image quotient | Full-source quotient detection remains open |
| Actual base quotient | Common kernels must have dominant critical evaluation rank; full noncritical common source is excluded; three coordinate subspaces are detected throughout the pencil | Critical-dominated common sources and remaining independent planes remain open |
| Weighted-lowering powers | Exact generic rank for all $1\le k\le j\le N/2$, using published Cox–Nagata input; surjective for $N\ge3j-k$ | No all-distinct rank assertion is made |
| Odd two-cluster second normal | Complete B-direction block calculation and exact generic rank; strictly stronger than the fourth-batch witness for odd $p\ge5$ | Positive residual remains; B-only curves retain an A-cluster collision |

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

Any independent degree-one kernel source plane must therefore have its whole projective line disjoint from $\mathbb P(\Sigma_{H_s^{(1)}})$. A proportional kernel has the stronger common-vector threshold $H_s^{(2)}$. These thresholds grow exponentially, but no claim is made that they reach every source vector; high-border-rank strata remain unresolved.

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

These subspaces contain no polynomial kernel with all source coefficients inside them. Any remaining independent degree-one source plane contained in $P_1$ must project injectively to all three individual slots. The critical-dominated common-source region and the remaining independent planes are not excluded.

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

For each distinct additional highest degree supplied by the three families, one may add a whole string of dimension $D-2d+1$. The central power sums alone add $(n-b)(n^2-b)$ dimensions. The proof states the complete degree set and counts at most one chosen line per additional degree; individual nonvanishing at the same degree is not treated as image independence.

These are injective source submodules for the actual rectangle restriction at every distinct-weight configuration. Undetected highest-weight multiplicities and the full determinant scalar remain open.

## Validation and next step

The [dependency-free exact check](../check/identity.py), with its [saved output](../check/identity.json), verifies polynomial identities and positivity rewritings in indeterminates. It verifies scalar algebra only. It builds no finite exterior instance and performs no numerical rank computation. The [new bivariate check](../check/second_normal.py), with [saved output](../check/second_normal.json), also verifies all four interior coefficient reductions and the nonzero second-normal determinant identity in independent $p,r$, without substituting parameter values. Proofs were cross-checked at the actual coefficient-space, projection, grading and rank-stratum steps; this is not a claim of formal verification.

The fifth batch uses direct all-parameter derivations and a newly adopted published theorem, with its exact duality, parameter normalization, exponent data and version recorded in [the generic-rank note](../work/weighted-lowering-generic.md). No finite exterior instances, numerical ranks or parameter tables were generated. Prior checks were not repeated without a changed premise.

The [source manifest](../source.md) pins all adopted inputs and records their inherited proof status. The [continuation note](../work/continuation.md) records the remaining critical-dominated actual-pencil sources, independent source planes, mixed-cluster higher-order problem, and undetected $\Psi_p$ multiplicities. The full determinant target is still $c_p\ne0$. These intermediate results are not promoted to the original all-$q$, all-$N$ RC proposition.
