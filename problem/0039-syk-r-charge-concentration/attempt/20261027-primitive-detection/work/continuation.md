# Continuation after the fourth batch

Updated: 2026-10-28 (Asia/Shanghai). The full RC proposition remains unresolved. This is a handoff of exact proof obligations, not a claim of new RC parameter coverage.

## Route A: actual four-coefficient levelness

For $q=2s+3\ge7$, use the inherited top-injection open and the notation of [two-layer-reduction.md](two-layer-reduction.md). All lower Cartan layers are now eliminated, and levelness is exactly the vanishing of the penultimate socle. The [bundle presentation](symplectic-kernel-bundle.md) identifies that socle with $H^0(\mathcal K(1))$.

The [symplectic-line reduction](symplectic-line-pencil.md) retains the actual coefficient layers. Its base block $\mathcal C:Z\to T$ is now generically injective for every $s\ge2$ by [symplectic-line-base.md](symplectic-line-base.md). Work on the intersection of this new open with the inherited top-injection open; the intersection is nonempty in the same irreducible full coefficient space.

After quotienting by $\mathcal C Z$, the unresolved statement is:

$$
A u_0=0,\qquad A u_1+B u_0=0,\qquad B u_1=0
\quad\Longrightarrow\quad u_0=u_1=0.
$$

Here $A,B:P\to\bar T$ are the actual first-layer multiplication maps modulo the image of those same base coefficients. A single actual coefficient witness on a symplectic line suffices by openness and the general-line argument. Treating $A,B$ as freely chosen matrices would not prove this statement.

The section-map dimension margin is strictly positive for every $s\ge2$. The line note gives exact rank-stratum incidence criteria, including the $2e-h$ equation count for independent source planes. The [critical-even note](critical-even-detection.md) proves a two-coefficient detector before the base-image quotient, a nonempty full-evaluation source chart after the actual quotient, and the proportional-pair criterion $\dim S_\rho<2\rho$.

The [new source-border theorem](pencil-source-border.md) now passes through the same actual $CZ$ quotient. Every nonzero source has unprojected coefficient-evaluation rank at least

$$
\mathcal R_s=\frac{4^{s-1}}s\operatorname{Cat}_{s+2}.
$$

For a closed source cone $X$, joint incidence in the actual base and two layers gives bad-locus codimension at least $2(1-\beta_s)\mathcal R_s-\dim X+1$, where $\beta_s=\dim Z/\dim T<3/8$. The proof retains the shared base: at fixed source rank $\rho$ and projected base rank $\sigma$, the equation rank is exactly $2\rho+\sigma$. It does not transfer a prequotient detection statement through $CZ$ by assumption.

Let $\Sigma_h$ be the closure of sums of $h$ isotropic primitive highest-weight atoms in the specified source slots, and put $g_s=6s^2+5s+1$. The actual generic common kernel avoids $\Sigma_{H_s^{(2)}}$, where

$$
H_s^{(2)}=\left\lfloor\frac{5\mathcal R_s}{4g_s}\right\rfloor\ge1
\quad(s\ge2).
$$

The one-layer estimate also excludes $\Sigma_{H_s^{(1)}}$ from every member of the same generic pencil, with

$$
H_s^{(1)}=\left\lfloor\frac{5\mathcal R_s}{8g_s}\right\rfloor.
$$

This latter threshold is nontrivial for $s\ge3$. An independent degree-one kernel source pair would have its whole projective source line disjoint from $\mathbb P(\Sigma_{H_s^{(1)}})$; a proportional pair is subject to the stronger common-vector threshold. These are explicit restrictions on possible kernels, not a proof that all sources are excluded.

The next actual-pencil obligation is therefore to control high-border-rank common-source strata or independent source planes disjoint from these secant cones. A useful extension would replace the uniform evaluation floor by sharper rank estimates on those specific strata and retain the same shared-base incidence. The present argument does not establish that every source line meets the excluded cones.

The [Gram obstruction](line-pencil-gram-obstruction.md) proves that the scalar three-slot criterion $\alpha+\beta<1$ cannot handle either the degree-one kernel or the common constant kernel, even after arbitrary compatible changes of metrics. Repeating the successful base-block balancing at this stage cannot finish the argument.

A separate possible route is to prove no codimension-one rank failure and slope semistability for the actual kernel sheaf. The slope computation is complete; neither geometric hypothesis is. No generic-matrix or unrelated bundle theorem currently supplies them.

Even levelness would only establish a local primitive-detection step after the source primitive-separation input. The remaining global coefficient, incidence, normal-variation and propagation obligations must still be checked against the exact all-$q$, all-$N$ problem.

## Route B: projected powers

The actual family is

$$
M(a):P_p(T)\longrightarrow T_{2p},\qquad
k\longmapsto \pi_p\!\left((\sum_i a_i z_i)^p\right)k,
\quad T=\mathbb C[z_1,\ldots,z_{3p-1}]/(z_i^2).
$$

The source determinant identity remains

$$
\det M(a)=c_p\Delta(a)^{\kappa_p},
\qquad
\kappa_p=\frac{1}{2p-1}\binom{3p-3}{p-1}.
$$

The exact unresolved scalar statement is $c_p\ne0$ for every $p\ge2$.

The [interpolation note](projected-power-interpolation.md) supplies the rational-Vandermonde rectangle inputs. The [resultant calculation](projected-power-rectangle-operator.md) now proves their exact action through a fixed operator:

