# 52. Geometric sublattice axion weak gravity in Calabi–Yau orientifolds

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/hep-th-open-problems-significance-2026-09-28.md#problem-52) · [Evaluation criteria](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/evaluation-criteria-v2-2026-09-28.md) · [Research record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/hep-th-swampland-landscape-research-2026-10-04.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/records/full-current-significance-review-2026-10-08.md#problem-52).

Stable problem ID: 52. Prepared and checked 2026-10-04. **Well-posedness: Version awaiting specification. Precision: B. Open status: Open in source; formulation incomplete.**

## Physical target and geometric core

The target is the axion version of the sublattice weak gravity conjecture in weakly coupled, large-volume type-IIB compactifications on O3/O7 orientifolds of Calabi–Yau threefolds. It concerns Euclidean D3-brane charges under the four-form axions, including charges with no holomorphic or antiholomorphic representative. These are the sectors that cannot be checked merely by listing supersymmetric divisors.

Use the conventions of [Demirtas–Long–McAllister–Stillman, *Minimal Surfaces and Weak Gravity*, §2, equations (2.1)–(2.14)](https://arxiv.org/pdf/1906.08262v1). Write $X$ for the orientifold quotient of a Calabi–Yau cover $\widetilde X$. With volumes in units of $\ell_s=2\pi\sqrt{\alpha'}$, measured using the ten-dimensional Einstein-frame metric, the source takes
$$
T^i=\tau^i+i\theta^i,\qquad
\tau^i=\frac12\int_{D_i}J\wedge J,\qquad
\theta^i\sim\theta^i+1,\qquad
\mathcal K=-2\log\mathcal V.
$$
Here $D_i$ is an integral basis of the nontorsion four-cycle charge lattice in the intended model. The axion kinetic convention is
$$
\mathcal L_{\rm kin}=-\frac{M_{\rm Pl}^2}{2}
K_{ij}\partial_\mu\theta^i\partial^\mu\theta^j.
$$
Use the source's matrix $K$, whose inverse is explicitly fixed by (2.14):
$$
(K^{-1})^{ij}=4\tau^i\tau^j-4\mathcal V\,\kappa^{ijk}t_k,
\qquad \mathcal V=\frac16\kappa^{ijk}t_it_jt_k.
$$
The placement of the intersection-number indices here labels the chosen basis; it does not raise indices using a second metric. Keeping this inverse formula avoids a hidden factor from switching between real and complex Hessian conventions.

For a charge $q$, the proposed geometric inequality is
$$
S_q=2\pi\operatorname{Vol}_g(\Sigma_{\min}(q))
\le 2\pi c\sqrt{q_i(K^{-1})^{ij}q_j}.
$$
The sublattice version asks that the inequality hold for every nonzero $q$ in some finite-index sublattice of the charge lattice. In the source $c$ is an order-one constant. The full quantifier order and geometric/physical interpretation still require the choices below; the displayed inequality alone is not an A-grade universal statement.

## Remaining specification choices

**Precision B.** The source gives a concrete target and normalization, but the following choices affect its truth and scope.

1. **Uniformity.** Fix either a numerical $c$, or the quantifiers for a finite universal constant. Specify whether $c$ can depend on topology, complex structure, Kähler moduli, or the orientifold. Also fix whether the sublattice can vary with moduli and whether its index must remain bounded. A bound with a new unconstrained constant at every fixed metric can lose the intended content through equivalence of finite-dimensional norms.
2. **Metric and charges.** Specify the Calabi–Yau cover, involution, invariant Kähler class and Ricci-flat metric, the induced quotient metric, and the integral charge lattice after the orientifold projection. Address torsion separately. The quotient in the source's explicit example is not itself a Calabi–Yau manifold; it must not silently be given a Ricci-flat Kähler metric as though it were the cover.
3. **Admissible minimizing objects.** Smooth representatives need not attain minimum volume. A geometric version can minimize mass over integral four-currents, allowing disconnected and singular representatives. A physical version additionally needs an admissible D3 configuration, including worldvolume anomaly cancellation and allowed flux. The geometric mass minimization and the existence of that physical saddle are different completion criteria.
4. **Approximation and extremality.** Decide between the leading semiclassical geometric problem and a quantum-corrected statement. In the latter, specify both corrected kinetic terms and instanton actions with an order of limits. Scalar-corrected extremality is also a distinct version; it cannot be substituted without changing the target.

Unproved existence of a specified minimizer or bound would be part of an eventual assertion, not itself a precision defect. The grade records the unselected versions above. A later mathematical formalization should state its own quantifiers and reassess the importance of its actual restrictions.

## Baseline and open-status check

**Existing baseline.** Reviewed **2026-10-08**. The calibrated action bound is established, whereas the non-calibrated uniform sublattice inequality remains conjectural. [Demirtas et al., §1 and equations (2.15)–(2.16)](https://arxiv.org/html/1906.08262) separates the volume problem from the worldvolume and zero-mode analysis required for potential terms. [Gendler et al., §6, equation (6.8) and §§6.1–6.2](https://arxiv.org/html/2603.11173v1#S6) supplies upper/lower volume bounds for particular hole classes, sometimes sharp in limits; it does not establish the uniform sublattice claim. No matching complete result was located. The remaining contribution is the nontrivial uniform bound after its metric, lattice and geometric-versus-physical completion criteria are fixed.

**Known sector.** Equations (2.15)–(2.16) of [the original paper](https://arxiv.org/pdf/1906.08262v1) establish its action bound for effective and anti-effective classes with $c=\sqrt3/2$. Its §3 instead derives a large recombination requirement for certain non-calibrated charges if the sublattice conjecture holds. It does not construct the required minimum-volume representatives. The unresolved content here is therefore not the already established calibrated bound.

[Grimm–van de Heisteeg, *Infinite Distances and the Axion Weak Gravity Conjecture*, §§3.2, 4–5](https://arxiv.org/pdf/1905.00901v1), gives asymptotic type-IIA R–R axion evidence using Hodge theory and proposed instanton towers. The conclusion retains questions about BPS existence and stability. Its convex-hull analysis is not a global theorem about the IIB non-calibrated sublattice target.

[Long–Sheshmani–Vafa–Yau, *Non-Holomorphic Cycles and Non-BPS Black Branes*](https://arxiv.org/abs/2104.06420), relates non-BPS attractors to conjectural asymptotic volumes of connected local minima. Connected local minima and unrestricted global mass minimizers are not interchangeable.

[Gendler–Sheridan–Stillman–Wu, *Holes in Calabi–Yau Effective Cones*, §6](https://arxiv.org/html/2603.11173v1#S6), proves geometric bounds in particular examples and squeezes some limiting volumes. These results do not establish the proposed uniform sublattice inequality. See [#53](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/9f02d640540885f540e920559bab8e689f8b3e2d/research/problems/53-calabi-yau-effective-cone-holes.md) for a separate, precisely formulated holomorphicity question.

[Vittmann, *The Axion-Instanton Weak Gravity Conjecture and Scalar Fields*](https://arxiv.org/abs/2302.11210), proposes a scalar-sensitive variant supported by IIA calculations. It does not prove the IIB statement above.

**Audit verdict, 4 October 2026.** The conjecture family remains open in the checked sources; no complete proof or counterexample was located. The dossier retains B because a single universal version has not been fixed. The audit neither equates a conditional consequence of WGC with a proof of WGC nor imports the calibrated result as a solution for non-calibrated charges.

## Significance and limits

**Scope: original conjecture family; semiclassical geometric translation; version awaiting specification.** The assessment concerns a substantive uniform sublattice bound in this string compactification setting, not arbitrary quantum gravity.

**Pure theoretical physics: Tier 2, lower †.** Supplies uniform information about non-calibrated charge sectors inaccessible to holomorphic-divisor enumeration. The geometric core currently specified has substantial value for testing axion weak-gravity reasoning, but a minimum-mass current does not yet establish an admissible D3 saddle or its contribution to the potential. The assessment therefore credits the charge/volume constraint itself; leading-potential field ranges, axion masses and general WGC consequences require additional results.

**Mathematics: Tier 2, upper †.** A nontrivial uniform version would bound minimum masses of non-calibrated four-currents in terms of Kähler intersection data and the charge lattice, connecting variational geometry with algebraic geometry. That remains beyond the special-class bounds already known. A metric-by-metric statement that follows only from norm equivalence would not retain this rating; the outstanding uniformity choice matters.

**Cross-field contribution.** The direct bridge is from axion kinetic data and brane charge/action comparisons to variational problems for four-cycles. The bridge from a mass-minimizing current to an admissible instanton remains separately necessary if the physical version is claimed.

**Limits.** An instanton satisfying a charge/action inequality need not generate a superpotential or scalar-potential term. Fermionic zero modes, charged matter insertions, orientifold projection and determinants can obstruct such contributions. Consequently this result alone would not bound the diameter of a leading-potential domain, determine axion masses, or solve the axion quality problem. The strongest or dominant-instanton WGC is a separate conjecture.

**Plausible range and confidence.** Physics: Tier 3, upper–Tier 2, upper, low. Mathematics: Tier 2, lower–Tier 2, upper, low. The dagger marks the substantive formulation choices recorded above; the ranges assess the intended nontrivial version.
