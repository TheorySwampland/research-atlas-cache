# Logarithmic runs of consecutive magnetic bridges in the original law

The [even exploration](ward-bridge-even-exploration.md) truncates long occupied paths made mostly of optional edges. A different original-law truncation is possible for runs made entirely of magnetic bridges: their underlying path is already fixed by the odd record, so one need not pay the number of lattice paths.

Work in a finite free cubic box at the actual \(\beta_c>0\), with two independent currents at sources \((\{y,z\},\varnothing)\). Let \(\omega\) be the odd support of the total current. Its boundary is \(\{y,z\}\), so choose one simple odd path \(\gamma(\omega)\) from \(y\) to \(z\) by a fixed rule depending only on \(\omega\). Any edge which separates \(y,z\) on deletion in the full occupied support lies on \(\gamma\). Conditional on \(\omega\), optional occupied edges are wired FK with \(p=1-\mathrm{sech}(2\beta_c)\). Every conditional one-edge opening probability, even given all other edges, is at least
\[
 q=\frac{p}{2-p}=\tanh^2\beta_c>0 .
\]
This is a lower bound in the actual conditioned law; no high-temperature condition on the degrees of the forced quotient is required.

For any edge of \(\gamma\) well inside the host, fix one unit plaquette containing it, using a deterministic choice. If the other three sides are occupied, the edge is not a magnetic bridge. Some of the other sides can belong to \(\omega\), in which case the same detour costs fewer optional edges. For a set \(J\) of \(h\) selected path edges with their chosen detours each available in the host, one can choose at least \(h/34\) pairwise edge-disjoint detours: each geometric bond is in at most four plaquettes, and in a given plaquette can lie in at most three chosen detours (one for each other possible spine edge). The resulting detour intersection graph has degree at most \(33\), which yields the stated fraction. If a selected detour is already forced open, the all-bridge event is zero. Otherwise expose the optional edges of each selected detour as a group, sequentially. On every past history, its probability of being fully open is at least \(q^3\) by successive conditional exposure. The selected groups share no optional edges. Thus for the original current, conditionally on the odd record,
\[
 P\bigl(\text{every edge in }J\text{ is a magnetic bridge}\mid\omega\bigr)
 \le (1-q^3)^{h/34}.
 \tag{1}
\]
Here \(J\) may depend on the whole odd record, but cannot be selected after revealing optional edges. This caveat is essential: the bridge set itself cannot be used as \(J\).

For a finite deterministic anchor set \(\Lambda\), there are at most \(|\Lambda|\) candidate runs of \(h\) consecutive edges of \(\gamma(\omega)\) starting at vertices in \(\Lambda\), when orienting the path from \(y\) to \(z\). Keep only runs for which the chosen plaquettes are in the host. Averaging (1) over \(\omega\) then gives
\[
 P\bigl(\text{an }h\text{-edge consecutive magnetic-bridge run begins in }\Lambda
          \text{ along }\gamma(\omega)\bigr)
 \le |\Lambda| e^{-\kappa h},\qquad
 \kappa=-\log(1-q^3)/34>0 .
 \tag{2}
\]
A consecutive chain of genuine adjacent magnetic bridges oriented from \(y\) to \(z\) must also be consecutive on every simple magnetic path, so its bound does not depend on the odd-path selection rule. For a fixed finite \(\Lambda\) and \(h\), all required plaquettes lie inside the host once it contains the \(h+2\) neighborhood of \(\Lambda\). For use in a finite-volume Ward representation, the cutoff error is uniform in the host once it contains that neighborhood. Thus one may remove this part of the finite-volume sum before taking limits: the limsup of the error obeys the same bound. No convergence of the selected odd path is needed.

Taking \(h=K\log R\) pays any fixed polynomial Ward prefactor for excluding these configurations in a compact region of size \(O(R^3)\). This uses the **original** magnetic law, not a replaced law on a forced quotient. It separates narrow stretches with every edge pivotal from a possible macroscopic sequence of isolated bridges separated by blocks with loops. It does not estimate that sparse sequence, the sign of a bridge turn, or the signed Ward sum. In particular this argument depends on lattice detours around each nearest-neighbor bond, not just the existence of a ferromagnetic even-support representation.
