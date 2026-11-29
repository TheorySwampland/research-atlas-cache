# Low sheet energy

Date: 2026-11-29. This note classifies the complete neutral
occupation sheets that can meet the actual rotating-well principal
energy. It retains every decoration, both triangle circulations and
the complete Cartan module. The result concerns the principal symbol
of each fixed complete finite-occupation system in the ordinary
parent type \((k,k,0,0)\). It is not an outgoing inverse or an exact
child spectral decomposition.

The useful conclusion is that the only potentially characteristic
sheets near the well energy are the vacuum, the three two-quantum
pair sheets, the three four-quantum pair sheets, and the complete
triangle sheet. All other occupation sheets have a uniform strict
principal potential gap. Among the retained sheets, the triangle is
the only one with trapped principal motion.

## Actual common angular principal symbol

Use the unit-side normalization of [forbidden shore match][shore],
\[
 j^2=\frac34,\qquad \epsilon k=j,\qquad E_0=\frac92.
\tag{L.1}
\]
It is the homothetic normalization of the actual scale
\(X=L(b+\epsilon t)\), \(\epsilon=L^{-3/2}\), in
[the occupied rotating well][well]. It does not change the
Hamiltonian or select a different angular constraint.

Let \(Q=(x,y)\), \(G=Q^tQ>0\), and let \(a,b,c\) be the three
root lengths. For a neutral occupation vector
\(n=(n_a,n_b,n_c)\), set
\[
 W_n=n_a a+n_b b+n_c c,\qquad
 C_j(G)=\frac{j^2}{2}\operatorname{tr}G^{-1},\qquad
 U_n(G)=W_n(G)+C_j(G).
\tag{L.2}
\]
The symmetric shape covector is defined by
\(df=\operatorname{tr}(\Xi\,dG)\).
For every fixed complete cutoff \(M\), the actual principal symbol
on its \(n\)-fiber is
\[
 \boxed{p_n(G,\Xi)
   =\bigl[2\operatorname{tr}(G\Xi^2)+U_n(G)\bigr]I.}
\tag{L.3}
\]

Here is why the same centrifugal term applies to every fixed
occupation, not just to \(111\). The complete \(N\le M\) fast and
Cartan fiber has a finite set of bounded Spin(7) weights. For each
integer weight \(\tau=(a_\tau,b_\tau,0)\), the parent branching in
(W.22)--(W.25) of [the well][well] has
\[
 b_\tau\le\ell\le a_\tau,\qquad
 K_{ij}=(k^2+6k)\delta_{ij}I+O_\tau(1),\qquad
 M_{12}=O_\tau(1).
\tag{L.4}
\]
The multiplicity stabilizes once \(k\) exceeds the finite weight
bound. Half-integer stabilizer types have no component in this
ordinary integer parent representation; the physical projection is
performed on the complete fiber.
The argument of (W.22)--(W.25) uses only this weight bound, so it
applies to the finite union of types for any fixed \(M\).
Fast and Cartan rotation generators are bounded on that fiber.
Their cross terms with parent angular generators cost at most
\(\epsilon^2O_M(k)=O_M(\epsilon)\); moving shape-frame terms have
the same or lower order on bounded semiclassical momentum patches.
Together with the exact fast square
\(H_f=aN_a+bN_b+cN_c\), this proves (L.3).

Thus the remainder in this principal statement is locally
\(O_M(\epsilon)\) on each compact regular slow phase patch.
It is not claimed uniform for \(M\) growing with \(k\), or toward
a noncompact hierarchy. The complete high-fast weighted inverse
in [full fast remainder][remainder] is a separate actual operator
statement; it is not replaced by (L.3).

## Neutral occupation and the triangle minimum

For the oriented roots \(12,23,31\), neutrality and the
creation/annihilation count give
\[
 q_a=q_b=q_c,\qquad q_r\equiv n_r\pmod2,\qquad |q_r|\le n_r.
\tag{L.5}
\]
These are the actual constraints (W.5)--(W.6) of [the well][well].
In particular the three occupation numbers have the same parity.

Write \(P=a+b+c\) and \(U_T=P+C_j\). The exact triangle identities
\[
 \operatorname{tr}G=\frac{a^2+b^2+c^2}{3},\qquad
 P^2\operatorname{tr}G^{-1}\ge36
\]
give
\[
 \min_{G>0}U_T(G)
 =\frac32(36j^2)^{1/3}=\frac92.
\tag{L.6}
\]
Equality is attained only at \(G=I/2\), where \(a=b=c=1\).
The equality and its uniqueness are the full Gram argument in
(W.17)--(W.18), rather than an isosceles restriction.

