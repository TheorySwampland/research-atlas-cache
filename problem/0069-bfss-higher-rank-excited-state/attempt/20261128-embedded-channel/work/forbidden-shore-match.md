# Forbidden shore match

Date: 2026-11-28. This note determines the \(P_{004}\) side of an actual
principal forbidden characteristic from the regular \(T_{111}/P_{004}\)
crest to the allowed sea. It uses the canonical separation in
[the outgoing shore](rotating-well-outgoing-shore.md), (S.1)--(S.5).
Both separated energies and their common flight time are imposed. A
positive spectator energy alone would not impose the internal turning
condition.

The construction is on the invariant isosceles symplectic submanifold.
The Agmon distance below is the distance within that submanifold. The
result supplies a characteristic and its exact endpoint momentum; it
does not supply a transported quantum field or an outgoing amplitude.
In particular, the segment necessarily encounters a second fast
crossing, identified below.

## Exact separation and sea

Use the unit-side rotating-well normalization
\[
j^2=\frac34,\qquad E=E_{\rm well}=\frac92 .
\tag{F.1}
\]
In canonical variables \(c=\sqrt2u,\ R=v\), the complete scalar principal
symbol on \(P_{004}\) is
\[
p_4=p_c^2+A(c)+\frac{p_R^2}{2}+B(R),\qquad
A(c)=4c+\frac{j^2}{c^2},\qquad
B(R)=\frac{j^2}{2R^2}.
\tag{F.2}
\]
Equivalently the kinetic term in \((u,v)\) is
\((p_u^2+p_v^2)/2\). The two-root-length ratio and the first crest are
\[
\eta^2=\frac14+\frac{3R^2}{2c^2},\qquad
\eta=\frac32\ \Longleftrightarrow\
R=\frac{2c}{\sqrt3}.
\tag{F.3}
\]
The internal potential is strictly convex, with
\[
c_m=\left(\frac{j^2}{2}\right)^{1/3}
      =\frac{\sqrt[3]3}{2},\qquad
A_{\min}=6c_m=3\sqrt[3]3,\qquad
\Delta=E-6c_m>0.
\tag{F.4}
\]
The allowed sea is the convex set
\(\mathcal S=\{(c,R)>0:A(c)+B(R)\le E\}\).

There is an exact lower bound on its shape ratio. At a fixed \(\eta\),
\[
U_4(c,\eta)=4c+\frac{j^2}{c^2}
  \left(1+\frac{3}{4\eta^2-1}\right),
\qquad
\min_c U_4
=6\left[\frac{j^2}{2}
  \left(1+\frac{3}{4\eta^2-1}\right)\right]^{1/3}.
\tag{F.5}
\]
Substitution of (F.1) gives
\[
\boxed{\mathcal S\subset\{\eta\ge5/2\}.}
\tag{F.6}
\]
Indeed \(\min_cU_4\le9/2\) is equivalent to
\(1+3/(4\eta^2-1)\le9/8\).

## Unique synchronized forbidden segment

Fix an endpoint \(x_0=(c_0,R_0)\) with \(U_4(x_0)>E\) and
\(c_0\ne c_m\). Put \(r=e_{\rm rel}\) and
\(e=E-r=e_{\rm int}\). The admissible interval is
\[
I_{x_0}=
\left(\max\{0,E-A(c_0)\},\
      \min\{\Delta,B(R_0)\}\right).
\tag{F.7}
\]
It is nonempty: the strict forbidden inequality gives
\(E-A(c_0)<B(R_0)\), while \(c_0\ne c_m\) gives
\(E-A(c_0)<\Delta\).

