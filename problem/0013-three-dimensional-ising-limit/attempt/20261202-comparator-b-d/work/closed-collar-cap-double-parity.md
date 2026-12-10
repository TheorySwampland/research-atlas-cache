# The cap score is a sum of doubly odd plaquettes

A flat cap in the actual closed rewire has no scalar boundary remainder in its linear signed score. The two opposite reconnections can be grouped into plaquettes that are odd under both tangent and normal bond reflections. The single-reflection fold gives one uniform window gradient on every such plaquette, including at a reflection plane that crosses lattice bonds. The second gradient is a separate estimate.

## Exact regrouping before local estimates

Let \(p\) be the planar permutation of the disjoint nested rectangles. At the upper cap denote by \(s_x\) and \(t_x\) the spins at planar site \(x\) in the inner and next outer layer. The signed vertical-bond insertion is
\[
 \sum_x t_x(s_{p x}-s_{p^{-1}x})
 =\sum_x\big[t_xs_{p x}-t_{p x}s_x\big].
\]
The second equality is an exact relabeling of the full cap by \(p\), with all fixed sites contributing zero. The lower cap has the same formula using its own inner and outer layers. Whenever \(p x\ne x\), \(x\) and \(p x\) are lattice neighbors on a loop. Each term is therefore the difference of the two diagonal products on one vertical unit plaquette. It is odd both under the reflection exchanging the cap layers and under the tangent reflection exchanging \(x,p x\), individually. This identity includes the corners: treating separate planar patches and summing by parts could instead leave patch-boundary terms. The difference incurred by trimming the cap-corner tubes is already controlled in [the original linear law](closed-collar-folded-corner-bound.md); no trimmed-law comparison is used here.

## Folding at a bond plane

For either plaquette reflection use the same \(U,V\) fold as in the diagonal-plane estimate. A half-integer axis plane has no fixed spins, but has crossing nearest-neighbor bonds. Every crossing bond pairs a representative with its *own* mirror; its energy is \(J\sigma_x\sigma_{Sx}=J(U_x^2-V_x^2)\). It thus changes only the vertex weight of the label, by a modular term in the logarithm. It does not couple the two sign species, or affect the label FKG inequality. All noncrossing bond pairs contribute \(2J(U_xU_y+V_xV_y)\) as before. The original-law mixed \(U,U,V,V\) cumulant is again bounded by the product of the even and odd two-point kernels. The Lipschitz odd extension and convolution translation apply to a half-integer plane as well: the continuous odd profile vanishes at that plane whether or not it contains a lattice site. One reflected difference has lattice distance one at the plaquette endpoints. After window summation the bound per plaquette is \(C\chi_R/(R^4)\), since \(A_R^2=R^3\chi_R\). The entire cap has \(O(R^2)\) plaquettes, so the Ward-normalized bound is \(C\chi_R/R\). This does not tend to zero under the off-Coulomb hypothesis alone.

## The remaining double-reflection estimate

The exact four parity choices for the two windows, labeled by their characters under the tangent and normal reflections, are \((++,--)\), \((--,++)\), \((+-,-+)\), and \((-+,+-)\). For the first pair a two-gradient bound would put both differences on the doubly odd channel; for the second kind it would put one on each window. One cannot obtain this by applying the one-plane estimate twice: the first estimate takes absolute weights on its representative half-space, which removes the sign under the other reflection. Moreover a four-spin orbit of the two reflections does not have disjoint character species. For example with three plus spins and one minus all four character coefficients are nonzero. The single-fold conditional-independence proof does not iterate through that orbit. A product of two window gradients on this cap would give \(C\chi_R/R^2\), enough to remove its original-law connected contribution, but the second suppression must come from a new signed bound. This concerns the flat-cap part of the linear score, not the in-plane folds or the interpolation curvature.
