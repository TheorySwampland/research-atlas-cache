# 58. Full CFT realization of the threshold-gap modular-spectrum families

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-58) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research and review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-modular-spectra-research-2026-10-05.md) · [First heavy-scalar crossing check](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-heavy-scalar-crossing-check-2026-10-05.md)

Stable problem ID: 58. Prepared and checked 2026-10-05. **Well-posedness: Pass for the specified candidate formulation. Precision: A. Open status: Supported open.**

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-58).

**Specified proposition.** Use equal left and right central charges and the shifted primary energy

\[
c_L=c_R=c=12a+1,\qquad
\Delta=h+\bar h,\qquad J=h-\bar h,\qquad
\widehat E=\Delta-a,\qquad D=\{0,1/12\}.
\]

The total central charge is \(2c\). For \(\delta\in D\) and \(B>\delta\), let \(\mathfrak R_{a,\delta}(B)\) denote the spectra obtainable by the **fixed-cutoff recursion of Chang–Liu–Ma, arXiv:2609.39930v1**, with initial cutoff \(B\), and precisely one scalar primary at the first nonvacuum level

\[
\Delta_{\mathcal O}=a+\delta,\qquad
h_{\mathcal O}=\bar h_{\mathcal O}=(a+\delta)/2.
\]

Membership allows the schedules and finite atomic choices satisfying that published recursion's admissibility requirements, including its spectral-protection and convergence conditions. It is not restricted to one lexicographic selector and is not enlarged to every modular-invariant spectrum with the same gap. The defining initialization, atomic replacement and recursion requirements are those of [v1, §2.4 and §§4.1–4.4](https://arxiv.org/html/2609.39930v1#S4); the version is frozen rather than referring to a changing implementation. Every other primary has \(\widehat E>B\). Write an output as \(\Sigma=\{(h_\alpha,\bar h_\alpha,d_\alpha)\}_\alpha\), grouping equal pairs of weights into one level with multiplicity \(d_\alpha\).

Prove the following candidate existence statement, called **FC5** in the originating discussion:

\[
\boxed{
\forall\delta\in D\ \exists B>\delta\ \forall A>0\
\exists a>A\ \exists\Sigma\in\mathfrak R_{a,\delta}(B):
\quad\Sigma\text{ admits the full CFT realization specified below.}
}
\]

The realizing theory is a bosonic, oriented, unitary compact two-dimensional Euclidean CFT. Its Hilbert space must be exactly

\[
\mathcal H_\Sigma=
\mathcal V^{(c)}_0\otimes\overline{\mathcal V}^{(c)}_0
\ \oplus\!
\bigoplus_\alpha
\mathbb C^{d_\alpha}\otimes
\mathcal V^{(c)}_{h_\alpha}\otimes
\overline{\mathcal V}^{(c)}_{\bar h_\alpha},
\]

where \(\mathcal V^{(c)}_h\) denotes the irreducible unitary highest-weight Virasoro module, using the vacuum module at \(h=0\). Its genus-one vacuum amplitude is exactly the prescribed character sum \(Z_\Sigma\). No extra primaries, changes of multiplicity or merely smoothed spectral agreement are allowed.

Here **full CFT realization** includes all of the following completion conditions:

1. A positive-definite Hilbert-space inner product, compatible conjugation, one vacuum of norm one, and a state–operator correspondence for the finite-energy states, with the stated two Virasoro actions and their Ward identities.
2. A single collection of three-point coefficients \(C_{ijk}\), retaining every primary multiplicity label, with the identity and two-point normalizations and the conjugation and local permutation laws. Descendant couplings are supplied by the same Virasoro Ward identities.
3. Local, single-valued correlation functions for every finite set of finite-energy insertions on compact oriented Riemann surfaces of every genus, satisfying reflection positivity whenever the reflection sewing defines a positivity test, and covariance under coordinate changes with the conformal-anomaly factors fixed by \(c_L,c_R\).
4. OPE and sewing sums that converge absolutely and locally uniformly on compact subsets of their nondegenerate sewing domains, agree on overlaps and under changes of pants decomposition, and factorize onto the same \(\mathcal H_\Sigma\) and lower-genus correlation functions in separating and nonseparating degeneration limits.

