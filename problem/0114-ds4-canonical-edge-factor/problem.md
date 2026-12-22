# 114. Fixed Gaussian tube-splitting test of the dS4 edge factor

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-114) · [Complete finite-matrix contract](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/114-ds4-fixed-gluing-contract-2026-10-26.md) · [Second formulation and status audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/de-sitter-fixed-contract-reassessment-2026-10-26.md) · [Initial admission](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/de-sitter-atlas-admission-audit-2026-10-26.md)

Stable problem ID: 114. Admitted and refined in two reviews on 2026-10-26. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

## Selected proposition

Determine whether the explicitly prescribed Euclidean Gaussian tube split in the [technical contract](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/114-ds4-fixed-gluing-contract-2026-10-26.md) reproduces the complete reference edge factor of pure dS4 gravity. This selects a testable boundary-factor construction. It does not assert a Lorentzian canonical interpretation or that every valid gravitational edge construction uses this split.

On the unit round \(S^4\subset\mathbb R^5\), cut around the bifurcation sphere \(B=\{X_1=X_2=0\}\) along \(X_1^2+X_2^2=\sin^2\epsilon\). Use the fixed minimal de Donder tensor/ghost weak forms, with full componentwise boundary data retained for sewing. The regulator consists of projected ambient polynomial spaces of degree at most \(N\), with the specified tensor trace closure and exact positive \(L^2\) Gram matrices. All changes of interior/interface coordinates occur before the Gaussian calculation; their entire Gram normalization is assigned to the interior factor.

Let \(T_2\) and \(T_1\) be the sums of the two finite Dirichlet-to-Neumann matrices for tensors and ghosts. The boundary gauge image \(E\) is fixed by the trace of \(K\xi=2\nabla_{(\mu}\xi_{\nu)}\), using the **exterior** zero-shift ghost-harmonic extension and the prescribed finite projection. Let \(Q=E^\perp\) in the positive boundary \(L^2\) metric. Integrate \(Q\) first and use

\[
S_E=(T_2)_{EE}-(T_2)_{EQ}(T_2)_{QQ}^{-1}(T_2)_{QE}.
\]

All interface ghost integrations belong to the boundary factor. Its tensor coordinates are orthonormal coordinates on \(E\); there is no additional image Jacobian in those coordinates. Piecewise ghost determinants and the \(Q\) Gaussian remain in the complementary factor.

With the common continuation and zero-shift boundary value specified in the technical record, define

\[
\mathcal E_{\epsilon,N}(\gamma)
=\frac{(30\gamma)^5}{\operatorname{Vol}_cSO(5)}
\lim_{z\to0-i0}z^{-10}
\frac{\det T_1(z)}{\det S_E(\pi,z)^{1/2}},
\qquad \gamma=G_N/\ell^2.
\]

The ten global Killing zero modes are removed by this leading coefficient, with the fixed global gauge metric and its boundary/full-sphere Gram conversion. The contour is common to all factors and starts from a positive Gaussian; no separate edge phase is inserted. The formula is not defined by dividing known sphere and thermal answers.

The proposition requires eventual regularity of this construction and the existence of the **ordered** finite parts: first the zero-shift boundary value at fixed \((\epsilon,N)\), then the constant large-\(N\) coefficient of its continued logarithm, then the constant small-\(\epsilon\) coefficient. With those definitions it asserts

