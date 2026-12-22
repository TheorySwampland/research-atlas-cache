# Actual charge intertwining of the threshold flux

Date: 2026-10-28 (Asia/Shanghai). Status: new analytic deduction, conditional on the inherited physical estimates identified below. A targeted internal cross-check of the new argument is complete; the inherited research chain has not been independently audited. No positive eigenvalue at a new rank is established.

## Result

Let \(\mathscr E_e=\ker(H_3-e)\), where \(e>0\), and fix one actual finite positive binary column containing the complete child energy-\(e\) block. The canonical flux map of [actual threshold monopole and critical flux](threshold-aperture.md) is

\[
\mathscr T_e:\mathscr E_e\longrightarrow\operatorname{Ran}P_e,
\qquad
\mathscr T_e\Psi=\int F_\Psi(C)\,dC.
\tag{1}
\]

Here \(P_e\) includes the entire child eigenspace, both parities, every charge partner, and the complete center Clifford carrier. The map remains tied to one fixed normalized physical column.

The new conclusion is

\[
\boxed{\mathscr T_e Q_\alpha=q_{e,\alpha}\mathscr T_e,
\qquad \alpha=1,\ldots,16,}
\tag{2}
\]

where \(Q_\alpha\) is the full physical SU(3) charge and \(q_{e,\alpha}=Q_{2,\alpha}|_{P_e}\). Thus the actual critical flux carries complete positive-energy supermultiplets. Its kernel is invariant under all sixteen physical charges; every nonzero singular value has multiplicity divisible by \(256\), and

\[
\operatorname{rank}\mathscr T_e\in256\mathbb N_0.
\tag{3}
\]

This does not force \(\mathscr T_e=0\). A nonzero monopole can satisfy the entire charge algebra, even with Schwartz charge defects, after the momentum-dependent charge frame is retained. An explicit construction at the end makes that obstruction precise.

The proof does not solve the complete first-order operator source problem left in equation (19) of the inherited high-frequency note. It proves the weaker statement needed here: the complete adjoint charge defect, applied to an actual parent eigenvector, has enough spatial decay to cross the monopole's critical weight. The actual fast correction, exact Gram, matrix principal terms, and neutral response all remain.

## Inherited input

Every source reference in this note is pinned to the read-only source commit \(104716666422a5bb310d009b335baf713fea58a5\).

1. [SU(3) exclusion of zero accumulation, equation (3)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-zero-accumulation.md) supplies, with no angular restriction,
   \[
   \|\rho^b\Psi\|\le C_{b,E_{\max}}\|\Psi\|,
   \qquad 0\le b<5/2,\quad
   H_3\Psi=e\Psi,\quad 0<e\le E_{\max}.
   \tag{4}
   \]
   The physical charges strongly commute with \(H_3\), as used explicitly in [positive high-frequency extraction, equation (2) and its preceding paragraph](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-positive-high-frequency-extraction.md). Therefore \(Q_\alpha\Psi\), when nonzero, is another eigenvector at \(e\), and (4) applies to it too. Since \(Q_\alpha^2=H_3\), \(\|Q_\alpha\Psi\|=\sqrt e\,\|\Psi\|\). The same observation applies to every member of the finite normalized charge orbit.

2. [Physical eigenstate momentum tail, (PM3)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/physical-eigenstate-momentum-tail.md) gives the actual Cartesian derivative ladder
   \[
   \|\rho^{b-j/2}\partial_X^j\Psi\|
   \le C_{j,b,e}\|\rho^b\Psi\|
   \tag{5}
   \]
   for each fixed derivative order. Only orders through two are needed in the new normal-form comparison.

3. [The positive exterior column](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-positive-exterior-column.md) supplies one global fixed-onset isometry
   \[
   I=J\mathcal U^*W,\qquad
   J=I_q+E_f,\qquad
   W=ZN,
   \tag{6}
   \]
   with its actual proper kernels, inner buffers, positive Gram, and normal-form unitary. All radial parameters use the true radius \(r=|C|\). Fix its onset \(R_*\) once. No map in (6) changes when an observation annulus changes.

