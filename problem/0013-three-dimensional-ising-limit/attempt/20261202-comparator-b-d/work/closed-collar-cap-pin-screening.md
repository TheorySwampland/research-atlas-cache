# Quadratic boundary screening of the symmetric pin term on a flat cap

On a flat cap, each added edge of the plus path can be paired with a reflected added edge of the minus path at bounded distance. The resulting mismatch of the scalar \(\frac{q_e(t)}{1+q_e(t)}\) is bounded by a **product of two** finite-box plus magnetizations of the original critical lattice. This saves an entire factor of the boundary influence compared to a comparison of arbitrary spin expectations. It does not estimate the conditional-covariance term.

## Compare through the same local free graph

Take a square of side \(cR\) in the strictly flat top-cap patch of the [cubical rewire](area-optimal-closed-collar.md), so the plus edges cross the plane from \(u=(i,j,0)\) to \(u+e_3+e_1\) and the minus edges from \(u\) to \(u+e_3-e_1\), up to exchanging the signs. As in the [common-deletion paths](closed-collar-monotone-precision-path.md), the unshifted crossings are deleted on this patch and one family of shifted crossings is added with coupling \(t\beta_c\); all other local bonds agree with the original lattice. Reflection of the \(e_1\) coordinate through \(u\) identifies the two local graphs and their paired source endpoints on a cubical window of radius \(d(u)\), for \(d(u)\) up to the distance of \(u\) to the edge of the chosen flat square minus a fixed bond-range margin.

Write \(q_{\rm loc}^{\rm free}\) for the common free two-point function in that window and \(q_{\rm loc}^{+}\) for the value with all sites in its outer fixed-width layer pinned plus. For either branch, the free full-host two-point function lies between these quantities. Indeed after restricting the FK graph, the outside creates a boundary partition and the extremal free and fully wired conditions bound the two-point connection. One may wire the whole outer layer, which contains every site attaching to the outside. This uses the FK comparison of two-point functions, not a comparison of the spin product under arbitrary deterministic mixed boundary spins.

For a fixed window, interpret its plus boundary as nonnegative fields on the interior. GHS implies that the connected two-point function at those fields is no larger than its zero-field value on the same free interior graph. The free two-point function on the entire window is at least that zero-field value by GKS. Consequently
\[
 0\le q_{\rm loc}^{+}-q_{\rm loc}^{\rm free}
 \le m_{\rm loc}^{+}(u)\,m_{\rm loc}^{+}(v).
\]
Each path graph is a subgraph with smaller positive couplings than its own endpoint, a permutation of the original nearest-neighbor model of displacement at most one. In the local plus problem use the same endpoint permutation on the window and keep its plus boundary. GKS in nonnegative fields then bounds its magnetizations by those on the permuted full endpoint graph with those plus pins; in original coordinates a free inner cube of radius \(d(u)-O(1)\) around either source has no pinned site. The maximum plus-boundary expectation in that cube bounds the larger-volume one by the ferromagnetic Markov property. Denote the central critical plus magnetization at radius \(\ell\) by \(m_\ell\), and set \(m_\ell=1\) for nonpositive \(\ell\). Thus for the two actual paths, uniformly in \(t\),
\[
 \left|\frac{q_{e,+}(t)}{1+q_{e,+}(t)}
       -\frac{q_{e,-}(t)}{1+q_{e,-}(t)}\right|
   \le m_{d(u)-O(1)}^2.
\]
The denominators are at least one, and the function \(q/(1+q)\) is 1-Lipschitz on the nonnegative half-line.

## Sum with the original magnetic weights

The [symmetric pin term](closed-collar-two-pin-transport.md) multiplies this coefficient by \((v_u+v_{v(e)})(w_u+w_{v(e)})\), where the original covariance images have magnitude at most \(M_R=C\chi_R/A_R\) and lattice gradient \(O(M_R/R)\). Paired outer endpoints are a bounded distance apart, so the mismatch of the weights adds at most \(O(M_R^2/R)\) per pair. Including the Ward factor \(R\) and counting \(O(R)\) inner sites per depth of the cap square gives the uniform bound on its signed scalar contribution
\[
 \big|S^{\mathrm{sym}}_{\mathrm{cap}}\big|
 \le C_{f,g}\left[\frac{\chi_R}{R}+\frac{\chi_R}{R^2}
        \left(1+\sum_{\ell=1}^{\lceil cR\rceil} m_\ell^2\right)\right],
 \qquad A_R^2=R^3\chi_R.
\]
The \(O(R)\) pairs without a comparison window in the last few rows are included in the constant term; no translation-invariance hypothesis is used for the intermediate couplings. This holds for the actual paths after free exhaustion and for either of the horizontal caps.

The first term \(\chi_R/R\) is the cost of shifting a single weight per pair: there are \(O(R^2)\) pairs and the Ward factor is \(R\). On a bulk cap subwindow the coefficient-mismatch cost separately is \(O(\chi_R m_{\lfloor c'R\rfloor-O(1)}^2/R)\); critical absence of spontaneous magnetization makes that cost \(o(\chi_R/R)\) without an exponent. Eliminating the weight-shift cost requires extra cancellation, as in the [complete periodic cap](closed-collar-periodic-pin-cancellation.md), whose degree balance is not automatic for a clipped patch. The folded diagonal portions and the signed pin-conditional covariance are separate from this estimate.
