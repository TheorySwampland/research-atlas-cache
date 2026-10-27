# Continuation after the third batch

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

The section-map dimension margin is strictly positive for every $s\ge2$. The line note gives exact rank-stratum incidence criteria, including the $2e-h$ equation count for independent source planes. The [new critical-even note](critical-even-detection.md) proves a two-coefficient detector with a Catalan codimension bound before the base-image quotient. For the actual quotient it proves a nonempty full-evaluation source chart and excludes generic common kernels on that chart. The proportional-pair condition is sharpened to $\dim S_\rho<2\rho$. What remains is to control lower evaluation-rank sources after quotienting and independent source-plane strata. The prequotient detector must not be transferred through $CZ$ without a new proof.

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

The normal-map note supplies explicit first-order source corrections on nonsaturated components of the original split. The next cluster target is therefore the actual second or higher Schur-complement coefficient on the residual kernel, with those correction terms retained. A bare second derivative of the multiplier would omit the image-elimination term. The separate pair-collision map from the source remains a distinct specialization.

The two remaining projected-power routes are now concrete: analyze the fixed symmetric-polynomial operator $\Psi_p$, or control the residual higher-order map after the exact normal classification. A different full-rank analytic witness is also possible. Every route must retain the actual primitive projection and its coefficient family.

For the fixed-operator route, the rectangle note proves an actual SL2-covariant family and reduces the injectivity test to translation-invariant inputs $\ker(\sum_i\partial_{X_i})$. This supplies a smaller, exact starting space. The corresponding actual maps on the remaining multiplicities are not established to be injective.

## Validation boundary

Continue with general arguments. The current [check](../check/identity.py) verifies scalar identities in indeterminates and does not build an exterior instance. No finite $(q,N)$ enumeration or numerical rank certificate is part of this attempt. The [source manifest](../source.md) distinguishes inherited hypotheses from the new proofs.
