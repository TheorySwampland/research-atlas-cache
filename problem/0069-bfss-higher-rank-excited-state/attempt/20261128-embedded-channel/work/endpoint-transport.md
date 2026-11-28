# Endpoint transport

Date: 2026-11-28. This note continues the actual isosceles forbidden
transport from [the analytic construction](forbidden-transport.md).
It retains its well normalization, full charge module and actual
mixed Agmon characteristic. The new result is an exact breathing
invariant and its consequence for the paired endpoint invariants.
No sign at the first crest is inferred from a near-well expansion.

## Actual coefficient convention

Use the real seven-dimensional coefficient basis of (G.5)--(G.10)
in the cited note. Write its complete symmetric matrix as
\(H(u,v)\), its well value as \(H_0\), and
\(\omega=\sqrt3\). Along the actual triangle characteristic,
\[
 O'=H(u(s),v(s))O-OH_0,\qquad O\longrightarrow I
 \quad(s\longrightarrow-\infty),
\tag{E.1}
\]
where the analytic germ, rather than the limit alone, specifies the
solution. Let
\[
 r=\begin{pmatrix}
 \sqrt{(2a-c)/(2a+c)}\\
 \sqrt{2c/(2a+c)}\\0\\0\\0\\0\\0
 \end{pmatrix},\qquad
 r_0=\begin{pmatrix}1/\sqrt3\\\sqrt{2/3}\\0\\0\\0\\0\\0\end{pmatrix}.
\tag{E.2}
\]
The two real, paired residual vectors in this basis are
\[
 v_+=O^{-1}r,\qquad v_-=O^tr,\qquad v_+^tv_-=1.
\tag{E.3}
\]
The exact Ward identity places both in the fixed five-dimensional
complement of the two well charge directions.

The original flavor frame is still the one used in
[the finite Fock observation](crest-observation-kernel.md),
\((F_0,F_1,F_2,F_3,W_0)\). Define real orthonormal vectors
\(\ell_0,\ldots,\ell_3,w\) by its restriction to the
\(\mathcal J=+i\) coefficient sector:
\[
 F_0=\ell_0,\quad F_1=i\ell_1,\quad F_2=\ell_2,
 \quad F_3=i\ell_3,\quad W_0=iw,
\tag{E.4}
\]
where the equalities mean coefficient columns in the real basis.
In particular \(\ell_0=r_0\), and
\[
 w=\frac1{\sqrt{18}}
 (-\sqrt2,1,-\sqrt3,-\sqrt3,-\sqrt3,-\sqrt3,\sqrt3)^t,
 \qquad H_0w=\frac\omega2w.
\tag{E.5}
\]
The phases in (E.4) follow directly from the actual Lanczos
recurrence \(F_{j+1}\propto M_0F_j+\cdots\), since
\(M_0=iH_0\) in this sector. The certificate also checks the
old spectator phase in (E.5).

Put \(L=(\ell_0,\ell_1,\ell_2,\ell_3,w)\) and
\(D=\operatorname{diag}(1,i,1,i,i)\). The original paired
five-vectors are exactly
\[
 z^+=D^{-1}L^tv_+,\qquad z^-=DL^tv_-.
\tag{E.6}
\]
Thus their components on \(F_0,F_2\) are real and those on
\(F_1,F_3,W_0\) are purely imaginary along the real isosceles
Agmon graph. This is a fixed real-form constraint. It is not a
Hermitian-adjoint or proportionality relation between the two
vectors.

Write \(z^+=(x,a_*)\), \(z^-=(y,b_*)\), reserving \(a\)
without a subscript for the long root length. The invariant quantities
relevant to the endpoint theorem are
\[
 \beta=a_*b_*,\qquad A=x^tx,\qquad B=y^ty,
 \qquad \Delta=AB-(x^ty)^2=AB-(1-\beta)^2.
\tag{E.7}
\]
All four are real on this actual isosceles graph. No positivity of
these bilinear quantities is assumed.

## Three exact tensor equations

The external coordinate requires only two actual adjoint vector
solutions, rather than the whole inverse matrix. Set
\[
 V=Ow,\qquad U=O^{-t}w.
\]
They obey
\[
 V'=(H-\omega/2)V,\qquad
 U'=(\omega/2-H)U,\qquad
 U^tV=1,
\tag{E.8}
\]
with the same analytically normalized well germs. In the original
flavor convention,
\[
 a_*=-iU^tr,\qquad b_*=iV^tr,
 \qquad\beta=(U^tr)(V^tr).
\tag{E.9}
\]
In particular the rank-one real projector
\[
 Q=VU^t=Oww^tO^{-1}
\]
satisfies the exact Lax equation
\[
 Q'=[H,Q],\qquad Q^2=Q,\quad\operatorname{tr}Q=1,
 \qquad\beta=r^tQr.
\tag{E.10}
\]
This projector need not be symmetric. Its scalar observation is
therefore not a positive quadratic form.

