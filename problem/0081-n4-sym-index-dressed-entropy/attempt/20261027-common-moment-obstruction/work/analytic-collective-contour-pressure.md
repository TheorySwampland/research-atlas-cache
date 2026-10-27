# Exact collective-contour pressure without a Taylor majorant

Date: 2026-10-28. Eighth continuation. This note changes the analytic object being studied: it keeps the **exact finite-displacement pair energy**, rather than optimizing a numerical bound on its Taylor remainder. It proves a full-phase variational statement and an exact pressure limit for the total variation on the deformed cycle. It does not identify that pressure with the signed index.

## Setting

Let \(\mathcal K\) be a compact subset of the original strict logarithmic-radius chamber
\[
 K=\{\beta:\beta_i>0,\ \beta_4>0,\
                  \beta_1+\beta_2+\beta_3-\beta_4>0\}.
\]
For every \(\beta\in\mathcal K\) retain **all** four physical angles \(\omega\in\mathbb T^4\), with
\[
 (x_1,x_2,x_3,p)=e^{-\beta+i\omega},\qquad q=x_1x_2x_3/p,
 \qquad
 f_m=1-\frac{\prod_{j=1}^3(1-x_j^m)}{(1-p^m)(1-q^m)}.
\]
There is a number \(0<R<1\) bounding the moduli of all five physical fugacities. Expansion of the balanced numerator gives the uniform estimate
\[
 |f_m|\le C_f R^m,\qquad C_f=\frac{10}{(1-R)^2}.
 \tag{1}
\]
This is a symbolic summability bound, not a numerical pressure estimate. Fix an arbitrary closed step interval
\[
 0\le\eta\le\eta_0,\qquad 2\eta_0< -\log R.
 \tag{2}
\]
Write \(\xi=(\beta,\omega,\eta)\). All uniformity assertions below refer to this compact parameter set. Neither a phase grid nor a mode truncation is used.

