# A first-derivative obstruction to the initial energy estimate

## Claim and scope

The curvature assumption in the first absorption of [the conditional theorem](gap.md) cannot simply be replaced by a bound on the first derivatives in that energy argument. For one fixed flat three-torus datum there are smooth positive metrics \(\omega_m\) satisfying conformal balance, \(H_0\omega_m=\omega_0\), and the HYM and determinant conditions for the flat trivial line, with
\[
 \omega_m\longrightarrow \omega_0\quad\text{in } C^{1,\gamma}\quad(0<\gamma<1),
 \qquad a_m>0,\quad a_m\longrightarrow0,
\]
that satisfy the exact integrated equality
\[
 \int_X D_c\omega_m\wedge f_m\omega_m
 =a_m\int_X\operatorname{Tr}R_{\omega_m}^2\wedge f_m\omega_m>0.
\tag{1}
\]
Here \(f_m=\|\Omega\|_{\omega_m}\) and \(D_c=i\partial\bar\partial\). They fail the anomaly equation pointwise. Consequently this example leaves open the possibility of an estimate using further components or tests of the full system. The harmonic constraint alone is imposed here, since the fixed corrected Aeppli class is interpreted on solutions.

## Construction

Take \(X=(\mathbb C/(2\pi\mathbb Z+2\pi i\mathbb Z))^3\) with \(z_j=x_j+i t_j\), \(E_j=i\,dz_j\wedge d\bar z_j\), \(\omega_0=E_1+E_2+E_3\), and choose the constant holomorphic volume form so that \(f_0=1\). Normalize integrals of six-forms by dividing by \(V_0=\int_X E_1E_2E_3\). Angle brackets denote normalized averages in the two \(2\pi\)-periodic variables \(y,z\). For \(m\) a positive integer and \(\delta>0\) set
\[
 \phi(y,z)=\cos y+\cos z+\cos(y+z),\quad
 C_\delta=\langle e^{\delta\phi}\rangle,\quad
 q=\frac{e^{\delta\phi(mx_2,mx_3)}}{C_\delta},\quad
 \omega=E_1+q(E_2+E_3).
\]
The mean of \(q\) is exactly one. Also
\[
 f=q^{-1},\qquad
 f\omega^2=2(E_1E_2+E_1E_3+q E_2E_3),
\]
which is closed. The rank-one trivial holomorphic bundle with unit determinant section and its constant unit metric has curvature zero. The tangent bundle is trivial as well, so the background topological requirements hold.

## Computation

Let \(E=V_0^{-1}\int_X D_c\omega\wedge f\omega\) and \(I=V_0^{-1}\int_X\operatorname{Tr}R_\omega^2\wedge f\omega\). Since \(\partial_j\bar\partial_k q=\frac14\partial_{x_j}\partial_{x_k}q\) in coefficient notation, \(D_c\omega\) is \(\tfrac14(\partial_{x_2}^2+\partial_{x_3}^2)q\) times \(E_2E_3\). Thus
\[
 E=\frac{m^2}{4}\langle \delta\Delta\phi+\delta^2|\nabla\phi|^2\rangle
 =\frac{\delta^2m^2}{2}.
\tag{2}
\]
The curvature matrix is diagonal with entries \(0,iD_c\log q,iD_c\log q\). The wedge square of \(D_c\log q\) has coefficient \(2\delta^2m^4\det(\nabla^2\phi)/16\) relative to \(E_2E_3\). Hence
\[
 I=-\frac{C_\delta\delta^2m^4}{4}\left\langle
 e^{-\delta\phi}\det(\nabla^2\phi)\right\rangle .
\tag{3}
\]
Writing \(c=\cos y\), \(d=\cos z\), \(e=\cos(y+z)\), the determinant is \(cd+ce+de\). Its mean vanishes. When multiplied by \(\phi\), the only nonzero averages come from the three terms \(cde\), each with average \(1/4\). Since \(C_\delta=1+O(\delta^2)\), equation (3) gives the uniform expansion
\[
 I=\bigl(3/16+O(\delta)\bigr)\delta^3m^4.
\tag{4}
\]

Use \(\delta=\delta_m=(\log m)/m^2\) for sufficiently large integers \(m\). By direct differentiation and rescaling, \(\|q-1\|_{C^{1,\gamma}}\le C_\gamma\delta_m m^{1+\gamma}\to0\) for every fixed \(0<\gamma<1\). Equations (2)–(4) give \(I>0\) and define the exact choice
\[
 a_m=\frac{E}{I}=\frac{8}{3\log m}\left(1+O(\delta_m)\right).
\]
The ratio \(I/E\) tends to infinity even with this simultaneous first-derivative convergence. On the flat datum the first absorption would require \(a_m I<E\) whenever \(E>0\), using only the stated metric and first-derivative controls. Equality (1) rules that out.

## Pointwise failure

At \(mx_2=mx_3=2\pi/3\) modulo \(2\pi\), the gradient of \(\phi\) vanishes and its Hessian has diagonal entries \(1\) and off-diagonal entries \(1/2\). The coefficient of \(D_c\omega\) relative to \(E_2E_3\) is strictly positive there, whereas that of \(\operatorname{Tr}R_\omega^2\) is strictly negative. No positive coupling solves the full anomaly equation for these metrics.
