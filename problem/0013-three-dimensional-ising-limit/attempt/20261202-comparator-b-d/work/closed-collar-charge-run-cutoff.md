# Logarithmic localization of the signed cap charge

The [disagreement component formula](closed-collar-disagreement-cluster-charge.md) groups a cap charge by odd-label runs. On the actual tilted law, all long runs can be discarded at *any prescribed polynomial precision*, including after the Ward normalization. There is also a cutoff conditional on the entire tilted label and even-spin configuration: group by runs of the disagreement component itself. Neither cutoff limits the three-dimensional diameter of that component.

## Conditional run tail

Write \(M\) for the number of sites in the cap rows, counting separate orientation contributions separately. Assume bounded total interaction strength per physical spin in the endpoint, bounded total native interaction in the odd law, and uniformly bounded cap fields. These hold for the bounded-degree fixed-strength cap deformation. On each row write \(b_x=a_xu_x\), with \(a_x=0\) outside the active mask and \(u_x=0\) on the odd label set \(A\). For each component \(C\) of the two-replica disagreement FK graph,
\[
  q_{\mathrm{row}}(C)=\sum_x b_x({\bf1}_{x+e\in C}-{\bf1}_{x-e\in C}).
\]
Include a one-site buffer at a mask end, or split there using the zero extension of \(b\). Either maximal \(A\)-runs or maximal \(C\)-runs give the exact sum of \(b_{l-e}-b_{r+e}\) at the corresponding occupied ends. In the \(A\)-run decomposition the two terms additionally carry the indicators that \(l,r\) lie in \(C\). In the \(C\)-run decomposition both endpoints belong to \(C\), so no such indicators are needed. A complete periodic row has no endpoint charge.

Fix \(A,u\) and \(\theta\in[0,1]\). In the two independent replicas of the conditional odd law, at any site \(v\in A\) the probability that the two spins agree, given both exterior configurations, is at least \(2\varepsilon^2\): each single spin has conditional probability at least \(\varepsilon>0\) of either sign. The bound survives revealing any information about the replica spins at the other sites. Thus any specified row segment of \(L\) sites is contained in \(D\) with probability at most \((1-2\varepsilon^2)^L\), with probability zero if a site is absent from \(A\). Since \(C\subset D\), a union bound gives
\[
 \mathbb P_\theta(\text{some component run has length at least }L\mid A,u)
 \le C M e^{-cL}.
\]
Here the segment count is over all fixed cap row starts, not over realized FK components. The estimate is uniform in the finite host, and needs no law comparison for the tilted labels.

For the \(A\)-run grouping the same estimate holds under the actual outer endpoint marginal: prescribing the two physical signs to be \(+,+\) has uniformly positive conditional probability given the other pairs, by two applications of finite energy. This gives a same-label site and excludes it from \(A\). This second estimate is averaged over \(A,u\), whereas the disagreement estimate above holds for each fixed \(A,u\).

## Cost in the mixed response

Let \(q_{<L}(C)\) retain only the runs shorter than \(L\) in either chosen grouping. Since each possible cap endpoint belongs to at most one component and the cap strengths are bounded by \(a_{\max}\), on every configuration
\[
 \left|\sum_C g(C)\big[q(C)-q_{<L}(C)\big]\right|
 \le 2 a_{\max} M \|g\|_1\,{\bf1}_{\{\text{long run}\}}.
\]
For the component grouping the conditional estimate can be multiplied by \(|F|\) and then averaged; it gives a Ward-scaled error at most \(C R a_{\max} M^2\|g\|_1\mathbb E_{\rm actual}|F| e^{-cL}\) in the integrated response. For the label grouping the same bound with \(\|F\|_\infty\) follows from the outer tail (or use Cauchy–Schwarz with a halved exponent and \(\|F\|_2\)). Whenever the prefactors are polynomial in \(R\), \(L=K\log R\) with \(K\) sufficiently large makes either truncation cheaper than \(R^{-N}\) for any fixed \(N\).

Consequently the signed Ward estimate only has to distinguish cap contacts separated along a row by at most logarithmic lattice distance in the component grouping. A short component run can still carry a macroscopic magnetic mass and use long detours outside the row. What remains is cancellation of its signed \(b_{l-e}-b_{r+e}\) *weighted by that mass and by the buffered even probe*, not a bound on long contiguous cap runs.