The triangle potential is proper on the positive Gram cone.
Indeed \(U_T\le A\) implies
\[
 \operatorname{tr}G\le\frac{A^2}{3},\qquad
 \lambda_{\min}(G)\ge\frac{j^2}{2A}.
\tag{L.7}
\]
The first bound follows from \(P^2\ge3\operatorname{tr}G\);
the second follows from \(C_j\le A\).
These bounds also show why a strict positive root or triangle
defect cannot approach zero on a bounded triangle-energy set.

## Uniform exclusion above the well

The following stronger numerical separation is convenient:
\[
 \boxed{\inf_{G>0}U_n(G)>\frac{21}{4}}
\tag{L.8}
\]
for every neutral \(n\) outside
\[
 \boxed{\;
 000,\quad 200,\ 020,\ 002,\quad
 400,\ 040,\ 004,\quad111 .
 \;}
\tag{L.9}
\]
There is one positive uniform margin in (L.8) for all the excluded
occupation vectors in the common principal model. The proof reduces
to finitely many minimal patterns, as follows.

### Odd occupation

If the occupations are odd and \(n\ne111\), then for at least one
root \(r\),
\[
 U_n\ge U_T+2r.
\tag{L.10}
\]
For any one root of length \(r\), rotate the Jacobi color coordinates
so that \(r^2=2G_{11}\). The elementary positive-matrix bound
\(\operatorname{tr}G^{-1}\ge1/G_{11}\) yields
\[
 C_j(G)\ge\frac{j^2}{r^2}.
\tag{L.11}
\]
If \(U_n\le21/4\), then \(r\ge1/\sqrt7\), whereas (L.6),(L.10)
would give
\[
 U_n\ge\frac92+\frac2{\sqrt7}>\frac{21}{4};
\]
the last strict inequality is \(4/7>9/16\). This is a contradiction.
The three minimal potentials \(U_T+2r\) are proper by (L.7), so each
attains its minimum. Their finite minimum consequently has a strict
positive margin above \(21/4\).

### At least two even occupied roots

Such a vector has
\[
 W_n\ge2(a+c)
\tag{L.12}
\]
after a root relabeling. Its full shape minimum can be calculated
without imposing an isosceles constraint. Put \(a=\eta c\), and let
\(z\in(-1,1)\) be the cosine between oriented side vectors chosen
so that the third length satisfies \(b^2=a^2+c^2+2ac z\).
The Gram identities give
\[
 \operatorname{tr}G^{-1}
 =\frac{2(\eta^2+1+\eta z)}
        {c^2\eta^2(1-z^2)}.
\tag{L.13}
\]
Its unique angular minimum is
\[
 z_*=\frac{-(\eta^2+1)+\sqrt{\eta^4+\eta^2+1}}{\eta},
 \qquad
 \min_z\operatorname{tr}G^{-1}=\frac{F(\eta)}{c^2},
\]
\[
 F(\eta)=\frac{\eta^2+1+\sqrt{\eta^4+\eta^2+1}}{\eta^2}.
\tag{L.14}
\]
The other critical root lies outside \((-1,1)\), and the expression
diverges at both endpoints. Minimizing over the positive scale \(c\)
therefore gives
\[
 \inf_G[2(a+c)+C_j]^3
 =\frac{27j^2}{2}\inf_{\eta>0}(1+\eta)^2F(\eta).
\tag{L.15}
\]
With \(t=\eta+\eta^{-1}\ge2\), the last factor is
\[
 (1+\eta)^2F(\eta)
 =(t+2)\bigl(t+\sqrt{t^2-1}\bigr).
\]
It is strictly increasing in \(t\), and its minimum is
\(4(2+\sqrt3)\). Consequently
\[
 \boxed{\inf_G[2(a+c)+C_j]^3
       =54j^2(2+\sqrt3)
       =\frac{81}{2}(2+\sqrt3)
       >\left(\frac{21}{4}\right)^3.}
\tag{L.16}
\]
All three choices of the two occupied roots have the same bound.

### One even occupied root

