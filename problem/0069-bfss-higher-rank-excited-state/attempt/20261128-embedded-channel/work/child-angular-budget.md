# Child angular budget

Date: 2026-11-29. This note proves an actual full-space SU(2)
energy bound for the second ordinary Spin(9) weight. It uses the
complete child Clifford module and no fast-occupation projection.
The consequence for a high rectangular SU(3) parent is a relative
partial-wave lower bound on the whole energetically retained child
band. An exact comparison-current identity is included at the end.
Neither result is a limiting-absorption estimate for the coupled
SU(3) Hamiltonian or an outgoing-kernel theorem.

All main-repository references below are read-only at
[commit 5394bf6][main]. The earlier
[growing child window bound][word], equations (14)--(15), gives the
coarser total-label budget \(O(E^{3/2})\). The
[point band energy budget][point] controls complete positive
point-band moments and ranks. The second-row estimate proved here
does not use that point-spectrum theorem and applies to continuous
as well as point spectrum.

## Actual child theorem

Let
\[
 H_2=-\frac12\Delta_X+V_4(X)+V_F(X)\ge0
 \quad\hbox{on}\quad
 \mathcal H^{\mathrm{phys}}_2
 \subset L^2(\mathbb R^{9\times3};\mathscr F_2),
 \qquad \dim\mathscr F_2=2^{24}.
\tag{A.1}
\]
The three color components use an orthonormal basis of
\(\mathfrak{su}(2)\). The finite module \(\mathscr F_2\) is the full
Clifford module of its 48 real fermions. The actual Gauss constraint,
fermion parity, and any reducing discrete symmetry may be imposed.
No fermion state is fixed.

For a dominant ordinary Spin(9) weight
\(\nu=(\nu_1,\nu_2,\nu_3,\nu_4)\), let \(\Pi_\nu\) denote the full
isotypic projector, including its entire multiplicity space. There
are constants \(c_*>0\) and \(C_*<\infty\), depending only on the
fixed Hamiltonian normalization, such that
\[
 \boxed{
 q_{H_2}[\psi]\ge
 c_*(\nu_2-C_*)_+^{4/3}\|\psi\|^2,
 \qquad
 \psi\in D(q_{H_2})\cap\operatorname{Ran}\Pi_\nu .
 }
\tag{A.2}
\]
In particular this controls the second row independently of the
first row, the multiplicity, and the number of excited child modes.

The proof is given first on smooth compactly supported physical
vectors in the full isotype. The conclusion then passes to the
actual nonnegative closed Hamiltonian form. It does not assume
that an arbitrary vector in its form domain separately has a
finite unweighted kinetic or quartic-potential moment.

## Singular value and quartic identity

Write \(X\) as a real \(9\times3\) matrix, and let
\[
 s_1\ge s_2\ge s_3\ge0,\qquad
 r_\perp^2=s_2^2+s_3^2,\qquad
 \rho^2=|X|^2=s_1^2+r_\perp^2\le3s_1^2 .
\tag{A.3}
\]
The SU(2) bracket is a fixed nonzero multiple of the color cross
product. The Cauchy--Binet identity for its squared minors gives,
with a fixed \(\kappa>0\),
\[
 V_4(X)=\kappa
  (s_1^2s_2^2+s_1^2s_3^2+s_2^2s_3^2)
 \ge \kappa s_1^2r_\perp^2.
\tag{A.4}
\]
The constant merely records the normalization in (A.1).

The Yukawa potential is linear in \(X\), with fixed finite
self-adjoint coefficient matrices on \(\mathscr F_2\). Thus, for a
fixed \(C_F\),
\[
 \|V_F(X)\|\le C_F|X|,\qquad
 V_F(X)\ge-C_F\sqrt3\,s_1 I.
\tag{A.5}
\]
This is an operator-norm bound on all Clifford states. It does not
replace the potential by an expectation in a chosen vacuum.

## The moving-axis angular estimate

