# Repeated crossing action

Date: 2026-11-28. This note examines only the actual two occupation
sheets \(T_{111}\) and \(P_{004}\), with switches permitted only
where their principal potentials coincide. It proves a useful
exclusion for a subclass of repeated crossings and a local
obstruction to a different, stronger deletion argument.
It does not prove that the known one-switch connector minimizes
over every finite switching pattern.

The one-switch action, its actual characteristic, and the full
shape contraction are those of
[the forbidden path](forbidden-path.md). No lower occupation
branch or nonresonant jump is introduced.

## Potentials and crossing class

On the actual isosceles plane use
\[
 U_T=\sqrt2u+\sqrt2\sqrt{u^2+3v^2}
                 +\frac{j^2}{2}(u^{-2}+v^{-2}),\qquad
 U_4=4\sqrt2u+\frac{j^2}{2}(u^{-2}+v^{-2}),
\tag{R.1}
\]
with \(j^2=3/4,\ E=9/2\). The kinetic metric is
\(du^2+dv^2\). Their true crossing is
\[
 q_c=(c/\sqrt2,2c/\sqrt3),\qquad
 v=\kappa u,\qquad \kappa^2=8/3 .
\tag{R.2}
\]
The whole crossing is forbidden. Its potential is
\[
 U_{\rm cr}(c)=4c+\frac{33}{32c^2}>E.
\tag{R.3}
\]
Below, sheetwise length always means the actual Agmon length
\(\int\sqrt{2(U_i-E)_+}\,ds\). A path starts at the triangle
well on \(T\), ends at the \(P_4\) sea on \(P_4\), and changes
sheet only on the genuine crossing.

The first result applies to paths whose switching points lie on
the isosceles line (R.2). Their individual segments may even use
full shape space: the previously proved full shape contraction
fixes these endpoints, so the same action calibrations apply.
It does not reduce arbitrary scalene switching points to this
ordered list.

## An exact alternating calibration

Let \(S_T(q)\) be the actual triangle action from the well and
\(S_P(q)\) the actual \(P_4\) action to its sea, extended by zero
on the sea. The forbidden-path proof establishes
\[
 {\cal S}_*=\min_{c>0}\{S_T(q_c)+S_P(q_c)\},
 \qquad
 G(c)=S_T(q_c)+S_P(q_c)-{\cal S}_* .
\tag{R.4}
\]
The function \(G\) is nonnegative and strictly convex, has its
unique zero at the synchronized scale \(c_*\), and decreases
before that point and increases afterward.

Consider any finite path with \(N=2m+1\) switches at
\(q_{c_1},\ldots,q_{c_N}\), beginning on \(T\) and ending on
\(P_4\). On every triangle piece the length is at least the
increase of \(S_T\). On every \(P_4\) piece it is at least the
decrease of \(S_P\). These are the ordinary same-sheet distance
inequalities; they require no assumption about the direction of
the path inside either sheet. Summing them gives
\[
 \boxed{
 {\cal L}\ \ge\ {\cal S}_*
       +G(c_1)-G(c_2)+G(c_3)-\cdots-G(c_{N-1})+G(c_N).
 }
\tag{R.5}
\]
For example the three-switch formula is
\[
 {\cal L}\ge {\cal S}_*+G(c_1)-G(c_2)+G(c_3).
\tag{R.6}
\]
The negative signs cannot be dropped merely because \(G\ge0\).

There is nevertheless a genuine repeated-crossing exclusion.
If the sequence \(c_1,\ldots,c_N\) is monotone in either
direction, then \(G(c_i)\) is a nonnegative single-valley
sequence. For every odd-length sequence of that form,
\[
 \sum_{i=1}^N(-1)^{i+1}G(c_i)\ge\min_iG(c_i)\ge0.
\tag{R.7}
\]
To verify this, pair adjacent terms on each side of a minimum:
on the decreasing side the earlier positive term dominates
the following negative one, and on the increasing side the
later positive term dominates the preceding negative one.
If the minimum has odd index, it is the unpaired term. If it
has even index, retain its two odd neighbors; their sum minus
the minimum is at least the minimum. All other pairs remain
nonnegative.

Consequently
\[
 \boxed{\text{Every such monotone-scale repeated-switch path
 has action at least }{\cal S}_*.}
\tag{R.8}
\]
In particular a three-switch path is excluded from improving
the action whenever \(c_2\) lies between \(c_1\) and \(c_3\).
This conclusion permits genuine repeated sheet changes; it
does not assume that the normal crossing coordinate is monotone.

Equality adds no new minimizing connector. Strict convexity
forces every vanishing paired difference in (R.7) on a
monotonic wing to have equal adjacent scales. A corresponding
same-sheet excursion must then have zero action to attain
(R.5); since its endpoint lies on the strictly forbidden crest,
it is a zero-length excursion. Removing these degenerate
switch pairs leaves the unique zero \(G(c_*)=0\).
The remaining triangle and \(P_4\) calibrations are the unique
segments already identified in the one-switch proof.

This pays the isosceles monotone-scale subclass. It does not
prove that an arbitrary minimizing switching pattern has a
monotone list of crest scales.

## Why uniform same-sheet distance domination fails

A stronger proposed deletion would compare the two same-sheet
distances between every pair of crest points. Neither possible
uniform ordering is true for the actual potentials.

