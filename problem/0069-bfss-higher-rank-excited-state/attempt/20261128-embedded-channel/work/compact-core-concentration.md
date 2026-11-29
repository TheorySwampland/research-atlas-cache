# Compact core concentration

Date: 2026-11-29. This note proves a concentration statement for
actual normalized eigenfamilies, rather than for the auxiliary well
quasimodes. It combines the actual finite-order columns of
[occupied rotating well][well], the global-form localization in
[regular collar moment][collar], and the complete principal-sheet
classification in [low sheet energy][sheet].

The conclusion does not exclude a family whose mass escapes to
infinity in the scaled configuration. It also does not identify an
exponentially accurate outgoing amplitude.

## Statement and normalization

Let
\[
 \|\Psi_\epsilon\|=1,\qquad
 {\mathscr H}_\epsilon\Psi_\epsilon=z_\epsilon\Psi_\epsilon,
 \qquad z_\epsilon\longrightarrow E_0=\frac92,\qquad
 \epsilon k=j=\frac{\sqrt3}{2}.
 \tag{C.1}
\]
The fields belong to the ordinary spatial parent type
\(\lambda_k=(k,k,0,0)\), with the actual gauge constraint and any
fixed compatible parity, color-conjugation and Weyl condition.
All Cartan and fast fermions are retained. An arbitrary vector in
the whole isotypic space is permitted; a single magnetic vector is
not selected.

Use the ordinary scaled configuration \(x=X/L\),
\(L=\epsilon^{-2/3}\). Let \({\cal W}\) denote the compact orbit of
commuting, equilateral configurations with Gram matrix \(G=I/2\).
For every compactly supported smooth configuration cutoff whose
support has positive distance from \({\cal W}\),
\[
                 \|\chi(x)\Psi_\epsilon\|\longrightarrow0.
 \tag{C.2}
\]
In a regular normal chart, the only possible compact slow
semiclassical mass is the complete \(111\) fast band at
\((G,\Xi)=(I/2,0)\). In particular neither a fixed high-occupation
tail nor a large slow momentum can conceal additional mass in a
fixed regular compact chart.

The coefficient of this possible well mass may be zero. Thus
(C.2) is a compact concentration theorem, not a global tightness
theorem.

## Compact Cartesian mass is regular

In the ordinary scaled variables the exact physical Hamiltonian is
\[
 {\mathscr H}_\epsilon
   =-\frac{\epsilon^2}{2}\Delta_x+
                     \epsilon^{-2}V_4(x)+V_F(x),
 \qquad V_4\ge0,\qquad \|V_F(x)\|\le C|x|.
 \tag{C.3}
\]
Take a smooth radial cutoff \(\chi_R(x)\). It is gauge and
Spin(9) invariant, so it preserves the parent isotype. The global
charge product rule, or the eigenfield IMS identity, gives
\(\mathfrak q_\epsilon[\chi_R\Psi_\epsilon]\le C_R\).
On its compact support \(V_F\ge-C_R\), and hence
\[
 \|\epsilon\nabla_x(\chi_R\Psi_\epsilon)\|^2+
 \epsilon^{-2}\int V_4(x)|\chi_R\Psi_\epsilon|^2\,dx
 \le C_R.
 \tag{C.4}
\]
This is an estimate for the actual global field. It follows first
on the physical core and then by form closure. In particular,
compact configuration mass has no unobserved high-momentum tail:
its semiclassical momentum tail is bounded by \(C_R/P^2\).

