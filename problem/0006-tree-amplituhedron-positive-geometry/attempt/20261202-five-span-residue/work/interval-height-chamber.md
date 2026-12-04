# Target chamber form at the resolved height corner

The four directional residues at a fixed triple-height fixture are accounted for by a relative chamber decomposition of the **actual target** with the tangential data allowed to vary. In particular the two zero-column facets have independent unit recursive residues on this patch. The chart covers strict inside quotient data and a nonzero rank-three ray on the angular face \(h_9=0\).

## A target fundamental section for every lift

Use the same ray frame and affine lift as in the [resolved fixture](interval-triple-height.md). On the chart \(h_7>0,\ \tau=h_8/h_7\ge0\), replace \(R\) by \(W=R-\tau P\). The exact nonnegative tests are
\[
 (T_2,P,S)\ge0,\qquad (T_1,T_3,W)\ge0 .
\]
The discarded test \(R\ge0\) follows from \(W\ge0\) and \(\tau P\ge0\). All six tests are independent relative coordinates before taking the remaining lift quotient and projective scale. To see that \(W\) has strictly negative lift slope, use the kernel entries in the \(s\) direction. Its slope is \(\kappa_8-\tau\kappa_7\) since the two shear terms cancel. This is negative for every real \(\tau\ge0\), including after taking the radial boundary. The other five signs are unchanged.

Select the unique lift at the largest lower root. For each active lower test \(i\in\{T_2,P,S\}\), the section \(i=0\) has the other five tests freely nonnegative. Conversely any such point represents a reached target and is already at the largest lower root. After quotienting the common ray scale, these five tests give an actual target projective four-simplex with all facets supplied by the zero tests. The three interiors are disjoint. A switch of active test is a shared face and has opposite induced orientations in the two simplices. More explicitly, divide each test by the magnitude of its slope. The transition from section \(i\) to \(j\) subtracts \(\ell_j\) from the remaining lower coordinates and adds \(\ell_j\) to all upper coordinates, with the old test \(i\) becoming \(-\ell_j\). The determinant is a unit with the negative transverse sign. This change is valid with the full height and inside base wedged in, since its coefficient differentials in the base do not contribute. Thus no residue along a mere switch of lower root survives.

On the resolved patch \(h_7\ge0,\ \tau\ge0\) with \(\tau\) finite, use \(W\) and these sections as coordinates also on the radial boundary \(h_7=0\). This statement is about the closure in the resolution, not a claim that \(W\) is an intrinsic coordinate at the unresolved point. Each chamber has unit form in the five projective tests and the base
\[
 \omega_{2,5}\wedge d\log h_7\wedge d\log\tau.
\]
The base coefficient is one from the normalized angular source volume. For an independent check of the relative coefficient, in a gauge with any one surviving positive test fixed to 1, the lift-coordinate change \(t\mapsto i(t)\) cancels the derivative \(i'\) in the residue; at \(i=0\) the other four free coordinates and the four pole factors coincide. Equivalently, rescaling a surviving test by a positive function of the base does not change the wedge after including the base. This gives the same relative volume as the actual target simplex, without a contour evaluation or a choice of side at a pole outside the real sector.

## Normalization at the two zero-column walls

In the \(S=0\) section use \(P=1\). The four independent nonnegative coordinates are \(T_1,T_2,T_3,W\). The physical wall \(W=0\) is the unique-lift wall with column 9 zero and the 7,8 exterior pair proportional. At a strict point of this wall, neither the \(T_2\) nor the \(P\) chamber intersects it, because both other lower tests are positive at the unique lift. Consequently its residue is the unit projective three-simplex in \((P,T_1,T_2,T_3)\) over the displayed base, with the orientation induced from the \(S\) chamber. In particular the volume stays logarithmic in the normal \(R/P-\tau\); there is no extra slope-dependent factor.

For the \(P=0\) section, do not divide by \(h_7\). Use the unredivided nonnegative test \(R\) and projective gauge \(R=1\). For positive heights \(W=R\) on this section and the coordinates are \(T_1,T_2,T_3,S\). At \(h_7=0,\ h_8>0\) with the other five tests strict, locality of this section persists: \(M=-h_8P\) forces \(P=0\), and arbitrary nonnegative surviving tests with \(P=0\) satisfy every source inequality. Only the \(P\) chamber reaches such a point. Its full form extends with \(d\log h_7\wedge d\log h_8\) as the base factors, since the two-height wedge equals \(d\log h_7\wedge d\log\tau\). The \(h_7\) residue is the unit projective four-simplex in \((R,T_1,T_2,T_3,S)\) over \(\omega_{2,5}\wedge d\log h_8\). This is a direct normalization on the real column-7-zero face, not just the residue of the direction-line fixture.

The [symbolic replay](../script/check-interval-height-chamber.py) checks the gauge Jacobians and the switch between the \(S\) and \(P\) sections. The source-minor and projected-rank audits at both wall patches are in the [prior replay](../script/check-interval-triple-height.py). These formulas give a family over the angular base, not a global choice of target frame or a proof of the original \(m=4\) recursion.