For \(e\in(A_{\min},A(c_0))\), let \(c_t(e)\) be the turning root
of \(A(c_t)=e\) on the same side of \(c_m\) as \(c_0\).
The Euclidean flight times from zero momentum at the sea to \(x_0\)
are
\[
\begin{split}
T_{\rm int}(r;c_0)
 &=\left|\int_{c_t(E-r)}^{c_0}
       \frac{dc}{2\sqrt{A(c)-E+r}}\right|,\\
T_{\rm rel}(r;R_0)
 &=\frac{\sqrt{j^2-2r R_0^2}}{2r}.
\end{split}
\tag{F.8}
\]
The second identity follows by integrating
\(\dot R=-\sqrt{j^2/R^2-2r}\) from
\(R_t=j/\sqrt{2r}\) to \(R_0\).

There is exactly one \(r\in I_{x_0}\) satisfying
\[
\boxed{T_{\rm int}(r;c_0)
       =T_{\rm rel}(r;R_0).}
\tag{F.9}
\]
Here is a monotonicity proof that does not differentiate a singular
endpoint integral. On either side of \(c_m\), use the outward coordinate
\(z=|c-c_m|\). Its Euclidean equation is
\(\ddot z=2\partial_zA(c_m\pm z)\). The force is positive and strictly
increasing for \(z>0\). The variation with respect to the zero-speed
starting value \(z_t\) solves
\[
\ddot w=2A''(c(t))w,\qquad w(0)=1,\quad\dot w(0)=0,
\]
and is strictly positive. Thus increasing \(z_t\) strictly decreases
the time to a fixed larger \(z_0\). As \(r\) increases,
\(e\) decreases and \(z_t\) decreases, so \(T_{\rm int}\) strictly
increases. It tends to infinity as \(e\downarrow A_{\min}\), unless
the fixed endpoint is \(c_m\). In contrast, \(T_{\rm rel}\) strictly
decreases with \(r\).

At the lower end of (F.7), either \(T_{\rm int}\to0\), or
\(T_{\rm rel}\to\infty\). At the upper end, either
\(T_{\rm rel}\to0\), or \(T_{\rm int}\to\infty\). The difference
therefore changes sign exactly once. The turning point supplied by
(F.9) is
\[
x_t=(c_t(E-r),\,j/\sqrt{2r}),\qquad
U_4(x_t)=E,\qquad p_c=p_R=0.
\tag{F.10}
\]
The exceptional line \(c_0=c_m\) has the unique constant internal
solution \(c(t)=c_m\), with \(r=\Delta\); the relative
flight time fixes the total duration.

For a crest endpoint with \(c_0\ge c_m\), the reversed segment
\(x_0\to x_t\) has \(c\) nonincreasing and \(R\) strictly increasing.
It therefore remains in the \(P_{004}\)-lower side
\(R\ge2c/\sqrt3\) and has strictly increasing \(\eta\).
For \(c_0<c_m\), the unrestricted \(P_4\) connector still exists, but
both \(c\) and \(R\) increase toward the sea. No assertion that it
stays on the required side of the first crest is made.

The real Hamilton trajectory starting at (F.10) is actually open.
It has
\[
e_{\rm int}=E-r\ge A_{\min},\qquad
e_{\rm rel}=r>0,
\]
bounded internal motion between the two roots of \(A(c)=e_{\rm int}\),
and \(R(t)\to\infty\). At the exceptional internal minimum the bounded
internal motion is constant. Both energy inequalities have been imposed
in constructing the forbidden segment.

## Action, uniqueness, and endpoint momentum

The exact action of the synchronized segment is
\[
\begin{split}
S_P(c_0,R_0)
 &=\left|\int_{c_t}^{c_0}
       \sqrt{A(c)-E+r}\,dc\right|
       +j\bigl(\operatorname{artanh}z-z\bigr),\\
z&=\sqrt{1-\frac{2r R_0^2}{j^2}}.
\end{split}
\tag{F.11}
\]
The elementary second term is
\(\int_{R_0}^{R_t}\sqrt{j^2/R^2-2r}\,dR\).
Before imposing (F.9), differentiation of (F.11) with respect to the
split energy gives \(T_{\rm int}-T_{\rm rel}\).
Thus the synchronized split is the unique minimum of this
one-dimensional split-action function.

