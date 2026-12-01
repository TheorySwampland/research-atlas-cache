# Certified primary-moment tail for a free radial pair

## Result and setup

The [bounded sewing theorem](bounded-sewing.md) supplies a positive
truncation error for the Gaussian mode algebra. This note identifies
actual local free-field radial preparations to which it applies and
propagates that error to the joint primary-moment Gram matrix. The final
bound is a matrix upper completion, suitable for the atom inequality in
[the finite-jet construction](primary-jet.md).

Write $\mathcal B_\tau(f\otimes g)=(e^{-\tau D}f)(e^{-\tau D}g)$ on
the complete three-dimensional free scalar Gaussian oscillator space.
The preceding theorem gives

\[
\mathcal M_{\tau,\beta}
:=\|e^{\beta D/2}\mathcal B_\tau\|_{\mathrm{HS}}^2<\infty,
\qquad
\tau>\log3,\quad 0<\beta<2\log\frac{e^\tau-1}{2}.
\]

At $\tau=\log4$, $\beta=2\log(4/3)$ its explicit bound is
$\mathcal M_{\tau,\beta}<7$. Vacuum energy is subtracted.
The mixed example below uses the actual insertion radius $r=1/8$;
the earlier $r=1/2$ exact Ward check has a different geometry.

## Radial pair


The equal-time Gaussian algebra alone must not be identified with a
local spacetime OPE. There is nevertheless an explicit, controlled map
from the actual free scalar radial pair into this algebra. This gives a
genuine application to the primary-resolving Gram hierarchy, at a
strictly specified small-radius geometry.

Choose real spherical mode functions with
\(\sum_m e_{\ell m}(n)e_{\ell m}(n')=P_\ell(n\cdot n')\), and put

\[
f_r(n)=\sum_{\ell,m}r^\ell e_{\ell m}(n)X_{\ell m}.
\]

Then

\[
\langle f_r(n),f_r(n)\rangle=\frac1{1-r^2},\qquad
\langle f_r(n),f_r(-n)\rangle=c_r:=\frac1{1+r^2}.
\]

These are the creation-wavefunction kernels of the free local scalar,
under the usual unitary Fock-to-Gaussian identification. A two-creation
state maps to the Gaussian Wick product, so the physical normalized,
vacuum-subtracted pair is

\[
\Psi_\phi(r,n)
=2r\,\phi(rn)\phi(-rn)\Omega-\Omega
\longleftrightarrow 2r:f_r(n)f_r(-n):_\gamma
=2r\,[f_r(n)f_r(-n)-c_r].
\tag{1}
\]

In particular the Gaussian subtraction is \(c_r\), while the physical
flat-space contraction before the normalized pair is formed is
\(1/(2r)\). Conflating those two contractions would give the wrong
bridge for higher Wick fields.

Let \(R=e^\tau r<1\). Since the one-particle energy is
\(\ell+1/2\),

\[
e^{-\tau D}f_R(n)=e^{-\tau/2}f_r(n).
\]

Set \(g_{\phi,\pm}=e^{\tau/2}f_R(\pm n)\) and
\(F_\phi=g_{\phi,+}\otimes g_{\phi,-}\). Then
\(\mathcal B_\tau F_\phi=f_r(n)f_r(-n)\), and

\[
\Psi_\phi=P_{\Omega^\perp}\mathcal B_\tau U_\phi,
\qquad U_\phi=2rF_\phi.
\tag{2}
\]

The projection commutes with \(D\). It can only decrease the weighted
norm, giving

\[
\int e^{\beta E}\,d\mu_{\Psi_\phi}(E)
\le4r^2\mathcal M_{\tau,\beta}
\left(\frac{e^\tau}{1-e^{2\tau}r^2}\right)^2.
\tag{3}
\]

This argument requires \(\tau>\log3\) and \(e^\tau r<1\), so
it is available for \(r<1/3\). It does not certify the earlier
\(r=1/2\) Gram matrix. Taking \(\tau=\log4,r=1/8\) gives
\(R=1/2\), \(\|g_{\phi,\pm}\|^2=16/3\), and

\[
\boxed{\int e^{\beta E}\,d\mu_{\Psi_\phi}(E)<\frac{112}{9},
\qquad
\|(1-\Pi_L)\Psi_\phi\|^2
<\frac{112}{9}\left(\frac34\right)^{2L},
\quad\beta=2\log(4/3).}
\tag{4}
\]

### The mixed scalar pair

For the unit-normalized free field
\(\epsilon=:\phi^2:/\sqrt2\), physical Wick expansion gives

\[
\Psi_\epsilon(r,n)
=4r^2\epsilon(rn)\epsilon(-rn)\Omega-\Omega
\longleftrightarrow
2r^2:f_r(n)^2f_r(-n)^2:_\gamma
+4r:f_r(n)f_r(-n):_\gamma.
\tag{5}
\]

Define

\[
g_{\epsilon,\pm}=\frac{e^\tau}{\sqrt2}:f_R(\pm n)^2:_\gamma,
\qquad F_\epsilon=g_{\epsilon,+}\otimes g_{\epsilon,-}.
\]

Second quantization preserves Gaussian Wick products, hence

\[
\mathcal B_\tau F_\epsilon
=\frac12:f_r(n)^2:_\gamma:f_r(-n)^2:_\gamma
=\frac12:f_r(n)^2f_r(-n)^2:_\gamma
+2c_r:f_r(n)f_r(-n):_\gamma+c_r^2.
\]

Consequently the correct preparation input, including the difference
between the Gaussian and physical contractions, is

\[
\boxed{\Psi_\epsilon=P_{\Omega^\perp}\mathcal B_\tau U_\epsilon,
\quad U_\epsilon=4r^2F_\epsilon+4raF_\phi,
\quad a=1-2rc_r.}
\tag{6}
\]