4. [Positive neutral charge, equations (1), (11), (13), and (15)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-positive-neutral-charge.md) supplies exact invariance of the finite child space under every charge, exact center Clifford intertwining of \(W\), and the full neutral defect
   \[
   S_{0,\alpha}W-WS_{P,\alpha}=R_{\mathrm n,\alpha},
   \qquad
   \|R_{\mathrm n,\alpha}(C)\|\le Cr^{-5+q/2}.
   \tag{7}
   \]
   The actual radial response exponent satisfies \(0<q<1/4\); in the fixed exterior construction it is \(q=1/[2(3n_{\mathrm{src}}+1)]\) for a fixed source index \(n_{\mathrm{src}}\ge4\). In particular \(5-q/2>39/8>1/4\), so the neutral term is strictly better than the quarter-power gain needed in the assembly.
   Here
   \[
   S_{0,\alpha}=Q_{2,\alpha}+\sum_jc_{\alpha j}p_{C,j},
   \qquad
   S_{P,\alpha}=q_\alpha+\sum_j(c_{\alpha j}|_P)p_{C,j}.
   \tag{8}
   \]
   The complete eigenspaces in \(P\) commute with \(Q_{2,\alpha}\), and \(q_\alpha^2=E_P\). Restricting to one parity or an incomplete ordinary-rotation component would invalidate this premise. The neutral error in (7) is only one term of the argument.

5. [SU(3) numerical retained graph, equations (7)–(10)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-numerical-retained-graph.md) bounds the complete actual bare adjoint charge error by \(CR^{-1}\) times the physical charge graph on an annulus of radius \(R\). The [explicit fast-vacuum derivative](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su3-explicit-fast-vacuum-derivative.md) fixes the section and its phase.

6. [Positive high-frequency extraction, equations (14)–(17)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-positive-high-frequency-extraction.md) bounds the entire fast correction \(E_f=J-I_q\), including its exact Gram, and its adjoint first derivatives. Its true-radius weighted kernel estimates are the fixed-map inputs used below.

These are inherited research results, not new baseline theorems proved in this note. The new comparison and its flux consequence are deductions from their stated hypotheses.

## Complete adjoint error on an eigenvector

On compact exterior coefficient tests define the actual charge defect

\[
\mathcal R_\alpha=Q_\alpha I-IS_{P,\alpha}.
\tag{9}
\]

Its adjoint, applied to an actual eigenvector, is the distribution

\[
\mathcal R_\alpha^*\Psi
=I^*Q_\alpha\Psi-S_{P,\alpha}I^*\Psi.
\tag{10}
\]

For a fixed \(b\ge0\), retain

\[
\mathfrak M_b(\Psi)
=\|\rho^b\Psi\|
+\left(\sum_{\alpha=1}^{16}
\|\rho^bQ_\alpha\Psi\|^2\right)^{1/2}.
\tag{11}
\]

The new estimate is, on every smooth fixed inner localization,

\[
\boxed{
\|\langle C\rangle^s\zeta_0\mathcal R_\alpha^*\Psi\|
\le C_{s,b,e}\mathfrak M_b(\Psi),
\qquad s<b+\tfrac14.
}
\tag{12}
\]

Here \(\zeta_0=0\) near the fixed onset and \(1\) beyond a larger fixed radius. In particular the choice \(b=19/8\) permits \(s=5/2\). Equations (4)–(5) supply the premises for every actual positive-energy SU(3) eigenvector and every charge partner.

The strict inequality in (12) is deliberate. An annular estimate with a quarter-power gain is sufficient; no endpoint summability of that annular estimate is needed.

## Full fast correction

Split the actual extraction, without dropping either part:

\[
I^*\Psi=f_0(\Psi)+\delta f(\Psi),
\qquad
f_0(\Psi)=W^*\mathcal U I_q^*\Psi,
\qquad
\delta f(\Psi)=W^*\mathcal U E_f^*\Psi.
\tag{13}
\]

The global true-radius estimates of inherited equation (14), with adjoints taken before applying (5), give

\[
\begin{aligned}
\|r^{b+3/4}E_f^*\Psi\|&\le C\|\rho^b\Psi\|,\\
\|r^{b+1/4}p_CE_f^*\Psi\|
+\|r^{b+1/4}p_BE_f^*\Psi\|
&\le C\|\rho^b\Psi\|.
\end{aligned}
\tag{14}
\]

For the center derivative, the term \(E_f^*p_C^{\mathrm{hor}}\Psi\) spends the half radius power in (5), while \(E_f^*\) gains three quarters. The adjoint kernel commutator retains its three-quarter gain. The child derivative is precisely the second line of inherited equation (14). The chart weights on the physical side are comparable to \(\rho\).

