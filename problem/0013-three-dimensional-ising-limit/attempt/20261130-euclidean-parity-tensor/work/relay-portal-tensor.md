# A two-leg tensor and the cost of connecting separated magnetic tables

The two magnetic tables in [the ordinary FK bridge estimate, Eqs. (1) and (11)][MPC] receive many visits from a common FK cluster with positive probability. In the remaining two-sided square-marginal regime, a single colored vacuum joins those same tables with probability at most \(b^{-1+o(1)}\) for two path tables, or \(R^{-1/2+o(1)}\) for the path and complete-root table. These bounds persist if the route can use any fixed number of actual neutral components of the original red current. A two-leg cycle tensor detects these routes even on graphs where the ordinary two-shore cycle quotient vanishes. The bounds below apply after conditioning on the positive-probability FK bridge as well.

## The physical table estimate

Work on a finite free subgraph \(\Gamma\) of the cubic lattice at \(\beta_c\). Sample independent red and blue original currents, each with its own pair of sources. Write \(S\) for the full positive-edge component of the red current containing its sources. Let \(A\subseteq S\) be a table selected from the red root and \(B\) a table of the blue record. The blue record may include its own independent vacuum. Selection can use both root records, including independent tie-breaking, while retaining the native law of the red current outside \(S\). Independently generate a single ordinary vacuum \(v\), either directly or from ordinary FK as below. Write \(K(x)=G_{\mathbb Z^3,\beta_c}(0,x)^2\), including \(K(0)=1\). All products and convolutions below are on the full lattice.

For \(m\ge1\) odd, consider routes from a specified \(a\in A\) to \(b\in B\) which use at most \(m\) connected pieces. The odd pieces lie in components of \(v\). The even pieces lie in actual neutral components of the red current outside \(S\). Trivial end pieces at a shared site are allowed. This records physical connections to the specified table sites. Transport to another red mark using the source component itself calls for a correspondingly enlarged table. Conditional on the two root records,
\[
 \Pr(\text{a route with at most }m\text{ pieces from }A\text{ to }B)
 \ \le\ \sum_{a\in A,\ b\in B}\ \sum_{j=1,3,\ldots,m} K^{*j}(b-a).
 \tag{PT1}
\]

For a single vacuum current on a free domain \(D\), add an independent vacuum on the same domain. The switching lemma gives the exact two-vacuum probability \(G_D(x,y)^2\) that their sum connects \(x,y\). Thus even the unrestricted single-vacuum probability is at most \(G_D(x,y)^2\le K(y-x)\). This includes \(x=y\). More generally, the chance that prescribed pairs \((x_i,y_i)\) connect in *pairwise different* components of this single vacuum is at most \(\prod_i K(y_i-x_i)\). Reveal the first component and its internal current. All crossing edges are zero, so the current on its complement is an ordinary independent vacuum there. Iterate the one-pair estimate on the success event, dropping restrictions and using free-domain monotonicity of the two-point function at each step. This component-exploration argument does not assume independence of overlapping connection tests.

Revealing \(S\) and its internal sourced current leaves an ordinary vacuum on \(\Gamma\setminus S\), by the same factorization of integer-current weights. The added \(v\) stays independent. Any route can be shortened by deleting returns to a component of either color. The resulting alternating chain uses distinct components within each color, starts and ends with vacuum pieces, and has odd length at most \(m\). If \(b\) is reached in the last red piece a terminal singleton vacuum piece can be attached. Equivalently take a shortest chain in the bipartite incidence graph of the two colors, with prescribed first and last vacuum components (isolated sites included). For fixed intermediate meeting sites, apply the distinct-component bound separately to the two independent colors. Summing over all meeting sites, permitting all lattice positions in the upper bound, proves (PT1). In particular one unrestricted neutral red component costs at most \(K+K*K*K\) per endpoint pair. No volume, diameter or multiplicity cutoff on that component enters the estimate.

On the two-sided slowly varying square-marginal branch used for the explicit powers in [MPC], \(K(x)\le C_\epsilon(1+|x|)^{-3+\epsilon}\) for every fixed \(\epsilon>0\). For \(s,t>0\), \(s+t<3\), convolution of the envelopes \((1+|x|)^{-3+s}\) and \((1+|x|)^{-3+t}\) is bounded by \(C_{s,t}(1+|x|)^{-3+s+t}\). Split the sum into the two balls of radius \(|x|/2\) at its endpoints and dyadic shells in the remainder. Iterating with \(j\epsilon<3\) gives, for each fixed \(j\),
\[
 K^{*j}(x)\le (1+|x|)^{-3+o(1)}\quad (|x|\to\infty).
 \tag{PT2}
\]
Here and below the power denotes an upper envelope. For a single piece the finite-domain kernel \(G_\Gamma(a,b)^2\) suffices directly on any scale with the stated cross-table upper bound.

