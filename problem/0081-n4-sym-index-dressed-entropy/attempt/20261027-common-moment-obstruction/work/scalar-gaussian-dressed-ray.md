# Finite Gaussian exposure of the supported dressed ray

Date: 2026-10-28. Ninth continuation. This note evaluates a **geometric** mixed pressure exactly and gives a conditional analytic route back to the original signed coefficient window. It does not evaluate the physical mixed pressure. No new numerical bound is pursued.

## The inherited supporting face

Let S(α)=ŝ_dress(α) be precisely the comparison functional fixed in the problem, extended to the closed support cone C by the same closed-sheet definition. The pinned source proves that S is upper semicontinuous on C, positive and continuous on int C, and zero on its boundary. Put
\[
 g=\frac\pi{\sqrt{15}},\qquad
 P_0=\frac{\pi\sqrt{15}}{10},\qquad
 S_0=\frac{\pi\sqrt{15}}2.
\]
The exact supporting inequality from `finite-beta-geometry.md`, equations (19)–(23), is
\[
 S(\alpha)\le g(\alpha_2+\alpha_3+\alpha_4)+P_0.
 \tag{1}
\]
Its equality set is exactly
\[
 \mathcal R=\{\alpha_A=(A,3,3,0):A\ge4\}.
 \tag{2}
\]
The unique supporting core is (7/4,3/4,3/4,9/4,9/4); zero-cost dressing is only in Q₁. In particular S(α_A)=S₀. These are properties of the prescribed algebraic comparison sheet, **not** coefficient bounds.

For A>4, no strict canonical potential β∈K exposes α_A: for any small δ>0 with A−δ≥4,
\[
 S(\alpha_{A-\delta})-\beta\cdot\alpha_{A-\delta}
 =S(\alpha_A)-\beta\cdot\alpha_A+\beta_1\delta
 >S(\alpha_A)-\beta\cdot\alpha_A.
 \tag{3}
\]
This is the scalar plateau obstruction, not an assertion that the entropy is nonconcave. A non-strict supporting plane at the scalar boundary does exist, namely (1).

## Exact mixed geometric pressure

For τ>0, u∈R and λ∈K⊥ define
\[
 \mathcal P_\tau(u,\lambda)=\sup_{\alpha\in C}
 \{S(\alpha)-\lambda\cdot\alpha_\perp
                       -\tau(\alpha_1-u)^2\}.
 \tag{4}
\]
Only the dressing coordinate is quadratically localized. The other three labels remain independent canonical variables.

This supremum is finite and attained, and is continuous in its parameters. Here is the required control at infinity, rather than an assumed compact saddle domain. The upstream finite-temperature support theorem gives, for every q>0, a finite constant ℬ(q) such that
\[
 S(\alpha)\le qT(\alpha)+\mathcal B(q),\qquad
 T(\alpha)=\alpha_2+\alpha_3+\alpha_4.
 \tag{5}
\]
For λ∈K⊥, λ·α⊥≥κ_λ T with κ_λ>0 as in the bridge note. Taking q=κ_λ/2 bounds the objective in (4) by
\[
 \mathcal B(\kappa_\lambda/2)
 -\frac{\kappa_\lambda}{2}T(\alpha)
 -\tau(\alpha_1-u)^2.
 \tag{6}
\]
This tends to −∞ off compact subsets of C. Uniform versions hold on compact parameter sets by using one positive lower bound for κ_λ and τ. Upper semicontinuity of S now gives attainment; the same uniform compactness and the continuity of each parameter-dependent objective give continuity of (4).

**Geometric theorem.** For every A≥4 and every fixed τ>0,
\[
 \boxed{\mathcal P_\tau(A,(g,g,g))=P_0,}
 \tag{7}
\]
and α_A is its **unique** maximizing charge.

Indeed, define the support defect
\[
 D_g(\alpha)=gT(\alpha)+P_0-S(\alpha)\ge0.
\]
At the parameters of (7), the objective is exactly
\[
 P_0-D_g(\alpha)-\tau(\alpha_1-A)^2.
 \tag{8}
\]
Both nonnegative losses vanish together precisely when α lies on (2) and α₁=A. The known charge α_A realizes that value. This proves uniqueness globally, not merely along the ray.

The separation is strict on every fixed exterior neighborhood: for ε>0 there is δ_ε>0 such that the objective in (8) is at most P₀−δ_ε whenever ||α−α_A||∞≥ε. This follows from (6), lower semicontinuity of D_g, and the unique zero just identified. No numerical gap is required.

The mixed pressure is differentiable at these parameters, including the onset A=4, and
\[
 \boxed{\partial_u\mathcal P_\tau(A,(g,g,g))=0,\qquad
 \nabla_\lambda\mathcal P_\tau(A,(g,g,g))=(-3,-3,0).}
 \tag{9}
\]
To prove this without assuming differentiability of S, take maximizing charges for parameters tending to the base point. Uniform compactness and upper semicontinuity make every limit a maximizer at the base point, hence α_A. Comparison with the value at α_A bounds the increment of (4) from below and above by the smooth parameter increments evaluated at α_A and at these converging maximizers. The two first-order expansions agree. Their common gradient is (2τ(α₁−u),−α⊥) at α_A, giving (9).

Thus a finite Gaussian penalty, at any positive strength, removes the canonical non-exposure of each point of the supported scalar ray. This is a theorem about the **comparison geometry**. Positivity or correct asymptotics of the exact physical pressure has not been inferred.

## Concrete coefficient-completion criterion

Use the exact physical mixed norm G_{N,τ} from [the bridge theorem](scalar-gaussian-coefficient-bridge.md), not the geometric function (4). Fix A≥4 and τ>0, and set p_A=(A,g,g,g). The theorem there proves the following sufficient condition:

If
\[
 \liminf_{N\to\infty}G_{N,\tau}(p_A)\ge P_0,
 \tag{10}
\]
and the eight signed coordinate directions obey
\[
 \limsup_{\delta\downarrow0}
 \frac{\limsup_N G_{N,\tau}(p_A+\delta v)
       -P_0-\delta(0,-3,-3,0)\cdot v}{\delta}\le0,
 \tag{11}
\]
then
\[
 \boxed{s_-(A,3,3,0)=s_+(A,3,3,0)=S_0.}
 \tag{12}
\]
The entropy calculation is exact:
\[
 P_0+\lambda\cdot(3,3,0)+\tau(A-A)^2
 =P_0+6g=S_0.
\]
In particular a differentiable all-rank physical pressure germ with value P₀ and derivatives (9) would suffice. Conditions (10)–(11) avoid requiring a full global pressure formula, a coefficient-by-coefficient asymptotic, or a Gaussian strength tending to infinity. They retain the original shrinking-window order through the concentration proof.

Alternatively, the two scalar-center tangent conditions can be replaced by a central upper bound at any weaker fixed Gaussian strength 0<τ′<τ, while retaining (10) and the six transverse tangent conditions. The geometric target remains P₀ at both strengths. This is the two-strength corollary in the bridge note.

These are still **unproved physical hypotheses**. This batch proves their implication and the exact target data, not their validity. A norm lower bound in (10) must be proved for the original signed coefficients or the exact filtered index representation; the previous deformed-cycle total-variation lower limit does not supply it.

## Why the criterion is compatible with the original conjecture

The universal original window assertion, together with the already recorded boundary-strip estimates, implies convergence of the mixed pressure to (4) in a neighborhood of every p_A. Thus the criterion is not an unrelated proposed ensemble or an extra gravitational conjecture.

Here are the details and the inherited boundary input. The source's normalized-Pieri/facet estimate, restated in `strict-modulus-canonical-equivalence-57.md`, controls the complete absolute coefficient sum in each compact facet strip by e^{nω_R(ε)+o(n)}, with ω_R(ε)→0 as ε↓0. Charge permutations and the original p↔q symmetry cover all six support facets. This input is explicitly inherited, not reproved here.

Assume for this paragraph only that s₋=s₊=S throughout int C. On any fixed compact subset of int C, the local window upper assertion supplies a finite cover by windows whose coefficient exponents are within an arbitrarily small tolerance of S at their centers. The continuous weight
\[
 w_{u,\lambda}(\alpha)=\lambda\cdot\alpha_\perp
                          +\tau(\alpha_1-u)^2
\]
varies arbitrarily little in each sufficiently small chosen window. Squared-window and absolute-window rates agree at polynomial cost. Therefore the contribution of that compact set to the mixed norm has upper exponent at most the supremum of S−w there, plus a vanishing tolerance.

The mixed norm's exact tail bound (16) in the bridge note removes the complement of {α₁≤R,T≤R} at arbitrarily negative exponential cost as R→∞. This compact set is contained in the grading bound h(α)≤5R. The inherited facet-strip bound removes its boundary collar: w≥0 on C, so weighted squares are bounded by the square of the unweighted absolute coefficient sum. That collar's upper exponent tends to at most zero. Finally, one fixed interior window supplies the matching lower mixed exponent S(α)−w(α) under the assumed original lower assertion.

Near p_A the supremum in (4) is positive, by evaluating at α_A and continuity from P₀>0. Hence the possible zero exponent of the facet collar cannot dominate. Taking rank limits first, then the finite-cover tolerance and facet width to zero, and finally R→∞ proves
\[
 \boxed{G_{N,\tau}(u,\lambda)\longrightarrow
              \mathcal P_\tau(u,\lambda)}
 \tag{13}
\]
through every integer N in that neighborhood. Convergence is locally uniform: adding τu² gives finite convex functions, and the usual finite-simplex/secant bounds upgrade their pointwise convergence on an open set to uniform convergence on compact subsets. Alternatively, the preceding cover/tail proof can be made uniform on a sufficiently small compact parameter neighborhood.

Equations (7), (9) and (13) imply (10)–(11). This establishes the necessity under the stated original conjecture and inherited facet input. Conversely (10)–(11) alone prove the original equality at the chosen ray point. They do not settle the equality at charges away from that ray or at other phase interfaces.

## A useful weaker-upper-input variant

There is also a conditional reduction requiring no prior full gravitational upper envelope. Suppose only that the **actual** coefficient upper local rate satisfies the global affine estimate
\[
 s_+(\alpha)\le gT(\alpha)+P_0\quad(\alpha\in\operatorname{int}C),
 \tag{14}
\]
with the same inherited compact facet control. At λ=(g,g,g), the mixed tail and finite-cover argument then give
\[
 \limsup_N G_{N,\tau}(u,(g,g,g))\le P_0
 \qquad(u\in\mathbb R).
\]
This scalar bound alone does **not** give the transverse derivatives in (11), because (14) is flat in transverse directions after subtracting the canonical cost. A value lower bound at one scalar center cannot, by itself, force the other three charges to be (3,3,0). The full tangent criterion or an independently proved transverse localization is still required. This records explicitly why a tempting single-value shortcut is insufficient.

## Remaining obligation

The new analytic target is the fixed-strength mixed pressure germ, not another local numerical cap on a gauge contour. Its exact strict-torus formula is in [the transform note](scalar-gaussian-transform.md). No lower bound (10), matching physical pressure limit, new coefficient equality region, or counterexample is claimed in this batch.