The actual normal-form evolution preserves the weighted first graph needed in (14), and \(W^*\) has its stated bounded center derivative. This is the same argument as inherited equations (16)–(17), now using the one already fixed global \(I\). On an observation annulus \(\eta_L(C)=\eta(C/L)\), it gives

\[
\|\eta_L\delta f(\Psi)\|_{H_C^1}
\le C L^{-b-1/4}\|\rho^b\Psi\|,
\qquad L\gg R_*.
\tag{15}
\]

All occurrences of \(\eta_L\) are observation multipliers. The column is still \(I_{R_*}\), not \(I_L\). Its radial proper-kernel and exact-Gram bounds hold at every exterior radius; these are what justify (14)–(15). Differentiating the literal observation cutoff gives the smaller \(L^{-1}\delta f\) term.

Since \(q_\alpha\) is bounded on the fixed finite window and \(Q_\alpha\Psi\) has the same energy, (15) implies

\[
\|\eta_L[\delta f(Q_\alpha\Psi)-S_{P,\alpha}\delta f(\Psi)]\|
\le C L^{-b-1/4}\mathfrak M_b(\Psi).
\tag{16}
\]

This retains the whole fast correction as an adjoint error. No first-order operator norm for \(Q_\alpha J-JS_{0,\alpha}\) is inferred.

## Bare physical comparison

For the bare part, adjunction of (7) gives the exact decomposition

\[
\begin{aligned}
f_0(Q_\alpha\Psi)-S_{P,\alpha}f_0(\Psi)
={}&W^*\mathcal U
(I_q^*Q_\alpha-S_{0,\alpha}I_q^*)\Psi\\
&+W^*(\mathcal U S_{0,\alpha}
-S_{0,\alpha}\mathcal U)I_q^*\Psi\\
&+R_{\mathrm n,\alpha}^*\mathcal U I_q^*\Psi.
\end{aligned}
\tag{17}
\]

The first term is the full bare physical charge-adjoint error, including the actual normal connection, density, Gauss action, and vacuum phase. The second term keeps the normal-form charge commutator. The third term is the neutral response; it is not substituted for the other two.

To use the bare graph estimate at radius \(L\), take a physical cutoff equal to one on a strict neighborhood of the full backward support of \(I_q\mathcal U^*W\eta_L\). Its physical radius is comparable to \(L\), its child radius is a fixed multiple of \(K=L^{1/4}\), and its fast support lies in the actual normal tube. The cutoff has bounded first and second physical derivatives. Its transitions are separated from the full tested bare source and its first derivatives. Thus the cutoff identity is exact on this observation; no cutoff-current term is deleted where the bare source is nonzero.

The actual charge graph of this localized eigenvector is bounded by \(CL^{-b}\mathfrak M_b(\Psi)\), by the charge product rule. The bare adjoint bound of inherited equation (10) then gives the first term of (17) the annular bound

\[
CL^{-b-1}\mathfrak M_b(\Psi).
\tag{18}
\]

If the Kato and positive-overlap sections differ by the scalar phase discussed in the high-frequency note, its derivative adds only an \(O(r^{-1})\) multiplier. The fixed fast-cut-profile difference is exponentially small. Both remain inside (18).

The last term of (17) has the stronger gain \(5-q/2\), using (7) on the full neutral output and the bounded \(L^2\) maps. The normal-form term requires the separate calculation below.

## Matrix principal commutator

The actual normal-form generators are those in [binary fifth-order normal form, equations (5), (7)–(9), (12), and (14)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-fifth-order-normal-form.md):

\[
\mathcal U=e^{iZ_5}e^{iG},\qquad
G=\tfrac i2[L_0,Q_{\mathrm{nf}}],
\qquad
Z_5=m^{-5}(D_g+G_F+G_2).
\tag{19}
\]

Here \(L_0=T_C+H_2\), \(Q_{\mathrm{nf}}\) is scalar, \(D_g\) has scalar cubic child velocity, \(G_F=\tfrac i2[H_2,Q_F]\), \(Q_F\) is a matrix linear in the child coordinate, and \(G_2\) is a matrix quadratic in that coordinate. Every actual spatial cutoff and its derivative is retained.

In a fixed local neutral frame,

\[
S_{0,\alpha}=\sum_A c_{\alpha A}p_A+V_\alpha(B),
\qquad
\|V_\alpha(B)\|\le CK^2,\quad
\|\partial_BV_\alpha(B)\|\le CK
\tag{20}
\]

