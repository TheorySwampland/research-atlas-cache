# Reflecting the source at a plane still untouched by the trajectory

Take a nearest-neighbor zero-field ferromagnetic Ising graph in a finite reflection-symmetric free lattice box, with site mirror \(P\) and reflection \(\theta\). Call the starting half the near half. Couplings on its edges, including those from its interior to \(P\), may be smaller than the couplings on their mirrors in the far half. Denote the resulting graph by \(H\), allowing zero couplings. For \(u,v\) in the open near half, write \(\tau_P\) for the first visit to \(P\) by the ordinary ordered \(uv\) backbone; stop the path at \(v\). For any nonnegative function \(\Phi\) of the prefix up to this visit,
\[
 G_H(u,v)\,E_H^{uv}[\mathbf1_{\{\tau_P<\infty\}}\Phi]
 \ \le\ G_H(u,\theta v)\,E_H^{u,\theta v}[\Phi] .                    \tag{M1}
\]
Read products with a zero normalizer as zero unnormalized mass. Every path on the right crosses the plane. The actual orders of incident edges may be deterministic. Both sides use the same orders for the common prefix.

To prove the needed magnetic inequality, pair the two spins off the mirror. Use \(S_i=(\sigma_i^{\rm far}+\sigma_i^{\rm near})/2\) and \(T_i=(\sigma_i^{\rm far}-\sigma_i^{\rm near})/2\). Under the independent reference spin law each pair takes the four values \((\pm1,0),(0,\pm1)\) uniformly. Every monomial has nonnegative expectation; the same holds for the unpaired plane spins. An off-plane pair of interactions gives
\[
 (J_{\rm far}+J_{\rm near})(S_iS_j+T_iT_j)
 +(J_{\rm far}-J_{\rm near})(S_iT_j+T_iS_j).
\]
At a plane spin the two coefficients of \(\sigma_p S_i,\sigma_p T_i\) are again the sum and difference. All coefficients are nonnegative. Expanding the exponential with the insertion \(2\sigma_p T_i\) proves \(G_H(p,i^{\rm near})\le G_H(p,i^{\rm far})\) for every \(p\in P\). At first arrival at \(p\), all queried bonds are still in the near half or incident to it. Deleting them preserves the coupling comparison. Each prefix avoiding \(v\) up to that visit contributes its usual magnetic weight times the residual \(G(p,v)\). Use the inequality just proved on the residual graph. The same prefix with the reflected terminal then contributes its same weight times \(G(p,\theta v)\). All such prefixes occur in the reflected sum, which also admits paths that visited \(v\) before the plane. This proves (M1) by positive concatenation. [Backbone weights and concatenation, (5.13)–(5.18)](https://arxiv.org/html/2510.23423v2#S5).

For a single fixed source pair in the homogeneous infinite free state this gives an exponent-free confinement bound at every temperature. If \(1\le |u-v|_\infty\le D/4\), then
\[
 \Pr^{uv}\{\Gamma\text{ reaches }\partial Q_D(u)\}
                 \le \frac{6\,q_\beta(D)}{G_\beta(u,v)}.              \tag{M2}
\]
Apply (M1) to the six face planes. Each reflected terminal is at distance at least \(D\) from \(u\); use the axial upper comparison. One can take symmetric free exhaustion about each fixed plane separately. After any fixed finite set of near-side deletions the same bound has denominator \(G_H(u,v)\); the homogeneous axial function still bounds its numerator by GKS. A previously damaged far half may break the coefficient inequality, which is why the unconditional excursion estimate (E2) uses local cooling.

## A return across a new coordinate level

In the notation of [the three-occurrence return bound](native-excursion-return.md), let \(U_{\rm new}(t,D)\) require that in some signed coordinate the red trace up to the selected \(x\) never exceeds the level of \(x\) by more than \(D/4\). Between this visit and its return within \(t\), the trace reaches at least the level of \(x\) plus \(D\) in this same signed coordinate. Blue still needs only a single visit within \(t\) of \(x\). Take \(D\ge100(t+1)\). With the notation \(K_t=(1+B_{C_0(1+t)})^3\log(2+t)\), the actual critical probabilities obey
\[
       \Pr(U_{\rm new}(t,D))
          \le C J(1+t)^{3/2} K_t^{3/2} q(\lfloor c D\rfloor) .       \tag{M3}
\]
Here \(J\) includes precisely the two original exterior source factors used in (E3). The far shell has a single magnetic leg in (M3), with no local cooling or filling assumption at scale \(D\).

Use the three replacements or sparse exits at scale \(t\) in the proof of (E3). Let \(u\) be the resulting beginning of the middle red leg. Up to \(u\) every query originates below the plane at signed coordinate \(u_i+\lfloor D/2\rfloor\), as \(|u-x|\le2t+1\) and the small initial interval stays within that distance. All previous red deletions are confined to the near half including its edges to the mirror. The middle leg must cross this plane and then reach its specified close endpoint \(v\). Sum all prefixes to their first plane hit. After the plane, the unnormalized cost to a timed occurrence of \(v\) is at most \(C G(p,v)\) in the residual graph by the bounded first-return expansion in (E2). In particular \(v\) may already have been encountered before the plane. Replacing \(G(p,v)\) by its reflected counterpart costs at most \(C\); the sum of all such prefixes ending with that reflected magnetic leg equals \(G_H(u,\theta v)\), bounded by the homogeneous \(q(\lfloor cD\rfloor)\) by GKS and MMS. This is a pointwise comparison after each fixed earlier history; taking symmetric exhaustion about its specified plane proves the same comparison after any finite previous set of queries. The six signed coordinate choices give only a constant. The remaining three local slots contribute \(C J(1+t)^6/k_t^3\) as in (E3). This proves (M3).

For the fixed positive broad probe \(F\), the [inverse-bubble inequality (2)][BUB] at \(r=\lfloor cD\rfloor\) gives \(r^3q(r)^2\le C_F B_r d_r(F)\). Consequently
\[
 d_r(F)\ge \frac{c_F}{B_r K_t^3}
                \left(\frac{D}{1+t}\right)^3
                \left(\frac{\Pr(U_{\rm new}(t,D))}{J}\right)^2 .
                                                                         \tag{M4}
\]
The only long-distance data required from the red trajectory are its earlier maximal coordinate, a later crossing, and its subsequent return. No lower bound for such returns of the required frequency on the critical lattice has been obtained.

[BUB]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md
