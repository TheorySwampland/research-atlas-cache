# 18. The noncoprime, high-charge L² vanishing sector of Sen's conjecture

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-18) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/a-grade-review-2026-09-29.md)

Stable problem ID: 18. Reviewed 2026-09-29. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-18).

**Specified proposition.** Let \(N_k\) be the framed moduli space of smooth finite-energy charge-\(k\) solutions of the \(\mathrm{SU}(2)\) Bogomolny equation on \(\mathbb R^3\), with fixed positive asymptotic Higgs norm, and let \(\widetilde{\mathcal M}_k^0\) be the universal cover of \(N_k/(\mathbb R^3\times S^1)\), with its induced complete \(L^2\) hyperkähler metric. Use the deck action \(\alpha_\zeta\), \(\zeta\in\mu_k\), fixed in Fritzsch–Kottke–Singer §1 and §4.1. For every integer \(k\ge4\) and \(p\in\{0,\ldots,k-1\}\) with \(\gcd(k,p)>1\), prove
\[
\{\omega\in C^\infty(\Lambda^{2k-2}T^*\widetilde{\mathcal M}_k^0)\otimes\mathbb C:
\|\omega\|_{L^2}<\infty,\ d\omega=d_g^*\omega=0,\
\alpha_\zeta^*\omega=\zeta^p\omega\ \forall\zeta\in\mu_k\}=\{0\}.
\]

**Precision A.** The framed monopole space, removal of translations and total phase, universal cover, induced complete metric, complex differential forms, deck character, degree, and quantifiers are fixed by the cited construction. The smooth closed-and-coclosed \(L^2\) definition removes any apparent operator-domain choice; on this complete manifold it is the usual \(L^2\) Hodge kernel. No unproved compactification hypothesis is required to define the problem.

**Scope: subproblem.** An open sector of the existing Sen conjecture.

**Existing baseline.** The target is precisely the high-charge, middle-degree portion of S.2 in [Fritzsch–Kottke–Singer, Conjecture 1.1 and §6](https://arxiv.org/pdf/1811.00601). Their coprime argument relies on the metric compactification announced there, whose full proof is deferred to Part II. [Kottke–Rochon, 2024, Theorem A and §6, Theorem 6.5 and Lemma 6.6](https://arxiv.org/html/2103.16655v3) retain that geometric condition for charge 3 and explain why their argument does not extend directly to charge 4. The [September 2026 ICTS speaker abstracts](https://www.icts.res.in/program/mnpl2026/talks) report further progress in specified monopole geometries, without asserting the universal noncoprime \(\mathrm{SU}(2)\) result selected here.

**Baseline refresh, 2026-10-08.** The freshly checked [Kottke–Rochon Theorem 6.5 and following discussion](https://arxiv.org/html/2103.16655v3#S6) still separate charge 3 from the obstructed higher-charge argument. The [ICTS September 2026 abstracts](https://www.icts.res.in/program/mnpl2026/talks), including Rochon’s September 21 talk, concern type (1,…,1) monopoles or asymptotic quasimonopole geometry; they do not assert this all-k noncoprime SU(2) vanishing. The [current publication list](https://ckottke.github.io/research.html) and fresh proof searches supplied no matching general result. The remaining harmonic sectors, rather than the entire Sen conjecture, are evaluated below.

**Pure theoretical physics: Tier 2, lower.** Excludes extra semiclassical BPS bound states throughout the selected high-charge noncoprime character sectors. This closes a spectral consistency gap for S-duality, with actual absence of states rather than only a signed index. The known coprime and off-middle-degree contributions are not counted again; the result is not full S-duality.

**Mathematics: Tier 2, upper.** Determines the outstanding middle-degree L² harmonic sectors uniformly in a central family of noncompact hyperkähler monopole moduli spaces. The direct geometric-analytic content remains substantial beyond the available low-charge and coprime cases, without presuming a new compactification or general L²-cohomology method.

**Cross-field contribution.** Translates a physical prediction about the BPS spectrum into a question about harmonic forms on noncompact spaces.

**Limits.** Solving this sector is not full S-duality. The geometric conditions attached to the literature's coprime and charge-3 results must be retained.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 lower, medium confidence. Mathematics: Tier 2 lower–upper, medium confidence. The current assessment and reasons for retaining or changing it are recorded in the [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-18).

## Well-posedness and open-status check

**Audit date: 2026-09-29. Verdict: clarified; precision A retained; status supported-open.**

The problem survives an object-level audit. “Strongly centered” is not interchangeable with merely quotienting out translations: the relevant manifold is the universal cover after removing both translations and the total framing phase. Fritzsch–Kottke–Singer §1, Eq. (1.1), Conjecture 1.1(S.2), and §4.1 fix this cover, its metric, and its finite deck action. The new statement makes those standard definitions visible. It keeps the monopoles smooth and Euclidean, rather than accidentally importing singular or hyperbolic monopole metrics.

Square-integrability alone does not specify arbitrary cohomology quotients on a noncompact space. Here the target is explicitly smooth, square-integrable forms satisfying both \(d\omega=0\) and \(d_g^*\omega=0\). Completeness gives the usual Hodge-kernel interpretation without a family of self-adjoint boundary conditions at infinity. This is a clarification of the existing harmonic-form problem, not an additional QFB assumption. Fixing the asymptotic Higgs norm is conventional; rescaling the resulting metric does not create a different zero/nonzero answer. The character condition uses all roots \(\zeta\), and \(p=0\) is included because \(\gcd(k,0)=k\).

The principal literature trap is to treat an announced compactification theorem as an already supplied complete proof. The 2018 Part I explicitly defers the full geometric proof. Kottke–Rochon's 2024 Theorem A is conditional on that geometry, and the discussion after Theorem 6.5 identifies a concrete obstruction to extending their argument to \(k=4\). Neither result covers the quantified high-charge noncoprime sector. Conversely, the conjecture's mathematical statement does not depend on whether that particular proof strategy succeeds.

Fresh searches checked “Part II,” noncoprime/non-coprime vanishing, general proof claims, the authors' current publication lists, and the September 2026 ICTS program. [Kottke's research page](https://ckottke.github.io/research.html), including his 2026 publications, still lists Part I and no located Part II. At ICTS, the September 21–22 Bielawski abstracts discuss asymptotic quasimonopole geometry, while Rochon's September 21 talk concerns centered monopoles of type \((1,\ldots,1)\). That is a different family, not a replacement proof for arbitrary charge-\(k\) \(\mathrm{SU}(2)\) monopoles. The absence of a located general theorem supports “open”; it does not certify the completeness of all unpublished developments.

The unchanged scope is a vanishing theorem for one outstanding BPS sector. Do not count known off-middle-degree vanishing again, and do not award full S-duality significance. The current physics and mathematics assessments are given in the 2026-10-08 paragraphs above. The first new analytic benchmark is \(k=4\), including its nontrivial noncoprime character, but proving only that charge would be a narrower subproblem requiring its own assessment.