on \(|B|\le CK\), \(K=L^{1/4}\). The matrices \(c_{\alpha A}\) are constant. In particular the principal part of \(G_F\) is matrix valued; it does not commute with all \(c_{\alpha A}\).

For \(G\), its scalar velocities have \(a_C=O(L^{-2})\) and \(a_B=O(L^{-3}K)\). A child derivative of the actual cutoff in \(a_C\) costs \(K^{-1}\). Hence

\[
\|[S_{0,\alpha},G]u\|
\le C\left(
L^{-9/4}\|p_{C,B}u\|
+L^{-5/2}\|u\|
\right).
\tag{21}
\]

The first coefficient includes \(\partial_Ba_C\), and is intentionally larger than its uncut polynomial value. The multiplier terms include the derivative of the symmetric divergence and \(a_B\cdot\partial_BV_\alpha\), both \(O(L^{-5/2})\).

For \(Z_5\), the scalar cubic velocity is \(O(L^{-5}K^3)\), its first derivative is \(O(L^{-5}K^2)\), and the matrix principal coefficient from \(G_F\) is \(O(L^{-5})\). The matrix zeroth-order coefficient is \(O(L^{-5}K^2)\). Therefore the complete commutator has the bound

\[
\boxed{
\|[S_{0,\alpha},Z_5]u\|
\le C\left(
L^{-5}\|p_{C,B}^2u\|
+L^{-9/2}\|p_{C,B}u\|
+L^{-4}\|u\|
\right).
}
\tag{22}
\]

The second-derivative term is essential: it contains
\([c_{\alpha A},a^{\mathrm{matrix}}_B]p_Ap_B\).
It is not discarded or recast as a scalar first-order commutator. The first-order terms include \([c_{\alpha A},V_{Z_5}]p_A\) and \([V_\alpha,a_B^{\mathrm{matrix}}]p_B\). The last coefficient retains \(a_B^{\mathrm{scalar}}\partial_BV_\alpha\) and \([V_\alpha,V_{Z_5}]\), of size \(L^{-5}K^4=L^{-4}\).

Let \(h=I_q^*(\tau_L\Psi)\), with the strict physical localization used above. The actual chart chain rule, the normalized vacuum derivative bounds, and (5) give

\[
\|p_{C,B}^j h\|
\le C L^{j/2-b}\|\rho^b\Psi\|,
\qquad j=0,1,2.
\tag{23}
\]

Here is the needed second-jet argument; it is a new small deduction, rather than a second-derivative claim attributed to the inherited first-derivative note. The fast fermion matrix is homogeneous of degree one in the slow foot \(b=C+B\). On each of the finitely many directional coordinate patches it is
\(r\,\widetilde F(C/r,B/r)\), where the normalized variables range in a compact subcone with a uniform positive fast gap. The scalar-normal bosonic quadratic matrix has degree two, and its positive frequency matrix has the form
\(\widehat\Omega(b)=r\,\widetilde\Omega(C/r,B/r)\), with a uniform positive lower bound for \(\widetilde\Omega\). These homogeneities follow from the linear fermion bracket and the quadratic-in-\(b\) bosonic bracket, with the actual normal identification homogeneous of degree zero.

Differentiate the Riesz contour for the finite fast ground projector on this compact normalized parameter set through three fixed orders. Uniform gap and bounded normalized derivatives give
\(D_b^jP_F=O(r^{-j})\) for \(j\le3\). The third jet is used only inside the twice-differentiated Kato coefficient below. The actual positive-overlap section divides \(P_F(b)\Omega_C\) by a norm bounded away from zero, so it has the required two derivative bounds, including its phase. The center section \(\Omega_C\) is the smooth equivariant section on the compact sphere and has derivatives \(O(r^{-j})\). For the actual Kato convention, differentiate its transport equation
\(\partial_tU_t=[\partial_tP_F(C+tB),P_F(C+tB)]U_t\)
once and twice in \(b\). Its coefficients and their normalized derivatives are uniformly bounded on the same compact set for \(0\le t\le1\). The differentiated unit-time equations consequently give the same \(O(r^{-j})\) bounds. Thus the comparison phase has a controlled second derivative as well; no arbitrarily oscillatory phase with only a first-derivative bound is admitted.

