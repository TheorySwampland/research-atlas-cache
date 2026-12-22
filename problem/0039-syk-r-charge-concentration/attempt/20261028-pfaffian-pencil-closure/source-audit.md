# Source audit and inherited ranges

Date: 2026-10-28. The new arguments are in this attempt only. The problem
statement and all previous attempts are read-only.

## 1. Pinned starting point

- Working repository: `TheorySwampland/research-atlas-cache`.
- This attempt: `problem/0039-syk-r-charge-concentration/attempt/20261028-pfaffian-pencil-closure`.
- Working `main` first read this turn:
  `c2b1edcb83cf0e047aa05ab21368e0fe36fa28cb`.
- Preceding accepted attempt:
  [20261028-actual-pfaffian-eta-compound at 690b180](https://github.com/TheorySwampland/research-atlas-cache/tree/690b1809bb04fb7042d50767d823a35ce5663105/problem/0039-syk-r-charge-concentration/attempt/20261028-actual-pfaffian-eta-compound).
- Reference repository and snapshot:
  `TheorySwampland/syk-r-concentration@41e72e3ce8b1713e56ea117ba3e3da4ea839ecea`.

The working repository's `AGENTS.md` and `workflow/problem-attempt.md`
were checked against the current starting commit. They require a new
attempt directory, writes restricted to that attempt, and a commit named
`Attempt 0039-syk-r-charge-concentration/20261028-pfaffian-pencil-closure`.
The final publication uses the latest working branch head as parent and
contains only this attempt's files.

## 2. The four requested baseline proofs remain controlling

The preceding attempt's detailed audit and the current continuation retain
the same four original files:

| Reference proof | Exact retained role |
| --- | --- |
| [pfaffian-third-residual.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-third-residual.md) | Actual Gaussian normal form and all compound blocks; no first-wall vanishing is supplied by one block. |
| [eta-compound-coefficient-stratum.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-compound-coefficient-stratum.md) | Actual rank-one raw-source exclusion for every odd $q\ge9$, including auxiliary coefficients depending on the net. |
| [eta-coefficient-span-incidence.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-coefficient-span-incidence.md) | Full raw source after the inherited spectator open; the actual coefficient-span image, eta evaluation, and incidence criterion remain unchanged. |
| [eta-fourth-shadow.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-fourth-shadow.md) | Exact fourth/third shadow budget with the spectator. This attempt supplies source exclusions, not a dimension bound for all surviving coefficient-span strata. |

The complete first-compound injection remains the inherited theorem for
odd $q\ge7$, in body degrees at most $q$. The complete cubic target
primitive is already removed for odd $q\ge9$ by
[pfaffian-second-primitive.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-second-primitive.md),
for generic full eta and every matrix in the fixed body three-space.
Neither theorem is reproved or counted as new here.

## 3. Inputs to the new pencil closure

The exact full body presentation and minimal resolution are inherited from
[spin-body-decomposition.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-decomposition.md)
and
[spin-body-tor.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-tor.md).
They are used as actual maps, with every symplectic multiplicity and
every first relation retained.

The source lies in the full summed body ideal on the nonempty net open
proved in
[spin-compound-adjacent-primitive.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-adjacent-primitive.md),
combined there with the bare-channel theorem. This inclusion is valid
already for odd $q\ge7$. The complete
[spin-body-rank-two-exclusion.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-body-rank-two-exclusion.md)
then gives quadratic image dimension at least three for each nonzero
coefficient in that ideal. The new raw rank-two shadow theorem is stated
conservatively at $q\ge9$, the common range used for the final pencil
exclusions.

The Pfaffian embedding, response floors, outside-surface Grassmann-pencil
exclusion, and the necessary actual inequality
$c(K)\le3+\min w$ are inherited from
[eta-rank-two-auxiliary-pencil.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-rank-two-auxiliary-pencil.md).
The remaining common-Pfaffian source equation is retained exactly from
[eta-pfaffian-base-pencil.md](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/eta-pfaffian-base-pencil.md).
The new work closes this source when its auxiliary pencil is entirely
decomposable; it does not replace that raw equation by an independent
cochain or a small auxiliary-parameter count.

## 4. New statements versus inherited precedents

- The preceding attempt already computed the tangent-plane body quotient
  and scalar midpoint radical. The new two-form note extends the quotient
  to both plane orbits and determines the **entire** two-generator Koszul
  homology as one-variable modules. Its nonzero midpoint $H_1$ is retained.
- The new body-shadow theorem classifies every two-plane of minimum
  linear growth, including mixed body types. Its noncollinear length-three
  annihilator lemma is a new use of the full actual relation.
- The $s=0$ polynomial realization and a special binary Borel-pencil
  splitting already appear in
  [spin-compound-channel-spectrum.md, (10e)--(10i)](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/spin-compound-channel-spectrum.md).
  The sharpness example specializes that inherited realization. The new
  binary theorem extends the splitting to every constant-corank-one
  alternating pencil and all compounds, hence to every line of one
  actual net. Its minimum-shadow application and complete Grassmann-pencil
  closure are not the old Borel-family result.
- The tangent-plane expansion theorem and the structured nondecomposable
  pencil exclusion retain the coefficients of one net. Their family with
  $c(K)\le9$ blocks a coarse ten-response argument, not generic RC.
- The previous attempt's complete corrected-differential dilation theorem
  and Schur residual remain the bridge to first-wall vanishing. They are
  not counted again as new, and their hypotheses are not asserted here.

The one additional external theorem is the splitting of vector bundles
on $\mathbb P^1$. The original source was checked:
[Grothendieck (1957), Theorem 2.1, pp. 126--127](https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/AG/AG-25.pdf).
The actual quotient's degree and its alternating self-duality are proved
in the new binary note, rather than assumed from a generic bundle model.

## 5. Verification and limits

The new arguments were developed on independent branches and then
cross-reviewed. The review explicitly checked:

- both body-plane specializations and the full Koszul degree shifts;
- the finite length-three scheme argument and its right-exact use of the
  actual presentation;
- the constant-rank adjugate argument and the exact cubic-factor step;
- the saturated Pfaffian line bundle, the all-compound formula, and its
  simultaneous every-line scope;
- the actual alternating-block codimension counts and tangent response
  coefficients, including dependence on arbitrary $s$;
- the distinction between body-only examples, actual raw sources, eta
  cohomology, and the complete corrected differential.

No finite physical exterior-rank certificate, replacement of compound
coefficients by independent matrices, truncation of incoming images, or
formal proof-assistant certificate is claimed. The remaining general
nondecomposable auxiliary pencils and higher coefficient ranks prevent
full second-compound and RC conclusions.
