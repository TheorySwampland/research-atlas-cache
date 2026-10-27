# Contraction and flop inertia

## Goal

Continue Physics Atlas #56: finiteness of the smooth projective deformation classes of connected complex projective threefolds with trivial canonical bundle and H¹(O)=H²(O)=0, without a fixed polarization or fibration hypothesis.

## Approach

Repair the singular-image type-III dependency where possible, use the signed inertia of the cubic form to control divisorial walls after flops, and investigate the full nonreduced base algebra in the low-degree polarization route.

## Status

The sixth batch on 2026-10-28 (Asia/Shanghai) continues the verified published 849c61e. It closes the bounded/fibered polarization conclusion throughout the retained actual nodal codimension-two common-point kernel sector, without a smooth-support or local-planarity assumption. In degree-two Type III, it proves analytic unibranchness of the image, identifies exactly the support of vertical degeneration, and improves the Chern estimate to \(c_2E\ge-2-4\eta(C)\). The original finiteness proposition remains unresolved; kernel existence or another bounded selector for arbitrary CY3s is still missing. The source remains pinned to 8fd695b4692cba500887221f9a827c61d0c0cb93. New deductions are proposed proofs pending independent mathematical review.

## Conclusion

Under the full retained actual-kernel package, either \(Y\) is fibered or its supplied nef-big line bundle satisfies \(L^3\le98\), with arbitrary nonreduced and reducible support. Degree-two Type III images are analytically unibranch and satisfy \(c_2E\ge-2-4\eta(C)\); \(\eta=0\) forces a smooth image. These conditional advances do not supply a universal kernel or a universal prime-divisor Chern bound.

## Latest continuation

The sixth batch adds four proof notes.

| Note | New result | Essential scope |
| --- | --- | --- |
| [Full-base duality and polarization](tangent-full-base.md) | Every connected trace algebra has socle dimension at most four. The actual isolated base ideal has colength at most five and multiplicity at most sixty. On a smooth principalization, a complete section curve and Clifford's inequality improve the multiplicity to two; Castelnuovo forces a double map. The inherited index/branch package gives a fibration or \(b\le49,\ L^3\le98\), without support or planarity restrictions. | All retained actual nodal codimension-two common-point kernel hypotheses, including the Hessian splitting, \(h^0N\le3\), canonical-vertex extension and upstream index/branch inputs. This does not establish kernel existence on arbitrary CY3s. |
| [Rational support trees](tangent-rational-tree.md) | Connected reductions are seminormal rational component--singular-point incidence trees with only nodes and spatial triple points. Canonical separation works for any Stein degree; one geometrically unibranch horizontal pencil suffices for integrality. Large degree-two tangent curves have exactly two nodes and even \(b\). | Independent structure within the actual kernel package. The general polarization conclusion is now supplied by the full-base theorem, without needing these intermediate sufficient criteria. |
| [Planar full bases](tangent-planar-base.md) | A planar full base has a canonical \(cA\) blowup with exact \(K=G\) and \(G^3=2\). If every component is generically nonreduced, the divisor-order comparison gives the stronger \(b\le9,\ L^3\le18\), including reducible bases. | Local planarity is required only for this explicit blowup and stronger bound; it is not an assumption of the general \(98\) theorem. |
| [Hilbert scheme and Type III degeneration](type-iii-hilbert-degeneration.md) | Distinct normalized ruling fibers have distinct image curves; \(C\) is analytically unibranch; \(\operatorname{Supp}P=\operatorname{Supp}Z\) is exactly the inverse image of \(\operatorname{Sing}C\). The strict derivative bound and residual zeros give \(c_2E\ge8(g-1)+3r-4\eta+6u\ge-2-4\eta\). | Actual smooth crepant degree-two Type III contraction. Here \(u\) counts unramified singular branches, which must have multiplicity at least three. Arbitrary branch multiplicities remain uncontrolled. |

The main polarization advance replaces case-by-case control of the raw tangent blowup. For every connected factor \(B_i\), the canonical closed fiber \(Q_i=B_i/\mathfrak m_{A_i}\mathcal O_{B_i}\) has \(H^0=\mathbf C\), \(H^1=0\), and no embedded points. Same-dimensional duality identifies its twisted dualizing sections with the actual socle. The Hessian deformation budget then gives the uniform bound four. Lech's inequality supplies enough initial moving volume to apply vanishing and Clifford on a smooth principalization; only effectiveness of its relative canonical divisor is needed. Thus the remaining nonplanar and reducible-support cases do not require a new local classification to obtain the bounded/fibered alternative.

