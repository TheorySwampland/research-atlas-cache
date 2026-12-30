# 98. Stationary KPZ two-point scaling in the isotropic XXX chain

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-98)

Stable problem ID: 98. Admitted 2026-10-23.

[Second admission audit](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/broad-expansion-second-admission-audit-2026-10-23.md) · [Broad screening](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-broad-expansion-screening-2026-10-22.md) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md)

Formulated, clarified and audited 2026-10-23. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

Current significance assessed 2026-10-23. Scope: a fixed weak version of the stationary two-point scaling prediction for one closed quantum Hamiltonian. This is a candidate formalization of the predicted profile, and a subproblem of the broader emergence of quantum fluctuating hydrodynamics. It does not assert convergence of full counting statistics or of a stochastic process.

## Fixed microscopic system

Let \(\mathfrak A\) be the quasilocal algebra of a spin-\(1/2\) chain on \(\mathbb Z\), obtained by norm completion of the finite tensor products of \(M_2(\mathbb C)\). At site \(x\), set \(S_x^\alpha=\sigma_x^\alpha/2\). Fix lattice spacing, exchange coupling and \(\hbar\) to one, with nearest-neighbor interaction

\[
h_{x,x+1}=\sum_{\alpha=x,y,z}S_x^\alpha S_{x+1}^\alpha.
\]

Let \(\alpha_t\) be the infinite-volume Heisenberg dynamics of this bounded finite-range interaction, with finite-volume convention \(\alpha_t^{(L)}(A)=e^{itH_L}Ae^{-itH_L}\). The notation \(H=\sum_xh_{x,x+1}\) specifies an interaction; it is not a claim that this infinite sum is a bounded operator. Let \(\tau\) be the product normalized trace on \(\mathfrak A\), and define

\[
C(x,t)=\tau\!\left(\alpha_t(S_x^z)S_0^z\right).
\]

Equivalently, at each fixed \((x,t)\), take the thermodynamic limit of \(2^{-L}\operatorname{Tr}[e^{itH_L}S_x^ze^{-itH_L}S_0^z]\) on periodic chains. The origin and fixed sites are embedded consistently as \(L\to\infty\). This is the full infinite-temperature trace with zero mean magnetization, not a finite-volume projection onto the total-magnetization-zero sector. No temperature, magnetic-field or anisotropy limit is left to choose.

## Exact target profile