Define the fixed rank-four form
\[
 S_4=\ell_0\ell_0^t-\ell_1\ell_1^t
       +\ell_2\ell_2^t-\ell_3\ell_3^t,
 \qquad P_A=S_4^2.
\tag{E.11}
\]
The actual Lanczos matrix gives
\(H_0S_4+S_4H_0=0\). Consequently
\[
 K_+=OS_4O^t,\qquad K_-=O^{-t}S_4O^{-1}
\]
obey the two homogeneous, symmetric equations
\[
 K_+'=HK_++K_+H,\qquad
 K_-'=-HK_--K_-H,
 \qquad K_\pm\longrightarrow S_4.
\tag{E.12}
\]
Their analytic well normalization is inherited from (E.1). The
required active invariants are
\[
 A=r^tK_-r,\qquad B=r^tK_+r.
\tag{E.13}
\]
The complete charge identity also gives the useful algebraic check
\[
 (K_+K_-+Q)r=r,
 \qquad r^t(K_+K_-+Q)=r^t.
\tag{E.14}
\]
Indeed \(K_+K_-=OP_AO^{-1}\), and \(P_A+ww^t\)
is exactly the original non-charge projector. Equations (E.8)--(E.14)
retain the actual slow-momentum dependence through the trajectory
and its already paid Ward relation. They do not replace that
trajectory by a freely chosen path.

## An exact breathing invariant

On the entire breathing line put
\(u=v=\lambda/\sqrt2\), \(\lambda>0\). The actual residual
vector is then \(r=r_0\). The matrix has the exact form
\[
 H(\lambda/\sqrt2,\lambda/\sqrt2)
 =\lambda^{-2}H_{\rm ang}+\lambda^{-1/2}H_Y.
\tag{E.15}
\]
Here \(H_{\rm ang}\) consists of the diagonal fast and Cartan
blocks of \(H_0\); \(H_Y\) consists of its two Yukawa blocks.
There is a constant two-dimensional reducing subspace with
orthonormal basis
\[
 e_f=(1/\sqrt3,-1/\sqrt6,1/\sqrt2,0,0,0,0)^t,
 \quad
 e_C=(0,0,0,-1/2,-1/2,-1/2,1/2)^t.
\tag{E.16}
\]
Let \(P_2=e_fe_f^t+e_Ce_C^t\), \(P_5=I-P_2\).
Direct substitution proves
\[
 [P_2,H_{\rm ang}]=[P_2,H_Y]=0,
 \qquad P_2r_0=0.
\tag{E.17}
\]
At the well, the two-dimensional block is
\[
 \begin{pmatrix}-\omega/2&-\sqrt{3/2}\\
                 -\sqrt{3/2}&0\end{pmatrix}.
\tag{E.18}
\]
Its eigenvectors are the old external mode
\(w=-e_f/\sqrt3+\sqrt{2/3}e_C\), of eigenvalue
\(\omega/2\), and the charge mode of eigenvalue \(-\omega\).
The complementary five-dimensional block contains all four
old active modes and the zero-frequency charge mode.

The latter has normalized vector
\[
 q_0=\frac1{\sqrt{12}}
 (2\sqrt6/3,-2\sqrt3/3,-2,1,-1,1,1)^t.
\tag{E.19}
\]
There is also a constant indefinite form
\[
 S_5=S_4-q_0q_0^t,
 \qquad S_5^2=P_5,
 \qquad S_5r_0=r_0,
\tag{E.20}
\]
of signature \((2,3)\) on \(P_5\). Both actual components
anticommute with it:
\[
 S_5H_{\rm ang}+H_{\rm ang}S_5=0,
 \qquad S_5H_Y+H_YS_5=0.
\tag{E.21}
\]
These are parameter-independent matrix identities, verified in the
exact certificate. They prove that the actual normalized breathing
gauge preserves this form:
\[
 O_5^tS_5O_5=S_5.
\tag{E.22}
\]
The well normalization is essential: the constant solution for
the induced equation is fixed by the analytic uniqueness already
proved for (E.1).

