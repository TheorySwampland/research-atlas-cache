# Collective cubic transmission on the exterior FK graph

The [isolated cubic estimate](closed-collar-cubic-exterior-pairing.md) does not telescope cleanly across other sign-changing insertions. There is an exact simultaneous representation if the common even interactions after the patch traces are pairwise ferromagnetic. In this representation an acyclic exterior incidence graph forces a cubic transmission to use two incoming magnetizations; one cycle can remove that requirement.

## A common FK geometry at both endpoints

For a positive three-port trace \(W_+(s)\) with \(W_-(s)=W_+(-s)\), the even part of \(\log W_+\) is a constant plus three pair couplings. Its odd part consists of three single-port fields and one cubic term. Assume the sum of all even pair couplings and the remaining native couplings is nonnegative. Define the zero-field FK law of this common even Ising model. At fixed FK bonds, each spin equals the sign of its cluster. A cubic monomial reduces to a single-cluster sign if any pair of its ports are in the same cluster; otherwise it remains cubic on three distinct cluster signs. Add all contributions to the same single cluster into \(H_v\) and group repeated triples into \(K_e\). The remaining conditional sign law at the two endpoints has weights
\[
   \exp\!\left(\pm\left[\sum_v H_vs_v+\sum_e K_e\prod_{v\in e}s_v\right]\right).
\]
The two endpoint partition factors on each FK graph agree by global spin flip. Thus the conditional geometry must be averaged with the actual common tilt by that factor, not with the reference FK marginal. In particular the single-cluster fields must include both genuine linear coefficients of the log trace and cubic terms reduced by coalescence.

## An acyclic source estimate

Suppose the incidence bipartite graph (clusters versus surviving triples) is a forest. On a directed branch, write \(m_{u\to e}\) for the cavity mean of the cluster sign with triple \(e\) cut, under the plus endpoint. Summation of the two independent child branches \(j,k\) across \(e\) gives the message to its remaining vertex \(v\)
\[
   h_{e\to v}=\operatorname{atanh}\!\left(\tanh K_e\,m_{j\to e}m_{k\to e}\right).
\]
Indeed the interaction factor is proportional to \(1+\tanh K_e\,s_v s_j s_k\); child independence follows from the forest. The cavity mean is \(\tanh(H_v+\sum_{f\ne e}h_{f\to v})\), and the full mean includes all incident messages. Thus if no cluster of a component has a unary field, all means in it vanish exactly by leaf elimination. Arbitrarily signed \(H_v,K_e\) are allowed.

For a quantitative version set \(\eta=\max_v|H_v|\), \(B=\max_v\sum_{e\ni v}|\tanh K_e|\). If \(\eta\le1/4\) and \(8B\eta\le1\), induction from the leaves bounds every cavity mean by \(2\eta\). In fact a message satisfies \(|h_{e\to v}|\le8|\tanh K_e|\eta^2\), since its atanh argument has magnitude at most \(4\eta^2\le1/4\). The Lipschitz bound for tanh then gives
\[
   |m_v-\tanh H_v|\le8\eta^2\sum_{e\ni v}|\tanh K_e|.
\]
For a buffered odd window with cluster weights \(g(v)\), the contribution beyond the unary readout in the two-endpoint difference is bounded on such a geometry by \(16\eta^2\sum_v |g(v)|\sum_{e\ni v}|\tanh K_e|\). This comparison keeps the actual common geometry weight fixed; it does not replace that weight by the unary-only partition factor.

## Why a cycle matters

With zero unary fields, use just the three triples \(\{v,a,b\},\{a,c,d\},\{b,c,d\}\). Their symmetric difference is \(\{v\}\); no nonempty selection has empty symmetric difference. Expanding the three hyperbolic tangent factors under independent signs therefore gives \(\mathbb E s_v=\prod_e\tanh K_e\ne0\) for nonzero couplings. Distinct physical patch ports can represent the same cluster after FK contraction, so disjoint physical patches alone do not imply the incidence forest condition. An application needs to pay for the actual source-weighted cyclic part or exploit signs there, and it separately needs a small unary field budget. Neither is implied by the isolated exterior pairing estimate.
