# A closed current source form for the SU(4) cup

Date: 2026-10-31 (Asia/Shanghai); attempt started 2026-10-30. Status: new conditional-on-import analytic construction. The finite-current-module extension and normalized cup recorded at reference commit `dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81` admit a semibounded, closed auxiliary current/rotor Hamiltonian, with the same local subtraction as the input and exact cup energy intertwining. The new ingredient is a representation-independent Coulomb tail estimate using only the affine algebra and Sugawara positivity. The construction controls the electric **form on the current source**. It does not identify the source's missing full-CAR seam with an untruncated canonical link realization, nor construct its physical endpoint extraction. Those distinctions are retained below.

## Imported datum and scope

All links in this note pin the reference repository to the same commit. The inputs are:

1. [Current induction](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/current-cup-induction.md): a locally normal punctured source `s`, a bounded isometry \(V:\mathcal K_{\mathrm i}\to\mathcal K_{\mathrm s}\), and the whole-circle current relations
   \[
   J_{\mathrm s,n}^A V=VJ_{\mathrm i,n}^A,\qquad
   \overline J_{\mathrm s,n}^A V=V\overline J_{\mathrm i,n}^A,\qquad
   K_{\mathrm s}V=VK_{\mathrm i},
   \tag{1}
   \]
   on their domains, where \(K=L_0+\overline L_0\). The source is a reducing subrepresentation of a finite sum of integrable SU(4)\(_4\) modules. The finite multiplicities are retained; this is not a primary-space truncation.
2. [The massless current factor](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/ramond-current-factor.md), especially its first section: at zero mass, in the fixed current frame, the inherited radial connection is zero and
   \[
   Q_n^A=J_n^A+\overline J_{-n}^A.
   \tag{2}
   \]
   The kinetic term is the covariant Sugawara polynomial, and every normal-ordering subtraction is common to the current representations.
3. [The calibrated winding](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/center-cup.md): the source and input have even vector winding implementers satisfying
   \[
   W_{\mathrm s}V=iVW_{\mathrm i},
   \tag{3}
   \]
   with the same fourth-power coroot relation and the total-parity correction already included.

These are substantial imported results, not independently certified assumptions of the original conjecture. The statement below is an analytic consequence of them. It does not rederive their finite-index, graded descent, or current-extension arguments.

## A uniform affine tail lemma

The calculation works for any fixed compact simple Lie algebra and positive integrable level. Write \(\kappa>0\) for the central coefficient in an orthonormal Hermitian basis:

\[
[J_n^A,J_m^B]=if^{ABC}J_{n+m}^C+
\kappa n\delta^{AB}\delta_{n,-m},\qquad
(J_n^A)^*=J_{-n}^A.
\tag{4}
\]

This notation avoids a level convention hidden in a factor two. With the input's \(\operatorname{tr}(T^AT^B)=\frac12\delta^{AB}\), SU(4)\(_4\) has \(\kappa=2\) and Sugawara gives

\[
\sum_A\|J_0^A\psi\|^2+
2\sum_{n>0,A}\|J_n^A\psi\|^2
=8\langle\psi,L_0\psi\rangle.
\tag{5}
\]

The same equation holds for the right copy. In particular, for

\[
x_n^2=\sum_A\|J_n^A\psi\|^2,\qquad
y_n^2=\sum_A\|\overline J_n^A\psi\|^2,\qquad
\mathcal E=\langle\psi,K\psi\rangle,
\]

one has

\[
\sum_{n>0}(x_n^2+y_n^2)\leq4\mathcal E.
\tag{6}
\]

Unlike the number of primary labels, (6) controls all descendants.

Let \(h\) range over a compact Cartan alcove. For a hard Fourier mode set

\[
A_n(h)=(2\pi nI+\operatorname{ad}h)^{-2}.
\tag{7}
\]

Choose \(R_0\) larger than every possible pole index in that alcove. Then

\[
\sup_h\|A_n(h)\|\leq Cn^{-2},\qquad n>R_0.
\tag{8}
\]

