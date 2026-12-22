# Sources, exact ranges, and analytical review

Date: 2026-10-28. All new files belong to this attempt. Earlier
attempts and the original problem statement are read-only.

## 1. Pinned continuation

- Working repository: `TheorySwampland/research-atlas-cache`.
- Attempt:
  `problem/0039-syk-r-charge-concentration/attempt/20261028-pfaffian-response-nine`.
- Working head first read:
  `2949babeffe8f7d80e7b64fabb8377d6279d1a1d`.
- Immediate predecessor:
  [pfaffian-pencil-closure at 2949babe](https://github.com/TheorySwampland/research-atlas-cache/tree/2949babeffe8f7d80e7b64fabb8377d6279d1a1d/problem/0039-syk-r-charge-concentration/attempt/20261028-pfaffian-pencil-closure).
- Earlier accepted actual-compound attempt:
  [actual-pfaffian-eta-compound at 690b1809](https://github.com/TheorySwampland/research-atlas-cache/tree/690b1809bb04fb7042d50767d823a35ce5663105/problem/0039-syk-r-charge-concentration/attempt/20261028-actual-pfaffian-eta-compound).
- Reference snapshot:
  `TheorySwampland/syk-r-concentration@41e72e3ce8b1713e56ea117ba3e3da4ea839ecea`.

The repository's `AGENTS.md` and
`workflow/problem-attempt.md` were reread. The new directory,
attempt entry, own-directory-only writes, and commit message follow
that workflow. Publication uses the then-current branch head as
parent and changes only this attempt's files.

## 2. Controlling original proofs and inherited scope

The four explicitly requested original proofs continue to control the
meaning of the task:

| Pinned original source | Retained role |
| --- | --- |
| [pfaffian-third-residual.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-third-residual.md) | Actual Gaussian normal form, all compound blocks, and the need to inspect the complete corrected differential. |
| [eta-compound-coefficient-stratum.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-compound-coefficient-stratum.md) | Complete actual rank-one raw-source exclusion for every odd $q\ge9$, including source-dependent auxiliary coefficients. |
| [eta-coefficient-span-incidence.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-coefficient-span-incidence.md) | Full raw kernel after the spectator open, actual coefficient-span image, and the full generic-$\eta$ incidence criterion. |
| [eta-fourth-shadow.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-fourth-shadow.md) | Exact fourth/third shadow budget with the spectator retained; no complete surviving-stratum bound is supplied by this batch. |

The inherited first-compound theorem remains valid for odd $q\ge7$,
in body degrees at most $q$. The full cubic primitive exclusion in
[pfaffian-second-primitive.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-second-primitive.md)
holds for odd $q\ge9$, generic full $\eta$, and every actual matrix
whose entries lie in the fixed body three-space. These are inherited
premises, not new results.

The prior handoff was read as a list of closed and open branches.
In particular the complete Grassmann-pencil exclusion and linear
shadow floor four were used as already established, while its
first-interior and response-nine stopping boundaries were the
subjects of this continuation.

## 3. Full body and actual-net inputs

The body module, the complete first relation, its minimal resolution,
levelness, and the actual graded duality come from
[spin-body-decomposition.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-decomposition.md)
and
[spin-body-tor.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-tor.md).
All symplectic multiplicities are retained. The scalar apolar model
is used with the fixed actual body quadratic.

The inclusion of the entire raw source in the summed positive ideal
is the inherited result of
[spin-compound-adjacent-primitive.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-adjacent-primitive.md),
together with its bare-channel input. Its range is already odd
$q\ge7$. The quadratic image floor three for nonzero coefficients
in that ideal follows from
[spin-body-rank-two-exclusion.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-rank-two-exclusion.md).
This is not a claim that a coefficient is divisible by one chosen
body form.

The complete one- and two-point reductions use
[spin-body-two-point-annihilator.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-two-point-annihilator.md).
The noncollinear length-three lemma, including nonreduced schemes
and all positive-second-label mixtures, comes from the preceding
[body-rank-three note](../20261028-pfaffian-pencil-closure/work/body-rank-three.md).
The present complete reduced-three-point exclusion also treats
scalar channels, using their actual inverse forms.

The response maps $C_A,C_K$, the floor $w(A)\ge4$, and the
correlated inclusion $D_a\subset\ker C_K$ are retained literally
from
[eta-rank-two-auxiliary-pencil.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-rank-two-auxiliary-pencil.md).
The previous
[common-Pfaffian-pencil proof](../20261028-pfaffian-pencil-closure/work/common-pfaffian-pencil.md)
and
[nondecomposable-pencil proof](../20261028-pfaffian-pencil-closure/work/nondecomposable-pencil.md)
supply the no-$3\to4$ compression result, tangent-plane expansion,
and previously closed structured family.

## 4. What is new in each proof

| New note | New result and exact scope |
| --- | --- |
| [first-interior-compound.md](work/first-interior-compound.md) | Full first-interior actual compound isomorphism for every odd $q\ge9$, all coefficient ranks and mixed-source projections. Exact isotropic blocks plus allowed anisotropy and a uniform resonant quadrupole calculation. |
| [quadratic-net-reduction.md](work/quadratic-net-reduction.md) | Complete individual quadratic-rank-three dichotomy in the full positive ideal; actual syzygy classification, levelness, and full low-depth relations. |
| [rank-nine-body.md](work/rank-nine-body.md) | Complete joint quadratic-shadow-three plane classification, fixed representation coefficient, conic-degree obstruction, single-depth curvilinear annihilator refinement, and entire $c(K)=9$ rank-two raw-stratum exclusion for odd $q\ge9$. |
| [decomposable-member.md](work/decomposable-member.md) | Full tangent-member family and nonzero-pairing secant-member family with $A_0\wedge B=0$, for every odd $q\ge11$, including the borderline actual incidences at $q=11$. |

The existence of spin-net kernels at special isotropic parameters was
already known to be insufficient evidence against generic RC. The
new first-interior proof removes its specified kernels by an actual
deformation. It does not assert that every other body channel of that
special family is injective.

The c-nine classification is a fixed-target result. Knowing only
individual quadratic rank three does not give its vector-bundle
degree argument. The last step explicitly uses the complete
first-interior actual operator.

## 5. Independent analytical review

The main proofs were developed in parallel and independently checked
before integration.

- **First-interior operator:** checked the Laplacian quotient, literal
  compound coefficients, exchange parities, all total-spin blocks,
  the determinant and exact factorization, endpoint values, compression
  of allowed anisotropy, the quadrupole coefficient, and the resonant
  second-order Schur calculation. The full-channel and mixed-source
  conclusions were separately checked.
- **Quadratic-net reduction:** checked the complete syzygy alternatives,
  scheme structures, equality of ideal tails, every source/socle
  shift, levelness, the dual surjection in the complete-intersection
  case, and the lower rank of projected full Cartan relations.
- **Joint target theorem:** checked scalar inverse forms and
  conciseness, all four length-three scheme types, projection
  injectivity, removal of mixed components, fixed symplectic factor,
  algebraic variation of the singular annihilator, and the bundle
  degree contradiction. The exact chain from $c(K)=9$ to a source
  in the first-interior channel was reviewed independently.
- **Tangent and secant families:** checked all coefficient-support
  cases, literal skew evaluation ranges, vector-scale markings,
  flag dimensions, borderline $q=11$ incidence irreducibility,
  constant rank of the linear constraints, and every skew witness.
  Their projected minors were checked to define three distinct
  reduced noncollinear points. The secant pairing condition and
  its failure in the remaining zero-pairing case were retained.
- **Integration:** checked that all generic-net conclusions can be
  taken on a finite intersection of nonempty opens for each fixed
  $q$, and that full $\eta$ is never asserted to preserve body
  isotypic summands.

This is analytical cross-review, not a formal proof-assistant
certificate. No finite physical-$q,N$ exterior-matrix rank experiment
is used as evidence for the universal claims. The exact small
matrices in the text are representation-theoretic blocks or symbolic
skew restrictions with fully proved roles.

## 6. Retained limitations

Rank-two sources outside the newly excluded auxiliary families,
all higher coefficient ranks, and the actual full-$\eta$ incidence
estimate remain. The preceding
[complete corrected-differential bridge](../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md)
is retained without deleting its low incoming images, boundaries,
primitive corrections, or higher terms. Its complete hypotheses
are not established by the new channel and stratum exclusions.
Neither first-wall vanishing, larger-$N$ induction, nor all-odd-$q$
generic RC is claimed.
