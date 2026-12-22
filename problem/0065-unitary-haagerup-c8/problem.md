# 65. Unitary Haagerup-center realization at central charge 8

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-65) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research and review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-symmetry-confinement-holography-cigar-research-2026-10-09.md)

Stable problem ID: 65. Reviewed 2026-10-09. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-09.

**Specified proposition.** Fix the unitary Haagerup fusion category $\mathcal H_3$ with the associator in [Albert–Honda–Kaidi–Zheng, 2512.08225v2, Appendix A](https://arxiv.org/html/2512.08225v2#A1), including the displayed unitary-gauge $F$-symbols and the transparency conventions used there and in the cited [Huang–Lin construction](https://arxiv.org/abs/2007.00670). This is the category with simple objects
$$
\mathbf1,\alpha,\alpha^2,\rho,\alpha\rho,\alpha^2\rho,
$$
with
$$
\alpha^3=\mathbf1,\qquad \alpha\rho=\rho\alpha^2,\qquad
\rho^2=\mathbf1\oplus\rho\oplus\alpha\rho\oplus\alpha^2\rho,
\qquad d_\rho=\frac{3+\sqrt{13}}2.
$$
These fusion rules are descriptive; the referenced associator, positive spherical structure and dagger are part of the fixed input. A nonunitary Galois conjugate is not an admissible replacement.

Prove that there exists a **completely unitary, strongly rational vertex operator algebra $V$ over $\mathbb C$**, of central charge exactly $c=8$, with a unitary ribbon tensor equivalence
$$
F:\operatorname{Rep}^{u}(V)\overset\sim\longrightarrow Z(\mathcal H_3).
$$
Here $Z(\mathcal H_3)$ is the Drinfeld center with its canonical unitary ribbon structure. Strong rationality means that $V$ is simple, self-contragredient, rational and $C_2$-cofinite, with
$$
V=\bigoplus_{n\ge0}V_n,\qquad V_0=\mathbb C\mathbf1,\qquad\dim V_n<\infty.
$$
Rationality means complete reducibility of admissible modules. The $C_2$ condition is $\dim(V/C_2(V))<\infty$, where $C_2(V)=\operatorname{span}\{u_{-2}v:u,v\in V\}$. The central charge refers to the specified conformal vector of $V$; stacking with an additional holomorphic theory is not allowed to change it.

Complete unitarity has the meaning of [Gui, 1908.03484v3, Definitions 1.7–1.8](https://arxiv.org/html/1908.03484v3#S1): $V$ has a normalized positive invariant Hermitian form and compatible PCT involution; every irreducible ordinary module is unitarizable; and the invariant sesquilinear forms on fusion multiplicity spaces defined there are positive definite. Thus $\operatorname{Rep}^{u}(V)$ uses the unitary tensor structure induced by those forms. The functor $F$ must preserve the dagger, tensor product, associator, braiding and ribbon twist. The VOA twist is $e^{2\pi iL_0}$, without the character-transformation scalar $e^{-2\pi ic/24}$.

**Precision A.** The input category, chiral algebra class, central charge, positive structures and equivalence are fixed. An abstract modular-category equivalence whose unitary structure is unrelated to the positive VOA/module forms does not meet the conclusion. Nor does matching a fusion ring, characters or the two matrices $S,T$.

**Scope: candidate formalization / strengthened realization benchmark.** The physical target is the proposed positive-norm Haagerup theory at $c=8$. The complete-unitarity condition explicitly fixes what positivity of its chiral sectors and fusion is required to mean; it is not quoted as a verbatim conjecture from the physics papers. This is a fixed-central-charge, unitary strengthening of the Haagerup-center instance of [#43](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/43-modular-tensor-category-voa-realization.md). The universal proposition there permits nonunitary witnesses and leaves $c$ unrestricted, so proving it would not establish this row. Conversely this row does not prove universal realization.

**Existing baseline, reviewed 2026-10-09.** [Evans–Gannon, 1006.1326v1, §2.4](https://arxiv.org/pdf/1006.1326v1) derives candidate character vectors at $c=8$ and their relation to familiar affine theories; it does not construct the required operator products. [Albert–Honda–Kaidi–Zheng, 2512.08225v2, §II, footnote 4](https://arxiv.org/html/2512.08225v2#S2) explicitly assumes that the proposed $c=8$ theory exists when relating it to Haagerup defects of $(E_8)_1$. Its gauging and tube-algebra calculations therefore do not discharge the existence assumption.

[Gannon–Rayhaun, 2606.05279v1, §4.3 and Claim 4.3](https://arxiv.org/html/2606.05279v1#S4.SS3) still treats the realizing chiral algebra as hypothetical. Their conditional analysis relates a center-realizing algebra to a holomorphic algebra with Haagerup symmetry, and at $c=8$ narrows the construction to a rank-two hypergroup acting on $SU(3)_1\otimes(E_6)_1$. The existence of that action and its required fixed-point algebra is not supplied by the reduction. The later [Gannon–Schopieray–Yadav, 2609.25185v1, abstract and §1](https://arxiv.org/html/2609.25185v1) concerns fusion categories and their centers, rather than a positive-energy VOA realizing this target.

**Pure theoretical physics: Tier 2, lower.** Supplies actual positive-norm chiral operator products for a prominent exotic non-invertible-symmetry benchmark at a prescribed central charge. It converts conditional character and defect predictions into an existing theory with the required sector data. The gain is substantial for concrete realization of categorical symmetry, but it concerns one theory. General anomaly classification, higher-dimensional dynamics and universal realization are not consequences of the proposition.

**Mathematics: Tier 2, lower.** Establishes one fixed-central-charge, positive realization connecting the Haagerup center to vertex algebras. The category and its modular data already exist, and the character constraints and conditional reductions are prior knowledge. The remaining existence theorem is a substantive benchmark, rather than the universal essential-surjectivity problem of #43. No uniqueness, classification of all witnesses or unknown new proof method is credited.

**Cross-field contribution.** Realizes specified fusion, braiding and spin data by positive chiral operator products, with the exact central charge fixing information that the abstract center determines only modulo the usual gravitational anomaly periodicity.

**Limits.** The proposition does not classify all Haagerup-symmetric CFTs, settle the separate $c=2$ or $c=6$ possibilities, or construct non-invertible symmetry actions in four dimensions. A complete nonchiral CFT, a concrete lattice realization and a particular conformal-net construction are not independent requirements of this row. The conditional $E_8$ interpretation is an entry point, not an extra assumption that establishes the witness.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 upper, medium. Mathematics: Tier 2 lower–upper, medium. These ratings evaluate an affirmative realization. A no-go theorem at exactly $c=8$ would disprove this formulation but would not exclude Haagerup realization at higher central charge; its significance would depend on the obstruction obtained.

## Well-posedness and open-status check

**Verdict: precision A; supported open through 2026-10-09.**

- **Input fixed:** use the full $\mathcal H_3$ category, not its six-object fusion ring. Different associators can share that ring. The Morita-equivalent unitary Haagerup categories have equivalent centers, so changing their presentation does not evade the prescribed center; nonunitary Galois conjugation does.
- **Positivity fixed:** complete unitarity specifies both state-space and fusion positivity. This prevents calling a nonunitary witness a physical solution merely because its representation category is abstractly unitarizable. All these conditions are requirements on the sought object, not unproved prerequisites silently assumed to exist.
- **Central charge fixed:** equality $c=8$ is an ordinary real equality, not $c=0\pmod8$. Tensoring an unknown witness with a holomorphic VOA cannot arbitrarily reduce its central charge to eight.
- **Completion criterion:** an actual VOA satisfying the stated axioms and a full unitary ribbon equivalence completes the affirmative target. Character identities, numerical bootstrap compatibility and topological gauging performed on a hypothetical theory do not.
- **Known neighboring results excluded:** [Bottini–Schäfer-Nameki, 2410.19040](https://arxiv.org/abs/2410.19040) constructs a gapless Haagerup-symmetric phase with several vacua; it is not the requested simple strongly rational $c=8$ chiral algebra. [Gang–Kim–Lee, 2310.14877](https://arxiv.org/abs/2310.14877) treats nonunitary Haagerup RCFT candidates, so it does not provide the required positivity either.

The [October 2026 release paper associated with item 280](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Strongly-rational-unitary-vertex-operator-algebras-and-conformal-nets-September-25-2026/paper.pdf) claims locality and representation positivity starting from a strongly rational unitary VOA. It does not construct a Haagerup-center witness. This row does not depend on those claims being correct: complete unitarity is imposed explicitly, and its assessed contribution is existence.

The literature search checked the two 2026 Haagerup/CFT papers above, the September 2026 fusion-category paper, and searches combining Haagerup, central charge 8, VOA construction, proof and counterexample. No construction or no-go theorem meeting this formulation was located. The supported-open judgment is grounded in the explicit unresolved existence statements and the checked later results; it is not a guarantee concerning unpublished work.
