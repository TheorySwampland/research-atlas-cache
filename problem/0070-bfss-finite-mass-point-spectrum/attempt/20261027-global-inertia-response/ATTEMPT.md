# Global full inertia and actual compact-response observation

- **Goal:** Continue the exact finite-mass positive point-spectrum problem for the canonical relative BFSS operator, as fixed in the read-only [problem](../../problem.md).
- **Route:** Integrate tangent variables before elliptic observation, pay every nontrivial block profile, and extend volume observation to the exact compact right-intertwining response. Retain the full gauge displacement in the actual observer.
- **Status:** Completed research batch, 2026-10-27; the original existence question remains unresolved.
- **Conclusion:** A global quadratic-form barrier forces every low-energy vector to avoid configurations with an explicitly small full inertia gap, at all radii; an independent exact-response argument improves and extends the actual stopped-current exclusion.

## Original operator and baseline

The source unit is pinned to `TheorySwampland/bfss-matrix-model` commit `104716666422a5bb310d009b335baf713fea58a5`, latest own-unit report batch 100. The preceding published attempt is [cap-free source geometry](../20261027-cap-free-source-geometry/ATTEMPT.md), committed as `0e191fbb6a7b186836e88be76dfe007ab6f5dd20`. The source and earlier attempt remain unchanged.

Set

$$
d=N^2-1,\qquad D=9d,\qquad h=d^{-1},\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6}.
$$

Under the same unitary dilation as the source,

$$
L_N=\frac{2}{dN^{1/3}}\mathcal D_N h_N\mathcal D_N^{-1}
=-h^2\Delta+2U+2\Phi\ge0,
\qquad U\ge0,\qquad\|\Phi(y)\|\le4\sqrt2|y|.
$$

An exact original witness with \(2N\varepsilon_N\le B\) has native energy at most \(B/(dN^{4/3})\). Every result below concerns this original physical realization, with all Spin(9) types, both parities and the entire zero sector retained.

## 1. Full inertia at every radius

Define the complete normalized inertia gap by

$$
g_N(y)=\inf_{\substack{A=A^*,\ \operatorname{Tr}A=0\\\|A\|_{\mathrm{HS}}=1}}
N\sum_{i=1}^9\|[A,y_i]\|_{\mathrm{HS}}^2,
\qquad \rho(y)=\max\{1,|y|\}.
$$

This is the least eigenvalue on the **entire** traceless color space. Additional commutant directions give zero; they are not dropped when defining the gap. Put

$$
\mathcal B_N=
\left\{y:g_N(y)<\frac{2^{-26}}{N^{7/2}\rho(y)^5}\right\},
\qquad
\delta_N=2^{-20N}+\frac{\pi^2}{7d^2}.
$$

The [global-inertia proof](work/global-inertia.md) establishes, for every physical form vector and every \(N\ge3\),

$$
\boxed{
\|\mathbf1_{\mathcal B_N}u\|^2
\le4q_{L_N}[u]+\delta_N\|u\|^2.
}
$$

Thus the whole low spectral space satisfies

$$
\boxed{
\|\mathbf1_{\mathcal B_N}\mathbf1_{[0,E]}(L_N)\|^2
\le4E+\delta_N,
\qquad
L_{N,\mathcal B_N}^{D}\ge\frac{1-\delta_N}{4}I>\frac6{25}I.
}
$$

In particular, every hypothetical normalized exact mass-window eigenvector obeys

$$
\left\|\mathbf1_{\{g_N(y)\ge2^{-26}N^{-7/2}\rho(y)^{-5}\}}
\widetilde\Psi_N\right\|^2
\ge1-\frac{4B}{dN^{4/3}}-\frac{\pi^2}{7d^2}-2^{-20N}.
$$

The probability loss is \(O_B(N^{-10/3})\). There is no radial cutoff, matrix-cap hypothesis or unclassified exterior in this statement. The gap itself decreases with radius; spatial tightness is not inferred.

