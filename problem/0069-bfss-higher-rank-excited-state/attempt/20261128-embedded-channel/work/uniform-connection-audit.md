# Uniform connection audit

Date: 2026-11-28. This note verifies the connection data and the
uniform comparison in [uniform corner transport](uniform-corner-transport.md).
The background and its residual are the actual Ward-compatible field
constructed there; the derivative estimates are those of
[uniform corner action](uniform-corner-action.md). The same actual
first variation, including every upper-limit connection term, is
retained when \(C_0=0\).

## The four connections are unchanged

Write the exact background as
\[
 {\cal B}=\chi(e_F,A,A,B,-B)^t,\qquad r^t{\cal B}=0.
\tag{A.1}
\]
It obeys both actual charge equations and all three fast equations.
Its residual is purely Cartan, vanishes on the breathing line, and
has first anisotropic derivative there along
\((1,1,-1,1)=2k_4\). These are exact source identities.

At the fixed regular section its scalar is selected from the same
actual field:
\[
 \chi_\rho(\delta)=
 \frac{e_f^tU_F(\rho;\delta)}
      {e_f^te_F(\rho,D(\rho;\delta))}.
\tag{A.2}
\]
On the breathing line \({\cal B}=U_b\). Set
\[
 w=U-{\cal B},\qquad E_1=\left.\partial_\delta w\right|_0.
\tag{A.3}
\]
The source of \(E_1\) has no component in
\(P_2=\operatorname{span}(e_f,e_C)\). Equation (A.2) sets
\(e_f^tE_{1,F}=0\) at the section. The charge direction in
this block is proportional to \(e_f+\mathcal K e_C\), with
\(\mathcal K>0\); charge orthogonality sets its other component
to zero. This unforced block remains zero throughout. The other
charge direction in \(P_5\) is removed by the same Ward identity.

There is a direct coefficient check. At fixed \(u\), the null
angular vector has derivative
\[
 \left.\partial_De_F\right|_0
       =-\frac{u^{-5/2}}8(r_0+e_f),\qquad
       k_1^t\partial_De_F=0.
\tag{A.4}
\]
Its three entries are
\(u^{-5/2}(-1/(4\sqrt3),-1/(8\sqrt6),-1/(8\sqrt2))^t\).
A variation of \(\chi\) only adds the breathing \(e_f\) direction.
The Cartan plane \((A,A,B,-B)\) has \(P_5\) projection only on
\(k_4\). Thus the first background variation has \(P_5\) support
only on \(r_0,k_4\).

Let \(a(s)\) be the actual normalized Jacobi field and
\(\lambda=\sqrt2u\). In the four-state convention of
[breathing response](breathing-response.md), this support gives
\[
 X_{\cal B}=(p_{\cal B},a/(2\lambda),0,0)^t.
\tag{A.5}
\]
The second component follows by differentiating \(r^t{\cal B}=0\),
including the derivative of \(r\). Its fast residual is exactly zero,
so the second chain equation remains
\[
 \left(\frac a{2\lambda}\right)'
 =b_1p_{\cal B}-\alpha\frac a{2\lambda}-a\ell_2.
\]
The definition of \(S_2\) in that note gives
\(p_{\cal B}=-S_2/b_1=p\). Therefore
\[
 \boxed{E_1=U_fS_5E_4W.}
\tag{A.6}
\]
All four coefficients \(C_0,C_1,d_1,d_4\) are unchanged.
There is no extra two-state, charge or null datum.

Fixed time and fixed \(u\) give the same derivative of \(w\):
their difference is a tangential derivative of \(w(u;0)\), which
vanishes identically on the entire breathing line. The Jacobi
normalization supplies exactly \(D_1=-2\lambda a\), as used
in the actual parameter \(\delta\).

## Full vector Fuchs remainder