If precisely one root has occupation \(N=2m>0\), (L.11) gives
\[
 U_{N,r}\ge Nr+\frac{j^2}{r^2}.
\]
The infimum is sharp: take diagonal \(G\) in that root's Jacobi
coordinates and send the spectator Gram entry to infinity.
Thus
\[
 \boxed{\inf_G U_{N,r}
       =3\left(\frac{N^2j^2}{4}\right)^{1/3}.}
\tag{L.17}
\]
For \(N\ge6\), this is at least
\((9/2)2^{1/3}>21/4\), since \(2>(7/6)^3\).
The \(N=2,4\) infima are strictly below \(9/2\) and must be retained.
These are infima of occupied principal symbols under the specified
parent angular scaling. They are not asserted to be exact SU(2)
eigenvalues, binding energies, or exact scattering thresholds.

The three cases exhaust (L.5). Taking the minimum of the three odd
base patterns, the two-root bound, and the \(N=6\) bound proves the
uniform assertion in (L.8).

## A separation within the retained pair sheets

The same full-angle calculation gives a useful additional fact near
the actual well energy. For two distinct occupied roots,
\[
 \boxed{
 \inf_G\max(U_{4,c},U_{2,a})^3
       =\frac{81}{8}(5+\sqrt{21})>
          \left(\frac92\right)^3.}
\tag{L.18}
\]
Indeed, after (L.14), the cube of the minimum is
\[
 \frac{27j^2}{8}
       \inf_{\eta>0}\max(4,2\eta)^2F(\eta).
\]
For \(\eta\le2\), \(F\) strictly decreases; for \(\eta\ge2\),
\(\eta^2F\) strictly increases. The minimum is at \(\eta=2\),
giving (L.18). The final inequality is \(\sqrt{21}>4\).
Similarly,
\[
 \boxed{
 \inf_G\max(U_{4,c},U_{4,a})^3
       =\frac{81}{2}(2+\sqrt3).}
\tag{L.19}
\]
Here the minimum occurs at \(\eta=1\).

Thus for
\[
 e<e_{42}:=\left[\frac{81}{8}(5+\sqrt{21})\right]^{1/3},
\tag{L.20}
\]
the configuration sublevels of a four-quantum pair and a
two-quantum pair on a different root are disjoint. Distinct
four-quantum pair sublevels are also disjoint. The actual energies
\(e=9/2+O(\epsilon)\) lie in this range for sufficiently small
\(\epsilon\).
This is a full scalene statement. It explains why the mandatory
\(P_{004}/(P_{200}\oplus P_{020})\) crossing is forbidden; it does
not remove that crossing from the tunneling calculation.

The vacuum and different occupations on the same root can have
overlapping configuration sublevels. Their characteristic sets at
the same \((G,\Xi)\) are nevertheless separated by their nonzero
fast energy difference. Distinct two-quantum pair sheets can cross
on the real characteristic set and must remain a complete coupled
cluster.

## Principal escape of every retained nontriangle sheet

There is an actual full-shape nontrapping statement for each
retained pair sheet separately. In orthonormal Jacobi coordinates
adapted to its occupied root,
\[
 \widetilde p_{N,r}
   =\frac12|p_x|^2+N\sqrt2|x|
                         +\frac12|p_y|^2.
\tag{L.21}
\]
This is the same unreduced principal Hamiltonian used for \(N=4\)
in (S.13) of [the outgoing shore][outgoing]. Its spectator motion is
exactly
\[
 p_y(t)=p_y(0),\qquad y(t)=y(0)+t p_y(0).
\tag{L.22}
\]
The prescribed rank-four angular momentum is
\(J=x\wedge p_x+y\wedge p_y\), with its two nonzero singular
values equal to \(j\). It forces \(p_y\ne0\): otherwise \(J\)
would have rank at most two. More quantitatively,
\[
 \|y\wedge p_y\|\ge j,\qquad
 \|x\wedge p_x\|\ge j.
\tag{L.23}
\]
For example, subtracting the rank-two matrix \(x\wedge p_x\)
from \(J\) cannot have operator norm less than the third singular
value \(s_3(J)=j\). The other inequality is identical.

Hence every such trajectory escapes in both time directions in
the spectator coordinate. The internal coordinate remains bounded
above by its conserved internal energy, and away from zero by its
nonzero internal angular momentum. Reduction by the compact
angular stabilizer does not turn this escape into trapping.
The vacuum sheet is fully free; positive energy also makes its
configuration norm unbounded in both time directions.

