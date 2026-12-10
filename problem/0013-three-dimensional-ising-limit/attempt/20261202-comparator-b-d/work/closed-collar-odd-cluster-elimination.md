# Exact odd-cluster elimination on an asymmetric cap

At fixed native geometry, eliminate the odd cluster signs before comparing the actual asymmetric endpoints. This gives the signed interaction carried back to the even clusters, with an exact reduction when an odd cluster touches at most two distinct even clusters.

## Native edge odds

Use the [signed cap geometry](closed-collar-signed-cluster-link.md), and fix the label set and all native bonds but a bond \(e\) with FK parameter \(p\). If its endpoints already belong to the same native cluster, its odds remain \(p/(1-p)\). Otherwise let \(i,j\) be the two native clusters with \(e\) deleted. Opening \(e\) imposes equality of their two signs at cost \(\mathbb P_K(\tau_i=\tau_j)\), the probability in the full signed auxiliary spin law on the unmerged clusters. Thus the open odds are exactly
\[
    \frac{p}{2(1-p)}(1+C_{ij}),\qquad C_{ij}=\mathbb E_K[\tau_i\tau_j].
\]
These are the integrated odds for either reflected endpoint. The relative factor can have either sign of correction. For two equal oriented contrasts along \(U,V,U\) on one row, the common \(V\) cluster couples with opposite signs to the endpoints; a native detour with one missing edge can put the two \(U\) endpoints in the clusters \(i,j\). This gives \(C_{ij}=-\tanh^2(a)\) when these are the only two active links of magnitude \(a\). For two parallel contrasts from one \(U\) column to an adjacent, natively connected \(V\) column the two signs instead agree. Use the candidate native edge between the \(U\) sites to get \(C_{ij}=+\tanh^2(a)\). These are finite admissible label-and-bond motifs, so an unsigned bypass count does not give the direction of the conditional comparison.

## Elimination and induced interaction

On any fixed geometry write the grouped coefficient from even cluster \(i\) to odd cluster \(v\) as \(K_{iv}\). Integrating odd signs multiplies the uniform even sign law by
\[
    \prod_v \cosh h_v,\qquad h_v=\sum_i K_{iv}\tau_i.
\]
The remaining overall sign partition still reweights native geometry. In the mixed window numerator the readout of odd cluster \(v\) is \(\tanh h_v\) under this normalized even sign law, with its original spatial window mass. Thus the same reduction applies to both the response and the native odds (for odd-native odds interchange species).

* With one distinct even neighbor an odd cluster contributes a factor \(\cosh K_{iv}\) independent of the remaining signs. It changes the geometry weight but makes no sign interaction between even clusters. If the odd window hits it, its readout is exactly \(\tau_i\tanh K_{iv}\).
* With two distinct even neighbors the factor is a positive constant times \(\exp(J_{ij}^{(v)}\tau_i\tau_j)\), where
\[
    J_{ij}^{(v)}
    =\frac12\log\frac{\cosh(K_{iv}+K_{jv})}{\cosh(K_{iv}-K_{jv})}
    =\operatorname{arctanh}(\tanh K_{iv}\tanh K_{jv}).
\]
  Multiple such odd clusters contribute additively with their signs before any envelope. If all odd degrees are at most two, the conditional even sign law is exactly a zero-field pair Ising model with these summed signed exchanges.
* At any higher degree, freeze all even signs except the pair \(i,j\). Write \(h\) for the frozen part of \(h_v\), \(a=K_{iv}\), \(b=K_{jv}\). Its conditional pair coefficient is exactly
\[
    \frac14\int_{-a}^{a}\int_{-b}^{b}\operatorname{sech}^2(h+s+t)\,dt\,ds.
\]
  The rectangle comes from the mixed difference of \(\log\cosh\). With oriented integrals it has sign \(\operatorname{sgn}(ab)\) and magnitude at most \(|ab|\), uniformly in the other signs. Thus the conditional pair perturbation is a signed sum with nonnegative attenuation, not a fixed positive effective exchange.

On a tangential row, let \(u_i,v_j\) be the indicators of the cluster contacts there. The grouped \(K_{ij}\) sums \(a_x[u_i(x)v_j(x+1)-u_i(x+1)v_j(x)]\). Only ends of maximal contiguous intervals of \(i\) contribute. Accordingly \(\sum_j|K_{ij}|\le 2a_* I_i\) with \(I_i\) the number of intervals; for separate rows sum interval counts. On a uniform periodic row where only one cluster of each species is present, the signed sum telescopes to zero even if visits alternate at order \(R\) sites. Large contact mass alone therefore does not make a large induced interaction.

The exact pair reduction suggests testing how many multiply attached odd clusters occur *in components that carry the two window masses*, and how their signed induced exchanges add. Counting singly attached clusters as bypasses is unnecessary, but their geometry tilt cannot be dropped. Neither a bound on the relevant interval counts nor the requisite weighted signed estimate is proved here.