The harmless prefactor \(g^2L/2\), and the contribution with the other Fourier orientation, will be restored when defining the physical-dimensional form. Consider first one orientation of the truncated electric form

\[
\mathcal C_{R,S}(h)[\psi]=
\sum_{R<n\leq S}
\left[
\langle Q_n\psi,A_n(h)Q_n\psi\rangle
-\kappa n\operatorname{tr}A_n(h)\,\|\psi\|^2
\right].
\tag{9}
\]

The subtraction in (9) is the central contraction from commuting the right creator past its annihilator. It has the same coefficient in every integrable current module.

**Tail lemma.** Uniformly in the finite direct sum of integrable modules, its multiplicities, \(h\), and \(S>R>R_0\),

\[
\boxed{\quad
|\mathcal C_{R,S}(h)[\psi]|
\leq C\left[
R^{-2}\mathcal E+
R^{-1}\|\psi\|\mathcal E^{1/2}
\right].\quad}
\tag{10}
\]

One can add a harmless \(CR^{-1}\|\psi\|^2\) if zero-mode constants or an equivalent normal-ordering convention are retained separately. In particular,

\[
|\mathcal C_{R,S}(h)[\psi]|
\leq\frac{C}{R}\,
\langle\psi,(K+1)\psi\rangle.
\tag{11}
\]

### Proof

The left and normally ordered right number terms are bounded by

\[
C\sum_{n>R}n^{-2}(x_n^2+y_n^2)
\leq CR^{-2}\mathcal E.
\tag{12}
\]

Normal ordering with a color matrix produces, besides the central term, a zero-mode term with coefficient

\[
b_n^C(h)=i\sum_{A,B}A_n(h)^{AB}f^{ABC}.
\tag{13}
\]

Its absolute value is bounded by

\[
C\sum_{n>R}n^{-2}\,
\|\psi\|\Big(\sum_C\|\overline J_0^C\psi\|^2\Big)^{1/2}
\leq CR^{-1}\|\psi\|\mathcal E^{1/2}.
\tag{14}
\]

This term must be kept when the root Coulomb weights differ. It vanishes for a scalar color kernel; no such simplification is assumed here.

For the cross term, the sum over a complete Hermitian color basis removes the structure-constant contribution from the creator norm:

\[
\sum_A\|\overline J_{-n}^A\psi\|^2
=y_n^2+\kappa n\dim\mathfrak g\,\|\psi\|^2.
\tag{15}
\]

Therefore its absolute sum is at most

\[
C\sum_{n>R}\frac{x_ny_n}{n^2}
+C\|\psi\|\sum_{n>R}\frac{x_n}{n^{3/2}}.
\tag{16}
\]

The first term is bounded by (12). For the second, Cauchy–Schwarz and (6) give

\[
\sum_{n>R}\frac{x_n}{n^{3/2}}
\leq\left(\sum_{n>R}n^{-3}\right)^{1/2}
\left(\sum_{n>R}x_n^2\right)^{1/2}
\leq CR^{-1}\mathcal E^{1/2}.
\tag{17}
\]

The adjoint cross term obeys the same estimate. Equations (12), (14), and (17) prove (10). The calculation initially uses finite-grade vectors; (11) extends the form to \(D(K^{1/2})\). All constants depend only on the Lie algebra, level, and chosen alcove. No highest-grade cutoff, full-CAR representation, or source endpoint Casimir bound appears.

### The inherited scalar

The use of \(h\) in the displayed subtraction does not alter the input Hamiltonian. To retain the input's reference-holonomy subtraction, write instead

\[
c_n(h_*)=\kappa n\operatorname{tr}A_n(h_*),
\]

and add \(c_n(h)-c_n(h_*)\) to the scalar potential. Since \(\operatorname{tr}\operatorname{ad}h=0\), the large-\(n\) expansion of (7) gives

\[
\sup_h|c_n(h)-c_n(h_*)|\leq Cn^{-3}.
\tag{18}
\]