The characteristic is also the unique minimizing forbidden segment,
not just a stationary separated solution. In \((u,v)\) put
\[
W(u,v)=(U_4(u,v)-E)_+ .
\]
Both \(U_4\) and \(W\) are convex on the positive quadrant. Extend the
sea-to-\(x_0\) characteristic constantly at \(x_t\) before its departure
time and fix its endpoint at time zero. It satisfies
\[
\ddot x(t)\in\partial W(x(t)),\qquad
\frac12|\dot x|^2=W(x)
\tag{F.12}
\]
almost everywhere. The constant part uses the zero subgradient at the
sea, and the moving part uses \(\nabla U_4\). Convexity gives, for any
other finite-action curve with the same endpoint,
\[
\int_{-\infty}^{0}
 \left(\frac12|\dot y|^2+W(y)\right)dt
\ \ge\
\int_{-\infty}^{0}
 \left(\frac12|\dot x|^2+W(x)\right)dt.
\tag{F.13}
\]
Indeed the first variation is zero after integration by parts; its
past boundary term is zero because \(\dot x\) is identically zero
before departure. Equality forces identical velocities almost
everywhere, and the common endpoint then forces identical curves.
The arithmetic-geometric inequality
\(\frac12|\dot y|^2+W(y)\ge\sqrt{2W(y)}|\dot y|\), with equality on
(F.12), identifies this minimum with the isosceles Agmon distance.
Zero-cost motion inside the allowed sea is immaterial; its last exit
point and its exterior segment are unique.

The same convex variational formulation shows that \(S_P\), extended
by zero on the sea, is convex in \((u,v)\): interpolate two finite
action curves and use convexity before taking their infima.
On either open region \(c_0>c_m\) or \(c_0<c_m\), the synchronized
solution and action are smooth, and the envelope formula gives
\[
\boxed{
\partial_cS_P
=\operatorname{sgn}(c_0-c_m)
   \sqrt{A(c_0)-E+r},\qquad
\partial_RS_P
=-\sqrt{j^2/R_0^2-2r}.
}
\tag{F.14}
\]
These satisfy the actual eikonal identity
\((\partial_cS_P)^2+\frac12(\partial_RS_P)^2=U_4-E\).
Along the first crest,
\[
\frac{d}{dc}S_P\left(c,\frac{2c}{\sqrt3}\right)
=\operatorname{sgn}(c-c_m)\sqrt{A(c)-E+r}
-\frac2{\sqrt3}
  \sqrt{\frac{3j^2}{4c^2}-2r}.
\tag{F.15}
\]
Consequently a triangle-side action \(S_T(c)\) must be matched by
\[
S_T'(c)+
\frac{d}{dc}S_P\left(c,\frac{2c}{\sqrt3}\right)=0.
\tag{F.16}
\]
This is an explicit tangential Dirichlet-to-Neumann condition with the
internal and relative times already synchronized. Full characteristic
matching additionally uses the common eikonal norm and the crossing
orientation; (F.16) alone does not select the correct normal sign.

## Mandatory second fast crossing

Every continuous \(P_4\) route from the first crest
\(\eta=3/2\) to the sea (F.6) meets \(\eta=2\).
For the connector with \(c_0\ge c_m\) this occurs exactly once.
At that point
\[
a=b=2c,\qquad
4c=2a=2b.
\tag{F.17}
\]
Thus the isolated two-sheet treatment from the first crest cannot be
carried unchanged to the shore.

