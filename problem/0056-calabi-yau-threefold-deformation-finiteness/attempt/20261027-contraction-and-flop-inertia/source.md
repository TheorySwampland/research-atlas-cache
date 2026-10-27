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

## Write boundary

Only this attempt directory is submitted to `ACACIA0047/research-cache`. The source repository, the cache problem statement, other attempts and the problem registry are unchanged. Full proofs and exact scope are retained in the individual notes; their new deductions remain pending independent mathematical review.


## Third continuation

Coprime-incidence connectedness and smooth-support conormal filtration are recorded in [tangent-coprime-incidence.md](tangent-coprime-incidence.md) and [tangent-conormal-filtration.md](tangent-conormal-filtration.md). They use only the pinned source's actual nodal kernel, the previously published tangent graph and polarization package, elementary finite separable field-degree arguments, and coherent-sheaf filtration on rational support. Their new conclusions are conditional and pending independent review; the source repo remains read-only.