Consequently this scalar series converges uniformly, with an \(O(R^{-2})\) tail. It is representation independent. The free holonomy finite part and any additional common physical-local scalar are copied from the input; they are not chosen afresh for the source.

## Closing the source current/rotor form

Let \(\mathfrak A\) be the regular alcove with Haar density \(J(h)\). The source reduced Hilbert space is

\[
\mathscr H_{\mathrm s}^{\mathrm{cur}}
=L^2(\mathfrak A,J(h)\,dh;\mathcal K_{\mathrm s}^{T}),
\tag{19}
\]

with the same residual Cartan constraint and connected-gauge Weyl/coroot identifications as the input. The source current branches have finite SU(4) N-ality two on the left: this follows directly for \(\rho\), \(\mathcal O_A\), and \(\mathcal O_B\) in current-cup-induction.md. The unchanged right Ramond factor also has N-ality two. Thus the nonchiral constant central element acts trivially. The vector affine anomalies cancel because both levels are four. There is no extra constant-gauge obstruction to (19).

On smooth interior sections with finite affine grade, take exactly the input's massless expression:

\[
q_{\mathrm s}^{(R)}
=q_{\mathrm{rad}}
+q_{\mathrm{Sug},\mathrm s}(h)
+q_{\mathrm{soft},\mathrm s}
+q_{\mathrm{hard},\mathrm s}^{(R)}
+V_{\mathrm{common}}.
\tag{20}
\]

Here the radial connection is zero in the fixed massless current frame; every possible soft pole is retained as a positive charge-square form; the hard part is normal ordered with the inherited scalar. The covariant Sugawara polynomial is linear in current zero modes in addition to \((2\pi/L)K\) and a scalar. Compactness of the alcove and (5) imply

\[
q_{\mathrm{Sug},\mathrm s}\geq c_LK-C_L.
\tag{21}
\]

For any finite hard cutoff, the positive charge-square forms, the radial derivative, and \(K\) give a closed graph form after completion. A finite scalar shift does not affect that assertion. On a compact interior patch each retained charge is bounded from \(D(K^{1/2})\) to the fiber Hilbert space. Multiplication by a soft reciprocal momentum is closed, so its graph condition is retained when approaching a wall.

After multiplication by \(g^2L/2\), (11) has relative bound at most \(C_{N,g,L}/R\) against (21). Choose \(R\) large enough at the fixed circumference. The KLMN form argument then gives a unique semibounded closed limit

\[
q_{\mathrm s}^{\mathrm{cur}}
=\lim_{R\to\infty}q_{\mathrm s}^{(R)}.
\tag{22}
\]

The source uses the interior closure, as does the imported input construction. The [Haar-wall capacity argument](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/wall-capacity.md) applies unchanged: its hypotheses involve the radial Haar measure, positive soft forms, and energy-controlled current terms, not ordinary-spin CAR branching. Finite sums of integrable modules have finite-dimensional bounded-grade subspaces. Radial compactness plus the grade coercivity in (21) therefore gives compact resolvent for the associated operator \(H_{\mathrm s}^{\mathrm{cur}}\).

This is a fixed-circle theorem. Its proof allows the hard cutoff needed for a small relative bound to grow with \(gL\). It is not a volume-uniform lower-bound theorem for an arbitrary extracted source complement.

## Exact transfer and connection covariance

Extend the cup pointwise in \(h\):

\[
(\mathcal V\Psi)(h)=V\Psi(h).
\tag{23}
\]

Equation (1) intertwines the total Cartan constraint and every current charge in (20). Since \(V\) is independent of \(h\), it also intertwines the radial derivative. The common scalar is identical. Thus every finite cutoff obeys

\[
q_{\mathrm s}^{(R)}[\mathcal V\Psi]
=q_{\mathrm i}^{(R)}[\Psi].
\tag{24}
\]

The relative-form convergence and closure now give

