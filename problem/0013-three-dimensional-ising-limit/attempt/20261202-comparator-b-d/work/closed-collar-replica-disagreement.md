# Replica disagreement coupling for the two-pin Ward term

In the two-pin formula the conditional covariance is evaluated on signed inverse-transported probes. There is a ferromagnetic coupling that separates changes of that covariance into births of disagreement spins and mergers of disagreement clusters. Births contribute a positive quadratic form; mergers contribute a signed cross term. Thus stochastic domination of the disagreement geometry is available on every actual deletion branch, but it does not by itself give a Loewner bound on the transported two-pin covariance.

## Disagreement law

Fix a finite host, any zero-field ferromagnetic interaction on it, and two pins \(x,y\). Draw two independent copies \(\sigma,\tau\) under the same pin prescription \(\sigma_x=\tau_x=1,\ \sigma_y=\tau_y=s\), where \(s=\pm1\). Let \(D=\{i:\sigma_i\ne\tau_i\}\) and \(A=V\setminus D\). Each pin belongs to \(A\). An edge crossing \(D|A\) cancels from the sum of the two replica energies; every edge within either side contributes \(2J_{ij}\sigma_i\sigma_j\). Consequently the unnormalized law of \(D\) is
\[
 W_s(D)=Z_{D,2J}^{\rm free}\,Z_{A,2J}^{x=+,y=s}.
\]
Conditional on \(D\), the spins on it are a free zero-field Ising model at the doubled edge couplings. Write \(q_A=\langle \sigma_x\sigma_y\rangle^{\rm free}_{A,2J}\). Its pin-sector partition functions are \(Z_{A,2J}^{\rm free}(1+s q_A)/4\), so the likelihood ratio of the two disagreement laws is proportional to \((1-q_A)/(1+q_A)\). It increases as \(D\) grows: deleting vertices from \(A\) can only decrease \(q_A\), by turning their incident edges off and using GKS. In particular the doubling concerns the auxiliary disagreement law, not a change in the temperature of the parent model.

The same-sign law of \(D\) is FKG. To see this, take partition functions with a fixed underlying vertex set and decouple every vertex outside the displayed domain (except for the pins, which stay fixed). The number of extra isolated free spins is modular in the domain and its powers of 2 do not affect log supermodularity. The log partition function is monotone and supermodular in the edge set: its first derivatives are nonnegative and its mixed second derivatives are nonnegative by GKS. For the pinned plus-plus factors a bond to a pin is a nonnegative one-spin field, so the same argument applies. The induced edges of the intersection are the intersection of the induced edge sets, and the induced edges of the union contain their union. These facts give log supermodularity for each partition function as a function of its vertex domain. Complementing for the \(A\)-factor preserves the lattice condition, proving the claim for their product. Association then gives \(\mathbb E_- F\ge\mathbb E_+F\) for every increasing function of \(D\) by tilting with the increasing ratio above. Equivalently one can couple \(D_+\subseteq D_-\).

## Exact signed cluster increment

Conditional on \(D_\pm\), use the FK representation with \(q=2\) and bond parameters \(1-e^{-4J_{ij}}\) on their respective domains. On nested domains the edge sets can be coupled to be nested as well: add isolated vertices first, then increase the newly permitted FK edge probabilities from zero. Let \(\mathcal C_\pm\) denote the resulting clusters on the disagreement domains, including isolated disagreement spins, and \(F(C)=\sum_{i\in C}F_i\) for the signed coefficients of a probe \(X=F\cdot\sigma\). For \(Y=H\cdot \sigma\) the two-replica covariance identity and independent cluster signs give
\[
 C_s(X,Y)=\tfrac12\mathbb E_s[(X(\sigma)-X(\tau))(Y(\sigma)-Y(\tau))]
        =2\,\mathbb E_s\sum_{C\in\mathcal C_s}F(C)H(C).
\]
Thus complete the coupled smaller partition by adding the disagreement births \(D_-\setminus D_+\) as singletons, then merge clusters along added open edges, ignoring edges inside an already connected cluster. With \(\mathcal M\) the resulting ordered list of pairs of distinct components immediately before they are merged,
\[
 \tfrac12(C_--C_+)
 =\mathbb E\left[\sum_{i\in D_-\setminus D_+}F_iH_i
      +\sum_{(C,C')\in\mathcal M}
                  \big(F(C)H(C')+F(C')H(C)\big)\right].
\]
Any fixed ordering of added edges works. It need not align with the natural geometry; the sum is independent of that choice. In particular the kernel \(C_--C_+\) is entrywise nonnegative, including all same-sign probes. For signed probes the only indefinite contributions are mergers, and their sharp deterministic negative weight for a quadratic probe is \(2|F(C)F(C')|\) at a merger of oppositely signed masses. Neither a local pin mean nor a bound on the number of mergers estimates that quantity.

On the Ward paths substitute \(F=K_{t,\pm}G_0f,\ H=K_{t,\pm}G_0g\) without replacing their signs by those of the original sources. This gives a coupled-cluster expression for the still-unpaid sector in the [two-pin formula](closed-collar-two-pin-transport.md), valid on the actual ferromagnetic paths with no near-critical estimates on their laws. The geometry that now needs an estimate is the transported mass of clusters that become joined when the pins disagree, with the signed difference between the collar branches and the explicit symmetric pin term still to be controlled. Domination alone pays neither of those sums.