The positive square-root map on the uniformly gapped bosonic matrices gives
\(D_b\widehat\Omega=O(1)\) and
\(D_b^2\widehat\Omega=O(r^{-1})\).
For the normalized Gaussian, its first logarithmic derivative is a quadratic polynomial in the fast variable with size
\(O(r^{-1})(1+r|z|^2)\).
Its second derivative is a polynomial of degree at most four times that Gaussian, bounded by
\(O(r^{-2})(1+r|z|^2)^2\).
All fixed moments of \(\sqrt r\,z\) are uniformly bounded. Therefore the normalized section obeys
\(\|D_b^2\chi_b\|_{\mathrm{fast}}\le Cr^{-2}\).
Derivatives of the fixed normal cutoff occur in a Gaussian tail of size \(e^{-cr}\); differentiation of its normalization preserves the same bound. The actual horizontal connection adds \(r^{-1}\) times a fast rotation generator. Its differentiated coefficient is \(O(r^{-2})\), and the required degree-two and degree-four oscillator moments are bounded, so the horizontal second derivative obeys this estimate too.

Finally, the true normal chart and density are homogeneous smooth expressions in the normalized slow foot and normal coordinate, with their inverse matrices uniformly separated from singularity on the proper tube. On the finite directional atlas, differentiating these expressions twice gives uniformly bounded first and second slow coordinate coefficients and uniformly bounded logarithmic density derivatives. The graded gauge action has the same property. The chain rule and the section bound just proved consequently yield, for a localized physical field \(w\),
\[
\|p_{C,B}^2 I_q^*w\|
\le C\left(
\|\partial_X^2w\|+\|\partial_Xw\|+\|w\|
\right).
\tag{23a}
\]
The same first-order inequality follows with derivatives through one. The actual physical cutoff \(\tau_L\) has uniformly bounded derivatives through two, because its slow transition scales are \(L\) and \(K=L^{1/4}\), while its fast collar is fixed. Applying (5) to \(w=\tau_L\Psi\) proves (23), in particular its \(L^{1-b}\) second-derivative bound. This is a bound from the full parent's Cartesian equation, not an unweighted child kinetic estimate.

The same estimates hold for the intermediate unit-time evolutions in (19). One can see this directly with the scaled graph
\(\sum_{j\le2}L^{-j/2}\|p^ju\|\): the principal matrices are Hermitian, the commuted coefficient derivatives are bounded with their stated inverse-scale factors, and the differentiated energy identity followed by Gronwall preserves this graph. The matrix principal coefficients cause no derivative loss in that hyperbolic energy estimate. The evolving support stays in a fixed larger \(K\)-plateau and a comparable center annulus.

Insert (21)–(23) in the exact Duhamel commutator identities for the two unitary factors. The \(G\) term is \(O(L^{-b-7/4})\), and the \(Z_5\) term is \(O(L^{-b-4})\). Consequently

\[
\|\eta_LW^*(\mathcal U S_{0,\alpha}
-S_{0,\alpha}\mathcal U)I_q^*\Psi\|
\le C L^{-b-7/4}\|\rho^b\Psi\|.
\tag{24}
\]

This is a coarse, sufficient actual-eigenvector bound. It does not assert that the complete normal-form charge defect is a bounded multiplier.

## Fixed-map assembly

Combining (16)–(18) and (24), with the neutral term still included, proves

\[
\boxed{
\|\eta_L\mathcal R_\alpha^*\Psi\|
\le C L^{-b-1/4}\mathfrak M_b(\Psi),
\qquad L\gg R_*.
}
\tag{25}
\]

The limiting gain comes from the complete fast correction's first derivative. All maps in this estimate retain the same onset \(R_*\); varying \(L\) only varies the scalar observation cutoff.

A fixed dyadic annular partition, followed by
\(\sum_{L\ \mathrm{dyadic}}L^{2(s-b-1/4)}<\infty\) for \(s<b+1/4\), gives (12). A fixed compact inner region is harmless because the actual extraction has the already proved first center derivative and \(q_\alpha\) is bounded.

Equation (25) closes only the adjoint estimate on eigenvectors required for the flux. It neither lowers the full Hamiltonian-defect differential order nor proves the first-order source bound on arbitrary physical data. In particular it does not identify the full defect (9) with the neutral term (7).

## Leading coefficient and cutoff current

Let \(v_\Psi=\theta(p_C)\zeta P_eI^*\Psi\), with the fixed collar and low-pass convention of the preceding note. The child energy projector commutes with every \(q_\alpha\) and every center Clifford coefficient, because the entire physical energy block and center carrier were retained.

