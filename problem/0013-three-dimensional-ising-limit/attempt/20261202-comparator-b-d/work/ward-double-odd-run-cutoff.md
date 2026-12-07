# Cutoff of long doubly odd runs in the original two-bridge turn

The [two-parity cutoff](ward-punctured-two-spoke.md) does not see occupied edges forced by both parity sets. A separate toggle controls long runs of those edges, without comparing any punctured two-point functions. The gains below apply to a genuinely shared parity run, not to arbitrary occupied paths with many single-color edges.

Use the full-host \((yu,zv)\) or \((yv,zu)\) pairing of the two-bridge formula. Write \(t=\tanh\beta_c\), with \(t^2<0.062\) as in the preceding cutoff. For a finite deterministic edge set \(F\), let \(\partial F\) be its set of odd-degree vertices. Summing multiplicities first gives the parity weight \(t^{|\omega|}\) with the prescribed source boundary. On the event \(F\subset\omega_1\cap\omega_2\), remove \(F\) from each parity. This is an injection into the pair ensemble with both source boundaries toggled by \(\partial F\); it pays exactly \(t^{2|F|}\). On a finite free graph \(J\), with \(S_1,S_2\) the original source sets, this gives
\[
  \mathbb P_J^{S_1,S_2}(F\subset\omega_1\cap\omega_2)
  \le t^{2|F|}
     \prod_{i=1}^2\frac{\langle\sigma_{S_i\triangle\partial F}\rangle_J}
                           {\langle\sigma_{S_i}\rangle_J}.
\]
If \(F\) is the union of separated runs of a self-avoiding path, with endpoints \((a_j,b_j)\) and lengths \(\ell_j\), GKS implies
\[
 \langle\sigma_{S_i}\rangle_J \ge
   \langle\sigma_{S_i\triangle\partial F}\rangle_J
     \prod_j G_J(a_j,b_j).
\]
This is the iterated product inequality for spin monomials, so coincidences of endpoints with the magnetic sources do not weaken it. Consequently, after free exhaustion for fixed paths and sources, the probability is at most
\[
  t^{2\sum_j\ell_j}\prod_j G(a_j,b_j)^{-2}.                        \tag{1}
\]
This comparison governs the original full-host pair expectation of any bounded multiplier supported on the event, in particular \(\mathbf1_{E_0\cap L}D\) with bound \(c^4\). It does not claim an estimate relative to the rare disjointness probability.

## A uniform exponential cutoff

The [critical axial floor](nonsummable-tangent.md#an-every-scale-floor-before-the-subsequence-extraction) and the infrared upper bound on \(\chi_n\) give \(G(0,n e_i)\ge c_0(1+n)^{-2}\) for all three axes. For a displacement of lattice length at most \(\ell\), two successive GKS concatenations along coordinate directions therefore give
\[
 G(a,b)\ge c_1(1+\ell)^{-6}.
\]
Hence for a specified single doubly odd run of length \(h\), starting at a given vertex but with its path arbitrary, (1) and the path count give \(C(1+h)^{12}(5t^2)^h\). The same tail holds uniformly when the start is one of the six leaves. One can also exclude paths from those leaves in which the double-odd edges occur in many long runs, as follows.

Fix an integer \(k\) independently of the observation scale. On a given length-\(h\) path, at most \(h/k\) disjoint maximal runs of doubly odd edges can have length at least \(k\). Specify their subset by at most \(2h/k\) endpoints among \(h+1\) locations. For all sufficiently large fixed \(k\), the number of such masks is at most \(C_k e^{0.08h}\), by the binary-entropy bound (whose rate tends to zero as \(k\to\infty\)). Increase \(k\) so that \(c_1^{-2}(1+\ell)^{12}\le e^{0.1\ell}\) for every \(\ell\ge k\). A mask covering at least \(0.65h\) edges then pays at most \((e^{0.1}t^2)^{0.65h}\) by (1). Counting the rooted paths as well gives
\[
 C_k\left[5e^{0.08}(0.062e^{0.1})^{0.65}\right]^h
 \le C_k e^{-\kappa h},\qquad \kappa>0.                           \tag{2}
\]
The bracket is below \(0.95\). An event of some such path of any length at least \(h\) has the same exponential bound with a changed constant, by summing lengths after free exhaustion.

In the turn formula, multiply the original \(E_0,L,D\) weight by the good cutoff indicator for each pairing. The excluded contribution is bounded by (2) times the **original** two magnetic legs and the fixed prefactors; no cost is divided by \(\mathbb P(L)\). At \(h=\lceil K\log R\rceil\) this pays any fixed polynomial in the compact Ward sum by increasing \(K\). This complements the cutoff for jointly even edges, which does give a relative error. Neither estimate controls long single-color arms or densely interlaced short double-odd runs. In particular (2) does not compare the signed directional turn weights.
