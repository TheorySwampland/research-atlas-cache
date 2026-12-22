# 110. Quintic primitive-D4 MSW modularity

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-110)

Stable problem ID: 110. Admitted 2026-10-26.

[Admission and audits](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/broad-expansion-third-admission-audit-2026-10-26.md) · [Initial screening, S09](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-broad-expansion-screening-2026-10-23.md#s09-exact-primitive-d4-msw-modularity-on-the-quintic) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md)

Research and assessment date: **2026-10-26**, Asia/Shanghai. **Well-posedness: Pass after clarification. Precision: A. Open status: Status uncertain.**

Scope: a **specified version of the original quintic conjecture**, and a **subproblem** of compact Calabi–Yau MSW modularity. The assertion compares independently defined sheaf-counting invariants with one prescribed modular expression. It concerns one primitive divisor class, unrefined indices and one large-volume chamber; it does not assert a construction of the MSW SCFT or count unsigned black-hole states.

## Independent enumerative definition

Fix the complex projective threefold and polarization

\[
 X=\{z_0^5+z_1^5+z_2^5+z_3^5+z_4^5=0\}\subset\mathbb P^4_{\mathbb C},
 \qquad H=c_1(\mathcal O_X(1)).
\]

Thus \(H^3=5\), \(c_2(X)\cdot H=50\), and \(\operatorname{Pic}(X)=\mathbb ZH\). For \(\mu\in\{0,1,2,3,4\}\), put \(q_1=\mu+5/2\). For each \(q_0\in\mathbb Z-25/12\), let \(M_H(q_1,q_0)\) be the projective moduli space of coherent sheaves \(E\) on \(X\), pure of dimension two and Gieseker-stable with respect to \(H\), with

\[
 \operatorname{ch}_0(E)=0,\qquad \operatorname{ch}_1(E)=H,
 \qquad -\int_XH\operatorname{ch}_2(E)=q_1,
 \qquad \int_X\operatorname{ch}_3(E)+\frac{25}{12}=q_0.
\]

Use its natural moduli scheme, including nonreduced structure. Include all supports in \(|H|\), including singular divisors, and every sheaf satisfying these conditions. No restriction to a smooth support, isolated sheaves or line bundles is permitted. An empty moduli space contributes zero. Define

\[
 \Omega_H(q_1,q_0)=\chi\bigl(M_H(q_1,q_0),\nu_{M_H(q_1,q_0)}\bigr),
 \qquad \widehat q_0=q_0-\frac{q_1^2}{10},
\]

where \(\nu\) is the canonical Behrend function and \(\chi(-,\nu)\) is weighted topological Euler characteristic. This fixes the sign; ordinary unweighted Euler characteristic is a different invariant. The virtual-degree interpretation uses the stable-sheaf Calabi–Yau obstruction theory of [Thomas](https://arxiv.org/abs/math/9806111), and its equality with this intrinsic weighted Euler characteristic is [Behrend's theorem](https://arxiv.org/abs/math/0507523).

Define the bilateral coefficient family

\[
 h^{\rm DT}_\mu(q)=
 \sum_{q_0\in\mathbb Z-25/12}
 \Omega_H(\mu+5/2,q_0)\,q^{-q_0+(\mu+5/2)^2/10}.
\]

At this definition stage, the notation means a family of coefficients, without assuming a lower bound on the exponents. The charge convention and primitive invariant identification are pinned to [2301.08066v2, equations (2.9), (2.53)–(2.58)](https://arxiv.org/html/2301.08066v2#S2.SS6). Modularity does not enter this definition. Neither a physical degeneracy prescription nor GV data extrapolated using modularity may replace \(\Omega_H\).

## Fixed comparison series

Let \(q=e^{2\pi i\tau}\). Use the standard normalized Eisenstein series \(E_2,E_4,E_6\), and \(\eta(q)=q^{1/24}\prod_{n\ge1}(1-q^n)\). An explicitly real version of the source's theta convention is

\[
 \vartheta_\mu(q)=5\sum_{m\in\mathbb Z}(-1)^{m+\mu}
 \left(m+\frac\mu5+\frac12\right)
 q^{\frac52(m+\mu/5+1/2)^2}.
\]

It has weight \(3/2\). Define \(D_w=q\frac{d}{dq}-\frac{w}{12}E_2\), so that \(D\vartheta=D_{3/2}\vartheta\) and \(D^2\vartheta=D_{7/2}D_{3/2}\vartheta\); the weight changes between derivatives. Put

\[
\begin{aligned}
 A&=-\frac{222887E_4^8+1093010E_4^5E_6^2+177095E_4^2E_6^4}{35831808},\\
 B&=\frac{25(458287E_4^6E_6+967810E_4^3E_6^3+66895E_6^5)}{53747712},\\
 C&=\frac{25(155587E_4^7+1054810E_4^4E_6^2+282595E_4E_6^4)}{8957952},\\
 h^{\rm mod}_\mu&=\eta^{-70}\left(A\vartheta_\mu+B D_{3/2}\vartheta_\mu
                  +C D_{7/2}D_{3/2}\vartheta_\mu\right).
\end{aligned}
\]

This is [2301.08066v2, equation (5.7)](https://arxiv.org/html/2301.08066v2#S5.SS2), with the theta and Serre-derivative definitions in equations (5.2) and (5.5). In the original odd-lattice theta sum, interpret \((-1)^{5k}\) as \(e^{\pi i5k}\); the substitution \(k=m+\mu/5+1/2\) gives the real sum above. All factors act as displayed; the derivatives do not act on \(A,B,C\) or \(\eta^{-70}\).

**Conjecture.** For every \(\mu\in\{0,1,2,3,4\}\) and every \(q_0\in\mathbb Z-25/12\),

\[
 \boxed{\Omega_H(\mu+5/2,q_0)
 =[q^{-q_0+(\mu+5/2)^2/10}]\,h^{\rm mod}_\mu.}
\]

Equivalently, the coefficient family \(h^{\rm DT}_\mu\) belongs to \(\mathbb Q((q^{1/120}))\) and equals \(h^{\rm mod}_\mu\). In particular the assertion includes the vanishing at \(\widehat q_0>55/24\); these charges have not been discarded by the definition.

Equality means every coefficient agrees, including vanishing coefficients. It is not equality of finitely many polar terms, an asymptotic estimate, or equality after fitting an unspecified multiplier. The prescribed right side already fixes the weight, multiplier, normalization and charge shifts; no additional modularity hypothesis is assumed for the left side.

## Well-posedness audit

**Precision A.** **Pass after clarification.** The following checks are deductions from the fixed moduli problem and standard obstruction theory, rather than additional conjectural assumptions.

1. **No semistable ambiguity.** The effective fundamental support cycle of a pure sheaf with first Chern class \(H\) has one integral component with generic multiplicity one: each nonzero effective divisor class is a positive integer multiple of \(H\). A nonzero proper subsheaf of dimension two therefore has the same leading Hilbert-polynomial coefficient, and its nonzero quotient has dimension at most one. Subtracting that quotient strictly lowers the reduced Hilbert polynomial. Purity excludes subsheaves of smaller dimension. Hence every sheaf in this class is stable, and strictly semistable objects do not occur. This also explains why no rational multicover correction or stack-automorphism convention remains in the primitive index.
2. **Fermat is not a naive genericity assumption.** Smooth polarized quintics form a connected family, and the same primitive-class argument excludes strictly semistable sheaves throughout it. The proper relative stable-sheaf moduli and their virtual degree give deformation-invariant DT numbers. Thus the Fermat representative has the same invariants as a smooth generic quintic with transported charge. Extra positive-dimensional families at the Fermat point must be counted with their Behrend weights; counting isolated generic lines instead would not define this problem. This deformation argument connects the explicitly fixed variety to the source's smooth-quintic target.
3. **Singular supports remain in the compactification.** The complete projective moduli space, not the open smooth-support locus, is used. Its singular geometry is part of the invariant. Removing that locus would change the conjecture and could destroy deformation invariance.
4. **No chamber or existence circularity.** Gieseker stability is defined directly from \(H\); a global physical slice of Bridgeland stability conditions is not needed to construct these moduli or their invariants. The source's identification with the primitive large-volume MSW series motivates the target. This dossier does not require modularity, an SCFT construction or an unproved physical degeneracy identity as an input.
5. **Exact convention check.** An independent rational-series expansion of the displayed right side reproduces the first four nonzero coefficients in each of the three independent components of source equation (5.8). In particular, \(h^{\rm mod}_0=q^{-55/24}(5-800q+58500q^2+\cdots)\), while the first nonzero terms of components 1 and 2 are \(8625q^{-83/120}\) and \(-1218500q^{13/120}\). This checks transcription, signs and derivative weights; it supplies no new evidence that independently defined DT coefficients agree.

A disproof is one admissible charge whose independently computed weighted invariant differs from the displayed coefficient. A disagreement in an unweighted count, a different chamber, a quotient quintic or a smooth-support-only count is not a counterexample. No analytic convergence estimate is needed to recognize a proof of formal coefficient equality; convergence would follow from the fixed modular expression once equality is established.

## Open-status audit

**Status uncertain, checked 2026-10-26.** The published conjecture has substantial open-status support, but public proof announcements could not be matched to this complete coefficient statement. The screening label Supported open is therefore replaced by a more cautious status. The mathematical proposition passes and is suitable for active registration with a specific claim-scope follow-up. This is neither a finding that the announcements are incorrect nor an assertion that the problem is resolved.

- The source's modular formula is a prediction supported by independently computed finite data. Its wall-crossing formula is a theorem in its stated domain; producing further indices after assuming modularity is not a theorem of the boxed identity. In particular, the present assertion includes all required polar vanishings as well as the nonpolar coefficients. The audit does not assume every polar coefficient has already been established independently.
- [McGovern, 2412.01149v3, Introduction and Section 3.5](https://arxiv.org/html/2412.01149v3#S1), explicitly retains mathematical openness of the primitive MSW modularity claim. The version is dated **2025-11-27**, with [journal publication in 2026](https://scipost.org/SciPostPhys.20.1.015). Its additional quotient examples assume this modularity; they do not prove the quintic identity.
- [Alexandrov's 2025 account](https://arxiv.org/html/2505.02572v2) distinguishes physical modularity arguments and finite enumerative checks from a mathematical proof, and records an earlier attempt on the quintic. The later two-D4 analysis, [2312.12629](https://arxiv.org/abs/2312.12629), supplies mock-modular predictions and checks in other models, not a proof of the one-D4 quintic statement.
- An older seminar title can misleadingly appear to settle the question: [Sheshmani's 2015 Oxford abstract](https://www.maths.ox.ac.uk/node/14279) describes a degeneration/localization strategy and a proved relative-surface intersection ingredient. Its abstract expressly treats the final threefold assembly as work still to supply. The title alone is not a scope-matching completed proof. The later sources above continue to treat quintic modularity as conjectural.

- The later evidence is stronger than an ambitious seminar title. An [ICBS-related statement by Sheshmani](https://www.linkedin.com/posts/artan-sheshmani-350463116_i-presented-in-the-international-congress-activity-7219901266762592256-oVOZ) explicitly reports announcing a proof for rank-one sheaves on hyperplane sections of complete-intersection Calabi–Yau threefolds. The institutional [String-Math 2025 program, June 25](https://bimsa.net/activity/String-Math/), likewise describes a proof of modularity for certain categorical and numerical invariants in a degenerating quintic family. Their relation to the complete Gieseker/Behrend invariants, all singular supports and all five charge residues above is not specified in the accessible abstracts.
- The related manuscript [Kryczka–Sheshmani, 2510.20325v1](https://arxiv.org/html/2510.20325v1) develops categorified degeneration and derived-intersection structures. Its displayed conclusions do not give the boxed numerical modular identity. In the author's [January 29, 2026 UCI abstract](https://www.math.uci.edu/node/38583), the difficult Tyurin-degeneration version is still described as ongoing work. This does not explicitly withdraw or delimit the earlier proof announcements.

**Outstanding status check:** locate the precise theorem and proof behind the 2024–2025 announcements, then compare the invariant, support compactification, degeneration-to-smooth-fiber identification, charge sectors and exact modular normalization. A matching full-scope claim would move this ID to the verification-pending register; a demonstrated narrower scope or an explicit author clarification could support restoring Supported open. The current sources establish neither decision. No announced modularity proof is credited in the significance baseline.

The deformation-invariance interface establishes that the fixed Fermat representative is not an arbitrary new specialization; it does not resolve the publication-status ambiguity. The audit compares theorem scope and does not independently verify the cited complete wall-crossing or obstruction-theory proofs. The source's finite-polar bound refers to a theorem with stability-inequality hypotheses; the formulation avoids an unnecessary scope dependence by explicitly retaining above-bound charges in the assertion. Their vanishing is not counted as a new independent physics advance.

## Current significance

**Pure theoretical physics: Tier 2, lower.** Plausible range: Tier 3 upper–Tier 2 upper; medium confidence. The complete result would establish an exact bridge between independently constructed compact-CY D-brane indices and a modular generating function throughout an unbounded charge sector. It would replace a physically strong prediction by controlled counting and fix every indexed degeneracy in this chamber. The current baseline already includes the physical duality argument, the explicit candidate and extensive checks. No credit is assigned for first predicting modularity, constructing the full MSW theory, proving unsigned entropy, or solving general nonprimitive charge sectors.

**Mathematics: Tier 2, upper.** Plausible range: Tier 2 lower–Tier 1 lower; medium confidence. The result would identify all primitive-divisor DT invariants of a compact quintic with explicit modular coefficients, including contributions of singular supports. That is a substantive enumerative/modular correspondence beyond finite calculations. The assessment does not anticipate a new method for every compact Calabi–Yau threefold or a general classification theorem. The upper end reflects the centrality one assigns to this concrete compact-CY bridge, not an automatic promotion from technical difficulty or string-theory motivation.

A genuine counterexample would invalidate this fixed charge-counting/modular correspondence. Its physics importance would depend on the mechanism: a repaired sign convention, a failure in the enumerative-to-physical dictionary, and a failure of the underlying physical modularity argument are different outcomes. It would not by itself refute string duality or all MSW modularity.

## Relation to the atlas

This target is distinct from the GW/BPS correspondence in #36 and the toroidal-brane intersection counting problem in #40. The enumerative objects here are stable sheaves on a compact quintic; the conclusion is a prescribed modular vector in one primitive D4 sector. It does not subsume general GW/DT correspondence, all-genus topological-string boundary conditions or mock modularity for multiple D4 charge. Its two importance columns refer only to the boxed proposition.