An ordinary positive semiclassical measure of these localized
fields is therefore supported on \(V_4(x)=0\), the commuting
locus. There are further exact angular restrictions. With
real skew angular momentum matrix \(J\), use the invariant
polynomials
\[
 I_2(J)=-\frac12\operatorname{tr}J^2=\sum_i\sigma_i^2,
 \qquad
 I_4(J)=\frac12\operatorname{tr}J^4=\sum_i\sigma_i^4.
 \tag{C.5}
\]
Here the \(\sigma_i\) are its four nonnegative singular parameters.
Take the quadratic central operator and the symmetrization of
\(I_4\) in the enveloping algebra, in these conventions.
Symmetrization is equivariant, so the latter is central and has
principal polynomial \(I_4\). Its central-character polynomial
has highest homogeneous term \(I_4\) on the Cartan algebra:
in a PBW ordering every commutation used to move a root generator
past another lowers the degree. Thus on \((k,k,0,0)\),
\[
 \epsilon^2c_2(k,k,0,0)=2j^2+O(\epsilon),\qquad
 \epsilon^4c_4(k,k,0,0)=2j^4+O(\epsilon).
 \tag{C.6}
\]
No convention-dependent lower-degree term affects these limits.

These identities can be passed to the ordinary measure without
assuming a Cartesian fourth Sobolev norm. On each fixed isotype
the angular generators act on the finite-dimensional magnetic
factor, with norm \(O(k)\), and the central operators act by
their exact scalars. The radial cutoff commutes with them.
Transfer each central differential operator to a compact
configuration-and-momentum test operator. That test operator
and the required finite derivatives are uniformly bounded
between the relevant semiclassical spaces. The limiting
distributional identities are consequently
\[
 V_4=0,\qquad I_2(J)=2j^2,\qquad I_4(J)=2j^4
          \quad\hbox{on the compact measure.}
 \tag{C.7}
\]
The total angular generator is orbital plus a fixed finite
Clifford matrix. After multiplication by \(\epsilon\), that
Clifford term has zero principal symbol. Thus \(J\) in (C.7)
is the actual orbital momentum map
\(J=\sum_a x_a\wedge p_a\).

At a commuting SU(3) configuration there are at most two
independent spatial Cartan vectors. If their span had dimension
at most one, \(J\) would have rank at most two, giving
\(I_4=I_2^2\), in contradiction with (C.7).
Their span therefore has dimension two. In this case
\(\operatorname{rank}J\le4\); (C.7) then forces its two nonzero
singular parameters to be exactly \(j,j\).
Every root displacement is nonzero because the two Cartan
vectors are independent. The configuration is in the regular
rank-two commuting stratum.

This statement also supplies a uniform compactness fact. On
any compact set of \((x,p)\), the closed constraint set (C.7)
has positive distance from the nonregular commuting strata.
Otherwise a convergent sequence would produce a forbidden
rank-at-most-two \(J\). After first controlling the momentum
tail by (C.4), the relevant compact mass can consequently be
covered by finitely many regular normal charts. No uniform
root-gap hypothesis has been imposed on the original family.

## The actual axis-to-normal comparison

The moment theorem in [regular collar moment][collar] is
initially stated in an exact fixed-axis spectral slice. It
cannot simply be identified with a Spin(9)-equivariant normal
projection. The following comparison pays this change.

Fix a buffered compact chart in the regular rank-two commuting
stratum, and an axis \(e\) for which the three projected root
gaps are uniformly nonzero. In its exact flat pullback let
\(P_{M,e}(b)\) be the complete oscillator cutoff. For a slow
cutoff supported in the buffered chart, (L.19),(L.22) of
[regular collar moment][collar] and the actual
\({\cal X}_\epsilon\) coercivity give
\[
 \|(\epsilon\nabla_b)\chi\psi_\epsilon\|+
 \|({\cal N}_e+1)^{1/2}\chi\psi_\epsilon\|\le C,
 \qquad
 \|(1-P_{M,e})\chi\psi_\epsilon\|^2\le\frac{C}{M+2}.
 \tag{C.8}
\]
No relation between \(M\) and \(\epsilon^{-1}\) is required
for this tail estimate.

