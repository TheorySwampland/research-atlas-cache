# Actual transverse shape-transport jet

Date: 2026-11-28. A specific exact isosceles principal trajectory breaks
the four-flavor recurrence of the rigid equilateral orbit. Its transported
residual generator plane spans the entire forty-dimensional complement
of the leading supercharges. After parallelizing the residual frame, a
non-scalar fourth Gram jet also proves that this curve cannot itself be
put in a real five-flavor form.

These are exact finite Taylor statements about an actual trajectory.
They are not a generic-control argument or a numerical integration.
The [symbolic certificate](shape_transport_jet.py) verifies the finite
matrix identities below in exact arithmetic. The starting matrix and
all signs are those of
[the actual rotating-orbit transport](rotating-orbit-transport.md).
No spinor-kernel conclusion is inferred from generator-space dimension
alone.

## Actual isosceles trajectory

Keep the two angular momenta equal to a fixed \(j>0\), and write
\[
\begin{aligned}
x(t)&=u(t)(\cos\theta_1(t)e_1+\sin\theta_1(t)e_3),\\
y(t)&=v(t)(\cos\theta_2(t)e_2+\sin\theta_2(t)e_4),\\
\dot\theta_1&=j/u^2,\qquad \dot\theta_2=j/v^2.
\end{aligned}
\tag{J.1}
\]
The two planes are orthogonal. At \(x\cdot y=0\), the gradients of the
two equal long-root potentials have canceling cross components.
Thus the full triangle principal force on \(x\) is parallel to \(x\),
and the force on \(y\) is parallel to \(y\). The ansatz is an invariant
Hamiltonian family, with
\[
c=\sqrt2\,u,\qquad
a=b=\frac{\sqrt{u^2+3v^2}}{\sqrt2},\qquad
W=c+2a,
\]
\[
\boxed{
\ddot u=\frac{j^2}{u^3}-\partial_uW,\qquad
\ddot v=\frac{j^2}{v^3}-\partial_vW.
}
\tag{J.2}
\]
This is the same complete scalar principal triangle branch, with both
independent angular planes retained.

Use unit equilateral root length for the finite calculation:
\[
u(0)=v(0)=\rho=1/\sqrt2,\qquad
j=\sqrt3/2,\qquad
\dot u(0)=\delta,\quad \dot v(0)=-\delta.
\tag{J.3}
\]
The radial accelerations initially vanish. The exact energy is
\(9/2+\delta^2\), rather than the rigid orbit's \(9/2\).
Thus this is an arbitrarily small positive excitation of the well;
it is not asserted to be a nontrivial motion at the exact minimum
energy. On the original occupied-well scale, small shape excitations
can require \(\delta\) to decrease with the semiclassical parameter.

The radial Hessian of the effective potential at (J.3), with \(c=1\),
is
\[
\operatorname{Hess}
\left(W+\frac{j^2}{2u^2}+\frac{j^2}{2v^2}\right)
=\frac14\begin{pmatrix}39&-3\\-3&39\end{pmatrix}.
\]
Hence its actual anisotropic linearized motion is
\[
u(t)=\rho+\delta f(t)+O(\delta^2),\qquad
v(t)=\rho-\delta f(t)+O(\delta^2),\qquad
f(t)=\frac{\sin(\nu t)}{\nu},\quad \nu^2=\frac{21}{2}.
\tag{J.4}
\]
All statements are on a fixed sufficiently small regular time interval.

## Complete matrix along the family