The exact scalar equation gives
\[
 U_f=-K\lambda^{-1/2}(1+O(\lambda^2)),\qquad K>0.
\tag{A.7}
\]
The logarithmic derivative of \(-U_f\sqrt\lambda\), in
\(\lambda\), is \(O(\lambda)\). The actual Fuchs expansion gives
\[
 \begin{split}
 W_2&=C_0+C_1\lambda+O(\lambda^2),&
 W_3&=C_0-C_1\lambda+O(\lambda^2),\\
 W_1&=d_1\sqrt\lambda+O(\lambda^{3/2}),&
 W_4&=d_4\sqrt\lambda+O(\lambda^{5/2}).
 \end{split}
\tag{A.8}
\]
For the last estimate use the last chain equation, whose diagonal
correction in \(\lambda\) is \(O(\lambda)\), and whose bond
to \(W_3\) is \(O(\lambda^{3/2})\). The first \(x^3\)
correction, \(x=\sqrt\lambda\), only joins coordinates one and
two. In particular its action on the \(C_0\) mode enters
coordinate one, hence a Cartan correction after restoring the
frame; it does not create an omitted fast term of order \(u\).

The leading columns in the fixed seven-component basis are
\[
 \begin{split}
 J_0&=-K\lambda^{-1/2}(r_0-k_1),\\
 J_1&=-K\lambda^{1/2}(r_0+k_1),\\
 J_L&=Kk_4,\\
 J_R&=-K\sqrt{2/3}\lambda^{1/2}k_1
                    +K\sqrt{2/3}\lambda^{-1}k_2.
 \end{split}
\tag{A.9}
\]
These are precisely the \(D=0\) values of the four actual-normalized
inner columns in [corner mode observation](corner-mode-observation.md).
The last contains its full same-order fast/Cartan relative coefficient.

The frame satisfies
\(e_-{}_{\!C}=O(\lambda^{3/2})\),
\(e_+{}_{\!C}=O(\lambda^{-1})\), and
\(e_+{}_{\!F}=O(\lambda^{1/2})\).
With their exact leading coefficients, (A.7)--(A.8) prove
\[
 \boxed{
 R_1:=E_1-C_0J_0-C_1J_1-d_1J_L-d_4J_R,\qquad
 R_{1,F}=O(u^{3/2}),\quad R_{1,C}=O(u).
 }
\tag{A.10}
\]
The singular \(\lambda^{-1}\) frame factor is included. Every
fixed number of Euler derivatives preserves these two orders,
by the convergent Fuchs series.

## Composite and exact residual

Use \(M=(\mu-H)/\eta_u\), \(g={\cal R}/\eta_u\), and the
actual \(F=D_u\). The difference satisfies
\[
 w_u=M(u,D(u;\delta))w-g(u,D(u;\delta)).
\tag{A.11}
\]
Let \({\cal I}(u,D)\) contain the four explicit inner columns
and \({\bf a}=(C_0,C_1,d_1,d_4)^t\). Set
\[
 w_{\rm app}=\delta{\cal I}(u,D(u;\delta)){\bf a}
                                  +\delta R_1(u).
\tag{A.12}
\]
Its first parameter derivative is exactly \(E_1(u)\) for
every \(u>0\). The entire actual one-dimensional connection is
still in \(R_1\); it has not been replaced by cutoff data.

