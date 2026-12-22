# 68. Cigar reflection from non-singlet MQM microstates

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-68) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research and review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-symmetry-confinement-holography-cigar-research-2026-10-09.md)

Stable problem ID: 68. Reviewed 2026-10-09. **Well-posedness: Version awaiting specification. Precision: B. Open status: Open in source; formulation incomplete.**

Current significance reviewed 2026-10-09.

## Physical target and scope

Derive the closed-string reflection response at leading order in the string-loop expansion (genus zero) of the two-dimensional cigar from the proposed large-representation, non-singlet matrix quantum mechanics (MQM) bound state. The bulk reference is the **bosonic** cigar with worldsheet coset level $k_{\mathrm{WZW}}=9/4$, or its sine-Liouville description, with asymptotic radius $R/\sqrt{\alpha'}=3/2$. The desired comparison retains the full $\alpha'$ dependence at this fixed level. It concerns a closed-string probe of a many-adjoint condensate, rather than a single long string moving in the undeformed $c=1$ background.

**Scope: subproblem / candidate formalization; version awaiting specification.** This is an observable-level test of a proposed microscopic description. The target is not the first identification of non-singlet candidate microstates, a new entropy count, the complete MQM/cigar duality, or a construction of the individual bulk geometries of all microstates. Supersymmetric cigars, NS5-brane little string theory, and higher-dimensional embeddings are separate versions.

The restriction to leading string loops is distinct from a large-$k_{\mathrm{WZW}}$ approximation. Here $k_{\mathrm{WZW}}$ is fixed near the bosonic critical value; neither a large-radius approximation nor a minisuperspace reflection calculation supplies the full target.

## Objects and proposed comparison

The microscopic starting point is the non-singlet sector of Hermitian MQM near the inverted-oscillator critical point, with winding fugacity as in the Kazakov–Kostov–Kutasov construction. Its large-representation state is the hole-in-the-world bound-state proposal of [Ahmadain–Frenkel–Ray–Soni, 2210.11493v3, §§4–6](https://arxiv.org/html/2210.11493v3). Write $K$ for the number of adjoints, keeping it distinct from $k_{\mathrm{WZW}}$. A closed-string probe is represented asymptotically by a particle–hole fluctuation of the matrix eigenvalue distribution. An averaged response of the condensate is the intended first target; equality in each individual microstate is an additional, stronger question.

The bulk reference is already known. In the conventions of [Jafferis–Schneider, 2104.07233v3, equations (2.24)–(2.26)](https://arxiv.org/html/2104.07233v3), the Euclidean primary $\mathcal O_{jnw}$ has an asymptotic incoming term and an outgoing term with coefficient $R_{\mathrm{cig}}(j,n,w)$. Restrict the probe to zero winding, $w=0$. The exact coset coefficient is the meromorphic function in their equation (2.25), with its normalization and radial-origin convention fixed before comparison. Its Lorentzian continuation must also select the physical tachyon shell and the incoming/outgoing prescription.

Schematically, the proposed statement is

$$
\mathcal R^{(0)}_{\mathrm{MQM},\,\mathrm{condensate}}(\omega)
=
\mathcal R^{(0)}_{\mathrm{cigar}}(\omega;k_{\mathrm{WZW}}=9/4),
$$

where the superscript denotes the leading string-loop response and the right-hand side is obtained from the exact coset reflection coefficient with a specified continuation. The left-hand side must be constructed from the microscopic dynamics and independently normalized asymptotic states. This display fixes the intended comparison, **not yet a complete theorem**: the choices below are part of defining its two sides in a common physical regime.

The Euclidean coefficient is a worldsheet-CFT reflection relation, not automatically an on-shell spacetime amplitude for arbitrary real labels. For example, with $j=1/2+ip$, $w=0$, $k_{\mathrm{WZW}}=9/4$ and real Euclidean momentum number $n$, the conformal weight is

$$
h=\bar h=1+4p^2+\frac{n^2}{9}.
$$

Generic such states do not satisfy the physical tachyon condition $h=\bar h=1$. The Lorentzian continuation changes this kinematic situation; [Jafferis–Schneider, §3.3](https://arxiv.org/html/2104.07233v3) discusses the continuation from Matsubara labels to real energies. A derivation must implement that distinction rather than compare an arbitrary Euclidean CFT label to a physical MQM scattering energy.

## Well-posedness check and remaining choices

**Precision B.** The two models, the condensate proposal, the probe sector and the desired dynamical observable are identifiable. These substantive choices remain:

1. **Regulator, vacuum and limits.** Specify the finite-$N$ regulated MQM Hamiltonian, the bosonic filling prescription, which exterior contributions are subtracted, and the order or relative scaling of double scaling, $K\to\infty$, and weak string coupling. A stabilizing double-well potential with both sides filled can describe a different string theory; arbitrary regulators and fillings are not interchangeable assumptions.
2. **Condensate state and response.** Define the projected state or ensemble around the proposed bound state, including its representation weights. State how a stationary leading response is extracted from a long-lived state, and distinguish that limit from late-time evaporation. Use a specified averaged amplitude or two-point response; averaging amplitudes and averaging reflection probabilities are different statements.
3. **Probe and independent dictionary.** Specify the particle–hole operator, its asymptotic normalization, the energy and fugacity map, and the multiplicative conversion to a closed-string operator. The conversion factors must be fixed independently, for example through an already normalized asymptotic linear-dilaton comparison. Choosing an arbitrary energy-dependent factor to enforce the desired equality makes a one-amplitude comparison vacuous.
4. **Continuation and domain of equality.** Select the Euclidean-to-Lorentzian contour, physical shell, incoming/outgoing channels and energy range. Decide whether the conclusion is equality of the physical leading-loop reflection amplitude or a stronger equality of meromorphic functions. Agreement of a nonanalytic coupling scale or a few poles is a useful intermediate check, but is not equality of the full response.
5. **Controlled leading order.** State which approximation defines the leading string-loop coefficient on the microscopic side and which limit suppresses corrections. Exactness in $\alpha'$ must not be replaced by a semiclassical potential-scattering approximation at fixed small $k_{\mathrm{WZW}}$.

These choices prevent grade A. Unproved existence of the proposed condensate by itself would not do so: existence can be part of a well-defined theorem. The obstacle here is that different choices above give different observables or different claims of equivalence.

## Existing baseline and open-status check

**Microscopic and thermodynamic progress.** [Ahmadain–Frenkel–Ray–Soni, 2210.11493v3, §§3–5](https://arxiv.org/html/2210.11493v3) provides a non-singlet state-counting and Hamiltonian analysis, including the long-lived bound-state proposal and a distinction between exterior degeneracy and degrees of freedom participating in the bulk dynamics. The candidate therefore receives no credit for discovering that proposal. In §6.1.1, the authors compare the dependence of the new Fermi edge and the sine-Liouville scale, but explicitly leave the detailed closed-string/particle–hole scattering comparison to future work. That is the direct source for the present residual question.

The complementary analysis of [Betzios–Papadoulaki, 2210.11484v2, §8 and Appendix C.2](https://arxiv.org/html/2210.11484v2) supplies a large-representation description and a proposed coarse-grained non-singlet energy density. The discussion proposes its use for probe observables and reflection data. A mean-field replacement of a singlet density is not, by itself, a derivation of the condensate scattering response or its equality to the cigar.

**Already tested dilute sectors.** [Balthazar–Rodriguez–Yin, 1810.07233v1](https://arxiv.org/abs/1810.07233v1) compares worldsheet long-string processes with adjoint and bi-adjoint MQM calculations, including strong numerical agreement. Those processes involve finitely many long strings in the $c=1$ setting. They do not compute a closed-string probe of the large-representation black-hole condensate.

**2026 checks.** [Klebanov–Lin–Meshcheriakov, 2603.04522v2, §§I–III](https://arxiv.org/html/2603.04522v2) studies the near-critical adjoint spectrum through the Marchesini–Onofri equation, numerics and semiclassical analysis. It also corrects the old assertion that the lowest adjoint gap diverges logarithmically. No such assertion is an assumption of this entry. Its single-adjoint spectral results do not give the many-adjoint condensate response.

[Collier–Eberhardt–Rodriguez, 2604.06301v2, §4](https://arxiv.org/html/2604.06301v2) develops the perturbative $c=1$ matrix-integral description and still lists the long-string/adjoint extension among further directions. Its singlet-amplitude results do not establish the stated cigar-condensate comparison. The established coset reflection coefficient and FZZ correspondence are reference data here, not additional open problems.

**Audit verdict, 2026-10-09.** The reviewed sources support an outstanding dynamical comparison, and targeted follow-up searches did not locate its completion. The correct status is **Open in source; formulation incomplete**. This is not a claim that every possible choice of regulator, state or dictionary yields an open or true conjecture. The audit used the latest retrieved versions of the two 2026 papers and separately checked the earlier dilute long-string scattering results.

## Significance and limits

**Pure theoretical physics: Tier 2, lower †.** A controlled match of the full leading-loop, exact-$\alpha'$ response would give a substantive dynamical test of a concrete microscopic proposal for a nonsupersymmetric stringy black hole. It would go beyond matching state counts, energy scales and thermodynamic dependence. The assessed result remains one observable in one model. It would not establish the entire duality, identify every individual spacetime microstate, prove information recovery during evaporation, or derive higher-dimensional black-hole dynamics.

**Mathematics: Tier 3, upper †.** The intended mathematical advance is a controlled equality between a specified limit of an interacting matrix-quantum-mechanical response and a known special-function coefficient of a noncompact coset CFT. That is a focused correspondence with value for mathematical physics. The present statement does not include a general classification, a reconstruction theorem for the full Hilbert space, or a new family of exact observables; those would require separate credit if actually obtained.

**Cross-field contribution.** The bridge is between non-singlet Hamiltonian dynamics and exact worldsheet representation-theoretic scattering data. Its content must survive the independent fixing of the probe dictionary and analytic continuation.

**Plausible range and confidence.** Physics: Tier 3 upper–Tier 2 upper, low confidence. Mathematics: Tier 3 lower–Tier 2 lower, low confidence. The daggers refer to the unselected formulation choices. The primary ratings assess a substantive affirmative comparison, not arbitrary asymptotic agreement that follows from the known scaling argument.

**Negative outcomes.** A mismatch after independently fixing the microscopic ensemble, probe and continuation could constrain the proposed cigar interpretation. A discrepancy removable only by changing the physical dictionary should be stated as such. A mismatch caused by inconsistent normalization, an off-shell/on-shell comparison or a different matrix-model filling is a formulation error and does not refute the microscopic proposal.

## Next formulation step

Choose one bosonic regulated MQM realization and the averaged large-representation bound-state response, fix the asymptotic particle–hole operator independently, and derive its physical continuation before asserting equality. The first useful calculation should distinguish the full frequency dependence from the already matched coupling scale. Keep the known Euclidean coset spectrum separate from the target-space black-hole degeneracy: worldsheet discrete representations and spacetime microstates are different objects.