Set \(v_{M,\epsilon}=P_{M,e}\chi\psi_\epsilon\).
For each fixed \(M\), its fast polynomial and derivative norms
of every fixed order are bounded; the same is true with one
slow semiclassical derivative. Indeed differentiating
\(P_{M,e}\) only produces finitely many additional Hermite
jets on this compact chart, and
\[
 \epsilon\nabla_bv_{M,\epsilon}
   =P_{M,e}\epsilon\nabla_b(\chi\psi_\epsilon)
                 +\epsilon(\nabla_bP_{M,e})\chi\psi_\epsilon .
 \tag{C.9}
\]
This use of the moving projection includes its derivative.

The exact transformation from the spectral slice to the
equivariant normal tube has, on bounded fast sets, the form
\[
 b_\perp=b_e+O(\epsilon^2|t|^2),\qquad
 t_\perp=A(b_e)t+O(\epsilon|t|^2).
 \tag{C.10}
\]
The first-order off-diagonal change is a gauge displacement:
its Cartan component is zero. Removing it therefore changes
the Cartan base only in second order. For one root the
leading fast map is the orthogonal projection from
\(e^\perp\) onto the normal space perpendicular to that
root's spatial displacement. It is invertible precisely
because the projected root gap is nonzero.
The leading density factor and the finite Clifford change
are included in its unitary implementation \(U_0(b)\).
This transformation is rootwise: it acts separately on
each root's spatial oscillator and fast Clifford variables,
without mixing root labels. It intertwines each normalized
root fast square \(H_{f,r}/r=N_r\), and therefore each root
occupation, not merely the sum \(H_f\). Consequently
\[
 U_0P_{M,e}U_0^*=P_{M,\perp}.
 \tag{C.11}
\]
This leading transformation is not asserted to be close to
the identity.

Let \(U_\epsilon\) be the exact coordinate, density and gauge
pullback. After imposing a fixed fast cutoff \(|t|\le R\),
the remaining change in (C.10), its density, and its Clifford
factor give
\[
 \|(U_\epsilon-U_0)v_{M,\epsilon}\|
       \le C_{M,R}\epsilon+o_R(1).
 \tag{C.12}
\]
Here \(o_R(1)\to0\) as \(R\to\infty\), uniformly in
\(\epsilon\). To see the powers directly, the base displacement
\(O(\epsilon^2t^2)\) costs
\(O(\epsilon)\|\epsilon\nabla_bv_{M,\epsilon}\|\);
the fast displacement costs \(O(\epsilon)\) times a finite
fast derivative norm. All density and fermion errors cost
\(O(\epsilon)\) times a finite fast weight. If a spatial
body frame is used after angular reduction, its change is
also \(O(\epsilon^2t^2)\); its parent generator is \(O(k)\),
so it again costs \(O(\epsilon)\) because \(\epsilon k=j\).
The fast tails are controlled by the finite Hermite bounds.
All estimates are first made with fixed \(M,R\), then
\(\epsilon\to0\), then \(R\to\infty\).

The same coordinate calculation shows a uniform one-derivative
semiclassical bound for the transformed, fast-truncated
\(v_{M,\epsilon}\). It follows that these finite-\(M\)
approximants have no large slow-momentum mass. Combining this
with (C.8) proves both facts needed below:

* every fixed regular compact mass is detected by finitely
  many intrinsic normal occupations, up to a tail made
  arbitrarily small by choosing \(M\);
* after that choice, its large slow-momentum tail is made
  arbitrarily small by a fixed momentum cutoff.

The order of choices is \(M\), then the fast and slow cutoffs,
then \(\epsilon\to0\). No uniform estimate for \(M\sim k\)
is used. Nor is an axis-slice projection assumed to commute
with Spin(9); equivariance is imposed in the normal tube.

## Complete local clusters and actual columns

