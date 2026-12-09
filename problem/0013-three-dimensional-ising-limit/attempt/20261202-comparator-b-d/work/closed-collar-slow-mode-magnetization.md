# Native slow-mode bound from plus-boundary magnetization

The [local heat-bath filter](closed-collar-local-heat-bath-filter.md) uses \(H=P_E P_O P_E\), with the two color conditional expectations in the original Gibbs law. For this exact \(H\), one can bound the slow spectral mass of the collar score by a static nearest-neighbor observable at a smaller scale: plus-boundary magnetization at the center of a cube. This gives decay for every fixed local insertion. Its rate and its dependence on the collar volume do not give a Ward-scale variance estimate.

## A local relaxation bound

Write \(m_+(L)=\mathbb E^+_{[-L,L]^3}\sigma_0\) at \(\beta_c\). For any initial state in the infinite lattice, couple the checkerboard chain inside a cube centered at \(x\) to two chains confined to that cube, with frozen all-plus and all-minus exterior spins and matching extreme initial states. Use a common uniform random number for each resampled site, separately at each update. The coordinate update is increasing in all its neighbors, so the confined chains bracket the unrestricted chain at \(x\) at all times. The same brackets can simultaneously contain a second, stationary unrestricted chain. The disagreement probability at \(x\) between the two unrestricted chains is at most half the difference of the expected confined extreme spins. At time \(t\) this gives
\[
 \mathbf P(\sigma_x(t)\ne\sigma'_x(t))
 \le m_+(L)+C\exp(CL^3-t e^{-CL^2}) .
 \tag{1}
\]
The bound is uniform in the initial state and in the center parity. Here \(\sigma'(0)\) has the original Gibbs law. Only (1)'s first term uses criticality: for this nearest-neighbor model, \(m_+(L)\downarrow0\) by [critical magnetization continuity](https://arxiv.org/abs/1311.1937).

To prove the finite-box relaxation term, write \(N=(2L+1)^3\) and use the random single-site heat-bath transition \(K=N^{-1}\sum_x P_x\) with the same frozen boundary. It has gap at least \(e^{-CL^2}\). Indeed, join states \(\eta,\xi\) by replacing spins with those of \(\xi\) in lexicographic order. Every cut of this order crosses \(O(L^2)\) bonds. For a fixed directed flip edge, pair its midpoint configuration \(\zeta\) just before the flip with the complementary configuration \(\zeta'\) obtained by taking the not-yet-replaced sites from \(\xi\) and the replaced sites from \(\eta\). Given the edge, this encoding of the endpoints by \(\zeta'\) is injective. Products of Gibbs weights differ by at most \(e^{CL^2}\) since only cut edges contribute to the energy difference; boundary fields cancel identically. Summing \(\pi(\zeta')\), using path length \(\le N\) and \(K(\zeta,\zeta^{x})\ge c/N\), gives congestion at most \(CN^2 e^{CL^2}\) by Cauchy–Schwarz along the paths.

In each color the conditional measure is a product, and for any site of that color the single-site resampling projection retains the range of the whole-color projection. Consequently
\[
 \langle f,(I-K)f\rangle \le \|(I-P_E)f\|_2^2+\|(I-P_O)f\|_2^2
 \le 3\langle f,(I-H)f\rangle .
\]
For the last inequality use \(a=\|(I-P_E)f\|_2\) and \(b=\|(I-P_O)P_E f\|_2\); the right-hand Dirichlet form before the factor three is \(a^2+b^2\), and the two terms on the middle right are bounded by \(a^2+(a+b)^2\). Thus the finite-box positive contraction \(H\) also has gap at least \(e^{-CL^2}\) after changing \(C\). The initial point mass has \(L^2(\pi)\) density norm \(\le e^{CL^3}\) by the bounded local energy, and the invariant spin expectation is \(m_+(L)\) or \(-m_+(L)\) by spin flip. This proves (1). The coupling can be used for any one site of a finite-support observable, choosing a separate pair of comparison chains for each site; the two unrestricted chains always use common uniforms.

## Bound for the collar score

For centered \(S_R\), let \(A_R=\sum_x\sup_\sigma |S_R(\sigma)-S_R(\sigma^x)|\), where \(\sigma^x\) flips only \(x\). Telescoping over discrepancies and then applying (1) site by site gives
\[
 \|H^tS_R\|_\infty \le A_R\big[m_+(L)+C e^{CL^3-t e^{-CL^2}}\big] .
\]
For any \(0<u\le 1/2\), take \(t=\lfloor1/u\rfloor\). On \([1-u,1]\), \(\lambda^{2t}\ge1/16\). Hence with \(L=\lfloor c\sqrt{\log(1/u)}\rfloor\) for sufficiently small fixed \(c>0\) and all sufficiently small \(u\),
\[
 \nu_R([1-u,1])
 \le C A_R^2 \left[m_+(L)+C e^{-c'/\sqrt u}\right]^2 .
 \tag{2}
\]
All inputs are native to the Ising measure; this is not a comparison to a Gaussian stress tensor. It also proves that the spectral atom at one vanishes for a fixed centered local score. But for a compact collar with bounded coefficients, \(A_R=O(R^3)\), whereas the degree-\(m\) filter can only access \(u\) of order \(m^{-2}\) at spatial cost \(O(m)\). Equation (2) then only accesses magnetization at \(L\asymp\sqrt{\log m}\) and still uses an absolute sum over the whole collar. To reach Ward scale with this filter needs a new estimate using the signed trace-free insertion, rather than faster mixing of each local bond considered separately. The signed magnetic Ward response itself is unchanged by the filter, and remains open.