The largest singular axis depends on \(X\). Applying a fixed-axis
estimate and then differentiating that axis would be an unjustified
step. Instead, disintegrate Lebesgue measure at fixed color Gram
matrix
\[
 G=X^tX>0.
\]
For each \(G\), choose a representative
\[
 X_0(G)=\sum_{i=1}^3s_i e_i v_i^t,
\tag{A.6}
\]
where \(v_i\) is an orthonormal eigenbasis of \(G\). All matrices
with this Gram matrix form the spatial orbit
\(\operatorname{Spin}(9)/\operatorname{Spin}(6)\). Its conditional
measure is Haar measure, up to a scalar depending only on \(G\).
For example the usual matrix polar decomposition has density
proportional to \((\det G)^{5/2}dG\).
Only this disintegration and its positivity are needed below.

Full rank and distinct singular values hold off a set of ambient
measure zero. A measurable choice of the representatives there is
sufficient: the proof differentiates only on each fixed orbit,
never in the \(G\) direction. Degenerate shapes therefore require
no choice of a differentiable dominant eigenvector.

Let \(S\) be the actual spatial spin action on \(\mathscr F_2\), and
define the body coefficient
\[
 F_G(g)=S(g)^{-1}\psi(gX_0(G)),
 \qquad g\in\operatorname{Spin}(9).
\tag{A.7}
\]
It satisfies
\[
 F_G(gh)=S(h)^{-1}F_G(g),
 \qquad h\in\operatorname{Spin}(6),
\]
so this is the complete associated-bundle realization, not a
choice of a stabilizer singlet in the fermion module.

The physical spatial action is
\((U(a)\psi)(X)=S(a)\psi(a^{-1}X)\). Consequently
\[
 F_G[U(a)\psi](g)=F_G[\psi](a^{-1}g).
\tag{A.8}
\]
Thus a physical \(\nu\)-isotypic vector restricts, for almost every
\(G\), to the left \(\nu\)-isotypic subspace of functions on the
whole group. This observation fixes the relevant right-Casimir
support without differentiating a position-dependent projector.

Put \(K=\operatorname{Spin}(8)\), fixing \(e_1\), and use an
orthonormal coordinate-plane basis \(A\) of \(\mathfrak{so}(8)\).
Let \(\mathcal R_A\) denote differentiation along
\(g\exp(tA)\), and put \(S_A=dS(A)\). Peter--Weyl and the exact
Spin(9)-to-Spin(8) interlacing rule
([Molev, section 4.1, equation (4.4)][molev],
printed page 48, PDF page 50) give
\[
 \nu_1\ge\mu_1\ge\nu_2\ge\mu_2
 \ge\nu_3\ge\mu_3\ge\nu_4\ge|\mu_4|.
\tag{A.9}
\]
The right \(K\)-Casimir therefore obeys
\[
 \sum_{A\in\mathfrak{so}(8)}
       \|\mathcal R_A F_G\|_{L^2_g}^2
 \ge \nu_2(\nu_2+6)\|F_G\|_{L^2_g}^2 .
\tag{A.10}
\]
Indeed its value on a \(D_4\) type is
\(\mu_1(\mu_1+6)+\mu_2(\mu_2+4)
  +\mu_3(\mu_3+2)+\mu_4^2\).
All right branches are included. The Casimir commutes with the
right Spin(6) equivariance and hence respects the actual body
space.

The differential that enters the flat physical kinetic form is
not \(\mathcal R_A\) alone. Differentiating (A.7) exactly gives
\[
 (\mathcal R_A+S_A)F_G(g)
 =S(g)^{-1}\,d\psi_{gX_0}[gAX_0].
\tag{A.11}
\]
Define the finite constant
\[
 D_F=\left\|\sum_{A\in\mathfrak{so}(8)}S_A^*S_A
             \right\|^{1/2},
 \qquad
 m_\nu=\bigl(\sqrt{\nu_2(\nu_2+6)}-D_F\bigr)_+ .
\tag{A.12}
\]
The triangle inequality in the direct sum over the 28 generators,
together with (A.10), gives
\[
 \sum_A\|(\mathcal R_A+S_A)F_G\|_{L^2_g}^2
 \ge m_\nu^2\|F_G\|_{L^2_g}^2.
\tag{A.13}
\]
This keeps the full spin compensation rather than assigning the
ordinary Casimir directly to the orbital derivative.

