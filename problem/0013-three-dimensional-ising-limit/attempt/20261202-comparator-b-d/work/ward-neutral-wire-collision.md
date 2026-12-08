# Neutral-wire comparison from first collisions on the forced quotient

The [rank comparison](ward-neutral-wire-batch.md) can be used without separately bounding the exponential rank moment. The replacement estimate is a connection probability in independent bond percolation on the **actual conditioned odd quotient**, not on the uncontracted cubic grid.

Fix the odd and exterior records as in the rank comparison. Write I for the available optional edges, including parallel edges after contraction, and \(p_e=1-\operatorname{sech}(2\beta_e)\) in the original doubled-current optional support. Let \(F\) be the forced support, including its exterior identifications and all forced queried edges. Let \(W\) be deterministic neutral wires, disjoint from the queried edges. Preprocess the wires only modulo forced **nonqueried** edges, as in the rank comparison; no contraction for this purpose may erase a queried crossing. Let \(d=d_W(F+I_{\rm open})\). It can already be positive when all optional edges are closed; in that case the collision test is vacuous, and the deterministic label parity still matters.

Let \(P\) and \(P_W\) be the reference and wired optional laws. Let \(Q\) specify the entire open/closed pattern of the optional cut queries, and \(B,B_W\) be the separating-cut events in the respective supports. At a fixed \(Q\), \(B\) is decreasing in the remaining optional edges, \(d\) is increasing, \(B_W\subseteq B\), and on \(d=0\) the two cut events agree.

## Relative estimate with optional queries

Put \(Z=\mathbb E_P2^d\), \(Z_Q=\mathbb E_P[2^d\mid Q]\), and \(u=\sup_Q P_W(d>0\mid Q)\), where the supremum runs over admissible patterns, including those for which \(B\) is identically false. For \(u<1\),
\[
 (1-u)^2 P(B)\ \le\ P_W(B_W)\ \le\ (1-u)^{-1}P(B).
 \tag{1}
\]
Indeed \(P(d>0\mid Q)\le P_W(d>0\mid Q)\) by the increasing tilt in the single random variable \(d\). Also \(1/Z=\mathbb E_{P_W}2^{-d}\ge 1-u\) and \(1/Z_Q\ge 1-u\) by the same identity conditionally. Conditional FK in the reference law gives
\[
 P(B,d=0\mid Q)\ge P(B\mid Q)P(d=0\mid Q).
\]
These configurations have density \(1/Z\) under \(P_W\) and keep the cut. This proves the lower bound. Conditional FK also gives \(\mathbb E_P[2^d{\bf1}_B\mid Q]\le Z_Q P(B\mid Q)\), which gives the upper bound since \(Z\ge1\). For a single forced odd query there is no \(Q\); the sharper bound is
\[
 (1-P_W(d>0))P(B)\ \le\ P_W(B_W)\ \le\ P(B).
 \tag{2}
\]
For the lower bound use \(P(d=0)/Z=P_W(d=0)\). The upper bound follows directly from FK with the increasing weight \(2^d\). The sign in (2) concerns one cut under added neutral wiring, not the difference of oriented cuts.

## Bounding the probability without the rank tilt

At each \(Q\), contract the forced-open optional query edges as well, and discard its prescribed closed edges. If the wires already cycle after these contractions, set the independent bound for that \(Q\) to 1. Otherwise let \(U_Q\) be the distinct endpoints of the retained wire forest in the resulting quotient, with loops discarded from the optional graph. On \(d>0\), at least two **distinct** vertices of \(U_Q\) belong to the same component of open optional edges in this quotient, prior to adding \(W\): if their components were all distinct, the projected wire graph would still be a forest. Consequently,
\[
 P_W(d>0\mid Q)\ \le\
 \min\left(1,\sum_{\{s,t\}\subset U_Q}
                 {\mathbb P}_{\rm ind,Q}(s\leftrightarrow t)\right).
 \tag{3}
\]
Here independent percolation uses probabilities \(p_e\), not \(p_e/2\), on all remaining optional edges, including parallel edges. To justify domination after conditioning, for each unprescribed edge the wired \(q=2\) conditional opening probability given all other edges is \(p_e\) or \(p_e/(2-p_e)\). Thus successive exposure using common uniforms gives containment in the independent process. The connection event in (3) is measured **without** adding the wires, even though the dominating probabilities are used to bound the wired law.

For example, let \(A_{ij}=\sum_{e:i\leftrightarrow j}p_e\) on the quotient. If a positive vector \(h\) satisfies \(Ah\le\lambda h\), \(\lambda<1\), and every pair in \(U_Q\) is at quotient distance at least \(L\), the simple-path union bound gives
\[
 \sum_{\{s,t\}\subset U_Q}{\mathbb P}_{\rm ind,Q}(s\leftrightarrow t)
 \le \frac{\lambda^L}{1-\lambda}
          \sum_{\{s,t\}\subset U_Q}\min\{h_s/h_t,h_t/h_s\}.
 \tag{4}
\]
Indeed each simple path is bounded by the product of its edge probabilities; summing all walks only enlarges that sum, and \((A^n)_{st}\le\lambda^n h_s/h_t\), with the reverse bound by symmetry. In practice one can use first-hit path sums or restrict to a buffered quotient where an exit entails paying a separate probability. The original bound \(5p_e<1\) for an even-only path on the cubic lattice does **not** imply \(Ah\le\lambda h\): contraction can give large degrees and short quotient paths. In particular the two-wire example in the previous note has a deterministic collision on the full forced quotient. It must be handled by the label parity or left in the reference record.

This replaces the exponential-moment step by a first-collision test and keeps each term's original magnetic weight. On controlled records, (1) bounds the signed sum by the same relative error times the sum of the unsigned cut weights; at Ward scale the product, not merely the relative error, must tend to zero. No assertion is made that the actual doubly odd boundary records (or the complement of controlled records) meet this budget. The native signed Ward coefficient remains open.