For a circle probability measure \(\rho\), let
\[
 z_m=\int e^{im\theta}\,d\rho(\theta),\qquad
 \mathscr H(\rho)=\sum_{m\ge1}|z_m|^2/m,
 \qquad h_a(\theta)=\operatorname{Im}(e^{i\theta}\overline a),\quad |a|\le1.
\]
The value \(\mathscr H=+\infty\) is allowed. Define
\(d_a=h_a(\theta)-h_a(\phi)\), \(\Delta=\theta-\phi\), and the real symmetric kernel
\[
\begin{split}
 B_{\xi,a}(\theta,\phi)={}&
 \frac12\log\left(1+
  \frac{\sinh^2(\eta d_a/2)}{\sin^2(\Delta/2)}\right)\\
 &+\operatorname{Re}\sum_{m\ge1}\frac{f_m}{m}
          \cos\bigl(m(\Delta+i\eta d_a)\bigr).
\end{split}
\tag{3}
\]
The apparent collision singularity in the first line is removable. Its value there is
\(\tfrac12\log(1+\eta^2 h_a'(\theta)^2)\). In particular, if
\(c_0=\operatorname{Re}\sum_m f_m/m\),
\[
 B_{\xi,a}(\theta,\theta)
 =c_0+\tfrac12\log(1+\eta^2 h_a'(\theta)^2).
 \tag{4}
\]
For the physical collective graph the external parameter is set to \(a=z_1(\rho)\). Its exact energy is
\[
 \mathscr E_\xi(\rho)
 =-\mathscr H(\rho)+
       \iint B_{\xi,z_1(\rho)}\,d\rho\,d\rho,
 \qquad V_\xi=\sup_\rho\mathscr E_\xi(\rho).
 \tag{5}
\]
An infinite Haar energy gives \(\mathscr E_\xi=-\infty\). Normalized Haar measure has \(z_1=0\) and energy zero, so \(V_\xi\ge0\).

## Analyticity after removal of the collision

The divided difference in (3) has an explicit holomorphic extension. Put
\[
 S=\sin\frac{\theta-\phi}{2},\qquad
 A_a=\frac{\overline a e^{i(\theta+\phi)/2}
                  +a e^{-i(\theta+\phi)/2}}2.
\]
Then \(d_a=2S A_a\), and
\[
 \frac{\sinh(\eta d_a/2)}{\sin(\Delta/2)}
 =\eta A_a\,\operatorname{sinhc}(\eta S A_a),
 \qquad \operatorname{sinhc}(u)=\sinh(u)/u,
 \tag{6}
\]
with its entire value at zero. Squaring makes this expression periodic in each angle. The argument of the logarithm is at least one on the real torus. Compactness of the real parameter set consequently supplies a common complex neighborhood where it stays in the right half-plane; its logarithm has a single holomorphic branch there.

For the source part, choose a sufficiently small collar width \(\sigma>0\) such that
\[
 2\sigma+2\eta_0\cosh\sigma< -\log R.
\]
The holomorphic extension of the real part in (3) is
\[
 \frac12\sum_{m\ge1}\frac{
 f_m\cos(m(\Delta+i\eta d_a))+\
 \overline{f_m}\cos(m(\Delta-i\eta d_a))}{m}.
\]
Equation (1) makes the series normally convergent in that collar. Here \(a\) and \(\overline a\) are fixed real-parameter data; no holomorphy in \(a\) is being asserted. Taking a narrower common collar if necessary, the entire kernel in (3) is holomorphic and uniformly bounded there. Thus there are constants \(M_B<\infty\), \(\sigma>0\), independent of the physical angles and of \(|a|\le1\), such that
\[
 B_{\xi,a}(\theta,\phi)
 =\sum_{k,l\in\mathbb Z}\widehat B_{kl}(\xi,a)e^{ik\theta+il\phi},
 \qquad
 |\widehat B_{kl}(\xi,a)|\le M_Be^{-\sigma(|k|+|l|)}.
 \tag{7}
\]
The kernel is also continuously differentiable in the two real components of \(a\), uniformly on the closed unit disk. These assertions include the diagonal, and do not assume separated eigenvalues.

## Exact cycle identity

For \(N\ge2\), set
\[
 \rho_N=N^{-1}\sum_j\delta_{\theta_j},\quad
 h_j=h_{z_1(\rho_N)}(\theta_j)
       =N^{-1}\sum_k\sin(\theta_j-\theta_k),\quad
 \zeta_j=\theta_j+i\eta h_j.
 \tag{8}
\]
The graph is smooth and permutation equivariant, is equivariant under common rotation, and obeys \(\sum_jh_j=0\). It preserves the determinant and the center exactly. Its homotopy to the real cycle remains in the analytic tube because every imaginary pair displacement is at most \(2\eta_0\). The exponential source and finite Vandermonde are holomorphic there; Vandermonde zeros are not poles. Holomorphic contour deformation therefore preserves the **original signed** integral.

The Jacobian matrix \(Dh\) is real symmetric, has zero row sums, and has operator norm at most two. Consequently
\[
 1\le |\det(I+i\eta Dh)|\le e^{2\eta^2N}.
 \tag{9}
\]
The center eigenvalue of the Jacobian is one, so no extra U(1) determinant is introduced. On the graph the negative Laurent traces remain holomorphic Laurent traces, not complex conjugates of the positive ones.

Let
\[
 \mathcal C=\exp\sum_{m\ge1}f_m/m,
\]
and let \(\mathcal T_N^\xi\) denote the integral of the absolute value of the full pullback, including its Jacobian, Weyl normalization and original SU scalar. Then
\[
 |\mathcal I_N(\beta,\omega)|\le\mathcal T_N^\xi.
\]
The complete pair factor is
\[
 W(e^{i\Delta})=(1-e^{i\Delta})(1-e^{-i\Delta})
       \exp\left(2\sum_{m\ge1}\frac{f_m}{m}\cos(m\Delta)\right).
 \tag{10}
\]
It is used only in the normally convergent tube. Equations (3) and (10) give
\[
 \tfrac12\log|W(e^{i(\Delta+i\eta d_a)})|
 =\log|e^{i\theta}-e^{i\phi}|+B_{\xi,a}(\theta,\phi).
 \tag{11}
\]
The diagonal subtraction in the empirical pair sum must be kept. Using (4), the scalar and diagonal source terms cancel exactly:
\[
 (N-1)c_0-\sum_j B_{\xi,a}(\theta_j,\theta_j)
 =-c_0-\frac12\sum_j\log(1+\eta^2 h_a'(\theta_j)^2).
 \tag{12}
\]
The last sum is nonpositive with the displayed minus sign. It may be dropped in an upper bound, but is never confused with the collective Jacobian in (9).

## Finite-rank upper transfer with no Taylor remainder

Define two finite uniform constants
\[
 L_F=\sup_{\xi,|a|\le1}\sum_{k,l}(|k|+|l|)|\widehat B_{kl}(\xi,a)|,
 \quad
 L_a=\sup_{\xi,|a|\le1,\theta,\phi}
                   \|\nabla_{(\Re a,\Im a)}B_{\xi,a}(\theta,\phi)\|_2.
 \tag{13}
\]
Put \(s_N=1-1/N\) and let \(\nu_N\) be the Poisson-smoothed measure with moments
\((\nu_N)_m=s_N^{|m|/2}(\rho_N)_m\). The exact Haar comparison is
\[
 \log\left[\frac1{N!}\prod_{j<k}|e^{i\theta_j}-e^{i\theta_k}|^2\right]
 \le-N^2\mathscr H(\nu_N)+\tfrac32N.
 \tag{14}
\]
Indeed \(|1-se^{ix}|^2\ge s|1-e^{ix}|^2\), followed by the diagonal term \(-N\log(1-s)\), \(\log N!\ge N\log N-N+1\), and \(-\log(1-1/N)\le1/(N-1)\), gives (14).

For every integer \(m\), the moment change has modulus at most \(|m|/N\). Equation (7) therefore gives
\[
 |B_{\xi,a}(\rho_N,\rho_N)-B_{\xi,a}(\nu_N,\nu_N)|\le L_F/N,
\]
where the notation denotes the double integral. Also
\(|z_1(\rho_N)-z_1(\nu_N)|\le1/N\), so changing the external parameter from the former to the latter costs at most \(L_a/N\). This second change is essential: leaving \(a\) frozen at the empirical value would not produce (5).

Combining (9), (12)--(14) proves the actual finite-rank inequality
\[
 \boxed{
 |\mathcal I_N(\beta,\omega)|\le\mathcal T_N^\xi
 \le |\mathcal C|^{-1}
 \exp\left\{N^2 V_\xi+
       N\left(\tfrac32+2\eta_0^2+L_F+L_a\right)\right\}.
 }
 \tag{15}
\]
All source modes, the original SU factor, collisions and the collective Jacobian are present. No expansion in \(\eta\) and no pressure-valued remainder are used. The constants are not optimized or evaluated numerically.

## Exact total-variation pressure

The upper estimate has a matching lower rate for **total variation**:
\[
 \boxed{\displaystyle
 \lim_{N\to\infty}N^{-2}\log\mathcal T_N^\xi=V_\xi.}
 \tag{16}
\]
The convergence is uniform on the compact parameter set specified above.

For the lower direction fix a smooth, strictly positive probability density \(w\) and use the product measure \((w\,d\theta/(2\pi))^{\otimes N}\) in Jensen's inequality. Its relative-entropy cost is \(N\int w\log w\), and the Weyl factor costs \(\log N!\), both subquadratic. The expected off-diagonal Haar logarithm is exactly \(-N(N-1)\mathscr H(w)\). The empirical measure converges weakly to \(w\,d\theta/(2\pi)\); continuity and boundedness of the kernel, including its dependence on \(z_1\), give
\[
 \mathbb E\,B_{\xi,z_1(\rho_N)}(\rho_N,\rho_N)
 \longrightarrow B_{\xi,z_1(w)}(w,w).
\]
The diagonal distortion in (12) is bounded by a constant times \(N\), and the Jacobian in (9) is at least one. Division by \(N^2\) consequently yields
\(\liminf N^{-2}\log\mathcal T_N^\xi\ge\mathscr E_\xi(w)\).

Every finite-Haar-energy measure can be approximated by its Poisson convolutions. They have smooth positive densities; their Haar energies increase to the original Haar energy, while their kernel energies converge by weak continuity. Hence their exact energies converge to (5), proving the lower bound for the supremum over all measures.

For uniformity, \(V_\xi\) is continuous: the Haar term is independent of \(\xi\), and the difference of the kernel terms is bounded uniformly over all probability measures by the uniform difference of the kernels. For any fixed accuracy, choose a smooth positive trial within that accuracy at each parameter point and take a finite parameter cover. For each of the finitely many trials, the preceding convergence of the bounded empirical kernel expectation is uniform in \(\xi\), by compactness and equicontinuity. The entropy and diagonal costs are then uniform over this finite set. This gives the uniform lower bound; (15) gives the uniform upper bound.

Equation (16) does **not** give a lower bound on the signed index. It specifies exactly the pressure that must be controlled if this particular collective graph is used before taking an absolute value.

## Original coefficient consequence

For a fixed strict radius \(\beta\), the constants in (15) are uniform over all physical phases and over \(0\le\eta\le\eta_0\). Thus the original upper local coefficient rate obeys
\[
 \boxed{
 s_+(\alpha)\le
 \beta\cdot\alpha+
 \sup_{\omega\in\mathbb T^4}\inf_{0\le\eta\le\eta_0}V_{\beta,\omega,\eta},
 \qquad \alpha\in\mathscr D.
 }
 \tag{17}
\]
To see this, use Cauchy extraction on the original four-variable torus, (15) with the best allowed step at each phase, and the polynomial number of lattice points in each fixed intensive-charge window. The extra one in the window definition is harmless because \(V\ge0\) and \(\beta\cdot\alpha\ge0\) on the physical support. Take all integer ranks first and then shrink the window. One may subsequently infimize over admissible fixed \(\beta,\eta_0\). No exchange of supremum and infimum is asserted.

The next note gives an **exact finite-dimensional convex-fiber description** of every \(V\) in (17), valid over the entire parameter set rather than only an exceptional phase box. Neither that description nor (17) evaluates the variational value at the gravitational entropy. No new coefficient equality or numerical bound is claimed.

## Boundary of the theorem

Condition (2) is a strict logarithmic Fourier-tube condition. The complete elliptic product has a larger pole-free domain, but extra vector zeros there need not leave an analytic pair perturbation of the Haar logarithm. This proof therefore does not extend silently across those zeros. A separate factorization and energy argument would be necessary.

Source: the exact normalized index and the full-cycle construction in the pinned upstream `one-nome-adaptive-signed-cycle-58.md`; the first-harmonic graph in this attempt's `projected-contour.md`. The all-phase exact analytic kernel, finite-rank smoothing of its empirical parameter, and matching uniform total-variation pressure limit are proved here. They do not assume any proposed gravitational saddle.
