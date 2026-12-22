# 29. Exponential spin-correlation decay in the planar O(3) lattice sigma model

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-29) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Stable problem ID: 29. Formulation reviewed 2026-09-29; release scope checked 2026-10-07. **Well-posedness: Pass. Precision: A. Open status: Claimed resolved; verification pending.**

## Release update of 2026-10-07

**Current disposition: claimed resolved; verification pending.** The relevant exact claim is [Proposition 2.1(i), p. 9, of the O(3) continuum companion](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-canonical-massive-continuum-limit-of-the-two-dimensional-O3-model-October-4-2026/massive-continuum-o3.pdf). Its uniform covariance estimate on sufficiently large unpinned rectangular tori implies this dossier's all-coupling periodic-limsup bound; the [release review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/openai-mathematics-release-review-2026-10-07.md#problem-29) gives the deduction. The separate free-boundary O(n) theorem and its Lean formalization alone do not establish that periodic statement. The periodic estimate and its dependencies have not been independently certified here. The dossier moves to the [verification register](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/announced-resolutions.md#problem-29), with its proposition and ratings unchanged.

[Full release review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/openai-mathematics-release-review-2026-10-07.md).

**Specified proposition.** On \(\Lambda_L=(\mathbb Z/L\mathbb Z)^2\), for integers \(L\ge3\), take spins \(\sigma_x\in S^2\), normalized rotation-invariant measure \(d\omega\), periodic boundary conditions, and
\[
d\mu_{\beta,L}=Z_{\beta,L}^{-1}
\exp\!\left(\beta\sum_{\langle xy\rangle}\sigma_x\cdot\sigma_y\right)
\prod_{x\in\Lambda_L}d\omega(\sigma_x),
\]
with each nearest-neighbor edge counted once. For every fixed \(\beta>0\), prove that there exist \(C_\beta\in[1,\infty)\) and \(m_\beta>0\) such that
\[
\limsup_{L\to\infty}
\left|\mathbb E_{\mu_{\beta,L}}[\sigma_0\cdot\sigma_x]\right|
\le C_\beta e^{-m_\beta\|x\|_2}
\qquad\text{for every }x\in\mathbb Z^2.
\]
Each fixed \(x\) is reduced modulo \(L\) before taking the limit. The same constants must therefore bound every local weak subsequential limit of these periodic measures.

**Precision A.** The spin space, interaction, normalized finite-volume measures, periodic thermodynamic-limit prescription, observable, coupling range, and order of quantifiers are fixed. Local weak subsequential limits exist by compactness; uniqueness of the infinite-volume Gibbs state is not assumed. The constants may depend on β but must work for all fixed separations and all such periodic subsequential limits.

**Scope: subproblem / candidate formalization.** The \(N=3\) lattice two-point sector of Polyakov's mass-generation prediction.

**Baseline before the October 2026 release.** Aru–Garban–Sepúlveda's 2025 analysis keeps the fixed-N mass-generation question open and examines a proposed argument against it; it does not refute the stated O(3) prediction. Delgadino–Smith's 2026 theorem concerns the large-N linear sigma model, not fixed N=3 compact lattice spins. No solution of the specified periodic-limit statement was found in the 2026-09-29 update. [Aru–Garban–Sepúlveda, §§1.1 and 6](https://link.springer.com/article/10.1007/s00220-024-05208-y), [Delgadino–Smith, v1, 2026-01-27, introduction and equations (1.7)–(1.9)](https://arxiv.org/html/2601.19630v1)

**Pure theoretical physics: Tier 2, upper.** Establishes mass generation throughout the finite-coupling domain of a basic non-Abelian lattice sigma model and excludes an intervening massless phase for the specified spin correlations. It controls a central feature of the nonperturbative sigma-model picture.

**Mathematics: Tier 1, lower.** Resolves a central qualitative phase-structure question for a standard continuous-spin model beyond currently controlled temperature or large-\(N\) regimes.

**Cross-field contribution.** Turns a QFT mass-generation prediction into an exact decay statement for explicitly defined probability measures.

**Limits.** Does not construct the continuum QFT, prove an exact S-matrix or mass normalization, establish \(\log m_\beta\sim-2\pi\beta\), or automatically control all connected observables.

**Plausible range and confidence.** Physics: Tier 2 lower–upper, medium. Mathematics: Tier 2 upper–Tier 1 lower, medium.

## Earlier well-posedness and open-status check of 2026-09-29

This dated assessment is preserved as history. Its open-status conclusion is superseded by the release update above.

**Assessment: PASS; Precision A; supported-open as checked on 2026-09-29.**

The original periodic-limsup formulation is mathematically fixed. For each finite torus the compact spin space and positive bounded Gibbs density give a finite nonzero partition function. Taking \(L\ge3\) merely avoids degenerate tiny-torus edge conventions and does not affect the limit. The value at \(x=0\) forces \(C_\beta\ge1\), so making that lower bound explicit changes no content.

The order of quantifiers is essential: for each finite positive coupling one pair of constants must work for every separation after the prescribed thermodynamic limit. It is not enough to give a rate depending on \(x\), or a bound only on each fixed finite torus. Conversely, no rate uniform as \(\beta\to\infty\), finite-volume wraparound estimate, or unique Gibbs state is required. Compactness provides local weak subsequential limits. Since \(\sigma_0\cdot\sigma_x\) is a bounded continuous local observable, the limsup inequality transfers to every such periodic limit with the same constants. These measures retain rotation symmetry and zero one-point spin expectation. The claim concerns their spin two-point function; it does not assert a spectral gap controlling all observables or all possible boundary-selected Gibbs states.

[Aru–Garban–Sepúlveda, published 2025, §§1.1 and 6](https://link.springer.com/article/10.1007/s00220-024-05208-y), discusses the unresolved mass-generation question and the percolation-based reasoning proposed against it. Its counterexample concerns an intermediate heuristic step; its metric-graph conclusions do not give a counterexample to this fixed square-lattice statement. [Delgadino–Smith v1, 2026-01-27, introduction and equations (1.7)–(1.9)](https://arxiv.org/html/2601.19630v1), explicitly distinguishes the finite-\(N\) compact-spin conjecture from its continuum linear-sigma, large-\(N\) theorem. Taking \(N\to\infty\) first cannot be substituted for \(N=3\).

Fresh 2026 searches for O(3)/Heisenberg exponential decay, Polyakov mass generation, proofs, and counterexamples returned that large-\(N\) result and numerical or differently regulated work, without a complete proof of the displayed bound. The status is therefore supported-open, with the usual search-coverage limitation rather than a claim that every unpublished argument was reviewed. Existing high-temperature or large-\(N\) control does not settle all finite couplings at fixed \(N=3\). No repair changes the proposition's scope, so retain physics Tier 2 upper, mathematics Tier 1 lower, and their existing ranges and confidence.
