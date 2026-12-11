# Signed Ward transfer through thin separators

The [articulation test](closed-collar-articulation-transfer.md) ignores a biconnected component unless a portal has small total coupling. A chain of wider separators inside a single biconnected component can also kill its contribution. The following is pointwise in the actual tilted geometry of the [signed endpoint model](closed-collar-signed-cluster-link.md). It uses the signed auxiliary pair interactions after parallel links have been added, with no averaging or comparison to the untilted geometry.

## One separator

Write the conditional signed graph as \(L,S,T\), with no edges from \(L\) to \(T\), where \(S\) is the retained separator and \(T\) is its future. For a configuration \(s\) on \(S\), the law on \(T\) is
\[
    \mu_s(t)\propto w(t)\exp H(s,t),\qquad H(s,t)=\sum_{i\in S,\,j\in T}K_{ij}s_it_j.
\]
Here \(w\) includes the entire future, not only the next strip. Put \(J(S,T)=\max_{s,t}|H(s,t)|\); row sums on \(S\) give an upper bound but are not required. Equivalently the maximum is over the incident vertices on either side, so a thin interface gives a finite sign table. For zero field and any bounded odd future readout \(g\),
\[
    |\mathbb E[g\mid s]|\le \tanh J(S,T)\,\|g\|_\infty .
\]
Indeed the zero-field future weight \(w\) is even. Pair \(t,-t\) in the numerator and denominator: the numerator is the sum with \(g(t)\sinh H(s,t)\), the denominator the sum with \(\cosh H(s,t)\). This proves the bound termwise and also shows that the resulting function of \(s\) is odd. Arbitrarily strong or signed future couplings cause no deterioration. For a single bridge the coefficient is sharp, with the sign carried by the transfer itself.

## Nesting and Ward normalization

Suppose disjoint ordered separators \(S_1,\ldots,S_m\) lie between source clusters \(u,v\). Let \(T_i\) be the vertices strictly on the \(v\) side of \(S_i\), so \(S_{i+1}\subset T_i\), and all vertices up through \(S_i\) lie on the past side of \(S_{i+1}\). The graph separation makes sequential conditioning exact: start from \(\tau_v\), condition at \(S_m\), and transmit the resulting odd function to \(S_{m-1}\) and so on. The previous bound gives
\[
    |\mathbb E_K[\tau_u\tau_v]|
    \le \prod_{i=1}^m \tanh J(S_i,T_i).
\]
The same transfer sends any bounded odd window supported beyond \(S_m\) to an odd function on \(S_1\), preserving its sign in the exact conditional calculation. Zero-strength cuts kill the correlation. All strengths here are in the grouped signed graph, not degrees in the native cluster graph. A positive two-rail ladder, with nonzero rungs, is biconnected; successive columns with two cross-edges of strength \(a\) have \(J=2|a|\), giving exponential attenuation in the number of columns even when the rungs are arbitrarily strong. An articulation-only decomposition gives no such chain inside that block.

For each pair assign a certificate \(b_{uv}\) equal to the best of the available deterministic product bounds from nested separators and [block transfer](closed-collar-articulation-transfer.md), with \(b_{uv}=1\) allowed if neither gives a bound. The sum of the absolute coefficients of either physical window is \(O(R^3/A_R)\), where \(A_R^2=R^3\chi_R\). Thus all pairs with \(b_{uv}\le R^{-5}\) can be removed from the Ward-scaled difference at a deterministic cost \(O((R\chi_R)^{-1})\), on every tilted geometry. In particular at most \(\lceil 5\log R/|\log\tanh J_0|\rceil\) certified cuts of strength at most \(J_0>0\) are needed to remove a route. This test also applies inside each block of a block-cut path before multiplying the block bounds. The low-attenuation class now requires bypassing this test as well as the articulation test. Its source-weighted signed contribution still has to be estimated in the tilted geometry; high local degree alone supplies no estimate for that remaining class.
