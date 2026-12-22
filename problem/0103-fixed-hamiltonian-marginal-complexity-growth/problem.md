# 103. Uniform marginal complexity growth for a fixed Hamiltonian

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-103) · [Exact formulation and audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/susskind-fixed-hamiltonian-growth-2026-10-25.md) · [Admission record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/susskind-atlas-admission-audit-2026-10-25.md)

Stable problem ID: 103. Formulated, reviewed and admitted 2026-10-25. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

## Specified proposition

Use the full contract and equation (S1-M) in [the formulation record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/susskind-fixed-hamiltonian-growth-2026-10-25.md#1-specified-proposition). On \(n\) qubits draw the exactly-two-body Pauli Hamiltonian once,

\[
H_n=\sqrt{\frac{n}{9\binom n2}}\sum_{\operatorname{wt}(P)=2}J_PP,
\qquad J_P\ \text{independent real standard Gaussians},
\]

and retain the same coefficients at every time. Let \(C^{(n)}_{1/10}(U)\) be the minimum number of arbitrary two-qubit gates on the original wires approximating \(U\) in operator norm to error \(1/10\). Ancillas and measurements are excluded; classical preprocessing is free; global phase is included in the error.

Prove or refute the assertion that there exist an integer \(a\ge1\) and \(0<c<\log2\) such that

\[
\lim_{n\to\infty}
\sup_{n^{a+1}\le t\le e^{cn}}
\Pr_J\!\left[
C^{(n)}_{1/10}(e^{-itH_n})<\frac{t}{n^a}
\right]=0.
\]

All times in this supremum are deterministic, chosen independently of \(J\). The lower endpoint makes the required gate count at least \(n\). Constants are existentially quantified once for the entire sequence. The record fixes every remaining convention and the exact negation criterion.

**Scope:** candidate formalization / quantitative lower-bound subproblem of the Brown–Susskind second-law expectation. This is uniform marginal typicality. It permits exceptional Hamiltonians that depend on time and does not assert a simultaneous all-time bound, monotonicity, an exact slope or a gravitational complexity dictionary. Tonelli and Markov give the direct consequence that typical Hamiltonians violate the bound on vanishing time mass for any preselected deterministic probability measure on the window.

## Formulation and current-status audit

**Precision A.** The finite objects, probability law, clock, gate model, error, quantifier order and completion criterion are fixed. The audit checks measurability, Gaussian tails, the order-one local clock, the odd-\(n\) Kramers degeneracy and the distinction between recurrences and failure at a prescribed time.

[Lee–Pilatowsky-Cameo–Choi, 2609.26885v2](https://arxiv.org/html/2609.26885v2), Theorem 1 and Corollary 1, supplies an announced fixed-Hamiltonian late-time complexity baseline. Its infinite-time density and separated-increase conclusions do not imply this finite-window quantitative envelope. Its generic finite-range hypotheses also cannot be imported into the exact two-body ensemble without checking the antiunitary symmetry. The [detailed audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/susskind-fixed-hamiltonian-growth-2026-10-25.md#4-current-literature-and-applicability-check) distinguishes current random-circuit theorems, nonlocal random matrices and simulation hypotheses.

We adopt the named paper's stated results as a **conditional knowledge baseline**, without certifying its proof. **‡** in the ratings denotes that condition; the proposition itself assumes none of its conclusions. The bounded October 25 literature search found no scope-matching resolution, but does not independently establish openness of this authored version. Its status remains **Status uncertain**.

## Current significance

These are affirmative assessments of the displayed proposition beyond the specified baseline.

**Pure theoretical physics: Tier 2, lower‡.** A quantitative lower envelope across an exponential time window would constrain shortcuts in autonomous many-body dynamics beyond eventual large complexity. The polynomial loss, marginal quantifiers, absence of a temperature-selected state and absence of a gravitational identification limit the conclusion. **Plausible range: Tier 2 lower–upper; medium confidence.**

**Mathematics: Tier 2, upper‡.** This would provide constant-error nonuniform circuit lower bounds for a highly correlated evolution family, with probability control uniform over a large deterministic-time interval. No credit is assigned for unknown proof methods or an unproved complexity-class separation. **Plausible range: Tier 2 lower–upper; medium confidence.**

A negative answer must negate the existential constants at the stated asymptotic probability scope. Its value depends on whether it exposes broad shortcut dynamics or only an exceptional-time obstruction; the [record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/susskind-fixed-hamiltonian-growth-2026-10-25.md#5-significance-of-the-specified-assertion) separates those outcomes. The survey's earlier provisional physics Tier 2 upper assessment is superseded for this narrower, baseline-adjusted version.

Existing [#5](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/05-syk-sine2-universality.md) and [#63](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/63-syk-strong-subsystem-eth.md) concern different SYK observables and imply neither direction of this assertion. The next status check should test quantitative finite-time Hamiltonian results against this exact ensemble and quantifier order.