For the two separated path tables of [MPC, Eq. (1)][MPC], there are \(O(b^2)\) pairs at distance at least \(c b\). For the asymmetric table of [MPC, Eq. (11)][MPC], the red table has \(O(R)\) sites, the independent blue table has mean size \(O(R^3h_R)\), \(h_R=R^{-3/2+o(1)}\), and the two are separated by \(cR\). Use (PT1) under the actual four-source sampling with the two native two-point weights, then take the finite-free exhaustion. On these respective regimes the result is
\[
 \begin{split}
 \Pr(\text{route on the two path tables})&\le b^{-1+o(1)},\\
 \Pr(\text{route on the path and complete-root table})&\le R^{-1/2+o(1)} .
 \end{split}
 \tag{PT3}
\]
The estimates hold for every fixed odd \(m\). A bridge event with ordinary probability at least \(\delta>0\) costs at most the further factor \(1/\delta\) upon conditioning. The proof uses the original tables determined before the independent FK sample. Taking the marked subsets subsequently selected by a common FK cluster can only reduce the physical event. For other critical branches, (PT1) remains valid with their own two-point function. These bounds place a cost specifically on retaining the same selected marks. The probability of touching the full paths or both full roots can be larger.

### A growing number of generations

Define the actual bubble sum and its upper envelope by
\[
 H(s)=\sum_{|x|\le 2s}K(x),\qquad
 \theta_b=\sup_{s\ge\sqrt b}\frac{\log(2+H(s))}{\log s}.
 \tag{PT3a}
\]
On the global square-marginal branch \(\theta_b\to0\), since each fixed \(\epsilon>0\) gives \(H(s)\le C_\epsilon s^\epsilon\). In a convolution between sites at distance at least \(cb\), choose a largest increment of a \(j\)-piece route. Its length is at least \(cb/j\). Put its length in a dyadic shell \([s,2s)\) and fix its index. All other increments have length at most \(2s\), and the two endpoints together with those increments determine the selected one. Thus, uniformly for \(|x|\ge cb\),
\[
 K^{*j}(x)\le j\sum_{s\text{ dyadic},\ s\ge cb/(2j)}
      \sup_{s\le |y|<2s}K(y)\, H(s)^{j-1}.
 \tag{PT3b}
\]
Take odd \(m=m(b)\le b^{o(1)}\). For \(j\le m\), every relevant \(s\) is at least \(\sqrt b\) for large \(b\), and the supremum in (PT3b) is bounded by \(s^{-3+o_b(1)}\) uniformly over such shells. If \((m-1)\theta_b\le1\), the dyadic sum is bounded by a constant times \((cb/(2j))^{-3+(j-1)\theta_b+o_b(1)}\). Summing over \(j\le m\) costs only \(b^{o(1)}\). Consequently for the two path tables the upper bound is
\[
 b^{-1+(m-1)\theta_b+o(1)},
 \qquad\text{and for the asymmetric tables it is}\qquad
 R^{-1/2+(m-1)\theta_R+o(1)} .
 \tag{PT3c}
\]
In particular any fixed margin \((m-1)\theta_b\le1-\delta\) excludes the two-path route with probability at most \(b^{-\delta+o(1)}\). For the asymmetric case the corresponding threshold is \((m-1)\theta_R\le1/2-\delta\). Choosing \(m\to\infty\) with \(m\theta_b=o(1)\) preserves both exponents in (PT3). Under the stronger envelope \(G(0,x)\le C(1+|x|)^{-3/2}\), one has \(H(s)\le C'\log(2+s)\). For \(m=O(\log b/\log\log b)\) the shells in (PT3b) start beyond \(b/(\log b)^2\) for large \(b\). On that range the supremum in (PT3a) is at most \((1+o(1))\log\log b/\log b\), and it suffices in the proof of (PT3c). Thus \(m\le c\log b/\log\log b\) still forces decay for every fixed \(c<1\) on two path tables or \(c<1/2\) on the asymmetric tables. This last numerical rate requires the strong envelope.

## Two parity legs through a connected set

Recover \(v\) from an independent ordinary free FK graph \(\omega\), uniform \(\eta\in\mathcal C(\omega)\), and the independent \(r=\tanh(\beta_c/2)\) completion on open bonds, as in [MPC, Eq. (3)][MPC]. Its support is \(\eta\cup J\), where \(J\) is the set of completed bonds. Contract \(J\) obtaining the multigraph \(G\), and use \(A,B\) also for the images of the chosen marks. The projected coloring is uniform on \(C=\mathcal C(G)\) by the equal-fiber lift along connected components of \(J\). The parity calculation does not wire the marks. Let
\[
 L_U=\mathcal C(G-U)^\perp\subset C^*,\qquad
 \nu(U,V)=\dim(L_U\cap L_V).
 \tag{PT4}
\]
The annihilator uses the cycle space embedded in \(C\). The functionals in \(L_U\) are generated by the physical incident-edge coordinates at \(U\). If a coloring has no component meeting both \(U\) and \(V\), it decomposes into cycles avoiding one or the other. Consequently a nonzero evaluation on \(L_U\cap L_V\) certifies a physical vacuum leg. An overlap of the sets after the actual contraction already supplies a leg with certainty.

Suppose \(A,B\) are disjoint in \(G\) with \(\nu(A,B)=0\). Evaluation of the uniform coloring on \(L_A,L_B\) gives independent uniform \(X\in L_A^*,Y\in L_B^*\), by surjectivity onto the dual of their direct sum. Choose a list of sets \(D\) from the observed geometry, before revealing \(\eta\). Each can be a single vertex of \(G\), or the image of a *single actual connected neutral component* of the original red current. Define
\[
 E_D=L_A\cap L_D,\qquad F_D=L_B\cap L_D,\qquad
 W=\sum_D E_D\otimes F_D\ \subseteq L_A\otimes L_B.
 \tag{PT5}
\]
For a vertex \(D\), two certified legs through that vertex meet in the same physical vacuum component, after lifting through \(J\). For an original neutral component they can hit different vertices of its image. Lift the two legs at their endpoints through \(J\) to sites of the original component, then join those sites using its actual positive red bonds. No identification created solely by the parity test enters this route. If \(D\) meets a shore already, the corresponding leg can be paid with certainty instead of the sufficient rank test below. Sets connected only after alternating arbitrarily many red components with completion bonds have no such fixed-generation guarantee.

The event that both rank tests succeed for at least one \(D\) has conditional probability exactly
\[
 p_{\rm test}=1-E_X\,2^{-\dim (X\otimes1)W} .
 \tag{PT6}
\]
Indeed \((X\otimes Y)|_W\ne0\) is equivalent to such a pair of successes. Conditional on \(X\), failure is precisely annihilation by \(Y\) of the indicated subspace. A single nonzero tensor product in (PT5) gives probability at least \(1/4\). A tensor in \(W\) of matrix rank \(s\) gives at least \((1-2^{-s})/2\). If \(k\) portals admit vectors \(e_i\in E_{D_i}, f_i\in F_{D_i}\) which are separately linearly independent on the two sides, independence of the corresponding pairs gives \(p_{\rm test}\ge1-(3/4)^k\). Two simple cycles sharing just one articulation vertex illustrate the first case. Taking one mark in each cycle away from the articulation gives \(\nu(A,B)=0\), yet a uniform even coloring connects the two marks with probability exactly \(1/4\).

In the physical experiment of [MPC, Eq. (10)][MPC], with \(A\) any part of the original red root and \(B\) any part of the independent complete blue root, a successful neutral-component test is included in \(A_4\cap K_2\ne\varnothing\). The four generations are the red source root, its vacuum neighbors, their original red neighbors, and the ensuing vacuum neighbors. Hence the expected test probability on the zero-rank reports is at most \(8p\) at fixed source sites, with \(p\) the joining probability of the two original currents. In particular the probability of those reports having \(W\ne0\) is at most \(32p\). For the separated thin tables the unconditional bound is stronger on the square-marginal branch: (PT3) with \(m=3\) bounds the expected test there even without assuming vanishing fourth deficit. The same estimate up to a factor four bounds the chance that \(W\ne0\), and with \(m=1\) it bounds the direct positive-rank probability up to a factor two. These estimates include the full catalogue of observed eligible portals.

A positive contribution from this tensor on full source records would require genuine mass on closer or richer parts of the roots, or an estimate at growing generation count beyond (PT1)–(PT3). The prescribed separated FK contact tables alone cannot establish that contribution. A uniform lower bound for the three-dimensional Binder deficit remains open in this attempt.

[MPC]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/magnetic-path-connector.md
