# A wired depth envelope at the tilted endpoint

The [local star calculation](closed-collar-star-conditional-cancellation.md) identifies the exterior odd field that transmits a contrast. There is a nonperturbative bound on how much of that transmission can reach a deep odd window. Wire **only the odd cap contacts**, and keep the **actual tilted label law**. This avoids any comparison between tilted and reference label probabilities.

## Conditional odd transfer

In a finite folded host let \(A\) be the set of \(V\) labels and let \(W(A)\subseteq A\) consist of the \(V\) endpoints of all asymmetric terms under consideration. Thus \(W(A)\) is on the cap. The native \(V\) interactions on \(A\) are ferromagnetic. Every asymmetric term has one endpoint in \(W(A)\) and the other in the \(U\) domain. Condition on \(A\) and the spins \(\zeta\) at \(W(A)\). Now the remaining odd spins have the ordinary Ising law on their induced domain with boundary values \(\zeta\), independently of the even spin configuration. This remains true with arbitrary other cap contrasts as long as their \(V\) endpoints were included in \(W(A)\).

For \(G=\sum_y g_y V_y\) let
\[
  M(A)=\sum_{y\in A}|g_y|\,\phi_A^{W(A)}(y\leftrightarrow W(A)).
\]
Here \(\phi_A^{W(A)}\) is the native \(q=2\) FK law on \(A\) with \(W(A)\) wired, and connection to the wire means that an open native path reaches an actual vertex of \(W(A)\). Set \(M=0\) when \(W(A)=\varnothing\). Ferromagnetic boundary monotonicity sandwiches each conditional single-spin mean between its all-minus and all-plus values, and the latter equals the displayed connection probability. Hence for any square-integrable window \(F\) depending only on the even spins and labels,
\[
  |\langle FG\rangle_*|
    \le \mathbb E_*\!\left[|\mathbb E_*[F\mid A,\zeta]|\,M(A)\right]
    \le \|F\|_{2,*}\,\|M(A)\|_{2,*}.
\]
The outer expectation is in the actual tilted endpoint. If the two endpoints differ by changing **all** contrast signs, their label marginal is identical by flipping every odd sign; the signed difference is \(2\langle FG\rangle_+\). This formula controls the same comparison with a single \(M(A)\).

The corresponding native \(V\)-bond law conditional on the tilted labels is also dominated by \(\phi_A^{W(A)}\). Indeed given \(\zeta\), the expansion has weight \(2\) for each component missing \(W(A)\), weight \(1\) for each touching component, and zero weight for a component touching opposite prescribed signs. Given the other bonds, the probability of opening a remaining edge is zero for a forbidden join. Otherwise it is \(p/(2-p)\) if it merges two components with at least one unpinned, and \(p\) for a redundant edge or a join of two compatibly pinned components. In an upper configuration with all of \(W(A)\) wired the same conditional probability is no smaller. An ordered coupling of single-edge heat-bath updates on the finite graph proves domination for each \(\zeta\); averaging preserves it. This is a conditional domination on the **same** label set.

## A deterministic depth test

For fixed \(A\) and \(y\), suppose that \(k\) pairwise edge-disjoint sets of native bonds each separate \(y\) from \(W(A)\), and that each set contains at most \(m\) bonds. One may select the sets from the full label geometry but not from the FK bonds. If every bond has \(p_e\le p_{\max}<1\), then
\[
   \phi_A^{W(A)}(y\leftrightarrow W(A))
      \le [1-(1-p_{\max})^m]^k.
\]
Condition on all bonds outside a cut. Its chance to be entirely closed is at least \((1-p_{\max})^m\), by successively revealing its edges and using the single-edge upper bound \(p_{\max}\). Revealing the cuts one by one gives the product estimate; connection requires at least one open edge in every cut. Neither independence of cut crossings nor a comparison to the reference law is needed.

For instance, under a polynomial bound on \(\sum_y|g_y|\), \(k/\log R\to\infty\) cuts of fixed \(m\) for every source vertex on all but a superpolynomially small tilted-label event would make \(R\|M(A)\|_{2,*}=o(1)\). This is a sufficient test for suppressing a **residual** cap contrast, not a bound for the intended nonzero Ward signal. No suitable tilted-label estimate is known. In particular a path of length \(R\) alone need not encounter even one bounded cut, and the wired bound has discarded the tangential signs. Its immediate use is to discard odd transport through regions certified thin in the actual label geometry, while leaving the dense regions to the signed estimate.
