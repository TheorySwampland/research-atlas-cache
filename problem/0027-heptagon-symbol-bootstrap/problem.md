# 27. All-loop existence and uniqueness in the heptagon MHV symbol bootstrap

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-27) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-27).

Stable problem ID: 27. Reviewed 2026-09-29. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

**Specified proposition.** Let \(V_{2L}\) be the rational vector space of weight-\(2L\) integrable symbols in the fixed 42-letter alphabet \(a_{ij}\) of arXiv:2511.09669v2, equation (2), satisfying its 840 allowed adjacent pairs, first entries \(a_{1j}\), last entries \(a_{2j},a_{3j}\), and the parity and dihedral actions in equations (33)–(34). Fix \(S_1=-\mathcal S(Y_7)\), with \(\mathcal S(Y_7)=[a_{11},a_{21}a_{37}/a_{25}]+\mathrm{dih.}\) and the source's coupling convention. Use the shuffle product for multiplication of symbols. Given \(S_1,\ldots,S_{L-1}\), let
\[
R_L=[t^L]\log_{\shuffle}(1+\sum_{j=1}^{L}t^jS_j),\qquad L\ge2.
\]
Apply the ordered collinear degeneration (9), \(\eta\to0\) before \(\epsilon\to0\), and express the resulting symbol in the physical nine-letter hexagon alphabet and the spurious letters specified in §III, including \(\eta',\tau'\) of (10). Require all dependence on the spurious letters to vanish in the leading collinear symbol of \(R_L\), as in that section. Conjecture: for every \(L\ge2\), this recursively defined affine system has exactly one solution \(S_L\in V_{2L}\). This asserts both existence and uniqueness after the one-loop normalization has been fixed.

**Precision A.** This is a fixed family of finite-dimensional rational affine systems, with alphabet, symbol equivalence, integrability, adjacency, symmetries, ordered boundary map, and one-loop normalization specified by the text and source. The shuffle logarithm makes the BDS-like to remainder conversion explicit. The homogeneous-kernel statement alone is not sufficient: each affine system must also be nonempty. No assumption that physical all-loop amplitudes belong to this ansatz is part of this mathematical claim.

**Scope: subproblem.** A mathematical subproblem for a specified symbol ansatz.

**Existing baseline.** As of **2026-10-08**, the source's five-loop calculations support the affine-bootstrap pattern but expressly conjecture its all-order extension. Physical membership in the assumed alphabet is a separate input, not a conclusion of this dossier's uniqueness statement. The 2026 presentation of recurrent patterns supplies further discussion of finite data rather than a general uniqueness theorem. No exact all-weight resolution was located. [He–Jiang–Li–Liu, §§I–III, Table 1 and Appendix A](https://arxiv.org/html/2511.09669v2); [He, slides on E₆ symbols and recurrent patterns](https://indico.mpp.mpg.de/event/11294/contributions/41678/attachments/22099/28462/symbol_slides_He.pdf).

**Pure theoretical physics: Tier 3, upper.** Certifies sufficiency of the specified constraints inside one symbol ansatz. Without a separate theorem placing the physical amplitudes in that ansatz at untested orders, it does not itself determine their symbols; its direct physical contribution is therefore focused.

**Mathematics: Tier 3, upper.** Proves uniform existence and uniqueness for this particular E₆-based family of affine systems. The all-weight quantifier is meaningful, but the proposition does not classify general symbol spaces or establish a broader correspondence.

**Cross-field contribution.** Relates physical boundary conditions to linear-algebraic structures of cluster variables and iterated integrals.

**Limits.** Does not prove that the actual physical amplitudes belong to this MPL alphabet at all loops, or determine constants invisible to the symbol.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 lower, medium. Mathematics: Tier 3 upper–Tier 2 lower, medium.

## Well-posedness and open-status check

**Original audit: PASS, with a recommended explicit recursion; grade A retained.** The original dossier already distinguishes the BDS-like quantity from the BDS-normalized remainder and refers to an inhomogeneous recursive system after fixing one loop. A fresh reading of the source confirms that these qualifications are consequential and correct. Its collinear statement is not “take the BDS-like symbol to a finite limit,” and not a homogeneous uniqueness theorem before choosing a scale. The replacement writes the shuffle logarithm so that either misconception is harder to introduce when the dossier is split out.

In a fixed weight, every object belongs to a finite-dimensional tensor space over Q, modulo standard multiplicative identities of the specified letters. Integrability is the vanishing of the wedge-dlog contractions at adjacent positions. Cluster compatibility, first/last entries and symmetries define a linear subspace V. The ordered degeneration in source equation (9), including the order of its two small parameters, defines the boundary operation. One must retain and cancel the spurious letters after reduction to the independent boundary alphabet; arbitrary word-by-word cancellation before that reduction would be basis-dependent.

At loop L the shuffle logarithm has the form R_L=S_L+P_L(S_1,...,S_{L-1}), where P_L is already fixed. Consequently removal of the collinear spurious letters is affine in S_L. A counterexample may be either an empty affine space or a nonzero homogeneous kernel at some weight. The phrase “unique up to normalization” in finite-loop discussions must not be imported as an additional free rescaling at every order. With the source's nonzero S_1 fixed, the inhomogeneous terms fix the scale where they are nonzero; the conjecture itself asserts that no further ambiguity survives at any order. Existing finite-loop data are evidence for that assertion, not a proof of its homogeneous-kernel part.

**Status: supported-open, checked 2026-09-29.** Searches used the exact title, “heptagon all-loop uniqueness,” “six-loop heptagon symbol,” and proof/counterexample variants. The latest version located was 2511.09669v2, dated 2025-11-21. Section III explicitly proposes the all-order extension after reporting five-loop checks; Appendix A fixes the conversion and symmetry conventions. No complete solution of this exact family was located. Search absence cannot exclude private or unindexed developments, and the computation itself was not rerun in this audit.

**Current assessment.** The current significance assessment is recorded in the [2026-10-08 full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-27). This is a theorem about an ansatz and its boundary map. It does not establish all-loop MPL/alphabet closure of actual heptagon amplitudes, determine their transcendental constants, or supply an all-orders integrated-amplitude construction. Those would be additional claims.