For completeness, the needed pointwise upper bound is elementary.
Rotate the gradient back by \(g^{-1}\), and let \(P_a\) be its
three color columns, componentwise in the finite fermion module.
Let \(Y_a\) be the projections of the columns of \(X_0\) onto
\(e_1^\perp\). Then the derivatives in (A.11) are the components of
\(\sum_aY_a\wedge P_a\). Cauchy--Schwarz gives
\[
 \sum_A|d\psi_{gX_0}[gAX_0]|^2
 \le \left(\sum_a|Y_a|^2\right)
      \left(\sum_a|P_a|^2\right)
 \le r_\perp^2|\nabla\psi(gX_0)|^2.
\tag{A.14}
\]
The quantities \(r_\perp\) and \(s_1\) are constant on the
integration orbit. Integrating (A.13)--(A.14) on that orbit and
then over \(G\) proves the actual form inequalities
\[
 \boxed{
 T[\psi]=\frac12\|\nabla\psi\|^2
 \ge\int\frac{m_\nu^2}{2r_\perp^2}|\psi|^2\,dX,
 \qquad
 T[\psi]\ge\int\frac{m_\nu^2}{4s_1^2}|\psi|^2\,dX .
 }
\tag{A.15}
\]
The second uses \(r_\perp^2\le2s_1^2\).
Weights at rank-deficient configurations can equivalently be
handled by monotone bounded weights on the Gram variables.
No derivative of such a weight or of the singular axis appears
in this orbitwise estimate.

## Full form minimization and closure

Use half of each inequality in (A.15). Adding (A.4)--(A.5), and
minimizing only the elementary positive pair in \(r_\perp\), gives
\[
 \begin{aligned}
 q_{H_2}[\psi]
 &\ge\int\left\{
  \frac{m_\nu^2}{4r_\perp^2}
  +\frac{m_\nu^2}{8s_1^2}
  +\kappa s_1^2r_\perp^2-C_F\sqrt3\,s_1
          \right\}|\psi|^2\,dX\\
 &\ge\int\left\{
  \frac{m_\nu^2}{8s_1^2}
   +(\sqrt\kappa\,m_\nu-C_F\sqrt3)s_1
          \right\}|\psi|^2\,dX .
 \end{aligned}
\tag{A.16}
\]
For
\[
 m_\nu\ge M_F:=\frac{2\sqrt3\,C_F}{\sqrt\kappa},
\]
the expression in braces is at least
\[
 \frac{m_\nu^2}{8s_1^2}
       +\frac{\sqrt\kappa\,m_\nu}{2}s_1.
\]
Its exact minimum over \(s_1>0\) is
\[
 \frac{3\kappa^{1/3}}{2^{7/3}}\,m_\nu^{4/3},
 \qquad s_1^3=\frac{m_\nu}{2\sqrt\kappa}.
\tag{A.17}
\]
One possible choice in (A.2) is therefore
\[
 c_*=\frac{3\kappa^{1/3}}{2^{7/3}},
 \qquad C_*=D_F+M_F.
\tag{A.18}
\]
For \(\nu_2>C_*\), use \(m_\nu\ge\nu_2-D_F>M_F\).
For \(\nu_2\le C_*\), (A.2) follows from the nonnegativity of the
actual physical Hamiltonian. No claim of positivity on an
unconstrained, nonphysical extension is needed.

All preceding estimates hold on the compact smooth physical
isotypic core. Compact gauge and spatial group averaging preserve
compact support and give such a core in every reducing isotype.
On that core the polynomial Schrödinger expression agrees with the
actual nonnegative BFSS form. Passing in its form norm establishes
(A.2) for every vector in the stated domain. This closure argument
uses only the constant lower bound in (A.2); it does not require a
separate global decomposition of the kinetic and potential
energies for the limiting vector.

## Complete spectral band

Since \(H_2\) and the ordinary projectors commute, (A.2) implies
\[
 \boxed{
 \Pi_\nu\mathbf1_{[0,\Lambda]}(H_2)=0
 \quad\hbox{if}\quad
 \nu_2>C_*+(\Lambda/c_*)^{3/4}.
 }
\tag{A.19}
\]
This is a statement about the complete spectral projector. It
does not assume a pure-point child window, finite rank, eigenvalue
spacing, a fast-occupation bound, or an upper bound on \(\nu_1\).
Arbitrary coherent sums within the retained spectral and angular
degeneracy remain allowed.

