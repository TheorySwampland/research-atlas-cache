# 33. Exact TS/ST spectral determinant for local P²

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-33) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-33).

Stable problem ID: 33. Original precision: **B**. Not included in this review of the 30 original A entries.

**Specified target.** For \(X=\operatorname{Tot}K_{\mathbb P^2}\) and every \(\hbar>0\), use the positive self-adjoint realization on \(L^2(\mathbb R)\) of the Weyl-quantized operator, with \(\hat x=x\) and \(\hat p=-i\hbar\partial_x\):
\[
O_\hbar=e^{\hat x}+e^{\hat p}+e^{-\hat x-\hat p},\qquad
[\hat x,\hat p]=i\hbar,\qquad \rho_\hbar=O_\hbar^{-1}.
\]
Establish
\[
\det(1+\kappa\rho_\hbar)
=\sum_{n\in\mathbb Z}\exp J_{\mathbb P^2}(\mu+2\pi in,\hbar),\qquad \kappa=e^\mu,
\]
with the right-hand side continued from large radius to an entire function of \(\kappa\). Fix the grand potential, quantum mirror map, worldsheet/membrane terms, \(r=3\), and B-field \(B=1\) by [Grassi–Hatsuda–Mariño 1410.3382v3, §3.1 and §4.2](https://arxiv.org/html/1410.3382v3). In particular, equations (4.17)–(4.18) fix
\[
A(\hbar)=\frac{3A_c(\hbar/\pi)-A_c(3\hbar/\pi)}4,
\]
where \(A_c\) is the explicit integral in (4.17); this normalization is not a remaining choice.

**Precision B.** The substantial unresolved specification is a joint summation/analytic-continuation prescription for the enumerative terms at every real \(\hbar\), including irrational small-divisor cases. The source's rational-pole cancellation, equations (3.38)–(3.43), does not establish convergence of the separate series for every real \(\hbar\). A fixed continuation with existence included in the conclusion could yield A; the cited formulation does not supply a complete prescription verified here.

**Scope: original conjecture / subproblem; version unspecified.** One fixed geometry, with an analytic specification still required. The target is an exact identity, beyond its genus or WKB asymptotics.

**Existing baseline.** Reviewed **2026-10-08**. [Kashaev–Mariño](https://arxiv.org/abs/1501.01014v3) establishes trace-class results and concrete spectral traces. [Mariño's 2026 lecture version, §4.2 remark 6 and §4.3](https://arxiv.org/html/2411.16211v4), distinguishes the exact determinant conjecture from its weaker asymptotic consequences; numerical tests do not identify the complete analytic function. The proof in [1603.01174](https://arxiv.org/abs/1603.01174) concerns a four-dimensional local-P¹×P¹ limit. [Brini, §1.2.2 and Corollary 4.4](https://arxiv.org/html/2509.19298v2), establishes the local-P² conifold gap through another Coulomb-gas ensemble; the relation to the TS/ST ensemble remains conjectural in that source. An all-genus expansion would not fix exponentially small spectral information. The exact all-positive-\(\hbar\) identity and the joint summation/continuation prescription therefore remain the contribution assessed here. This source refresh does not replace the outstanding dedicated formulation/status audit.

**Pure theoretical physics: Tier 2, lower †.** Establishes a complete nonperturbative spectral/enumerative identity for one local geometry once the analytic prescription is fixed. Every trace and spectral level would then be controlled by the proposed formula, beyond existing checks and asymptotics. Its contribution is the completion of this particular duality; no general construction of string theory or new method for other geometries is assumed.

**Mathematics: Tier 2, upper †.** Identifies an entire Fredholm determinant of a functional-difference operator with a precisely summed enumerative expression for every positive Planck constant. This includes spectral information invisible to an all-orders asymptotic expansion and remains a substantial analytic/enumerative bridge. Its exact content depends on the remaining summation and continuation choice.

**Cross-field contribution.** Fredholm spectral data and enumerative free energies would determine the same complete observable, once the analytic prescription is fixed.

**Limits.** No credit for all Calabi–Yau geometries or full superstring theory. The self-dual \(\hbar=2\pi\) theta-function identity is a more precise subproblem, but does not settle this target. Operator existence and finitely many verified traces also do not settle it.

**Plausible range and confidence.** Physics: Tier 2, lower–Tier 2, upper, low. Mathematics: Tier 2, lower–Tier 1, lower, low. The dagger marks the substantive formulation choices recorded above; the ranges assess the intended nontrivial version.

## Review coverage

This entry was B before this review and was not included in the requested check of the 30 original A entries. Splitting it into a separate file does not certify its well-posedness or current open status.
