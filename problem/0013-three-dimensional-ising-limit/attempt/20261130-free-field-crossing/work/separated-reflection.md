# Transport of the scalar deficit between separated reflection planes

Two half-space comparisons in [lattice-angular-response.md](lattice-angular-response.md)
use the variance of a pair observable on a single half, or an upper bound
for it. In the translation-invariant lattice model one can instead choose
**two nonzero separations** with a fixed ratio. All four packets in either
comparison can then be disjoint. The price of discarding a near-plane
deficit in this substitution can be computed exactly.

## Positive form for the change of separation

In the infinite-volume free Gibbs state place all lower observables on
one side of a bond-reflection plane. Increasing the separation by \(2n\)
lattice units means reflecting in the plane translated outward by \(n\)
units. Denote the pairings by \(K_s(U,V)\), where \(s\) specifies the
separation of a reference packet and its reflection. For \(s>s_0>0\)
as above,
\[
                K_s\succeq0,\qquad J=K_{s_0}-K_s\succeq0 .            \tag{1}
\]
Here the inequalities hold on any finite family of observables at once.
Indeed, fix any real bounded lower observable \(U\). If \(U_j\) is its
translate \(j\) units deeper into the lower half, then
\(a_j=K_{s_0}(U_j,U_j)=K_{s_0+2j}(U,U)\). Reflection positivity and
translation invariance give \(a_j^2\le a_{j-1}a_{j+1}\), using the Gram
of \(U_{j-1},U_{j+1}\). The sequence is nonnegative and bounded by
\(\langle U^2\rangle\), so it is decreasing (a strict increase forces
geometric growth, including the case of an initial zero by the same
inequality at the next index). Applying this to linear combinations
proves (1). This argument uses arbitrarily many translates in the
infinite system. On a periodic finite cylinder the corresponding
monotonicity holds up to the midpoint for a positive transfer matrix
and a common-width family whose insertions are self-adjoint under
reflection about the center of their own depth slab. Inserting each
such real linear combination in a trace then gives symmetric squared
matrix elements in the transfer eigenbasis. The paired eigenvalues
give a positive sum of functions
\(\alpha^n\beta^{N-n}+\beta^n\alpha^{N-n}\) decreasing towards the
midpoint, with the layer widths included in the effective length \(N\).

## Bound and exact loss

Use the transverse packets \(P_x,P_y\) of the linked note, with
\(p=\langle P_x\rangle=\langle P_y\rangle\). Put \(S=P_x+P_y-2p\)
and \(Q=P_x-P_y\). Take even bond observables \(E_i\) and odd bond
observables \(B_i\) under interchange of the transverse axes.
Write \(R_i=K_s(Q,B_i)\), \(H_{ij}=K_s(B_i,B_j)\),
\(w_i=J(S,E_i)\), \(J_E=(J(E_i,E_j))\), and
\(g_s(z)=K_s(X_0,X_z)\). Let \(g_d(s)=g_s(ae_1+ae_2)\) for packet
displacement \(a\). With the actual Wick sums define
\[
 M_S(s)=2\{g_s(0)^2+g_s(2ae_1)^2+2g_d(s)^2\},\qquad
 \bar D(s)=[D_\parallel(s)+D_\perp(s)]/2 .
\]
Positivity of the four insertions and the two pair symmetries give
\[
 4\bar D(s)=M_S(s)-K_s(S,S),\qquad
 4D_\perp(s)=8g_d(s)^2+K_s(Q,Q)-K_s(S,S).
\]
Projection in the two distinct positive forms in (1) yields
\[
 \begin{aligned}
 D_\perp(s)&\ge\bar D(s_0)+L(s_0,s),\\
 4L(s_0,s)&=8g_d(s)^2+R^{\mathsf T}H^+R-M_S(s_0)
                  +w^{\mathsf T}J_E^+w.                             \tag{2}
 \end{aligned}
\]
The excess above the first right-hand side is one quarter the sum of
the residual squared lengths of \(Q\) in \(K_s\) and \(S\) in \(J\).
Likewise
\[
 4[\bar D(s)-\bar D(s_0)]\ge w^{\mathsf T}J_E^+w-[M_S(s_0)-M_S(s)] . \tag{3}
\]
The even-sector response in (3) cancels the Wick prediction only if
it pays for the full change of Wick background. For nearest-neighbor
probes all inner products on the right of (2)–(3) are covariances of
bonds or derivatives of packet two-point functions with respect to
ordinary bond couplings; constants cancel in \(J\). Division by
\(W_\perp(s)>0\) gives the relative deficit. All terms may be
measured with the original law at two fixed macroscopic near/far
ratios. A positive lower bound along an unbounded sequence of
three-dimensional critical scales remains open.

Discarding the positive \(\bar D(s_0)\) is a substantive loss in (2).
Even a complete probe basis at both planes gives exactly
\(L=D_\perp(s)-\bar D(s_0)\). Thus whenever
\(D_\perp(s)\le\bar D(s_0)\), this particular test with zero initial
lower bound necessarily returns zero, even if the far observable has
a positive Wick deficit. An independent near-plane estimate would
enter with coefficient one. For example, original source-weighted
current connection probabilities in the two near orientations supply
the near deficits by [the switching identity](annular-crossing.md).

## Exact periodic cylinder

On a \(3\times3\times6\) periodic ferromagnetic Ising lattice with
equal-to-unequal edge weight ratio two, use unit weights on two
consecutive depth layers and transverse displacements \(\pm e_i\).
The facing layers are respectively one and two bonds apart; the
insertions are symmetric about their own depth center. The even and
odd nearest-neighbor probes use the sum and difference of the two
transverse axial bonds at each depth. Each pair observable also
contains cross-depth products absent from its bond probe.

In units of \(W_\perp(s)\), the actual far deficit is \(0.66435700\ldots\)
and the near-plane average deficit is \(0.66469612\ldots\). Even with
all probe residuals set to zero, (2) with a discarded near-plane deficit
has right side \(-0.00033911\ldots\). The two nearest-bond projections
give \(-0.00034581\ldots\). This retains the physical probability measure
and locates the larger loss in the removal of the near-plane deficit.
The source of the zero certificate is determined in this model only.
[Exact integer transfer calculation](../script/verify_separated_reflection.py) ·
[Verification record](../output/separated-reflection-verification.json)
