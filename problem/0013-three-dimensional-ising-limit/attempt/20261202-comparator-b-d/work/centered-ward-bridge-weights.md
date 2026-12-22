# A weighted bridge test for off-diagonal Ward response

Use the [parallel plaquette corner identity](https://github.com/TheorySwampland/research-atlas-cache/blob/8297a8365b619ba88e3396e5ed9ee4837bb2d6c6/problem/0013-three-dimensional-ising-limit/attempt/20261207-stress-ward-astra-pro/work/magnetic-articulation.md), (2), with the original total current \((yz,\varnothing)\). In this note \(I(e,f)\) is the event that the occupied part of two distinct adjacent edges is an exact cut separating \(y,z\); \(\mathcal B_e\) means that \(e\) is a source-separating bridge in the actual support. The two-edge and one-edge observables can be written under the same bridge measure, including the corner signs.

On \(I(e,f)\) exactly one of \(e,f\) is odd, since the total source charge on one side of the cut is odd. Treat \(e\) odd and \(f\) even. Condition on the odd edges and total support off \(f\). In that graph a contribution is possible exactly when \(e\) is a separating bridge. Call the two sides of its magnetic component after deletion of \(e\) the bridge sides. The odds of optional support on \(f\) are \(w=\cosh(2\beta_c)-1\) if its endpoints are connected before adding it, and \(w/2\) otherwise, by the [conditional support law](flat-ward-connected-row-tail.md). If \(f\) connects opposite bridge sides, the corner cut persists whether \(f\) is closed or open, but the bridge persists only if \(f\) is closed. If \(f\) joins two vertices on one bridge side, the bridge persists but the cut requires \(f\) closed. If \(f\) attaches an outside component, both events persist in both states. In the last case the cut extends by assigning the outside component to the side opposite the adjoining vertex when \(f\) is open. One endpoint of \(f\) belongs to the magnetic component since the queried edges meet. If \(e\) is not a separating bridge off \(f\), neither event with \(e\) odd can occur in either state.

Consequently, put \(c=\cosh(2\beta_c)\) and set \(h_f=c,c^{-1},1\) in the respective three cases, reading the cases after deleting \(f\). Then the exact identity is
\[
 \mathbb P[I(e,f)]
 =\mathbb E[\mathbf1_{\mathcal B_e}\mathbf1_{\{f\ {\rm even}\}}h_f]
  +\mathbb E[\mathbf1_{\mathcal B_f}\mathbf1_{\{e\ {\rm even}\}}h_e].
 \tag{1}
\]
In particular, the positivity budget is at most \(c\) times the sum of the two original bridge probabilities. Equation (4) of the parallel identity gives their exact conversion to thermal-bond covariances.

## Centered shear removes the exterior companion contribution

In the centered signed sum at an interior anchor \(x\), let \(e_s=[x,x+s e_q]\), \(f_j=[x,x+j e_i]\) and use the actual signs \(sj\). For each oriented bridge, the other direction is summed with opposite signs. Thus inside that sum the weight \(\mathbf1_{\{f_j\ {\rm even}\}}h_{f_j}\) in (1) may be replaced by its excess over \(1\), and symmetrically with the roles reversed. This cancellation acts on each realization of the bridge, with no exchange of the original magnetic windows. In particular the excess is zero for any even companion that simply attaches an outside component, and for absent even edges leading to an outside component. The only weights left for each bridge are:
\[
\begin{array}{c|c}
\text{companion relative to the original bridge}&
\mathbf1_{\{f\ {\rm even}\}}h_f-1\\ \hline
 f\ {\rm odd} & -1\\
 f\ {\rm even},\ f\text{ would rejoin opposite bridge sides} & c-1\\
 f\ {\rm even},\text{ both endpoints on one side in }H\setminus f & c^{-1}-1\\
 f\ {\rm even},\text{ other endpoint outside the magnetic component of }H\setminus f & 0 .
\end{array}
\]
The odd companion includes a possible second magnetic bridge at a genuine turn, so cannot be discarded. This form should be used only for centered face weights; genuinely different neighboring face weights leave the signed difference of those weights on the removed \(1\) term. In the smooth-volume comparison the separate centering estimate of the pinned parallel derivation supplies the \(O(\chi_R/R^2)\) error.

The oriented signed bridge sum, rather than its positive bridge budget, is the quantity to compare with the Ward target. Equation (1) controls this off-diagonal geometry without choosing current paths. It does not resolve short-row drift or determine the one-cut normalization.
