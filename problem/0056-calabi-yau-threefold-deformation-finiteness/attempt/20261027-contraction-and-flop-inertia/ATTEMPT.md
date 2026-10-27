# Contraction and flop inertia

## Goal

Continue Physics Atlas #56: finiteness of the smooth projective deformation classes of connected complex projective threefolds with trivial canonical bundle and H¹(O)=H²(O)=0, without a fixed polarization or fibration hypothesis.

## Approach

Repair the singular-image type-III dependency where possible, use the signed inertia of the cubic form to control divisorial walls after flops, and investigate the full nonreduced base algebra in the low-degree polarization route.

## Status

The initial batches and parallel continuations on 2026-10-27 and 2026-10-28 (Asia/Shanghai) are recorded below. This continuation starts from the published second batch 3eec518, preserves the concurrent coprime-incidence/conormal-filtration addition 2e6082a, and adds a degree-two conductor criterion, exact Du Val width budgets, and two stronger common-point polarization theorems. The original finiteness proposition remains unresolved. The source remains pinned to 8fd695b4692cba500887221f9a827c61d0c0cb93. New deductions are proposed proofs pending independent mathematical review.

## Conclusion

Quadratic conductor gluing controls the degree-two type-III sector, Du Val singularities pay for excess flop width, and either one curvilinear global trace factor or smooth nef-conormal supports suffice for the bounded/fibered common-point alternative.

## Latest continuation

The latest continuation adds four complete proof notes.

| Note | New result | Essential scope |
| --- | --- | --- |
| [Quadratic conductor](type-iii-quadratic-conductor.md) | In degree-two Stein type, the normalized exceptional surface is already a smooth P¹-bundle. The image curve is smooth exactly when the full conductor morphism is locally free of rank two. In that sector c₂E=8(g−1)+3(r+b)≥−2; its only negative case has (E³,c₂E)=(7,−2). | Actual smooth crepant type-III contraction. Singular-image, nonquadratic conductor gluing remains unresolved; generic double-cover data do not imply quadratic flatness. |
| [Du Val width budget](flop-duval-budget.md) | Every prime transform remains Du Val along a nonpositive simple-flop path. The exact budgets are Σw=ρ(S₀)−ρ(Sₖ), k₋=ρ(E₀)−ρ(Eₖ), and Σ(w−1)=r(E₀)−r(Eₖ). Zero steps cannot replenish total ADE rank. | An assumed Du Val seed; alternatively a normal seed promoted to Du Val by the preceding degree-one endpoint identity. Arbitrarily many zero steps are allowed. |
| [Trace integrality](tangent-trace-integrality.md) | One curvilinear connected global trace factor suffices for Y fibered or b≤49 and L³≤98. Under residue concentration, it forces Stein degree d=1. | Actual nodal codimension-two common-point ideal kernel. No smooth-support, reducedness, or transverse-curvilinearity assumption is added. |
| [Nef conormal supports](tangent-nef-conormal.md) | A full connected thickening on a (0,−2)-curve must be generically transversely curvilinear. The same bounded/fibered alternative holds when each connected reduced support is one smooth rational curve with nef conormal. | Full Hessian splitting and the global embedded-deformation budget ≤3. Nonlinear (0,−2) neighborhoods are included without assuming formal linearization. |

The trace theorem closes the preceding double-Stein, connecting-length-one-or-two obstruction when any global trace factor is curvilinear. Its key argument uses the actual distinguished algebra inside the canonical divisor, whose restrictions to both truncated branches must be faithful. The remaining common-point branch has no curvilinear connected trace factor.

The flop theorem sharpens the spectral moment ratio to one in the propagated Du Val sector. It also explains the remaining marking issue: an E-trivial ordinary flop acts on ambient divisor restrictions by a reflection in a surface (−2)-curve, even when the surface itself stays isomorphic. Intrinsic rank and width bounds therefore do not yet bound transported curve norms.

Combining the two new tangent notes gives a more focused smooth-support remainder. If the normal types are assumed to lie in {(-1,-1),(0,-2),(1,-3)}, any unbounded nonfibered branch must have exactly one generically noncurvilinear component, on a (1,-3)-curve, with Hessian degrees (1,1), incidence degree two, bᵢ equal to transverse multiplicity, and h⁰(N)=2. All other components are generically curvilinear, and every connected global trace algebra has embedding dimension at least two. The preserved coprime-incidence theorem additionally forces even Stein degree; if another connected support exists, its incidence degree is two and the Stein degree is exactly two. The displayed normal-type list is an explicit hypothesis of this reduction.

## Parallel continuation retained

