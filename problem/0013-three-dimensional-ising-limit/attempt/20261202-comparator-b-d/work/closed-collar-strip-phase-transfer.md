# Signed phase transfer around a closed cap

An open-chain cut test can fail on a ring because a single transverse cut does not separate the windows. The [positive gate test](closed-collar-signed-cut-gates.md) also discards the signs of the surviving connections. Keep instead one explicit spin-flip phase per strip. This gives a signed two-route formula, including exact cancellation between opposite routes.

## Conditional strip phases

Fix the native geometry \(\omega\) of the [exact endpoint](closed-collar-signed-cluster-link.md). Partition its vertices into strips, chosen as a function of \(\omega\), whose quotient graph is a path or a cycle. There may be arbitrarily many signed links across each adjacent interface, but no jumps between nonadjacent strips. Native clusters are indivisible in making this partition. Assume each window is supported in one strip and the two strips are distinct.

Within strip \(i\), fix a root vertex and write \(\tau_x=\epsilon_i\eta_x\), with \(\eta_{\rm root}=1\). Conditional on \((\omega,\eta)\), terms within a strip do not depend on \(\epsilon\); the interstrip model is the zero-field signed Ising model with one spin per strip, with interaction
\[
    h_{ij}(\eta)=\sum_{x\in i,y\in j}K_{xy}\eta_x\eta_y .
\]
In particular internal energies and even correlations between strip profiles remain in the law of \(\eta\). The two windows are \(F=\epsilon_i f(\eta)\), \(G=\epsilon_j g(\eta)\). Their conditional product is \(f g\) times the phase correlation. The sign of \(f g\) changes compatibly with a change of representative, so this formula is independent of the roots. In particular \(|f g|=|FG|\), with its physical moment bounds unchanged.

For a path quotient the exact phase correlation is \(X=\prod_{\text{path}}\tanh h_{kl}\). For a cycle quotient let \(X,Y\) be those signed products along the two complementary arcs between the source strips. The exact phase correlation is
\[
    T=\frac{X+Y}{1+XY}.
\]
Expand each bond as \(\cosh h(1+\epsilon_k\epsilon_l\tanh h)\) and sum over the phases. In the denominator only the empty graph and the whole cycle have even boundary; in the numerator only the two arcs have boundary \(\{i,j\}\). This also accounts for negative products. For finite couplings \(1+XY>0\).

## Ward budget and cancellation

For \(XY\ge0\), \(|T|\le |X|+|Y|\). For opposite signs, writing \(|X|=a\ge b=|Y|\), one has \(|T|=(a-b)/(1-ab)\le a\) because \(b\ge a^2 b\). In particular comparable opposite products cannot be estimated by discarding signs if the intended gain is cancellation: if \(X=-Y\), the conditional mixed response is identically zero, even with order-one transfers along each arc. More quantitatively, on an orbit event where one arc has magnitude at most \(1-\delta\) and \(|X+Y|\le \zeta\), the mixed transfer is at most \(\zeta/\delta\). Near an antiperiodic ring with both magnitudes close to one, the denominator must be kept.

For any orbit-measurable event \(D\) on which \(|T|\le b_R\), its Ward-scaled signed response is bounded by
\[
    2R b_R\mathbb E|FG|\le 2R b_R s_Fs_G
\]
under the physical [window variance proxies](closed-collar-component-truncation.md). The same estimate applies on a path. Thus if both arcs each have at least \(m\) interfaces obeying \(|h|\le J_0\), their contribution is \(O(Rs_Fs_G(\tanh J_0)^m)\), without a site-count factor or a rare-event logarithm. The bound also holds on events imposing a small **realized** \(h\) rather than the worst-case signed cut norm. On any remaining orbit event of probability \(p\), \(|T|\le1\) and the physical product has exponential moments at scale \(s_Fs_G\), so its contribution is \(O(Rs_Fs_G\,p\log(e/p))\). This follows by applying the same conditional Jensen argument as for whole-component truncation to \(|FG|\le(s_Fs_G/2)(F^2/s_F^2+G^2/s_G^2)\).

The useful structural test on a candidate cap decomposition is now whether native clusters permit a quotient with two attenuating arcs, or two signed arcs whose mismatch is Ward-small. This accounts for the second route without requiring any single interface to disconnect a closed cap. The existence of such a decomposition with sufficient tilted magnetic weight is not established; in particular a native cluster meeting macroscopically distant strips cannot be split for this argument.
