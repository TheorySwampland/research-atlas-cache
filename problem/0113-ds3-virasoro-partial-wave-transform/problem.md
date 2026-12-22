# 113. Two-branch gravitational Virasoro partial-wave transform on the four-punctured sphere

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-113) · [Fixed two-branch contract](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/113-ds3-fixed-channel-contract-2026-10-26.md) · [Second formulation and status audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/de-sitter-fixed-contract-reassessment-2026-10-26.md) · [Initial admission](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/de-sitter-atlas-admission-audit-2026-10-26.md)

Stable problem ID: 113. Admitted and refined in two reviews on 2026-10-26. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Status uncertain.**

## Selected proposition

For every \(c=13+iC\), \(C>0\), and four labelled scalar external dimensions \(\Delta_j=1+i\nu_j\), \(\nu_j>0\), determine whether the following fixed two-branch construction exists in each of the three prescribed reference channels of the marked four-punctured sphere.

Both chiralities of the ket have charge \(c\). Use the independent real-polarization Hilbert space

\[
\mathcal H_{c,\boldsymbol\nu}
=\overline{C_c^\infty(\mathcal T_{0,4},\mathcal L_{c,\boldsymbol\nu})}^{\|\cdot\|_{\rm grav}},
\]

with the source Ward-transformation line and ghost/half-density pairing. Its fixed sphere-gauge expression is the integral of \(|\Psi|^2d^2z\) over the full marked cover, with the positive overall normalization set to one. This selected realization is independent of the unknown waves; the statement does not define its Hilbert space as their range. The [technical contract](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/113-ds3-fixed-channel-contract-2026-10-26.md) fixes markings, block germs, pole exclusions, measures and equality topology.

For \(\nu>0\) and \(s\in\mathbb R\), require the exact descendant-normalized germ

\[
\mathcal W^{(a)}_{\nu,s}
=\mathcal B^{(a)}_{\nu,s}
+R_a(\nu,s)\,\mathcal B^{(a)}_{-\nu,s},
\qquad
h=\frac{1+s+i\nu}{2},\quad
\widetilde h=\frac{1-s+i\nu}{2}.
\]

Here \(\mathcal B\) is a product of left and right blocks with the same \(c\), not a block times its complex conjugate. Reflection reverses the radial parameter \(\nu\) while retaining the signed spin \(s\). It is a selected radial reflection, not an asserted Lorentz-representation shadow equivalence. The coefficient of the first branch is exactly one. The ansatz is an equality of analytic germs, not a leading asymptotic condition that permits arbitrary changes in the interior.

There must exist measurable complex coefficients \(R_a\), finite almost everywhere, and measurable densities \(\rho_a\), finite and strictly positive almost everywhere, with \(\rho_a(1+|R_a|^2)\) locally integrable off the prescribed block-pole set, such that

\[
S_af=\int_{\nu>0,\ s\in\mathbb R}
 f(\nu,s)\,\mathcal W^{(a)}_{\nu,s}\,
 \rho_a(\nu,s)\,d\nu\,ds
\]

is defined for every specified compact smooth test packet, has the required global continuation on \(\mathcal T_{0,4}\), and extends to a **unitary map onto** \(\mathcal H_{c,\boldsymbol\nu}\). The full result includes the inverse transform and the channel kernels implementing the prescribed continuation and pure mapping-class action. The fixed contract requires a principal-only, multiplicity-one spectral space; no unmentioned discrete or complementary sectors may be added to repair a failed assertion.

**Scope:** candidate formalization / two-branch sufficient version of the four-point partial-wave program. The ansatz is a stronger restriction than the source question. Its affirmative resolution would construct the requested four-point transform; its failure would exclude this ansatz, not general gravitational Virasoro partial waves.

## Why this version is A

**Precision A.** This grade applies to the specified two-branch candidate, with its independent Hilbert completion and exact block-germ condition.

The previous domain choice is now the specified real-polarization completion. The channel selection is the exact two-block germ. Radial reflection, incoming normalization, continuous internal spin, spectral multiplicity, absence of extra sectors, test packets and norm topology are fixed. Finding \(R_a\), \(\rho_a\), global continuation and an onto transform is the conclusion, not additional formulation work.

An arbitrary orthonormal basis or a Gram-operator square root does not satisfy the fixed block germ. A change to more branches, an extra spectral sector, another completion or weaker asymptotics is a different proposition. Ordinary Verlinde-loop normality is not assumed: the two branches generally have different loop eigenvalues. The selected statement also does not require ordinary unitary highest-weight Virasoro modules at nonreal central charge.

The [original broader formulation](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/formulations/ds3-virasoro-partial-waves-2026-10-26.md) remains **B as an extension**. Its global channel-selection problem is not proved solved merely by selecting this testable ansatz. It has no second main-table row or additional stable ID.

## Renewed open-status audit

**Status uncertain.** [Collier–Eberhardt–Mühlmann, 2501.01486v1, §§2.3 and 5](https://arxiv.org/html/2501.01486v1), and [Chandra–Liska–Post, 2610.30247v1, §6](https://arxiv.org/html/2610.30247v1), explicitly leave the broader gravitational partial-wave construction open. Neither states this exact two-branch conjecture. A bounded search and local consistency review found no matching proof or decisive counterexample; this does not justify upgrading the exact ansatz to Supported open.

The audit additionally distinguishes the parabolic/cusp boundary sector of [Kim–Scarinci, 2112.13329v2](https://arxiv.org/html/2112.13329v2), from this massive external family. Their quantization is baseline, not a ready-made massive-puncture bridge. The October 2 [global Liouville conformal-block construction, 2610.03540v1](https://arxiv.org/abs/2610.03540v1), concerns real \(c>25\) and a different Hilbert pairing. Existing fusion kernels, quantum-Lorentz harmonic analysis and quantum skein operators likewise do not establish this onto gravitational isometry.

The next status test is a concrete obstruction or realization of the exact two-branch Gram identity, including the global marked cover. A contradiction for one allowed parameter value disproves the universal candidate. It must not be described as a no-go for the broader dS3 quantization.

The [further source audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/de-sitter-further-research-2026-10-26.md#effect-on-the-existing-atlas-entries) adds [Chae, 2610.30126v2, §§6.3–6.4 and 7](https://arxiv.org/pdf/2610.30126): its finite OPE ensemble and compact-support collar estimate do not establish full-cover gravitational Plancherel. Global norm and mapping-class issues remain in its outlook. A useful first test of this candidate is packet-norm summability over deck translates; a local collision-end normalization alone cannot settle it. The additional consistency screen changes neither the grade nor the status.

## Current significance

**Pure theoretical physics: Tier 2, lower.** An affirmative solution would provide a complete norm-preserving four-point channel dictionary for the selected massive family. That is a substantial construction beyond individual continued amplitudes. It would not provide higher-genus sewing, a topology sum or horizon microstate counting. **Plausible range: Tier 3 upper–Tier 2 upper; low confidence.**

**Mathematics: Tier 2, lower.** A positive, complete transform for these exact complex Virasoro germs and the specified geometric norm would supply a new harmonic-analysis bridge, including inversion and controlled global domains. Existing fusion and quantum-group theorems are already credited as baseline. **Plausible range: Tier 3 upper–Tier 2 upper; low confidence.**

The former † markers are removed because the selected proposition is now fixed, not because it has become more plausible. The primary affirmative ratings stay at Tier 2 lower after reassessment: the restrictive ansatz still has to span the full chosen four-point Hilbert space. A negative result that only rejects the two-branch ansatz is a more focused result, provisionally Tier 3 upper in both columns; a mechanism excluding a wider class would require a separate assessment.