The complete neutral fast eigenspace at energy \(4c\) is
\[
\boxed{\mathcal P=P_{004}\oplus P_{200}\oplus P_{020}.}
\tag{F.18}
\]
To check completeness, a neutral occupation vector has root charge
imbalances of equal parity, since they are the common circulation
number up to the fixed root orientation. The nonnegative solutions of
\(2N_a+2N_b+N_c=4\) satisfying that constraint are exactly
\((0,0,4),(2,0,0),(0,2,0)\). Each one-root sector has zero net
orientation charge. The triangle sector has energy \(5c\), and
the nearest other neutral levels are separated by at least \(c\).
This gives a complete three-band cluster with a positive local
complement gap, including all decorations and Cartan multiplicity.

Equation (F.18) is an additional matching gate. The principal scalar
connector (F.9) remains an actual characteristic through this point,
but transporting its amplitude requires this complete cluster.
No conclusion about radiation follows from the scalar path alone.

## Complete leading selection at the second crossing

There is a useful exact selection rule for this additional gate. Its
normal-form convention is specified here because a bare fourth-order
matrix is not invariant under arbitrary lower-order changes of the
retained frame.

Work in the actual fixed-axis instantaneous oscillator chart, before
angular quantization. Give degree one to every fast bosonic factor,
every fast or Cartan Clifford generator, and every slow covector
component. The exact slice identities used in
[the first crest](rotating-well-escape-crest.md), (C.44)--(C.57), give
\[
\deg H_j\le j+2\quad(0\le j\le4),\qquad
\deg Q_{\alpha,j}^{\rm raw}\le j+2\quad(0\le j\le3).
\tag{F.19}
\]
The extension by one order retains an actual term: the eliminated
momentum is
\[
p_e'=p_0+\epsilon(B+F+D\xi)-i\epsilon^2D\mathcal A .
\]
Here the successive terms have degree at most \(1,2,3\);
the square of the last term contributes degree six at order four.
Thus \(H_4\) has not been set to zero. The exact charge is linear in
this eliminated momentum, with one additional Clifford factor.
The density, slow kinetic connection, quartic potential, and linear
Yukawa terms have the same or lower bounds. The cited identities
come from the exact [slice and charge formula][slice].

At a reference point of (F.17), retain every monomial whose occupation
shift \(d=(d_a,d_b,d_c)\) satisfies
\[
2d_a+2d_b+d_c=0.
\tag{F.20}
\]
At each of orders one through three, remove the remaining monomials
by division by their actual fast energy shift
\(a\,d_a+b\,d_b+c\,d_c\). Only finitely many shifts occur at these
degrees, and every denominator being divided is nonzero at (F.17);
all are therefore bounded away from zero on a sufficiently small
regular neighborhood. This defines a local reference-resonant
polynomial normal form of the **actual Hamiltonian and all sixteen
charges together**. It retains the full \(P_{200}/P_{020}\) mixing.
No off-diagonal scalar target is discarded.

The generators obey \(\deg S_j\le j+2\). To see that the bound
survives every conjugation, an ordinary commutator with an even
generator consumes a CCR or Clifford contraction and lowers the
sum of degrees by at least two. A slow Weyl coefficient of order
\(\ell\ge1\) differentiates the covector a total of \(\ell\) times,
and itself costs \(\epsilon^\ell\). Both rules preserve
\(\deg K_j,\deg q_{\alpha,j}\le j+2\).
These statements hold for odd charges as well, since their highest
graded symbol commutes with the even generator.

Reference-resonant monomials preserve every reference fast eigenspace.
In particular they are \(\mathcal P/(1-\mathcal P)\) block diagonal,
where \(\mathcal P\) is the complete cluster (F.18). Thus this
polynomial procedure also decouples the complete cluster through
order three; the gap forces the effective charges to have the
same decoupling through those orders. This argument makes no
polynomial degree assignment to an occupation projector.

