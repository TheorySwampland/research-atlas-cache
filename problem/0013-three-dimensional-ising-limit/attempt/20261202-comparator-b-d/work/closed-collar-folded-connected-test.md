# The folded connected sector does not cancel identically

The [split-sector estimate](closed-collar-folded-endpoint-split.md) leaves the two original-law endpoint covariances with both local spins in one cumulant. Even for inverse **closed** rewires, their sum is not an algebraic zero. On the actual nearest-neighbor Ising graph, a two-source test near a flat patch of the cubical collar has a nonzero first high-temperature coefficient in this sector. This isolates a failed cancellation argument, not a critical asymptotic.

## A two-source test on the cap of a closed collar

Use the [nested-square cubical rewire](area-optimal-closed-collar.md) and a finite free host containing it. In a square of side comparable to \(R\) in the center of the upper \(e_3\) cap, the two rewires replace every straight cap-crossing edge by one shifted in \(+e_1\) or \(-e_1\); no other edges change there. Translate axial coordinates so the cap edges run from depth 0 to 1. Use interior point probes \(a_j=(j,0,-m)\) and exterior probe \(b=(0,0,m+1)\), with \(1\le m\le R/10\), and write \(Q_j=\sigma_{a_j}\sigma_b\). One may take \(m\) a small fixed positive fraction of \(R\). Take \(Q=Q_1-Q_{-1}\), which is odd in \(e_1\). Choose the translation convention \(Q^-_j=Q_{j-1}\), \(Q^+_j=Q_{j+1}\); reversal negates the answer. In the folded endpoint formula,
\[
 J=R(Q-Q^-), \qquad J\circ\pi=R(Q^+-Q).
\]
Hence each endpoint probe contains \(-R Q_0\); its other terms have nonzero tangential offsets at most two.

## The first connected coefficient

Put \(s=\tanh\beta\). A spin cumulant with distinct sites \(a_j,b,u,v\) is
\[
 \kappa_4(\sigma_{a_j},\sigma_b,\sigma_u,\sigma_v)
 =-2G(a_j,v)G(b,u)\,
 \mathbb P^{\{a_j,v\},\{b,u\}}\!\left(a_j\leftrightarrow b\text{ in the sum current}\right).
\]
At the first possible order \(s^{d(a_j,v)+d(b,u)}\), its coefficient is minus twice the number of pairs of shortest paths that intersect. This follows by expanding the unnormalized switched pair weight: lowest-order two-source currents are unit currents along shortest paths; the sourceless partition functions in the denominator start at 1. The coefficient is the same using \(s\) or \(\beta\) as the expansion parameter. Here \(u\) is the lower cap endpoint, \(v\) the upper.

For a straight cap edge, the order is at least \(2m+2\), and it can equal \(2m+2\) only for \(j=0\) and for the straight edge through the axial source line. Its shortest paths are vertical and share that edge, so the cumulant coefficient there is \(-2\).

For a shifted cap edge, equality of the distance sum to \(2m+2\) would require \(v\) on the vertical line of \(a_j\) and \(u\) on the vertical line of \(b\). These two vertical lines are distinct for a shifted edge. The unique shortest paths then do not intersect. Thus no shifted edge contributes at order \(s^{2m+2}\), even for \(j=\pm1\). The rest of the collar also cannot contribute at that order: outside the central cap patch at least one endpoint is a distance comparable to \(R\) from the axis of both sources (or it is at the opposite cap), while all changed edges have uniformly bounded length. Choose the fixed upper bound on \(m/R\) smaller if needed.

The straight edge through the source line has signed coefficient \(-\beta\) in **both** \(A_+\) and \(A_-\). Consequently, writing \(\operatorname{Cov}_0^{\mathrm{conn}}\) for the same-block contribution only, at fixed \(R,m\) we get
\[
 -\tfrac14\left[
 \operatorname{Cov}_0^{\mathrm{conn}}(J\circ\pi,A_-)
 +\operatorname{Cov}_0^{\mathrm{conn}}(J,A_+)\right]
 = R\beta\,s^{2m+2}+O_{R,m}(\beta s^{2m+3})
\]
in the chosen orientation. This reasoning uses the original Gibbs law at both endpoints. It works in any sufficiently large finite free host with the same local cap, and does not require a density or curvature expansion whose coefficients are uniform as \(R\) grows.

Thus degree balance and inverse folding alone cannot dispose of the same-block term by an exact Ising identity. A critical estimate must use decay or cancellation that becomes stronger at large scales. The example does not bound this term at \(\beta_c\), or say whether it cancels against the separate third-order integral.
