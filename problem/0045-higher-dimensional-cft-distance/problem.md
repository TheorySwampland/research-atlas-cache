# 45. Higher-dimensional CFTs: higher-spin towers at infinite distance

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-45) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-five-additions-2026-09-29.md)

Stable problem ID: 45. Reviewed 2026-09-29. **Well-posedness: Framework awaiting formalization. Precision: C. Open status: Open in source; formulation incomplete.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-45).

**Specified target.** Fix an integer $d>2$. Consider a connected conformal manifold $\mathcal M$ of unitary local $d$-dimensional CFTs, with a canonically normalized local stress tensor, finite positive stress-tensor coefficient $C_T$ at each point, and exactly marginal local operators as tangent directions. Identify physically equivalent points, including dualities, and use the resulting quotient's Zamolodchikov geodesic distance $d_Z$.

For every sequence $p_n\in\mathcal M$ with $d_Z(p_0,p_n)\to\infty$, **if** the associated theories converge to a bona fide unitary local CFT $\mathcal T_\infty$ with finite positive $C_T$, require an unbounded set $S\subseteq\{4,6,8,\ldots\}$ of spins for which $\mathcal T_\infty$ contains nonzero conserved symmetric-traceless primary currents:
$$
\forall J\in S,\quad
\exists\mathcal J_J:\qquad
\Delta(\mathcal J_J)=J+d-2,
\qquad \partial\cdot\mathcal J_J=0.
$$
This is the qualitative endpoint direction of [Perlmutter–Rastelli–Vafa–Valenzuela, v3, §2, Conjecture II](https://arxiv.org/html/2011.10040v3). The source requires finite $C_T$, not a common constant throughout the family. Fixing $C_T$ along the family would define a narrower variant; it is not the scored main proposition. No exponential rate is part of the assessed target.

**Precision C.** The obstruction is the presently unfixed common framework for the entire class, not an unknown classification. One must select CFT axioms, regularity and operator-bundle conditions for conformal families, the physical equivalence relation, and a topology of degeneration that defines the hypothesized limiting CFT. The completion criterion must control normalized local operators and their spectra sufficiently to recognize conserved currents. A fixed axiomatic class with these definitions could support an A statement even if many members have not been constructed. The present physical terminology has not yet made those choices.

**Scope: original conjecture / subproblem; research target.** The entry retains the source's qualitative direction and its assumption of a bona fide CFT limit, while leaving quantitative refinements separate. No claim is made that every escaping sequence has a limit. This differs from [#11](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/11-cft-distance-conjecture.md), which concerns ordinary primary-gap closure in two dimensions. Neither proposition is a restatement of the other.

**Existing baseline, reviewed 2026-10-08.** [Baume–Calderón-Infante, 2305.05693v2, §§3–5](https://arxiv.org/html/2305.05693v2) establishes the reverse direction, from a higher-spin point to infinite distance, and explicitly leaves the converse outstanding. Its quantitative conclusions have additional conditions. The 2026 [quiver analysis](https://arxiv.org/abs/2601.08909) and [large-N Lagrangian survey](https://arxiv.org/abs/2607.12014) study weak-coupling limits, Hagedorn spectra and rates; they do not derive a higher-spin endpoint for every admitted infinite-distance sequence.

[Fenati–Montero–Valenzuela, 2608.28333v1, §§2–3, 28 August 2026](https://arxiv.org/html/2608.28333v1) continues to discuss the general conjecture as partially established. Its new tests concern supersymmetric gauge theories and quantitative rate bounds; they do not establish the universal qualitative implication above.

**Pure theoretical physics: Tier 2, upper †.** The remaining implication would exclude bona fide local endpoints with finite $C_T$ and without higher-spin symmetry at infinite distance, beyond families already assumed to develop a weakly coupled gauge sector. It would therefore supply a broad constraint on theory-space geometry and limiting operator content. The assessment concerns the qualitative endpoint restriction; it does not credit existence of every endpoint, an exponential rate, a gravity dual, or the full swampland distance conjecture.

**Mathematics: Tier 2, upper †.** A sufficiently broad rigorous formulation would connect geodesic escape to an unbounded set of representations saturating unitarity bounds. This global geometric–spectral restriction goes beyond local perturbation theory near a preselected free point. It would not establish convergence of every escaping sequence or estimates uniform in spin.

**Cross-field contribution.** The Zamolodchikov metric comes from marginal-operator two-point functions; the conclusion concerns conserved local fields. The proposed bridge therefore connects correlation-defined geometry, spectral limits and symmetry, rather than using a gravitational analogy as proof.

**Plausible range and confidence.** Physics: Tier 2, lower–upper, low confidence. Mathematics: Tier 2, lower–upper, low confidence. The daggers mark the existing formulation choices; the ranges assess scope and priorities, not proof validity.

## Well-posedness and open-status check

**Verdict: retain C; the displayed quantifiers do not repair the undefined convergence framework.** If spectral convergence additionally approximates every limiting current by normalized primaries, define
$$
\gamma_J(p)=\inf_{\mathcal O\text{ primary of spin }J}
\bigl[\Delta_{\mathcal O}(p)-(J+d-2)\bigr].
$$
The endpoint statement then implies $\gamma_J(p_n)\to0$ for each fixed $J\in S$. That translation requires the additional convergence property. A mere $\liminf$ could use different subsequences for different spins. There is no estimate uniform in spin. Multiple stress tensors at the endpoint must be permitted when sectors decouple. A free spectator already supplying currents can make the qualitative conclusion trivial; demanding genuinely new currents would require an additional interior condition.

Exponential laws, common exponents and universal numerical lower bounds are **separate, unscored refinements**. The August 2026 paper refutes extending one sharpened bound to certain large-central-charge families with increasing numbers of gauge factors. Their towers still exhibit exponential behavior; this is not a counterexample to the qualitative fixed-family target. See [2608.28333v1, §3.3](https://arxiv.org/html/2608.28333v1).

The check through **29 September 2026** covered the versioned sources above and searches for the CFT distance converse and subsequent resolutions. No general proof or counterexample was located. The current gap remains geometric escape forcing the higher-spin endpoint; proving the reverse implication does not close it. “Open in source; formulation incomplete” distinguishes that literature finding from certification of a single fixed mathematical proposition.
