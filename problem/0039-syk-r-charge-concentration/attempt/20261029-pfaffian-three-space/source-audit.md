# Source, scope and verification audit

Date: 2026-10-29. All new writes are confined to this attempt.

## 1. Repository state

The reference head was checked unchanged at
`41e72e3ce8b1713e56ea117ba3e3da4ea839ecea`.
The working `main` head at the start was
`63896698cb0034c601d9660212cc57204727f4d1`.
The latest published attempt for this problem remained
`20261029-pfaffian-transverse-flags`, committed as
`9b4d555144988b9b1b284974e13a1682427764ca`.

The repository guide, attempt workflow and latest
[handoff](../20261029-pfaffian-transverse-flags/work/HANDOFF.md)
were read before new research. Older attempts and the original problem
statement were not edited. No other problem directory was used.

## 2. The problem and the retained original proof interface

The first-wall target remains, for every odd \(q\ge11\), full generic
\(C\in\Lambda^qV\) with \(\dim V=3q+3\),

\[
\ker(C\wedge:\Lambda^{q+1}V\to\Lambda^{2q+1}V)=C\wedge V.
\]

The original all-odd-\(q\), all-\(N\) RC statement is still the
ultimate goal. The results of this attempt concern specified actual
raw second-compound strata.

The four key original sources, previously read in full and retained at
the unchanged reference revision, are:

- [pfaffian-third-residual.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-third-residual.md):
  the exact polynomial Gaussian differential, its correlated compounds,
  and the nonflat Tor residual. Its higher entries and primitive repairs
  cannot be dropped.
- [eta-compound-coefficient-stratum.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-compound-coefficient-stratum.md):
  generic raw coefficient-rank-one exclusion for odd \(q\ge9\),
  including net-dependent auxiliary coefficients. The \(q=7\) case
  is not a completed rank-one exclusion.
- [eta-coefficient-span-incidence.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-coefficient-span-incidence.md):
  the actual coefficient-span image and its spectator-sensitive
  incidence criterion, rather than an independent Grassmannian count.
- [eta-fourth-shadow.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-fourth-shadow.md):
  the exact fourth-plus-third shadow budget and the distinction between
  an exterior-space minimizer and an actual raw source.

The first-compound input applies for odd \(q\ge7\), in body degrees
at most \(q\), on actual eta cohomology with its full incoming image.
The second-compound cubic-primitive theorem applies for odd \(q\ge9\).
These inherited hypotheses are unchanged. The exact
[transfer bridge](../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md)
still requires all relevant actual compounds, or the complete corrected
Schur residual, before giving the first-wall kernel equality.

## 3. Body and raw-source inputs used in the new proofs

The full
[body presentation](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-decomposition.md)
retains every symplectic representation factor, the complete
\(\operatorname{Sym}^bH\) generator space, and all Cartan relations.
For \(b=2\), depth \(s\), the critical source is literally
\(S_s\otimes\operatorname{Sym}^2H\); the first relation degree is
\(s+1\) and the first syzygy degree is \(s+4\).

The earlier
[four-shadow plane theorem](../20261029-pfaffian-middle-four/work/four-shadow-pencils.md)
proves the five-dimensional floor for all \(b=2\) coefficient planes,
including arbitrary multiplicities and mixtures. Its exact canonical
plane is

\[
\alpha_s=x^s e^2,\qquad
\beta_s=2s x^{s-1}ye^2+3x^s ef,
\quad \dim S_2\langle\alpha_s,\beta_s\rangle=5.
\]

The complete depth-one
[five-shadow classification](../20261029-pfaffian-five-shadow/work/five-shadow-planes.md)
gives the actual three-spaces \(G_L\), their complete five-equation
system, and containment of every coefficient space of dimension at
least two and quadratic shadow at most five in one \(G_L\).
Its full target table is used without changing any coefficient.

The [previous continuation](../20261029-pfaffian-transverse-flags/output/RESULT.md)
excluded rank-two realizations of those planes for odd \(q\ge11\).
Its missing coefficient-rank-three \(G_L\) case is the starting point
of the present witness, not a consequence assumed from that result.

The original
[adjacent primitive theorem](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-adjacent-primitive.md)
removes the complete depth-zero \(b=2\) primitive channel for every
\(h\ge2\), or odd \(q\ge5\), as its equation (16) states.
The full original proof was reread to check this exact range.
Together with the
bare-channel theorem it places the entire remaining raw source in
the jointly generated positive body ideal for odd \(q\ge7\).
That is a sum of three images, not divisibility by a single body form.

## 4. The two independent actual-net witnesses

[depth-one-representation.md](work/depth-one-representation.md) uses
one actual equivariant net on
\(U=\operatorname{Sym}^{2h}\mathbb C^2\). The invariant symmetric
form identifies \(E,F,H\) with skew maps, and
\(\Omega=xF-yH-zE\) is invariant for the simultaneous body and
auxiliary action. Its complete compound is used.