Let \(P_L=P_{200}+P_{020}\). Each endpoint
\((0,0,4)\to(2,0,0)\) or \((0,2,0)\) needs at least six charged
fast factors. Consequently in this specified normal form,
\[
\boxed{
P_LK_jP_{004}=0,\qquad
P_Lq_{\alpha,j}P_{004}=0,\qquad j=1,2,3.
}
\tag{F.21}
\]
These are identities on the complete decorated fibers throughout the
regular neighborhood, so all their slow derivatives vanish too.
At order four the same degree count leaves no Cartan or covector
factor:
\[
\boxed{
P_LK_4(q,\xi)P_{004}
=M_4^{\rm fast}(q)\otimes I_{\mathcal F_C}.
}
\tag{F.22}
\]
In particular this full block is independent of real or complex
\(\xi\). Order four is the first order **allowed** by this argument;
no assertion that its remaining scalar coefficient is nonzero is
made.

Taking the \(L,004\) block of
\([K,q_\alpha]_\star=0\) at order four leaves
\[
[K_4,q_{\alpha,0}]_{L,004}
 +[H_0,q_{\alpha,4}]_{L,004}=0.
\]
All lower block products and slow Weyl terms vanish by (F.21), even
though they can mix the two target copies internally. On (F.17),
\(\mathcal P H_0\mathcal P=(4c+\frac12|\xi|^2)\mathcal P\), so the
second commutator vanishes. The Cartan part of \(q_{\alpha,0}\)
commutes with (F.22). Therefore
\[
M_4^{\rm fast}Q_{\alpha,f}^{004}
=Q_{\alpha,f}^{L}M_4^{\rm fast}
\qquad(\alpha=1,\ldots,16).
\tag{F.23}
\]
This uses the actual leading charges, which exchange a bosonic and
fermionic excitation at the same root and preserve its occupation.

At fast energy \(4c\) the normalized charges generate
\(\mathrm{Cl}_{16}\), with irreducible module
\(\mathcal S\), \(\dim\mathcal S=256\).
For \(H=\operatorname{Spin}(7)\) fixing the center plane, put
\[
W=(\mathbf1\oplus\mathbf7)_{\bar0}\oplus\mathbf8_{\bar1},
\qquad V=\mathbf1\oplus\mathbf7 .
\]
The complete neutral two-quantum sector on either long root is
\(W\widehat\otimes W\), of dimension \(256\), so it is exactly one
copy of \(\mathcal S\). Its Clifford multiplicity is a scalar;
there is no nontrivial character of the connected group \(H\).
The exact two-quanta-per-orientation identity
\(\operatorname{Sym}_{\rm gr}^2W=V\otimes W\), including both
fermionic and bosonic parts, gives
\[
\mathcal F_{004}^{\rm fast}
   \simeq\mathcal S\otimes V^{\otimes2},\qquad
\mathcal F_L^{\rm fast}
   \simeq\mathcal S\otimes(\mathbf1\oplus\mathbf1).
\tag{F.24}
\]
The Clifford commutant and \(H\)-covariance now force
\[
\boxed{
M_4^{\rm fast}
=I_{\mathcal S}\otimes m_4,\qquad
m_4:
2\mathbf1\oplus2\mathbf7\oplus\mathbf{21}\oplus\mathbf{27}
\longrightarrow2\mathbf1 .
}
\tag{F.25}
\]
Only a coherent two-by-two scalar multiplicity matrix remains.
In particular the complete residual
\(2\mathbf7\oplus\mathbf{21}\oplus\mathbf{27}\), of dimension \(62\),
is killed. Before Cartan tensoring, the compulsory kernel has
dimension at least \(256\cdot62=15\,872\). This is a statement about
the actual first allowed coefficient in the stated compatible
normal form, not a rank claim about the full crossing map.