The Type III argument uses the genuine Hilbert family of embedded ruling curves. A divisorial differential zero must carry a residual zero, and equality in the preceding branch-derivative estimate would remove that zero, so the estimate is strict. Separating normalization components near a compact fiber and using \(EF=-1\) rules out coincident ruling images; connectedness then rules out multiple analytic branches of the image. Consequently \(\eta=0\) forces \(C\) itself to be smooth, and all the preceding \(-8,-6,-4\) possibilities in that sector are excluded. The larger sector \(\eta\le1\) satisfies the formerly missing \(-6\) inequality, but unrestricted \(\eta\) is not bounded.

The [conductor/flop synthesis](conductor-flop-obstruction.md) is updated with the stronger endpoint bound. The fifth-batch compact Schoen obstruction remains unchanged: unrestricted fixed markings need not be finite, while the displayed infinitely many markings have one automorphism orbit and isomorphic unmarked outputs.

## Fifth-batch continuation

The following historical batch sections, through “Initial result,” record the conclusions and remaining cases at their respective dates. Statements of an open boundary there are superseded by the sixth-batch results above where explicitly indicated.

The fifth batch adds four proof notes.

| Note | New result | Essential scope |
| --- | --- | --- |
| [Ribbon-base exclusion](tangent-ribbon-base.md) | The positive-normal canonical ribbon is the actual full base scheme. Its blowup and a sectional-genus calculation force a double map; the resulting reduced-quadric valuation contradicts the doubled ribbon valuation when \(b>9\). Combined with the previous isolation theorem, every smooth connected reduction gives the fibered alternative or \(b\le49,\ L^3\le98\). | The actual nodal codimension-two ideal kernel and inherited ample-model/index package. No condition on the remaining quadratic jets is needed. Singular or reducible connected reductions remain open. |
| [Ribbon neighborhood](tangent-ribbon-neighborhood.md) | The actual globally generated conormal has restriction \(\mathcal O\oplus\mathcal O(1)\), the full ideal satisfies \(I_B\subseteq I_R^2\), and the full-ribbon conormal is a forced nonsplit extension with direct image \(\mathcal O^{\oplus4}\). | Independent necessary local conditions before the global ribbon contradiction. They are not a realization or a standalone volume theorem. |
| [Normalization differential](type-iii-normalization-differential.md) | In degree-two Stein type, \(c_2E=4(t-1)-2a+z\), with \(a\le r+2\eta(C)\), \(2P\le Z\), and \(z\ge0\). Thus \(c_2E\ge8(g-1)-4\eta(C)\); smooth analytic image branches give the uniform bound \(-8\). A smooth entire image forces \(Z=0\). | Actual smooth projective crepant Type III contraction. Here \(\eta(C)=\sum(m_{\text{branch}}-1)\); arbitrary branch multiplicity remains uncontrolled. The universal \(-6\) claim is not restored. |
| [Schoen marking obstruction](flop-schoen-obstruction.md) | On one smooth strict projective CY3 and one smooth rational \(E\) with \(E^3=0\), infinitely many distinct marked negative ordinary flops are already available as first steps. Their degrees grow quadratically, but all belong to one automorphism orbit and have isomorphic unmarked outputs. | A classical fiber-product construction, with both projective small resolutions supplied explicitly. It has a nef Chern-zero abelian-surface fiber and does not refute the source's no-selector sector or deformation finiteness. |

The ribbon proof strengthens the fourth batch substantially: dependent and vanishing quadratic jets no longer remain as a large smooth-support obstruction. It uses the full base ideal upstairs, not its colength-four quotient downstairs. The blowup has \(G=2F\), \(K_\Omega=G\), \(G^3=2\). A hypothetical birational image would give a curve of genus \(2b\) and degree \(2b-2\) in \(\mathbf P^{b-1}\), contrary to Castelnuovo's bound \(b\). The inherited quotient-index lemma then applies with the newly proved multiplicity \(e(\mathfrak j)=2\); its exceptional divisor has ideal order one, incompatible with the order two on the only divisor above the base point.

The differential calculation removes the free section term from an actual degree-two lower bound. It first proves that each normalized ruling fiber is embedded as a smooth rational curve in the ambient threefold. The resulting rank-two tangent quotient records divisorial and isolated failures of immersion. Pullbacks of functions on the actual image curve bound the divisorial failure by branch multiplicity. The new estimate is also inserted into [the conductor/flop synthesis](conductor-flop-obstruction.md): sublinear \(\eta(C)\) forces marked-norm escape along the specified accumulating endpoint paths.

The Schoen example changes the appropriate marking target. Rank and width budgets cannot imply unrestricted fixed-seed marking finiteness in the rational \(K^2=0\) sector: infinitely many one-step choices occur on a single compact model. Restrictions from the no-selector hypotheses or a suitable symmetry quotient must enter any extension. This is a boundary example for a proposed stronger intermediate statement, not a counterexample to the user's deformation-finiteness problem.

