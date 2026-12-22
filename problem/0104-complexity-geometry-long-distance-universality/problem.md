# 104. Exact long-distance universality of complexity geometry

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-104) · [Formulation and local exclusion](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/susskind-complexity-geometry-2026-10-25.md) · [Admission record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/susskind-atlas-admission-audit-2026-10-25.md)

Stable problem ID: 104. Refined, reviewed and admitted 2026-10-25. **Well-posedness: Version awaiting specification. Precision: B. Open status: Open in source; formulation incomplete.**

## Selected target

On \(\mathrm{SU}(2^n)\), use normalized-trace-orthonormal Pauli generators and the right-invariant length

\[
L_J[U]=\int\left[\sum_PJ_{n,\operatorname{wt}(P)}h_P(t)^2\right]^{1/2}dt,
\qquad i\dot U U^\dagger=\sum_Ph_PP.
\]

Anchor \(J_{n,1}=J_{n,2}=1\). Let \(d_{J,n}\) be the resulting Riemannian distance, and \(d_{H,n}\) the Carnot–Carathéodory distance using only weight-one/two directions with the same quadratic cost. Endpoints must be reached exactly, with no added qubits.

The selected target is an exact comparison for a quantitatively bounded, substantive penalty schedule on a specified macroscopic endpoint domain:

\[
d_{J,n}(I,V)\le d_{H,n}(I,V)
\le C\,d_{J,n}(I,V)+a_n,
\qquad V\in\mathcal E_n,
\]

where \(C\) is independent of \(n\) and the additive term is negligible relative to the distance throughout the advertised regime. The [formulation record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/susskind-complexity-geometry-2026-10-25.md#source-contract-and-the-surviving-question) fixes the geometric objects and specifies what a nonvacuous completion must supply.

By monotonicity, a successful comparison would also control every more expensive schedule retaining the same low-weight costs: \(d_{J,n}\le d_{J',n}\le d_{H,n}\).

**Scope:** candidate formalization / exact-distance subproblem of Brown–Freedman–Lin–Susskind universality. Typical long geodesic cut times, equality of growth slopes, efficient classical compilation and the bulk complexity dictionary are separate claims.

## Why the statement remains B

**Precision B.** Three substantive choices remain:

1. A fixed schedule or quantitative growth envelope, excluding an unconstrained cliff approximation that makes existence uninformative.
2. The macroscopic endpoint domain, or an explicitly specified probability law and typicality statement.
3. The size-dependent cutoff and additive discrepancy, with an asymptotically nonempty long-distance regime.

The displayed contract is a template until those choices are made. The endpoint set cannot be defined by the desired inequality itself.

## An excluded sharpening, now part of the baseline

The [complete local argument](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/susskind-complexity-geometry-2026-10-25.md#why-the-attractive-all-endpoint-a-formulation-fails) excludes the following tempting version:

\[
J_{n,k}=x^{2(k-2)}\ (k\ge3),\qquad
d_{H,n}\le C d_{x,n}+A n^p
\quad\text{for all endpoints and all sufficiently large }n,
\]

for any constants \(x>1,C,A,p\) independent of \(n\).

The proof packs exponentially many separated small diagonal weight-\(k\) evolutions into a bounded \(d_x\)-ball. A finite sampling construction bounds the covering entropy of a horizontal ball of radius \(L\) by \(O(n^2(L+1)^2\log n)\). Choosing fixed \(k>2p+2\) gives a contradiction. Cross-block two-body controls are fully allowed, so the proof does not assume additivity over subsystems.

This is an internally checked deduction recorded to prevent admission of a false open candidate. It is not a located published resolution or a refutation of the full BFLS program. Dimension-dependent penalties and independently restricted macroscopic/typical endpoint statements remain distinct possibilities.

## Current literature status

[BFLS, Nature 2023](https://www.nature.com/articles/s41586-023-06460-3), Conjectures 1–2 and Methods, motivates the surviving question. [Brown, 2205.04485v3](https://arxiv.org/html/2205.04485v3) distinguishes finite-error polynomial comparison from exact linear comparison. The earlier survey's binomial-metric approximate circuit argument is also baseline; it does not solve this exact-distance target.

The October 25 search and applicability review found no completion of the surviving program, whose schedule/domain contract remains unfinished. The canonical status is **Open in source; formulation incomplete**. The excluded all-endpoint statement has its own local refutation status and receives no active ID.

## Current significance

These assessments concern a complete affirmative exact comparison for a substantive schedule and macroscopic domain, with the direct monotonicity consequence. **†** marks the unfinished choices.

**Pure theoretical physics: Tier 2, lower†.** The result would identify which large-complexity predictions are robust under changes in microscopic interaction costs, beyond computational-power equivalence. A narrow endpoint class or a nearly cliff-like schedule could substantially reduce that advance. **Plausible range: Tier 3 upper–Tier 2 upper; low confidence.**

**Mathematics: Tier 2, upper†.** A uniform exact comparison of Riemannian and bracket-generated distances on growing unitary groups would add structure beyond diameter estimates and approximate simulation. The upper subdivision depends on the breadth of the final contract. **Plausible range: Tier 2 lower–upper; low confidence.**

A counterexample to a final macroscopic statement must be assessed at its actual scope; the local exclusion above does not inherit the affirmative rating of the broader program. A useful next step is to select and audit one dimension-dependent binomial schedule, preserving the distinction between the different schedules in the sources.