Since \(\theta(p_C)\) is scalar, it commutes exactly with the constant-coefficient reference charge. The literal product rule therefore gives

\[
\begin{aligned}
v_{Q_\alpha\Psi}-S_{e,\alpha}v_\Psi
={}&\theta(p_C)\zeta P_e\mathcal R_\alpha^*\Psi\\
&-\theta(p_C)[S_{e,\alpha},\zeta]P_eI^*\Psi,
\qquad
S_{e,\alpha}=q_{e,\alpha}+\sum_jc_{\alpha j}p_{C,j}.
\end{aligned}
\tag{26}
\]

The first term has weight \(5/2\) by (12), taking \(b=19/8\). Weighted boundedness of the Schwartz convolution \(\theta(p_C)\) preserves that weight. The second term is the actual collar charge current. It is a compactly supported \(L^2\) multiplier source before smoothing, hence has every fixed polynomial weight afterwards.

The center derivative in \(S_{e,\alpha}v_\Psi\) also has weight \(5/2\). For completeness, the preceding monopole expansion has

\[
v_\Psi=c_9\kappa r^{-7}\mathscr T_e\Psi+\mathcal R_\Psi,
\qquad
\mathcal R_\Psi\in L^2_3,\qquad
T_C\mathcal R_\Psi\in L^2_5.
\tag{27}
\]

The last statement includes the compact source produced by \(T_C(\kappa r^{-7})\). An annular Caccioppoli estimate, summed with finite overlap, gives \(\nabla\mathcal R_\Psi\in L^2_4\). The derivative of the explicit monopole has every weight below \(7/2\). Thus \(p_Cv_\Psi\in L^2_3\), which is more than needed.

It follows from (26) that

\[
v_{Q_\alpha\Psi}-q_{e,\alpha}v_\Psi\in L^2_{5/2}.
\tag{28}
\]

Its canonical leading coefficient, by linearity of the preceding expansion, is
\(\mathscr T_e Q_\alpha\Psi-q_{e,\alpha}\mathscr T_e\Psi\).
A nonzero coefficient would produce the positive logarithmic divergence in the critical norm already proved there. Equation (28) excludes that divergence and proves (2).

The proof has therefore paid both the low-pass order and the collar commutator. It has used the full physical charge defect, not the neutral approximation.

There is also an explicit cancellation of the complete source totals. Recall \(f_\Psi=I^*\Psi\), \(\sigma_\Psi=-D^*\Psi\), and the full finite-window force \(aM_P\) from the preceding note. Substituting its source formula for \(\mathscr T_e\) into (2) gives, for each of the sixteen physical charges,
\[
\begin{aligned}
0={}&
\left\langle P_e\sigma_{Q_\alpha\Psi}
-q_{e,\alpha}P_e\sigma_\Psi,\zeta\right\rangle_{\mathrm{dist}}\\
&-\int\zeta a
\left(P_eM_Pf_{Q_\alpha\Psi}
-q_{e,\alpha}P_eM_Pf_\Psi\right)\,dC\\
&+\tfrac12\int(\Delta\zeta)
\left(P_ef_{Q_\alpha\Psi}
-q_{e,\alpha}P_ef_\Psi\right)\,dC.
\end{aligned}
\tag{28a}
\]
Each term is defined by the source domains proved there. Equation (28a) is a cancellation of their full sum. In particular no commutation of \(M_P\) with \(q_\alpha\), and no separate vanishing of the physical complementary source, is asserted.

## Supermultiplet consequence

Normalize the sixteen charges on the two energy-\(e\) spaces:

\[
C_\alpha=e^{-1/2}Q_\alpha|_{\mathscr E_e},
\qquad
c_\alpha=e^{-1/2}q_{e,\alpha}.
\tag{29}
\]

They obey the complex Clifford relations
\(\{C_\alpha,C_\beta\}=\{c_\alpha,c_\beta\}=2\delta_{\alpha\beta}\).
Equation (2) is \(\mathscr T_eC_\alpha=c_\alpha\mathscr T_e\). Hence
\[
[\mathscr T_e^*\mathscr T_e,C_\alpha]=0.
\tag{30}
\]

The irreducible complex module for sixteen generators has dimension \(2^8=256\). Since the target in (1) is finite dimensional and \(\mathscr T_e\) is bounded, its nonzero singular-value spaces and image are finite-dimensional Clifford submodules. This proves (3) and the stated singular-value multiplicity. No independent assumption that \(\mathscr E_e\) is finite dimensional is needed for this consequence.