## Fourth-batch continuation

The fourth batch adds four proof notes.

| Note | New result | Essential scope |
| --- | --- | --- |
| [Vertical conductor descent](type-iii-vertical-conductor.md) | In degree-two Stein type, \(Z=\tau^*Z_0\) and \(\mathcal O_{C^{\mathrm n}}(-Z_0)\subseteq\mathfrak c_C\). Thus \(b=2\ell\ge2c(C)\), and the arithmetic-genus penalty is compensated at local CM type at most two. Also \(\operatorname{Sing}C=f\{x:\operatorname{mult}_xE\ge3\}\). | Actual smooth crepant contraction. The remaining section term \(D^2\) is not uniformly controlled; no universal Chern bound follows. |
| [Finite marking](flop-finite-marking.md) | For a fixed Du Val seed, all negative marked flop classes form a finite set if \(E_0^3>0\) or its resolution is irrational ruled. For smooth irrational ruled seeds, they come from the \(2n\) seed-effective classes \(e_i,F-e_i\), each bounded by the ruling fiber. | Nonpositive elementary simple flops, arbitrary zero steps. These are fixed-seed bounds; a varying-prime bound remains missing. |
| [Small incidence and isolation](tangent-small-incidence.md) | Corrects the zero-degree Hessian count to \((b_i,m_i,r_i)=(2,4,1)\) or \((3,6,1)\), and closes both. Under residue concentration, disconnected \(B\) excludes double Stein degree. With all connected reductions smooth, a large nonfibered case has one connected \((1,-3)\) support; no normal-type list is assumed. | The full actual-kernel, Hessian and deformation-budget hypotheses. Reducible or singular connected reductions are not included. |
| [Positive-normal trace algebra](tangent-positive-normal.md) | The residual thickening admits a Hessian-pencil retraction with \(V=\mathcal O(1)\oplus\mathcal O^{m-2}\oplus\mathcal O(-1)\). Its trace algebra has socle dimension three and a canonical ribbon quotient. Independent quadratic jets force the bounded/fibered alternative; nodal remaining jets have branch orders differing by at most four. | The isolated \((1,-3)\), Hessian-degree \((1,1)\) sector. Dependent or vanishing quadratic jets still require control. |

The positive-normal result closes a further genuinely noncurvilinear trace sector: the global algebra has type three, so the earlier one-curvilinear-factor theorem does not apply to it. A degree-one incidence cluster nevertheless has restriction cokernel exactly one. Combining this with the canonical sections on each tangent component bounds a long normalized branch. Independent quadratic jets give orders \(2,m-2\), forcing \(m\le8\) in the hypothetical double-component case. The same socle calculation bounds the actual isolated full base ideal on the canonical ample model by colength four; this is not a multiplicity-two or degree-two conclusion.

One correction to the previous batch is incorporated in [the nef-conormal note](tangent-nef-conormal.md): when a Hessian degree is zero, the positive-degree first-neighborhood contribution lands in the already counted trivial inverse summand. The total cost is \(b_i\), not \(b_i+1\) or \(b_i+3\). This leaves the additional small possibility \((b_i,m_i)=(3,6)\). The new incidence proof closes it without assuming its trace algebra is curvilinear. The nef-conormal theorem itself is unchanged.

For contractions, the new vertical identity is \(\delta=b/2-h^0(\mathcal O_V)\), and a length comparison forces descent to an actual ideal in the image-curve conductor. For flops, Hodge index controls positive-cube seeds, while a negative-definite vertical root space controls irrational ruled resolutions. A rational elliptic surface calculation records why the latter mechanism fails in a semidefinite root space, without claiming those reflection words occur in CY3 flop paths.

## Third-batch continuation

The third batch added the following four complete proof notes.