## Relative partial wave in a rectangular parent

The binary comparison space has the complete child, the relative
coordinate \(y\in\mathbb R^9\), and the relative Cartan fermion
module
\[
 \mathscr F_{\mathrm{rel}}
 =44\oplus84\oplus128.
\tag{A.20}
\]
Let \(\mathcal H_\ell=V_{(\ell,0,0,0)}\) be the relative spherical
harmonics. A necessary condition for the parent type
\(\lambda_k=(k,k,0,0)\) is
\[
 \operatorname{Hom}_{\operatorname{Spin}(9)}
 \left(V_{\lambda_k},
       V_\nu\otimes\mathcal H_\ell
              \otimes\mathscr F_{\mathrm{rel}}\right)\ne0.
\tag{A.21}
\]
This condition is imposed on the complete tensor product. Further
physical parity, Weyl, or charge-conjugation projection only
restricts it.

Use the tensor support rule
\[
 [V_\lambda:V_\nu\otimes F]>0
 \quad\Longrightarrow\quad
 \lambda-\nu\in\operatorname{wt}(F).
\tag{A.22}
\]
Its explicit statement and multiplicity refinement are in
[Khare, section 3.1 and Theorem 3.1][khare], printed pages 10--11,
where the result is attributed to Kostant and to
Parthasarathy--Ranga Rao--Varadarajan.
Only the necessary support implication is used here.

There is also a short direct proof of precisely that implication.
Tensor reciprocity supplies a nonzero equivariant map
\(V_\nu^*\otimes V_\lambda\longrightarrow F\).
The tensor of a lowest vector of \(V_\nu^*\), of weight \(-\nu\),
and a highest vector of \(V_\lambda\), of weight \(\lambda\), is
cyclic: positive root operators first generate all of
\(V_\nu^*\) while leaving the second highest vector fixed, and
negative root operators then generate the second factor, subtracting
the already generated first-factor terms. A nonzero equivariant
map cannot annihilate that cyclic vector. Its image is a nonzero
weight vector of weight \(\lambda-\nu\), proving (A.22), including
for a reducible finite \(F\).

Every coordinate of a weight of \(\mathcal H_\ell\) has absolute
value at most \(\ell\). The highest weights of the three summands
in (A.20) are
\[
 (2,0,0,0),\qquad(1,1,1,0),\qquad
 (3/2,1/2,1/2,1/2),
\]
so every coordinate of their weights has absolute value at most
two. Applying (A.22) to (A.21) gives the exact necessary bound
\[
 \boxed{\ell_{\mathrm{rel}}\ge(k-\nu_2-2)_+.}
\tag{A.23}
\]
It is the second child row that matters. A large unrestricted
first child row cannot remove this bound.

Take a fixed energetically buffered child band
\(\mathbf1_{[0,C_E L]}(H_2)\), and use the scaling
\[
 \epsilon=L^{-3/2},\qquad \epsilon k=j>0.
\tag{A.24}
\]
Equations (A.19) and (A.23) imply, with constants independent of
the child multiplicity,
\[
 \boxed{
 \nu_2\le C_*+(C_E/c_*)^{3/4}L^{3/4},
 \qquad
 \ell_{\mathrm{rel}}\ge k-C_1\sqrt{k}-C_2.
 }
\tag{A.25}
\]
All child excitations in this band are retained. In particular,
\[
 \epsilon^2\ell_{\mathrm{rel}}
                   (\ell_{\mathrm{rel}}+7)
 \ge j^2\bigl(1-O(k^{-1/2})\bigr)
\tag{A.26}
\]
uniformly on every admitted binary angular summand. The estimate
does not depend on the distance of the total energy from an
individual child threshold.

## An exact comparison current without a threshold denominator