$$
\Psi_pP(Y)=\sum_{r=0}^{p-1}
\frac{e_r(Y\sqcup Y)}{\binom{2p-2}{r}}[x^r]P(Y,x),
\qquad |Y|=p-1.
$$

On every distinct-weight configuration, the actual restriction kernel is exactly $R_p[\ker\Psi_p]$. Input and output evaluation injectivity are proved, and all complementary-weight dependence has been eliminated by a resultant identity. The remaining rectangle target is injectivity of $\Psi_p$ on symmetric $p$-variable polynomials with separate degree at most $p-1$. Its moments have negative variance at generic real $Y$; a positive-real-measure argument is unavailable. A nonzero fixed-operator kernel would force $c_p=0$ for that parameter, whereas injectivity would only settle this smaller source subspace.

The [two-cluster theorem](projected-power-two-cluster.md) computes the full specialized kernel for every admissible split. The [complete normal-map calculation](projected-power-first-normal.md), using [weighted-lowering surjectivity](weighted-lowering.md), now gives its exact generic first-normal rank $R_{p;a,b}$. Only saturated even-cluster primitive blocks survive. Every split satisfies $R_{p;a,b}<K_{p;a,b}$, so first order is never sufficient for full rank; for two odd clusters the normal map is identically zero.

The [parity-transfer identity](projected-power-parity-transfer.md) proves that

$$
\operatorname{rank}M_{\mathrm{gen}}
\ge d-\min_{a,b}(K_{p;a,b}-R_{p;a,b})
>d-\min_{a,b}K_{p;a,b}
$$

for every $p\ge2$. It also gives the explicit gain $G_p>0$ over the original split. These are proved rank improvements, but the corrected kernel bound remains positive.

For odd $p=2s+1$, the [complete second-normal calculation](projected-power-second-normal.md) now evaluates that next coefficient at the original split, in every centered direction supported on the larger cluster:

$$
\mathcal Q_w=[M_2-M_1R],\qquad M_0R=M_1|_{\ker M_0}.
$$

On every original primitive kernel block it is a nonzero fixed cokernel-position vector times $\operatorname{id}\otimes f_w^2$, and distinct blocks separate. The [weighted-lowering-power theorem](weighted-lowering-power.md) proves generic surjectivity of $f_w^k:P_j(T_n)\to P_{j-k}(T_n)$ when $n\ge4j-2k$, and gives its exact rank at any two-valued weight without that inequality.

A single further split $B=(p-1)+p$ gives the simultaneous second-normal rank $H_p=\sum_i\mu_p(i)J_{p,i}$ and hence

$$
\operatorname{rank}M_{\mathrm{gen}}\ge d-K_p+H_p.
$$

Every original kernel type contributes. For all odd $p\ge5$, this exceeds the previous explicit original-split gain $G_p$; no comparison with the optimized all-split first-normal bound is claimed. The exact witness residual consists of internal two-string degrees zero and one, so $H_p<K_p$.

The next cluster targets are now: the generic ranks of $f_w^2$ outside the proved stable range; possible extra contributions from directions moving both clusters; and the next Schur-complement coefficient on the explicitly displayed residual. Any higher-order calculation must keep its source-lift and image-elimination terms. The witness residual is not asserted to persist in a generic direction. The source's separate pair-collision map remains a distinct specialization.

For the fixed-operator route, the rectangle note proves an actual SL2-covariant family and reduces any failure of injectivity to a translation-invariant homogeneous input. The [new degree-band theorem](projected-power-degree-band.md) proves

$$
\Psi_p|_{\mathscr P_{p,d}}\text{ injective for }
0\le d\le\left\lceil\frac p2\right\rceil
\quad\text{for every }p\ge2.
$$

Thus a nonzero kernel must contain a translation-invariant homogeneous input of degree at least $\lceil p/2\rceil+1$. The proof uses a Schur-positive matrix, an exact hook-content bound, and a separate equality argument at the endpoint. Beyond this band its norm estimate no longer proves injectivity.

The [symmetrization obstruction](rectangle-symmetrization-obstruction.md) rules out factoring the complete actual covariant family through ordinary symmetric multiplication. It does not prove a kernel for the fixed operator or the actual Cartan multiplicity maps. The same note gives an injective centered-evaluation comparison map

$$
P(Y,x)\longmapsto P\!\left(Y,\frac{\sum Y}{p-1}\right)
\qquad(p\ge3)
$$

under the original separate-degree bound, but no injective relation between this comparison map and $\Psi_p$ has been established. An abstract Hermite-reciprocity isomorphism does not supply that missing relation.

The remaining projected-power routes are therefore to control these higher-degree translation-invariant multiplicities, to extend the actual higher-order cluster map, or to construct a different full-rank analytic witness. Every route must retain the actual primitive projection and coefficient family. Even full rectangle injectivity would only settle that smaller source subspace; the full determinant target remains $c_p\ne0$.

## Validation boundary

Continue with general arguments. The original [check](../check/identity.py) verifies scalar identities in indeterminates. The [new bivariate check](../check/second_normal.py) independently verifies all four interior second-normal coefficient reductions and their nonzero determinant in independent $p,r$. Neither builds an exterior instance, substitutes finite parameter values, or performs numerical rank calculations. The [source manifest](../source.md) distinguishes inherited hypotheses from the new proofs. Cross-review is recorded as a mathematical check, not formal verification.
