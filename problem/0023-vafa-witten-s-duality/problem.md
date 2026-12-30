# 23. Vafa–Witten S-duality on specified surfaces at all prime ranks

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-23) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-23).

Stable problem ID: 23. Reviewed 2026-09-29. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

**Specified proposition.** Let \((X,H)\) be a smooth polarized complex projective surface with \(H_1(X,\mathbb Z)=0\) and \(p_g(X)>0\), let \(r\) be prime, and let \(c_1\in H^2(X,\mathbb Z)\) be algebraic. Retain \(H\) in the definitions, although it is suppressed in the notation. Use the cohomological Tanaka–Thomas SU(r) partition function, including the generalized semistable invariants where needed, and the twisted PSU(r) partition function with exactly the normalizations of [van Bree–Gholampour–Jiang–Kool, §5.2 and Conjecture 5.7](https://arxiv.org/html/2308.02288v2#S5.SS2):
\[
\mathsf{VW}^{PSU(r)}_{X,c_1}(q)
=\sum_{w\in H^2(X,\mu_r)}
e^{2\pi i\langle(c_1\bmod r)\cup w,[X]\rangle/r}\,
\mathsf{VW}_{X,w}(q).
\]
For trivial Brauer class, \(\mathsf{VW}_{X,w}\) uses the untwisted Higgs-pair theory; otherwise it is the normalized twisted-sheaf series specified there. Prove that both series, with \(q^a=e^{2\pi ia\tau}\), converge near the cusp and extend to meromorphic functions on \(\mathbb H=\{\operatorname{Im}\tau>0\}\), satisfying
\[
\mathsf{VW}^{SU(r)}_{X,c_1}(-1/\tau)
=(-1)^{(r-1)\chi(\mathcal O_X)}
\left(\frac{r\tau}{i}\right)^{-e(X)/2}
\mathsf{VW}^{PSU(r)}_{X,c_1}(\tau).
\]
Use the holomorphic logarithm of \(r\tau/i\) on the right half-plane that is real on the positive real axis to define the power.

**Precision A.** The surface class, prime rank, polarization, flux sum, semistable prescription, normalization, analytic domain, and branch of the weight factor are fixed. The analytic continuation is part of the conclusion; a formal substitution in a q-series is not its definition. No extra coprimality or generic-polarization hypothesis is imported from neighboring theorems.

**Scope: original conjecture / subproblem.** The protected-invariant version of Conjecture 5.7.

**Existing baseline.** Reviewed 2026-10-08. S-duality is proved for all ranks on K3 surfaces. The February 2026 vertical formulas determine rank two and give higher-rank relations, but explicitly leave universal functions undetermined; they do not establish the full partition-function identity on every specified surface. The August 2026 refined modular-anomaly and wall-value results concern Hirzebruch surfaces, whose \(p_g=0\) lies outside this target. The remaining assertion includes all relevant flux sectors, the analytic continuation, and the exact strong–weak transformation. [Jiang–Tseng, K3 theorem](https://arxiv.org/abs/2003.09562), [Arbesfeld–Kool–Laarakker, Theorem 1.6, Corollary 1.7 and subsequent discussion](https://arxiv.org/html/2602.07898v1), [Alexandrov–Chattopadhyaya, §§2–5](https://arxiv.org/html/2608.25007v1)

The semistable invariants needed here remain defined: Liu's correction does not withdraw the \(p_g>0\) case. The original conjecture distinguishes conditional checks based on conjectural universal functions from a proof of the general identity. [Liu, v3, §1.4](https://arxiv.org/html/2309.03673v3), [van Bree–Gholampour–Jiang–Kool, §5.2, Conjecture 5.7](https://arxiv.org/html/2308.02288v2#S5.SS2)

**Pure theoretical physics: Tier 2, upper.** Establishes an exact strong–weak transformation of protected nonperturbative partition functions over the allowed backgrounds and prime ranks. K3 and vertical-sector results already provide significant tests; the remaining general background and flux-sector relation still supplies substantial controlled duality content. This assessment does not include full Montonen–Olive duality or a new mechanism for unprotected dynamics.

**Mathematics: Tier 2, upper.** Gives a general modular relation between independently defined untwisted Higgs and twisted-sheaf series, including semistable sectors and analytic content. The remaining correspondence covers surfaces beyond K3 and cannot be reduced to the established vertical formulas. Its importance is assessed within enumerative geometry, without importing the entire S-duality or geometric-Langlands programs.

**Cross-field contribution.** A rigorous modularity relation connecting protected field-theory duality with enumerative invariants in algebraic geometry.

**Limits.** Does not establish full Montonen–Olive duality. Theorems for rank-two vertical contributions or K3 do not cover this entire scope.

**Plausible range and confidence.** Physics: Tier 2 lower–Tier 2 upper, medium. Mathematics: Tier 2 upper–Tier 1 lower, medium.

## Well-posedness and open-status check

**Original verdict: PASS by its explicit source reference; clarified for independent reading. Precision after audit: A. Open-status assessment: supported-open, checked 2026-09-29.**

The displayed transformation and surface hypotheses agree with Conjecture 5.7 of [van Bree–Gholampour–Jiang–Kool, v2, 2025-04-08](https://arxiv.org/html/2308.02288v2#S5.SS2). The neighboring deformation-comparison theorem assumes a coprimality condition; Conjecture 5.7 does not. Adding that condition here would change the problem, and would not remove semistable objects from every flux sector in the PSU sum. The polarization remains fixed even when the notation omits it.

The standalone statement now specifies which semistable invariants enter. Prime rank prevents lower-rank twisted subsheaves in the nontrivial-Brauer sectors, but the trivial-Brauer sectors still require the generalized theory. The mathematical PSU definition is the finite Fourier sum of normalized twisted sectors, not an undefined gauge-theory path integral. [Jiang–Kool's construction](https://arxiv.org/abs/2006.10368) supplies this distinction. For semistability, [Liu, v3, §1.4, 2025-12-29](https://arxiv.org/html/2309.03673v3) proves the required auxiliary-pair independence in the \(p_g>0\) case. Its correction weakens a different case involving nonzero \(H^1(\mathcal O_X)\); it does not leave the present invariant undefined.

The meromorphic-function clause has substantive content. Evaluating a purely formal q-series at \(-1/\tau\) is insufficient. The replacement states the domain, convergence near the cusp, analytic continuation, fractional q-powers, and holomorphic branch of the half-integral weight factor. These additions explain the cited analytic assertion rather than weaken it to formal modular symbolism.

Fresh searches used “Vafa-Witten S-duality 2026 proof prime” and “Vafa-Witten S-duality 2025 general surfaces,” followed by inspection of the original conjecture, the semistable-definition revision, and [2602.07898v1, §1.4](https://arxiv.org/html/2602.07898v1). The latter proves the rank-two vertical contribution and says its higher-rank relations do not determine all universal functions. K3 theorems, blowup formulas, and an affine-vertex-algebra result concern narrower targets; no general proof, claimed general resolution, or counterexample to this exact proposition was located. Search coverage cannot certify the absence of an unindexed development.

The unresolved target remains the full protected partition-function identity, including all relevant contributions and the analytic statement. The current significance assessment is recorded in the [2026-10-08 full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-23). This formulation audit supplies no basis for promoting the conclusion to full Montonen–Olive duality.
