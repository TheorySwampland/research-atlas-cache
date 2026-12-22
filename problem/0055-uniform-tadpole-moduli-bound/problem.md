# 55. A uniform tadpole cost for complete geometric Hodge-vacuum stabilization

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-55) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-swampland-landscape-research-2026-10-04.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-55).

Stable problem ID: 55. Reviewed 2026-10-04. **Well-posedness: Version awaiting specification. Precision: B. Open status: Open in source; formulation incomplete.**

**Specified target.** In geometric Calabi–Yau fourfold compactifications, a quantized primitive flux of type $(2,2)$ should require a charge cost growing at least linearly with the number of complex-structure moduli if its complete Hodge equations isolate the complex structure. The intended bound must compare different compactification families. It is restricted to geometric $W=0$ Hodge vacua and complete local stabilization; it is not the strong claim about arbitrary partial stabilization at nonzero $W$.

The source is the generalized Hodge-locus tadpole conjecture of Grimm–Monnee, §4.3, equations (4.7)–(4.8). It proposes positive-dimensional bounded-norm Hodge loci when the moduli dimension is sufficiently large compared with the norm, with constants independent of the norm and the number of moduli but allowed to depend on other VHS data. [Source formulation](https://arxiv.org/html/2311.09295v3#S4.SS3)

## Fixed geometric and stabilization conventions

Let $X$ be smooth, connected and complex projective with $\dim X=4$, $K_X\simeq\mathcal O_X$, and $H^i(X,\mathcal O_X)=0$ for $i=1,2,3$. Choose an integral ample class $h$. Work with rational middle cohomology modulo torsion and impose the physical shifted quantization condition

$$
G+\frac{c_2(X)}2\in H^4(X,\mathbb Z)/\mathrm{torsion},\qquad h\cup G=0.
$$

Require $G$ to be of type $(2,2)$, and put

$$
L(G)=\int_XG\wedge G,\qquad N_{\mathrm{flux}}=\frac12L(G),\qquad n=h^{3,1}(X).
$$

The positive sign of the quadratic form on primitive $(2,2)$ classes follows from Hodge–Riemann. A continuous real-flux optimization does not satisfy the quantization condition. The shift is retained; replacing it by an integral unshifted lattice is an extra restriction, not a harmless convention for every fourfold. [Witten, flux quantization](https://arxiv.org/abs/hep-th/9609122)

Transport $h$ and $G$ in a simply connected local versal deformation chart at $X$. Let $\mathcal H_G$ be the analytic locus where the transported $G$ remains of type $(2,2)$. Here complete local stabilization means $\dim_X\mathcal H_G=0$, evaluated in the full local complex-structure space. It does not mean isolation after restricting to a symmetric subfamily, or merely a rank computation for a truncated quadratic potential. Higher-order equations can isolate a vacuum even when its Hessian has a kernel.

The prospective implication has the form

$$
n>C_1,\quad n>C_2L(G)\quad\Longrightarrow\quad\dim_X\mathcal H_G>0.
$$

## The remaining specification gap

**Precision B.** The outstanding choice is the **uniformity class and the permitted dependence of $C_1,C_2$**. One must decide whether the same pair works for every displayed geometric fourfold, or whether it is indexed by specified discrete data, and then enumerate exactly those data. An unspecified phrase such as “other details of the variation” is insufficient: the polarization lattice, rank, Hodge numbers, topology, and degree may encode the very growth the conjecture is meant to constrain.

This is a finite, identifiable choice in a standard geometric setup, so B is appropriate. It is not an unknown definition of quantum gravity. Nor is B assigned merely because the constants are unknown: a fully fixed assertion $\exists C_1,C_2>0\,\forall(X,h,G)$ would already be A. The current entry does not silently make that stronger universal choice on the source's behalf.

A fixed-family interpretation is inadequate. For one family, $n$ is fixed; allowing $C_1$ to depend arbitrarily on that family permits $C_1\ge n$, making the implication empty. Conversely, a universal positive coefficient can be much too small to obstruct stabilization within a physical tadpole budget. An eventual numerical bound stronger than a specified threshold is an additional proposition and must be rated separately.

**Scope: source conjecture with a specified geometric $W=0$ restriction; uniformity awaiting specification.** The chosen shifted lattice and local versal-isolation conventions are an editorial restriction of the broader source proposal. They do not claim equivalence to all its abstract-VHS versions. This problem concerns the flux-induced complex-structure potential, not complete Kähler-modulus stabilization or all corrections to a string vacuum.

**Existing baseline.** Reviewed **2026-10-08**. [Bakker–Grimm–Schnell–Tsimerman](https://arxiv.org/abs/2112.06995) gives bounded self-dual-flux finiteness in a fixed family, not a lower cost for isolated loci across growing moduli dimensions. [Grimm–Monnee, §4.3, Conjecture 3 and equations (4.7)–(4.8)](https://arxiv.org/html/2311.09295v3#S4.SS3) leaves the dependence of the constants on other VHS data to be specified. [Graña et al.](https://arxiv.org/abs/2204.05331) supports linear scaling under asymptotic degeneration assumptions. [Fortin–López Garcia, v2, §§4.1–4.4 and Conclusions](https://arxiv.org/html/2606.05530v2) reports empirical weighted-Fermat lattice tests, not a theorem for every flux and geometric family. The stronger partial-stabilization and nongeometric counterexamples discussed below do not resolve the geometric \(W=0\), full-isolation target. No matching nonvacuous cross-family theorem or refutation was located; the uniformity choice remains substantive.

**Pure theoretical physics: Tier 2, lower †.** A nonvacuous cross-family bound would constrain how efficiently quantized geometric flux fixes complex structure, beyond fixed-family finiteness and special-point tests. An unspecified positive coefficient does not itself exclude a tadpole-allowed compactification. The rating does not include an effective exclusion theorem, Kähler stabilization or a landscape-wide no-go result.

**Mathematics: Tier 2, upper †.** Uniform control of isolated Hodge loci across varying geometric input by shifted cohomology-lattice norm would be substantial quantitative structure beyond finiteness at fixed input. The upper subdivision applies to the intended nonvacuous cross-family statement. Arbitrary family-dependent thresholds could remove that content and must be rerated if adopted.

**Cross-field contribution.** Translates the charge budget of geometric compactification into a quantitative statement about the dimension of Hodge loci. The physical half-charge normalization and shifted lattice must remain visible when comparing geometric results with effective-potential calculations.

**Plausible range and confidence.** Physics: Tier 2, lower–Tier 2, upper, low. Mathematics: Tier 2, lower–Tier 2, upper, low. The dagger marks the substantive formulation choices recorded above; the ranges assess the intended nontrivial version.

## Well-posedness and open-status check

**Verdict: retain B; do not add the original strong form as an unresolved universal theorem.** The surviving target is distinguished from several claims that have already failed or have restricted evidence.

Lüst–Wiesner distinguish a strong bound for partial stabilization from a weaker complete-stabilization claim. Their smooth geometric symmetry-locus examples use $W\ne0$, quantized flux data, and a small induced charge relative to the many lifted directions. The paper explicitly leaves complete stabilization in those examples undecided. Its construction obstructs extrapolating the strong bound into the interior, but does not disprove this row's $W=0$ complete-local-stabilization target. [§§4,6 and equations (4.32)–(4.41)](https://arxiv.org/html/2211.05128v1)

The non-geometric $2^6$ LG construction has tadpole-allowed solutions with all its moduli massive and violates proposed refined coefficients. It is an essential warning against a universal string-wide claim, but its absence of Kähler moduli prevents identifying it with the smooth projective CY4 class used here. Its May 2025 revision corrects a factor of two between covering-space and orientifold charges; coefficient comparisons must use that version. [Becker et al., v2, §§4.3,5 and Appendix A](https://arxiv.org/html/2407.16758v2)

Exact geometric CY4 examples can stabilize a small number of complex-structure moduli below the tadpole budget. Consequently even within geometry this row cannot be paraphrased as a prohibition on all full stabilization. [Grimm–van de Heisteeg, §7](https://arxiv.org/html/2404.12422v2)

No checked source through 2026-10-04 establishes or rules out the source's remaining nontrivial uniform $W=0$ statement after all dependencies are specified. This is therefore **open in source; formulation incomplete**, not a certification that every possible completion is open or true. The next concrete task is to select the uniformity class and test it against known geometric examples before assigning A.
