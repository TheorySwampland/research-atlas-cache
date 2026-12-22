# Instantaneous coherent force coercivity in the complete SU(2) child

Date: 2026-10-28. Uncompressed-force-repulsion continuation after `a45554581d009f8aefe8dfa4358499d362c9d39c`.

**Status:** new analytic form inequalities for the complete child Hamiltonian and the specified fifth-order force multiplier. They apply to arbitrary coherent vectors, not only eigenvectors, time averages or a prepared point window. Child color may be nontrivial. Their application to the full, uncompressed force model is in [uncompressed force repulsion](su3-uncompressed-force-repulsion.md). They do not identify that model with the entire parent Hamiltonian.

## 1. Operator and explicit constant

Use the original trace normalization on the nine SU(2) positions B. Write

\[
h=-\tfrac12\Delta_B+U(B)+V(B),\qquad
T=-\tfrac12\Delta_B,\qquad
U=\sum_{i<j}|B_i\times B_j|^2,\qquad r=|B|.
\tag{1}
\]

Here h can be the physical singlet child or the ambient child, whose closed nonnegative form is the average of all sixteen squared charges. The entire 48-Majorana child module and any center Clifford spectator are retained. An individual charged-child supercharge square is not identified with h.

The actual multiplier calculated in the pinned fifth-order normal form is

\[
\mathcal M=\tfrac14\bigl(|F|^2+V_F(F)\bigr),\qquad F=\nabla U.
\tag{2}
\]

No new calculation of that normal-form coefficient is claimed. Only the linear Yukawa bound

\[
\|V_F(Z)\|\le c|Z|,\qquad c=8\sqrt3,
\tag{3}
\]

is needed. This convenient complete-fiber bound is weaker than the source's sharp SU(2) constant; the stronger constant is not necessary here.

Fix a real number ell>14, and retain the direct sum of complete ordinary Spin(9) types mu satisfying mu_2>=ell. Any further reducing gauge restriction is allowed. Set

\[
\begin{gathered}
L_\ell=8+\max\{0,\lceil\ell-6\rceil\}>16,\qquad
D_\ell=\frac{625}{4}+
\left(\sqrt{2\ell^2+12\ell}-\sqrt{78}\right)_+^2,\\
\chi_\ell=1-\frac{256}{L_\ell^2}>0,\qquad
K_\ell=\left(\frac{3L_\ell^2D_\ell\chi_\ell^2}{32}\right)^{3/2}>0.
\end{gathered}
\tag{4}
\]

The symbol chi_ell in (4) is a number, not a spatial cutoff. All constants are explicit functions of the angular lower bound. No eigenstate moment, spectral spacing, multiplicity bound or prepared-window norm enters them.

For every normalized vector in this angular subspace with finite child energy E=q_h[psi] and finite force form, the new inequalities are

\[
\boxed{\langle U\rangle\langle T\rangle^2
\ge\frac{3L_\ell^2D_\ell}{32},\qquad
\langle T\rangle\le E/\chi_\ell,}
\tag{5}
\]

and hence

\[
\boxed{\langle\mathcal M\rangle\ge\frac{K_\ell}{E^3}-24.}
\tag{6}
\]

E is the energy expectation of this vector, not an eigenvalue. In particular coherence among arbitrarily many distinct child energies is not removed in (6).

More importantly, for every chosen energy scale Lambda>0, (6) implies the linear, uncompressed form inequality

\[
\boxed{
\mathcal M+\nu_\ell(\Lambda)h\ge c_\ell(\Lambda)I,\qquad
\nu_\ell(\Lambda)=\frac{3K_\ell}{\Lambda^4},\quad
c_\ell(\Lambda)=\frac{4K_\ell}{\Lambda^3}-24.
}
\tag{7}
\]

Equation (7) is on the whole high-angular child space, including its arbitrarily high energies and every allowed color. It is not merely a compression to an interval.

## 2. Angular input and its scope

The [color-averaged estimate](su2-color-averaged-threshold.md), Sections 2--4, and its [ambient extension](su3-angular-fast-gap.md), Section 1, give for a normalized smooth angular-core vector and every alpha>0

\[
\frac{4\alpha}{3}\langle T\rangle+\langle U\rangle
\ge\sqrt\alpha\,L_\ell\langle r\rangle,
\qquad
2\langle T\rangle\ge D_\ell\langle r^{-2}\rangle.
\tag{8}
\]