Consider a real characteristic point in a regular compact
slow phase chart. [Low sheet energy][sheet] proves that its
possible neutral occupations are only
\[
 000,\quad 200,020,002,\quad400,040,004,\quad111.
 \tag{C.13}
\]
The corresponding reduced principal symbols are the actual
full-Gram symbols
\[
 p_n(G,\Xi)=2\operatorname{tr}(G\Xi^2)
       +n_aa+n_bb+n_cc+\frac{j^2}{2}\operatorname{tr}G^{-1}.
 \tag{C.14}
\]
At a real crossing retain the complete set of fast fibers
with that fast energy, including every decoration. Its
orthogonal projector \(\Pi_{\cal C}\) is smooth on a
sufficiently small chart, and its fast spectrum is separated
from the whole omitted spectrum by a positive gap.
Distinct two-quantum roots can meet and are retained together.
The uniform allowed-region separation in (L.18)--(L.20) of
[low sheet energy][sheet] rules out real \(4/2\) and \(4/4\)
crossings on different roots near \(E_0\).
The equality \(2a=a+b+c\) would be a collinear triangle,
so a pair and the triangle do not meet at a regular real
characteristic point. Vacuum is separated from every positive
occupation there.

The construction (W.29a)--(W.33) of [occupied rotating well][well]
extends to \(\Pi_{\cal C}\) with one explicit change:
the off-cluster homological equation is a Sylvester equation.
In the complete occupation basis its entries are divided by
\(W_m-W_n\), \(n\in{\cal C},m\notin{\cal C}\).
No divisor between two retained roots is used. All these
off-cluster divisors are bounded away from zero on the chart.
Each coefficient or parameter derivative raises the fast
Hermite degree only a finite amount; the inverse preserves
those finite jets. The idempotence correction, finite Gram
correction and symmetry-preserving differential realization
are exactly those in (W.30)--(W.33).

For every prescribed finite \(N\) this gives an actual column
\(J_\epsilon^{[N]}\) and a formally Hermitian finite-order
effective expression \(K_\epsilon^{[N]}\), with
\[
 \|({\mathscr H}_\epsilon J_\epsilon^{[N]}
               -J_\epsilon^{[N]}K_\epsilon^{[N]})f\|
       \le C_N\epsilon^{N+1}\|f\|_{H_\epsilon^{s_N}} .
 \tag{C.15}
\]
The column includes a fast tube cutoff. Its derivatives have
arbitrarily small polynomial errors because its output is a
finite sum of uniformly Schwartz Hermite jets. It retains
slow support. The remainder is for the actual reconstructed
Hamiltonian, not just its formal symbol.

The restriction to \((k,k,0,0)\) is also uniform: the finite
covariant words in (W.34a),(W.36a) have
\(\epsilon\,d\rho_k(M)=O(1)\), and only finitely many fast
and stabilizer types occur at each chosen order. Their
multiplicity stabilizes. These arguments apply to a complete
local cluster just as to the triangle. Physical finite-group
conditions can be kept throughout; on an ordered root cover
they are imposed equivariantly.

## Adjoints on the same global eigenfield

Define \(u_\epsilon^{[N]}=(J_\epsilon^{[N]})^*\Psi_\epsilon\)
as a distribution on the reduced cluster bundle. Taking
the adjoint of (C.15), using the actual equation (C.1), gives
\[
 (K_\epsilon^{[N]}-z_\epsilon)u_\epsilon^{[N]}
        =r_\epsilon^{[N]},\qquad
 \|r_\epsilon^{[N]}\|_{H_\epsilon^{-s_N}}
                    \le C_N\epsilon^{N+1}.
 \tag{C.16}
\]
Only the global \(L^2\) norm of \(\Psi_\epsilon\) is used.
No high-fast graph norm of that eigenfield is assumed.
Slow cutoffs are constant on the inner chart; their sources
are outside the tests in (C.16).

An uncut differential adjoint is not declared \(L^2\)-bounded.
For every compact slow phase cutoff \(A_\epsilon\), however,
\[
 \|A_\epsilon u_\epsilon^{[N]}\|\le C_A,\qquad
 \|A_\epsilon(u_\epsilon^{[N]}-u_\epsilon^{[0]})\|
                                      \le C_A\epsilon.
 \tag{C.17}
\]
These estimates follow by moving the column to the adjoint
test: \(J_\epsilon^{[N]}A_\epsilon^*\) is bounded on \(L^2\),
and its difference from \(J_\epsilon^{[0]}A_\epsilon^*\)
is \(O(\epsilon)\), by the finite-graph estimates.