This section concerns the full binary comparison operator, with
the actual \(H_2\), rather than an effective frozen-child
oscillator. After the unitary radial half-density transformation
\(f(y)\mapsto R^4f(R,\omega)\) in nine dimensions, it is
\[
 K_\ell=-\frac{\epsilon^2}{2}\partial_R^2+\frac{H_2}{L}
     +\frac{\epsilon^2[\ell(\ell+7)+12]}{2R^2}.
\tag{A.27}
\]
The constant 12 is the exact radial half-density correction.
Put
\[
 p=-i\epsilon\partial_R,\qquad
 A_3=\frac12(R^3p+pR^3).
\tag{A.28}
\]
On smooth vectors compactly supported in \(0<R<\infty\), initially
with finitely many angular components and child vectors in
\(D(H_2)\), the exact identity is
\[
 \boxed{
 \frac{i}{\epsilon}[K_\ell,A_3]
 =3pR^2p+
   \epsilon^2[\ell(\ell+7)+12]-\frac32\epsilon^2.
 }
\tag{A.29}
\]
To verify it, for a scalar \(a(R)\) use
\[
 \frac{i}{\epsilon}
 \left[\frac{p^2}{2},\frac{ap+pa}{2}\right]
   =pa'p-\frac{\epsilon^2}{4}a''',
 \qquad
 \frac{i}{\epsilon}
 \left[\frac{L_\ell}{2R^2},\frac{ap+pa}{2}\right]
   =L_\ell\frac{a}{R^3},
\]
where \(L_\ell=\epsilon^2[\ell(\ell+7)+12]\), and then set
\(a=R^3\). The exact child Hamiltonian commutes with \(A_3\).

On the complete buffered child band and physical parent in
(A.25), for all sufficiently large \(k\), (A.29) gives
\[
 \boxed{
 \left\langle f,\frac{i}{\epsilon}[K,A_3]f\right\rangle
 \ge 3\|Rp f\|^2+\frac{j^2}{2}\|f\|^2 .
 }
\tag{A.30}
\]
The direct sum contains all admitted relative partial waves and
all internal degeneracy. The proof sums positive orthogonal
angular forms; it deletes no coherent component. No inverse of
the relative kinetic energy and no factor
\((E-E_{\mathrm{child}})^{-1}\) occurs.

The multiplier \(A_3\) is unbounded. Equation (A.30) is initially
a compact-test identity, extended only when its displayed forms
are defined. Applying it to an actual channel field requires
radial cutoffs or a justified graph/moment domain, and retains the
actual inhomogeneous source, cutoff terms, and the commutator of
the coupling with \(A_3\). The energetic child projection also
does not reduce the full coupled SU(3) Hamiltonian. These terms
have not been set to zero here.

## Actual exterior test

Three concrete checks prevent connecting (A.30) directly to the
older exterior inverse.

First, [global exterior Feshbach][feshbach], equations (1),
(6)--(14), uses
\[
 \lambda_3>4,\qquad
 \Pi_\Lambda^{\rm old}
   =\mathbf1_{[0,\Lambda]}(H_2|_{\nu_2>2}),\qquad
 G_r=\Pi_\Lambda^{\rm old}\theta(B/r)^2
                         \Pi_\Lambda^{\rm old}.
\tag{A.31}
\]
Its compact child window makes \(G_r\) invertible at large radius;
the third-row assumption removes the remaining regular scalar
channel from the physical complement and pays its full gap.
[Growing energy smooth elimination][elimination], equations
(1),(5)--(12), keeps these restrictions when making the constants
polynomial. The current parent has \(\lambda_3=0\). Leaving the
three-body scalar channel in that complement does not produce the
gap used by the cited inverse. The new second-row budget does not
alter this fact.

Second, replacing \(\Pi_\Lambda^{\rm old}\) by the complete
\(P_\Lambda=\mathbf1_{[0,\Lambda]}(H_2)\) invalidates the cutoff-Gram
step itself. For \(0\le\theta\le1\) of compact child support,
\[
 \boxed{
 \|P_\Lambda-P_\Lambda\theta(B/r)^2P_\Lambda\|=1
 \quad\hbox{for every fixed }r,\ \Lambda>0 .
 }
\tag{A.32}
\]
Here the assertion concerns the full child projector, before any
additional parent-fiber restriction.