Use the two angular velocities in the actual spinor generator
\[
T(t)=\frac12\left[
\frac{j}{v(t)^2}\sigma_3\otimes g_4
-\frac{j}{u(t)^2}\sigma_1\otimes g_3
\right],
\tag{J.5}
\]
with \(g_3=i\sigma_1\), \(g_4=i\sigma_3\), and
\(J_2=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\)
as in (R.10)--(R.12). Put \(d=\sqrt{u^2+3v^2}\). The positive-charge
root spinor frames in the co-moving center plane are
\[
v_1=\binom10,\qquad
v_2=\binom{\sqrt{(1-u/d)/2}}{\sqrt{(1+u/d)/2}},
\qquad
v_3=\binom{\sqrt{(1-u/d)/2}}{-\sqrt{(1+u/d)/2}},
\qquad S_r=v_r\otimes I_2.
\tag{J.6}
\]
The Cartan roots remain the fixed vectors
\(\alpha_1=\sqrt2(1,0)\),
\(\alpha_{2,3}=\sqrt2(-1/2,\pm\sqrt3/2)\).
The complete co-moving fundamental matrix is
\[
\boxed{
M(t)=
\begin{pmatrix}
-\operatorname{diag}(S_r^\dagger T(t)S_r)&\sqrt2B(t)^\dagger\\
-\sqrt2B(t)&-I_2\otimes T(t)
\end{pmatrix},
\qquad
B_r(t)=\frac{\alpha_r\otimes S_r(t)}{\sqrt{2r(t)}}.
}
\tag{J.7}
\]
The in-plane shape derivative has zero compressed root Berry
connection in these parallel one-quantum frames. Both actual angular
rotations and the complete Cartan rotation are already present in
(J.7). In particular, changing only the Yukawa matrix while keeping
the rigid angular blocks fixed would not describe (J.1).

The normalized residual flavor vector and its embedded generator
frame are
\[
h(t)=\left(
-\sqrt{\frac{2a-c}{F}},
\sqrt{\frac cF},\sqrt{\frac cF}
\right)^t,\qquad F=2a+c,
\qquad
R(t)=\binom{h(t)\otimes I_2}{0_{8\times2}}.
\tag{J.8}
\]
For the perturbation (J.3),
\[
M(t)=M_0+\delta f(t)M_1+O(\delta^2),\qquad
R(t)=R_0+\delta f(t)R_1+O(\delta^2),
\]
\[
R_0=\binom{(-1,1,1)^t/\sqrt3\otimes I_2}{0},
\qquad
R_1=\binom{(2,1,1)^t/\sqrt6\otimes I_2}{0}.
\tag{J.9}
\]
Here \(M_0\) is exactly (R.9) at unit root length. For reproducibility,
write
\[
M_1=
\begin{pmatrix}
-K^{(1)}&D^\dagger\\-D&-I_2\otimes T^{(1)}
\end{pmatrix},
\]
\[
\begin{aligned}
K^{(1)}={}&\operatorname{diag}\left(
\sqrt6g_4,\
\frac{-7\sqrt6g_4+15\sqrt2g_3}{8},\
\frac{-7\sqrt6g_4-15\sqrt2g_3}{8}\right),\\
T^{(1)}={}&\sqrt6(\sigma_3\otimes g_4+\sigma_1\otimes g_3),\\
D={}&
\begin{pmatrix}
-1&1/4&1/4\\
0&-\sqrt3/4&\sqrt3/4\\
0&-\sqrt3/4&\sqrt3/4\\
0&3/4&3/4
\end{pmatrix}\otimes I_2.
\end{aligned}
\tag{J.10}
\]
These are derivatives of (J.7) in the direction
\(\partial_u-\partial_v\), including
\((\partial_u-\partial_v)(j/u^2)=-2\sqrt6\) and
\((\partial_u-\partial_v)(j/v^2)=2\sqrt6\) at the reference point.
Equivalently, the actual initial angular accelerations are
\(\ddot\theta_1(0)=-2\sqrt6\,\delta\) and
\(\ddot\theta_2(0)=2\sqrt6\,\delta\).

## Transported plane and exact quartic defect

Let
\[
\dot O_\delta(t)=M_\delta(t)O_\delta(t),\qquad O_\delta(0)=I,
\qquad Z_\delta(t)=O_\delta(t)^{-1}R_\delta(t).
\tag{J.11}
\]
This is the actual residual generator plane transported back to the
initial fiber. At \(\delta=0\), its span is the eight-complex-dimensional
space
\[
\mathcal C_0=\operatorname{span}_{\mathbb C}
\{R_0,M_0R_0,M_0^2R_0,M_0^3R_0\}.
\]
The rigid recurrence is
\((4M_0^4+33M_0^2+27)R_0=0\).

