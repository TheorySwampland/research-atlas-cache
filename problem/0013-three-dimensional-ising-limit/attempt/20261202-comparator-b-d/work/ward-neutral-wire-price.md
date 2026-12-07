# A relative price for modifying neutral exterior wiring

The [boundary-record cancellation](ward-reflection-boundary-record.md) retains neutral blocks with more than one port. Here is an exact comparison for changing them that pays the original separating-cut probability, not the probability of all configurations at the anchor.

Fix the exterior record, and condition on the entire interior odd-edge set. The odd edges and the original exterior wiring are forced. Let \(P\) be the law of optional even occupied edges in the interior. This is a wired \(q=2\) random-cluster support law after contracting forced edges, with activity \(\cosh(2\beta_c)-1\). Keep all parities and magnetic marks fixed and add a neutral wire identifying two ports \(a,b\), disjoint from queried edges. Write \(C=\{a\leftrightarrow b\}\) in the actual support *before* adding that wire. On the same optional-edge variables the resulting law \(P'\) satisfies
\[
 \frac{dP'}{dP}=\frac{1+\mathbf 1_C}{1+P(C)}.
 \tag{1}
\]
In fact the component-weight factor loses \(1/2\) if and only if the ports were distinct components. This does not condition either magnetic leg on a changed source law.

For a fixed set \(A\) of queried edges, let \(B\) be the event that its occupied part is an exact cut separating \(y,z\). Let \(B'\) be the same graph test on the support extended by the wire. The two magnetic marks are connected before adding any optional edges, by the full odd support and exterior record. A cut can be read as a vertex parity labeling whose difference across an occupied edge is its membership in \(A\), and whose two magnetic labels differ. The new wire adds the constraint of equal labels at \(a,b\). If the ports were disconnected, the new constraint can always be met by flipping an entire component, which does not change the magnetic label difference. If they were already connected, the new constraint kills precisely those cuts assigning unequal labels to the ports. Consequently
\[
 B'\subset B,\quad B\setminus B'\subset B\cap C,\qquad
 P(B)-P'(B')
 =\frac{P(B)P(C)-P(B\cap C)+2P(B\setminus B')}{1+P(C)}.
 \tag{2}
\]
This comparison includes the change of the graph test; a likelihood comparison alone would omit the last term.

## The relative budget

For a specified odd bridge, \(B\) is decreasing in the optional edges, while \(C\) is increasing. Hence
\[
 0\le P(B)-P'(B')\le
       \frac{2P(C)}{1+P(C)}P(B).
 \tag{3}
\]
For a multiple-edge cut, first fix the optional occupation pattern \(Q\) on its queried edges. At fixed \(Q\), \(B\) is decreasing in the remaining optional edges: adding nonqueried edges only adds equality constraints. Conditional FK is still positively associated, so \(P(B\cap C)\le P(B)\sup_Q P(C\mid Q)\). Equation (2) gives
\[
 |P(B)-P'(B')|
 \le 2P(B)\sup_Q P(C\mid Q),                                       \tag{4}
\]
where only admissible patterns are used. There is no claim that the full event \(B\) is decreasing before fixing the queries.

For example, fix an odd geometry and a wiring for which a connection between the ports requires an \(h\)-step self-avoiding prefix starting at the first port with at least \(0.9h\) **unfixed optional** edges. Require this of a path in the interior lattice (exterior identifications must not let it skip the prefix). After any admissible \(Q\), the one-edge conditional occupation bound for those optional edges is \(p=1-\operatorname{sech}(2\beta_c)<0.12\). Counting prefixes gives \(\sup_Q P(C\mid Q)\le C_0(5p^{0.9})^h\). Thus this wire can be removed from the conditional signed cut comparison at an exponentially small cost times the original positive cut budget, keeping both the changed cut test and the normalization. Setting \(h=K\log R\) pays any polynomial sum of such controlled comparisons. The condition is geometric and may fail: forced odd edges and older exterior wires can provide a long route with no random even cost. The complementary task is to control those high-connection wires under the original magnetic weights, or prove their signed contributions cancel.