The reducing split first gives \(v_\pm\in P_5\), so their
external components vanish. Ward then removes the remaining
\(q_0\) charge direction. Equation (E.22), together with
\(S_5r_0=r_0\), yields \(v_+=S_5v_-\). Returning by the
fixed phases (E.6) therefore gives the exact identity
\[
 \boxed{
 a_*=b_*=0,\qquad x=y,\qquad A=B=1
 \quad\hbox{on the whole actual breathing line.}
 }
\tag{E.23}
\]
Thus this line supplies no new external flavor through first
transport at any amplitude. This is an actual dynamical invariant,
not a selection rule inferred solely from a representation label.

## Factorization on the actual graph

Use the convergent unstable coordinates \((z_b,z_a)\) of
[the actual Agmon germ](forbidden-transport.md), with linear part
\(q_b=(u+v)/\sqrt2-1\), \(q_a=(u-v)/\sqrt2\).
The invariant breathing line is exactly \(z_a=0\).
There is also a useful global continuation. The unique triangle
action has an analytic gradient graph throughout the positive
isosceles quadrant. Choose a small regular level \(S_T=\sigma\)
inside the local chart. Every backward gradient trajectory from a
more distant point reaches this level, and the hitting time is
locally analytic because \(dS_T/ds=|\nabla S_T|^2>0\).
Finite-time analytic continuation of (E.1) from the level therefore
defines an analytic \(O(u,v)\). Uniqueness of the actual flow makes
these definitions agree on overlaps. This extends the coefficient
functions to the first crest without a caustic or a choice of a
different path. It does not replace a crossing reduction of the full
wave field beyond that crest.

The breathing identity (E.23) holds for every \(\lambda>0\).
Using the physical coordinate \(q_a=(u-v)/\sqrt2\), analytic
division and the fact that a pair Gram determinant vanishes to
second order where its vectors coincide now give the exact factors
\[
 \begin{split}
 a_*&=q_a\,a_1(q_b,q_a),\qquad
 b_*=q_a\,b_1(q_b,q_a),\\
 \beta&=q_a^2\,\gamma(q_b,q_a),\qquad
 \Delta=q_a^2\,\delta(q_b,q_a),\\
 A&=1+q_a A_1(q_b,q_a),\qquad
 B=1+q_a B_1(q_b,q_a).
 \end{split}
\tag{E.24}
\]
All functions here are actual analytic functions of the same global
isosceles unstable graph, with the real-form constraint of (E.6).
The same divisibilities hold in the local linearizing coordinates,
since \(q_a/z_a\) is an analytic unit there. Their derivatives at
the well agree because the two coordinate systems have the same
linear part.

The complete quantum/Agmon corrected first jet already paid in
[the forbidden transport](forbidden-transport.md), (F.34)--(F.35),
determines the leading factors exactly. In the original four active
flavors, the differences of the two derivatives orthogonal to
\(F_0\) are
\[
 2i\left(-\frac{193\sqrt5}{2470}\right),\qquad
 2\frac{87\sqrt7}{3458},\qquad
 2i\frac{81\sqrt{30}}{2470}.
\tag{E.25}
\]
The external derivatives are
\[
 \partial_{z_a}a_*(0)
 =i\left(\frac{48\sqrt{42}}{479}
             -\frac{639\sqrt3}{1916}\right),\qquad
 \partial_{z_a}b_*(0)
 =i\left(\frac{48\sqrt{42}}{479}
             +\frac{639\sqrt3}{1916}\right).
\tag{E.26}
\]
Consequently
\[
 \boxed{
 \gamma(0)=-\frac{675}{7664},\qquad
 \delta(0)=
 4\left[-\left(\frac{193\sqrt5}{2470}\right)^2
       +\left(\frac{87\sqrt7}{3458}\right)^2
       -\left(\frac{81\sqrt{30}}{2470}\right)^2\right]
 =-\frac{99692}{427063}.
 }
\tag{E.27}
\]
These are bilinear Gram values, not continued Hermitian positivity.
The explicit nonzero values and convergence imply an actual
neighborhood in which, whenever \(q_a\ne0\),
\[
 a_*b_*<0,\qquad A>0,\quad B>0,\qquad\Delta<0.
\tag{E.28}
\]
The slowly decaying breathing component cannot invalidate this
statement: its entire contribution at \(z_a=0\) has been removed
by the exact invariant, not by neglecting higher Taylor terms.
The unique nonisotropic mixed characteristic has \(z_a\ne0\)
at every finite time in this local chart.

Thus the finite paired-flavor endpoint condition has a genuine
punctured neighborhood on the actual mixed Agmon graph where its
scalar hypotheses all hold. This does not yet place the first crest
inside that neighborhood. The global factorization alone does not
extend the local signs of its analytic factors.

## Actual anisotropic coupling between the two fixed blocks

