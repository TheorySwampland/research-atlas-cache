# Contraction and flop inertia

## Goal

Continue Physics Atlas #56: finiteness of the smooth projective deformation classes of connected complex projective threefolds with trivial canonical bundle and H¹(O)=H²(O)=0, without a fixed polarization or fibration hypothesis.

## Approach

Repair the singular-image type-III dependency where possible, use the signed inertia of the cubic form to control divisorial walls after flops, and investigate the full nonreduced base algebra in the low-degree polarization route.

## Status

Natural research batch completed on 2026-10-27 (Asia/Shanghai), with new proofs under explicit hypotheses and a narrower remaining obstruction. The original finiteness proposition is unresolved. This attempt continues the source unit at commit `8fd695b4692cba500887221f9a827c61d0c0cb93`. New deductions remain pending independent mathematical review; inherited source results are identified rather than silently promoted to established literature.

## Conclusion

Signed cubic inertia extends divisorial-wall separation to arbitrarily long flop paths with too few negative-intersection directions; conductor normalization makes the singular-image Chern defect explicit; the actual common-point polarization bound extends to arbitrary generic curvilinear thickness through numerical three-connectedness.

## Result

| Note | New result | Essential scope |
| --- | --- | --- |
| [Flop inertia](flop-inertia.md) | A type-III endpoint approaching the seed null wall requires at least R_F−2 independent E-negative flop directions; type II requires R_F−1. A uniform spectral lower bound controls their accumulated quadratic correction. | Explicit source seed cone/rank package; smooth marked models and primitive divisorial endpoints. Arbitrary finite path length is allowed. |
| [Type-III conductor](type-iii-conductor.md) | The normalized exceptional surface has rational singularities. In degree-one Stein type, c₂E = 4(g−1)−12δ+8b+2q, with b,q≥0. The old −6 bound is exactly the remaining inequality 4b+q≥6δ−2g−1. | Actual primitive crepant type-III contraction from a smooth projective K-trivial threefold. A separate formula retains the extra signed term in degree-two Stein type. |
| [Conductor/flop synthesis](conductor-flop-obstruction.md) | Near the seed null wall, bounded endpoint normalization defect forces unbounded marked flop-curve norm. Bounded norm instead forces the defect to grow linearly with seed prime degree. | E-nonpositive simple-flop paths, actual-curve moment-ratio bound, and degree-one Stein endpoints. No universal prime Chern bound is used. |
| [Tangent-curve polarization](tangent-curve-polarization.md) | Numerical three-connectedness of the geometric generic tangent curve gives either a fibration or b≤49 and L³≤98, without assuming the full base scheme B reduced. The full base ideal also has colength ≤1+dim Soc(A₀). | Actual nodal common-point ideal-kernel equivalence and codimension-two full maximal-minor scheme. The bound concerns the supplied nef-big L. |
| [Tangent normalization](tangent-normalization.md) | Generic transverse ideals (a,tⁿ), with arbitrary n, imply the same bounded/fibered alternative. Any remaining branch has Stein degree d≥2, a horizontal nonnormal exceptional surface, and a noncurvilinear transverse algebra; each normal horizontal incidence degree is divisible by d. | The same actual-kernel setting. Transverse curvilinearity is not identified with curvilinearity of the global trace algebra. |

The letters b in the conductor formula and in the polarization theorem denote different quantities; the respective notes define them separately. The first is conductor mass on a ruled model; the second is h⁰(B,O_B).

## Main proof mechanism

For an eventual exceptional prime E, the marked flop formula has the signed decomposition

\[
q_E^{(0)}=q_E^{(k)}+P_E-N_E,
\qquad P_E,N_E\succeq0.
\]

Only E-negative flops contribute to N_E and can remove negative inertia. The terminal exceptional Hessian has negative index one in type III and zero in type II, independent of normality or smoothness of its image curve. Compactness against the seed null face turns this into one uniform separation neighborhood and a spectral charge lower bound.

For type III, resolve the normalization of E and contract vertical (−1)-curves to a ruled surface. The conductor is effective and the square change is a sum q=Σa_j². Combining that square budget with 2E³+c₂E=12(1−p_a(C)) gives the exact arithmetic-genus correction. The missing uniform estimate is recorded explicitly, not assumed.

For the polarization result, the actual canonical trace yields a degree-two map. The isolated full base ideal then has Samuel multiplicity two. The quotient involution forces a reduced quadratic tangent cone; its normal blowup has K=E and E³=2. The smooth crepant volume form supplies the required discrepancy statement, permitting the existing minimal-degree branch calculation beyond reduced B.

Normalizing the tangent graph then shows that its finite Stein degree counts the geometric generic curve's irreducible components. The transverse blowup chart as=tⁿ is normal for every n, so such arbitrary-width thickness cannot cause the remaining obstruction. For any horizontal exceptional surface where the ambient graph is generically normal, the Stein field embeds into its incidence function field, forcing d to divide the incidence degree.

## Remaining obstacle

The new results do not supply a rational nef selector on every CY₃, a uniform minimum ample or movable volume, or a bound on every smooth crepant partner. They do not construct infinitely many deformation classes either.

The next concrete tasks are:

1. Bound the nonreduced conductor contribution strongly enough to prove 4b+q≥6δ−2g−1 in the degree-one type-III sector; separately control the section self-intersection in degree two.
2. Control the normalized negative-intersection flop matrix on actual paths, or rule out the curve-norm/conductor-defect escape in the synthesis theorem.
3. Treat the common-point kernel sector in which a horizontal exceptional surface is generically nonnormal, its transverse Artin algebra is noncurvilinear, and conductor gluing joins the components over a finite Stein cover of degree d≥2; preserve the actual global trace and section-ring data.

The previously withdrawn universal negative-prime shortcuts remain conditional. Every new theorem states precisely which hypotheses are retained.

## Source and verification

See [source.md](source.md) for the pinned source, authority boundary and continuation record. The relevant primary inputs were read at their theorem statements: Wilson's type-I flop formulas, the genus-zero curve classification, normalization duality, the canonical-curve dichotomy, Rees' multiplicity criterion and the ADE quadratic/cubic-jet list. New argument chains and endpoint hypotheses were checked during integration; this is not an independent audit of the source corpus or independent certification of the new mathematics.

Artifact checks cover the new files' local links, pinned source paths, mathematical delimiters, control characters, final newlines and whitespace. Only this attempt directory is submitted.