These are complete flows on the fixed-\(J\) reduced manifold.
Indeed, at energy \(e>0\) the pair flow obeys
\[
 |p_x|,|p_y|\le\sqrt{2e},\qquad
 \frac{j}{\sqrt{2e}}\le |x|\le\frac{e}{N\sqrt2}.
\tag{L.24}
\]
The lower bound is (L.23), and the upper bound is its positive
linear potential. The central-force vector field is smooth on
this closed internal region, so it has no finite-time singularity.
The spectator solution is the complete affine line (L.22).
Both angular bivectors are conserved separately, hence so is the
original \(J\). If \(Q(t)\) lost rank, \(QP^t-PQ^t\) would have
rank at most two, contrary to that fixed \(J\). More quantitatively
the exact constrained kinetic minimum gives
\(\lambda_{\min}G(t)\ge j^2/(2e)\).
The vacuum flow is the complete affine motion of both columns;
the same rank argument keeps it in the regular Gram cone.

There is also a uniform compact residence estimate. If a pair
trajectory meets \(\operatorname{tr}G\le R^2\), then (L.23) at
that point gives \(|p_y|\ge j/R\). A straight line of this speed
spends at most \(2R^2/j\) units of time in \(|y|\le R\), and thus
at most that time in \(\operatorname{tr}G\le R^2\).
In the root-adapted shape coordinates its actual spectator escape
function is
\[
 a_r=y\cdot p_y=2(G_r\Xi_r)_{22},\qquad
 H_{p_{N,r}}a_r=|p_y|^2\ge\frac{j^2}{R^2}
       \quad\hbox{on }\operatorname{tr}G\le R^2.
\tag{L.25}
\]
Here \(G_r,\Xi_r\) are obtained by the orthogonal Jacobi change
adapted to root \(r\). The equality for \(a_r\) follows from
\(P=P_{\min}+2Q\Xi\), with \(Q^tP_{\min}=0\); it therefore
uses the actual reduced symplectic structure.
For the vacuum the full dilation is \(a_0=2\operatorname{tr}G\Xi\)
and \(H_{p_0}a_0=2e\). Different binary partitions are allowed to
use different \(a_r\).

At energy \(E_0\), the only trapped principal set among (L.9) is
the triangle equilibrium \(G=I/2,\Xi=0\). In a sufficiently small
energy window above \(E_0\), only the triangle sheet has compact
energy motion. On the real sublevel \(p_n\le A\), every root length
has the absolute lower bound \(r\ge j/\sqrt A\), by (L.11).
This avoids a real collision at that fixed principal energy, but
does not bound short-to-long root ratios away from zero at infinity.

## Consequence and remaining operator requirement

The first-order cross-coupling between two retained pair sheets on
distinct roots is zero on every regular patch. Such a transfer
changes at least four charged fast occupation factors, whereas the
actual \(H_1\) has total fast/Clifford/covector degree at most three;
see the degree audit (C.44)--(C.57) of [the first crest][crest].
Thus the real-crossing two-quantum pair cluster has inter-root
coupling only from order \(\epsilon^2\) onward. Its complete
within-root Cartan, degeneracy and connection matrices remain.
Vacuum/pair and same-root different-occupation first-order blocks
are nonresonant on a fixed regular real energy patch; removing
them requires the usual compatible local change of frame.

These facts identify a concrete possible complement problem:
retain the vacuum and all three binary partitions with their
two- and four-quantum fibers, while the excluded multi-root
occupation has the gap (L.8). Each binary partition has its own
spectator escape function. There is no need to assume that one
scalar spectator function works for all three partitions.

No outgoing inverse is proved here. A finite scalar principal
classification and individual nontrapping flows do not establish
the domain, boundary values, or a uniform resolvent for the actual
matrix system. In particular the compact regular chart estimates
are not uniform along a binary hierarchy, the exact child spectrum
must be retained, and every finite low-band boundary datum remains
in the matching problem. The principal gap does not justify
discarding the forbidden bands or their coherent return.
The quantifier is always: first fix the complete \(M\), then take
\(k\to\infty\) with \(\epsilon k=j\). No conclusion about fast
occupation of order \(k\) is inferred from bounded-fast-spin
angular asymptotics.

[well]: occupied-rotating-well.md
[shore]: forbidden-shore-match.md
[outgoing]: rotating-well-outgoing-shore.md
[crest]: rotating-well-escape-crest.md
[remainder]: full-fast-remainder.md
