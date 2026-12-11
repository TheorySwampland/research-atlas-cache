# Source-weighted truncation on the actual signed components

The [thin-separator estimate](closed-collar-separator-transfer.md) works pair by pair but uses the deterministic absolute mass of the windows. There is a sharper, probabilistic budget if one deletes whole **occupied signed components**. The distinction matters: inside a component the original window sums include cancellations between different ports, and an arbitrary pair mask can destroy those cancellations.

## Exact signed mass and its exponential moment

Let \(\mathcal H=(\omega,B)\) denote the common tilted geometry of the [signed endpoint representation](closed-collar-signed-cluster-link.md). Given \(\mathcal H\), root each occupied component \(C\) and form the signed window masses \(a_C,b_C\) by summing each physical window with its sign relative to that root (sites with the wrong label contribute zero). Then \(F=\sum_C a_C\epsilon_C,\ G=\sum_C b_C\epsilon_C\), with independent unbiased signs. The root choice does not affect \(a_C b_C\). The signed Ward endpoint difference is \(2\mathbb E_*\sum_C a_C b_C\).

Define \(V_F=\sum_C a_C^2\) and \(V_G=\sum_C b_C^2\). Exactly \(V_F=\mathbb E[F^2\mid\mathcal H]\) and likewise for \(G\), in the physical plus endpoint. If \(F,G\) have sub-Gaussian proxies \(s_F^2,s_G^2\) in that law, i.e. \(\mathbb E e^{tF}\le e^{t^2s_F^2/2}\) and similarly for \(G\), then
\[
    \mathbb E_* e^{V_F/(4s_F^2)}\le \mathbb E e^{F^2/(4s_F^2)}\le\sqrt 2 .
\]
The first inequality is conditional Jensen; the second integrates the moment bound against a standard normal auxiliary variable. A window with zero proxy is discarded. In the physical ferromagnetic endpoint one may take \(s_F^2=\operatorname{Var}(F_{\rm abs})\), with all underlying physical coefficients replaced by their absolute values, and similarly for \(G\). To see this, bound each even moment by the corresponding moment with absolute coefficients using nonnegative spin correlations; odd moments vanish. For the absolute-coefficient window the third log-mgf derivative is nonpositive for \(t\ge0\) by GHS at nonnegative fields, and integration gives the proxy. The estimate does not apply GHS to the signed auxiliary graph.

Now even the absolute component sum \(Z=\sum_C|a_C b_C|\) satisfies
\[
    \mathbb E_* e^{Z/(4s_Fs_G)}\le\sqrt 2.
\]
In fact, component Cauchy–Schwarz gives \(Z/(s_Fs_G)\le (V_F/s_F^2+V_G/s_G^2)/2\); then use convexity of the exponential. All bounds are uniform in the finite reflected host whenever the physical window proxies are uniform.

## Budget for deleting components

For any \(\mathcal H\)-measurable component selector \(I_C\in[0,1]\), let \(W=\max\{I_C:a_C b_C\ne0\}\), zero for an empty set, and \(p=\mathbb E_*W\). For \(p>0\), Jensen under the probability density \(W/p\) gives
\[
    \mathbb E_*\left|\sum_C I_C a_C b_C\right|
    \le \mathbb E_*[W Z]\le 4s_Fs_G\,p\log(\sqrt2/p).
\]
The same bound holds for the sum of absolute selected component contributions. For an indicator selector, \(p\) is the probability that at least one selected component has nonzero signed mass in both windows. A selector can be chosen using geometry, cycle parity, magnetic coefficients and signed mass, without requiring the discarded set to be sign-symmetric under any spatial transformation. As a second budget, \(V_F(I)=\sum_C I_C a_C^2\) and \(V_G(I)=\sum_C I_C b_C^2\) give the direct bound \(\sqrt{\mathbb E_*V_F(I)\,\mathbb E_*V_G(I)}\) by Cauchy–Schwarz twice.

In particular the Ward factor costs \(O(Rs_Fs_G\,p\log(e/p))\) rather than \(O(R^4p/\chi_R)\) from deterministic absolute site masses, or \(O(Rs_Fs_G\sqrt p)\) from a second-moment exceptional-geometry estimate. With uniformly bounded proxies, a probability \(p=o((R\log R)^{-1})\) suffices. This is a bound on the common tilted **occupied** components. To apply it to a proposed geometric restriction, prove the corresponding probability or selected-variance estimate under that law. A small probability for an unweighted motif under the reference FK law does not supply it. Within a retained component, the mixed sign response must still be computed or controlled.
