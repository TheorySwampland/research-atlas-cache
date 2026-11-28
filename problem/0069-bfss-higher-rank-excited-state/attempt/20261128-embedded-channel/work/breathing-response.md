# Breathing response

Date: 2026-11-28. This note fixes the actual first anisotropic
response of the inward triangle breathing characteristic. It uses
the complete seven-dimensional transport and its analytically
normalized well germ from [endpoint transport](endpoint-transport.md).
The result is an explicit four-state boundary connection problem
with a strictly signed scalar source. Its terminal connection
coefficient has not been shown to be nonzero.

## Actual shape and normalization

Use \(j=\sqrt3/2\), \(E=9/2\), and
\[
 u=v=\lambda/\sqrt2,\quad 0<\lambda<1,\qquad
 \omega=\sqrt3,\quad \mu=\omega/2,\quad
 h=\lambda'=-\frac{\omega f}{\lambda},\quad
 f=(1-\lambda)\sqrt{1+2\lambda}.
\tag{B.1}
\]
Then \(h^2=3/\lambda^2-9+6\lambda\) and
 \(h'=3-3/\lambda^3\). Time increases from the well
 \(s=-\infty\), where \(\lambda=1\), toward the finite-time
corner \(\lambda=0\).

Let \(a(s)\) be the actual Jacobi variation of
 \(q_a=(u-v)/\sqrt2\) on this characteristic. It satisfies
\[
 a''=V_a a,\qquad V_a=\frac9{\lambda^4}+\frac3{2\lambda},
 \qquad a\sim-A_w(1-\lambda)^{\nu/3},\quad
 \nu=\sqrt{21/2},\quad A_w>0.
\tag{B.2}
\]
The negative sign chooses the ordered direction \(u<v\).
The well condition is the unstable analytic germ in the
linearizing anisotropy variable; it does not allow an independently
chosen homogeneous fermion solution.
Equivalently,
\[
 \left(\frac3{\lambda^2}-9+6\lambda\right)a_{\lambda\lambda}
 +\left(3-\frac3{\lambda^3}\right)a_\lambda
 -\left(\frac9{\lambda^4}+\frac3{2\lambda}\right)a=0.
\tag{B.3}
\]
The two corner indicial exponents are \(-1,3\).
Because \(a<0\), \(a'<0\), and \(a''<0\) persist after leaving
the well, the growing corner coefficient cannot vanish: the
 \(\lambda^3\) branch would tend to zero. Rescale the Jacobi
variation once so that
\[
 \lim_{\lambda\downarrow0}(-2\lambda a)=1.
\tag{B.4}
\]
This is the first variation of the actual corner anisotropy
 \(D=v^2-u^2=-2\lambda q_a\); it is not a freely prescribed
forcing function.

## Complete five-state source

Use \(K=(k_0,\ldots,k_4)\) from (E.29) of the cited note,
 \(k_0=r_0\), and \(N=(e_f,e_C)\). In this fixed basis the
actual breathing block is
\[
 H_5=\frac\omega2
 \begin{pmatrix}
 0&\lambda^{-2}&\lambda^{-1/2}&\lambda^{-1/2}&\sqrt2\lambda^{-1/2}\\
 \lambda^{-2}&0&-\lambda^{-1/2}&\lambda^{-1/2}&0\\
 \lambda^{-1/2}&-\lambda^{-1/2}&-2\lambda^{-2}&0&0\\
 \lambda^{-1/2}&\lambda^{-1/2}&0&2\lambda^{-2}&0\\
 \sqrt2\lambda^{-1/2}&0&0&0&0
 \end{pmatrix},
\tag{B.5}
\]
and the actual anisotropic derivative, including angular and
Yukawa terms, is
\[
 H_{a,52}=\left.K^t\partial_{q_a}H\,N\right|_{q_a=0}
 =\begin{pmatrix}
 -5\omega/(4\lambda^3)&\sqrt6/(4\lambda^{3/2})\\
 -\omega/(4\lambda^3)&0\\
 -\omega/(4\lambda^{3/2})&0\\
 -\omega/(4\lambda^{3/2})&0\\
 0&2\omega/\lambda^3
 \end{pmatrix}.
\tag{B.6}
\]

For the actual dual external vector on the breathing line write
 \(U_b=U_f e_f+U_Ce_C\). Ward gives
\[
 \mathcal K=\frac{\omega/\lambda-h}{\sqrt{6\lambda}}>0,
 \quad U_C=-U_f/\mathcal K,\quad
 \frac{U_f'}{U_f}=\mu+\alpha,\quad
 \alpha=\frac\omega{2\lambda^2}
             -\frac3{\omega/\lambda-h},\quad
 U_f(-\infty)=-1/\sqrt3.
\tag{B.7}
\]
Thus the unknown breathing amplitude factors out exactly. Put
 \(\delta U_5=U_f Z\). The actual first variation is
\[
 \boxed{Z'=-(H_5+\alpha I)Z-aL,\qquad
 L=H_{a,52}(1,-1/\mathcal K)^t.}
\tag{B.8}
\]
The moving residual vector contributes an essential second term:
\[
 \frac{\delta(r^tU)}{U_f}=y:=Z_0-\frac a{2\lambda}.
\tag{B.9}
\]
Indeed \(\partial_{q_a}r=(k_1-e_f)/(2\lambda)\) on the
breathing line. Omitting this derivative changes the observation.

At the well, \(\mathcal K=1/\sqrt2\), \(\alpha=-\mu\),
and
\[
 L_0=(-7\sqrt3/4,-\sqrt3/4,-\sqrt3/4,
              -\sqrt3/4,-2\sqrt6)^t.
\]
The actual analytic germ imposes
\[
 \frac Za\longrightarrow
 z_*:=-(\nu I+H_5(1)-\mu I)^{-1}L_0
 =\frac1{1916}\begin{pmatrix}
 -959+576\sqrt{14}\\
 -801+99\sqrt{14}\\
 -666-63\sqrt{14}\\
 -936+261\sqrt{14}\\
 43\sqrt2+1238\sqrt7
 \end{pmatrix}.
\tag{B.10}
\]
In particular
\[
 \frac ya\longrightarrow
 \frac{576\sqrt{14}-1917}{1916}>0.
\tag{B.11}
\]
The asymptotic ratio (B.10) is necessary but, by itself, is not the
full boundary prescription: homogeneous solutions that vanish
faster at the well must also be excluded by the prescribed analytic
germ. This distinction is retained below.

## Exact charge elimination

On the triplet 
 \( (k_1,(k_2+k_3)/\sqrt2,(k_2-k_3)/\sqrt2)\),
the fixed form \(S_5\) has signs \((-,-,+)\); on
 \(k_0,k_4\) its signs are \(+,-\). The explicit zero-frequency
forward charge, with no \(k_0,k_4\) component, is
\[
 q_c=\left(\sqrt{2\lambda/3},
                   -\frac1{\sqrt3\lambda},-\frac h3\right)^t.
\tag{B.12}
\]
Direct substitution proves all three identities
\[
 q_c'=H_5q_c,\qquad q_c^tS_5q_c=-1,
 \qquad H_{a,52}^tq_c=0.
\tag{B.13}
\]
The last identity means that the first variation of this charge
has zero \(P_2\) component: its equation is homogeneous and its
analytic well germ vanishes. Consequently the actual response
satisfies the **homogeneous** constraint \(q_c^tZ=0\). There is
no discarded inhomogeneous charge source in the following
four-state reduction.

Put \(P=1+2\lambda^3\) and, in the displayed triplet, define
\[
 n=\frac{(\sqrt2\lambda^{3/2},-1)^t}{\sqrt P},\quad
 e_- =\frac{(1,\sqrt2\lambda^{3/2},0)^t}{\sqrt P},\quad
 e_+=\left(-\frac h3 n,\frac{\sqrt P}{\sqrt3\lambda}\right)^t.
\tag{B.14}
\]
They are orthogonal to \(q_c\) for \(S_5\), with norms \(-1,+1\).
Let \(E_4=(k_4,r_0,e_-,-e_+)\). Define \(X\) by
 \(S_5Z=E_4X\); the inverse here is the inverse for the
indefinite orthonormal frame, not Euclidean projection. The actual
moving-frame equation is
\[
 X'=(J_4-\alpha I)X-a\ell,
 \quad J_4=\begin{pmatrix}
 0&b_1&0&0\\b_1&0&b_2&0\\0&b_2&0&b_3\\0&0&b_3&0
 \end{pmatrix},
\tag{B.15}
\]
\[
 b_1=\frac{\sqrt6}{2\sqrt\lambda},\qquad
 b_2=\frac{\sqrt3\sqrt P}{2\lambda^2},\qquad
 b_3=\frac{9\sqrt\lambda}{\sqrt2P},\qquad
 \ell=\begin{pmatrix}
 2\omega/(\mathcal K\lambda^3)\\
 -5\omega/(4\lambda^3)-\sqrt6/(4\mathcal K\lambda^{3/2})\\
 b_2/(2\lambda)\\0
 \end{pmatrix}.
\tag{B.16}
\]
The last bond includes the full frame derivative. Its simplification
uses \(h^2\lambda^2-3P=-9\lambda^2\); dropping that derivative
would give a different system.

## Scalar source with a proved sign

The observation is \(y=X_2-a/(2\lambda)\), with one-based
four-state indices. Set \(Y=X-ae_2/(2\lambda)\). Then
\[
 Y'=(J_4-\alpha I)Y+S_1e_1+S_2e_2,
\tag{B.17}
\]
\[
 \begin{split}
 S_1&=a\left(\frac{b_1}{2\lambda}
                    -\frac{2\omega}{\mathcal K\lambda^3}\right),\\
 S_2&=a\left(\frac\omega{\lambda^3}
       +\frac h{2\lambda^2}+\frac3{\omega-h\lambda}\right)
                                      -\frac{a'}{2\lambda}.
 \end{split}
\tag{B.18}
\]
Both the actual shape derivative and Yukawa term remain in this
expression. Now take the further exact shift
\[
 p=-S_2/b_1,\qquad W=Y-pe_1.
\tag{B.19}
\]
It leaves the observed second component unchanged and gives
\[
 \boxed{W'=(J_4-\alpha I)W+F e_1,\qquad y=W_2,}
\tag{B.20}
\]
\[
 \boxed{
 F=\frac{9\sqrt2}{4\sqrt\lambda(1+f)}(a'-Ra),\qquad
 R=\frac{h}{\lambda}+\frac{2\omega}{\lambda^2}
   =\frac{\omega(2-f)}{\lambda^2}.}
\tag{B.21}
\]
This identity follows from \(F=S_1-p'-\alpha p\), using
the actual Jacobi equation (B.2) and the actual breathing equations
(B.1). It is not an independent source ansatz.

The sign in (B.21) is global on the inward breathing segment.
Write \(L_a=a'/a\). Then
\[
 L_a'=V_a-L_a^2,\qquad
 R'+R^2-V_a=\frac3{2\lambda}>0,\qquad
 L_a(-\infty)=\nu<2\omega=R(-\infty).
\tag{B.22}
\]
At any hypothetical first contact \(L_a=R\), the derivative of
 \(L_a-R\) would be negative. Thus \(L_a<R\) throughout
 \(0<\lambda<1\). With the ordered normalization \(a<0\),
\[
 \boxed{F>0\quad\text{on the whole inward segment}.}
\tag{B.23}
\]

The boundary remains signed. Combining (B.10) and (B.19) yields
\[
 \frac Wa\longrightarrow\frac1{1916}
 \begin{pmatrix}
 3789\sqrt2-2196\sqrt7\\
 576\sqrt{14}-1917\\
 801\sqrt3-99\sqrt{42}\\
 -135\sqrt2+324\sqrt7
 \end{pmatrix},
 \qquad\text{component signs }(-,+,+,+).
\tag{B.24}
\]
For \(a<0\), the actual signs are \((+,-,-,-)\). Therefore
the strictly positive off-diagonal coefficients of \(J_4\) and
the strictly positive source (B.23) do **not** by themselves place
the actual solution in a positive cone.

## Two spinor factors and the remaining connection

After removing the scalar shift, the homogeneous four-state chain
has an exact two-by-two form. For a vector \(v\), put
\[
 \mathsf X(v)=\begin{pmatrix}
 v_2+v_3&v_1+v_4\\v_1-v_4&v_2-v_3
 \end{pmatrix}.
\]
Then \(v'=J_4v\) is equivalent to
\[
 \mathsf X'=A\mathsf X+\mathsf X B,\qquad
 A=\frac12\begin{pmatrix}b_2&b_1-b_3\\b_1-b_3&-b_2\end{pmatrix},
 \quad B=\frac12\begin{pmatrix}b_2&b_1+b_3\\b_1+b_3&-b_2\end{pmatrix}.
\tag{B.25}
\]
The scalar source \(Fe_1\) becomes
 \(F\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}\), with
the same scalar integrating factor if the shift is removed.
The off-diagonal entry of \(B\) is positive, whereas that of
 \(A\) changes sign when \(1+2\lambda^3-3\sqrt3\lambda\)
does. Hence neither factor supplies an immediate all-positive
Wronskian representation with the actual boundary data.

The well eigenvalues of the unshifted chain are
\[
 \pm\sqrt{(33+3\sqrt{73})/8},\qquad
 \pm\sqrt{(33-3\sqrt{73})/8}.
\tag{B.26}
\]
In particular the divisor
 \(\nu-\mu-\sqrt{(33+3\sqrt{73})/8}\) is negative.
This is why a naive convergent positive Volterra integral from
 \(s=-\infty\) is not the actual analytic normalization.

At the corner, the homogeneous equation (B.20), expressed in
\(\lambda\), has the complete indicial exponents
\[
 0,\quad\tfrac12,\quad\tfrac12,\quad1.
\tag{B.27}
\]
Indeed its singular central block is
\(\frac1{2\lambda}\begin{psmallmatrix}1&-1\\-1&1\end{psmallmatrix}\),
and the first and fourth coordinates have coefficient
\(1/(2\lambda)\). The exponent-zero vector
\((0,1,1,0)^t\) is charge-free and is detected by the observation
\(y=W_2\). It has not been excluded by the well boundary
condition. In the mixed inner scaling it can supply an outer
homogeneous contribution to \(\beta\) of order \(c^2\);
the exponent-one transverse contribution can instead enter at
order \(c^3\). Neither coefficient is fixed by a local particular
solution alone.

[The corner response](corner-response.md) proves that the leading
pure-angular dual observation, the common finite-energy correction,
and the regular local shape/Yukawa particular correction all cancel.
Those local identities leave homogeneous coefficients inherited
from the outer solution, including the observed exponent-zero
mode in (B.27). Equations (B.1)--(B.27), with
the analytic well normalization and corner scale (B.4), now specify
that outer connection without any test-source choice. Determining
whether its relevant corner coefficient is nonzero remains open.
The signed source (B.23) is a usable extra constraint, not a proof
that the first-crest observation is injective or that the full
outgoing amplitude has nonzero norm.

The identities for the charge, moving frame and source are checked
by the shared exact algebra certificate
[corner_response_check.py](corner_response_check.py).
