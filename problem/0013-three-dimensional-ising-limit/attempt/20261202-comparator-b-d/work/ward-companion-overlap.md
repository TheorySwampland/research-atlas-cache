# Anneal the pinned Ward contrast back to the native Ising measure

The [complete two-pin companion difference](ward-companion-two-pin.md) uses the optional Ising law on each fixed odd quotient. The spin part can in fact be averaged over the odd record **exactly**. It is a signed difference of two products, each a four-point function times a two-point function, on the original lattice with only the queried edge deleted. The local parity correction can likewise be evaluated using a second one-edge deletion. Thus the outside geometry of the quotient need not be estimated first.

## Two-replica cavity identity

Write \(G\) for the original finite free host, \(e=uv\), \(H=G-e\), \(A=\{y,z\}\triangle\{u,v\}\), \(Z_J\) for the full spin partition function on a graph \(J\), and \(s=\sinh(2\beta_c)\). Take two independent original-temperature Ising replicas \(\sigma,\widetilde\sigma\) on \(H\), and write \(\tau_x=\sigma_x\widetilde\sigma_x\) for their overlap. In the double-current law of sources \((yz,\varnothing)\), let \(\mathcal B_e\) be the occupied magnetic bridge event. Let \(M_e(w)\) be the pinned mean \(m(w)\) of the preceding note, considered as a function of the total odd record when that record admits \(\mathcal B_e\). Then
\[
 \langle\sigma_y\sigma_z\rangle_G\,
 E_G^{yz,\varnothing}[\mathbf1_{\mathcal B_e}M_e(w)]
 =s\left(\frac{Z_H}{Z_G}\right)^2
   E_{H\otimes H}\!\left[\sigma_A\mathbf1_{\{\tau_u\ne\tau_v\}}\tau_u\tau_w\right].
 \tag{1}
\]
The same identity without \(M_e(w)\) on the left uses no \(\tau_u\tau_w\) on the right.

Here is the counting with all factors included. Given total current edge multiplicities \(m_b\) and occupied graph \(S\), summing the allocations between the two currents yields \(2^{\sum_b m_b-|V|+k(S)}\) times the base weight \(\prod_b\beta_c^{m_b}/m_b!\), on supported records. For each occupied edge either prescribed allocation parity has binomial count \(2^{m_b-1}\). The admissible red parity choices form an affine cycle space of size \(2^{|S|-|V|+k(S)}\) provided \(y,z\) are joined, as they are for the prescribed total boundary. This gives the stated factor. Summing edge magnitudes at fixed total odd set gives weight \(s\) on forced odd edges and \(\cosh(2\beta_c)-1\) on occupied even edges, with \(2^{k(S)}\) now counting cluster colorings.

On \(\mathcal B_e\), \(e\) is odd. After its deletion the two endpoint components are distinct. Their cluster count is greater by one than in \(S\), so the weight in \(S\) equals the number of cavity colorings with **opposite** endpoint colors, both orientations allowed. There is no additional factor of two. Conversely any occupied cavity graph contributing with these opposite colors and a parity set of boundary \(A\) has one magnetic source in each endpoint component, by parity (with coincident labels interpreted by symmetric difference). Restoring \(e\) gives precisely the original magnetic bridge. In cavity colors the conditional insertion \(\tau_u\tau_w\) gives the normalized sign relative to the anchor, which integrates to \(M_e(w)\) on a fixed odd record and bridge event.

Finally in the two-replica cavity partition, change variables to \((\sigma,\tau)\). The energy on each edge is \(\beta_c\sigma_i\sigma_j(1+\tau_i\tau_j)\). On an equal-color edge its expansion is \(\cosh(2\beta_c)+s\,\sigma_i\sigma_j\), and on an unequal-color edge it is one. The equal-color constant is exactly the sum of the absent and positive-even weights. With insertion \(\sigma_A\), summing \(\sigma\) imposes the required cavity total parity. The factors are \(Z_H^2\) for normalization and \(Z_G^{-2}\) for the original normalized currents times the displayed magnetic covariance, yielding (1). With no other edges and \(y=u,z=v\), the identity for the bridge probability reduces to \(\tanh\beta_c=s/(2\cosh^2\beta_c)\).

## Explicit signed pair test

Expand \(\mathbf1_{\{\tau_u\ne\tau_v\}}=(1-\tau_u\tau_v)/2\) in (1). The right side equals
\[
 \frac{s}{2}\left(\frac{Z_H}{Z_G}\right)^2
 \left[
  \langle\sigma_y\sigma_z\sigma_v\sigma_w\rangle_H\,
  \langle\sigma_u\sigma_w\rangle_H
 -
  \langle\sigma_y\sigma_z\sigma_u\sigma_w\rangle_H\,
  \langle\sigma_v\sigma_w\rangle_H
 \right].
 \tag{2}
\]
For the local parity contribution of a distinct companion \(f=uw\), select records with \(\omega_f=1\) before summing (1). Their cavity colorings necessarily satisfy \(\tau_u=\tau_w\); removing \(f\) as well contributes one extra \(s\) and toggles the first replica insertion by \(\{u,w\}\). In particular
\[
 \langle\sigma_y\sigma_z\rangle_G\,
 P_G^{yz,\varnothing}(\mathcal B_e,\omega_f=1)
 =s^2\left(\frac{Z_{H-f}}{Z_G}\right)^2
 E_{(H-f)\otimes(H-f)}
 \!\left[\sigma_{A\triangle\{u,w\}}
       \mathbf1_{\{\tau_u\ne\tau_v,\ \tau_u=\tau_w\}}\right].
 \tag{3}
\]
The equality-color indicator in (3) is needed even though the physical edge \(f\) is absent in that expectation.

For the centered Ward query use \(-\lambda\) times the difference of (2) at the two leaves, plus \(-c^{-1}\) times the difference of (3), and multiply by the original orientation sign. Both pieces now use actual original-temperature cavity correlations, not a fitted model. All disconnected thermal pairings in the square bracket of (2) cancel identically, so its two four-point factors may instead be read as connected covariances \(\operatorname{Cov}_H(\sigma_y\sigma_z,\sigma_v\sigma_w)\) and \(\operatorname{Cov}_H(\sigma_y\sigma_z,\sigma_u\sigma_w)\). This opens the finite-cavity derivative estimates and makes comparison to a definite fixed-pair Ward target possible. It does not yet connect the signed sum to the projected nonlinear separator share: the two cavity terms and parity contribution must be estimated together in the same physical cut and source geometry.