Write \(s=e^\tau/(1-R^2)\). Then
\(\|F_\phi\|^2=s^2\), \(\|F_\epsilon\|^2=s^4\), and
\(F_\phi\perp F_\epsilon\): their tensor-factor chaos orders are
\((1,1)\) and \((2,2)\). The two-column input Gram matrix is exactly

\[
R_U=\begin{pmatrix}
4r^2s^2&8r^2as^2\\
8r^2as^2&16r^4s^4+16r^2a^2s^2
\end{pmatrix}.
\tag{7}
\]

At \(\tau=\log4,r=1/8\), it is

\[
R_U=\begin{pmatrix}
16/9&1568/585\\
1568/585&256/81+153664/38025
\end{pmatrix},\qquad a=49/65.
\tag{8}
\]

For the matrix-valued spectral measure of the two actual radial
preparations, the weighted operator bound therefore gives

\[
\boxed{\int e^{\beta E}\,dM(E)
\preceq\mathcal M_{\tau,\beta}R_U\prec7R_U.}
\tag{9}
\]

The off-diagonal entries are covered by this single positive matrix
inequality; separate absolute-value estimates are unnecessary.

### Tail completion for the primary atom Gram matrix

Let \(Q=\sum_\mu P_\mu K_\mu\) and retain the commuting probes
\(p=(1,D,Q,J^2)\). On a positive-energy unitary conformal module in
three dimensions,

\[
J^2\le D(D+1)\le(1+D)^2,
\qquad Q=D(D-3)+J^2-C_2\le3(1+D)^2.
\]

For the second inequality it suffices that \(C_2\ge-9/4\): this
follows from \(C_2=\Delta_0(\Delta_0-3)+j_0(j_0+1)\) and the
unitary primary bounds. The spin inequality follows from
\(j\le j_0+n\le\Delta_0+n=E\) at descendant level \(n\).
These statements also follow directly in the free Fock space. Thus
\(\sum_i p_i^2\le12(1+D)^4\).

Let \(H\) be the \(8\times8\) Gram matrix of
\(p_i\Psi_a\), \(a\in\{\phi,\epsilon\}\), ordered first by
probe and then by field, and let \(H_L\) project those vectors onto
energy \(E\le L\). The operators commute with the energy projection.
For arbitrary coefficient vectors \(z_i\in\mathbb C^2\),
Cauchy--Schwarz in the joint spectral representation gives

\[
\begin{split}
z^*(H-H_L)z
&\le12\sup_{E>L}[(1+E)^4e^{-\beta E}]
\sum_i z_i^*\left(\int e^{\beta E}\,dM(E)\right)z_i.
\end{split}
\]

For \(L\ge4/\beta-1\), the supremum is at most
\((L+1)^4e^{-\beta L}\). At the explicit parameters above,
\(L\ge6\) suffices since \(\log(4/3)>2/7\). Combining with
(9) yields

\[
\boxed{0\preceq H-H_L\preceq
84(L+1)^4\left(\frac34\right)^{2L}(I_4\otimes R_U),
\qquad L\ge6.}
\tag{10}
\]

Therefore \(H_L\) plus the displayed positive error matrix is a
certified upper completion of \(H\). Replacing \(H\) by this
completion in the spin-two primary-atom constraint
\(H-(v_*\otimes I_2)W(v_*\otimes I_2)^*\succeq0\),
\(v_*=(1,\Delta_*,0,6)\), gives an honest finite-cutoff outer
constraint. The corresponding one-column constant is
\((448/3)(L+1)^4(3/4)^{2L}\).

This does not supply interacting Ising four-point data or prove an
interacting gap. It joins the bounded tensor sewing and the primary
detector on a genuine mixed free-field radial preparation, with explicit
norm errors and a stated geometry. The sharp restriction on the
preimage radius is part of the result.

## Safe finite atom constraint

Set

\[
\varepsilon_L=84(L+1)^4(3/4)^{2L},\qquad
\overline H_L=H_L+\varepsilon_L(I_4\otimes R_U),\qquad L\ge6.
\]

Then $H_L\preceq H\preceq\overline H_L$. For any actual mixed
spin-two primary atom $W\succeq0$ at dimension $\Delta_*$,

\[
\boxed{\overline H_L
 -(v_*\otimes I_2)W(v_*\otimes I_2)^\dagger\succeq0,
\qquad v_*=(1,\Delta_*,0,6)^{\mathsf T}.}
\]

This follows by adding the two positive matrices
$H-(v_*\otimes I_2)W(v_*\otimes I_2)^\dagger$ and
$\overline H_L-H$. It is a necessary condition even if the target atom
lies beyond the retained cutoff.

Using $H_L$ without this completion would reverse the needed protection:
a positive high-energy contribution has been removed, so a Christoffel
upper bound computed from $H_L$ can underestimate the true atom mass.
A tiny eigenvalue of the truncated Gram matrix cannot by itself justify
an exact null or exclusion. More generally, if a numerical jet matrix
$\widehat H$ obeys a certified Loewner error bound
$H\preceq\widehat H+\delta R$, the safe atom constraint uses
$\widehat H+\delta R$.

For the stated free preparation, $H$ is also computable directly from
exact Wick jets; the completion is useful when deliberately using a
finite intermediate space. It is a reproducible calibration of a
norm-controlled crossing construction. It is not an interacting Ising
bound: that would require a valid estimate or certified jet enclosure
throughout the unknown interacting feasible set.

The algebraic constants are checked by
[verify_sewing.py](../script/verify_sewing.py). The companion
[verify_ward.py](../script/verify_ward.py) checks that the same spectral
variables are realized by genuine four-point derivatives.
