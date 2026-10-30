# Source electric form and bulk mass response

## Goal

Continue the **revised, vacuum-relative** small-positive-mass sine-law problem in `ACACIA0047/adjoint-qcd2`, with continuum limit before circumference limit before mass limit. The target is a positive common coefficient in

\[
T_{N,k}(m,g)/(gm)\longrightarrow c_N\sin(\pi k/N),\qquad c_N>0.
\]

## Approach

Develop the missing source electric construction and quantify the remaining mass-response selection problem. Parallel analytic routes concern the SU(4) current source, SU(4) defect-channel minima, and the occupied affine-grade scale relevant to SU(2) mass coherence. A separate collar estimate identifies which genuine endpoint moments would suffice to preserve the bulk tangent class.

## Status

First research batch completed on 2026-10-31 (Asia/Shanghai). Four new analytic results are recorded below, with complete local derivations and explicit imported premises. The revised conjecture remains unresolved. This attempt imports the reference unit's continuum/tangent framework as a stated premise; it does not independently certify that long proof chain. No spatial lattice diagonalization, DMRG, or numerical tension fit is used.

## Conclusion

A Cartan Hardy estimate localizes the mass-coherence problem at the full occupied scale; the SU(4) current source now admits a closed auxiliary electric form; and the SU(4) sine-shape error is exactly a difference of two minimizing-channel defects. A physical endpoint/reclosure construction and a positive occupied-scale fermion pairing remain necessary.

## Scope and provenance

Started on 2026-10-30, Asia/Shanghai. Working directory: `problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/`.

The working repository's read-only `problem.md`, inspected at `ad807e36513ad7fa5078a01292e55df2b4eb6242`, still uses bare link-zero N-ality zero as reference. The reference repository at `dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81` contains two units:

* `adjoint-qcd2-sine-law` gives a negative resolution of that older convention, subject to its recorded review status.
* `adjoint-qcd2-sine-law-2` continues the revised problem, with bare link-zero N-ality `s_N+k`, where `s_N=0` at odd rank and `s_N=N/2` at even rank.

Owner requested continuation of the reference repository's objective. Accordingly this attempt follows the second unit's revised input, and records this scope explicitly without editing either problem statement or either reference unit.

Primary task entry: [revised ENTRY.md](https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/ENTRY.md).
Authoritative revised statement: [input](https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/input/66-adjoint-qcd2-sine-law.md).
Reference progress and proof map: [STATUS.md](https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/STATUS.md).

The current reference record derives ordered spectral limits and finite nonnegative bulk slopes, while retaining nonvanishing and the all-rank sine profile as open. These are imported research claims with their own hypotheses and outstanding review, rather than external theorems established anew here.

## Result

| Record | New conclusion | Remaining premise or gap |
| --- | --- | --- |
| [Occupied-scale localization](work/mass-coherence.md) | A multi-oscillator Cartan Hardy inequality gives a uniform logarithmic inverse-grade bound at scale \((gL)^2\). The unweighted SU(2) opposite-sign pair measure is tight on that scale, and every rescaled limit lies on the positive diagonal. | Imports the reference's actual current budget and sign construction. Positive mass is now an occupied-annulus lower-bound problem; that lower bound is not proved. |
| [Source electric form](work/source-electric.md) | A representation-independent affine Coulomb tail bound constructs a closed auxiliary SU(4) current/rotor source form with compact resolvent at fixed circumference and exact cup energy/time-evolution intertwining. | Imports current induction and the calibrated winding. The full-CAR seam, canonical electric interpretation at the cut, and physical reclosure remain open. |
| [Defect response](work/defect-response.md) | The eight-point SU(4) hypergroup has phase orbits of size \(4n\), \(n\leq6\), with mass-character multiplicity \(n-1\). A saturated conditional Haar atom fixes the eight-phase sine profile; on the full tangent class, \(g(\alpha_{4,2}-\sqrt2\alpha_{4,1})=\delta_0-\delta_1\). | Physical application needs the actual charged tangent lift. Neither the required atom saturation nor equality/strictness of the selection defects follows from positivity alone. |
| [Adaptive collar](work/adaptive-collar.md) | Given a legitimate selectable-width physical reclosure, subextensive endpoint half-Casimir moment is sufficient. A trace-norm localization estimate preserves the physical-band mass density. | The endpoint action, admissible isotypic instrument, and complete collar estimate are explicit hypotheses; they have not been established for the canonical source. |

For the detailed Chinese synthesis and next task, read [progress.md](output/progress.md).

## Continuation

1. Use the source current form to identify the actual compact endpoint action at the cut, then prove a selectable-width reclosure estimate. A sufficient endpoint target is \(\langle\sqrt{1+C_{\rm endpoint}}\rangle=o(gL)\); global Sugawara only gives a borderline \(O(gL)\) estimate.
2. On the SU(2) sign-reduced tangent family, prove positive conductance on one fixed annulus of the occupied supercharge scale. The pair-localization step is now available and need not be rederived.
3. Once the actual SU(4) charged channel exists, evaluate its two mass-selection defects. Equality proves the sine shape; a separate strict selection inequality proves a nonzero coefficient. No full vacuum classification is required by this criterion.

Only this attempt directory is authored or published. The working `problem.md`, reference input, and both reference units remain unchanged.