The residual subspaces can be specified from the actual charge
module: subtract the canonical Clifford spin lift from the physical
\(H\) generators, as in (C.71) of the first-crest calculation.
The resulting Casimir \(C_{\rm sup}\) on \(V^2\) has eigenvalues
\(0,6,10,14\) on the two scalar, two vector, adjoint, and symmetric
traceless multiplicities, respectively. Thus its scalar projector is
\[
P_{\rm sc}=
\left(I-\frac{C_{\rm sup}}6\right)
\left(I-\frac{C_{\rm sup}}{10}\right)
\left(I-\frac{C_{\rm sup}}{14}\right),\qquad
M_4^{\rm fast}=M_4^{\rm fast}P_{\rm sc}.
\tag{F.26}
\]
This definition retains all multiplicities and conjugates with every
compatible frame change. Physical parity, color conjugation, and
Weyl projection cannot turn the zero blocks in (F.21), (F.25) into
nonzero blocks.

The reference-resonant convention is material. A different retained
frame can introduce lower-order block entries proportional to the
principal energy difference, and its slow derivative can change a
bare fourth-order coefficient even on the crossing. Such a change
must transform the field, supercharges, endpoint dressing, and
transport together. No equality with an unspecified pure-\(PQ\)
fourth-order matrix is asserted here.

The immediate matching consequence is that the leading transported
\(P_4\) amplitude passes through this complete cluster without a
lower-order \(P_4\)-to-long-pair vertex. The target pair subspace may
still mix internally. Establishing a full transition normal form,
an exact conversion order, or survival of a given residual subspace
under higher transport requires additional work.

## An actual invariant part of the first \(P_4\) transport

The actual first transport preserves a stronger residual decomposition
than the individual \(H=\operatorname{Spin}(7)\) types. Let
\(\mathbb V\) be the real eight-dimensional space transverse to the
occupied short root. Its complexification is the vector representation
of the root stabilizer \(\operatorname{Spin}(8)\). For a root orientation
\(\pm\), let \(\mathbb S_\pm\) be the eight-dimensional fermion excitation
representation and
\(\mathbb W_\pm=\mathbb V_{\bar0}\oplus(\mathbb S_\pm)_{\bar1}\).
The exact two-quantum module is
\[
\begin{split}
(\mathbb E_{2,\pm})_{\bar0}
 &=\operatorname{Sym}^2\mathbb V\oplus
             \Lambda^2\mathbb S_\pm,\\
(\mathbb E_{2,\pm})_{\bar1}
 &=\mathbb V\otimes\mathbb S_\pm .
\end{split}
\tag{F.27}
\]
The Spin(8) identity
\(\Lambda^2\mathbb S_\pm\simeq\Lambda^2\mathbb V\simeq\mathbf{28}\)
gives the full graded character identity
\[
\mathbb E_{2,\pm}\simeq\mathbb V\otimes\mathbb W_\pm.
\tag{F.28}
\]
This also identifies the multiplicity of the **actual** eight
normalized orientation charges. Those charges generate
\(\mathrm{Cl}_8\), with irreducible module \(\mathbb W_\pm\);
factoring their canonical spin lift from the physical Spin(8) action
therefore leaves a multiplicity module. Character cancellation in
(F.28), and its graded version, identify that multiplicity as the
even vector \(\mathbb V\). Thus (F.28) is not a dimension-based choice
of an unrelated Clifford factorization.

The number-preserving root Yukawa identity underlying
[the actual triangle source](dark-transport-source.md), (D.3)--(D.9),
holds at every fixed root occupation. The oscillator expression
\(a^\dagger F-F^\dagger a\) is the resonant part before restricting
to one excitation. On the neutral \(N_+=N_-=2\) space it gives
\[
P_4Y_cP_4
=-\frac{i}{2c}\theta_c^t(Q_{c,+}-Q_{c,-})
=-\frac{i}{2c}\theta_c^t\Gamma(n_c)Q_{c,f}.
\tag{F.29}
\]
The last equality uses the two actual images
\(\operatorname{Ran}Q_{c,\pm}\subset\operatorname{Ran}\Pi_\pm(n_c)\).
Hence (F.29) acts on the full charge module and the Cartan module,
and is the identity on \(\mathbb V_+\otimes\mathbb V_-\).
The other root charges annihilate their vacuum factors.
Three-root cubics have zero \(P_4\)-to-\(P_4\) block by occupation
support.

