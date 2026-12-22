# Actual triangle-band transport source

Date: 2026-11-28. This calculation derives the complete Cartan-linear
subprincipal operator on the triangle band from the actual Yukawa term.
It fixes its relative normalization and sign against the fast
supercharges. It proves that the compulsory third-vertex kernel
\(P_{\mathcal D}\) in [the crest calculation](rotating-well-escape-crest.md),
(C.69)--(C.72), is not an invariant subbundle of the complete triangle
transport. It does not prove that every vector leaves that kernel:
the full Cartan interference leaves a nontrivial instantaneous kernel,
analyzed in [the Clifford transport calculation](dark-clifford-transport.md).

The sources are the actual intrinsic compression in
[regular band subprincipal form][band] and the exact physical
[slice charge and fast square][slice], both read-only at the pinned main
commit. No prepared source or numerical test is used.

## Complete first-order compression

Let \(q\) be a regular ordered Cartan configuration and let \(P_T(q)\)
retain the full neutral triangle occupation \((1,1,1)\), both circulation
orientations, every fast decoration, and the complete Cartan Clifford
module. Use orthogonal normal coordinates: on root \(r\), its fast
bosonic coordinate is perpendicular to the center difference
\(\lambda_r\). Let \(r=|\lambda_r|\), \(n_r=\lambda_r/r\).

The intrinsic first-order formula in [the band calculation][band],
(8)--(16), includes the Berry connection, shape tensor, cubic potential,
and the full linear-coordinate Yukawa term. For the physical Cartan
directions the Cartan--Cartan shape tensor is zero. The gauge directions
are constrained by the actual Gauss representation; their bounded
fixed-occupation generators enter at order \(\epsilon^2\), not as an
additional order-\(\epsilon\) matrix. The first-order density contribution
is also zero in that calculation.

A neutral cubic with three charged fast factors has one factor on each
root. Each factor reverses the parity of that root's occupation, so its
\(T_{111}\)-to-\(T_{111}\) compression is zero. This applies to the
bosonic cubic and to the three-root Yukawa terms. The surviving Yukawa
term has one fast boson, one fast fermion on the same root, and one
Cartan fermion. Its number-preserving part exchanges the bosonic and
fermionic one-quantum states of that root.

Consequently, in the local half-density convention and an orthonormal
triangle frame,
\[
\boxed{
H_{1,T}(q,\xi)=\mathcal B_T(q)\cdot\xi+Y_T(q),
\qquad
Y_T=P_TV_F(t)P_T,\qquad
\mathcal B_T=-i\mathcal A_T.
}
\tag{D.1}
\]
All these are matrices on the full triangle fiber. A scalar transport
divergence in another density convention commutes with every projector
below. The band-off-diagonal first dressing does not change (D.1),
because \(P_T[H_0,S_1]P_T=0\).

This use of orthogonal normal coordinates pays the Gauss/frame issue:
it invokes the actual invariant compressed form, rather than deleting
the orbit-spin term from the nonorthogonal fixed-axis slice. The latter
must yield the same compressed operator after its actual coordinate and
density unitary. In particular, the static \(\xi=0\) value in (D.1)
cannot acquire an extra projected first-order commutator with the
scalar \(H_0|_T\).

## Signed root projection

Use real Clifford normalization
\[
\{\theta_\mu^A,\theta_\nu^B\}
=\delta^{AB}\delta_{\mu\nu}.
\tag{D.2}
\]
On the real root color plane fix
\(J(t_1,t_2)=(-t_2,t_1)\) and
\(\operatorname{ad}(H)=\alpha_r(H)J\).
The actual fermion potential has the sign fixed by the neutral fast
square in [the slice source][slice]:
\[
V_F(t)=-\frac i2\,
\theta^t\bigl(\operatorname{ad}(t_i)\otimes\Gamma_i\bigr)\theta.
\tag{D.3}
\]
Write \(\theta_r=\alpha_r\cdot\theta_C\). Since
\(\operatorname{ad}(t_i)H=-\alpha_r(H)Jt_i\), the two mixed color blocks
of (D.3), with their Clifford reordering, give exactly
\[
\boxed{
Y_r=-i\,\theta_r^t\Gamma_i
\bigl((Jt_i)\cdot\theta_{f,r}\bigr).
}
\tag{D.4}
\]
The index \(i\) ranges over the eight normal spatial directions.

