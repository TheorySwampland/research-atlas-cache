# 54. Finiteness of isolated maximal atypical Hodge-special points in CY4 families

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-54) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-swampland-landscape-research-2026-10-04.md)

Stable problem ID: 54. Reviewed 2026-10-04. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-54).

**Specified proposition.** Let $f:\mathcal X\to S$ be any smooth projective family of connected complex fourfolds with a relatively ample integral polarization $h$, over a smooth connected quasi-projective complex variety $S$. Assume that every fiber $X_s$ has $K_{X_s}\simeq\mathcal O_{X_s}$ and $H^i(X_s,\mathcal O_{X_s})=0$ for $i=1,2,3$. Let $\mathbb V$ be the torsion-free primitive integral local system in $R^4f_*\mathbb Z$, with its cup-product polarization $Q$. Assume its period map is generically finite onto its image and its generic special Mumford–Tate group $G$ has $\mathbb Q$-simple adjoint group.

Use the special Mumford–Tate and Hodge-domain conventions of Urbanik, §§0.1–1.1. A special subvariety is an irreducible component of a locus on which a parallel translate of some integral tensor in a finite direct sum of tensor powers of $\mathbb V$ is Hodge. A special subvariety $Z\subset S$ is strict if $Z\ne S$ and atypical if

$$
\operatorname{codim}_S Z<\operatorname{codim}_{D}D_Z,
$$

where $D$ and $D_Z$ are the generic Mumford–Tate domains for $S$ and $Z$. Prove that the set

$$
\mathcal P(S,\mathbb V)=\{s\in S(\mathbb C):\{s\}\text{ is atypical and maximal among all strict special subvarieties of }S\}
$$

is finite. There is no restriction on the degree or polarization norm of a defining tensor. Each base point is counted once. The proposition does not count the integral flux vectors carried by that point.

**Precision A.** The class of families, primitive lattice, group hypothesis, maximality condition, and counting unit are fixed. Maximality is among **all strict special subvarieties**, not just the atypical ones. A point lying on a larger strict special subvariety is excluded. We explicitly require $\dim Z=0$: a generically finite period map can still have exceptional positive-dimensional fibers, so zero period dimension is not identified with zero geometric dimension. The finite-type algebraic base includes its usual monodromy identifications; no infinitely marked universal cover is used.

**Scope: conditional version and subproblem.** This is the CY4-family, zero-dimensional restriction of Hodge Zilber–Pink, stated using the set $\mathcal A^{\mathrm{iso}}_0$ of Urbanik §1.1. It is a candidate selection of that standard conjecture for this atlas. It is not finiteness of all Hodge vacua: isolated solutions for an individual flux can lie on positive-dimensional Hodge-special loci and are then outside the selected set.

**Existing baseline (2026-10-08).** [Baldi–Klingler–Ullmo](https://arxiv.org/abs/2107.08838) controls positive-period-dimensional atypical loci. [Urbanik, Theorem 1.10 and Corollary 1.12](https://arxiv.org/html/2512.04491v1#S1) proves subpolynomial growth for isolated atypical locations at fixed tensor degree and bounded norm; his cutoff-free finiteness expectation remains stronger. For physical fluxes, the topological tadpole and finiteness properties of the bounded Hodge-class locus are already baseline: see [Grimm–Monnee v3, §2 and §3.2.2, Theorem 1](https://arxiv.org/html/2311.09295v3). Thus the remaining claim removes complexity cutoffs for selected base points; it does not first establish finiteness of isolated bounded-flux loci at a fixed tadpole. No exact cutoff-free theorem was located in the current search.

**Pure theoretical physics: Tier 3, upper.** The remaining gain is a cutoff-independent arithmetic restriction on selected maximal isolated compactification locations. Finiteness properties for bounded physical Hodge-flux loci at a fixed tadpole are already available; the displayed claim adds no effective vacuum count or stabilization result. Its maximality requirement excludes points on larger strict special loci, and general Hodge tensors are not automatically physical fluxes. These limits make the established additional physical contribution focused, even though the mathematical problem is substantial.

**Mathematics: Tier 2, upper.** Cutoff-free finiteness would resolve a substantial zero-dimensional Hodge unlikely-intersection problem for the specified broad CY₄ family class. Subpolynomial bounded-complexity growth does not imply it. The group and maximality restrictions prevent crediting the full Hodge Zilber–Pink conjecture, but leave an important arithmetic-geometric advance.

**Cross-field contribution.** Exact $W=0$ flux conditions are Hodge conditions. Arithmetic special loci therefore give geometric constraints on candidate compactification locations. The connection does not identify every Hodge tensor with a physical flux or every special point with a vacuum.

**Limits.** No bound across different families, compactification topologies, flux-vector multiplicities, or nonzero-$W$ vacua is asserted. Finiteness of the displayed base-point set is not a finite enumeration algorithm. A proof could give no effective bound on the number of points.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 lower, medium. Mathematics: Tier 2 upper–Tier 1 lower, medium. These assess the remaining contribution of the fixed proposition as of 2026-10-08.

## Well-posedness and open-status check

**Verdict: pass for this explicitly restricted proposition; precision A; supported open as checked on 2026-10-04.** The standard definitions make a proof or counterexample recognizable. The unknown existence or number of qualifying points is the conclusion, not an ambiguity in the statement.

The audit distinguishes three counting units. The older Grimm–Monnee version counted components of a flux-pair locus; v3 restricts attention to isolated Hodge-tensor locations after an identified problem with the older version. [Version history and revised §4.1](https://arxiv.org/html/2311.09295v3#S4.SS1). Urbanik's theorem counts special subvarieties by bounded minimal defining-tensor complexity. The current proposition counts selected base points without a complexity bound. These claims are not interchangeable, and no blanket claim that every old flux-vector counting formula is proved is made here.

Urbanik's Q-simple hypothesis already covers the group assumption chosen above, so merely removing that assumption is not the proposed advance. The remaining advance is **cutoff-free finiteness**, which does not follow from $O(q^\epsilon)$ growth at fixed tensor degree: even a logarithm can diverge, and tensor degree is also unbounded here. His paper states the stronger finiteness expectation and does not prove it. Searches through the stated cutoff found no theorem removing those bounds for the displayed general CY4 class.

The geometric restriction remains meaningful because CY4 periods need not lie in a level-one Shimura setting, and a point can acquire exceptional Hodge data without lying on a larger strict special locus. The proposal isolates that arithmetic part of the landscape instead of counting the symmetry loci on which algebraic reductions permit many vacua. Exact CY4 constructions demonstrate the relevance of such distinctions, but neither those examples nor their special K3 reductions prove the proposition for arbitrary families. [Grimm–van de Heisteeg, exact flux vacua and symmetry loci](https://arxiv.org/abs/2404.12422)