The parallel 2026-10-28 commit [2e6082a](https://github.com/ACACIA0047/research-cache/commit/2e6082a200342bed1c7ff31ded77e8c5b7a5bc7b) added [coprime-incidence connectedness](tangent-coprime-incidence.md) and [conormal filtration](tangent-conormal-filtration.md).

For the actual geometric generic tangent curve with Stein degree d, any horizontal exceptional support component of incidence degree r coprime to d forces numerical r(d−1)-connectedness. The mechanism is field-theoretic: the incidence field and the Stein constant field are linearly disjoint, so all d geometric components meet at each of the r incidence points. This closes d=2 when r is odd and at least three without requiring graph normality.

For a smooth rational reduced support with globally generated conormal (the (-1,-1) or (0,-2) normal type), the full I_D-adic filtration gives b_i≥m_i+2 in the generically noncurvilinear case, where m_i is the generic transverse length. Combined with 2b_i=m_i r_i, the Hessian degrees and h⁰(N_B)≤3, this forces r_i=3 or 4. If r_i=3, necessarily m_i=4 or 6 and b_i=6 or 9. If every connected support has one of the two globally generated conormal types and one noncurvilinear support has r=3, the earlier bounded/fibered conclusion follows. That filtration note left r=4 with nonordinary (0,-2) normal type as a residual case. The present [nef-conormal proof](tangent-nef-conormal.md) closes the full (0,-2) noncurvilinear sector; its formal retraction and Frobenius-module argument do not assume formal linearization. The coprime-incidence theorem remains useful for further restrictions beyond this sector.

These are conditional results in the fixed actual-kernel sector, not a universal CY3 deformation-finiteness solution. The higher-type type-III conductor budget and marked flop directions remain unresolved, with their refined current boundaries described below.

## Second-batch result

The 2026-10-28 continuation adds four proof notes and strengthens the earlier synthesis.

| Note | New result | Essential scope |
| --- | --- | --- |
| [Conductor type](conductor-type.md) | Degree-one Stein type-III centers of local Cohen–Macaulay type at most two satisfy c₂E≥4(g−1)≥−4. In general, the negative budget is controlled by the higher-type deficit D(C)=Σ(3δₚ−2cₚ)₊. | Actual smooth crepant type-III contraction. The positive-cube implication remains unavailable even in the low-type singular sector. |
| [Euler transport](flop-defect-transport.md) | δ_C+Σ n_{j,d} binom(a_jd+1,3)=χ(Q₀)−p₀. A normal seed forces a smooth image curve and only unit-intersection primitive-class contributions at negative steps. | E-nonpositive elementary smooth flop paths and degree-one type-III endpoints. This identity does not require the seed Hessian package or a simple-flop ratio bound. |
| [Tangent conductor](tangent-conductor.md) | The normalization/conductor budget is exact; corrected incidence degrees r_Dq_{D,j} are divisible by the Stein degree d, and each normalized tangent component has genus at least two. One curvilinear global trace factor forces d≤2. | The actual nodal codimension-two common-point kernel. Global trace curvilinearity is kept distinct from transverse curvilinearity. |
| [Socle duality](tangent-socle.md) | Smooth-support noncurvilinear thickenings have incidence degree at most four. Over a (-1,-1)-curve the full thickening is forced to (u²,v²), with b_i=8 and h⁰N=2. If every connected support is one such ordinary curve, Y is fibered or b≤49 and L³≤98. | Full Hessian splitting and the total embedded-deformation budget ≤3. No claim that arbitrary exceptional supports are ordinary is made. |

In [the strengthened synthesis](conductor-flop-obstruction.md), bounded marked curve norms along accumulating endpoint walls force both a linearly growing higher-type conductor deficit and a linearly growing seed normalization budget. The remaining normal-seed escape lies in marked norms of the Euler-neutral local sector.

## Initial result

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

The continuation sharpens the first mechanism by an Euler-characteristic identity. Under directed flops the local gain is Σ n_{j,d} binom(a_jd+1,3)≥0. Normalization and ruledness identify the total available gain plus endpoint defect with χ(Q₀)−p₀. The conductor calculation separately uses relative vanishing to push the surface conductor to an ideal inside the curve conductor; canonical-module duality then converts local Cohen–Macaulay type into a Chern bound.

For the new tangent-sector closure, duality on the first infinitesimal neighborhood bounds both Hessian degrees by two. Finite-flat duality in the ordinary formal neighborhood forces a unique noncurvilinear quadratic thickening. The deformation budget permits at most one, and its four nodes form one Galois orbit. A remaining double Stein cover therefore has four cross-nodes and gives a numerically four-connected tangent curve.

## Remaining obstacle

The new results do not supply a rational nef selector on every CY₃, a uniform minimum ample or movable volume, or a bound on every smooth crepant partner. They do not construct infinitely many deformation classes either.

The next concrete tasks are:

1. Control the higher-type curve-conductor deficit of actual degree-one type-III centers, or prove a sufficient local-type restriction. In degree two, control the full conductor's failure to be locally free quadratic at singular image points.
2. Bound the seed normalization budget χ(Q₀)−p₀ for nonnormal primes, or control the realized reflection words and marked restriction maps in the remaining neutral flop sector. The exact Du Val width budget does not settle that marking problem; mixed-sign and reducible flopping loci require further work.
3. Treat the common-point branch in which every connected global trace algebra is noncurvilinear, beyond the smooth nef-conormal support sector. Positive-normal smooth supports have the narrower residual data above; reducible connected supports still require separate control.

The previously withdrawn universal negative-prime shortcuts remain conditional. Every new theorem states precisely which hypotheses are retained.

## Source and verification

See [source.md](source.md) for the pinned source, authority boundary and continuation record. The relevant primary inputs were read at their theorem statements: Wilson's type-I flop formulas, the genus-zero curve classification, normalization duality, the canonical-curve generation and hyperelliptic theorems, Rees' multiplicity criterion, the ADE resolution statements, and Toda's local GV positivity/width conventions. New argument chains and endpoint hypotheses received focused integration checks and targeted cross-checks; this is not an independent audit of the source corpus or independent certification of the new mathematics.

Artifact checks cover the new files' local links, pinned source paths, mathematical delimiters, control characters, final newlines and whitespace. Only this attempt directory is submitted.