Define the finite-jet defect
\[
\mathcal F_\delta=
4Z_\delta^{(4)}(0)+33Z_\delta^{(2)}(0)+27Z_\delta(0).
\]
Its zeroth-order value is zero. Differentiating (J.11) with the actual
linearized motion (J.4), rather than a frozen independent control,
gives
\[
\mathcal F_\delta=\delta\mathcal F_1+O(\delta^2),
\]
\[
\boxed{
\begin{aligned}
\mathcal F_1={}&
\left(9M_1-4M_1M_0^2-8M_0M_1M_0-12M_0^2M_1\right)R_0\\
&+\left(102M_0-16M_0^3\right)R_1.
\end{aligned}
}
\tag{J.12}
\]
The integers \(9\) and \(102\) use the actual frequency
\(\nu^2=21/2\). They would change if the radial acceleration were
discarded.

Let \(P_{\mathcal C_0}\) be the orthogonal projection onto the displayed
rigid span. Exact matrix multiplication gives the positive certificate
\[
\boxed{
(I-P_{\mathcal C_0})\mathcal F_1=\frac{153}{8}\mathcal W,
\qquad
\mathcal W^\dagger\mathcal W=72I_2,
\qquad
\mathcal F_1^\dagger(I-P_{\mathcal C_0})\mathcal F_1
=\frac{210681}{8}I_2,
}
\tag{J.13}
\]
where \(\mathcal W\) stacks the following seven \(2\times2\) blocks:
\[
\mathcal W=
\begin{pmatrix}
2\sqrt2g_4\\
\sqrt2g_4-\sqrt6g_3\\
\sqrt2g_4+\sqrt6g_3\\
-2\sqrt3I_2\\
2\sqrt3J_2\\
-2\sqrt3J_2\\
-2\sqrt3I_2
\end{pmatrix}.
\tag{J.14}
\]
It is the previously inactive non-charge spectator space:
\[
M_0\mathcal W=\mathcal W\,\frac{\sqrt3}{2}g_4.
\tag{J.15}
\]