All current calculations below are made with compact phase
tests and buffered cutoffs. They are consequently well-defined
for (C.16). A compact phase operator maps its distributions
into every needed finite semiclassical Sobolev space; residuals
of order \(O(\epsilon^{N+1})\) are therefore \(o(\epsilon)\)
after pairing when \(N\ge1\). The formal high derivative order
of an uncut \(K_\epsilon^{[N]}\) causes no extra assumption.

## Root-wise trace propagation retains coherence

The principal support consequence of (C.16) is
\[
             \operatorname{supp}\mu_n\subset\{p_n=E_0\}.
 \tag{C.18}
\]
Use a positive matrix-valued measure on each full cluster,
then take its diagonal root-band traces to define \(\mu_n\).
This includes all internal degeneracies and every magnetic
component.

The only regular real crossing that requires separate
attention is between two or three \(N=2\) roots. In the
actual oscillator frame its first subprincipal off-diagonal
block is zero:
\[
          (K_1)_{n,m}=0\quad(n\ne m,\ n,m
                     \hbox{ distinct two-quantum roots}).
 \tag{C.19}
\]
The endpoint occupation distance is four. Every first-order
Hamiltonian coefficient has at most three charged fast
factors, including the cubic potential, Yukawa, constrained
momentum and frame terms. Quadratic Berry terms also cannot
bridge that distance. The first effective coefficient is
the complete compression of those terms; an off-cluster
commutator has no retained-retained block. Restricting the
parent and unitarizing its finite multiplicity metric do
not create this entry: the leading occupation summands are
orthogonal, and this unitarization is block diagonal in them.
Terms from the next full order remain \(O(\epsilon^2)\)
on the compact reduced phase chart.

For a test \(A=a(G,\Xi)I\) in one root block and zero in the
others, the subprincipal within-root matrix commutes with
that test. Equation (C.19) removes the possible order-one
cross-root current after dividing by \(\epsilon\). Thus
the actual commutator identity from (C.16) gives
\[
                        \int H_{p_n}a\,d\mu_n=0 .
 \tag{C.20}
\]
No off-diagonal measure has been set to zero to obtain this
identity. Possible cross-root coherence at the crossing
remains in the full matrix measure; its Hamiltonian
coefficient starts at order \(\epsilon^2\), and therefore
does not enter this leading trace current.
For an isolated root, vacuum, or triangle band the same
trace argument applies without the crossing qualification.

## Finiteness and the root label

The limiting measures used in (C.20) have finite total mass.
This needs a norm statement, not just a chartwise bound
depending on the chart.

In the exact normal pullback the leading fast projections
are pointwise orthogonal. On a compact normal base, the
sum of the complete leading projections under consideration
is a contraction. With the exact angular \(L^2\) norm this
remains a contraction on the physical isotypic space.
The isotypic decomposition is
\(V_{\lambda_k}\otimes{\cal M}_{k}\); all observables here
act as the identity on \(V_{\lambda_k}\).
Summing over an orthonormal magnetic basis therefore gives
a positive density matrix on the finite-fiber multiplicity
space with trace at most the norm of the original field.
No pure magnetic state or loss of magnetic coherence is
required.

The normal construction is intrinsic; overlapping normal
charts describe the same bundle projections. A scalar
square partition, \(\sum_i\chi_i^2=1\) on the tested compact
set and \(\sum_i\chi_i^2\le1\) globally, and a finite compact phase partition
give, in the limit, the contraction bound
\[
          \sum_n\mu_n(T^*{\cal G}_{\rm reg})\le1 .
 \tag{C.21}
\]
One first proves the bound on each fixed compact phase set,
where the actual column differs from its leading inclusion
by (C.17). Then exhaust the phase space. Constants of the
vanishing errors may depend on that fixed compact set;
they do not enter the limiting bound one. Global tightness
is not needed.