\[
\exp\!\left[\operatorname{FP}_{\epsilon\downarrow0}
\operatorname{FP}_{N\to\infty}\log\mathcal E_{\epsilon,N}(\gamma)\right]
=-\frac{(8\pi^2\gamma)^5}{128\pi^6/3}\exp[-H'(0)],
\]
\[
H(s)=8\zeta(s-1)-10\zeta(s)+2-2^{-s}.
\]

This is a strict equality between two declared finite conventions. An extra divergence, failure of the specified continuation or asymptotic expansion, or a different finite coefficient is a negative answer. No fitted finite conversion or redefinition of the wall/cutoff is allowed.

**Scope:** candidate formalization / specified one-loop Gaussian boundary-splitting test. The \(\gamma^5\) scaling is already fixed by the measure convention. The new content is one dimensionless finite coefficient, its phase and the existence of the prescribed limits; the parameter family earns no separate significance credit.

## Why this version is A

**Precision A.** This grade applies to the specified Euclidean Gaussian experiment, including its finite conventions and conjunctive existence requirements.

The geometry, finite spaces, weak forms, boundary image, orthogonal complement, ghost allocation, measure, analytic path, global-zero normalization, order of limits and comparison number are fixed. Their existence and compatibility can be conclusions. No unspecified “canonical prescription” remains inside this candidate.

The full finite regulator is shared before Gaussian factorization. Thus a local interface normalization is not silently discarded when independently regularized determinants are sewn. The exterior and cap ghost extensions generally have different normal derivatives; the selected image is deliberately asymmetric and is not assumed to be a globally pure-gauge tensor.

The [original canonical bulk–corner construction](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/ds4-canonical-edge-factor-2026-10-26.md) remains a **B-grade extension**. Even an affirmative answer here would not establish a Lorentzian Hamiltonian, a positive trace, gauge/regulator independence, or the identification of the complementary factor with the radiative thermal partition function. Those are distinct bridges, with no extra row or stable ID assigned.

## Renewed open-status audit

**Status uncertain.** The reference determinant is known from [Law, 2501.17912v2](https://arxiv.org/html/2501.17912v2), and [Law–Lochab, 2603.20913v2](https://arxiv.org/html/2603.20913v2). The October [horizon EFT proposal, 2610.28719v1](https://arxiv.org/pdf/2610.28719v1), leaves the broader canonical problem open but does not select or solve this polynomial-regulated exterior-image experiment. No exact matching calculation or decisive exclusion was located in the bounded review.

Generic Gaussian and determinant-sewing identities control total factorization, not this chosen sector or its shrinking-tube finite part. [Witten, 1805.11559v3](https://arxiv.org/abs/1805.11559v3), also prevents assuming that ordinary induced-metric Dirichlet/de Donder gravity is an elliptic boundary problem. The present componentwise finite kernels retain all interface fields and are a different construction. Existing classical BV–BFV data and Euclidean York boundary proposals do not prove this exact comparison.

The next test is a low angular-sector computation with the actual exterior-image projection, followed by the zero-mode/phase and finite-part comparison. A simple finite-scheme mismatch is possible. It must be recorded as failure of this candidate rather than repaired by an adjustable constant or described as a no-go for all gravitational edge factors.

The [further source audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/de-sitter-further-research-2026-10-26.md) identifies two separately motivated B-grade targets: complete small-black-hole observer factorization and uniform near-replica normalization, including lifted collective modes. Neither is the present fixed-temperature tube equality. They are retained as unnumbered formulation routes; they do not upgrade this candidate's physical scope or significance.

## Reassessed significance

**Pure theoretical physics: Tier 3, upper.** An affirmative result would give one concrete boundary-image Gaussian realization of the known horizon factor. Its physical contribution is a controlled test of that split, with the canonical interpretation still outstanding. **Plausible range: Tier 3 lower–Tier 2 lower; medium confidence.**

**Mathematics: Tier 3, upper.** The new result would be the specified projected determinant asymptotic, including its zero-mode and phase limits. Ordinary Schur algebra and the known sphere spectrum are baseline. **Plausible range: Tier 3 lower–Tier 2 lower; medium confidence.**

Both primary ratings are lower than the original Tier 2 lower assessment because the selected proposition establishes less. The † marker is removed because its choices are fixed. The ‡ marker is removed because this experiment does not assume the October EFT construction. The broader canonical extension retains its separate historical Tier 2 lower†‡ assessment.

A negative result caused only by this projection or finite convention is more focused, provisionally Tier 3 lower in each column. A genuine obstruction to a wider independently defined class would require a separate assessment. The known negative phase already excludes an ordinary positive thermal-trace interpretation; rederiving that exclusion is not the present open target.