The restricted kernel on \(G_x\) is Borel-stable, so a nonzero
kernel would contain a highest vector. The three cases of its last
nonzero coefficient are exhausted explicitly. An independent
[review](work/three-space-review.md) checks them in a different
monomial basis; the second case uses a different actual equation.
The primary researcher also rederived the full affine polynomial
identities and the equivariance signs.

The same spin witness works for every \(G_L\). The generic conclusion
uses proper projection of a projective bundle of possible kernel lines.
It does not take an unproved intersection over infinitely many generic
opens.

[binary-degeneration.md](work/binary-degeneration.md) provides a separate
fixed-\(G_x\) witness. Its proof retains all first-order repairs and
uses the second-order cokernel obstruction to remove the complete
initial kernel. It is explicitly scoped to a fixed three-space before
the equivariant theorem is invoked.

Both arguments are uniform in \(h\ge2\). No finite physical-parameter
rank test, sampled determinant, or independent compound coefficient
is used. Neither witness is claimed to be an injection on the entire
nine-dimensional depth-one source.

## 5. Higher-depth full-body audit

[higher-depth-shadow.md](work/higher-depth-shadow.md) was independently
checked by the representation branch and the primary researcher,
and checked again in the final bridge review. The audited steps are:

- the complete degree-\(s+2\) relation image and the absence of a
  syzygy before degree \(s+4\);
- the invariant-quadratic isomorphism in every positive depth;
- the full singular-square kernel and its weight restrictions;
- the exact Cartan expressions for the three possible low-shadow
  highest lines and their complete annihilators;
- all Borel-fixed-plane cases, including the \(s=2\) weight-zero
  exception and its exact \(120c=c\) contradiction;
- the full quadratic inverse image of the canonical five-dimensional
  target, followed by the projective three-space exclusion;
- the mixed-depth and full-multiplicity rigidity argument, including
  all projected rank-one and rank-two cases and the scalar compatibility
  between the remaining depth-one components.

The individual positive-body quadratic-rank floor and the earlier
full-module plane floor are explicitly cited. The argument does not
infer that all higher-depth five-shadow planes form a single orbit,
and does not assume a smooth or reduced plane scheme. The only
fixed-point statement needed is proved directly by raising and torus
limits in a closed projective representation.

## 6. The all-depth actual bridge and complete projection

[all-depth-five-shadow.md](work/all-depth-five-shadow.md) combines
the body results with the same actual spin net. The complete canonical
plane table yields the nonzero obstruction \(6h(h+s+1)\) for every
\(h\ge2,s\ge1\). The other Borel-fixed lines use their exact
quadratic annihilator \(\mathbb Cx^2\); the proof takes a highest
vector in the full invariant raw kernel before applying \(EE\) and
\(HH\). It does not assert that these operators have no joint
kernel on an arbitrary auxiliary vector.

The map \(\Phi_a\) is linear in the entire raw tensor and has
image precisely \(S_2\mathcal S(a)\). Thus the shadow-at-most-five
condition is closed projectively, including coefficient-rank drops.
The fixed-net kernel incidence is Borel-stable; its hypothetical
fixed tensor line has a Borel-stable complete coefficient span.
Every possible dimension is then excluded by an already proved
actual restriction. Proper projection in the actual net parameter
space supplies the simultaneous generic open. This is not the
unjustified replacement of all coefficient spaces by selected lines.

Every projection to a depth and every functional on its full
symplectic factor commutes with the literal compound and body
multiplication. Projected shadow cannot increase. Applying the
new theorem to every such projection proves vanishing of the
entire positive-depth \(b=2\) component, even when other labels
occur in the original source.

The depth-zero adjacent theorem has its own nonempty open for
\(h\ge2\). Irreducibility permits intersection with the new
positive-depth open; the particular spin net is not asserted to
satisfy the adjacent theorem. Hence the final full-projection
range is genuinely all odd \(q\ge5\). This restricted
low-shadow rank-one argument does not extend the original general
rank-one raw theorem at \(q=7\).

The primary researcher read the complete bridge and checked the
matrix table, highest-weight coefficients, projectivity and
quantifiers, full symplectic projection, and inherited depth-zero
range. The independent [review](work/three-space-review.md) records
a separate verification of the bridge and its higher-depth inputs.

## 7. Unchanged obligations toward RC

The new locus concerns quadratic multiplication by the actual body
three-space. The eta evaluation rank is still the fourth-plus-third
exterior shadow from the original coefficient-span incidence theorem.
No actual eta image-stratum inequality has been supplied merely by
closing this quadratic-shadow locus.

The incoming image, eta-boundaries, full target primitives, spectator,
and primitive repairs remain mandatory. The first-compound and
cubic-primitive ranges in §2 are unchanged. Sources with quadratic
body shadow at least six, scalar channels and higher positive labels,
the rest of the second compound, all required higher corrected terms,
the first-wall equality, and the larger-N induction remain unresolved.

The final [result](output/RESULT.md) and [handoff](work/HANDOFF.md)
state these boundaries explicitly. All new arguments are symbolic
and uniform in the displayed parameters. No sampled physical rank,
unrelated compound coefficient, auxiliary rectangle injection, or
special-family failure is promoted to a generic RC conclusion.