Put \({\cal P}=M{\cal I}-(\partial_u+F\partial_D){\cal I}\).
The equation \(E_1'=M_0E_1-D_1g_D(u,0)\) gives identically
\[
 \begin{split}
 {\cal E}:=(w_{\rm app})_u-Mw_{\rm app}+g
  ={}&\delta(M_0-M)R_1
       +\delta({\cal P}_0-{\cal P}){\bf a}\\
     &+g(u,D)-\delta D_1(u)g_D(u,0).
 \end{split}
\tag{A.13}
\]
The last line is exactly
\[
 [g(u,D)-Dg_D(u,0)]
          +(D-\delta D_1)g_D(u,0).
\tag{A.14}
\]
The actual action estimate gives \(D-\delta D_1=O(\delta^2)\)
uniformly. Every linear upper-limit term is therefore retained
and canceled by the exact first-variation equation.

The diagonal angular blocks of \(M\) have \(D\)-derivative
\(O(u^{-3})\), and the Yukawa blocks have derivative
\(O(u^{-3/2})\). With (A.10), the first term of (A.13) has
fast and Cartan bounds \(C\delta^2u^{-3/2}\) and
\(C\delta^2u^{-2}\). The inner columns have fast/Cartan degrees
\[
 \begin{array}{c|cc}
       &F&C\\ \hline
 J_0&-1/2&\text{absent}\\
 J_1&1/2&\text{absent}\\
 J_L&\text{absent}&0\\
 J_R&1/2&-1
 \end{array}
\]
and their actual residual derivatives obey
\[
 \begin{array}{c|cc}
       &|{\cal P}_{F,D}|&|{\cal P}_{C,D}|\\ \hline
 J_0&Cu^{-3/2}&Cu^{-2}\\
 J_1&Cu^{-1/2}&Cu^{-1}\\
 J_L&Cu^{-3/2}&Cu^{-1}\\
 J_R&Cu^{-1/2}&Cu^{-2}.
 \end{array}
\tag{A.15}
\]
For \(J_L\), the unsupplied fast Yukawa feed has \(u\)-time
size \(u^{1/2}\), hence derivative \(u^{-3/2}\). For \(J_R\)
the same-order feed is already supplied by its fast component.
Its remaining actual fast drift correction has size \(u^{3/2}\),
hence derivative \(u^{-1/2}\). The other orders follow directly
from the exact angular profiles, \(F=O(uD)\), \(F_D=O(u)\),
and the actual conormal velocity bounds. The ratio \(D/u^2\)
is never Taylor expanded as if it were uniformly small.

The background gives \(g_F=0\), \(g(u,0)=0\),
\(|g_{C,D}|\le C\), \(|g_{C,DD}|\le Cu^{-2}\).
The weaker latter bound \(Cu^{-3}\) already suffices.
Equations (A.13)--(A.15) yield
\[
 |{\cal E}_F|\le C\delta^2u^{-3/2},\qquad
 |{\cal E}_C|\le C\delta^2u^{-3}.
\tag{A.16}
\]

## Complete seven-state Green estimate

The actual uncoupled propagators satisfy
\(\|\Phi_F(u,t)\|\le C\sqrt{t/u}\) and
\(\|\Phi_C(u,t)\|\le Ct/u\), while the off-diagonal matrix
in physical time has size \(Cu^{-1/2}\).
Set \(\mathfrak F=\sqrt u\,|e_F|\), \(\mathfrak G=u|e_C|\).
The coupled Volterra inequalities on \([u,t]\), including
repeated feedback, imply after small-section absorption
\[
 \sup\mathfrak F\le C[\mathfrak F(t)+(t-u)\mathfrak G(t)],
 \quad
 \sup\mathfrak G\le C[\mathfrak G(t)+t(t-u)\mathfrak F(t)].
\tag{A.17}
\]
The absorption constant is uniform because
\(t(t-u)^2\le\rho^3\). Thus the full propagator has
\[
 \|\Phi_{FC}(u,t)\|\le Ct(t-u)/\sqrt u,\qquad
 \|\Phi_{FF}(u,t)\|\le C\sqrt{t/u}.
\tag{A.18}
\]
All four Cartan directions and their repeated feedback are present.

For an inhomogeneous \(u\)-equation this gives
\[
 |e_F(u)|\le C_\rho u^{-1/2}|e(\rho)|
 +Cu^{-1/2}\int_u^\rho
       [t^{1/2}|f_F(t)|+t^2|f_C(t)|]\,dt.
\tag{A.19}
\]
The actual fixed-section data differ from the composite by
\(O_\rho(\delta^2)\). Applying (A.19) to (A.16) proves
\[
 \boxed{
 |(w-w_{\rm app})_F(u)|
 \le C_\rho\delta^2u^{-1/2}(1+|\log(u/\rho)|).
 }
\tag{A.20}
\]
At the crest this is \(O(c^{7/2}|\log c|)\);
the unpropagated term \(\delta R_{1,F}\) is \(O(c^{7/2})\).
Both are \(o(c^{5/2})\), with the actual zero \(C_0=0\)
preserved exactly when applicable.

## A same-order null term remains unexpanded

The full \({\cal B}(u,D)\) is retained. Its scalar equation
may give only \(\chi_{DD}=O(u^{-1})\), so a nonlinear part
of its fast field can have norm as large as
\[
 O(\delta^2u^{-3/2})=O(c^{5/2})
\tag{A.21}
\]
at the crest. A norm estimate alone cannot discard it.
Its observation is nevertheless exactly zero because
\(r^t{\cal B}=0\) holds before expansion. The composite therefore
must not replace this background by \({\cal B}_0+\delta{\cal B}_1\).

The comparison preserves the actual two integer connections,
both half-mode coherences, every linear upper-limit term, and
this nonlinear null contribution. It pays the finite-dimensional
uniform remainder. It does not identify the resulting leading
transport with the exact full BFSS core-to-outgoing matching map.

