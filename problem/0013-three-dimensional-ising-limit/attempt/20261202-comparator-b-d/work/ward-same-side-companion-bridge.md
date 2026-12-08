# Same-side shear comes from a mismatch of optional bridges

The [companion-complement calculation](ward-companion-complement.md) gives the opposite-side term after the anchor-side magnetic component has been exposed. The signed same-side term for two even transverse companions has a separate cancellation: only an imbalance of **source-free, singly attached components** remains. In particular one need not estimate the two negative cycle terms separately.

## Interior law and one companion

In the finite free doubled-current source law, fix the total odd support, an actual magnetic bridge \(e=uv\) with anchor \(u\), and the vertex set \(U=C(u)\) after deleting \(e\). Here expose the vertex set only, not its internal edges. The proof of the conditional complement also gives the inside law: its odd edges are forced and its even edges are independent Bernoulli \(p=1-c^{-1}\) conditional on making \(U\) connected, where \(c=\cosh(2\beta_c)\). Indeed, with all cross edges closed aside from the restored \(e\), the FK cluster count within \(U\) is fixed at one. Both the weight from the outside and the constant change from restoring \(e\) cancel in this conditional law.

Take an even queried edge \(f=uw\) with \(w\in U\). In the centered [bridge formula](centered-ward-bridge-weights.md), write \(X_f\) for the excess over one. If \(U\) remains connected without \(f\), then \(X_f=c^{-1}-1=-p\). Otherwise \(f\) is necessarily open and cutting it detaches the other endpoint as a neutral component, so \(X_f=0\). Whether \(U\setminus f\) stays connected depends only on the rest of the support. Given that it does, \(f\) is a Bernoulli \(p\) edge with both states allowed. Thus
\[
 E[X_f\mid \omega,\mathcal B_e,U]
 =-p\,P(U\setminus f\text{ connected}\mid \omega,\mathcal B_e,U)
 =-(c-1)P(f\text{ closed}\mid \omega,\mathcal B_e,U).
 \tag{1}
\]
If \(f\) is forced odd instead, its centered excess is exactly \(-1\), without needing a bridge test internal to \(U\).

## Pairing the transverse directions

Let \(f_\pm=uw_\pm\) be both even with both endpoints in \(U\). Expose \(U\)'s occupied support off these two queried edges, and record its connected components. There can be at most three: the two deleted edges must be able to connect them.

- For one component both edges are free. The conditional \(X_+-X_-\) averages to zero.
- For three components both edges are required. Both excesses are zero.
- For two components and both edges crossing between them, the two allowed opening indicators are exchangeable under the product law conditioned on at least one being open. The conditional difference again averages to zero.
- Only when exactly one edge crosses between the two recorded components does a signed term survive. That edge is required and has excess zero. The other is internal to the component containing \(u\), and has excess \(-p\) regardless of its own opening indicator.

That last event with \(f_+\) required and \(f_-\) redundant is exactly the actual support event \(A_+\) that \(f_+\) is a bridge in \(U\) but \(f_-\) is not a bridge (the latter is allowed to be closed). For the converse, deleting a present nonbridge \(f_-\) cannot detach a third component once \(f_+\) is deleted: its redundant cycle lies wholly on one side of the bridge. The converse is immediate if \(f_-\) is closed. Define \(A_-\) with signs exchanged. Under the original conditional law,
\[
 E[X_+-X_-\mid\omega,\mathcal B_e,U]
 =p\,[P(A_+\mid\omega,\mathcal B_e,U)-P(A_-\mid\omega,\mathcal B_e,U)].
 \tag{2}
\]
Thus the two-cycle sector cancels without requiring that the full lattice record have a reflection. If both companion edges are odd, the two excesses cancel exactly. If just one is odd, equations (1) and \(X_{\rm odd}=-1\) fix the sign of this conditional difference and put its magnitude in \([1-p,1]\). Mixed parity cannot be discarded by comparing only optional cuts.

## Localization in the original source law

On \(A_+\) the component beyond \(f_+\) contains neither source. One source is connected to \(u\) by the forced odd source path on the anchor side, which cannot traverse an even edge, and the other lies outside \(U\). No actual occupied edge except \(f_+\) connects the detachable component to its complement in the full original support: adding the magnetic bridge \(e\) attaches only at \(u\). Thus (2) is a compact geometric reduction in the original bridge measure, including cases where the detachable component contains long odd cycles.

For an appendage with no occupied odd edge, its vertices are reached from \(w_+\) by paths of optional edges alone. Apply the [bridge-weighted optional component cutoff](ward-bridge-even-exploration.md) with a single root to the original event \(\mathcal B_e\); the event of a purely even component from that root of size \(m\) is increasing in optional support for fixed odd record. The rooted exploration domination by a subcritical \(\operatorname{Bin}(6,p)\) workload gives
\[
 P(\mathcal B_e,A_+,\ |{\rm appendage}|\ge m,\ {\rm appendage\ has\ no\ odd\ edge})
 \le C a^m P(\mathcal B_e),
 \qquad a<1 .
\]
Here \(A_+\) includes the indicated both-even, both-inside selection, and its nonmonotonicity is harmless because it is only used for containment in the increasing size event. The identical bound holds for \(A_-\). This pays logarithmic truncation of these appendages at any fixed polynomial Ward normalization, without paying an inverse probability for the exposed set \(U\). It leaves the signed abundance of short appendages, appendages that touch odd components, and mixed parity open. Equations (1) and (2) must still be combined with the opposite-side and mixed inside/outside terms in the full signed Ward test.