\[
\boxed{\quad
\mathcal V D(q_{\mathrm i})\subset D(q_{\mathrm s}^{\mathrm{cur}}),\qquad
q_{\mathrm s}^{\mathrm{cur}}[\mathcal V\Psi]=q_{\mathrm i}[\Psi].
\quad}
\tag{25}
\]

The image projection commutes with all current unitaries, with their Sugawara generators, and with the radial derivative. It therefore reduces the source form. The stronger operator statement is

\[
H_{\mathrm s}^{\mathrm{cur}}\mathcal V
=\mathcal V H_{\mathrm i},\qquad
e^{-itH_{\mathrm s}^{\mathrm{cur}}}\mathcal V
=\mathcal V e^{-itH_{\mathrm i}}.
\tag{26}
\]

This supplies two-Hamiltonian orbit regularity for the auxiliary current source; it is stronger than finite statistical index or preservation of a numerical stress expectation.

The zero connection in this statement is a choice of the identified massless current frame, not an assertion that every frame has zero connection. Let \(S_a(h)\) be input/source frame changes implemented by smooth periodic connected-gauge current transformations, and put

\[
\mathcal V'=S_{\mathrm s}^{-1}\mathcal VS_{\mathrm i},\qquad
\mathcal A_a'=-iS_a^{-1}\partial_hS_a.
\]

Their differentiated covariant defect is exactly

\[
-i\partial_h\mathcal V'
+\mathcal A_{\mathrm s}'\mathcal V'
-\mathcal V'\mathcal A_{\mathrm i}'=0.
\tag{27}
\]

This follows by the product rule and (1), on the current-energy core, then by the form closure. Smooth current smearing is energy controlled by (4)–(6). A discontinuous spreading function at the puncture is not covered by (27); its limit must not be substituted without an additional estimate.

## Gauge transition and the remaining physical identification

Connected periodic SU(4) gauge transformations, constant Weyl representatives, and coroot loops are generated by the current representation. Equation (1) therefore intertwines their actual source and input unitaries. This descends (23) across those gauge transitions. No independent center character is attached to a connected gauge transformation.

The one-form center is different. In the reduced current construction let \(C_a\) combine the affine alcove rotation with the calibrated, holonomy-independent matter winding \(W_a\). Equation (3) gives

\[
C_{\mathrm s}\mathcal V=i\mathcal VC_{\mathrm i}.
\tag{28}
\]

The fourth-power identity is the imported coroot relation. Covariance of the current normal-ordered expression is representation independent: the reindexing and contraction terms use (4) and the common scalar only. It can be checked first at a symmetric finite mode cutoff and then passed through (11) and (18). Thus the same calibrated current symmetry preserves (22). In this auxiliary reduced source, (28) shifts the inherited winding character by one.

Equation (28) is **not yet** an identification with bare link N-ality of a stipulated untruncated lattice source. The reference warning remains valid: tensoring \(V\) with the identity on an already factorized canonical gauge-link Hilbert space would commute with its gauge-only center. Such a tensor product is not the global source realization constructed here. The source has a genuine punctured matter representation and a current-circle extension. Its full CAR seam and its physical endpoint algebra are additional objects.

Accordingly the following tasks remain distinct:

- Identify the auxiliary current/rotor source just constructed with a gauged punctured-CAR representation whose electric connection at the cut has the required canonical meaning. On smooth connected-gauge charts the defect vanishes by (27); a singular cut limit is not supplied.
- Construct the actual independent endpoint group actions used for extraction, and identify their generators. The current Hamiltonian and its finite primary list alone do not identify those generators or bound their Casimir moments.
- Prove a physical reclosure estimate in the common local scalar convention. Fixed-circle semiboundedness of (22) is not by itself a uniform retained-complement bound on a family of growing circles.

The gain is that closing the nonordinary-spin source **current form**, and proving exact energy transfer into it, no longer require a hypothetical full-CAR extension or a finite endpoint representation. The remaining gap is localized at the canonical seam/endpoint identification and its extraction estimate. This result neither proves the SU(4) charged tangent map nor establishes a nonzero bulk mass coefficient or sine profile.
