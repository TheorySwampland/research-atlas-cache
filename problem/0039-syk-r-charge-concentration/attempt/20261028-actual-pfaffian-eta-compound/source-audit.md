# Sources and scope audit

Date: 2026-10-28. Reference snapshot:
`TheorySwampland/syk-r-concentration@41e72e3ce8b1713e56ea117ba3e3da4ea839ecea`.
Initial working-repository head:
`TheorySwampland/research-atlas-cache@00a653727ca9a942994dd60e4f560813fb56fb67`.
All new work belongs only to this attempt. The statement in
[the problem directory](../../problem.md) is read-only.

## Exact objective and historical entry points

The reference task is the generic full-complex-coefficient RC assertion
for every odd $q\ge3$ and every $N\ge q$, with the nonzero-index residue
qualification as stated in the problem. The current priority is the first
uniform missing degree $H_C^{q+1}$ at $N=3q+3$, for odd $q\ge11$.
Special-family cohomology is not a generic counterexample.

The following entries were used to locate the actual question, inherited
results, current state, and the relevant original proofs:

- [Original unit ENTRY](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration/ENTRY.md),
  [fixed original conjectures](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration/input/conjectures.baseline.tex),
  [input history](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration/input/README.md), and
  [original RESULT](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration/output/RESULT.md).
- [Current unit ENTRY](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/ENTRY.md),
  [current input provenance](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/input/README.md),
  [current RESULT](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/output/RESULT.md), and
  [archived RESULT-14](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/output/RESULT-14.md).
- [Current continuation-17](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/continuation-17.md) and
  [quota handoff](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/quota-handoff-2.md).
- The existing working-repository attempt
  [20261027-primitive-detection](https://github.com/TheorySwampland/research-atlas-cache/blob/00a653727ca9a942994dd60e4f560813fb56fb67/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/ATTEMPT.md)
  and its
  [continuation-11](https://github.com/TheorySwampland/research-atlas-cache/blob/00a653727ca9a942994dd60e4f560813fb56fb67/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/continuation-11.md)
  were read to avoid confusing its auxiliary projected-power results with
  the requested actual-compound route. That attempt was not modified.

## The four requested proofs

| Source | What it actually supplies | What it does not supply |
| --- | --- | --- |
| [pfaffian-third-residual.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-third-residual.md) | Polynomial Gaussian basis change, exact volume-pair cancellation, the complete interior differential, and first-wall compound kernels as nonflat Tor terms. | Higher-compound injection or an argument that eta-primitive corrections disappear. |
| [eta-compound-coefficient-stratum.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-compound-coefficient-stratum.md) | For odd $q\ge9$, no nonzero rank-one coefficient tensor in the actual generic-net raw second-compound kernel, including source-dependent auxiliary factors. | The coefficient-rank-at-least-two strata. Its $q=7$ conclusion is only an auxiliary-stratum dimension bound with body fibers retained. |
| [eta-coefficient-span-incidence.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-coefficient-span-incidence.md) | Exact eta evaluation rank $R(S)=\dim(S\wedge\Lambda^4W)$, incidence over the actual span image, spectator decomposition, and uniform support/border-rank pruning. | Sufficient dimensions for all actual remaining span-image strata. |
| [eta-fourth-shadow.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-fourth-shadow.md) | Sharp numerical spectator budget $B_q(t)$ through the entire auxiliary rank range, and the stated small-span equality/pencil geometry. | Proof that arbitrary low-shadow models occur in the actual kernel, or that the actual high-rank strata meet their incidence budget. |

All four were read in full before the new arguments were developed.

## Scope of the completed k=1 and primitive inputs

The original [first-compound proof](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-spin-eta.md)
proves $U\otimes H_\eta^q\hookrightarrow U^*\otimes H_\eta^{q+2}$
for odd $q\ge7$. Its fixed matched-spin witness includes the two-form
primitive quotient and the full incoming eta image. It then promotes to
generic independent entries and universal polynomial coefficient dependence.
The [lower-range extension](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-matrix-lower-range.md)
applies for every body degree $0\le b\le q$.

The original [second-primitive proof](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-second-primitive.md)
proves, for odd $q\ge9$, that the full cubic target primitive is zero on
one generic full-eta open, simultaneously for every matrix with entries
in the fixed actual quaternionic body span. Its early $q\ge13$ checkpoint
is superseded by the complete top-dual trace proof in the same file.
This removes target repairs but not the raw source.

The [all-width detector](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-all-primitive-detector.md)
already identifies all contraction spaces and the exact top quotient,
proves their zero common annihilator, and proves the limitation of a single
minimum-rank incidence method at maximum compound depth. Those results
are inherited. The binomial rank improvement in this attempt is new.

## Latest rank-two and body interfaces retained

The new geometry starts from the full statements of
[eta-rank-two-auxiliary-pencil.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-rank-two-auxiliary-pencil.md)
and
[eta-pfaffian-base-pencil.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-pfaffian-base-pencil.md).
The former excludes all-decomposable auxiliary pencils whose common vector
is outside the Pfaffian surface, and retains the real joint-response
constraints. The latter distinguishes nonisotropic and isotropic points
and retains the full cochain source. Neither had removed the conic
first-interior channel treated here.

The representation-theoretic inputs are the actual
[body decomposition](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-decomposition.md),
[body resolution](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-tor.md),
[canonical-source theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-net-canonical-source.md),
[adjacent primitive theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-adjacent-primitive.md), and
[body rank-two exclusion](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-rank-two-exclusion.md).
The complete body and its multiplicities remain in all counts.

The latest
[body-ideal obstruction](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-body-ideal-shadow.md)
and
[persistent-symbol boundary](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-persistent-symbol-boundary.md)
show why body-ideal membership, eta closure, and a quadratic persistent
identity cannot replace the actual compound equation. No new proof here
makes that replacement.

Finally, the
[isotropic resonance](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-spin-resonance.md)
already proves actual Pfaffian-family failure on an infinite Pell sequence,
not merely a raw kernel. The
[axial anisotropy theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-anisotropy.md)
repairs the stated matched channel, and the
[complete channel spectrum](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-channel-spectrum.md)
retains other spectral and primitive constraints. None is a full generic
RC result, and none is counted as an increment of this attempt.

## Verification boundary

The new arguments have explicit algebraic proofs in their four notes.
Their key contractions, degree shifts, full incoming/target images,
rank-stratum counts, and scalar inequalities were checked directly during
this attempt. A few exact rational arithmetic checks concerned only
closed constants in the binomial bound. No finite physical exterior-rank
scan, sampled matrix certificate, or independent replacement of compound
coefficients was used.
