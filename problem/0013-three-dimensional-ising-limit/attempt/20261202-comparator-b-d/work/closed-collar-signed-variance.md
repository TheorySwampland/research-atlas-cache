# Area-exponential variance of the signed Ward likelihood

The area likelihood obstruction for a deterministic [closed-collar rewire](closed-collar-rewire-ward.md) also applies **after taking the signed difference**, not just to its two terms separately. The two opposite translations concentrate on largely disjoint rare events under the original critical law. This rules out cancellation between their raw densities as a means to obtain a bounded-variance stress insertion.

Let \(\mu_+\), \(\mu_-\) be exact collar rewires for opposite one-step translations of a core of radius of order \(R\), with exterior fixed, and let \(\mu_0\) be the original free law. Work in a finite free box containing the full collar, then freely exhaust at fixed \(R\). If they use different arbitrary admissible permutations, conjugating both laws by the inverse of the negative rewire takes the pair to the original law and the rewire of the relative permutation. The relative permutation translates a one-site-shrunken core by two lattice steps and fixes the common exterior. The area count for removed bonds is unchanged: a tube of intact cubes would have the same rigid action throughout, inconsistent with the nonzero translation at one end and the identity at the other. Bounded degree, not displacement, is what is needed in the subsequent conditional Hellinger packing. Thus for a uniform \(c>0\),
\[
 \operatorname{Aff}(\mu_0,\mu_\pm)\le e^{-cR^2},
 \qquad
 \operatorname{Aff}(\mu_+,\mu_-)\le e^{-cR^2}.
 \tag{1}
\]

Write \(L_\pm=d\mu_\pm/d\mu_0\), and choose \(A=\{L_+\ge e^{cR^2},\ L_-/L_+\le e^{-cR^2}\}\). Markov gives \(\mu_0(A)\le e^{-cR^2}\). By (1) and Markov under \(\mu_+\),
\[
 \mu_+(L_+< e^{cR^2})\le e^{cR^2/2}\mathbb E_{\mu_+}(L_+^{-1/2})\le e^{-cR^2/2},
\quad
 \mu_+(L_-/L_+> e^{-cR^2})
   \le e^{cR^2/2}\mathbb E_{\mu_+}\sqrt{L_-/L_+}\le e^{-cR^2/2}.
\]
On \(A\), \(\mu_-(A)\le e^{-cR^2}\mu_+(A)\). Hence
\[
 \mathbb E_{\mu_0}\big[{\bf1}_A(L_+-L_-)\big]=1-o(1),\qquad
 \mathbb E_{\mu_0}(L_+-L_-)^2\ge (1-o(1))e^{cR^2}.
\]
The difference has mean zero, so the variance of the exact signed Ward reference \((L_+-L_-)/(2a)\), \(a=1/R\), is at least \(c'R^2 e^{cR^2}\). Clipping the signed difference directly does not help retain its mixed response: \(\min(M,|L_+-L_-|)\le\sqrt M(\sqrt{L_+}+\sqrt{L_-})\), so even after multiplication by \(1/(2a)\) its pairing with polynomially bounded buffered probes tends to zero when \(\log M=o(R^2)\).

The same proof extends to separate mixtures for the two orientations if each has order-half Rényi entropy \(o(R^2)\): insert the pairwise bounds before summing with factors \(\sqrt{p_iq_j}\). This includes a mixture obtained by the sparse Birkhoff decomposition of a bounded- or mesoscopic-range overlap matrix. The [arbitrary-entropy thin-collar test](closed-collar-mixture-energy.md) distinguishes a mixture from the original law, but by itself does not distinguish the two orientations from each other. Nothing here constrains the signed response of the local linearized insertion. Rather, it excludes treating the exact signed likelihood as that insertion with bounded variance, even after the plus-minus cancellation.
