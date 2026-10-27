# Exact coefficient detector and a lower certificate for the localized norm

Date: 2026-10-28. Eleventh continuation. The finite interpolation theorem in [charge-stencil-noncancellation.md](charge-stencil-noncancellation.md) becomes a lower-bound tool for the original signed index by an exact Laurent insertion. This note states separately what is unconditional and what still requires a physical saddle expansion.

## Original coefficient insertion

Use the original four variables \(X=(x_1,x_2,x_3,p)\), always with \(q=x_1x_2x_3/p\), and write
\[
 \mathcal I_N(X)=\sum_{a\in\mathbb Z^4}c_N(a)X^a.
\]
For a finite polynomial \(Q(Z)=\sum_{k\in S}q_kZ^k\), define
\[
 \mathfrak D_{N,a}[Q]
 :=[X^a]\{Q(X^{-1})\mathcal I_N(X)\}
 =\sum_{k\in S}q_kc_N(a+k).
 \tag{1}
\]
This is an identity of the original graded Laurent series. On any strict physical four-torus it is also the exact Cauchy integral
\[
 \mathfrak D_{N,a}[Q]=
 \frac1{(2\pi i)^4}\int_{\mathbb T_\beta^4}
 Q(X^{-1})\mathcal I_N(X)X^{-a}
 \frac{dx_1}{x_1}\frac{dx_2}{x_2}\frac{dx_3}{x_3}\frac{dp}{p}.
 \tag{2}
\]
The complete SU(N) gauge integral may remain inside (2). Multiplication by a finite Laurent polynomial introduces no pole in \((\mathbb C^*)^4\); neither the source, the physical balance relation, nor the original SU factor is changed. On compact strict tori its growth is at most \(\|Q\|_1\) times a fixed-radius power of its degree. The insertion is an auxiliary linear functional of the original coefficient array, not a replacement observable whose entropy is being conjectured.

For every finite support S,
\[
 |\mathfrak D_{N,a}[Q]|\le
 \|Q\|_1\max_{k\in S}|c_N(a+k)|.
 \tag{3}
\]
Thus a signed lower bound for the inserted integral, with subquadratic insertion cost and subquadratic charge shifts, is a lower bound for the actual local coefficient envelope. Taking an absolute value of the gauge integrand before evaluating (2) would give only an upper bound, not the needed certificate.

## An unconditional weighted dual inequality

For n=N² and the ninth continuation's fixed parameters \(\tau>0\), \(u\in\mathbb R\), \(\lambda\in K_\perp\), put
\[
 w(x)=\lambda\cdot x_\perp+\tau(x_1-u)^2,
 \quad Z_{N,\tau}=\sum_b|c_N(b)|^2e^{-2nw(b/n)},
 \quad G_{N,\tau}=\frac1{2n}\log Z_{N,\tau}.
\]
Cauchy--Schwarz on the finite set in (1) proves
\[
 \boxed{Z_{N,\tau}\ge
 \frac{|\mathfrak D_{N,a}[Q]|^2}
 {\sum_{k\in S}|q_k|^2e^{2nw((a+k)/n)}}.}
 \tag{4}
\]
It is an exact finite-rank lower bound. The numerator is the modulus square of an already assembled signed linear functional. It is not a sum of squared gauge-sector amplitudes.

Let \(a_N/n\to\alpha\), \(\max_{k\in S_N}\|k\|_\infty=o(n)\), and \(\log^+\|Q_N\|_1=o(n)\). If
\[
 |\mathfrak D_{N,a_N}[Q_N]|\ge e^{n(s-o(1))}
 \tag{5}
\]
through all sufficiently large integer ranks, then (4) and continuity of w give
\[
 \boxed{\liminf_NG_{N,\tau}(u,\lambda)
 \ge s-\lambda\cdot\alpha_\perp-\tau(\alpha_1-u)^2.}
 \tag{6}
\]
Indeed the denominator in (4) is at most
\(\|Q_N\|_1^2\exp[2n\max_{k\in S_N}w((a_N+k)/n)]\), and the maximum tends to \(w(\alpha)\). No limit of the full norm, concentration assumption, or positivity of the index integrand is used.

For the finite separated packet theorem, take the detector Q for a maximal amplitude. Its exact output is \(A_{r,N}+O(C_N\varepsilon_N)\). Conditions (7) in the companion note therefore imply (5) and (6). This converts interference control directly into the specific lower input missing in the ninth continuation.

## Supported dressed ray

The prescribed comparison geometry fixes
\[
 \alpha_A=(A,3,3,0),\quad A\ge4,\quad
 g=\pi/\sqrt{15},\quad S_* = \pi\sqrt{15}/2,
 \quad P_0=\pi\sqrt{15}/10.
\]
At \((u,\lambda)=(A,(g,g,g))\), for every fixed \(\tau>0\), one has \(w(\alpha_A)=6g\). Consequently an actual inserted coefficient lower bound at rate \(S_*\) would imply
\[
 \liminf_NG_{N,\tau}(A,g,g,g)\ge S_*-6g=P_0.
 \tag{7}
\]
This supplies the central lower condition of [the scalar-Gaussian coefficient bridge](scalar-gaussian-coefficient-bridge.md). Its eight directional upper tangent conditions at derivative \((0,-3,-3,0)\) would then prove the original window equality at \(\alpha_A\). Alternatively, the two-strength variant may replace the two scalar tangent conditions as specified there.

