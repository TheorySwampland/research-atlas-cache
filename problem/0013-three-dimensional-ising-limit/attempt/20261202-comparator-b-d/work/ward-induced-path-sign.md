# The centered bridge score is not an endpoint term

The remaining signed Ward estimate cannot be obtained by telescoping the centered score configuration by configuration along the source bridges. The obstruction is already present when the occupied graph is one induced nearest-neighbor path, with no optional even occupation and no forced double-odd overlap. The two signs occur with the same magnetic endpoints and the same current near those endpoints.

Use the [centered bridge score](centered-ward-bridge-weights.md), counting both possibilities for which queried edge is the bridge in the one-bridge decomposition. Give the anchor weight one throughout the region where the paths can differ. Take a finite free box. Put multiplicity one of the magnetic current on the edges of an induced path with endpoints \(y,z\), and set both currents zero elsewhere. This configuration has strictly positive weight in the actual pair ensemble on that box. Every path edge is a source-separating bridge. At a path vertex, an even companion is necessarily absent; if it is not one of the two occupied path edges its other endpoint lies off the path by the induced condition. It contributes zero to the centered score. The only nonzero contributions for the \((q,i)\) shear are therefore turns between these axes, with total score \(-2sj\) at a turn with spoke directions \(s e_q,j e_i\). In forward path order, if the incoming and outgoing signed directions along the two axes are \(a,b\in\{-1,1\}\), this is \(2ab\), independent of which axis comes first.

## A pair with opposite signs

In the \(q,i\) plane let \(A=(0,0)\), \(B=(N+2,N)\), \(N\ge2\). Use the following paths (write \(Q\) for \(+e_q\), \(I\) for \(+e_i\)):
\[
 P_+=(QI)^N Q^2,\qquad
 P_-=(QI^{-1})^N Q^2 I^{2N}.
\]
The first path is induced by monotonicity. The descending part of the second is induced by monotonicity in \(q,-i\); the ascending leg lies at \(q=N+2\), two lattice columns away from that part. The two-step connector at height \(-N\) creates no chord. The first path has \(2N\) positive turns; the second has \(2N\) negative turns followed by one positive turn. Their centered sums are respectively
\[
 4N,\qquad -4N+2.                                                  \tag{1}
\]
Append identical third-axis tails at \(A,B\) to put the sources outside the score region and make the configurations identical in arbitrarily large fixed neighborhoods of the sources. These tails stay in distinct transverse columns, create no chords, and introduce no \((q,i)\) turns. The difference in (1) is unchanged. The construction uses finite free boxes wholly inside the original lattice and the two configurations differ only in an interior planar rectangle.

Thus no source-endpoint identity or bounded-range spatial divergence can remove this sum on the full support of the original current. For the divergence assertion, sum the difference of the proposed local divergence over a box enclosing the differing rectangle with a collar larger than its range: the boundary terms are equal. In particular a purported Ward proof using only bridge orientation, short even excursions and closeness of the two roots cannot assign a universal sign to the interior sum. The result leaves open cancellation after averaging: a successful estimate has to use the original relative weights of paths (including their surrounding currents), not equate configurations that share the same endpoints.
