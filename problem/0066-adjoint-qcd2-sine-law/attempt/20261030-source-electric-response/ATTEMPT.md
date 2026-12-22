# Source electric form and bulk mass response

## Goal

Continue the **revised, vacuum-relative** small-positive-mass sine-law problem in `TheorySwampland/adjoint-qcd2`, with continuum limit before circumference limit before mass limit. The target is a positive common coefficient in

\[
T_{N,k}(m,g)/(gm)\longrightarrow c_N\sin(\pi k/N),\qquad c_N>0.
\]

## Approach

Develop the missing source electric construction and quantify the remaining mass-response selection problem. Parallel analytic routes concern the SU(4) current source, SU(4) defect-channel minima, and the occupied affine-grade scale relevant to SU(2) mass coherence. The continuation uses the exact current-ground equation for fractional inverse moments, retains a genuine compact complement action in matter extraction, and classifies the eight-phase selection problem quantitatively.

## Status

Two research batches completed on 2026-10-31 (Asia/Shanghai). The first was published in commit [c554c9e](https://github.com/TheorySwampland/research-atlas-cache/commit/c554c9e5ab82790ab29a34e287a63bd26ea7ba61). Four further analytic notes now strengthen its estimates and identify the precise remaining physical interface. The revised conjecture remains unresolved. This attempt imports the reference unit's continuum/tangent framework as a stated premise; it does not independently certify that long proof chain. No spatial lattice diagonalization, DMRG, or numerical tension fit is used.

## Conclusion

The actual SU(2) current ground now has every fractional inverse-grade moment below the critical exponent one, and its specified sign family has a polylogarithmic total splitting bound. The SU(4) matter source admits a genuine compact complement action with a circumference-independent Casimir moment, supported by a local current-variance form inequality. The eight-phase hypergroup problem is completely parameterized, with sharp sine-ratio stability bounds and a local conditional-expectation-valued adjoint identity. Positive occupied-annulus pairing and the canonical source cut/bridge Ward identity remain unproved; these upper bounds and local algebraic results do not establish the sine law.

## Scope and provenance

Started on 2026-10-30, Asia/Shanghai. Working directory: `problem/0066-adjoint-qcd2-sine-law/attempt/20261030-source-electric-response/`.

The working repository's read-only `problem.md`, inspected at `ad807e36513ad7fa5078a01292e55df2b4eb6242`, still uses bare link-zero N-ality zero as reference. The reference repository at `dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81` contains two units:

* `adjoint-qcd2-sine-law` gives a negative resolution of that older convention, subject to its recorded review status.
* `adjoint-qcd2-sine-law-2` continues the revised problem, with bare link-zero N-ality `s_N+k`, where `s_N=0` at odd rank and `s_N=N/2` at even rank.

Owner requested continuation of the reference repository's objective. Accordingly this attempt follows the second unit's revised input, and records this scope explicitly without editing either problem statement or either reference unit.

Primary task entry: [revised ENTRY.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/ENTRY.md).
Authoritative revised statement: [input](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/input/66-adjoint-qcd2-sine-law.md).
Reference progress and proof map: [STATUS.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/STATUS.md).

The current reference record derives ordered spectral limits and finite nonnegative bulk slopes, while retaining nonvanishing and the all-rank sine profile as open. These are imported research claims with their own hypotheses and outstanding review, rather than external theorems established anew here.

## First batch

| Record | New conclusion | Remaining premise or gap |
| --- | --- | --- |
| [Occupied-scale localization](work/mass-coherence.md) | A multi-oscillator Cartan Hardy inequality gives a uniform logarithmic inverse-grade bound at scale \((gL)^2\). The unweighted SU(2) opposite-sign pair measure is tight on that scale, and every rescaled limit lies on the positive diagonal. | Imports the reference's actual current budget and sign construction. Positive mass is now an occupied-annulus lower-bound problem; that lower bound is not proved. |
| [Source electric form](work/source-electric.md) | A representation-independent affine Coulomb tail bound constructs a closed auxiliary SU(4) current/rotor source form with compact resolvent at fixed circumference and exact cup energy/time-evolution intertwining. | Imports current induction and the calibrated winding. The full-CAR seam, canonical electric interpretation at the cut, and physical reclosure remain open. |
| [Defect response](work/defect-response.md) | The eight-point SU(4) hypergroup has phase orbits of size \(4n\), \(n\leq6\), with mass-character multiplicity \(n-1\). A saturated conditional Haar atom fixes the eight-phase sine profile; on the full tangent class, \(g(\alpha_{4,2}-\sqrt2\alpha_{4,1})=\delta_0-\delta_1\). | Physical application needs the actual charged tangent lift. Neither the required atom saturation nor equality/strictness of the selection defects follows from positivity alone. |
| [Adaptive collar](work/adaptive-collar.md) | Given a legitimate selectable-width physical reclosure, subextensive endpoint half-Casimir moment is sufficient. A trace-norm localization estimate preserves the physical-band mass density. | The endpoint action, admissible isotypic instrument, and complete collar estimate are explicit hypotheses; they have not been established for the canonical source. |

The first-batch Chinese synthesis is [progress.md](output/progress.md).

## Second batch

| Record | New conclusion | Remaining premise or gap |
| --- | --- | --- |
| [Fractional inverse moments](work/annular-response.md) | For the exact positive current ground, with \(D_h=1+G_h^2\), \(K\asymp gL\), \(\operatorname{Tr}(X_L^2D_h^{-\beta})\leq e^{C_0\beta}(1-\beta)^{-C_1}K^{-2\beta}\) for \(0\leq\beta<1\). The canonical sign pair inherits polynomial low-pair tails and a total splitting \(O(g\log^B(e+gL))\). | Uses the exact ground equation, not merely vanishing excess density. The critical inverse moment and positive annular affinity are not proved. This is not an improvement on the separate optimal odd-gap trial bound. |
| [Genuine complement transport](work/endpoint-transport.md) | A local two-output unitary gives a full ordinary target factor and a genuine SU(4) complement action. Translation-averaged cup outputs satisfy \(\langle Q_{\rm c}^2\rangle\leq C[1+(g\ell)^2]\). A current-only smooth electric estimate gives \(\langle\overline E_\ell^2\rangle\leq C[1+(g\ell)^{-2}]\). | These are the actual matter complement and auxiliary electric observable. Their canonical two-anchor identification still needs the nonperiodic cut-frame boundary Ward identity, electric-core intertwining and inherited form-domain comparison. |
| [Local current variance](work/local-current-variance.md) | A state-independent local form inequality bounds \(J(f)^2\) by the local shifted stress and explicit smearing norms. It transfers by local normality to the punctured source and controls mixed collar-current second moments without a global ordinary-spin source extension. | This supplies an analytic moment estimate; a smooth charge by itself is not a compact endpoint action, and a local bound alone does not cancel a global rotor coefficient. |
| [Joint selection and stability](work/joint-selection.md) | The positive eight-phase profiles are exactly \((-1,-b_1,-t,-b_3)\), \(q\leq t\leq1\), \(r\leq b_1,b_3\leq t/r\). Sharp envelope stability and the local conditional-expectation-valued adjoint identity are proved. Physical detailed balance would give \(t=b_1b_3\). | Physical flux/phase-selector realization, mass-character multiplicity, atom saturation and nonzero amplitude remain dynamical inputs. A commuting mirrored action alone does not force the desired orbit or ratio. |

Here \(r=\sqrt2-1\), \(q=r^2\); the displayed eight-phase classification is per positive orientation, with reversed and competing branches treated explicitly in its note. The detailed Chinese continuation is [continuation.md](output/continuation.md).

## Continuation

1. Identify the source's actual cut-frame holonomy multiplication and electric derivative so that the Gauss identity with a nonzero boundary term is valid. Then implement the two-anchor core-preserving bridge map. The new complement and smooth-electric moments provide its analytic inputs; a fresh Haar bridge in a product state is not the transformed physical bridge. A fixed-width physical absorption estimate may use a bounded first Casimir moment; the optional half-Casimir criterion still requires its stated full adjustable-width hypothesis.
2. On the actual SU(2) sign family, obtain a positive lower bound for conductance on one fixed occupied annulus. Fractional inverse moments and the nearly volume-independent upper splitting estimate do not supply this lower bound. At exponent one the present weighted Schur proof is critical.
3. Preserve the two-sided conditional-expectation identity through the charged gauge/flux lift. Then control mass-character multiplicity, the conditional Haar atom deficit and competing orientations, or directly evaluate the two mass-selection defects on the full tangent class. Equality fixes the sine shape; strict selection and nonzero amplitude require their own proof.

Only this attempt directory is authored or published. The working `problem.md`, reference input, and both reference units remain unchanged.