### What makes the global step possible

For a fixed block profile, integrate the tangent variables before taking a Hilbert norm. The elliptic mean-value calculation then pays only the normal dimension \(9q\), with \(q=N^2-\sum_jn_j^2\), rather than the ambient dimension \(9d\). A positive radial comparison wall gives a global potential lower bound while agreeing with the original form on the localized row.

The complete flag cover from the previous attempt pays \(q\) directions. At tube width

$$
\eta_R=2^{-6}N^{-5/8}R^{-3/4},
$$

every nontrivial profile is included, down to the one-particle split \(q=2N-2\). Its summed auxiliary low-space observation is bounded by \(2^{43-41N}R^{-(N-1)}\). A cosine/sine radial IMS pair and a dyadic energy split transfer this to the original global form. The accepted adaptive hierarchy then turns absence from all such tubes into the displayed **full** inertia gap.

For any original bounded form-source map with \(\|T\|\le A\) and \(q[Tu]\le e_N\|u\|^2\), this also gives lost Gram at most \(4e_N+\delta_NA^2\). In particular the loss is \(o(h)\) when \(e_N=o(h)\). No energy-preserving cutoff onto the global complement is asserted: the shrinking tube width gives an unbounded exterior derivative cost.

## 2. Exact compact response and the actual stopped current

The [response proof](work/compact-response-current.md) establishes a dimension-free observation theorem for an exact bounded right action:

$$
LT=v(y)T\mu,\qquad \|v\|_\infty\le b,\quad\|\mu\|\le M.
$$

If \(S\subset B_D(R)\), and \(V\ge-WI\) on the radius-\(s\) neighborhoods required by the mean-value estimate, then for \(0<\vartheta<1\),

$$
\boxed{
\|\mathbf1_ST\|^2\le
\frac{2}{1-\vartheta^2}\frac{|S|}{|B_D(s)|}
\exp\!\left[\frac{2(W+bM/\vartheta)s^2}{h^2(D+6)}\right]\|T\|^2.
}
$$

The new device is the geometric Hilbert sequence \(((\vartheta/M)^kT\mu^kf)_{k\ge0}\). Its equation has a bounded unilateral shift, so Kato applies without assuming that \(\operatorname{Ran}T\) is spectral or that a localized Gram operator commutes with \(\mu\).

For the actual compact response \(U_nE_{n,\tau}\), the source's upper and lower range norms both scale with its intrinsic onset radius and cancel. On the entire wider four-unitary family neighborhood \(\{\rho_n<1/100\}\),

$$
\|\mathbf1_{\{\rho_n<1/100\}}P_{n,\tau}\|^2
+\|\mathbf1_{\{\rho_n<1/100\}}C_n\Pi_\Lambda\|^2
\le C e^{-(n^2-1)/8},\qquad C_n=1-P_{n,\tau}.
$$

The noncommuting hard projection is kept. Buffered Caccioppoli gives the same exponent for the necessary local gradient. With the original complete first-order residual \(r_N=O(N^{-13/4})\), the actual curvature and family Ward current satisfy

$$
\frac{|\text{family curvature current}|+|\text{family Ward flux}|}{q}
\le C_{A,B}\left[
N^{3/2}m^{2/3}e^{-(m^2-1)/8}+N^{19/6}r_N^2\right].
$$

Taking \(m=\lceil4\sqrt{\log N}\rceil\), after the fixed geometric onset, gives

$$
O\!\left(N^{-1/2}(\log N)^{1/3}\right)+O(N^{-10/3}).
$$

The decay has improved from order \(e^{-cn^{3/2}}\) to order \(e^{-cn^2}\), with no new source floor. The exact certificate supplies the finite geometric onset \(n\ge400\); using \(m_N=\max\{400,\lceil4\sqrt{\log N}\rceil\}\) retains that onset explicitly.