For every normalized charge word \(C_I\),
\[
\|\mathscr T_eC_I\Psi\|=\|\mathscr T_e\Psi\|.
\tag{31}
\]

Thus the exact coefficient of the critical logarithm is the same on the complete normalized charge orbit. The shell-flux recovery from the preceding note also obeys the quantitative consistency relation
\[
\|Q_R(Q_\alpha\Psi)-q_{e,\alpha}Q_R(\Psi)\|
\le C R^{-1/2}\|\Psi\|,
\tag{32}
\]
with constants for the fixed energy and column. Certified shell approximation errors must still be added using that note's flux budget.

## Why the center charge does not kill the monopole

The tempting inference “a scalar \(r^{-7}\) profile has a nonzero center charge, so its coefficient must vanish” omits the momentum-dependent recoupling of the whole positive-energy charge representation. The older [threshold multipole filtration, its algebraic limitation](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/threshold-multipole-filtration.md) already demonstrates this general limitation. Here is an explicit form adapted to the present unrestricted finite threshold fiber.

In this subsection write \(q_\alpha=q_{e,\alpha}\). Put \(t=|p|^2/2\) and \(k_\alpha(p)=\sum_jc_{\alpha j}p_j\). On the complete graded child/center product,
\[
\{q_\alpha,q_\beta\}=2e\delta_{\alpha\beta},\quad
\{k_\alpha,k_\beta\}=2t\delta_{\alpha\beta},\quad
\{q_\alpha,k_\beta\}=0.
\tag{33}
\]

For \(p\ne0\), define
\[
U(p)=\exp\left[
\frac{\arctan\sqrt{t/e}}{2\sqrt{et}}
\sum_{\alpha=1}^{16}k_\alpha(p)q_\alpha
\right].
\tag{34}
\]

The scalar coefficient extends analytically to \(t=0\) with value \(1/(2e)\); the sum is linear in \(p\) and anti-Hermitian. Therefore \(U\) is smooth and unitary near zero. The even products \(k_\alpha q_\alpha\) commute for distinct \(\alpha\), and their two-generator rotation gives
\[
(q_\alpha+k_\alpha(p))U(p)
=\sqrt{\frac{e+t}{e}}\,U(p)q_\alpha
\quad\text{for every }\alpha.
\tag{35}
\]

Take any nonzero linear map \(T\) from an abstract positive-energy multiplet into this target that intertwines its constant charges \(\widehat Q_\alpha\) with \(q_\alpha\). Such maps exist whenever that multiplet occurs in the target. Let \(\vartheta\) be a smooth compact radial cutoff equal to one near zero, and set
\[
\widehat u(p)=\frac{\vartheta(p)U(p)T}{t}.
\tag{36}
\]

This is \(L^2\) in dimension nine, and its threshold Hamiltonian source \(t\widehat u=\vartheta UT\) is smooth and compactly supported, with a nonzero value at zero. It therefore has a nonzero monopole. Nevertheless all sixteen charge defects are smooth and compactly supported:
\[
\boxed{
(q_\alpha+k_\alpha)\widehat u-\widehat u\,\widehat Q_\alpha
=
\frac{\vartheta(p)U(p)T\widehat Q_\alpha}
{\sqrt e\,(\sqrt{e+t}+\sqrt e)}.
}
\tag{37}
\]

Their inverse Fourier transforms are Schwartz. The linear part of \(U(p)\) supplies the subleading derivative tail that cancels the apparent first-order center-charge obstruction. Discarding it would impose an artificial equation on the leading monopole alone.

This is a consistent model coefficient with the correct product charge algebra; it is not an actual SU(3) eigenvector or a construction of its full physical complement. It proves only that even very strong charge-error decay does not algebraically force the map in (1) to vanish.

## Remaining question

The actual threshold flux now has a proved complete-supercharge intertwining property under the listed inherited estimates. Its undetermined content is reduced to the multiplicity map between the parent and retained child/center positive-energy supermultiplets.

Neither supersymmetry nor the leading center derivative sets that multiplicity map to zero. A nonzero lower bound, a dynamical vanishing identity, or a genuine compact-core/channel matching calculation remains necessary. The complete parent spectral problem, its complementary vector, and the original all-rank unbounded-positive-point-spectrum assertion remain unresolved.