The number-preserving spatial and shape connection is the
second-quantized transverse Spin(8) connection. Radial squeezing
and the parts differentiating the opposite fermionic projectors
create or remove an opposite-charge pair and have zero compression
to fixed total occupation four. In (F.28), the remaining connection
is the charge spin lift plus the ordinary transverse vector
connection. Both orientations carry the same latter connection;
their opposite root \(U(1)\) phases cancel in their tensor product.
These are statements about the projected actual connection, not
about every matrix allowed by Spin(7) covariance.

Consequently, after keeping all charge and Cartan matrices together,
the residual part of the complete first transport is
\[
\mathcal A_{\mathbb V}\otimes I+
I\otimes\mathcal A_{\mathbb V}.
\tag{F.30}
\]
Its propagator is \(U_{\mathbb V}\otimes U_{\mathbb V}\), tensored
with the propagator on the charge--Cartan factor. It preserves
\[
\mathbb V\otimes\mathbb V
=\operatorname{Sym}^2\mathbb V\oplus\Lambda^2\mathbb V .
\tag{F.31}
\]
The conclusion is algebraic and persists along an analytic complex
characteristic as long as the regular chart is valid. It does not
require that the transport be unitary there.

Under the physical center-plane stabilizer,
\[
\Lambda^2\mathbb V=\mathbf7\oplus\mathbf{21},\qquad
\operatorname{Sym}^2\mathbb V
=2\mathbf1\oplus\mathbf7\oplus\mathbf{27}.
\tag{F.32}
\]
The invariant antisymmetric summand therefore contains no residual
scalar, and
\[
\boxed{
M_4^{\rm fast}\bigl(\mathcal S\otimes\Lambda^2\mathbb V\bigr)=0.
}
\tag{F.33}
\]
A nonzero antisymmetric coefficient supplied by the same matched
field remains nonzero under its invertible first \(P_4\) transport,
and cannot convert to the long-root pairs through the first
allowed coefficient (F.25). Color conjugation interchanges the two
orientation factors, so the symmetric and antisymmetric spaces are
both preserved by that projection; Weyl changes transport the same
decomposition to the newly labeled occupied root.

The first-crest rank-two vector result (C.70) has a useful precise
interpretation here. Its two target residual vector copies consist
of one vector in each summand of (F.31). Projection of that full
rank-two matrix onto the antisymmetric vector is surjective, but
has one vector-copy kernel on the triangle side. Therefore this
route is a genuine observed part of the local first-crest vertex;
it does not observe every triangle vector datum. Whether the
actual candidate supplies a nonzero coefficient in it is still a
same-field matching question. Neither (F.30) nor (F.33) decides
higher conversion or the exact outgoing amplitude.

## Local transmission through the complete cluster

The new crossing does not require conversion to a long-root pair:
\(P_{004}\) itself is the occupied dimer branch that continues to the
sea. A conditional local connection estimate makes this distinction
precise. The conditions are stated explicitly, because a symbol
calculation alone is not an exponentially accurate reduction of the
full BFSS eigenfunction.