The same response theorem extends the actual current restriction to the preceding attempt's full nine-component polynomial family, including its irreducible spatial-rank-nine centers. Its entire Euclidean \(1/200\)-tube has squared observation at most \(Ce^{-21(n^2-1)/8}\). At

$$
m_N=\max\{400,\lceil\sqrt{\log N}\rceil\},
$$

its actual curvature and Ward current are

$$
\frac{|\text{full-nine family current}|+|\text{family Ward flux}|}{q}
=O\!\left(N^{-9/8}(\log N)^{1/3}\right)+O(N^{-10/3}).
$$

The earlier polynomial-family result concerned spectral observation and form-source restriction. This new statement also controls the actual noncommuting hard current. The whole tube may be removed from the curvature observable; a smooth cutoff deletes its inner half and pays the displayed Ward flux.

## 3. Gauge averaging of the actual observer

The [gauge-orbit proof](work/gauge-observation.md) averages the physical mean-value kernel before Cauchy--Schwarz. For

$$
\mathcal J_y(q)=\int_{U(N)}e^{-q|y-gyg^\dagger|^2}\,dg,
\qquad c_D=\frac{2(D+2)}{D+4},\quad W=8\sqrt2(R+s),
$$

it proves

$$
\boxed{
\|\mathbf1_S\Pi_E\|^2
\le\frac{c_D^2}{|B_D(s)|}
e^{2(W+E)s^2/[h^2(D+8)]}
\int_S\mathcal J_y(D/(8s^2))\,dy.
}
$$

The source's orbital Ward, full-inertia determinant and finite Haar bounds now control the **actual low spectral space**, with no Fock-dimension factor. Keeping the slice radius also improves the moment denominator to \(D+2\beta+8\) when the orbital bound supplies an exponent \(\beta\).

For example, on any measured set in \(\{3/2\le|y|\le2,\sqrt N\tau(y)\le2\}\), with volume fraction at most \(e^{-\kappa d}\),

$$
\|\mathbf1_S\Pi_1\|^2\le4e^{-(\kappa-197/16)d}.
$$

No least-inertia hypothesis is needed for this calibration. The previous ambient cost was \(103/8=206/16\). On a class with full normalized gap at least \(g_*R_N^2\), the finite Weyl estimate reduces the leading expanding-radius entropy cost from \((27/2)d\log R_N\) to \(12d\log R_N\). Neither premise is inferred for the whole surviving region.

## Verification and boundary

The [source record](source.md) separates inherited inputs from the new arguments. Run from this attempt:

```sh
uv run --no-project check/global_inertia_certificate.py --output output/global-inertia-certificate.json
uv run --no-project check/response_orbit_certificate.py --output output/response-orbit-certificate.json
```

Both checks passed: 27 exact rational checks for the all-radius constants and 22 for the response/orbit calibrations and current powers. Results are recorded in [global-inertia-certificate.json](output/global-inertia-certificate.json) and [response-orbit-certificate.json](output/response-orbit-certificate.json). The all-rank inequalities use analytic monotonicity and coefficient bounds, rather than sampling finitely many ranks. These certificates do not compute eigenvalues or constitute a full formal verification of the analytic proofs.

The targeted analytic review covered the Hilbert-valued tangent Kato step, the positive comparison wall, every profile down to \(2N-2\), the dyadic form transfer, the compact-response sequence lift and noncommuting projection subtraction. The original compact multiplier bound is \(\|V_n\|\le\beta\); no stronger inverse-radius bound is assumed.

The original positive point-spectrum problem is **unresolved**. The global theorem replaces the previous geometric exterior exception with a quantified full-inertia condition, while allowing escape to infinity. It gives no lower spectral gap on the retained region. The current theorem removes specified family-supported contributions; other interacting configurations and smaller children still remain. Controlling the surviving dynamics, or evaluating exact finite-rank spectral atoms, is the next missing step.
