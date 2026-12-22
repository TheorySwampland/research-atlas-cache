# 67. Noninteger sandwiched Rényi QNEC for half-sided modular inclusions

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-67) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research and review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-symmetry-confinement-holography-cigar-research-2026-10-09.md)

Stable problem ID: 67. Reviewed 2026-10-09. **Well-posedness: Pass. Precision: A. Open status: Supported open.**

**Specified proposition.** Let $N\subset M\subset B(\mathcal H)$ be von Neumann algebras, and let $\Omega\in\mathcal H$ be a unit vector that is cyclic and separating for both. Set $\omega(a)=\langle\Omega,a\Omega\rangle$ and assume the half-sided modular inclusion condition

$$
\Delta_{\Omega;M}^{-is}N\Delta_{\Omega;M}^{is}\subseteq N
\qquad(s\geq0).
$$

Use the canonical translation group of this inclusion, with the sign and normalization

$$
P=\frac{1}{2\pi}\overline{\log\Delta_{\Omega;N}-\log\Delta_{\Omega;M}},
\qquad U_b=e^{-ibP},\qquad
M_b=U_{-b}MU_b,\qquad b\geq0.
$$

Here $P$ is the positive self-adjoint generator furnished by the half-sided modular inclusion theorem; $M_0=M$, $M_1=N$, and $M_c\subseteq M_b$ for $c\geq b$. The bar denotes operator closure. These are the conventions of [Kibe–Roy, arXiv:2605.15272v2, Definition 3.1 and Theorem 3.2, p. 12](https://arxiv.org/pdf/2605.15272v2).

For every real $\alpha\in(1,\infty)\setminus\mathbb N$ and every normal state $\psi$ on $M$ with finite sandwiched Rényi divergence $D_\alpha(\psi\|\omega;M)$, define

$$
F_\alpha(b)=D_\alpha(\psi|_{M_b}\|\omega|_{M_b};M_b).
$$

Prove, for all $b_0,b_1\geq0$ and $t\in[0,1]$, that

$$
F_\alpha((1-t)b_0+tb_1)
\leq(1-t)F_\alpha(b_0)+tF_\alpha(b_1).
$$

**Divergence convention.** Use the symmetric Haagerup–Kosaki definition, not a formal density-matrix trace on a type III algebra. For any algebra $A$ here, write $h_\varphi\in L^1(A)_+$ for the Haagerup density of a normal state $\varphi$, and put $\eta_\alpha=(\alpha-1)/(2\alpha)$. If

$$
h_\psi=h_\omega^{\eta_\alpha}x h_\omega^{\eta_\alpha}
\quad\text{for }x\in L^\alpha(A)_+,
$$

set

$$
D_\alpha(\psi\|\omega;A)
=\frac{1}{\alpha-1}\log\operatorname{tr}_{H}(x^\alpha);
$$

otherwise set it to $+\infty$. Faithfulness of $\omega$ makes $x$ unique. The functional $\operatorname{tr}_{H}$ is the canonical Haagerup $L^1$ functional, and all products are understood in the standard measurable-operator construction. This agrees with the ordinary sandwiched formula in finite dimensions. See the source's §2.2. All logarithms are natural.

**Precision A.** The algebra class, modular-flow sign, state domain, Rényi range and convexity inequality are fixed. No energy cutoff, differentiability, replica continuation, or choice of ultraviolet subtraction remains to be supplied.

**Scope: original conjecture; remaining subproblem.** This is the noninteger portion of Kibe–Roy's v2 Conjecture 3.5, p. 13. Normalizing the nonzero positive functional in that conjecture changes the divergence only by a constant independent of $b$, so it leaves the convexity question unchanged. The physical interpretation concerns information inequalities for null-cut QFT algebras with the stipulated modular structure. A microscopic AdS/CFT map, a finite-$N$ reconstruction error bound, and a full quantum focusing theorem are outside the conclusion.

**Existing baseline, checked 2026-10-09.** [Kibe–Roy v2, Theorem 5.7 and Corollary 5.8, pp. 35–37](https://arxiv.org/pdf/2605.15272v2), proves the integer cases $\alpha=n\geq2$; §6 still asks for general real $\alpha>1$. The noninteger gap is explicitly retained in [Kibe–Roy, arXiv:2609.04016v1, opening of §4](https://arxiv.org/html/2609.04016v1#S4). Earlier free-field results cover real $\alpha>1$ in their stated null-quantization settings: [Moosa–Rath–Su, arXiv:2007.15025](https://arxiv.org/abs/2007.15025) and [Roy, arXiv:2212.02331](https://arxiv.org/abs/2212.02331).

**Pure theoretical physics: Tier 3, upper.** The remaining result would control the continuous family of null-deformation distinguishability measures, especially the interval $1<\alpha<2$, for interacting theories whenever their regional algebras satisfy the hypothesis. At a fixed noninteger index it also covers finite-divergence states without requiring a finite divergence at a larger integer index. This adds a definite extension, but the general integer inequalities are already available and no further physical application is part of the proposition. The assessment does not count the original discovery or proof of ordinary QNEC again, or assume new gravitational dynamics or applications to reconstruction.

**Mathematics: Tier 2, lower.** Establishes a noncommutative convexity inequality across real $L^p$ indices and their corresponding state domains for the specified modular inclusions. The remaining content is an extension beyond cyclic integer-product identities, including type III algebras; a classification of algebras or a general interpolation principle is not asserted.

**Cross-field contribution.** Relates modular inclusion theory and noncommutative $L^p$ geometry to quantum information under null deformations. It belongs to QFT quantum information and entropy bounds. It complements the classical geometric entropy-vector target [#46](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/46-covariant-holographic-entropy-cone.md), and does not evaluate the SYK eigenstate property in [#63](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/63-syk-strong-subsystem-eth.md).

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 lower, medium confidence. Mathematics: Tier 3 upper–Tier 2 upper, medium confidence. The physics primary reflects the substantial integer-index baseline and absence of a specified new application; the upper alternative gives greater weight to the additional continuous-index and state-domain control.

## Well-posedness and open-status check

**Verdict: PASS; supported open.** The common cyclic separating vector supplies a faithful normal state, hence the required $\sigma$-finiteness. The excited state $\psi$ need not be faithful. Its finite initial divergence is the complete integrability hypothesis; there is no hidden requirement that it belong to every $L^p$ space, have finite averaged null energy, or lie in the translation generator's domain. Data processing keeps $F_\alpha(b)$ finite for $b\geq0$.

The state is fixed before restriction to each $M_b$. Equivalently, on the fixed algebra $M$ one uses $\psi_b=\psi\circ\operatorname{Ad}(U_{-b})$ and the invariant reference $\omega$. Allowing an independently chosen state at each $b$ would change the question. Jensen convexity avoids an unnecessary smoothness assumption; it implies a nonnegative second derivative in the distributional sense on $(0,\infty)$.

The integer theorem does not establish the displayed same-index inequality at a noninteger $\alpha$. Ordinary interpolation bounds compare different $L^p$ indices; a convex upper bound alone does not establish convexity of the quantity below it. Nor are the integers dense in $(1,\infty)$, so continuity in $\alpha$ is insufficient. The later escort representation is not a proof by averaging ordinary QNEC: its cut-dependent state produces an additional transport term, as explained in [2609.04016v1, §4](https://arxiv.org/html/2609.04016v1#S4).

The parameter restriction matters: known counterexamples below $\alpha=1$ are excluded. Separately, [Kibe–Roy, arXiv:2607.07799v1, Theorem 1 and §V](https://arxiv.org/html/2607.07799v1#S5), obstructs a universal off-diagonal Rényi focusing inequality and expressly leaves the diagonal question open. It supplies neither a proof nor a counterexample to the one-parameter convexity proposition above.

The source and follow-up checks through **2026-10-09** support this precise remaining gap. They are a bounded literature and scope audit, not an independent verification of every cited proof or a claim to exclude unindexed work.