At \(q_c\) use the unit tangent and normal
\[
 e=\frac{(\sqrt3,2\sqrt2)}{\sqrt{11}},\qquad
 n=\frac{(-2\sqrt2,\sqrt3)}{\sqrt{11}} .
\tag{R.9}
\]
The normal points to the \(P_4\)-lower side. Direct
differentiation of (R.1) gives
\[
 g_T:=\partial_nU_T
   =\frac{165/(32c^3)-4/3}{\sqrt{11}},\qquad
 g_4:=\partial_nU_4
   =\frac{165/(32c^3)-16}{\sqrt{11}}.
\tag{R.10}
\]
In particular
\[
 \boxed{g_4^2-g_T^2=\frac{208}{9}-\frac{55}{4c^3}.}
\tag{R.11}
\]
For
\[
 \frac{165}{512}<c^3<\frac{495}{128},
\tag{R.12}
\]
one has \(g_T>0>g_4\).
Thus the actual short triangle geodesic between nearby crest
endpoints bends into the triangle-lower side, while the short
\(P_4\) geodesic bends into the \(P_4\)-lower side. The
comparison below concerns legitimate excursions on the two
specified sheets, not an off-resonance change of sheet.

Here is the local distance calculation. Let the endpoints be
\(q_c\pm(h/2)e\), with \(h>0\) their tangential arclength
separation, and put
\[
 n_0(c)=\sqrt{2(U_{\rm cr}(c)-E)}>0.
\]
In normal coordinates \((x,y)\), the two refractive densities
\(\sqrt{2(U_i-E)}\) agree at \(y=0\), including all tangential
derivatives. Their normal derivatives at the midpoint are
\(g_i/n_0\). The minimizing short graph has
\[
 y_i(x)=\frac{g_i}{2n_0^2}
              (x^2-h^2/4)+O(h^3).
\tag{R.13}
\]
It is an actual metric geodesic, equivalently a zero-energy
Euclidean characteristic after reparametrization. Smooth
positive metric density makes the short geodesic unique in a
fixed small neighborhood; any path leaving that neighborhood
has a positive length independent of \(h\), so cannot replace
it when \(h\) is small. Under (R.12), its normal curvature has
the displayed strict sign throughout the short segment, which
places it wholly on the corresponding lower side.

Expanding the length functional gives a common tangential
term plus
\[
 \int_{-h/2}^{h/2}
       \left(\frac{g_i}{n_0}y
                    +\frac{n_0}{2}(y')^2\right)dx
       =-\frac{g_i^2}{24n_0^3}h^3 .
\tag{R.14}
\]
Therefore the actual same-sheet distances satisfy
\[
 \boxed{
 d_T(q_c-he/2,q_c+he/2)-d_4(q_c-he/2,q_c+he/2)
  =\frac{208/9-55/(4c^3)}{24n_0(c)^3}h^3+O(h^4).
 }
\tag{R.15}
\]
The full shape distances have the same values for these
endpoints: the actual isospectral contraction fixes both
endpoints and decreases either sheet's length.

The coefficient changes sign at
\[
 c_{\rm bal}^3=\frac{495}{832}.
\tag{R.16}
\]
Two exact examples inside (R.12) are
\[
 \begin{array}{c|c|c}
 c&g_4^2-g_T^2&\text{short-distance ordering}\\ \hline
 4/5&-8627/2304&d_T<d_4\\
 9/10&3098/729&d_4<d_T .
 \end{array}
\tag{R.17}
\]
These strict inequalities hold for every sufficiently small
positive \(h\) at the indicated center.
They rule out both \(d_T\le d_4\) on all crest pairs and
\(d_4\le d_T\) on all crest pairs. A triangle-inequality
deletion that requires either ordering cannot be used to
remove all repeated crossings.

## The exact remaining geometry

The local result is not a counterexample to the global
one-switch minimum. Shorter distances for a particular
crest-to-crest excursion do not show that a complete
well-to-sea path with three or more switches beats
\({\cal S}_*\). In particular concatenating two short
excursions is not automatically stationary at their shared
crest point.

For three isosceles switch points, the remaining comparison
can be written explicitly. Define the nonnegative same-sheet
calibration defects
\[
 \begin{split}
 \Delta_4(c_1,c_2)
   &=d_4(q_{c_1},q_{c_2})
                       +S_P(q_{c_2})-S_P(q_{c_1}),\\
 \Delta_T(c_2,c_3)
   &=d_T(q_{c_2},q_{c_3})
                       +S_T(q_{c_2})-S_T(q_{c_3}).
 \end{split}
\tag{R.18}
\]
Allowing unrestricted same-sheet distances only makes this
comparison more favorable to a possible repeated path.
The corresponding total cost is exactly
\[
 {\cal S}_*+G(c_1)-G(c_2)+G(c_3)
                    +\Delta_4(c_1,c_2)+\Delta_T(c_2,c_3).
\tag{R.19}
\]
When the scale turns, \(c_2\) can lie outside the interval
between \(c_1\) and \(c_3\). The previous convex-action proof
does not supply
\[
 \Delta_4(c_1,c_2)+\Delta_T(c_2,c_3)
       \ \ge\ G(c_2)-G(c_1)-G(c_3).
\tag{R.20}
\]
Nor can (R.20) be replaced by either of the simpler uniform
distance orderings, by (R.17).

Thus one concrete unresolved class consists of isosceles
repeated crossings whose crest-scale sequence turns back.
General scalene switching points also require their own
reduction; the monotone-scale calibration has not paid that
step. Within the monotone isosceles subclass, repeated
crossings have now been excluded from improving the action.
For the remaining classes, no lower-action counterexample or
global deletion theorem is asserted.

The consequence for the spectral route is limited but
important: the proved one-switch connector remains available,
while other coherent paths cannot be dropped by an unproved
uniform same-sheet distance comparison.
