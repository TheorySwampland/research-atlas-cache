# Conditional mixing after signed cap decimation

The [odd-cluster elimination](closed-collar-odd-cluster-elimination.md) permits a correlation bound that preserves exact cancellation between degree-two contacts. It is a test on the actual tilted geometry, not on the reference geometry averaged first.

## Bound at fixed geometry

Let \(J^{(2)}_{ij}\) be the signed sum of the induced pair exchanges from odd clusters with two even neighbors. For odd clusters \(v\) with at least three neighbors put
\[
    E_{ij}=\sum_v \operatorname{arctanh}\big(\tanh|K_{iv}|\tanh|K_{jv}|\big).
\]
The absolute frozen pair exchange from a single such cluster is bounded by its value in magnitude at zero frozen field. Indeed, the mixed rectangle formula averages \(\operatorname{sech}^2\) over the sum of two centered intervals; convolution with their indicators preserves evenness and monotonic decrease on the positive half-line. This last fact follows by decomposing even decreasing functions into centered interval indicators and observing that intersection length decreases with the distance of the interval centers. At zero field the rectangle gives precisely the two-contact expression in the definition of \(E\).

If only even sign \(j\) changes, the change of the conditional field at even sign \(i\) is bounded by \(2(|J^{(2)}_{ij}|+E_{ij})\) by the two-sign conditional law. The maximum change in the Bernoulli probability of a positive sign for this field difference is
\[
    D_{ij}:=\tanh(|J^{(2)}_{ij}|+E_{ij}),\qquad D_{ii}=0.
\]
Degree-one factors create no influence, and the absolute value of the degree-two term is taken only after summing its signs.

On a component where \(\rho(D)<1\), compare the two even laws with sign \(i\) fixed at \(+1\) and \(-1\) by a stationary coupling of random-scan single-site updates using the same uniform numbers. This coupling exists by finiteness, and both marginals have the required conditional laws by irreducibility. The disagreement vector satisfies \(d_i=1\) and \(d_k\le\sum_j D_{kj}d_j\) for \(k\ne i\), by stationarity and changing the discrepant signs one at a time. Consequently \(d\le (I-D)^{-1}e_i\). The readout \(\tanh h_v\) changes by at most \(2\tanh|K_{jv}|\) on a flip at \(j\), by maximizing the difference over its central field. The even law is globally flip invariant, so the mixed correlation is half the difference of readout expectations between the two conditioned laws. This proves
\[
    |C_{iv}|\le
    \sum_j \tanh|K_{jv}|[(I-D)^{-1}]_{ji}.
\]
Use only components that can connect the magnetic probes; an unrelated component needs no test. The bound can improve strictly over the absolute auxiliary walk sum: two odd clusters with degree two and opposite equal induced exchanges on the same even pair give a zero entry of \(D\), although both absolute two-step weights are positive.

## Required tilted-geometry estimate

Write \(F_i,G_v\) for the window masses in native clusters, and let \(S\) be the good-geometry event on which the chosen probe components satisfy the mixing test. The first term to estimate is the sum of the above kernel against \(|F_iG_v|\), averaged only on \(S\) under the tilted native marginal. The exceptional part is \(2\mathbb E_*[{\bf1}_{S^c}\mathbb E_K(Y\mid\omega)]\), before Ward normalization. On a fixed-width ribbon at sufficiently small fixed strength, the physical add-only comparison applies to the entire endpoint: the absolute-window variance increase is \(O(N\chi_R/R^3)=O(1)\) and the fourth moments remain bounded by the zero-field Wick upper bound. Thus \(\|Y\|_2=O(1)\) in the actual endpoint and the exceptional part has absolute value at most \(C\,\mathbb P_*(S^c)^{1/2}\). After multiplying by \(R\), a sufficient exceptional bound is \(o(R^{-2})\) on that probability, or a directly weighted version. This is a sufficient test, not a claimed failure rate. The good-geometry bound has also dropped the path signs. If it misses the Ward scale, one must retain signed propagation after decimation rather than increase the number of unweighted geometry estimates.
