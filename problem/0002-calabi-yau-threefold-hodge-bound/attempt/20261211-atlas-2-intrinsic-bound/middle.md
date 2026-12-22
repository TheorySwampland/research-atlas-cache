# Uniform control of the middle Betti number

**Status.** Proposed proof in this attempt. See the [review record](review.md) for the scope of the checks. The conditional application of the general OpenAI rank theorem was already in the [previous unit](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds-2/work/conditional-top-form-hodge-bound.md). The purpose here is to remove the dependence on that general rank theorem, its higher-dimensional inputs, and numerical semiampleness. The argument still uses the diagonal method of OpenAI, specialized and checked in [diagonal.md](diagonal.md), and the fibre case of Engel–Filipazzi–Greer–Mauri–Svaldi. An independent AI review on 2026-12-12 UTC checked the three notes, including the hypotheses of the main citations, and found no blocking gap. The two incidence arguments and the precise base ideal have since been made explicit. The external theorems themselves have not been audited in full. No Lean or human verification is claimed.

**Proposition.** For the entire [class in the question](../../problem.md), $b_3(X)$, hence $h^{2,1}(X)$, is bounded by an absolute constant.

**Proof.** Take a small full deformation of $X$ over a simply connected ball. The base is smooth by Bogomolov–Tian–Todorov. All nearby fibres are projective. Indeed a polarization extends locally since $H^2(\mathcal O)=0$, and ampleness is open. The two structure-sheaf vanishings persist by semicontinuity. A relative holomorphic volume form exists locally and stays nowhere vanishing, by base change for $H^{3,0}$ and properness. Here one can also obtain $h^{3,0}=1$ from constancy of the holomorphic Euler characteristic and the two vanishings. The Betti numbers stay constant by differentiable local triviality.

In a flat marking let $W$ be a proper rational subspace of $H^3(X,\mathbf Q)$. The locus where the volume line is in $W_{\mathbf C}$ is analytic and proper. Otherwise differentiating a local generator gives the entire $F^2$ inside $W_{\mathbf C}$ since contraction with the volume form identifies the full tangent space $H^1(T_X)$ with $H^{2,1}$. Rationality would then give $\overline{F^2}$ as well. Their sum is all of $H^3$. The same proof includes the rigid case where the volume and its conjugate already suffice. Avoid the countable union over $W$ and denote the resulting fibre by $U$. Then $T(U)=H^3(U,\mathbf Q)$ in the notation of [the diagonal estimate](diagonal.md).

Apply the following dichotomy to $U$ itself. This avoids any assumption that a fibration or a nef class on the original source deforms with it.

* If a smooth projective flop model of $U$ admits a fibration, [Engel et al., Corollary 8.3 and Definition 2.1 (CY)](https://arxiv.org/pdf/2507.00973v1) bound these models. Hodge symmetry identifies the required vanishing of differential forms, which is birationally invariant on the smooth models. Smooth stratification of a bounded projective family bounds its smooth-fibre Betti numbers. [Batyrev](https://arxiv.org/abs/alg-geom/9710020) transfers them to $U$.
* Otherwise choose any ample integral $H$ on $U$. Multiply by a positive rational so that $h^3\in[1,2]$. The [threefold estimate](positivity.md) gives $\epsilon(h;x)\ge1/6>1/7$ very generally. The [smooth diagonal argument](diagonal.md) bounds the rank of $T(U)$ absolutely.

In both cases $b_3(X)=b_3(U)$ is bounded. No condition on the fundamental group is used. $\square$

## What the middle bound leaves to prove

Combined with [Xu, Theorem 1.3](https://arxiv.org/pdf/2611.30618v1) and the fibre result, this bounds the requested sum for the union of the finite-marked-chamber case and the case with a fibred smooth projective flop model. The only possible escaping sequence has $\rho\to\infty$, infinitely many marked chambers and no fibred smooth projective flop model. This reduction concerns the original threefolds, since the proposition already applies to the whole class. In particular the reduction does not assume that their very general deformations have the same chambers.

The subsequent [Picard argument](proof.md#reduction-to-large-minimum-volume) treats the nonfibred case with any number of marked chambers. It does not require the cited chamber theorem or the middle bound.
