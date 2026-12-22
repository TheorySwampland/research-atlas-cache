# Sources, theorem scope and analytical review

Date: 2026-10-29.

## 1. Frozen starting points

- Working repository starting commit:
  b3e3ab7a9c8cc0744cfa7b234527cfa8d01401e0.
- Reference repository commit, verified unchanged at the start:
  41e72e3ce8b1713e56ea117ba3e3da4ea839ecea.
- Work directory: problem/0039-syk-r-charge-concentration.
- Only the new attempt 20261029-pfaffian-five-shadow is modified.

The repository guide and problem-attempt workflow were reread.
The original problem statement and latest status had just been
audited for the user's gap question. The latest handoff and each
proof input used below were checked before extending its scope.
No other problem directory was read or changed.

## 2. Original proof interfaces retained

The four requested original sources remain pinned to the same
reference commit:

- [pfaffian-third-residual.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-third-residual.md):
  actual Gaussian differential, full incoming image and higher
  primitive corrections.
- [eta-compound-coefficient-stratum.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-compound-coefficient-stratum.md):
  full raw coefficient-rank-one exclusion for odd q at least nine,
  with auxiliary factors allowed to depend on the net.
- [eta-coefficient-span-incidence.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-coefficient-span-incidence.md):
  actual span-image strata, rather than independent tensor parameters,
  and the sufficient strict dimension inequalities.
- [eta-fourth-shadow.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-fourth-shadow.md):
  the full fourth plus third exterior-shadow evaluation rank, including
  the spectator. Body quadratic target dimension is not that rank.

The full actual body presentation and its first syzygy shift are in
[spin-body-decomposition.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-decomposition.md)
and [spin-body-tor.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-tor.md).

The accepted k=1 eta-cohomology range remains odd q at least seven
and body degrees at most q. Complete cubic target-primitive removal
and the rank-one raw theorem remain at odd q at least nine. Their
statements were not enlarged by the new arguments.

## 3. Immediate inherited proof inputs

The latest [middle-four attempt](../20261029-pfaffian-middle-four/ATTEMPT.md)
supplies the all-rank shadow floor five, actual four-response
classification, full b=2 middle four-space classification, and
higher-label middle annihilator for actual length-two ideals.

The [four-shadow attempt](../20261028-pfaffian-four-shadow/ATTEMPT.md)
supplies the complete common-null window, all required compounds
on that entire source subspace, middle five-space classification,
and the precise actual trace condition. Its response-eight proof
was reread to verify that the five-response middle argument applies
without a response-eight hypothesis once the complementary member
is known to have five responses.

The [response-nine handoff](../20261028-pfaffian-response-nine/work/HANDOFF.md)
supplies the dichotomy for an individual quadratic-rank-three
coefficient, the full first-interior scalar injection, and the
complete scalar null-power/curvilinear-three classification.
The last classification was used rather than re-proved or claimed
as new. Rank-one actual projections supply the additional exact
single-symplectic-vector restriction in the new residual.

The [binary pencil proof](../20261028-pfaffian-pencil-closure/work/binary-compound-gap.md)
supplies the deterministic binary bundle splitting for every line
of one constant-rank net. Dualizing that exact sequence establishes
the complete Pfaffian curve used in the new line arguments. No
external Kronecker-form assumption is needed.

The [actual transfer bridge](../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md)
still gives only a conditional first-wall implication from complete
simultaneous compounds; it retains the exact higher Schur residual
when only two compounds are available.

## 4. What is new in this attempt

| Proof | New conclusion | Uniform scope |
| --- | --- | --- |
| middle-divisibility | Exact actual length-two middle annihilator intersected with a singular linear image, including transverse tangent lifts | Every b=2 depth s at least one |
| response-seven-auxiliary | Actual point-line open and rigidity of every four-response member along a line containing its scheme support | Point-line open q at least nine; classified application q at least eleven |
| rank-three-integration | No positive-label individual quadratic-rank-three member in any coefficient-rank-two raw source | Every odd q at least eleven, with no response/shadow assumption |
| five-shadow-planes | Complete depth-one five-shadow determinantal scheme and two actual rank-two normal systems | Body module exists for every odd q at least five; raw corollary q at least eleven |
| polarized-binary-kernel | Entire polarized kernel lies in the Pfaffian span and has dimension h, with explicit basis | Every constant-corank-one binary pencil |
| transverse-binary-residual | Exact transverse sandwich identity, uniform all-line radical bounds, and rank-four/rank-six residual | Response seven, depth-one b=2, every odd q at least eleven |
| null-power-lifts | Complete second and third singular-power critical lift parametrizations | Every depth n=s+1 at least two |

## 5. Analytical review actually completed

The proofs were split between independent collaborators and then
cross-read. Root read every delivered proof. In particular:

- The middle divisibility proof's complete null-window pairing,
  coefficients (5.2)--(5.7), and the n=2,3 endpoint jets were
  independently recomputed. The reduced-secant polar-point condition
  and the third-null-filtration transverse examples were retained.
- The line-rigidity proof was independently checked by root and the
  middle-proof collaborator: complete binary curve, genuine transverse
  skew incidence, both contraction kernels, rational proportionality,
  and both Pluecker alternatives.
- The extension from response four to all responses four/five/six
  was separately checked against the original middle-hyperplane
  theorem and trace. Both collaborators confirmed that it needs no
  response-seven or shadow-five hypothesis.
- The depth-one body proof received a full independent reconstruction
  of its quotient-action table and tangent equations. Root checked
  the Cartan identities, all Borel-fixed types, invariant projection,
  closed embedding, local regularity/global scheme argument, normal
  forms and raw coefficient equations. The invariant weight-zero
  summand's lack of an E-preimage was made explicit.
- The polarized binary proof was independently checked, and a second
  collaborator independently derived the same h-dimensional kernel.
  The arbitrary complement skew block was never set to zero.
- The complete transverse proof was independently reread after root
  wrote it. The block signs and factor three, decomposable-kernel
  scheme argument, full two-dimensional line incidence, and support
  conclusions were checked. The stronger rank-drop inequality was
  written explicitly where nonzero quotient rank is needed.
- Root recomputed the second/third null-power Taylor equations,
  binomial recurrence, parameter counts, and the degree before which
  the relation map can be canceled.

These are exact symbolic and geometric proofs. No finite physical-q
or physical-N exterior rank tests, numerical determinant certificates,
or sampled representation matrices were used.

## 6. Scope corrections preserved in the final text

A proposed finiteness statement for transverse degeneracy directions
was rejected during review. The singular body form defining G_L and
the polarized binary line are different; the latter varies over the
full two-dimensional line space. The accepted conclusion is a proper
at-most-one-dimensional singular-line locus when the Pfaffian span
has even dimension. Its pullback to the body-plane family may have
dimension two. This is explicit in the proof and handoff.

The body three-space G_L is genuine. It has quadratic target five,
and its general planes have individual rank five. Therefore body-only
five-shadow exclusion is false. The complete two actual systems and
their extra delta terms are retained. The rank-two source theorem
does not remove coefficient-rank-three sources in that three-space.

The new results do not bound every eta coefficient-span image,
prove complete second-compound injection, solve the corrected
first-wall differential, establish larger-N induction, or refute
generic full-space RC. The summary and handoff carry these limits.