Equation (7) is a conditional implication. Neither the signed inserted lower bound nor the remaining tangent conditions have been proved for the physical index in this batch. The geometric values are inherited from the pinned finite-temperature geometry and the ninth continuation, not obtained from a new index asymptotic.

## Relation to an actual saddle expansion

The algebra has a useful interpretation, but a formal critical point does not meet its hypotheses. Suppose a **complete** local asymptotic for the original coefficients has been established near an intensive charge \(\alpha\):
\[
 c_N(a)=\sum_{j=1}^{J}b_{j,N}(a/n)e^{nS_j(a/n)}
       +\mathcal R_N(a),
 \tag{8}
\]
with J fixed. For the following deduction assume:

1. Each complex action S_j is twice continuously differentiable in a common charge neighborhood.
2. At \(\alpha_N=a_N/n\), every retained nonzero amplitude satisfies \(b_{j,N}(\alpha_N+k/n)/b_{j,N}(\alpha_N)=1+o(1)\), uniformly over the finite shifts \(|k|_1\le J-1\).
3. The error in (8) on these shifts is \(o(M_N)\), where \(M_N=\max_j|b_{j,N}(\alpha_N)e^{nS_j(\alpha_N)}|\).
4. The vectors \(\zeta_{j,N}=\exp(\nabla S_j(\alpha_N))\), componentwise, are uniformly bounded and pairwise separated in the original four coordinates.

Taylor's formula yields
\[
 n[S_j(\alpha_N+k/n)-S_j(\alpha_N)]
 =k\cdot\nabla S_j(\alpha_N)+O(1/n).
\]
Together with the amplitude assumption this turns (8) on the stencil into (6) of the companion note, with an \(o(M_N)\) remainder. Thus a nonzero contributing branch of the target exponential magnitude cannot be canceled out of the original local window merely by the relative phases of the other separated branches. No strict single-saddle dominance is needed.

When S_j is the stationary value of a Cauchy action
\(\mathcal F(X,U)-\alpha\cdot\log X\), differentiation of a genuine smooth stationary branch gives
\[
 \nabla_\alpha S_j=-\log X_j,
 \qquad \zeta_j=X_j^{-1}.
 \tag{9}
\]
The stationarity terms vanish by the chain rule. A different logarithm lift adds integral multiples of \(2\pi i\), which disappear in the exponential. Hence the correct separation label is the original **four-variable fugacity point**, not a chosen lift of chemical potentials or a label for a Bethe solution.

Equation (9) is an interpretation of an already established branch. A formal black-hole action, a conditional gauge saddle, or a local cycle not known to contribute to the original coefficient integral does not prove (8). Large rank also increases the gauge integration dimension: uniform insertion asymptotics and the error in (8) must be proved rather than imported without checking from fixed-dimensional stationary phase.

For a growing number of branches, the interpolation theorem still holds under its explicit costs. But the Taylor estimate above becomes \(O(|k|^2/n)\), and amplitude variation must be controlled on the growing stencil. This note does not silently extend the fixed-J saddle corollary to that regime.

## What must be assembled before applying the detector

Two contributions with the same vector \(X_j\) have the same character \(X_j^{-k}\) on every original charge shift. Every polynomial detector therefore multiplies both by the same leading value. Their amplitudes must be summed before assigning a packet amplitude in (8). This includes gauge saddles with different eigenvalue configurations but identical physical fugacities, different chemical-potential lifts of the same point, and any unresolved current decomposition at that same point.

More exactly, for identical nodes and constant amplitudes the entire stencil depends only on their sum. If that sum vanishes, no coefficient-space linear functional can recover the individual amplitudes. A genuine nonzero higher charge jet may be treated by the confluent theorem, but its existence cannot be manufactured by relabeling the identical node.

Distinctness in all five unconstrained charges is not the criterion. The quotient coordinates are precisely \((a_1,a_2,a_3,a_4)\), and the balance relation is imposed before using (1) or (9). Conversely, agreement in the scalar fugacity alone does not force aliasing: a transverse coordinate on which the original four-vectors differ suffices in (2) of the companion note. Finite transverse shifts have no quadratic cost in (6), so the scalar-Gaussian construction does not lose this separating information.

## Research consequence and limit

The proved mechanism removes the need to bound an oscillatory cosine or a sum of finitely many distinguishable leading phases away from zero at every rank. It reduces that part of the lower-bound task to a small collection of neighboring original coefficients, or equivalently Laurent-inserted Cauchy integrals.

The remaining physical obligations are substantial and explicit: obtain a complete signed expansion or an inserted-integral lower estimate; assemble contributions sharing the same original fugacity; establish original-cycle incidence and a sufficiently small remainder; and prove the required upper entropy or tangent information. The total-variation pressure theorems of batches eight and ten address upper estimates and do not provide these lower inputs.

No original entropy region or numerical pressure bound is claimed here. The interpolation, insertion and weighted-norm identities are fully analytic. The physical application is conditional in exactly the senses above.
