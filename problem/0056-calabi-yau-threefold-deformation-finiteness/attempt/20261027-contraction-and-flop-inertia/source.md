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

## Current continuation on 2026-10-28

This batch continues the published second batch [3eec518](https://github.com/ACACIA0047/research-cache/commit/3eec518133b6fefc7f77ba395592f8be0456c78a). At the start of the batch the cache main was `499f1ec7697b2d9cb43e71c922b02bf4924bd56e`, while the source main remained `8fd695b4692cba500887221f9a827c61d0c0cb93`. Only this attempt's files are used as the writable continuation; concurrent work on cache main is preserved by creating the final tree on the freshly read head and updating it with an expected-head check.

The four additions are [quadratic type-III conductor](type-iii-quadratic-conductor.md), [Du Val flop budgets](flop-duval-budget.md), [trace integrality](tangent-trace-integrality.md), and [nef conormal supports](tangent-nef-conormal.md). Earlier notes receive short forward links so that their historical remaining-case statements are not mistaken for the latest boundary.

The degree-two proof uses the actual relative degree-one polarization on the normalization, full conductor duality, and explicit even/odd conic normalization rings. It treats nonreduced special conic fibers and arbitrary higher-order vertical conductor; smoothness of the image is derived from quadratic flatness only after the full finite conductor algebra has been checked. The separate degree-two Euler formula retains the cover-genus term.

The Du Val proof checks the sign of discrepancy monotonicity, derives the negative exceptional chain from negative definiteness, and treats zero-intersection steps through their common minimal surface resolution. The geometric width convention was checked against [Toda, Non-commutative width and Gopakumar–Vafa invariants, Example 1.2 and Remark 1.4](https://arxiv.org/pdf/1411.1505). The relative vanishing statement was checked in [Fujino, Canonical bundle formula and vanishing theorem, Theorem 3.3](https://www.math.kyoto-u.ac.jp/~fujino/cano-vani-bessatsu.pdf#page=8), and the surface resolution facts against [Reid, The Du Val singularities](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf).

The trace proof uses the complete canonical restriction image from source (27). [CFHR, Theorems 3.3(b), 3.6 and Remark 3.8](https://people.dm.unipi.it/franciosi/lavori/embeddings.pdf#page=9) were read directly: canonical generation is used only in the numerically two-connected cases, and the honest-hyperelliptic alternative only after three-connectedness is established. The new local contradiction is proved for the actual curvilinear subalgebra, not for an arbitrary Artin divisor. The conormal proof gives its formal retraction by an explicit obstruction-vanishing induction and uses [finite-flat Gorenstein duality](https://stacks.math.columbia.edu/tag/0C16), without assuming a split (0,-2) neighborhood.

Targeted mathematical cross-checks covered the two conductor/width arguments, the socle and Frobenius-module bridges in the conormal proof, and the canonical-span/branch-truncation proof. These checks are part of this research batch, not external peer review. The universal Chern bound, all-prime normalization budget, control of every marked crepant partner, and original deformation-finiteness statement remain unproved.

## Parallel continuation preserved

At publication, an expected-head content check detected the concurrent commit [2e6082a](https://github.com/ACACIA0047/research-cache/commit/2e6082a200342bed1c7ff31ded77e8c5b7a5bc7b). Its two proof notes are preserved byte-for-byte, and its entry/source additions are merged here. The newer nef-conormal theorem strengthens the historical residual boundary of the filtration note; no parallel mathematical content is discarded.

Coprime-incidence connectedness and smooth-support conormal filtration are recorded in [tangent-coprime-incidence.md](tangent-coprime-incidence.md) and [tangent-conormal-filtration.md](tangent-conormal-filtration.md). They use only the pinned source's actual nodal kernel, the previously published tangent graph and polarization package, elementary finite separable field-degree arguments, and coherent-sheaf filtration on rational support. Their new conclusions are conditional and pending independent review; the source repo remains read-only.

## Write boundary

Only this attempt directory is submitted to `ACACIA0047/research-cache`. The source repository, the cache problem statement, other attempts and the problem registry are unchanged. Full proofs and exact scope are retained in the individual notes; their new deductions remain pending independent mathematical review.
