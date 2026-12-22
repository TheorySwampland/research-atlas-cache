# Source

Started: 2026-10-27. Updated: 2026-10-28 (Asia/Shanghai).

## Authorization and destination

Owner authorized continued research in `TheorySwampland/research-atlas-cache` and specified `TheorySwampland/syk-r-concentration` as read-only. The destination already contains problem 0039. Its governing [attempt workflow](https://github.com/TheorySwampland/research-atlas-cache/blob/6a9eb81c596a21765f20c2f2caa793f2cfb7bc7c/workflow/problem-attempt.md) requires writes confined to a new attempt directory and the commit message `Attempt 0039-syk-r-charge-concentration/20261027-primitive-detection`.

Destination baseline observed: `6a9eb81c596a21765f20c2f2caa793f2cfb7bc7c`. No other problem or attempt is a write target.

## Pinned source

All source-unit links below use source commit `6a5d7c246b392972ddbc4c51fea1fe70cc464d35`.

- [ENTRY.md](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/ENTRY.md): complete research instruction, read in full. Its current direction is general arguments, without further finite-instance enumeration or numerical rank certificates.
- [Input statement](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/input/39-syk-r-charge-concentration.md) and [input authority](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/input/README.md), read in full.
- [RESULT.md](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/output/RESULT.md): current status and route index, read selectively; not a claim that all 2,735 source-unit files were independently reviewed.
- [Final Euler continuation](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/continuation-20261027-euler.md): the immediate continuation point.

## Used mathematical input

1. [Joint strong-symbol socle](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/20261027-joint-strong-symbol-socle.md) and [deleted quotient](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/20261027-forced-socle-in-deleted-joint-quotient.md): generic top coefficient injection. The new two-layer theorem states this hypothesis explicitly; it does not re-certify the entire inherited proof chain.
2. [Four-coefficient Euler obstruction](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/20261027-four-coefficient-euler-obstruction.md): Hilbert function, positive Euler characteristic, and conditional fixed-vector detection.
3. [Primitive separation](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/20261027-primitive-separation-and-contraction-exclusion.md): generic $(D,a,b,c,d)_q\cap\operatorname{Ann}(D)_q=0$. Used only when interpreting a prospective levelness theorem as detection of actual primitive residuals.
4. [Projected-power Vandermonde](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/20261027-projected-power-vandermonde.md): $\det M(a)=c_p\Delta(a)^{\kappa_p}$, with the scalar still undetermined.
5. [Collision quotient](https://github.com/TheorySwampland/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/20261027-projected-power-collision-normal-map.md): actual quotient normal map and its unresolved ranks.

These are research records with their stated proof status, not independently certified external theorems. New arguments and inherited inputs are distinguished in each result.

## Current boundary

The source records the full RC proposition as unresolved. Its inherited uniform coverage is $q\le N\le3q+2$, with additional finite coverage and a separate all-$N$ cubic result. The first uncovered **uniform** lower-gap statement is generic $H_C^{q+1}=0$ at $N=3q+3$. Those inherited ranges were not independently re-proved in this attempt.

The four-coefficient detection problem is an intermediate bottleneck. Its solution alone must not be labeled a proof of all-$q$, all-$N$ RC: the original coefficient, normal-variation, incidence and propagation obligations have to be tracked separately.

## Literature check

- [Eisenbud–Schreyer, arXiv:math/0005055](https://arxiv.org/abs/math/0005055) supplies general BGG context. The two-strand statement here is derived directly by dualizing the Cartan resolution, with its grading displayed.
- [Brambilla, arXiv:math/0505290v2](https://arxiv.org/abs/math/0505290v2) concerns generic cokernel bundles under specific hypotheses, including special stability applications.
- [Song, arXiv:2401.03586v1](https://arxiv.org/html/2401.03586v1) concerns kernels of general matrices between sums of line bundles. It does not establish stability for the coefficient-constrained exterior bundle map arising here.

No generic-kernel stability theorem is imported without checking its hypotheses.


## New proofs and publication scope

The first batch was committed as [`0b5ca9a8543d9ed5104f62f817cdaa3fb11dfcb6`](https://github.com/TheorySwampland/research-atlas-cache/commit/0b5ca9a8543d9ed5104f62f817cdaa3fb11dfcb6). The second batch stays in the same isolated attempt and adds the actual line-base theorem, the residual Gram obstruction, the interpolation formula, the exact two-cluster kernel, and the normal-order obstruction. The top-level result and entry are updated to describe both batches.

The line-base proof adapts the compact invariant-tensor and rank-stratum method of the pinned joint strong-symbol source, with all new degrees, effective primitive support, transport inequalities and constants checked explicitly. Its actual generic injection does not depend on an additional unproved matrix-rank hypothesis. The two-cluster calculation and its rank-fraction consequence are direct Boolean Lefschetz arguments. The first-normal-map obstruction additionally uses the pinned Vandermonde determinant identity, including the possibility that its scalar is zero.

The interpolation follow-up also consulted [Raicu--Sam--Weyman--Yang, arXiv:2602.15175v2](https://arxiv.org/html/2602.15175v2) concerning powers of binary forms. No abstract representation isomorphism or theorem about a square locus is used to assert injectivity of the actual mode operator. Identification with an injective map covered by that literature remains unproved.

Only this attempt directory is a publication target. The source repository, the destination problem statement, and all other attempts are unchanged by this work. No finite physical instance or numerical rank certificate was generated.

## Third batch: 2026-10-28

At the start of this continuation, remote target `main` was `fcff4ccf2d523974569923de35213eb9ebcb4471`, and source `main` still matched the pinned `6a5d7c246b392972ddbc4c51fea1fe70cc464d35`. The current source snapshot is therefore unchanged.

New direct proofs in this batch are:

- Stable weighted-lowering surjectivity, the complete actual first-normal map at every admissible two-cluster specialization, and the parity-transfer identity giving a strict improvement over the best unperturbed two-cluster rank bound for every parameter.
- A Sylvester-resultant reduction of the entire rectangle action to a fixed operator, with exact kernel/rank identification on every distinct-weight configuration.
- Actual two-coefficient detection on the critical symmetric even channel before quotienting by the base image, plus a full-evaluation source chart after the actual quotient and the removal of a redundant proportional-pair parameter.

The normal-map proof uses the preceding exact two-cluster theorem and derives all derivative constants from the actual projector. The new all-split first-order singularity does not require the source Vandermonde determinant identity. The parity-transfer comparison uses Pascal's identity with the primitive truncation endpoints retained. The rectangle proof uses the prior actual divided-symmetrization formula and then derives the needed resultant and evaluation identities directly. The critical-even proof checks its primitive support, invariant metric rescaling, highest-weight rank floor and two-layer incidence bounds explicitly.

The direct calculations and scope boundaries were cross-checked. No new external theorem is imported, and no finite parameter enumeration or numerical rank certificate was used. The unresolved fixed-operator injectivity, residual higher-order ranks, base-image quotient strata and full RC proposition remain visibly separate from the new theorems.

## Fourth batch: 2026-10-28

The preceding third batch was published as [d66880b70b891480e70283ee6be36b03990f470a](https://github.com/TheorySwampland/research-atlas-cache/commit/d66880b70b891480e70283ee6be36b03990f470a). At the start of this continuation, target main still had that head, and source main still matched the pinned 6a5d7c246b392972ddbc4c51fea1fe70cc464d35.

New direct proofs in this batch are:

- A uniform injective degree band $d\le\lceil p/2\rceil$ for the actual fixed rectangle operator. The proof uses Schur branching, Pieri positivity and the hook-content formula, including an explicit endpoint argument. Together with the previously proved translation covariance, it confines any nonzero kernel to a higher-degree translation-invariant homogeneous input.
- Generic surjectivity of powers of weighted lowering in the stated stable range, with exact two-valued-weight ranks outside it. The complete odd original-split second-normal map includes the source-lift correction $M_1R$, identifies every nonzero primitive block with weighted lowering squared, and yields a simultaneous analytic rank witness with its residual types displayed.
- A full-source evaluation-rank floor and a joint incidence estimate through the same actual base image. The resulting border-rank exclusions cover the common quotient kernel and, at a smaller threshold, every member of the actual pencil. The base tensor is kept fixed across its repeated rows; no invariant metric is assumed for a quotient by a source-dependent image.
- A counterexample to ordinary symmetric-multiplication factorization of the complete covariant rectangle family, together with a separate faithful centered-evaluation comparison map. The latter is not identified with the actual moment operator.

The degree-band argument was independently reviewed. The weighted-power and two-row quotient arguments were independently reviewed; the one-row and whole-pencil extension was checked against the same parameter-incidence calculation. The complete second-normal projection coefficients, product components, source correction, cokernel determinant and residual decomposition were checked directly. The dependency-free [bivariate check](check/second_normal.py) verifies five identities in independent indeterminates, with [saved output](check/second_normal.json); it performs no finite exterior calculation or numerical rank computation.

The binary-forms paper above was consulted again for its explicit distinction between a specific Foulkes--Howe restriction map and an abstract Hermite-reciprocity isomorphism (Theorem 1.4 and Section 4.5). No result from that paper is imported to assert injectivity of $\Psi_p$. Full fixed-operator injectivity, the determinant scalar, high-border-rank pencil sources, and the complete RC proposition remain open.

Publication remains confined to this attempt. Any concurrent destination commits are preserved by publishing on the current target head with an expected-head check. No write is made to the source repository or another attempt.

## Fifth batch: 2026-10-28

The preceding fourth batch was published as [7c68c74c46b9d0734acddde4357e626797bf65ce](https://github.com/TheorySwampland/research-atlas-cache/commit/7c68c74c46b9d0734acddde4357e626797bf65ce). At the start of this batch, target main still had that head and source main still matched the pinned 6a5d7c246b392972ddbc4c51fea1fe70cc464d35.

This batch adds four proof notes and extends the original normal-order note:

- Exact generic weighted-lowering-power ranks, using a newly adopted published Hilbert-function theorem after explicit actual-map duality and normalization. This gives the full generic B-direction second-normal rank and a strict improvement over the fourth-batch witness for every odd $p\ge5$.
- Global actual-quotient evaluation-rank restrictions, complete exclusion of noncritical common sources, critical cylinders with arbitrary noncritical components, and whole-pencil injection on three large coordinate subspaces.
- Explicit centered-power, subdiscriminant-power and mixed-product highest-weight witnesses for the actual fixed operator. Their proofs use uniform symbolic alphabets and exact moment coefficients.
- A general derivative-equivariance lemma propagating detected highest spaces to entire source SL2 strings, with reflected high-degree bands and an explicit dimension formula.
- A Smith-exponent consequence of the inherited Vandermonde identity: any full-rank deformation from the original two-cluster point requires orders growing linearly with $p$, even if both clusters move.

### Newly adopted primary theorem

Bernd Sturmfels and Zhiqiang Xu, [Sagbi bases of Cox–Nagata rings](https://ems.press/journals/jems/articles/1920), J. Eur. Math. Soc. 12 (2010), 429–459, [DOI 10.4171/JEMS/204](https://doi.org/10.4171/JEMS/204), [published PDF](https://ems.press/content/serial-article-files/31717?nt=1): Theorem 7.10 and Corollary 7.12, pp.453–454. Theorem 7.1 supplies the generator degrees for the level-zero endpoint.

The final journal text, including the generic hypothesis of the underlying Hilbert-function calculation, was inspected. This published theorem is adopted as an external input, not independently re-proved. The new [weighted-lowering note](work/weighted-lowering-generic.md) supplies the complete reduction from the actual restricted lowering operator to its quotient ring, the general-configuration normalization, tree-to-path specialization, reflection formula and actual second-normal application.

For provenance clarity, the initial preprint had a conditional tree-count statement; the revised preprint and final journal version contain the theorem used here. A later [Booth–Singh–Vraciu text, arXiv:2410.22542v2](https://arxiv.org/pdf/2410.22542v2), Conjecture 5.4, labels an overlapping square-power lattice-path formula conjectural. The precise path conversion and the resulting citation-status distinction are recorded in the new proof note. No conjecture from that text is used as an input, and no claim about the full history of the distinct exterior-algebra conjecture is made.

### Scope and validation

The generic weighted-power statement is kept separate from an all-distinct statement. In contrast, the new rectangle submodule injections transfer to every distinct ambient-weight configuration through the already proved exact action and evaluation maps.

The new pencil proof keeps exact projected coefficient kernels in its affine-fiber estimates and the same actual base in every incidence. The source-string proof uses only derivative covariance; it does not assume that the fixed operator is an SL2 module homomorphism. The higher-order obstruction is conditional on the inherited determinant identity and does not determine its scalar.

All new arguments are general-parameter proofs. The existing scalar checks remain available, while new identities and inequalities are derived algebraically in the notes. No finite exterior-instance enumeration or numerical rank computation was performed. No unchanged input was subjected to an additional independent verification cycle. Publication remains confined to this attempt, preserving concurrent destination commits and the read-only source boundary.


## Sixth batch: 2026-10-28

The preceding fifth batch was published as [05229b6b25db892fa866f907cd1c15c2a980a39c](https://github.com/TheorySwampland/research-atlas-cache/commit/05229b6b25db892fa866f907cd1c15c2a980a39c). At the start of this batch, target main had that head and source main still matched the pinned 6a5d7c246b392972ddbc4c51fea1fe70cc464d35. The source ENTRY and the current continuation note were read before the new work. Concurrent destination commits are preserved at publication.

This batch adds four proof notes:

- [Ordered Gram incidence and noncritical elimination](work/pencil-ordered-gram.md): a general ordered two-block affine-fiber lemma, complete actual common-constant-kernel vanishing for all $s\ge2$, a quantitative codimension bound, and injection of every pencil member on the full noncritical source. The latter yields an actual quotient bundle and reduces the degree-one question exactly to independent critical-even source pairs.
- [Same-degree multiplicity](work/projected-power-same-degree.md): an explicit two-index subdiscriminant/centered-quadratic family with jointly independent actual images, a complete multiplicity formula, and linear growth in one highest degree.
- [Subdiscriminant algebra](work/projected-power-subdiscriminant-algebra.md): extends the preceding family to all non-pure subdiscriminant monomials satisfying the actual source cost. Weighted leading monomials and exact Bernstein capacities prove their joint image independence. The exact count includes an explicit same-degree family of size $2^{K-2}$, with $K=\lfloor\sqrt{\lfloor n/2\rfloor+9}\rfloor-1$, so detected multiplicity is at least exponential in $\sqrt n$ at an explicit higher degree.
- [All-order cluster reduction](work/projected-power-all-order-cluster.md): complete actual block kernel equations at arbitrary equal-weight clusters; an explicit Lefschetz spectral filter; generic projected-power injection for $N\ge3q$; and the full quadratic double-collision splitting, with its exact remaining quotient-normal criterion.

No new external theorem is adopted in this batch. The new arguments use the previously proved actual channel metrics, rank floor, rectangle formula and string lemma, plus direct finite symbolic identities and ordinary Lefschetz decomposition. The final equivalence in the double-collision note explicitly retains the pinned source's determinant identity and does not establish its unknown scalar. The external Cox–Nagata input remains relevant to the fifth-batch generic weighted-power theorem, not an implicit proof of the new full-cluster ranks.

The new mathematical steps were checked where they changed the conclusion: exact projected coefficient kernels, independent and shared actual coefficient slots, the fixed-base quantifier, quotient-bundle reconstruction, symbolic collision orders, weighted leading monomials, nonzero capacity diagonals, the filter spectrum, supercritical target positions, and the pair-splitting scalar. Empty source ranges in the general cluster formula are explicitly assigned dimension zero. No unchanged theorem or symbolic script was independently rechecked without a concrete reason.

The repeated output alphabets and multiplicity variables are general polynomial witnesses. No finite physical $(q,N)$ instance, parameter search, exterior-matrix enumeration or numerical rank certificate was produced. The source repository remains read-only; writes remain confined to this attempt. Full RC, full four-coefficient levelness, the independent critical-pair map and the critical determinant scalar remain unresolved.

## Seventh batch: 2026-10-28

The preceding sixth batch was published as [88460fd6e6885023dda1278f455a642601f4e04f](https://github.com/TheorySwampland/research-atlas-cache/commit/88460fd6e6885023dda1278f455a642601f4e04f). At the start of this batch, target main still had that head and source main still matched the pinned 6a5d7c246b392972ddbc4c51fea1fe70cc464d35. The source ENTRY and current continuation were read before the new research.

This batch adds five complete proof notes:

- [Top primitive reduction](work/pencil-top-primitive.md): actual whole-pencil injection on the full noncritical source plus every lower critical Lefschetz layer, a smaller exact quotient bundle, and identification of the primitive two-form coefficient pair that remains independent of that quotient. Before the quotient, its generic pencil has a rank-one polynomial kernel module whose generator degree is at least $s$.
- [Fixed multiplier sector](work/projected-power-multiplier-sector.md): a nonzero-endpoint extension of the actual collision-capacity triangle, removal of the pure-$H$ exclusion, completion for each fixed product of centered power sums, and an explicit odd-degree family with detected multiplicity exponential in $\sqrt n$.
- [Sharp strong Lefschetz threshold](work/projected-power-strong-lefschetz.md): one uniform two-cluster projected-power witness has maximal rank in every full Boolean multiplication degree and every power when $N\ge3a-1$. Rectangular Schur minors prove sufficiency; the primitive Lefschetz string proves impossibility for every primitive degree-$a$ element when $2a\le N\le3a-2$.
- [Primitive Frobenius form](work/projected-power-primitive-frobenius.md): a general nondegenerate primitive restriction, an exact splitting of the bottom double-collision target, and two exact sequences reducing all three old collision conditions to one smaller square operator. Its remaining invertibility is not assumed.
- [Exact symplectic-power kernel](work/symplectic-power-kernel.md): a generic two-form power has critical-even kernel dimension exactly $\binom{6s+2}{2s-2}$, and every specialization in that power family has at least this kernel. The proof uses actual Darboux sectors, Frobenius duality and the established weighted-lowering rank, then sums their multiplicities by a generating identity.

No new external theorem is adopted. The top primitive note's raw two-form corank and the symplectic-power kernel use the already adopted generic weighted-lowering theorem, with its published Sturmfels–Xu input. The other new statements are direct symbolic arguments using the established actual maps. A targeted check of the final published Cox–Nagata Theorem 7.10 and Corollary 7.12 confirmed the previously used level and leaf data after a literature lead raised a citation-status question; it did not change the adopted theorem or its scope. No uninspected new preprint is used as an input.

Checks were confined to new or changed steps: the truncated critical transport and coefficient independence; the primitive covariant's UFD saturation and weight lower bound; integer-multiplicity interpolation and the exact pure-term coefficient; the Schur minor's feasible row interval and sharp threshold; primitive Frobenius noncancellation; the actual double-collision source lift and exact sequences; and the sector-to-lowering duality in the structured power family. Existing symbolic scripts and unchanged inherited statements were not subjected to a new independent verification cycle.

The new full Boolean rank theorem is not promoted to primitive transversality. The raw two-form pencil is not promoted through the dependent quotient. Different fixed multiplier sectors are not added without an independence proof. The structured-power kernel is not treated as a counterexample in the full coefficient space. No finite parameter enumeration or numerical rank certificate was used. The source remains read-only, writes remain confined to this attempt, and full RC, the actual degree-one quotient map and the critical determinant scalar remain unresolved.

## Eighth batch: 2026-10-28

The preceding seventh batch was published as [9c17984b68300f30ff6a910ba649dd9581725181](https://github.com/TheorySwampland/research-atlas-cache/commit/9c17984b68300f30ff6a910ba649dd9581725181). At the start of this batch, target main was 771db50e44079d989246c114421a465ff6142ef7; the complete attempt subtree was unchanged from that publication. Source main still matched the pinned 6a5d7c246b392972ddbc4c51fea1fe70cc464d35. The source ENTRY and current continuation were read before research.

This batch adds four complete proof notes:

- [Exact kernel covariant](work/pencil-kernel-covariant.md): constructs the actual raw two-form kernel from a specified singular nonsymmetric Jack polynomial, proves the Boolean multiplication equation, extends it polynomially to the full symplectic coefficient space, and proves gcd one. The generic raw pencil's unique right minimal index is exactly $2s$, with its entire graded kernel dimension determined.
- [Forced kernel](work/projected-power-forced-kernel.md): for every $N\ge2a$, computes the exact generic first-power kernel or image forced by $L^{N-2a+1}g=0$, including multiplication by $L^c$. Every second and higher power $L^cg^k$ has ambient maximal rank, even below the first-power strong Lefschetz threshold.
- [Actual cluster coefficient](work/projected-power-cluster-coefficient.md): proves all-power ambient maximal rank of the actual filtered coefficient $H$, derives the precise common-weight $H,G,J$ identities, and fixes the primitive inverse along common translation. It also proves the corresponding result for $f_B^2H$ and identifies the critical ambient annihilator as an exact graph over $h^\perp$.
- [Odd compression](work/projected-power-odd-compression.md): derives a positive Hermitian compression of the actual rectangle operator, then uses Hall orthogonality to handle finite-variable evaluation beyond the stable degree range. It jointly detects an explicit Schur-Q source space of dimension exponential in $n$, including a specified single-degree exponential-size family. General detected vectors are lifted by a proved inverse-Lefschetz construction, not an unsupported highest-weight assertion.

### Newly adopted primary input

The kernel-covariant proof adopts the following two precise inputs:

- C. F. Dunkl, [Singular polynomials for the symmetric groups, arXiv:math/0403277v1](https://arxiv.org/pdf/math/0403277), Proposition 4, Proposition 8 and the equal-entry symmetry in Section 4. With $N=3s+1$, $\mu=2s+1$, $m=2$, their regular singular polynomial indexed by $(2^s,0^{2s+1})$ has the required two-row orbit. The strict gcd inequality is checked explicitly in the new note.
- C. F. Dunkl, [Singular polynomials and modules for the symmetric groups, arXiv:math/0501494v1](https://arxiv.org/pdf/math/0501494), Theorem 2. Its necessary divisibility condition at reduced parameter $-1/(s+1)$ excludes the adjacent two-row type. This is used only after deriving the actual multiplication/Dunkl identity.

The positive-compression note uses the standard Schur-P/Q basis, normalization and dominance expansion explicitly stated in Z. Hamaker, E. Marberg and B. Pawlowski, [Schur P-positivity and involution Stanley symmetric functions, arXiv:1701.02824v4](https://arxiv.org/html/1701.02824v4), introduction, Section 2.4 and the proof of Corollary 4.42. S. Okada, [Pfaffian Formulas and Schur Q-Function Identities, arXiv:1706.01029v1](https://arxiv.org/html/1706.01029v1), Theorem 4.1, gives the standard one-row generating series and Pfaffian construction. No rank or positivity theorem for the present operator is imported from either paper.

The primary texts and the stated theorem locations were inspected. The existing generic-corank-one theorem, with its earlier Cox–Nagata dependency, is retained as an input rather than independently re-proved. All actual-map identifications, polynomial extensions, positivity and finite-variable tests, rank formulas and same-weight identities are supplied in the new notes.

### Scope and validation

The new calculations retain the actual projectors, source constraints and shared coefficients. The raw kernel covariant does not prove the quotient-image intersection zero. Ambient maximal rank of $H$ is not transferred to its primitive or $\ker f_B^3$ restrictions. The annihilator graph description does not establish invertibility of its slope. The Schur-Q vectors are not called highest-weight vectors, and overlapping detected degree spaces are combined only by taking a certified maximum.

No finite physical parameter instance, numerical rank certificate or parameter enumeration was used. The symbolic coefficient prefixes, partition formulas and pairing identities are general constructions. Existing scalar checks were not rerun without changed premises. Publication remains within this attempt and preserves concurrent destination commits. Full RC, the actual quotient degree-one map, the critical determinant scalar and the reduced double-collision inverse remain unresolved.


## Ninth batch: 2026-10-28

The preceding eighth batch was published as [f802f10e6314b149e809266a699cf88acc63b9a3](https://github.com/TheorySwampland/research-atlas-cache/commit/f802f10e6314b149e809266a699cf88acc63b9a3). At the start of this batch, target main was e9a64f7f480b7da8fa4cd14901b8e6ff490ca518. Its complete attempt subtree was unchanged from that publication; the prepared subtree is 9bb608d1c830ebbd043fed198988027904050b36. Source main still matched 6a5d7c246b392972ddbc4c51fea1fe70cc464d35. The source ENTRY was read completely after continuation, and the current destination attempt workflow was read. Concurrent destination work is preserved at publication.

This batch adds four complete proof notes:

- [Actual kernel core](work/pencil-kernel-core.md): an affine ordered-incidence theorem for prescribed top subspaces and closed cones, with an explicit exponential dimension budget. It detects the entire raw covariant core after the actual shared-base quotient, constructs a further quotient bundle, and excludes a growing global covariant secant cone from all pointwise actual kernels.
- [Balanced primitive Frobenius forms](work/projected-power-balanced-frobenius.md): exact zero/nondegenerate alternatives for all balanced $L^cg^k$ pairings, a canonical actual target splitting, exact witness signature, and universal faithfulness and trace zero for first-power primitive compression. Every nonzero real primitive multiplier gives an indefinite first-power form.
- [Further collision reduction](work/projected-power-collision-reduction.md): a same-weight intersection of consecutive primitive images, generic injection of the entire lowest even source block, and exact rational elimination with every retained source correction. The new residual square is on $P_{q+1}\oplus LP_q$. It also computes the actual cluster coefficient's raising defects and supplies additional $LH$ and $fH$ inverses.
- [Full stable-band accretivity](work/projected-power-stable-accretivity.md): a self-contained weighted Fock bound and exact Hermitian-part calculation prove a uniform $1/8$ estimate on every degree $d\le n=p-1$, including all even modes. The actual complete band, reflected band and highest strings are injected. At degree $n+1$ a Hall-test hyperplane is injected and the residual actual kernel has dimension at most one.

### Input and verification boundary

No new external theorem is adopted. The pencil note retains the earlier actual Gram tensors, Boolean-sector rank floor, and the exact raw covariant with its recorded external dependencies. The balanced and collision proofs use the actual projectors and established two-cluster witness; the new consecutive-primitive identity and lowering calculation are explicit. The full-mode Fock estimate, negative-norm sum and finite-evaluation Hall test are derived in the new note. Literature leads involving Specht/discriminant matrices did not supply an identification with the actual remaining maps and are not used as inputs.

Checks focused on changed conclusions: the shared higher-critical coefficient as an affine offset; all independent Darboux sectors and the fixed-base incidence; the distinction between a linear core quotient and nonlinear cone exclusion; the actual same-weight normalization and all three lowered collision terms; the source correction in every retained row; the primitive pairing's zero threshold, signature and trace; weighted degree in the Fock multiplication bound; and the codimension-one finite-evaluation test. These are analytic general-parameter arguments, not finite physical instances. No finite $(q,N)$ enumeration, numerical rank certificate, or independent review of unchanged results was performed. Existing scalar scripts were not rerun.

The new quotient depends on the primitive two-form pair. The collision left inverse is justified on a proved nonempty open, but the residual square's inverse is not assumed. Stable accretivity above degree $n$ is not promoted through finite evaluation without the Hall test. The possible next-degree kernel line is not declared absent. All changes remain inside this attempt; the source repository is read-only. Full RC, general degree-one actual-pencil injection and the critical determinant scalar remain unresolved.


## Tenth batch: 2026-10-28

The preceding ninth batch was published as [20d310496ce1af56a0bb73e4b238ef6222073f31](https://github.com/TheorySwampland/research-atlas-cache/commit/20d310496ce1af56a0bb73e4b238ef6222073f31). At the start of this batch, target main was a8280b26460ecfacf949439fa66c53cbcd6ff647. The attempt subtree remained 7e8bb4ce905dbbb3d2e95d7bd1f6e37b3d81deb3; its complete 47-file blob manifest was checked against the previous publication before preparing new writes. Source main still matched the pinned 6a5d7c246b392972ddbc4c51fea1fe70cc464d35, and its ENTRY was read completely. The current attempt workflow retains the same own-directory boundary and exact commit-message requirement. Concurrent destination commits outside this attempt are preserved at publication.

This batch adds four complete proof notes:

- [Consecutive common-weight decomposition](work/projected-power-consecutive-decomposition.md): a full joint target decomposition for every $N\ge3q$, using the actual projected powers of all lower degrees. A finite coefficient transformation makes the entire separate-type determinant a Vandermonde determinant with nonzero explicit factors. It yields an isomorphism of the full quotient by the top primitive image and an explicit residual collision target fixed along common translation.
- [Actual three-cluster first normal](work/projected-power-three-cluster-normal.md): an exact coherent $H=\sigma_qLG$ configuration, its complete kernel, the complete actual first-normal rank and retained boundary combinations, and a highest source sector whose complete first derivative vanishes. The original-matrix rank bound uses a displayed source/target rescaling. The positive scalar and cokernel identities are checked in an indeterminate, not by finite rank calculations.
- [Highest finite-evaluation defects](work/projected-power-highest-evaluation.md): the stable translation boundary identity, the centered highest evaluation ideal, exact small partition bases, actual highest-kernel bounds, explicit Hall-test spaces, and jointly propagated strings in a uniform extension of the accretive range. The degree-$n+1$ line remains an explicit unresolved admissibility condition.
- [Pencil normal and saturation](work/pencil-normal-saturation.md): a forced first-normal module with the actual fixed base included, its complete second-normal quotient including all raw preimages of the eliminated image, and a uniform generic-base theorem excluding small fixed target-test spaces from the quotient dual. The critical-only two-monomial and five-cycle normal constructions have an explicitly auxiliary scope.

### Adopted inputs and changed-step checks

No new external theorem is adopted. The common-weight proof uses the established forced-kernel and balanced-form witnesses; its finite polynomial transformation and complete determinant are proved explicitly. The new collision normal uses the earlier generic weighted-lowering theorem and its already recorded Cox–Nagata dependency. The pencil's complete raw kernel input retains the previously adopted singular-polynomial dependencies. The new base-transpose rank floor and incidence proof are given from the actual exterior pairing and highest-weight degeneration. The rectangle argument reuses the established accretivity bound, then proves the stable translation identity, centered ideal and finite-evaluation consequences.

Literature leads on Jack separation operators did not provide an identification with the actual rectangle map and are not adopted as proof inputs. No unproved Jack diagonalization, arbitrary-matrix substitution, or independence of the shared projected powers is assumed.

The new [scalar check](check/collision_normal.py), with [saved output](check/collision_normal.json), verifies ten identities in $\mathbb Q(q)$. It checks the displayed scalar simplifications and nonzero expansion, not the complete primitive derivative argument. It performs zero finite parameter substitutions, constructs zero finite exterior instances, and computes zero numerical ranks. Existing scalar scripts and unchanged earlier proofs were not rerun. Checks of new steps focused on all source and target types in the joint determinant; the actual $\partial G$ term and old-image quotient in the first normal; the two previous source corrections on the highest sector; the stable translation boundary; and the saturated actual-pencil denominator.

### Remaining boundaries

The new direct sum is asserted for $N\ge3q$; it does not supply the missing cancellation isomorphism at $N=3q-1$. The new first-normal rank is a strict gain over its displayed degeneration, not claimed to dominate every prior bound. Its bare highest sector is nonzero and requires the corrected second normal. The explicit rectangle preimages must still be tested against the original separate-degree rectangle. The pencil's fixed high-weight tests fail after a generic base, but this does not prove its actual second classes vanish. Delaying base columns cannot remove their saturated image. Complete RC, general actual-pencil degree-one injection, full rectangle injection and the critical determinant remain unresolved.
