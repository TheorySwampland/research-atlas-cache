# Integrating the six spokes of a centered shear corner

The [centered bridge test](centered-ward-bridge-weights.md) integrates one even edge at a time. Here the entire local even support is integrated out. An index \(a\) represents one of the six spokes incident to \(x\), with \(x\notin\{y,z\}\). Take the original two-current law with sources \((yz,\varnothing)\) in a finite free box containing the star. Keep the total current parity on the full graph, and the occupied support off the six spokes. In the graph with the star removed, group the six leaves by connected component. A group \(B\) has \(d_B\) spokes, of which \(k_B\) are odd. Write \(c=\cosh(2\beta_c)\).

If \(y,z\) are already connected outside the star, the conditioned shear cut response vanishes. Otherwise their components \(A_1,A_2\) have odd \(k_B\ge1\), by summing parity over each component, and all other groups have even \(k_B\). Components containing no star leaves can be ignored.

## Conditional weights and the directional test

For a nonempty group with a mandatory odd spoke, the even spokes are independently occupied with probability \(1-c^{-1}\). In a group with \(k_B=0\) an occupied subset \(S\ne\varnothing\) has weight \((c-1)^{|S|}/2\) relative to weight \(1\) for \(\varnothing\). The groups are independent given the exterior record and parity. Indeed, condition on the data in the even-support law of [the row estimate](flat-ward-connected-row-tail.md): the first occupied spoke into a new exterior component removes exactly one connected component; further spokes into it do not change the component count. Thus the stated weights retain the original two-current law.

For a source group \(A\) with a single odd spoke \(e\), set \(b_A=c^{-(d_A-1)}\). This is exactly the conditional probability that \(e\) is a source-separating bridge. Given a transverse query \(f\ne e\), define its multiplier \(M_A(f)\) by
\[
\begin{array}{c|c}
 f\in A & c\\
 f\in \text{opposite source group or an odd-spoke-bearing neutral group},
     \ f\text{ odd} &0\\
 f\in \text{opposite source group or an odd-spoke-bearing neutral group},
     \ f\text{ even} &c^{-1}\\
 f\in B,\quad k_B=0 & (c^{d_B-1}+c)/(1+c^{d_B}).
\end{array}
\]
For the exact cut query on \(J=\{e,f\}\), an exterior group can be assigned to the opposite side of the anchor precisely when all its occupied spokes are queried. It can be left on the anchor side precisely when no occupied spoke is queried. Exactly one source group must be assigned opposite. Since this group has an odd number of mandatory spokes and the query has size two, the group must have exactly one odd spoke and that spoke must be queried. It can be either member of the query. The other source group is not cut. This proves that the cut probability is the sum of \(b_A M_A(f)\) over eligible singleton-odd source groups, with \(f\) denoting the other query in each term; the sum is empty if neither is eligible.

For the multiplier in the first row, \(f\) may be open or closed while every other even spoke in \(A\) must be closed. For the next two rows, \(f\) must be closed: in a neutral group with mandatory spokes their total count is at least two, hence querying \(f\) alone cannot cut it. For the last row the disjoint admissible events are no occupied \(f\) and \(f\) occupied alone. The first event has unnormalized weight \((1+c^{d_B-1})/2\), the second \((c-1)/2\), and the group partition sum is \((1+c^{d_B})/2\).

Consequently the actual centered signed shear query in the \(q,i\) plane, conditional on this record, equals
\[
 \sum_{\substack{A\ {\rm source}\\ k_A=1,\ e=s e_q}}
    s b_A [M_A(+e_i)-M_A(-e_i)]
 +\sum_{\substack{A\ {\rm source}\\ k_A=1,\ e=j e_i}}
    j b_A [M_A(+e_q)-M_A(-e_q)].
\]
Spoke labels in this display denote their displacement vectors. In particular, distinct singleton neutral exterior components on both sides of the transverse direction make **exactly zero** contribution for that source group, even before averaging over outside currents. More generally only a directional mismatch of the displayed four types (and of group size for parity-free groups) can contribute. The special neutral group correction is explicitly
\[
 1-M_A(f)=\frac{(c-1)(c^{d_B-1}-1)}{1+c^{d_B}},
\]
so it requires a second exterior port into the same component and is \(O((c-1)^2)\) for a six-spoke star as \(\beta\downarrow0\). This last small-coupling observation is an algebraic check, not a gain with \(R\) at criticality.

This integration applies with the original source weights before summing over the buffered windows. The finite-box formula transfers as an identity of the full query limits whenever the original mixed correlations are taken by free exhaustion; the separate conditioned probabilities need not be identified with a chosen infinite-volume exterior partition to use it. The remaining task is a signed bound on the directional mismatch under the original conditioned exterior law, not a bound on the number of tested spokes.
