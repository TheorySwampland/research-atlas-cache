# 112. Von Neumann reflected entropy in Haar random tensor networks

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-112)

Stable problem ID: 112. Admitted 2026-10-26.

[Admission and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/broad-expansion-third-admission-audit-2026-10-26.md) · [Original screening, S06](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-broad-expansion-screening-2026-10-23.md#s06-von-neumann-reflected-entropy-in-haar-random-tensor-networks) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md)

Research and assessment date: **2026-10-26**, Asia/Shanghai.

**Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

Scope: a **candidate formalization and restricted version** of the random-tensor-network prediction \(S_R=2EW\). It fixes a finite graph, a complex Haar ensemble, an integer bond-dimension prescription and a unique outer entanglement wedge. It does not impose uniqueness of the inner cross-section or claim a continuum AdS/CFT theorem.

## Fixed ensemble and proposition

Fix a finite connected undirected simple graph \(G=(V,E)\), positive real weights \(w_e\), and a boundary subset \(\partial V=A\sqcup B\sqcup C\), with all three parts nonempty. All this data remains fixed. For each real \(\chi\ge2\), set

\[
d_e(\chi)=\lfloor\chi^{w_e}\rfloor.
\]

Give each endpoint \(v\) of each edge \(e\) a copy \(H_{v,e}=\mathbb C^{d_e}\), and write \(H_v=\bigotimes_{e\ni v}H_{v,e}\). On every edge place the normalized maximally entangled vector in its two endpoint factors. Independently at every internal vertex choose a complex Haar unit vector \(T_v\in H_v\). Contract its bra against all incident edge factors; leave boundary factors uncontracted. Normalize the resulting vector to obtain

\[
|\psi_\chi\rangle\in H_A\otimes H_B\otimes H_C,
\qquad H_X=\bigotimes_{v\in X}H_v.
\]

This is the ensemble of [Akers–Faulkner–Lin–Rath, Definition 2.1](https://arxiv.org/html/2409.17218v1#S2), with a fixed rounding rule for arbitrary real weights. The same definition appears in the [published version](https://doi.org/10.1007/JHEP12(2024)209). The contraction is nonzero almost surely: a boundary coefficient is a nonzero polynomial in the tensor entries, as witnessed by choosing every internal tensor to be the all-zero basis tensor; its zero set has Haar measure zero. Assign any fixed boundary unit vector on that null event.

For \(U\subseteq V\), define its cut weight

\[
c(U)=\sum_{\{u,v\}\in E:\,u\in U,\,v\notin U}w_{\{u,v\}}.
\]

Assume that exactly one vertex subset \(R\) minimizes \(c(U)\) subject to \(U\cap\partial V=A\cup B\). Uniqueness refers to the vertex region, not a diagrammatic drawing of a surface. Define the inner cross-section value by

\[
EW_G(A:B)=
\min_{\substack{X\subseteq R\\X\cap\partial V=A}}
\sum_{\substack{\{u,v\}\in E\\u\in X,\ v\in R\setminus X}}w_{\{u,v\}}.
\]

Only edges of the induced graph \(G[R]\) enter this minimum. Several minimizers are allowed; a disconnected wedge can give \(EW_G=0\).

Let \(\rho_{AB,\chi}=\operatorname{Tr}_{C}|\psi_\chi\rangle\langle\psi_\chi|\). Vectorize its positive square root into \(H_{AB}\otimes\overline{H_{AB}}\), and set

\[
|\Omega_\chi\rangle=|\sqrt{\rho_{AB,\chi}}\rangle\!\rangle,
\quad \sigma_{AA^*,\chi}=\operatorname{Tr}_{BB^*}|\Omega_\chi\rangle\langle\Omega_\chi|,
\quad S_R(\chi)=-\operatorname{Tr}\sigma_{AA^*,\chi}\log\sigma_{AA^*,\chi}.
\]

Conjugate Hilbert spaces make vectorization independent of the displayed basis. Its norm is one, including when \(\rho_{AB,\chi}\) has a kernel. Use natural logarithms and \(0\log0=0\).

**Conjecture.** For every fixed datum above and every \(\epsilon>0\),

\[
\boxed{\lim_{\chi\to\infty}
\mathbb P_\chi\!\left(\left|\frac{S_R(\chi)}{\log\chi}
-2EW_G(A:B)\right|>\epsilon\right)=0.}
\]

Here \(\mathbb P_\chi\) is precisely the product Haar law. No coupling of samples at different dimensions is required. There is no growing-graph limit, uniform rate over graphs, almost-sure assertion or subleading constant in the conclusion.

## Well-posedness audit

**Precision A.** **Pass after clarification.** The graph class, ensemble, cut conventions, normalization, canonical purification and order of limits are explicit. A counterexample consists of one admissible fixed graph and weights for which the stated probability fails to vanish for some positive \(\epsilon\). Finite-bond deviations alone do not qualify.

The following checks concern the definition and simple implications, not a proof of the entropy conjecture.

- **No normalization singularity:** the null event was fixed explicitly above. Edge-vector normalization cancels in the normalized boundary state.
- **Rounding and outer cut:** finiteness and uniqueness give a positive gap between the minimum and every competing outer cut. Since \(\log d_e/\log\chi\to w_e\), the same outer region is selected at sufficiently large \(\chi\).
- **Inner ties are not an ambiguity:** only the minimum value enters the proposition. They are included deliberately rather than discarded as an unspecified phase transition.
- **Expectation versus probability:** \(0\le S_R\le2\min(\log\dim H_A,\log\dim H_B)=O(\log\chi)\) for this fixed graph. Thus the conjectured probability limit would also give convergence of the normalized expectation by boundedness. Convergence of an expectation alone would not imply the probability assertion.

The geometric continuation itself has no remaining choice. For a triway partition \((R_A,R_B,R_C)\), put \(U=R_A\cup R_B\). Its tension-weighted cost is

\[
n c(U)+2(n-1)w(R_A:R_B).
\]

The positive outer-cut gap forces \(U=R\) for all real \(n>1\) sufficiently close to one. Minimizing the second term then gives \(n c(R)+2(n-1)EW_G\), even if the inner minimizer is nonunique. This finite optimization argument establishes the geometric \(n\to1\) expression; it does **not** identify that expression with the entropy of the random state.

## Open-status audit

**Supported open, checked 2026-10-26.** The [primary paper, 2409.17218v2](https://arxiv.org/abs/2409.17218), proves the integer-Rényi result under specified uniqueness hypotheses. Its published discussion immediately before Eq. (1.8) explicitly leaves the noninteger continuation unproved. Section 5 establishes a different continuation, in the power \(m\) used to form the canonical purification. It does not establish the entropy-index limit \(n\to1\). The arXiv record lists v2, revised November 12, 2024; the published article is JHEP12(2024)209. This audit read the published Eq. (1.8) alongside the accessible v1 definitions; it does not confuse v1's Eq. (1.7) numbering with the final paper.

The nearest results leave a substantive remainder:

| Existing result | Why it does not settle this proposition |
| --- | --- |
| [2112.09122](https://arxiv.org/abs/2112.09122) and [2210.15006](https://arxiv.org/abs/2210.15006): spectral analyses of one- and two-tensor models | They supply important controlled cases and motivate the general prescription; they do not prove this all-finite-graph limit. Their nonflat reflected spectra also warn against replacing the correlated double by an ordinary independent network. |
| [2306.06163, Sections IV–VI](https://arxiv.org/html/2306.06163#S4): entanglement of purification in a network subclass | It uses integer reflected Rényi bounds and a condition under which two optimization problems coincide. Neither the observable nor the admitted graph class matches the present theorem. |
| [2509.10170v2](https://arxiv.org/html/2509.10170v2), published February 2026: fixed-point BCFT tensor networks | The tensors come from CFT sewing data and a particular coarse-graining prescription, rather than independent finite-dimensional Haar vectors. Its continuum/large-central-charge result is not a theorem for this ensemble. |
| [2606.04470v2, Sections 2.3, 3 and 5](https://arxiv.org/html/2606.04470v2): multi-entropy in RTNs | It studies different replica contractions, proves an integer-index result and supplies higher-index counterexamples for that other observable. It neither proves nor refutes the present canonical-purification von Neumann limit. |

**Why simple entropy bounds do not close the audit.** Integer-index asymptotic exponents alone do not determine the entropy coefficient. As an elementary diagnostic, a density matrix with one eigenvalue \(p_\chi=\chi^{-a}\) and \(\lfloor\chi^b\rfloor\) equal remaining eigenvalues has, for any \(b>2a>0\),

\[
\frac{S_n}{\log\chi}\longrightarrow\frac{an}{n-1}\quad(n=2,3,\ldots),
\qquad\frac{S_1}{\log\chi}\longrightarrow b.
\]

The integer-index limits are independent of \(b\). This is not a counterexample in the Haar-network class; it identifies information missing from an argument using only leading integer moments. Rényi monotonicity provides a lower bound, not an equality. A geometric purification bounds the optimized \(E_P\), but does not make it the canonical purification. In particular, the general inequality \(E_P\ge S_R/2\) is false ([2309.02506v2](https://arxiv.org/abs/2309.02506)).

**Why approximate isometry plus ordinary RT is not yet a proof.** A support-projector approximation can help control canonical purification through square-root continuity. Even granting a sufficiently strong approximation to a doubled cut-network state, that state uses \(T_v\) and its complex conjugate at paired vertices. Those two tensors are perfectly correlated. The ordinary independent-Haar RT theorem on a doubled graph therefore cannot be applied directly. Polar-isometrizing the full wedge map likewise does not preserve the local independent-Haar distribution. One still needs a spectral or entropy estimate for the correlated double. The present audit does not rule out this proof route; it locates the additional theorem it requires. Ordinary entropy continuity transfers an established trace-distance approximation because the logarithm of the subsystem dimension is \(O(\log\chi)\), but cannot supply the missing target entropy by itself.

Searches covered the source identifier and title, general-graph reflected entropy, noninteger/von Neumann continuation, Haar-network proofs and the nearest 2026 multi-entropy and BCFT results. No matching proof or counterexample was located. The admitted statement is a precise source-supported prediction, not a claim that the literature contains exactly this rounding and probability formulation verbatim. Supported open is a literature judgment, not proof of absence of unpublished work.

## Current significance

**Pure theoretical physics: Tier 2, lower.** Range: Tier 3 upper–Tier 2 upper; medium confidence. A complete affirmative result would establish a mixed-state geometric entropy law throughout a specified broad family of holography models, beyond the controlled small-network spectra and integer-index theorems already credited. It would remove a substantive replica-limit uncertainty in using this model to interpret tripartite entanglement. It would not first discover the proposed law, establish continuum AdS/CFT, or prove an entanglement-of-purification formula for every network.

**Mathematics: Tier 2, lower.** Range: Tier 3 upper–Tier 2 upper; medium confidence. The target is a probabilistic entropy limit for nonlinear functions of correlated random tensors, with a finite graph optimization as its deterministic answer. The main remaining content is control of the canonical-purification spectrum at entropy scale. General new random-matrix methods, rates, universality beyond Haar tensors and classification of phase transitions are not included in the credited conclusion.

A valid counterexample would limit this precise Haar-network duality. Its significance would depend on the graph and spectral mechanism; it would not by itself refute the gravitational reflected-entropy prescription.

## Relation to the atlas

This is distinct from [#46](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/46-covariant-holographic-entropy-cone.md), which concerns inequalities among covariant holographic entropies, and [#105](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/105-python-lunch-clean-decoding.md), which concerns decoding resources. It is also distinct from the unadmitted screening candidate S14, an inequality for all finite-dimensional states. The current entry is one main target, with no separately counted replica or small-network subproblem.
