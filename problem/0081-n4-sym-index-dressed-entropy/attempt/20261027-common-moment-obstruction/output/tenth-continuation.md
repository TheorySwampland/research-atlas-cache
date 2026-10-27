# Tenth continuation: exact product pressure beyond the logarithmic tube

Date: 2026-10-28. The original universal dressed coefficient-window entropy identity remains unresolved. This continuation proves an analytic domain extension, not a new numerical bound and not a signed-coefficient lower bound.

## Result

The exact total-variation pressure theorem now holds beyond the logarithmic Fourier tube, on compact collective-graph families that remain strictly within the larger **chiral pole-free product domain**. It retains all four physical phases and allows any fixed finite number of real odd collective harmonics,
\[
 h_{t,\rho}(\theta)=\int\sum_{j=1}^Jt_j\sin j(\theta-\phi)\,d\rho(\phi).
\]
The actual finite-rank graph is \(\theta_i\mapsto\theta_i+i h_{t,\rho_N}(\theta_i)\). It preserves the determinant and the original homology class. The graph may cross additional vector **zeros**, including coincident or tangential zero configurations, but not chiral poles.

For its complete pullback total variation \(\mathcal T_N^\xi\), including the original SU scalar, Weyl normalization and collective Jacobian, the new theorem gives
\[
\boxed{\sup_\xi\left|N^{-2}\log\mathcal T_N^\xi-V_\xi\right|\longrightarrow0.}
\]
Here \(V_\xi\) is the supremum of the exact full-product pair energy, not a Taylor majorant or a truncated-source energy. Uniformity includes rank-dependent choices inside the same compact family.

## What removes the zero-crossing gap

A finite extraction retains every vector factor that could vanish on this compact domain. The remaining source still has every mode, but now has a normally convergent logarithm throughout the required larger tube. The extracted factors are not replaced by smooth Taylor errors.

For finite Haar logarithmic energy, the pair integral of every translated circle logarithm has an absolutely convergent Fourier representation. A positive harmonic-regularization difference proves uniform integrability under Poisson smoothing, uniformly in the translate. Each extracted vector factor admits a lower logarithmic bound by two such translates **independently of the radial displacement**.

This yields smooth-trial approximation of the exact singular energy and continuity of its variational maximum even while vector zeros move through the graph. Continuous logarithmic cutoffs then converge uniformly on compact parameter sets. The Jensen lower bound is justified with the same empirical measure that defines the collective graph; its dependence on the two selected eigenangles is not discarded.

The proof supplies the complete finite-rank cutoff estimate
\[
|\mathcal I_N|\le\mathcal T_N^\xi
\le\frac{|\mathcal C|^{N-1}}{N!}
\exp\{N^2V_{\xi,R}+N(R/2+2h_1^2)\},
\]
where \(h_1\) uniformly bounds the derivative of the odd interaction kernel and \(V_{\xi,R}\downarrow V_\xi\) uniformly. This is not an asserted O(N) error bound with the exact singular \(V_\xi\) substituted at finite rank.

## Connection and limitation

The resulting phasewise optimized criterion for the original upper coefficient rate is
\[
s_+(\alpha)\le\beta\cdot\alpha+
\max_{\omega\in\mathbb T^4}\min_{t\in T}V_{\beta,\omega,t}.
\]
It covers the full physical phase torus, and its graph class is larger than in batch eight. Its value has not been matched to the gravitational entropy.

The matching lower theorem is still for **total variation**. It cannot replace the actual scalar-Gaussian signed-norm lower input from batch nine. Also, the earlier analytic-kernel convex-fiber and density theorems do not automatically extend across the retained logarithmic zero singularities. Neither distinction is suppressed.

## Proof and status

The complete derivation is in [vector-zero-log-energy.md](../work/vector-zero-log-energy.md) and [pole-free-collective-pressure.md](../work/pole-free-collective-pressure.md). [The source record](../work/pole-free-source.md) distinguishes the inherited full-product/homology/cutoff input from the new matching uniform pressure theorem.

No numerical optimization, sampled example or new decimal pressure bound was used. The translated-energy tail, empirical dependence, pair-counting factor, complete normalization and order of limits have been checked internally. No formal verification or external independent review is claimed. The missing signed-norm lower pressure, directional tangent data and complete original entropy comparison remain open.