To prove it, fix \(0<e<\Lambda\). The actual scalar child embedding
in [SU(2) positive eigenfunction decay][child-scalar], equations
(5)--(10), supplies physical charge Weyl packets: take free slow
packets of momentum with charge eigenvalue \(\sqrt e\), centers
going to infinity, and widths growing more slowly than the
centers. Pair the two packets under the physical Weyl action.
Their isometric fast-vacuum lifts \(v_n\) satisfy
\(\|v_n\|=1\), \(\|(Q-\sqrt e)v_n\|\to0\), and escape every fixed
child compact set. The last charge estimate follows directly from
the two off-diagonal and diagonal errors in equation (10), so no
extra \(H_2^2\)-graph bound is assumed. Since \(H_2=Q^2\), the
spectral theorem gives \(\|(1-P_\Lambda)v_n\|\to0\).
Normalize \(u_n=P_\Lambda v_n/\|P_\Lambda v_n\|\). Then
\(\|\theta(B/r)u_n\|\to0\), proving (A.32).
Thus (A.19), which bounds neither the first row nor the child
radius, cannot supply the missing Gram inverse. This argument
does not claim to have classified the intersection of these
packets with every chosen parent and discrete-symmetry fiber.

Third, the already proved actual overlap-current bounds are too
weak at the weight of \(A_3\). In
[SU(3) aggregate weak virial][aggregate], equations (2),(5),(9)
retain the full actual source \(\delta Df+Ug\); equations
(35)--(45) retain the inner complementary field in the
Hamiltonian partition. In that note's physical dyadic radius
\(r\), a weighted dilation of degree \(b\) has the bounds
\[
 \begin{aligned}
 |\mathfrak E_{{\rm bulk},r}|
    &\le C_E r^{\,b-3/2}n_r^2,\\
 |\mathfrak T^H_{{\rm neck},r}|
    &\le C_E r^{\,b-1}n_r^2,
 \qquad \sum_r n_r^2\le C_E\|\Psi\|^2 .
 \end{aligned}
 \qquad
 b=2:\quad r^{1/2},\ r .
\tag{A.33}
\]
The hypotheses are a fixed compact physical energy window and a
fixed regular overlap. There is no stated uniform growing-energy
constant. Their \(n_r\) contains complete actual graph and source
norms, not just the local retained mass.

At the level of radial order and size, \(A_3\) is dilation
multiplied by a quadratic radius weight, hence \(b=2\).
Moreover the cited neck cancellation is for the compatible
aggregate generator \(A_2+a_y\); a purely spectator generator has
not independently been given that cancellation. Even that
favorable, already matched aggregate has only the growing upper
bounds in (A.33), rather than a bound absorbed by going farther out.
The overall powers of \(L\) from semiclassical normalization do
not change these positive exterior-radius exponents.
These budgets determine neither the sign nor the nonvanishing of
the actual errors, and do not prove that a stronger tightness
argument is impossible.

The child spectral projector commutes with the uncut spectator
\(A_3\), but it does not commute with the conic cutoff
\(\theta(B/r)\). Its cutoff and Gram derivatives, the three-body
overlap, and the complete physical complementary response must
therefore remain in any actual use. The existing weighted map
\(V_E:X_q\to Y_{q+5/2}\), [global exterior Feshbach][feshbach]
equations (4),(26), also does not by itself give a radial
commutator estimate for the nonlocal form \(V_E\).
None of these bounds justifies treating it as a scalar
inverse-power multiplication potential in (A.29).

## Scope

The new full-operator conclusion is (A.2), hence the complete
spectral second-row bound (A.19) and the actual angular selection
(A.25) for binary comparison channels. The exact comparison
current (A.29)--(A.30) supplies positivity uniform at child
thresholds on that buffered band.

This does not make the full child band finite dimensional, bound
the first child row, eliminate channels, or prove that an arbitrary
core vector radiates. It supplies neither a full SU(3) weighted
resolvent boundary value nor a cancellation theorem for the
same-field low-band matching data. The distinction between a
comparison-current identity and the actual coupled outgoing
kernel remains explicit.

[main]: https://github.com/TheorySwampland/bfss-matrix-model/tree/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states
[word]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/growing-child-window-word-bound.md
[point]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su2-point-band-energy-budget.md
[khare]: https://arxiv.org/pdf/1208.0416#page=10
[molev]: https://arxiv.org/pdf/math/0211289v2#page=50
[feshbach]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/global-exterior-feshbach.md
[elimination]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/growing-energy-smooth-elimination.md
[child-scalar]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su2-positive-eigenfunction-decay.md
[aggregate]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-aggregate-weak-virial.md
