# A split FK lower bound for the surviving deletion response

The non-Gaussianity route through genuine current-component deletion needs a positive decrement on **surviving** magnetic pairs. For each deterministic deletion record, there is a lower bound using **two independent free FK samples on actual subgraphs**, with no change of weights on either sample. The statistic is the cross mass of survivor clusters merged through the deleted set. A complementary exact two-attachment calculation explains why deleted mass or length alone is insufficient.

## A recordwise lower bound with two independent subgraphs

Start in a finite free original graph \(\Lambda\), with original critical couplings, and fix \(D\subset\Lambda\). Call \(E_s\) the edges with both endpoints outside \(D\), and \(E_d=E\setminus E_s\). For the second edge set keep its actual survivor attachment vertices as labeled vertices, but give it no \(E_s\) edges. Let \(\omega_s,\omega_d\) be independent **free** random-cluster samples (\(q=2\)) on these two graphs at the original edge parameters. Define \(\pi(\omega_d)\) by the connectivity of the survivor attachment vertices through its open edges. For any \(x,y\notin D\),
\[
 G_\Lambda(x,y)-G_{\Lambda\setminus D}(x,y)\ \ge\
 \mathbb P_{\omega_s,\omega_d}
   \big(x\not\leftrightarrow y\text{ in }\omega_s,\
         x\leftrightarrow y\text{ in }\omega_s\vee\pi(\omega_d)\big).
 \tag{1}
\]
To prove it, first condition the **original** FK law on its \(E_d\) configuration. Its remaining law is FK on \(E_s\) with boundary partition \(\pi\). It stochastically dominates the free \(E_s\) law: the conditional edge probabilities are \(p_e\) if its endpoints are already joined and \(p_e/[p_e+q(1-p_e)]\) otherwise, and addition of wiring only raises them. In the conditioned original graph the connectivity observable is \(1_{x\leftrightarrow_{\pi}y}\), increasing in survivor edges. Thus its expectation minus the original free survivor expectation is at least the probability of the event on the right with the **original** marginal partition. Now condition the original law the other way, on \(E_s\). Its \(E_d\) law is wired by those survivor edges and dominates free \(E_d\). The displayed gain for a fixed free survivor sample is increasing in the partition (its first condition is independent of the partition), so replacing the marginal by an independent free \(E_d\) sample yields the lower bound. This proof uses the exact \(q=2\) equality between connectivity and zero-field Ising correlations. No claim is made that the original restrictions are independent.

For nonnegative weights \(f,g\) on surviving sites, let \(F_C,G_C\) be their respective total masses in a free survivor cluster \(C\). Adding \(\pi(\omega_d)\) groups those clusters into merging classes \(J\). The right side of (1) summed with weights \(f_xg_y\) is exactly the expectation of
\[
 \sum_J \sum_{\substack{C,C'\in J\\C\ne C'}} F_C G_{C'}.
 \tag{2}
\]
In particular a class which joins two distinct free survivor clusters carrying \(F_C\ge \lambda A_R\) and \(G_{C'}\ge \lambda A_R\) pays a constant normalized decrement whenever this happens with probability bounded below in the independent split samples. The more flexible target is just a lower bound on the mean (2); no choice of gateways or a single privileged pair is required. Here \(A_R^2=R^3\chi_R\). Both source endpoints survive by construction.

The proof applies deterministically to every \(D\). It can therefore be evaluated on the original marked current law used earlier: conditional on each record use fresh FK samples with exactly that geometry, then average the inequality. The outer current law is not replaced by an independent site deletion. On the eligible Gaussian branch where the [genuine-deletion comparison](gaussian-deletion-comparison.md) and the survivor decrement condition apply, (1) makes positive-order merging of survivor mass in this split experiment a sufficient witness against survival transparency. Finite-volume statements are uniform; for fixed finite \(D\) and probe support one can also exhaust the free box by monotonicity of the free connectivity functions. A moving or infinite \(D\) requires matching the earlier exhaustion or window convention, not an exchange of these limits.

## A sparse-decoration obstruction and an exact upper estimate

If each connected component of \(D\) has at most one distinct survivor attachment, then \(G_\Lambda=G_{\Lambda\setminus D}\) on survivors **exactly**, irrespective of the mass or diameter of \(D\). Summing out each component produces a factor independent of the sole attachment spin by spin-flip symmetry. In the split representation all port partitions are discrete, confirming that no pair is gained.

If every component has at most two distinct attachments \(u_C,v_C\), its partial partition function depends on those two spins and is proportional to \(e^{J_C\sigma_{u_C}\sigma_{v_C}}\), with
\[
 \tanh J_C
   =\langle \sigma_{u_C}\sigma_{v_C}\rangle_{\Gamma_C,\mathrm{free}} .
\]
Here \(\Gamma_C\) consists only of that component and its incident edges to the two vertices. This identity follows by first summing the interior spins, and then summing the two unbiased attachment spins to calculate their correlation. Griffiths positivity gives \(J_C\ge0\). Multiple components multiply these factors; repeated attachment pairs simply add their couplings.

Interpolate the added couplings from zero to the \(J_C\)'s on the survivor graph. The derivative of \(G(x,y)\) per added bond is nonnegative and is bounded by the two cross contractions by the Lebowitz inequality. Monotonicity bounds those cross correlations by the original full correlations. For fixed bounded source weights supported in the physical window, their row sums against any attachment are \(O(\chi_R)\) when the attachment is in a fixed larger physical window (or whenever this row bound is available). Thus in that geometry
\[
 0\le A_R^{-2}\sum_{x,y\notin D} f_x g_y
        [G_\Lambda(x,y)-G_{\Lambda\setminus D}(x,y)]
   \le C_{f,g}\frac{\chi_R}{R^3}\sum_C J_C .
 \tag{3}
\]
Single-attachment components contribute zero. If a two-attachment component is just a path of length \(\ell\) between the attachments, with possible dangling trees, then \(J_C=\operatorname{arctanh}((\tanh\beta_c)^\ell)\). A very large deletion made of components with one attachment, or with sparse long two-attachment paths and small total \(J_C\), can therefore be transparent to the survivors before any Gaussian limit.

The missing original-model input is quantitative information about multi-attachment contact of the **actual** current record, strong enough for the summed merge mass (2) on a set of bounded record mass and non-negligible law. The lower bound is conservative: true FK exterior wiring can increase the \(E_d\) connectivity substantially beyond its free value. Failure of the split test does not prove transparency; success would supply a positive original susceptibility decrement without detecting deleted spins themselves.