For a single root use the ordered-center cover and divide
its measure by its finite permutation multiplicity, as in
the exact slice normalization. Root labels then stay fixed
along their Hamilton flow. The physical Weyl relations
identify the resulting measures equivariantly. Equivalently
one can work with their finite disjoint union downstairs.
Either construction gives finite measures, and does not
turn an escaping root trajectory into a trapped one.

## Complete nontriangle flow removes its measure

The single-root Hamiltonians in [low sheet energy][sheet]
have the actual unreduced form
\[
 \widetilde p_{N,r}
       =\frac12|p_x|^2+N\sqrt2|x|+\frac12|p_y|^2 .
 \tag{C.22}
\]
The fixed rank-four angular momentum implies
\(|y\wedge p_y|\ge j\). Consequently \(p_y\ne0\) and
\(y(t)=y(0)+tp_y\). The internal motion is complete,
bounded and separated from its singular origin. The Gram
cone stays regular because
\(\lambda_{\min}G\ge j^2/(2E_0)\).
The vacuum is complete free motion of both Jacobi columns.
These statements hold for the full shape flow, not just an
isosceles restriction.

There is a useful quantitative form. Any pair trajectory
spends at most \(2R^2/j\) total time in
\(\operatorname{tr}G\le R^2\), by (L.23)--(L.25) of
[low sheet energy][sheet]. For the vacuum the corresponding
free residence bound is \(2R/\sqrt{2E_0}\).
Let \(\mu_n\) be one of the finite invariant measures in
(C.20),(C.21). Flow invariance and Tonelli's theorem give
\[
 \begin{split}
 2T\,\mu_n\{\operatorname{tr}G\le R^2\}
 &=\int\!\int_{-T}^{T}
       {\bf1}_{\{\operatorname{tr}G\le R^2\}}(\Phi_tz)
                                    \,dt\,d\mu_n(z)\\
 &\le C_R\,\mu_n(T^*{\cal G}_{\rm reg}).
 \end{split}
 \tag{C.23}
\]
Sending \(T\to\infty\), and then exhausting the regular
phase space, proves \(\mu_n=0\) for every pair and vacuum
sheet. This argument does not demand a uniform positive
relative energy over all binary trajectories.

## The remaining compact mass

All other neutral occupation sheets have the uniform
principal potential gap proved in [low sheet energy][sheet].
Their local measures vanish by (C.18). The complete triangle
has the unique minimum \(E_0\) at \(G=I/2\), and positive
shape kinetic energy. Hence its real energy surface at
\(E_0\) is just that minimum. The only possible regular
compact trace measure is therefore
\[
                  \mu_T=\gamma\,\delta_{(I/2,0)},
                  \qquad 0\le\gamma\le1 .
 \tag{C.24}
\]
The internal positive matrix at this point is unrestricted
by the trace argument. In particular no dark-polarization
kernel has been removed by taking the trace.

To recover configuration mass, use (C.8)--(C.12) to remove
the high-occupation and high-momentum tails on each regular
compact chart. Thus a positive local \(L^2\) mass away from
the triangle minimum would produce one of the measures just
excluded. For general compact scaled configurations, first
use (C.4),(C.7) to capture their mass in regular charts and
then use the preceding conclusion. This proves (C.2).
The usual subsequence argument removes any dependence on a
particular extraction: if the asserted norm did not tend
to zero, a subsequence with a positive lower bound would
give a contradictory positive measure.

There is a precise remaining alternative. If some fixed
scaled compact set carries a positive fraction of the norm
along a subsequence, a fixed neighborhood of \({\cal W}\)
carries a positive fraction along that subsequence, and
its leading fast mass is in the full triangle band.
If no such compact fraction exists, then
\[
       \int_{|X|/L\le R}|\Psi_\epsilon|^2\longrightarrow0
                 \quad\hbox{for every fixed }R .
 \tag{C.25}
\]
The latter escape to scaled infinity is not ruled out here.