To evaluate its resonant projection, rotate \(n_r\) to the ninth axis
and put
\[
\psi=\frac{\theta_1+i\theta_2}{\sqrt2},\qquad
\Pi_\pm=\frac{I\pm\Gamma(n_r)}2.
\]
The root spin Hamiltonian is \(r\psi^\dagger\Gamma(n_r)\psi\).
Its vacuum fills \(\Pi_-\) and leaves \(\Pi_+\) empty. If
\(a_\pm=(a_1\pm ia_2)/\sqrt2\) are the two color orientations of a
normalized bosonic annihilator, the positive root-charge quantum is
created by \(a_-^\dagger\), or by the hole creator
\(\Pi_-\psi\). Denote these positive-charge annihilators by
\(a_i=a_{-,i}\) and \(F=\Pi_-\psi^\dagger\).

The exact fast charge in the orthogonal slice, projected to this
one-quantum block, is
\[
Q_{r,+}
=i\sqrt{2r}\sum_i\Gamma_i
\bigl(a_i^\dagger F-F^\dagger a_i\bigr).
\tag{D.5}
\]
The spinor-valued charge lies in \(\operatorname{Ran}\Pi_+\), because
\(\Gamma_i\Pi_-=\Pi_+\Gamma_i\). On the same block, direct substitution
of the normalized oscillator coordinate in (D.4) gives
\[
\boxed{
P_{1,+}Y_rP_{1,+}
=\frac1{\sqrt{2r}}\theta_r^t\sum_i\Gamma_i
\bigl(a_i^\dagger F-F^\dagger a_i\bigr)
=-\frac{i}{2r}\theta_r^tQ_{r,+}.
}
\tag{D.6}
\]
For negative root charge the particle creator is \(\Pi_+\psi^\dagger\),
the charge lies in \(\operatorname{Ran}\Pi_-\), and the coefficient
in (D.6) reverses sign.

Let \(\sigma=\pm1\) be the common circulation sign. With the oriented
roots \(12,23,31\), the full triangle result is therefore
\[
\boxed{
Y_{T,\sigma}
=-\frac{i\sigma}{2}\sum_{r=a,b,c}
\frac{\theta_r^tQ_{r,\sigma}}{r}.
}
\tag{D.7}
\]
Fast odd operators and Cartan odd operators anticommute throughout;
the product in (D.7) is Hermitian with this displayed ordering.

The charged root charge satisfies
\[
\{Q_{r,\sigma,\alpha},Q_{s,\sigma,\beta}\}
=4r\,\delta_{rs}\,
\Pi_\sigma(n_r)_{\alpha\beta}.
\tag{D.8}
\]
Summing the three roots gives
\(\{Q_{f,\alpha},Q_{f,\beta}\}=2F\delta_{\alpha\beta}\),
where \(F=a+b+c\), because
\(\sum_r r n_r=0\). The root factor four in (D.8) is essential;
a single charged root is not yet a neutral sixteen-generator module.

## Supersymmetry sign check

The three oriented Cartan roots obey
\(\alpha_a+\alpha_b+\alpha_c=0\). From (D.7)--(D.8),
\[
\begin{aligned}
[Y_{T,\sigma},Q_{f,\alpha}]
&=-2i\sigma\sum_r
\bigl(\Pi_\sigma(n_r)\theta_r\bigr)_\alpha\\
&=-i\sum_r
\bigl(\Gamma(n_r)\theta_r\bigr)_\alpha.
\end{aligned}
\tag{D.9}
\]
The second line is independent of circulation. It is precisely the
Cartan force term required by the first-order effective identity
\([H,Q_\alpha]_\star=0\): at \(\xi=0\), the Poisson term from
\(H_0=F+\frac12|\xi|^2\) and the leading free Cartan charge
\(\theta_C\cdot\xi\) contributes its opposite.

Thus the free Cartan supercharge does not cancel the resonant Yukawa
swap. It requires the commutator (D.9). This is a sign and normalization
check of the directly derived operator, not its definition by symmetry.

## Actual residual coupling