The first inequality precedes adding the Yukawa term, so alpha is not restricted by a positive remaining kinetic coefficient. It follows by applying the sixteen-dimensional transverse oscillator inequality in every fixed color direction, then averaging the color sphere. The mean transverse gradient costs at most two-thirds of the full gradient, and the mean axis length is at least r/2. The slice excludes oscillator levels below max(0,ceil(mu_2-6)).

The second inequality allocates the radial derivative to the 27-dimensional Hardy constant 625/4 and the independent tangential derivative to the orbital Casimir. The full fermionic Casimir bound is 78; C_2(mu)>=2ell^2+12ell. It does not add a radial Hardy term to a bound already consuming the complete gradient.

The finite-dimensional representation input is F_48=F_16^{graded tensor 3}, with F_16=44+84+128. The primary source is Hoppe--Lundholm--Trzetrzelewski, [arXiv:0809.5270v2, Introduction](https://arxiv.org/html/0809.5270v2#S1). Only this representation fact is used, not a ground-state assertion. The normalization and the derivations of 6, 78 and (8) are fixed by the two cited local notes.

No step of the color average, the angular estimate or (3) needs a child gauge singlet. The ambient extension therefore includes all compensating child colors encountered in a parent channel. Since T,U,r and r^{-2} are rotation scalars, the same bounds with the uniform constants (4) hold on arbitrary coherent sums of the retained ordinary types. They also hold after tensoring an arbitrary spectator Hilbert space.

## 3. A kinetic--potential uncertainty product

Put t=<T>, u=<U>, and m=<r>. A nonzero normalized square-integrable core vector has t>0. Optimize the first part of (8) over z=sqrt(alpha)>0:

\[
u\ge\sup_{z>0}\left\{zL_\ell m-\frac43z^2t\right\}
=\frac{3L_\ell^2m^2}{16t}.
\tag{9}
\]

Jensen's inequality for the convex function r^{-2}, together with the second part of (8), gives

\[
2t\ge D_\ell\langle r^{-2}\rangle\ge D_\ell/m^2.
\]

Substitution into (9) proves the first inequality in (5). This uses expectations with respect to the actual full spinor density, not an angularly averaged state. It is the required instantaneous relation between kinetic and quartic potential energy; no virial or stationarity equation is invoked.

To prove the second part of (5), combine (9) before optimization, or equivalently (8), with <V>>=-c m:

\[
E\ge\left(1-\frac43z^2\right)t+(L_\ell z-c)m.
\tag{10}
\]

Take z=c/L_ell. The m coefficient vanishes exactly and, since c^2=192, the t coefficient becomes chi_ell from (4). Thus E>=chi_ell t>0. This choice is legitimate because L_ell>16 makes c/L_ell<sqrt(3)/2. A nearby larger z in (10) has both coefficients strictly positive, supplying the form-domain moment control used below.

Combining both parts of (5) now gives

\[
\boxed{\langle U\rangle\ge
\frac{3L_\ell^2D_\ell\chi_\ell^2}{32E^2},\qquad
\langle U\rangle^{3/2}\ge K_\ell/E^3.}
\tag{11}
\]

This lower bound is deliberately not an optimal constrained energy formula. Its purpose is to retain the energy coherence which an eigenstate virial calculation does not control.

## 4. From quartic energy to the actual force multiplier

The source [force inequality](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-force-yukawa-bound.md), equations (12)--(14), gives

\[
\Phi:=\tfrac14|\nabla U|^2\ge2U^{3/2}.
\tag{12}
\]

Its scalar proof can be recorded briefly. If lambda_1,lambda_2,lambda_3 are the nonnegative eigenvalues of the color covariance, write tau=sum lambda_i, u=sum_(i<j)lambda_i lambda_j, and d=lambda_1 lambda_2 lambda_3. Then Phi=tau u+3d. For tau>=2sqrt(u), the assertion is immediate. Otherwise sqrt(3)<=tau/sqrt(u)<2, and Schur's degree-three identity tau^3+9d>=4tau u gives

\[
\Phi/u^{3/2}\ge(7z-z^3)/3\ge2,
\qquad z=\tau/\sqrt u\in[\sqrt3,2].
\]

The case u=0 is immediate. This is an inequality for the original SU(2) polynomial, not a general statement for arbitrary potentials.

By (3), pointwise on the entire Clifford fiber,

\[
\mathcal M\ge\Phi-\frac c2\sqrt\Phi
\ge(1-\epsilon)\Phi-\frac{12}{\epsilon}I,
\qquad 0<\epsilon<1.
\tag{13}
\]

In particular M>=-12I by completing the square, and taking epsilon=1/2 gives M>=Phi/2-24I. The exact norm bound used by the pinned source improves these harmless constants, but no improvement is used here.

Use (12), Jensen for U^{3/2}, and (11). This proves (6), and also the more flexible estimate

\[
\boxed{\langle\mathcal M\rangle\ge
\frac{2(1-\epsilon)K_\ell}{E^3}-\frac{12}{\epsilon}.}
\tag{14}
\]

It follows that every normalized coherent vector of mean child energy at most Lambda obeys <M>>=K_ell/Lambda^3-24. Such a vector need not even be spectrally supported below Lambda; an upper bound on its expectation is sufficient.

## 5. Remove the energy cutoff rather than suppress its leakage

For E,Lambda>0, convexity gives the exact tangent inequality

\[
E^{-3}\ge4\Lambda^{-3}-3E\Lambda^{-4}.
\tag{15}
\]

Substitute (15) into (6), then restore arbitrary normalization. The result is precisely (7). It holds on a common form core and extends to the full form domain. In particular no P_W or 1-P_W occurs on either side, and no estimate for a selected off-window block is needed to apply it.

For comparison with the prior method, the pinned [positive-child force-sign note](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-positive-child-force-sign.md) proved instantaneous positivity within an exact high eigenvalue and finite-time positivity for coherent point windows. It explicitly left the instantaneous sign of a general cross-energy compression open. Here that sign is controlled in a specified high-angular/energy regime, and (7) handles its entire spectral complement by an explicit amount of child energy. This is not a new proof of the earlier virial theorem, and it does not cover all low-angular high-radial-energy states.

The family (14) similarly yields

\[
\mathcal M+\frac{6(1-\epsilon)K_\ell}{\Lambda^4}h
\ge\frac{8(1-\epsilon)K_\ell}{\Lambda^3}-\frac{12}{\epsilon}.
\tag{16}
\]

It can improve constants when a specific Lambda is fixed. The companion uses epsilon=1/2, so that its formulas stay elementary and explicit.

## 6. Domain and high-angular scale

Choose any z strictly between c/L_ell and sqrt(3)/2 in (10). Both coefficients are positive. Applying this bound to differences of angular-core approximants proves that the closed h form controls the full gradient and r^{1/2} norm. The kinetic and quartic forms are then separately finite: the negative linear Yukawa integral is controlled by the latter norm, and the original local form identity passes through radial cutoffs. Thus no subtraction of infinite positive forms occurs in (9)--(11).

The common form domain with M is equivalently the intersection of the h form domain with the |F| multiplication domain; (13) and the analogous upper Young bound show the equivalence after adding a constant. Compact radial cutoffs preserve every angular and gauge restriction, and angular-core smoothing and projection give density. Inequalities (7) and (16) therefore pass to the closed forms. An infinite positive force expectation makes the lower inequalities automatic. Density matrices with finite forms satisfy the linear estimates by summation and approximation; no selection of a single favorable magnetic component is required.

At large ell,

\[
K_\ell=\frac{3\sqrt3}{64}\,\ell^6(1+o(1)).
\tag{17}
\]

Thus for ell=c_0 k and Lambda=E_0 k^{4/3}, the instantaneous force lower bound is of order k^2, whereas the coefficient nu in (7) is of order k^{2/3}. The exact finite-weight formulas (4) and (7), not the asymptotic, are the usable inequalities. Their conversion into a full uncompressed threshold bound is the companion's main result.

## Evidence boundary

The new deduction is the optimized angular uncertainty product and its coherent, uncompressed force form. The color-slice estimate and angular Casimir bookkeeping are inherited with their exact constants; the source identification of M as the full order-five residue is a separate research premise. Neither full-parent spectral exclusion nor a signed sum of all higher-order corrections has been shown.

No numerical example, spectral diagonalization, new research script, independent audit or unavailable subagent execution was used. Necessary internal derivation checks concerned the factor between T and the gradient form, the unrestricted oscillator parameter, the tangent-inequality direction, all color outputs, and extension of the linear form inequality.