These conditions define the all-genus analytic sewing version being evaluated. Formal sewing series, a genus-two partition function alone, or a finite collection of crossing equations do not satisfy the conclusion.

**Precision A.** The spectral construction is pinned to a published version; the quantifiers, exact matching and analytic completion conditions are fixed. Unproved CFT existence is the conclusion, not an omitted definition. For each \(\delta\), \(B\) is chosen before the unbounded-\(a\) limit. The assertion requires arbitrarily large central charges, not every sufficiently large real central charge, and makes no demand that the CFTs or selectors form a continuous family. The \(\delta=0\) and \(\delta=1/12\) assertions can have different cutoffs and different sequences of central charges. Proving only one does not prove their conjunction.

**Scope: candidate formalization, restricted to the specified construction family.** The paper asks which constructed spectra admit a full CFT; the precise paired-shift existence conjecture and its quantifiers come from the user-provided research discussion and the [candidate report](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-modular-spectra-research-2026-10-05.md). They are not attributed to the paper as an established literature conjecture. The first shift places the scalar at \((c-1)/12\); the second places it at the classical massless BTZ dimension \(c/12\). The prescribed first level and membership in \(\mathfrak R\) are substantive restrictions relative to unrestricted CFT existence.

**Existing baseline, reviewed 2026-10-08.** [Chang–Liu–Ma, Theorem 2.2, §2.4, §5.3 and §7](https://arxiv.org/html/2609.39930v1#S7) constructs discrete integral modular spectra with the specified first-level inputs, uncensored support and finite thermal sums. The common OPE coefficients and analytic full-CFT completion remain additional requirements. The source is used as a literature baseline, without independent certification of its construction proof. A competing no-go announcement was inspected in this review but is not adopted as a theorem or grounds to remove the target; the concrete derivation issue is recorded below.

**Pure theoretical physics: Tier 1, lower.** The remaining affirmative result would construct actual compact unitary CFTs at unbounded central charge with the prescribed paired-shift spectra, including shared OPE coefficients and analytic sewing. The existing genus-one construction does not supply those theories. This would close a central boundary-theory existence gap relevant to pure AdS3 gravity, without establishing a complete bulk path integral or semiclassical bulk factorization. A negative answer restricted to this construction family, exact shifts or first-level multiplicity would have narrower significance, generally Tier 2 or below depending on the obstruction; it would not exclude pure AdS3 gravity.

**Mathematics: Tier 2, upper.** The remaining construction would produce nonrational unitary full CFTs with prescribed discrete Hilbert spaces and convergent all-genus analytic sewing. This supplies local operator data beyond a modular spectral existence theorem. A classification or universal reconstruction algorithm is not part of the conclusion.

**Cross-field contribution.** Converts positive integral modular data into interacting local quantum-field-theoretic data with exact factorization. The bridge requires shared OPE coefficients and their analytic control, rather than another asymptotic count of states.

**Limits and overlap.** This is not uniqueness of an existing VOA from formal all-genus invariants as in [#31](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/31-all-genus-voa-reconstruction.md), or realization of a modular tensor category by a strongly rational VOA as in [#43](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/43-modular-tensor-category-voa-realization.md). It does not require parity symmetry, assign a probability law to the constructed spectra, or identify one ensemble with a gravitational path integral. A failure within \(\mathfrak R\) does not exclude full CFTs outside that family, and failure at one finite central charge does not refute an unbounded-central-charge existence statement.

**Plausible range and confidence.** Physics: Tier 2 upper–Tier 1 lower, medium confidence. Mathematics: Tier 2 upper–Tier 1 lower, medium confidence. These ratings concern an affirmative resolution of the exact paired-shift proposition, not weaker crossing tests or a restricted negative answer.

## Completion milestones and the first crossing test

The stages from the originating discussion are useful dependencies within this problem, rather than five independent atlas entries:

\[
\mathrm{FC5}\Longrightarrow\mathrm{FC4}\Longrightarrow
\mathrm{FC3}\Longrightarrow\mathrm{FC2}\Longrightarrow\mathrm{FC1}.
\]

**FC1: positive crossing with only support constraints.** For every \(\delta\in D\) and every \(A>0\), ask whether some \(a>A\) admits nonnegative locally finite Borel measures \(\rho_J\), for \(J\in2\mathbb Z\), satisfying

\[
\operatorname{supp}\rho_J\subseteq
[\max\{a+\delta,a+|J|\},\infty),
\]

such that

\[
G(z,\bar z)=\mathcal B_{\rm vac}(z,\bar z)
+\sum_{J\in2\mathbb Z}\int
\mathcal B_{\Delta,J}(z,\bar z)\,d\rho_J(\Delta)
\]

is a single-valued identical-Hermitian-scalar correlator at \(c=12a+1\), \(\Delta_{\mathcal O}=a+\delta\), with two-point normalization and vacuum coefficient one. The blocks are products of the full left- and right-moving Virasoro blocks. Using the unstripped convention \(G=\langle\mathcal O(\infty)\mathcal O(1)\mathcal O(z,\bar z)\mathcal O(0)\rangle\), require

\[
G(z,\bar z)=G(1-z,1-\bar z),\qquad
G(z,\bar z)=|z|^{-2\Delta_{\mathcal O}}
G(z^{-1},\bar z^{-1}).
\]

Each OPE-channel expansion must converge absolutely and locally uniformly in its domain; the continued channels must agree on overlaps. This is an **A-grade subproblem** with an intentional continuum relaxation. It neither fixes an actual \(\Sigma\) nor assumes that its OPE weights form a modular spectrum. The [first FC1 research check](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-heavy-scalar-crossing-check-2026-10-05.md) records the present analytic tests and remaining work; numerical truncations or absence of an exclusion do not establish FC1.

**FC2: the same crossing problem on an actual spectrum.** Under the main quantifiers, require

\[
\rho_J=\sum_{\alpha:J_\alpha=J}
 p_\alpha\,\delta_{\Delta_\alpha},\qquad
 p_\alpha=\sum_{r=1}^{d_\alpha}
 |C_{\mathcal O\mathcal O(\alpha,r)}|^2\ge0,
\]

with every level and multiplicity taken from one \(\Sigma\in\mathfrak R\). Zero weights are allowed. The \(p_\alpha\) need not be integers: a primary present in the partition function need not couple to \(\mathcal O\times\mathcal O\). Odd-spin primaries may occur elsewhere in the full spectrum.

**FC3: common OPE data.** Use a single multiplicity-resolved \(C_{ijk}\) in every mixed sphere four-point function and every modular-covariant torus one-point function, with conjugation, normalization, reflection positivity and convergent channel expansions. Independent positive weights for each correlator do not suffice.

**FC4: compatible genus-two sewing.** Add absolutely locally uniformly convergent genus-two sums over the same states and coefficients, agreement of different decompositions throughout the full genus-two moduli space, and both types of degeneration onto the same lower-genus data. The symmetric one-complex-dimensional locus is only a test locus. Genus two is a valuable combined constraint, but no logically independent new algebraic axiom is asserted after all elementary sewing identities and sufficient analytic control have already been established. [Cho–Collier–Yin, §§1 and 4](https://arxiv.org/html/1705.05865v5)

No converse in this ladder is assumed. In particular, thermal convergence of \(Z_\Sigma\) controls multiplicities and does not supply uniform bounds on OPE-weighted sewing tails. Standard OPE convergence results start from an existing consistent CFT rather than constructing one from a modular trace. [Pappadopulo–Rychkov–Espin–Rattazzi](https://arxiv.org/abs/1208.6449)

## Neighboring extensive-gap version

The discussion's **FC5+** replaces \(\Delta_1=a+\delta\) by \(\Delta_1=(1+\kappa)a\), asks for one fixed \(0<\kappa<\kappa_0\) before taking arbitrarily large \(a\), and uses the published growing-cutoff family with a single scalar at its first level. Its full CFT completion requirements are otherwise the same. Here \(\kappa_0\) is the nonzero sufficient range in the source gap construction.

This is a neighboring **larger-gap version**, not a logically stronger assertion: existence at one exact gap does not imply existence at another exact gap in another specified family. Neither branch is silently included in the other's status or significance rating. The fixed-shift family's entropy statement must not be transferred to the positive-\(\kappa\) branch.

## Well-posedness and open-status check

**Verdict: PASS for the specified candidate formulation; precision A; supported-open as checked on 2026-10-05.**

The proposition freezes both its input domain and what a complete witness must supply. Admissible choices remain existential variables within the published recursion, not unspecified criteria for success. The choice of \(B\) before \(a\) is essential; allowing \(B\) to grow with \(a\) would change the family. A proof must establish both fixed shifts with the prescribed first scalar and exact Hilbert-space multiplicities. No uniqueness, computability or continuous variation of the witnessing theories is required.

The first-level requirement is compatible with the proved genus-one baseline: the source's equations (2.20)–(2.23) allow a scalar of multiplicity one, including \(\delta=0\) through its threshold anchor. This avoids inadvertently formulating the CFT question over an empty or unsupported spectral subclass. It does not establish nonemptiness after OPE and sewing conditions are imposed.

The open-status audit checked the following apparent shortcuts or obstructions:

- **Twist accumulation.** [Pal–Qiao–Rychkov, Theorem 3.1](https://arxiv.org/html/2212.04893v3#S3), gives the upper bound \(\tau_{\rm gap}\le(c-1)/12\) and accumulation at the chiral threshold at large spin. It does not require approach from below, so it does not rule out the specified uncensored spectra.
- **Discrete VMFT trajectories.** For identical external primaries the vacuum fusion kernel has subthreshold discrete trajectories only in the lighter regime \(h_{\mathcal O}<(c-1)/32\). Here \(h_{\mathcal O}\ge(c-1)/24\). An argument concerning the negative anomalous twists of existing light trajectories cannot be applied unchanged to these heavy external operators. [Collier–Gobeil–Maxfield–Perlmutter, §§1.2 and 3.2](https://arxiv.org/html/1811.05710v2)
- **The proposed stronger twist bound.** The \((c-1)/16\) conclusion from near-extremal negative density is explicitly tentative in [Benjamin–Ooguri–Shao–Wang, §5](https://arxiv.org/html/1906.04184v2#S5), not an established full-CFT no-go.
- **A purported ready-made crossing solution.** Vacuum-fusion data alone do not solve FC1: [Pal–Qiao–Rychkov, §5](https://arxiv.org/html/2212.04893v3#S5), explicitly distinguish VMFT from a fully crossing-symmetric correlator. The single-valued integer-spin support and every channel must still be checked. Liouville's continuous spectrum and nonnormalizable vacuum do not realize the compact Hilbert space required here.
- **Approximate consistency.** A finite set of solved crossing derivatives, or an ensemble satisfying crossing only approximately or on average, does not establish a full theory with this exact spectrum. The distinction is explicit in [Belin–de Boer–Jafferis–Nayak–Sonner, §§1–2](https://arxiv.org/html/2308.03829v2).

The target paper still identifies full realization as an open direction. Searches and comparison with the above primary-source results found no proof or counterexample for the adopted paired-shift conjecture. This supports the recorded open status without proving the absence of an unindexed solution. Absence of a known obstruction and existence of genus-one spectra are not affirmative evidence sufficient to claim crossing or CFT completion.

**Competing claim checked on 2026-10-08.** [Tierz, *Finite Gauss–Sum Modular Kernels: Scalar Gap and a Pure AdS3 Gravity No–Go Theorem*, 2512.00361v1, Theorem 3.6 and §4.4](https://arxiv.org/html/2512.00361v1#S4.SS4) claims a subthreshold odd-spin primary. Its stated projection from phases $e^{2\pi iJ/3}$ cannot distinguish $J$ from $J+3$, although their parities differ. This is a concrete gap in the displayed derivation, not an independent disproof of the claimed theorem. The announcement is not adopted as an established baseline; its additional spectral hypotheses and isolated-central-charge qualification would also require checking before application.
