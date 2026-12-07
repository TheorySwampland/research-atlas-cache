# Positive association for the actual displacement disagreement clusters

For the free-sided Ising column of width \(W\), let \(D_W\) be the same-sign displacement in [(1), (9)](../../20261207-gap-audit/work/positive-cylinder-displacement.md). Work with exactly the two independent columns in (9): the short column has hard plus caps at \(\pm W\); the long one has hard plus caps at \(\pm2W\), and they have the same free transverse sides. Draw the embedded disagreement bonds at \(1-e^{-4\beta_c}\). Use physical bonds in the core only, not edges introduced by boundary wiring. The resulting random graph, counting both its active disagreement sites and its physical open edges, is **positively associated**. The two columns need not have equal lengths.

If \(S\) is any deterministic vertex cut separating the two short caps (either cap itself is also allowed), let
\[
 b_W(S)=\sum_{x\in S}\mathbb P\bigl(
  x \text{ belongs to a physical disagreement cluster touching both short caps}
 \bigr).
\]
Then
\[
            D_W\le
            \sum_{x\in S}-\log\!\left(1-\mathbb P(x\text{ in such a cluster})\right)
            \le 2\log 2\,b_W(S).                                      \tag{1}
\]
Thus a bounded log-scale average of \(\sqrt{b_{2^j}(S_j)}\) on any deterministic cuts is sufficient for the displacement criterion. On the short cap, \(b_W(S)\) counts each successful root just once, even when its cluster meets many sites on the opposite cap. Unlike a union bound the result works with any finite constant, not only \(b_W(S)<1\). It tests the original mixed-length replica law, without replacing the long-column law by that of an equally pinned core.

## Proof

Use a common long host \(V\), with actual outer caps \(O\). Independently sample two copies \(\sigma,\tau\) with both outer caps plus and additionally pin \(\sigma\) on the two inner caps \(I\) (and not \(\tau\)). By the Markov property the core of \(\sigma\) is the desired short column. This introduces no change of law on the core joint sample. Write \(A=\{x:\sigma_x\ne\tau_x\}\subset V\setminus O\). With \(s=\sigma\), every edge within \(A\) or within \(V\setminus A\) contributes \(2\beta_c s_xs_y\); edges crossing the two sets contribute zero. The constraints on \(s\) at sites of \(O\cup I\) are all plus. Thus the unnormalized law of \(A\) is, up to a constant,
\[
     Z(A)Z(V\setminus A),                                              \tag{2}
\]
where \(Z(U)\) is the normalized spin trace on the induced graph \(U\), with coupling \(2\beta_c\) and all sites of \(U\cap(O\cup I)\) pinned plus. The normalization uses uniform probability traces over each unpinned spin; across the two factors all unconstrained \(s\) spins are included once.

\(U\mapsto\log Z(U)\) is supermodular. For \(U\subset U'\), \(x\notin U'\), use a common host with unused vertices isolated. Switch on the edges from \(x\) into \(U\), one at a time, both in the smaller and the larger graphs. In each step the derivative of the log trace is the edge spin product expectation. GKS makes it greater in the larger graph. The extra edges to \(U'\setminus U\) have nonnegative derivative as well. Pinned vertices cause no issue: fix them throughout, or take a limit of common positive fields. Isolated spins and isolated pinned sites contribute \(1\) to the normalized traces. These ordered increments are the supermodular inequality. Site complement preserves supermodularity, so (2) obeys the FKG lattice condition on \(V\setminus O\).

Given \(A\), the Edwards–Sokal bonds on \(A\) have the random-cluster law with \(q=2\) and the vertices \(A\cap I\) wired for the probability weights (all those spins are pinned plus). The wired vertices are not declared connected by a physical path. Restoring more disagreement sites from a larger set only adds vertices and couplings, including wiring to the same single boundary class for new sites of \(I\). Use monotonicity on a common graph with inactive edges having zero parameters and a single wired vertex, by taking the coupling to each pinned site to infinity. Consequently expectations of increasing functions of the active sites and open physical edges are increasing in \(A\). The conditional random-cluster law has positive association. Apply conditional covariance decomposition, then positive association of \(A\), to get positive association of the joint graph. Its restriction to the core still has positive association. The argument applies also with \(W,2W\) replaced by any short and long half-length \(n<m\) at the same width.

Write \(E_x\) for the increasing event counted in \(b_W(S)\). There is no spanning cluster precisely on \(\bigcap_{x\in S}E_x^c\). Positive association for decreasing events gives the product lower bound for this intersection. For every core site \(x\) the underlying short and long spins are independent, and their magnetizations \(m_\sigma(x),m_\tau(x)\) are nonnegative. Hence
\[
            \mathbb P(E_x)\le \mathbb P(x\in A)
              =\tfrac12(1-m_\sigma(x)m_\tau(x))\le\tfrac12 .
\]
Use \(-\log(1-p)\le 2\log 2\,p\) for \(0\le p\le \tfrac12\), and the exact no-through identity \(\mathbb P(\bigcap E_x^c)=e^{-D_W}\), to conclude (1).

## What's left

For the short cap \(S\), the needed new estimate is a log-scale bound on the annealed sum of *one-to-opposite-cap* probabilities. At a middle slice the alternative sum reads roots which reach **both** caps, not two independent one-arm probabilities; positive association does not give an upper product bound. A bounded number of spanning components is also not enough by (1) if each component enters the cut at arbitrarily many sites. These restrictions matter in the original mixed-length law. In particular the observed high no-through frequencies at small widths cannot provide the missing mass bound. No non-Gaussian tangent is asserted here.