| Note | New result | Essential scope |
| --- | --- | --- |
| [Quadratic conductor](type-iii-quadratic-conductor.md) | In degree-two Stein type, the normalized exceptional surface is already a smooth P¹-bundle. The image curve is smooth exactly when the full conductor morphism is locally free of rank two. In that sector c₂E=8(g−1)+3(r+b)≥−2; its only negative case has (E³,c₂E)=(7,−2). | Actual smooth crepant type-III contraction. Singular-image, nonquadratic conductor gluing remains unresolved; generic double-cover data do not imply quadratic flatness. |
| [Du Val width budget](flop-duval-budget.md) | Every prime transform remains Du Val along a nonpositive simple-flop path. The exact budgets are Σw=ρ(S₀)−ρ(Sₖ), k₋=ρ(E₀)−ρ(Eₖ), and Σ(w−1)=r(E₀)−r(Eₖ). Zero steps cannot replenish total ADE rank. | An assumed Du Val seed; alternatively a normal seed promoted to Du Val by the preceding degree-one endpoint identity. Arbitrarily many zero steps are allowed. |
| [Trace integrality](tangent-trace-integrality.md) | One curvilinear connected global trace factor suffices for Y fibered or b≤49 and L³≤98. Under residue concentration, it forces Stein degree d=1. | Actual nodal codimension-two common-point ideal kernel. No smooth-support, reducedness, or transverse-curvilinearity assumption is added. |
| [Nef conormal supports](tangent-nef-conormal.md) | A full connected thickening on a (0,−2)-curve must be generically transversely curvilinear. The same bounded/fibered alternative holds when each connected reduced support is one smooth rational curve with nef conormal. | Full Hessian splitting and the global embedded-deformation budget ≤3. Nonlinear (0,−2) neighborhoods are included without assuming formal linearization. |

The trace theorem closes the preceding double-Stein, connecting-length-one-or-two obstruction when any global trace factor is curvilinear. Its key argument uses the actual distinguished algebra inside the canonical divisor, whose restrictions to both truncated branches must be faithful. The remaining common-point branch has no curvilinear connected trace factor.

The flop theorem sharpens the spectral moment ratio to one in the propagated Du Val sector. It also explains the remaining marking issue: an E-trivial ordinary flop acts on ambient divisor restrictions by a reflection in a surface (−2)-curve, even when the surface itself stays isomorphic. Intrinsic rank and width bounds therefore do not yet bound transported curve norms.

The third batch isolated a positive-normal remainder under a specified list of normal types. The fourth-batch small-incidence note corrects its small zero-degree count and removes that list: with all connected reductions smooth, a large nonfibered remainder must have \(B\) itself connected on one \((1,-3)\)-curve, with Hessian degrees \((1,1)\), incidence degree two, \(b=m\), and \(h^0(N)=2\). Its Stein degree is even. The positive-normal note gives the stronger current trace and quadratic-jet constraints.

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

For the earlier ordinary-support closure, duality on the first infinitesimal neighborhood bounds both Hessian degrees by two. Finite-flat duality in the ordinary formal neighborhood forces a unique noncurvilinear quadratic thickening. The deformation budget permits at most one, and its four nodes form one Galois orbit. A remaining double Stein cover therefore has four cross-nodes and gives a numerically four-connected tangent curve.

## Remaining obstacle

The new results do not supply a rational nef selector on every CY₃, a uniform minimum ample or movable volume, or a bound on every smooth crepant partner. They do not construct infinitely many deformation classes either.

The next concrete tasks are:

1. Control the higher-type curve-conductor deficit of actual degree-one Type III centers, or prove a sufficient local-type restriction. In degree two, bound the multiplicities of the now necessarily unibranch singular images, measured by \(\eta(C)\), or the actual divisorial nonimmersion \(a\). The section term now has an exact differential expression; it need not be bounded separately to use the new Chern estimate.
2. Bound the seed normalization budget χ(Q₀)−p₀ for nonnormal primes, and obtain bounds uniform as Du Val seed primes vary. Fixed-seed marking is finite in the two earlier sectors, but an unrestricted extension to rational square-zero seeds is false by the compact Schoen construction. Use the source's no-selector hypotheses or a justified symmetry quotient; mixed-sign paths and reducible flopping loci remain outside the present estimates.
3. Establish an existence mechanism for the required actual nodal codimension-two common-point kernel, or another bounded selector on arbitrary CY3s. The bounded/fibered polarization conclusion inside the entire retained kernel sector is now covered, including nonplanar, nonreduced and reducible support. Hypotheses outside that package must still be justified; the new proof does not promote them to universal inputs.

The previously withdrawn universal negative-prime shortcuts remain conditional. Every new theorem states precisely which hypotheses are retained.

## Source and verification

See [source.md](source.md) for the pinned source, authority boundary and continuation record. The relevant primary inputs were read at their theorem statements: Wilson's type-I flop formulas, the genus-zero curve classification, normalization duality, the canonical-curve generation and hyperelliptic theorems, Rees' multiplicity criterion, the ADE resolution statements, and Toda's local GV positivity/width conventions. New argument chains and endpoint hypotheses received focused integration checks and targeted cross-checks; this is not an independent audit of the source corpus or independent certification of the new mathematics.

Artifact checks cover the new files' local links, pinned source paths, mathematical delimiters, control characters, final newlines and whitespace. Only this attempt directory is submitted.