Suppose that the same local three-band problem has been reduced, with
controlled remainders, to a first-order system along a transverse
coordinate \(s\), with \(s=0\) at (F.17). Remove the common scalar
eikonal factor and write its exact reduced equation as
\[
\epsilon\,\frac{du}{ds}
=\bigl[A_d(s,\epsilon)+\epsilon^4 B_o(s,\epsilon)
                    +R_o(s,\epsilon)\bigr]u,\qquad
u\in\mathcal F_{004}\oplus\mathcal F_L.
\tag{F.34}
\]
Here \(A_d\) is block diagonal in this two-part split and contains
**all** within-block matrices, including coherent \(P_{200}/P_{020}\)
mixing; \(B_o,R_o\) are off diagonal;
\[
\|B_o\|\le C,\qquad \|R_o\|\le C\epsilon^5.
\]
After the common scalar removal, assume
\[
A_{d,004}=O(\epsilon),\qquad
A_{d,L}=s\,d(s)I_L+O(\epsilon),\qquad d(0)\ne0,
\tag{F.35}
\]
with bounded smooth complex coefficients. Complex \(d\) and
non-Hermitian transport are allowed. The geometric hypotheses
behind (F.35) hold on the synchronized principal path: both symbols
have the same slow kinetic term, the point lies strictly above the
allowed sea, and \(\eta\) crosses \(2\) with nonzero derivative.
Producing (F.34), with its stated remainder bound on the actual
normalized candidate, remains an operator reduction requirement.

Let \(U_d\) and \(U\) be the propagators of the diagonal and complete
systems on \([-h,h]\), where \(h=L\sqrt\epsilon\) and \(L\) is fixed.
After the common scalar factor is removed, (F.35) gives
\[
\sup_{|s|\le h}
 \bigl(\|U_d(s,-h)\|+\|U_d(s,-h)^{-1}\|\bigr)
\le C\exp(C L^2).
\tag{F.36}
\]
Set \(W=U_d^{-1}U\). Its generator is off diagonal and has integral
norm at most
\[
\delta_{\epsilon,L}
\le C\,\epsilon^{7/2}L\exp(C L^2).
\tag{F.37}
\]
This follows directly from the interval length \(2L\sqrt\epsilon\),
the factor \(\epsilon^{-1}\) in the differential equation, and the
order-\(\epsilon^4\) off-diagonal coefficient. The ordinary Dyson
series converges in norm. Every odd product of its generator is
off diagonal and every even product is block diagonal. Therefore
the complete local connection matrix satisfies
\[
\boxed{
\begin{split}
P_{004}W(h)P_{004}&=I+O(\delta_{\epsilon,L}^2),\\
P_LW(h)P_{004}&=O(\delta_{\epsilon,L}).
\end{split}}
\tag{F.38}
\]
In particular the \(P_4\)-to-\(P_4\) block is invertible and tends
to the identity. For fixed \(L\), the displayed errors are
\(O_L(\epsilon^7)\) and \(O_L(\epsilon^{7/2})\), respectively.
One may also take
\(L=\sqrt{\log\log(1/\epsilon)}\): then
\(\delta_{\epsilon,L}\to0\), while the interval reaches a matching
overlap with \(s/\sqrt\epsilon\to\infty\).
No claim about the exact transition coefficient on a fixed-size
neighborhood is needed for this conclusion.

Equation (F.38) retains all degeneracies and all coherent matrices.
It proves that this additional local crossing has no mechanism that
annihilates an incoming leading \(P_4\) coefficient supported in the
\(P_4\) block. For a general incoming pair \((a_4,a_L)\), however,
the outgoing normalized \(P_4\) coefficient is
\[
(I+O(\delta^2))a_4+O(\delta)a_L.
\tag{F.39}
\]
Thus an uncontrolled incoming long-pair coefficient cannot be
dropped from the same-field matching problem. The identity limit of
one transmission block does not decide the full coherent observation
kernel.

Combining the first-crest vector rank with (F.38) has the following
limited, useful meaning: every nonzero triangle residual-vector datum
has a nonzero local \(P_4\) image at the first allowed first-crest
vertex, and the direct leading propagation of that image has an
invertible \(P_4\) continuation through the mandatory second
crossing, whenever the reduction (F.34) is available. Whether the
actual well field has such a crest datum, and whether other incoming
pieces coherently cancel its final radiation, are still the original
matching questions.

[slice]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/input/openai/threshold-bound-state/sections/04-fast-analysis.tex
