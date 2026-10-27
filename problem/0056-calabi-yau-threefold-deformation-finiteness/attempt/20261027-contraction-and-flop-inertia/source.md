# Source and continuation boundary

## Target

The target is exactly [problem 0056](../../problem.md): smooth projective deformation finiteness for connected complex projective threefolds X with K_X ≅ O_X and H¹(O_X)=H²(O_X)=0. The equivalence relation allows a finite chain of smooth projective families over connected smooth quasi-projective bases, all fibers in the specified class. Neither a fixed polarization nor singular transitions enter the definition.

## Reference state

- Source repository: `ACACIA0047/calabi-yau-threefold`.
- Source commit: `8fd695b4692cba500887221f9a827c61d0c0cb93`.
- Source unit: `research/calabi-yau-threefold-deformation-finiteness`.
- [Entry](https://github.com/ACACIA0047/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/ENTRY.md), read in full.
- [Input statement](https://github.com/ACACIA0047/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/input/56-calabi-yau-threefold-deformation-finiteness.md), read in full; it agrees in mathematical target with the cache problem.
- [Input authority](https://github.com/ACACIA0047/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/input/README.md), read in full.
- [Status](https://github.com/ACACIA0047/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/status.md), including current verdict, reduction, boundary, next action and the latest batch. Historical notes were read selectively when needed for the new arguments.

The source has 1,124 files under this unit's work directory at the pinned commit. This attempt does not claim to have audited that entire corpus. The source's quota pause is historical; Owner's present request explicitly resumes the research in the cache repository.

## Inherited status

The fortieth source batch leaves the unrestricted proposition unresolved. Its important correction is that the old proof of a universal c₂(X)·E ≥ −6 bound for all prime divisors does not cover arbitrary singular-image, nonnormal type-III contractions. The arithmetic-genus identity survives, but the unrestricted negative-prime nullity and dependent finite-flop shortcuts remain conditional. This attempt preserves that correction.

The source also isolates a smooth prime-positive, proportional-square nef sector. Its full-face rank gap, equality of the pseudoeffective Chern-zero face with the nef face, and unique null Mori ray are used in [the new flop note](flop-inertia.md) as explicit input hypotheses. The new signed-inertia proof does not certify the source's upstream arguments.

The original input permits direct use of three pinned OpenAI manuscripts (numerical semiampleness, log abundance and generalized minimal models) within their exact hypotheses. This attempt does not audit those accepted inputs and does not promote them to stronger uniform boundedness statements.

## Literature baseline

Engel–Filipazzi–Greer–Mauri–Svaldi, [Boundedness of some fibered K-trivial varieties](https://arxiv.org/html/2507.00973v1), Corollary 1.2, gives boundedness of fibered CY threefolds. The text distinguishes this from the unrestricted deformation-finiteness problem. A boundedness theorem with a fibration or polarization hypothesis does not itself cover the remaining nonfibered objects.

P. M. H. Wilson, [Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds](https://arxiv.org/abs/alg-geom/9707008v4), Proposition 2.1 and equations (2.1.1)–(2.1.2), supplies the type-I cubic and Chern transformation formulas used here. The new flop note uses these formulas without invoking the older smooth-image type-III claims.

## Continuation on 2026-10-28

The continuation starts from this attempt's published commit [c2250b3](https://github.com/ACACIA0047/research-cache/commit/c2250b3abc2742a544f30f08be5a034016e9accd). The source repository's remote main was refreshed and remains at the pinned commit above. The complete target and repository write boundary are unchanged.

Four new notes advance the remaining defects: [conductor type](conductor-type.md), [Euler transport](flop-defect-transport.md), [tangent conductor](tangent-conductor.md), and [socle duality](tangent-socle.md). The combination estimate is strengthened in [the conductor/flop synthesis](conductor-flop-obstruction.md).

The new relative vanishing application is checked against [Murayama, Relative vanishing theorems for Q-schemes, Theorem A(i)](https://api.algebraicgeometry.nl/Article/20827/2025-1-003.pdf#page=2). The low-type conductor inequality is accompanied by a complete canonical-module proof, including multibranch curve singularities. The socle argument uses the same-dimensional Cohen–Macaulay duality in [Stacks, Lemma 47.16.5](https://stacks.math.columbia.edu/tag/0A7U). No broad audit of the unchanged source corpus was repeated.

The low-type Chern repair does not restore a positive-cube implication: the new conductor note records the remaining negative-cube numerical branch explicitly. The ordinary-support tangent theorem is conditional on every connected reduced exceptional support being a single smooth (-1,-1)-curve; it does not assert that this hypothesis always holds.

## Third-batch continuation on 2026-10-28

This batch continues the published second batch [3eec518](https://github.com/ACACIA0047/research-cache/commit/3eec518133b6fefc7f77ba395592f8be0456c78a). At the start of the batch the cache main was `499f1ec7697b2d9cb43e71c922b02bf4924bd56e`, while the source main remained `8fd695b4692cba500887221f9a827c61d0c0cb93`. Only this attempt's files are used as the writable continuation; concurrent work on cache main is preserved by creating the final tree on the freshly read head and updating it with an expected-head check.

The four additions are [quadratic type-III conductor](type-iii-quadratic-conductor.md), [Du Val flop budgets](flop-duval-budget.md), [trace integrality](tangent-trace-integrality.md), and [nef conormal supports](tangent-nef-conormal.md). Earlier notes receive short forward links so that their historical remaining-case statements are not mistaken for the latest boundary.

The degree-two proof uses the actual relative degree-one polarization on the normalization, full conductor duality, and explicit even/odd conic normalization rings. It treats nonreduced special conic fibers and arbitrary higher-order vertical conductor; smoothness of the image is derived from quadratic flatness only after the full finite conductor algebra has been checked. The separate degree-two Euler formula retains the cover-genus term.

The Du Val proof checks the sign of discrepancy monotonicity, derives the negative exceptional chain from negative definiteness, and treats zero-intersection steps through their common minimal surface resolution. The geometric width convention was checked against [Toda, Non-commutative width and Gopakumar–Vafa invariants, Example 1.2 and Remark 1.4](https://arxiv.org/pdf/1411.1505). The relative vanishing statement was checked in [Fujino, Canonical bundle formula and vanishing theorem, Theorem 3.3](https://www.math.kyoto-u.ac.jp/~fujino/cano-vani-bessatsu.pdf#page=8), and the surface resolution facts against [Reid, The Du Val singularities](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf).

The trace proof uses the complete canonical restriction image from source (27). [CFHR, Theorems 3.3(b), 3.6 and Remark 3.8](https://people.dm.unipi.it/franciosi/lavori/embeddings.pdf#page=9) were read directly: canonical generation is used only in the numerically two-connected cases, and the honest-hyperelliptic alternative only after three-connectedness is established. The new local contradiction is proved for the actual curvilinear subalgebra, not for an arbitrary Artin divisor. The conormal proof gives its formal retraction by an explicit obstruction-vanishing induction and uses [finite-flat Gorenstein duality](https://stacks.math.columbia.edu/tag/0C16), without assuming a split (0,-2) neighborhood.

Targeted mathematical cross-checks covered the two conductor/width arguments, the socle and Frobenius-module bridges in the conormal proof, and the canonical-span/branch-truncation proof. These checks are part of this research batch, not external peer review. The universal Chern bound, all-prime normalization budget, control of every marked crepant partner, and original deformation-finiteness statement remain unproved.

## Parallel continuation preserved

At publication, an expected-head content check detected the concurrent commit [2e6082a](https://github.com/ACACIA0047/research-cache/commit/2e6082a200342bed1c7ff31ded77e8c5b7a5bc7b). Its two proof notes are preserved byte-for-byte, and its entry/source additions are merged here. The newer nef-conormal theorem strengthens the historical residual boundary of the filtration note; no parallel mathematical content is discarded.

Coprime-incidence connectedness and smooth-support conormal filtration are recorded in [tangent-coprime-incidence.md](tangent-coprime-incidence.md) and [tangent-conormal-filtration.md](tangent-conormal-filtration.md). They use only the pinned source's actual nodal kernel, the previously published tangent graph and polarization package, elementary finite separable field-degree arguments, and coherent-sheaf filtration on rational support. Their new conclusions are conditional and pending independent review; the source repo remains read-only.

## Fourth-batch continuation on 2026-10-28

This batch continues the verified published commit [00db885](https://github.com/ACACIA0047/research-cache/commit/00db885b9e4b9a44cefa9b252cd35289593e6eb1). Both remote heads were refreshed at its start: the cache was at that commit, and the source remained at the pinned 8fd695b4692cba500887221f9a827c61d0c0cb93. The full problem statement and repository workflow were reread; the write boundary remains this same attempt directory.

Four proof notes record the new work: [vertical conductor descent](type-iii-vertical-conductor.md), [finite marking](flop-finite-marking.md), [small incidence and isolation](tangent-small-incidence.md), and [positive-normal trace algebra](tangent-positive-normal.md). The first two address actual contraction geometry and actual surface restriction maps. The tangent pair corrects a small-branch count, removes the earlier prescribed normal-type list, and closes a new sector whose global trace algebra is noncurvilinear.

The correction is substantive and explicit. For a zero Hessian degree, the inverse of the other Hessian line bundle is the dualizing sheaf, with no global sections. Thus the total deformation cost is \(b_i\), and a first-neighborhood contribution to the trivial inverse cannot be added again. The earlier nef-conormal note omitted \((b_i,m_i,r_i)=(3,6,1)\) and used the same double counting to exclude \((2,0)\). Its text is corrected in place with an explanation. Riemann--Roch excludes \((2,0)\), while the new small-incidence proof closes both allowed small branches. This change does not affect the nef-conormal theorem or the large \((1,1)\) branch.

The degree-two conductor argument uses the complete nonreduced vertical conductor subcurve, canonical-module duality, and a fundamental-cycle degree calculation. Its exact length identity then forces descent by equality in two opposing length inequalities. The relevant duality and degree statements were checked in [Kollár, Duality and normalization](https://arxiv.org/pdf/1811.00042), [Stacks 47.16.5](https://stacks.math.columbia.edu/tag/0A7U), [Stacks 53.4](https://stacks.math.columbia.edu/tag/0E31), and [Stacks 33.44](https://stacks.math.columbia.edu/tag/0AYQ). The multiplicity criterion includes its parameter-reduction proof, so no unverified singularity classification is needed.

The marking argument uses surface Hodge index, the numerical ruled lattice, point blowdowns, and a negative-definite vertical root space. Surface statements were checked in [Reid, Chapters on Algebraic Surfaces](https://arxiv.org/pdf/alg-geom/9602006). The zero-step proof permits arbitrary width. The fiber-degree escape corollary explicitly assumes \(R_F>2\), a uniform positive spectral charge, and \(c_2E/(H^2E)\to0\); it is not inferred from a zero-right-side inequality.

The positive-normal proof constructs a retraction of the actual thickening from a Hessian pencil, without constructing a retraction or linearization of its ambient formal neighborhood. [Finite-flat Gorenstein duality](https://stacks.math.columbia.edu/tag/0C16) gives the vector-bundle splitting, and the evaluation algebra yields a canonical ribbon and socle dimension three. The scheme-level incidence divisor was checked against source trace-selection equation (21), before decomposing it into two degree-one Cartier clusters. The new branch-length inequality uses the actual restriction maps and canonical subspaces, with the existing [CFHR canonical theorem](https://people.dm.unipi.it/franciosi/lavori/embeddings.pdf) retained under its stated hypotheses.

Focused cross-checks covered the conductor's vertical duality and length descent, the Hodge and irrational-ruled marking arguments, the corrected small-incidence proof, and the positive-normal algebra and quadratic-jet argument. These are internal research checks, not external certification. The remaining section bound, varying-prime uniformity, higher tangent jets, and arbitrary nonsmooth connected supports are stated in the notes. The universal deformation-finiteness proposition remains unproved.

## Fifth-batch continuation on 2026-10-28

This batch continues the verified published commit [b9088d9](https://github.com/ACACIA0047/research-cache/commit/b9088d9e1230e2e7b902200e4b7806a9d01c6478). At its start, the cache main was f84483b43449090d79777cc0af7d8883d6edf6d4; all 21 files of this attempt matched the preceding published contents. The source main was refreshed and remained at the pinned commit. The same attempt and write boundary are retained.

The four additions are [ribbon-base exclusion](tangent-ribbon-base.md), [ribbon neighborhood](tangent-ribbon-neighborhood.md), [the normalization differential](type-iii-normalization-differential.md), and [the Schoen marking obstruction](flop-schoen-obstruction.md). The first now closes the entire smooth-connected-reduction common-point sector, using the previous isolation theorem; the second supplies independent local consequences of identifying the actual full base ideal. The contraction result replaces the free section term by differential defects. The compact example disproves an unrestricted stronger marking statement without producing new unmarked deformation types.

For the ribbon proof, the scheme equality \(I_R=\mathfrak j_Y\) is checked using the actual global evaluation hyperplane and the three minor sections. Its blowup is computed in both charts; the exceptional Cartier divisor is doubled, and its exact cube is two. The genus contradiction uses the classical Castelnuovo bound, checked in [Eisenbud–Green–Harris, Higher Castelnuovo theory, §1](https://www.numdam.org/item/AST_1993__218__187_0.pdf), and the regular-immersion projective bundle in [Stacks 42.59.11](https://stacks.math.columbia.edu/tag/0FVA). The quotient-index argument is inherited with its exact hypotheses. A focused read of the pinned quotient-index note checks that reducedness was used there to obtain \(e(\mathfrak j)\le2\); the new genus and intersection calculation supplies that input instead. The involution parity and reduced-quadric step were checked against the ADE equations in [Reid, Chapters on Algebraic Surfaces, §4.2](https://arxiv.org/pdf/alg-geom/9602006). This is not a new independent audit of the singular Lefschetz theorem, Fano bound or all upstream source claims.

The differential proof establishes that normalized ruling fibers are embedded smooth rational curves before forming a locally free tangent quotient. Its exact Chern formula is checked both by Whitney's formula and by the zero scheme of the divided section. The proper cohomological-dimension input is [Stacks 69.22.9](https://stacks.math.columbia.edu/tag/0A4T), and the zero-section Chern input is [Stacks 42.44.1](https://stacks.math.columbia.edu/tag/0FA8). The branch-multiplicity inequality uses actual functions on the image curve; it does not identify their multiplicity with the transverse surface multiplicity. Both normalized conic charts were checked in the smooth-image comparison. The new global consequence \(C\) smooth \(\Rightarrow Z=0\) refines the earlier formulas that allowed higher vertical exponents formally.

The Schoen construction is classical. [Grassi–Morrison, Automorphisms and the Kähler cone of certain Calabi–Yau manifolds, §1](https://arxiv.org/pdf/alg-geom/9212004) was read for rational elliptic surfaces, their sections and extension of translations. The note itself gives the strict CY cohomology, quadratic section-class formula, global determinant node and both projective small resolutions. Thus the example does not rely on an implication from a local normal bundle to projective floppability. Its infinitely many markings form one automorphism orbit, and its abelian-surface fiber explicitly places it outside the no-selector seed assumptions.

The new degree-two bound is inserted into the conductor/flop synthesis with the same signed-path and spectral hypotheses. It is not promoted to the old universal \(-6\) bound: even the smooth-analytic-branch sector currently gives \(-8\), with its sole possible sub-\(-6\) numerical configuration recorded explicitly.

Focused internal cross-checks covered the ribbon blowup, genus and divisor-valuation contradiction; the full-ribbon conormal extension; the differential Chern signs, image-branch estimate and smooth-image comparison; and the projective Schoen flop construction and automorphism scope. The remaining tasks are arbitrary image-branch multiplicity, uniformity or symmetry in the relevant flop sector, and nonsmooth connected supports or kernel existence. No claim of universal deformation finiteness or an infinite family of deformation types is made.

## Write boundary

Only this attempt directory is submitted to `ACACIA0047/research-cache`. The source repository, the cache problem statement, other attempts and the problem registry are unchanged. Full proofs and exact scope are retained in the individual notes; their new deductions remain pending independent mathematical review.
