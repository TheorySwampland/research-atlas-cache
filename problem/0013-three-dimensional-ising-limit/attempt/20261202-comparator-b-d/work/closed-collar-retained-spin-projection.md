# Projecting the exact Ward likelihood onto retained spins

Can a conditional expectation of the exact signed rewire score make it a finite-variance collar observable while preserving all buffered exterior tests? A projection that just retains a random subset of microscopic spins does not do this. The criterion below also applies to deterministic records that expose sufficiently many complete local neighborhoods of altered bonds.

## An observed neighborhood preserves a local Hellinger witness

Let \(\mu,\nu\) be zero-field Ising laws on two graphs of maximum degree \(\Delta\) on the same finite site set; all present couplings equal \(\beta>0\). Choose an induced matching \(\mathcal M\) of edges in the union graph, each present in exactly one law. Let \(K_e\) consist of the endpoints of \(e\) and all their neighbors in either graph. Given a retained set \(J\), write \(m_J=|\{e\in\mathcal M:K_e\subset J\}|\), and use superscript \(J\) for the marginal on the observed spins. Then
\[
 \operatorname{Aff}(\mu^J,\nu^J)\le (1-c_{\beta,\Delta})^{m_J}. \tag{1}
\]
To see this, first fix all retained spins outside the endpoints of the \(m_J\) exposed pairs. No deleted spin neighbors an exposed pair, so integrating over the deleted spins multiplies each pair's conditional weights by the same factor for all its spin values. No two exposed pairs have any interaction in either graph. Their conditional laws consequently factor in both models, with each pair carrying interaction \(\beta\) in one and zero in the other, and external fields bounded by \(\Delta\beta\). This compact family of pairs has affinity at most \(1-c_{\beta,\Delta}\): equality would force the laws to agree, although their log odds ratios differ by \(4\beta\). Integrate over the other observed spins and use Cauchy–Schwarz for their marginals.

A deterministic record with additional information can only reduce affinity, so the bound holds whenever the exposed pair neighborhoods are recoverable from that record. The same proof works after a free exhaustion because only the finite exposed neighborhoods are needed, and additional conditioning on exterior probes does not restore the lost affinity.

## Density of the retained set needed to evade this test

For the original graph and either rewire, and for the two opposite rewires compared directly, the [area-count proof](closed-collar-signed-variance.md) supplies at least \(c R^2\) altered edges. Greedy bounded-degree packing yields at least \(c'R^2\) of them with disjoint, noninteracting neighborhoods in each of the three comparisons separately. For a Bernoulli retention mask of parameter \(p_R\) in these neighborhoods, the exposures are independent with probabilities at least \(p_R^{K}\), where \(K=2+4\Delta\) suffices. The neighborhoods need not be sampled on the rest of the lattice, and any buffered readout outside the sampling region can be retained exactly. A binomial lower-tail bound and a union bound show that, with probability at least \(1-3\exp[-c R^2p_R^K]\) over the mask, all three affinities on the resulting record are at most \(\exp[-c R^2p_R^K]\), after adjusting constants.

For a fixed such record, set \(L_\pm^J=d\mu_\pm^J/d\mu_0^J\). These are precisely \(\mathbb E_{\mu_0}[L_\pm\mid\sigma_J]\). If the original tests are measurable on the retained locations, the projection preserves their exact Ward pairing. Its price follows from the three projected affinities by the same rare-event proof as for the full score: for \(M=R^2p_R^K\to\infty\),
\[
 \operatorname{Var}_{\mu_0^J}[(L_+^J-L_-^J)/(2a)]\ \ge\
 c a^{-2}\exp(c' M),\qquad a=R^{-1}. \tag{2}
\]
In particular a mask retaining any fixed positive proportion of spins across all the witness neighborhoods still has an area-exponential variance. This also excludes polynomial variance when \(M/\log R\to\infty\), not just at fixed density.

The supported conclusion is about a projection that leaves whole microscopic neighborhoods visible. A carefully chosen deterministic skeleton might expose none. Block magnetizations or other aggregate variables are not covered by (1). The quantitative test for such a replacement is to keep the original buffered inner–outer conditional responses without retaining a macroscopic count of complete altered-bond neighborhoods. Neither the exact-response preservation claim nor (2) yields the desired local stress field.
