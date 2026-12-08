# Local detours remove dense runs of actual Ward cut queries

The [single-bridge cutoff](ward-magnetic-bridge-run.md) does not apply to a two-edge Ward cut whose odd edge is not a bridge by itself. On the cubic lattice one can use two disjoint detours around the odd edge to make a bond **ineligible for every two-edge cut query at once**, without selecting the even companion or changing the magnetic source law.

In the original finite free two-current law with sources \((yz,\varnothing)\), fix the odd support \(\omega\) of the total current and a deterministic simple odd \(y\)-to-\(z\) path \(\gamma(\omega)\). For the two-edge query \(I(e,f)\) of the [centered shear formula](centered-ward-bridge-weights.md), suppose \(e\) is odd. Since the occupied queries form a magnetic cut, their odd charge on the two sides is one modulo two. Thus \(f\) is even and \(\gamma\) must cross \(e\). The statement likewise applies to a single forced magnetic bridge. It concerns the queried cut event, not whether a source path can be given a preferred direction in the final signed sum.

Fix two opposite plaquettes around each interior cubic edge \(e\), with alternate three-edge paths \(D_{e,1},D_{e,2}\) joining its endpoints. These paths are edge-disjoint from one another and avoid \(e\). Call \(e\) protected when both paths are occupied in the actual support. On this event any proposed companion \(f\ne e\) can meet at most one detour. Therefore deleting \(e,f\) leaves a magnetic walk obtained by replacing \(e\) along \(\gamma\) by the other detour. No two-edge separating query with \(e\) odd is possible, including configurations in which \(e\) alone would already fail to be a bridge. Nothing is conditioned on \(f\).

## A positive density of protected edges

Select any \(h\) distinct edges of \(\gamma\) measurably in the odd record, all with both detours inside the host. A geometric edge is in at most twelve possible individual detours: at most four incident plaquettes, and at most three possible other spine edges per plaquette. Thus the conflict graph of the six-edge protection tests has degree at most \(6(12-1)=66\). Greedily choose at least \(h/67\) tests whose detour edge sets are disjoint. Write \(m\) for the number chosen, and \(q=\tanh^2\beta_c\). On every past history in this group exposure, the next test succeeds with probability at least \(a=q^6\). This follows from the original conditional FK lower opening probability \(q\); forced odd sides need not be exposed and only help. In particular the success indicators stochastically dominate \(m\) independent Bernoulli-\(a\) indicators. This domination is for the tests, not for the magnetic cut geometry.

Write \(N_{\rm prot}\) for the number protected among all \(h\) selected edges. A multiplicative Chernoff bound, uniformly in \(\omega\), gives
\[
 P\!\left(N_{\rm prot}<\frac{a h}{134}\,\middle|\,\omega\right)
 \le P\bigl(\operatorname{Bin}(m,a)<am/2\bigr)
 \le e^{-ah/536}.
\]
Consequently, in every length-\(h\) odd-record interval of the path with starting vertex in a fixed compact set of \(O(R^3)\) sites, a fixed positive fraction of edges is ineligible for **all** adjacent two-edge Ward queries, except on an event of probability \(O(R^3e^{-ah/536})\) in the original current. At \(h=K\log R\) this removes configurations violating the density bound even at any fixed polynomial Ward normalization. Take a finite host containing all required detours, with estimates uniform before free exhaustion.

The test removes the near-saturated cut configurations, not the remaining well-separated cut anchors. It requires the actual short-range plaquette bypasses and does not become a proof of cancellation by smoothing the path or treating protected edges as independent of magnetic directions. The signed excess of the remaining same-side and opposite-side companion counts, at the Ward normalization, still requires an estimate.
