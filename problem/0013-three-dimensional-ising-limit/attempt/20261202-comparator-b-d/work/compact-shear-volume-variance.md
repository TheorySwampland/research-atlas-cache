# Volume-order raw noise of the compact trace-free shear

For the complete centered compact score of
[the trace-free construction](compact-trace-free-ward-flux.md),
the raw variance is of strict volume order. The upper bound
uses a sign between parallel sheets rather than the triangle
inequality. The lower bound locates an unavoidable local
part of that variance. Neither is a computation of the signed
order-one Ward response.

## Negative cross-layer covariance forms

Fix a single orientation and let \(B_{j,y}\) be its local
reflection-odd component on layer \(j\), with tangential
coordinates \(y\). Put \(X_j(f)=\sum_y f(y)B_{j,y}\) for a
finitely supported tangential weight \(f\). Use the unperturbed
cubic Ising law. The quadratic form of one layer has upper
bound \(C\|f\|_{\ell^2}^2\) by the reflected magnetic kernel
and oscillation envelope used in the
[compact loss](compact-exterior-variance-loss.md).

For sufficiently separated parallel layers, their midpoint
reflection maps \(X_j(f)\) to \(-X_{j+h}(f)\), leaving the
common tangential label fixed. For coordinate plaquette layers,
the reflection can be at a site or bond midplane; at the
latter use the exact midpoint spin subdivision. For diagonal
layers \(x_i-x_3=j\), use two parity classes. Within either
one, represent the layers by translating a base layer in
the direction \(e_i-e_3\); consecutive members differ by two
in \(j\). The midpoint is then an integer diagonal plane,
which separates the nearest-neighbor graph. Affine reflection
has exactly the asserted tangential matching (no drift of
the layer weights). Offsets from a base layer have fixed
radius, and \(h\) larger than a fixed \(h_0\) puts the two
footprints in the open opposite halves.

Write \(A_h\) for the form
\(\langle f,A_h g\rangle=\operatorname{Cov}(X_0(f),X_h(g))\).
Midpoint reflection makes \(A_h\) self-adjoint. In a symmetric
finite box, conditioning on the midpoint plane, or its auxiliary
spins, gives
\[
 \langle f,A_h f\rangle
       =-\mathbb E\!\left[(\mathbb E[X_0(f)\mid\eta])^2\right]\le0
 \qquad(h\ge h_0).
\]
The identity is for the unprojected score. We pass the
inequality to the original free state by finite-support
exhaustion; conditional independence of the infinite halves
is not needed. The finitely many short-lag \(A_h\)'s have
operator norm at most \(C\) by Cauchy–Schwarz and the
single-layer bound.

## Sum arbitrary weights without a layer-count loss

Write \(Q_h=-A_h\succeq0\) for \(h\ge h_0\). For a common
tangential weight \(f\), nonnegativity of
\(N^{-1}\operatorname{Var}(\sum_{j=1}^N X_j(f))\) gives
\[
 2\sum_{h=h_0}^{N-1}(1-h/N)\langle f,Q_h f\rangle
     \le C(2h_0-1)\|f\|^2_{\ell^2}.
\]
By monotone convergence of positive forms,
\(\sum_{h\ge h_0}Q_h\preceq C'I\).
For any varying tangential profiles \(f_j\), the long lags
then cost at most \(C\sum_j\|f_j\|_{\ell^2}^2\), by summing
\[
 2|\langle f_j,Q_h f_{j+h}\rangle|
 \le \langle f_j,Q_h f_j\rangle+
             \langle f_{j+h},Q_h f_{j+h}\rangle .
\]
The short lags cost the same by their uniform bound. This
gives the actual within-orientation estimate
\[
 \operatorname{Var}\Big(\sum_j X_j(f_j)\Big)
                 \le C\sum_j\|f_j\|_{\ell^2}^2.             \tag{1}
\]
It does not require neighboring layer profiles to coincide,
to be positive, or to be smooth. Sum the finitely many
orientations and the two diagonal parity classes in \(L^2\).
With the exact weight decomposition of
[the compact loss](compact-exterior-variance-loss.md), (1)
yields a full compact variance \(O(R^3)\).

## The actual coefficient forces a matching raw lower bound

Collect all unordered pairs in the compact polynomial, writing
\(S=\sum_e c_e\sigma_{u_e}\sigma_{v_e}\), with a fixed range.
Select a color of separated pairs with at least a fixed share
of their squared weight: color the bounded-degree conflict
graph so that endpoints of different pairs of the chosen
color are separated by more than both the physical bond
range and the score range. Condition on all other spins.
The selected pairs are independent and the part varying on
each pair \((s,t)\) is \(c_e st+a_e s+b_e t\).
Finite energy bounds all four state probabilities below by
a uniform \(p_0>0\). For every constant used for centering,
the uniform-sign Walsh sum of squares is at least \(4c_e^2\).
Consequently the conditional variance is at least
\(4p_0\sum_{\rm selected}c_e^2\). In particular, for any
observed set \(O\) the same argument, choosing only pairs
with both endpoints outside \(O\), gives
\[
         \mathbb E\operatorname{Var}(S\mid O)
             \ge c\sum_{e:\{u_e,v_e\}\cap O=\varnothing}c_e^2.
                                                               \tag{2}
\]
Both conclusions are uniform under exhaustion.

The trace subtraction is exact on contraction with the
divergence-free strain. The nearest-neighbor coefficient
on \((x,x+e_i)\) in the resulting score is
\(-[w_i^i(x)+w_i^i(x+e_i)]/2\): the diagonal component
averages the two nearest bonds and all other terms are face
diagonals. Since \(w_i^i\to-\partial_i v_i\) uniformly on the
sampling mesh, the sum of their squares, divided by \(R^3\),
tends to \(\sum_i\int(\partial_i v_i)^2\). It is strictly
positive for any fixed nonzero compact smooth velocity:
if every \(\partial_i v_i=0\), each \(v_i\) is constant
along lines in its own direction and compact support forces
it to vanish. Thus \(\operatorname{Var}S\asymp R^3\) for the
nonzero compact solenoidal velocity. Also (2) shows that
the original disjoint exterior observations leave at least
a constant fraction of the raw variance unpredictable.

## Use in the exterior comparison

Projection contraction now gives an unconditional compact
exterior norm \(O(R^{3/2})\), sharper than the earlier
\(O(R^{11/6})\) bound at macroscopic buffers. The earlier
[per-sheet buffer power](critical-exterior-variance-power.md)
still gives a separate gain for an individual sheet.
In the [exact local Chebyshev filter](checkerboard-exterior-filter.md)
the bare norm prefactor can now be \(R^{3/2}\) rather than
\(R^2\); the limiting near-one weight is still unestimated.
Equation (1) does **not** apply directly after projecting all
sheets onto a common exterior set: their midpoint reflection
need not preserve that set, and the conditional expectation
is not a one-half local observable. The signed order-one
Ward comparison is still open. The negative layer forms and
the finite-energy proof are from an independent follow-up
calculation, with the diagonal layer matching and exact
compact coefficients checked here.