## A finite normal core when the energy excess is \(O(\epsilon)\)

There is a further conditional-in-energy, but same-field,
consequence. Suppose
\[
                         z_\epsilon\le E_0+C\epsilon .
 \tag{C.26}
\]
Fix an arbitrarily large prescribed power \(A\).
On a fixed neighborhood of the well the full triangle band
is isolated. Choose a sufficiently high finite column order
in (C.15), take its adjoint on the same \(\Psi_\epsilon\),
and impose buffered compact phase cutoffs.
On the outer annulus the triangle principal symbol is
strictly above \(E_0\). A local elliptic parametrix applied
to (C.16) makes this component and every needed finite
semiclassical derivative \(O(\epsilon^A)\) there. The same
argument pays the compact momentum cutoff.

Consequently the resulting well field \(f_\epsilon^{[A]}\)
obeys, for the corresponding self-adjoint auxiliary well
operator constructed as in (W.34)--(W.36),
\[
       (K_{\epsilon,k}^{\rm aux,[A]}-z_\epsilon)
                   f_\epsilon^{[A]}=O(\epsilon^A)
                             \quad\hbox{in }L^2 .
 \tag{C.27}
\]
This is a localization of the actual eigenfield, not a
new freely chosen auxiliary eigenvector. For each chosen
power the auxiliary operator may be chosen at the needed
column order. The actual field's leading norm is unchanged
up to \(o(1)\) by the cutoffs and (C.17).

For any fixed \(\delta>0\), let \(P_{\rm low}\) be its
spectral projection onto
\((-\infty,E_0+(C+\delta)\epsilon]\). The complementary
spectral gap from \(z_\epsilon\) is at least
\(\delta\epsilon\), so
\[
       \|(1-P_{\rm low})f_\epsilon^{[A]}\|
                              \le C_{A,\delta}\epsilon^{A-1}.
 \tag{C.28}
\]
In the reduced multiplicity space this low projection has
uniformly finite rank: the scalar well is nondegenerate,
and the complete subprincipal matrix is bounded on its
fixed finite fiber. Harmonic rescaling therefore bounds
its normal quantum levels uniformly. After the
\(\sqrt\epsilon\) shape rescaling, every leading limit lies
in a fixed finite energy span of the complete normal
oscillator and actual internal subprincipal matrix derived
in [quantum dark kernel][quantum]. This statement concerns
the leading span, not exact finite-Hermite support at
nonzero \(\epsilon\). It includes all degeneracies and the
physical finite-group conditions.
The full magnetic factor is retained as the identity;
its growing dimension is not counted as a fixed rank.

If the compact well mass has a positive lower bound, then
\(\|P_{\rm low}f_\epsilon^{[A]}\|\) has a positive lower
bound relative to the global normalization. On this branch
the absolute high-fast boundary-return estimate of
[full fast remainder][remainder] can thus be compared with
that core norm times an exponential tunneling scale.
This is only a polynomial identification of a same-field
finite normal core. It does not give the exponentially
relative WKB remainder, the complete retained boundary
relation, or a nonzero outgoing amplitude.

## Scope

The result uses actual eigenfamilies, their full global
normalization, complete local spectral clusters and the
actual finite-order columns. It removes compact
nonregular concentration and compact nontriangle
semiclassical mass in this high-parent, near-well-energy
regime. It does not show that every unbounded positive
eigenvalue sequence enters this regime, and it does not
exclude (C.25). Without (C.26) it also does not bound the
number of normal excitations near the well.

Nothing here turns the local radiation vertex or a trace
measure into the exact all-channel outgoing map. The
original positive-point-spectrum question remains open.

[well]: occupied-rotating-well.md
[collar]: regular-collar-moment.md
[sheet]: low-sheet-energy.md
[remainder]: full-fast-remainder.md
[quantum]: quantum-dark-kernel.md