Use [Prähofer–Spohn, cond-mat/0212519v2](https://arxiv.org/pdf/cond-mat/0212519v2), specifically equations (3.41), (3.42) and (1.8):

\[
F_y(s)=\partial_s\!\left[G(s+y^2,y)F_{\mathrm{GUE}}(s+y^2)\right],
\qquad
g(y)=\int_{\mathbb R}s^2\,dF_y(s),
\qquad
f_{\mathrm{PS}}(y)=\frac14 g''(y).
\]

Here \(G\), \(F_{\mathrm{GUE}}\) and their Painlevé/Lax boundary data are precisely those in equations (3.27)–(3.39) of that version. Thus the target is an exact specified function, rather than a numerical interpolation or a choice among KPZ height distributions. The stationary density two-point function \(f_{\mathrm{PS}}\) is even, has mass one and finite positive second moment. Set

\[
v_{\mathrm{PS}}=\int_{\mathbb R}y^2 f_{\mathrm{PS}}(y)\,dy,
\qquad
f_{\mathrm{KPZ}}(u)=\sqrt{v_{\mathrm{PS}}}\,
f_{\mathrm{PS}}\!\left(\sqrt{v_{\mathrm{PS}}}\,u\right).
\]

This fixes mass one and variance one exactly. A rounded numerical estimate of \(v_{\mathrm{PS}}\) is not its definition. In particular, the target is not the Baik–Rains one-point height law or a Tracy–Widom density.

## Specified conjecture

There exists one constant \(a\in(0,\infty)\), independent of time and test function, such that, for every complex Schwartz function \(\varphi\in\mathcal S(\mathbb R)\),

\[
\boxed{
\lim_{t\to+\infty}
4\sum_{x\in\mathbb Z}C(x,t)
\varphi\!\left(\frac{x}{a t^{2/3}}\right)
=\int_{\mathbb R} f_{\mathrm{KPZ}}(u)\varphi(u)\,du.
}
\]

The thermodynamic limit defining \(C\) is taken first. Equivalently, the finite signed measures \(4\sum_xC(x,t)\delta_{x/(at^{2/3})}\), viewed as tempered distributions, converge weakly in \(\mathcal S'(\mathbb R)\) to \(f_{\mathrm{KPZ}}(u)\,du\). Determining a numerical or closed-form value of \(a\), a convergence rate, or a pointwise local limit is not required.

## Well-posedness audit

**Precision A.** The interaction, ensemble, observable, order of limits, exact target function, scale quantifier and topology are fixed. Standard finite-range quantum-spin dynamics supplies the microscopic objects independently of the scaling conjecture.

At each finite \(t\), locality bounds approximate \(\alpha_t(S_x^z)\) by an operator supported near \(x\). Product-trace factorization makes its correlation with the disjoint, traceless \(S_0^z\) vanish. The approximation error gives exponentially decaying spatial tails outside a finite-velocity cone. Consequently \(\sum_x|C(x,t)|<\infty\), and the displayed sum is well-defined. Traciality makes \(C\) real; spatial reflection makes it even in \(x\). Nonnegativity is not assumed.

Spin conservation, together with the finite-time tail bound, gives

\[
C(x,0)=\tfrac14\delta_{x0},\qquad
\sum_xC(x,t)=\tfrac14.
\]

Thus the factor four fixes the susceptibility and there is no independent free amplitude. These are finite-time identities, not consequences being inferred from the conjectured limit.

The chosen topology deliberately stops at a two-point distributional result. Schwartz-test convergence alone does not prove convergence of second moments, pointwise profiles, uniform control of far tails, or full counting statistics. The constant and quadratic test functions are not Schwartz functions. Normalizing the target's variance therefore does not silently demand convergence of the microscopic variance. Evenness fixes the center without a drift parameter.

A time-dependent replacement for \(a\), including a nonconstant leading multiplicative logarithm, is not permitted. Such an altered asymptotic scale would be a different conjecture. Vanishing finite-time corrections are compatible with the statement. Establishing only \(z=3/2\), a current-variance bound, or a fitted numerical profile would not complete it.

## Open-status audit and current baseline

**Open-status verdict: Supported open.** The sources identify the two-point KPZ profile as a physical prediction supported by calculations and simulations. A focused primary-literature search through **2026-10-23**, including later work on coupled hydrodynamics, logarithmic corrections and 2026 quantum-circuit/noisy-chain results, found no proof or counterexample of the displayed microscopic limit. This is a bounded literature assessment, not an exhaustive absence theorem.

- [Ljubotina–Žnidarič–Prosen, arXiv:1903.01329v2](https://arxiv.org/abs/1903.01329v2) gives numerical evidence for the KPZ scaling function in the quantum Heisenberg magnet. The prediction and its numerical discovery are already baseline.
- [De Nardis–Gopalakrishnan–Vasseur, arXiv:2212.03696v3, equation (6) and Discussion](https://arxiv.org/html/2212.03696v3) develops coupled fluctuating hydrodynamics compatible with the observed two-point profile and symmetric current fluctuations. It does not prove the microscopic long-time limit. [Doyon et al., Phys. Rev. X 15, 010501 (2025), pp. 6–7](https://kclpure.kcl.ac.uk/ws/files/322160147/PhysRevX.15.010501.pdf) distinguishes quantitative superdiffusion calculations within GHD from the still unresolved origin of the full dynamical structure-factor shape.
- [Takeuchi et al., arXiv:2406.07150v3, End Matter, quantum-model results and Figure 6](https://arxiv.org/html/2406.07150v3) strengthens the numerical two-point evidence. The finite-chain, finite-time tensor-network computation does not establish the ordered limits here.
- [Spohn, arXiv:2504.04162v2, Sections 2.5, 3.2 and 4](https://arxiv.org/html/2504.04162v2) finds parameter-dependent scaling profiles in coupled KPZ models. This cautions against deriving the exact stationary profile from symmetry and exponent alone. It does not establish a different profile for this microscopic XXX chain.
- [Sharipov et al., arXiv:2610.07143v1, introduction and equation (5)](https://arxiv.org/html/2610.07143v1) gives nonlinear-fluctuating-hydrodynamic predictions and numerical agreement with the stationary KPZ profile in chaotic brickwork circuits. Those discrete-time systems do not resolve the fixed continuous-time Hamiltonian statement. Their results also remove any basis for crediting this row as the first appearance of KPZ behavior in quantum dynamics.
- [Christopoulos et al., arXiv:2609.00159v1](https://arxiv.org/abs/2609.00159v1) treats boundary-driven XXZ with bulk dephasing and derives diffusive fluctuating hydrodynamics from Lindblad dynamics. Its dissipative dynamics and transport regime differ from the closed tracial XXX problem.

Logarithmic anomalies in other isotropic magnets, such as the different transport classes examined in [arXiv:2001.06432v2](https://arxiv.org/abs/2001.06432v2), cannot be imported as a disproof here. The audit found no primary result establishing a persistent leading logarithmic correction for this fixed ensemble and observable. Finite-time evidence cannot exclude such a correction; its possibility is part of why the exact assertion remains substantive.

The stronger full-KPZ identification must be kept separate. [Rosenberg et al., arXiv:2306.09333v2](https://arxiv.org/abs/2306.09333v2) reports higher magnetization-transfer moments incompatible with a full KPZ interpretation in a quantum-simulator realization. Those statistics and discrete-time implementation do not supply a counterexample to the Hamiltonian two-point limit above. Symmetry restrictions on higher fluctuations likewise do not logically rule out the stationary two-point function.

## Current significance and limits

**Pure theoretical physics: Tier 2, lower.** An affirmative result establishes an exact non-Gaussian hydrodynamic profile in a central closed interacting quantum chain, beyond the established exponent arguments, effective descriptions and strong finite-time evidence. It would settle a concrete ambiguity about the information retained by the two-point function. It receives no credit for discovering superdiffusion, establishing all of KPZ universality, covering generic chaotic systems, or resolving quantum thermalization generally. The hep-th relevance is through integrability and emergent hydrodynamic field theory, rather than a direct quantum-gravity consequence.

**Mathematics: Tier 2, upper.** The result connects exact unitary many-body dynamics to a specified non-Gaussian scaling function in a controlled long-time limit. It closes a substantial microscopic hydrodynamic-limit gap. This rating does not assume a new general proof method, universality across model classes, pointwise convergence, or convergence of stochastic processes.

**Ranges and confidence:** physics Tier 3 upper–Tier 2 upper, medium; mathematics Tier 2 lower–Tier 1 lower, medium. These ratings concern the complete affirmative statement under the current baseline. A negative resolution would have significance depending on what replaces the target: a demonstrably different limiting shape or leading scale would materially revise the prevailing two-point prediction; a failure attributable only to the chosen weak topology or oscillatory tails would require a narrower interpretation. Neither outcome alone determines all higher fluctuations or refutes KPZ behavior in other quantum systems.

The cross-field contribution is a controlled correspondence between deterministic quantum correlation dynamics and the exact stationary scaling function of stochastic growth. This row is distinct from [#64](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/64-ising-energy-diffusion.md), which concerns Gaussian energy diffusion in a nonintegrable tilted-field Ising chain, and from [#63](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/63-syk-strong-subsystem-eth.md), which concerns eigenstate typicality in SYK. The shared transport motivation does not make their propositions equivalent.