For a direct analysis beyond the breathing line, the complementary
five-dimensional basis can be taken to be
\[
\begin{split}
 k_0&=r_0,\quad
 k_1=(-1/\sqrt3,1/\sqrt6,1/\sqrt2,0,0,0,0)^t,\\
 k_2&=(0,0,0,1,-1,0,0)^t/\sqrt2,\\
 k_3&=(0,0,0,0,0,1,1)^t/\sqrt2,\\
 k_4&=(0,0,0,1,1,-1,1)^t/2.
\end{split}
\tag{E.29}
\]
Write \(K=(k_0,\ldots,k_4)\), \(N=(e_f,e_C)\), and
put \(p=\sqrt{(1-k)/2}\), \(q=\sqrt{(1+k)/2}\),
\(k=c/(2a)\). Here \(q\) without a subscript is only this
root-spinor coefficient. The complete actual off-block matrix is
\[
 \boxed{
 N^tHK=
 \begin{pmatrix}
  A_0&B_0&V_0&W_0'&U_0\\
  Z_0&U_0&0&0&C_0
 \end{pmatrix},
 }
\tag{E.30}
\]
where the following are ordinary scalar coefficients, not omitted
polarization blocks:
\[
\begin{aligned}
 A_0&=\frac{\sqrt3\,\omega_1pq}{3}
             -\frac{\omega_2(k+1)}6,
 &B_0&=\frac{\omega_2(1-2k)}6,\\
 V_0&=\frac{\sqrt3}{3\sqrt c}
        -\frac{\sqrt3p}{6\sqrt a}-\frac q{2\sqrt a},
 &W_0'&=\frac{\sqrt3p-q}{2\sqrt a},\\
 U_0&=\frac{\sqrt6}{6\sqrt c}
             -\frac{\sqrt6p}{3\sqrt a},
 &Z_0&=\frac{\sqrt6}{6\sqrt a}
          \left(-\frac1{\sqrt{2k}}-p+\sqrt3q\right),\\
 C_0&=\frac{\omega_2-\omega_1}{2}.&&
\end{aligned}
\]
For every actual ordered anisotropic configuration \(u<v\),
not only near the well, the signs are
\[
 A_0,B_0,V_0,W_0',U_0>0,
 \qquad Z_0,C_0<0.
\tag{E.31}
\]
Here \(0<k<1/2\) and
\(\omega_1/\omega_2=(1-k^2)/(3k^2)\).
For example \(6A_0/\omega_2>0\) is equivalent, after
squaring positive sides, to
\((1-k)^3(1+k)>3k^4\); its left side decreases and its
right side increases to equality at \(k=1/2\).
For \(V_0\), use \(p+\sqrt3q\le2<\sqrt{2/k}\).
For \(U_0\), the difference of the relevant squared positive
terms is \((1-2k)^2/(2k)>0\). The remaining signs follow
immediately from \(3p^2-q^2=1-2k\) and
\(\sqrt3q-p<1<1/\sqrt{2k}\).
In particular (E.30) has rank two everywhere on the ordered
anisotropic part: its columns \(k_0,k_2\) have determinant
\(-V_0Z_0>0\).

This is the complete mixing of the two fixed breathing blocks in
the actual seven-dimensional matrix. It is useful input for a
comparison argument, but its mixed second-row signs and the signed
well normalization must be retained. Its instantaneous rank does
not prove a nonzero transported endpoint coefficient.

## The remaining terminal question

The synchronized first crest has
\[
 q_a=c_*\left(\frac12-\sqrt{\frac23}\right),\qquad
 q_b=c_*\left(\frac12+\sqrt{\frac23}\right)-1,
\tag{E.32}
\]
with \(c_*\) in the strict analytic interval established in
[the forbidden path](forbidden-path.md), (P.27)--(P.29).
No quantitative convergence radius or sign-preserving inequality
has been proved that carries (E.28) to this point. In particular
the small first coefficient in (E.26) cannot be extrapolated there.

Equations (E.8)--(E.14) give exact smaller equations for the actual
terminal quantities. They retain the signed well normalization
whose negative Frobenius divisor rules out the earlier cooperative
positivity shortcut. The new breathing invariant and exact factors
do not establish that \(a_*\), \(b_*\), \(A\), \(B\), or
\(\Delta\) cannot acquire an additional zero before the crest.
That finite-distance exclusion remains the specific transport gate.

The exact same-candidate injection into an exponentially accurate
full BFSS solution, complete crossing and binary propagation, and
the full outgoing amplitude kernel retain the scope stated in the
parent attempt. No positive-point-spectrum conclusion is claimed
here.

The independent exact algebra is recorded in
[endpoint_transport_check.py](endpoint_transport_check.py).