Fix positive circulation; the other sign has the same rank statements.
Choose isometries
\[
S_r:\mathbb R^8\longrightarrow\mathbb R^{16},
\qquad S_rS_r^t=\Pi_+(n_r),
\]
and define the actual root Clifford generators by
\(Q_r=\sqrt{2r}\,S_r\gamma_r\),
\(\{\gamma_{r,A},\gamma_{s,B}\}=2\delta_{rs}\delta_{AB}\).
The fast charge and Yukawa coefficient maps are
\[
\boxed{
A=(\sqrt{2r}\,S_r)_r:\mathbb R^{24}\to\mathbb R^{16},
\qquad
B=(\alpha_r\otimes S_r/\sqrt{2r})_r:
\mathbb R^{24}\to\mathbb R^2_C\otimes\mathbb R^{16}.
}
\tag{D.10}
\]
Here \(AA^t=F I_{16}\). Its eight-dimensional kernel is the residual
Clifford direction; the spinor half of that residual Clifford module is
exactly the compulsory kernel projector (C.72).

The restriction \(B|_{\ker A}\) is injective by an elementary exact
argument. Given \(u=(u_r)\in\ker A\), set
\(v_r=\sqrt{2r}\,S_ru_r\). Then \(\sum_rv_r=0\). Since
\(\alpha_a,\alpha_b\) are independent and
\(\alpha_c=-\alpha_a-\alpha_b\), the condition \(Bu=0\) gives
\[
\frac{v_a}{a}=\frac{v_b}{b}=\frac{v_c}{c}.
\]
Their sum then forces every \(v_r=0\), hence every \(u_r=0\).

In a planar frame this residual domain is the irreducible Spin(7)
spinor. Its Gram matrix is consequently scalar. With
\(|\alpha_r|^2=2\) and
\(\alpha_r\cdot\alpha_s=-1\) for \(r\ne s\), direct trace contraction
gives the positive value
\[
\boxed{
(B|_{\ker A})^t(B|_{\ker A})
=\beta^2I_8,\qquad
\beta^2=\frac{a^2+b^2+c^2}{2abc}.
}
\tag{D.11}
\]
For the isosceles crest this is \(11/(9c)\).
The trace calculation and the full Clifford kernel are given in
[the Clifford transport calculation](dark-clifford-transport.md).

After orthogonal changes of the residual and Cartan Clifford bases, the
part that changes residual chirality is
\[
Y_{\rm res}
=-\frac{i\beta}{\sqrt2}
\sum_{A=1}^8\eta_A R_A,
\qquad
\{\eta_A,\eta_B\}=\{R_A,R_B\}=2\delta_{AB},
\quad \{\eta_A,R_B\}=0.
\tag{D.12}
\]
The factor \(\sqrt2\) converts (D.2) to the normalization used for
\(\eta_A\). The part of \(B\) parallel to the row space of \(A\)
acts on the leading sixteen-generator fast module and preserves
residual chirality. Equation (D.12) is the actual leakage source.

## Covariant interpretation and remaining kernel

For a transported section in \(\operatorname{Ran}P_{\mathcal D}\), the
off-diagonal first transport operator is
\[
(1-P_{\mathcal D})
\left(\nabla_{X_{H_0}}P_{\mathcal D}
+iY_TP_{\mathcal D}\right).
\tag{D.13}
\]
The projected Berry connection and the base derivative of
\(P_{\mathcal D}\) contain no Cartan-linear Clifford generator.
A separate rotation of the Cartan frame is Cartan-quadratic and
commutes with this fast projector. The nonzero Cartan-linear
component (D.12) therefore cannot be canceled as a matrix identity
by the other terms of (D.13), at any real or complex slow covector.
The complete compulsory kernel bundle is not preserved by the actual
first transport.

This is deliberately a statement about the whole bundle, not about
every vector. Injectivity of the coefficient map in (D.11) does not
make (D.12) invertible: the eight commuting bilinears
\(i\eta_AR_A\) can cancel coherently. The precise finite Clifford
calculation gives a 35-dimensional kernel and rank 93 on each
128-dimensional fixed-residual-chirality active block. The remaining
fast and Cartan factors must tensor with that kernel; they cannot be
replaced by a scalar expectation.

The full moving-projector defect, its real angular directions, and this
surviving instantaneous kernel are treated in
[the covariant band calculation](dark-band-transport.md) and
[the Clifford calculation](dark-clifford-transport.md). Whether a
nonzero section stays in the relevant moving kernels and satisfies the
same global core matching remains open. Neither the noninvariance
proved here nor a prepared vector on the observed component settles
that question.

[band]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/regular-band-subprincipal.md
[slice]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/input/openai/threshold-bound-state/sections/04-fast-analysis.tex