The first four transported jets have rank eight for small \(\delta\).
Projecting \(\mathcal F_\delta\) off their actual span gives
\(\delta(153/8)\mathcal W+O(\delta^2)\). Equation (J.13) therefore
proves, for every sufficiently small nonzero real \(\delta\),
\[
\boxed{
\operatorname{rank}_{\mathbb C}
[Z_\delta(0),Z_\delta'(0),Z_\delta''(0),
Z_\delta'''(0),Z_\delta^{(4)}(0)]\ge10.
}
\tag{J.16}
\]
This is an analytic small-parameter statement, not a rank observed at
a sampled parameter.

## Why ten is the exact maximum

Keep all leading supercharges, including the free Cartan part.
In the co-moving frame write \(Q_0=L(t)\gamma\), with
\[
L=(A,C),\qquad
A_r=\sqrt{2r}\,S_r,\qquad
C_a=\Gamma(\xi_a)/\sqrt2.
\]
The actual body momenta are
\(\xi_1=\dot u\,e_1+(j/u)e_3\) and
\(\xi_2=\dot v\,e_2+(j/v)e_4\).
The exact first-transport identity is
\[
\boxed{
M L^\dagger=\dot L^\dagger-L^\dagger T(t).
}
\tag{J.17}
\]
Its fast block uses the Kato derivative
\(\dot S_r=\frac12\Gamma(\dot n_r)S_r\) for the in-plane shape
change; its Cartan block is the actual Hamilton equation
\(\dot\xi+\Omega(t)\xi=-\nabla F\).

For clarity, this identity holds for the full small-\(\delta\) solution,
not only its first variation. In the co-moving frame put
\(b_r=\sum_a\alpha_{ra}x_a=r n_r\),
\(P_r=S_rS_r^\dagger=(I+\Gamma(n_r))/2\), and use
\([T,\Gamma(w)]=\Gamma(\Omega w)\). The actual body velocity is
\(\dot b_r=\sum_a\alpha_{ra}\xi_a-\Omega b_r\). Kato
differentiation therefore gives
\[
\dot A_r^\dagger
=\frac{1}{\sqrt{2r}}S_r^\dagger\Gamma(\dot b_r),
\qquad
S_r^\dagger\Gamma(\Omega n_r)
=-2S_r^\dagger T(I-P_r).
\]
Substituting the body velocity yields
\[
\dot A_r^\dagger
=A_r^\dagger T-(S_r^\dagger T S_r)A_r^\dagger
  +\sqrt2 B_r^\dagger C^\dagger,
\]
which is exactly the fast block of (J.17). For the Cartan block,
\(\sum_r\alpha_r=0\) and
\(\partial_{x_a}F=\sum_r\alpha_{ra}n_r\) give
\[
-\sqrt2\sum_r\alpha_{ra}P_r
-[T,\Gamma(\xi_a)]/\sqrt2
=-\Gamma(\partial_{x_a}F+\Omega\xi_a)/\sqrt2
=\dot C_a^\dagger.
\]
The final equality is the exact Hamilton equation on (J.1), with both
radial momenta retained. Thus no finite-order expansion is needed to
deduce the conserved charge space. Also
\(AA^\dagger=F I\), because \(\sum_r r n_r=0\), and
\(CC^\dagger=\frac12\sum_a|\xi_a|^2I\); hence
\(LL^\dagger=E_\delta I\) exactly.

Thus the column span of \(O^{-1}L^\dagger\) is constant.
Since \(L(t)R(t)=0\) and
\(LL^\dagger=E_\delta I\) with \(E_\delta>0\), all
\(Z_\delta(t)\) lie in its ten-complex-dimensional orthogonal
complement. Combining this with (J.16) gives equality. In the original
real generator space, the transported residual plane spans all forty
directions allowed by the sixteen conserved leading charges.
The constant-charge bound is essential: adding \(\dot h\) to the old
frozen Krylov space without the actual \(M_1\) terms can incorrectly
produce a larger span.

## A non-real horizontal Gram jet

The increase of span does not prove a real five-flavor description.
In fact that description fails for this actual perturbation.
The connection of the residual frame in (J.11) is
\[
a_\delta(t)=Z_\delta^\dagger\dot Z_\delta
=\delta f(t)a_1+O(\delta^2),
\qquad a_1=-\frac{3\sqrt6}{4}g_4.
\]
Parallelize it by \(U_\delta'=-a_\delta U_\delta\),
\(U_\delta(0)=I\), and set
\(\widehat Z_\delta=Z_\delta U_\delta\).
Then \(\widehat Z_\delta^\dagger\dot{\widehat Z}_\delta=0\)
exactly. The first-order correction is
\[
U_\delta(t)=
I-\delta\frac{1-\cos(\nu t)}{\nu^2}a_1+O(\delta^2).
\]
Even after this required parallelization, exact finite differentiation
gives
\[
\boxed{
\left.\partial_\delta
\bigl(\widehat Z_\delta(0)^\dagger
\widehat Z_\delta^{(4)}(0)\bigr)\right|_{\delta=0}
=\frac{9\sqrt6}{2}g_4,
}
\tag{J.18}
\]
\[
\left.\partial_\delta
\bigl(\widehat Z_\delta'(0)^\dagger
\widehat Z_\delta'''(0)\bigr)\right|_{\delta=0}
=-\frac{9\sqrt6}{4}g_4.
\tag{J.19}
\]
These nonzero traceless anti-Hermitian matrices cannot become scalar
by the remaining constant residual-frame conjugation. A real flavor
curve tensored with the identity would have scalar real Gram matrices
in its parallel frame. Consequently the actual curve is not locally
of that form for sufficiently small nonzero \(\delta\).

This excludes a direct real-flavor identification of the curve itself.
It does not determine its full reflection or transvection closure:
a larger complex or quaternionic closure can contain a real subgroup.
Nor does it, by itself, determine the common spinor kernel or prove that
the same global well field has a nonzero outgoing amplitude. Those
representation and matching questions remain separate from the exact
trajectory and finite-jet statements established here.
