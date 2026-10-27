# Continuation after the two batches

Date: 2026-10-27. The full RC proposition remains unresolved. This is a handoff of exact proof obligations, not a claim of new RC parameter coverage.

## Route A: actual four-coefficient levelness

For $q=2s+3\ge7$, use the inherited top-injection open and the notation of [two-layer-reduction.md](two-layer-reduction.md). All lower Cartan layers are now eliminated, and levelness is exactly the vanishing of the penultimate socle. The [bundle presentation](symplectic-kernel-bundle.md) identifies that socle with $H^0(\mathcal K(1))$.

The [symplectic-line reduction](symplectic-line-pencil.md) retains the actual coefficient layers. Its base block $\mathcal C:Z\to T$ is now generically injective for every $s\ge2$ by [symplectic-line-base.md](symplectic-line-base.md). Work on the intersection of this new open with the inherited top-injection open; the intersection is nonempty in the same irreducible full coefficient space.

After quotienting by $\mathcal C Z$, the unresolved statement is:

$$
A u_0=0,\qquad A u_1+B u_0=0,\qquad B u_1=0
\quad\Longrightarrow\quad u_0=u_1=0.
$$

Here $A,B:P\to\bar T$ are the actual first-layer multiplication maps modulo the image of those same base coefficients. A single actual coefficient witness on a symplectic line suffices by openness and the general-line argument. Treating $A,B$ as freely chosen matrices would not prove this statement.

The section-map dimension margin is strictly positive for every $s\ge2$. The line note gives exact rank-stratum incidence criteria, including the $2e-h$ equation count for independent source planes. What remains is to bound the strata for these actual multiplication maps.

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

The [interpolation note](projected-power-interpolation.md) supplies a nonzero rational-Vandermonde vector and its exact image. It also constructs a rectangle family of independent primitive input vectors. Independence of their images is still open; input independence must not be used as a rank certificate.

The [two-cluster theorem](projected-power-two-cluster.md) computes the complete specialized kernel for every split $a+b=3p-1$ with $a,b\ge p$. It gives an actual nonzero minor of size $\binom{2p-1}{p}$ and the sharper generic bound $d-K_{p;a,b}$, where $d=\binom{3p-1}{p-1}$. For the split $p+(2p-1)$ the [normal-order note](projected-power-normal-order.md) proves $d-K_p>d/3$.

At that same split, every first normal map within the weight family is singular: the forced determinant order is $\nu_p>K_p$. A one-step isomorphism from its kernel to its cokernel is therefore impossible. Higher-order elimination is not excluded. The separate pair-collision normal map from the source is not covered by this obstruction.

Concrete remaining directions are to control higher-order terms after the exact two-cluster decomposition, obtain a nonzero full minor from a different analytic specialization, or prove an exact triangular action on a sufficiently large interpolation family. Each requires the actual operator, including its primitive projection; an abstract representation isomorphism alone is insufficient.

## Validation boundary

Continue with general arguments. The current [check](../check/identity.py) verifies scalar identities in indeterminates and does not build an exterior instance. No finite $(q,N)$ enumeration or numerical rank certificate is part of this attempt. The [source manifest](../source.md) distinguishes inherited hypotheses from the new proofs.
