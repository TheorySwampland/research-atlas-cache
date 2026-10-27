# Finite-dimensional nonconvexity of the exact collective-contour energy

Date: 2026-10-28. Eighth continuation. The input is the exact analytic pair kernel in [the contour-pressure theorem](analytic-collective-contour-pressure.md), not a truncated source or a Taylor majorant. The result isolates all nonconvexity in finitely many low moments. The remaining optimization is an infinite-dimensional **strictly convex** problem with a unique solution; its value is not claimed to have been evaluated in closed form.

## Uniform convexification

Use the compact physical parameter set \(\xi\) and the independent external parameter \(|a|\le1\) of the companion note. In particular,
\[
 |\widehat B_{kl}(\xi,a)|\le M_Be^{-\sigma(|k|+|l|)}
 \quad(k,l\in\mathbb Z)
 \tag{1}
\]
with the same finite constants for every physical phase and every permitted contour step. For a signed difference \(\nu=\rho-\tau\) of finite-Haar-energy probability measures, set
\[
 \|\nu\|_{-1/2}^2
 =\sum_{m\ge1}|z_m(\rho)-z_m(\tau)|^2/m.
\]
This is a norm on zero-mass signed measures in this class: vanishing of all Fourier coefficients implies the measure is zero.

Put
\[
 S=\sum_{m\ge1}m e^{-2\sigma m},\qquad
 S_{>M}=\sum_{m>M}m e^{-2\sigma m}.
\]
Choose an integer \(M\ge1\) so large that \(8M_B S_{>M}<1\), and define
\[
 D=8M_B S,\qquad \mu=1-8M_B S_{>M}>0,
 \qquad \mathscr H_M(\rho)=\sum_{m=1}^M|z_m|^2/m.
 \tag{2}
\]
These are analytic choices made once for the entire compact parameter set, not numerical optimization targets. Define
\[
 J_{\xi,a}(\rho)
 =\mathscr H(\rho)-B_{\xi,a}(\rho,\rho)+D\mathscr H_M(\rho).
 \tag{3}
\]
The notation \(B(\rho,\rho)\) means the double integral of the exact kernel.

**Theorem 1.** For all finite-energy probability measures \(\rho,\tau\) and \(0\le t\le1\),
\[
 J_{\xi,a}((1-t)\rho+t\tau)
 \le(1-t)J_{\xi,a}(\rho)+tJ_{\xi,a}(\tau)
       -\mu t(1-t)\|\rho-\tau\|_{-1/2}^2.
 \tag{4}
\]
Thus adding only a finite low-moment quadratic form makes the exact energy strictly convex, uniformly in all physical phases.

To prove this, write \(u^2=\sum_{m\le M}|\nu_m|^2/m\), \(v^2=\sum_{m>M}|\nu_m|^2/m\). Since \(\nu_0=0\), (1) and Cauchy--Schwarz give
\[
\begin{split}
 |B_{\xi,a}(\nu,\nu)|
 &\le4M_B\left(\sum_{m\ge1}e^{-\sigma m}|\nu_m|\right)^2\\
 &\le8M_B(S-S_{>M})u^2+8M_B S_{>M}v^2.
\end{split}
\]
Consequently
\[
 \mathscr H(\nu)-B_{\xi,a}(\nu,\nu)+D\mathscr H_M(\nu)
 \ge u^2+\mu v^2\ge\mu\|\nu\|_{-1/2}^2.
 \tag{5}
\]
The quadratic mixture identity proves (4). Fourier terms with one index zero do not enter (5), but remain in the functional (3); no constant or linear source term has been discarded.

## The exact finite moment domain

Let \(\mathfrak M_M\subset\mathbb C^M\) be the set of the first \(M\) moments of a circle probability measure. With \(c_0=1\) and \(c_{-j}=\overline c_j\), it is equivalently
\[
 \mathfrak M_M=\{c:T_M(c)=(c_{j-k})_{j,k=0}^M\succeq0\},
 \qquad
 \mathfrak M_M^\circ=\{c:T_M(c)\succ0\}.
 \tag{6}
\]
This is the same truncated trigonometric moment theorem used in the upstream common-moment hierarchy. One proof uses separation from the convex hull of \((e^{i\theta},\ldots,e^{iM\theta})\): a nonnegative separating trigonometric polynomial factors as the squared modulus of a polynomial, contradicting the Toeplitz inequality. The zero moment vector is an interior point, and a singular Toeplitz matrix has a supporting polynomial, proving the assertion about the interior.

Every finite-Haar-energy measure has moments in \(\mathfrak M_M^\circ\). Indeed, if \(T_M(c)\) is singular, a nonzero polynomial \(P\) of degree at most \(M\) obeys \(\int|P(e^{i\theta})|^2d\rho=0\). The measure is supported on its finite zero set and therefore has atoms and infinite logarithmic energy.

Conversely, every \(c\in\mathfrak M_M^\circ\) has a smooth strictly positive finite-energy representing density. Choose \(r<1\) sufficiently close to one that \((r^{-m}c_m)_{m\le M}\) still belongs to \(\mathfrak M_M\); represent that vector by a probability measure and convolve it with the Poisson kernel of radius \(r\). This returns precisely the desired first \(M\) moments.

## Unique fiber and quantitative rigidity

For \(c\in\mathfrak M_M^\circ\), define the exact profile
\[
 P_{\xi,a}(c)=\min_{\rho:\,(z_1,\ldots,z_M)=c}J_{\xi,a}(\rho).
 \tag{7}
\]
The minimum exists: the fiber is weakly compact, the Haar energy is lower semicontinuous, and the other terms of (3) are bounded and weakly continuous. The preceding positive representing density makes its value finite. Strict convexity proves uniqueness; denote the minimizing measure by \(\rho_{\xi,a,c}\).

**Theorem 2.** Every finite-energy measure in the same fiber satisfies
\[
 \boxed{
 J_{\xi,a}(\rho)-P_{\xi,a}(c)
 \ge\mu\|\rho-\rho_{\xi,a,c}\|_{-1/2}^2.
 }
 \tag{8}
\]
Apply (4) to the segment starting at the minimizer, use minimality on the segment, divide by \(t>0\), and send \(t\downarrow0\). This proves (8) without a density or stationarity assumption on the trial measure.

The profile \(P_{\xi,a}\) is finite, continuous and convex on the open moment body. In fact (4), applied to two fiber minimizers, gives the stronger inequality
\[
 P_{\xi,a}((1-t)c+td)
 \le(1-t)P_{\xi,a}(c)+tP_{\xi,a}(d)
       -\mu t(1-t)\sum_{m\le M}|c_m-d_m|^2/m.
 \tag{9}
\]
It diverges to \(+\infty\) as \(c\) approaches the boundary, uniformly in \(\xi,a\). Otherwise a sequence of minimizing measures would have bounded Haar energy, because \(J\ge\mathscr H-\|B\|_\infty\). A weak subsequential limit at a boundary moment vector is supported on finitely many points, contradicting lower semicontinuity of the Haar energy.

The profile is jointly continuous in \((\xi,a,c)\) in the interior. Variation of \((\xi,a)\) changes (3) uniformly over all measures by at most the uniform change of its bounded kernel, and finite convex functions are locally continuous in \(c\). Local uniform boundedness on a slightly larger compact subset of the interior gives joint continuity. Compactness, uniqueness and convergence of the minimum then give weak continuity of \(\rho_{\xi,a,c}\). Its Haar energy also converges, by (3); coordinatewise Fourier convergence and convergence of that norm upgrade this to continuity in \(\|\cdot\|_{-1/2}\).

## Exact description of the nonconvex pressure

For the physical collective graph the external parameter is not independent: \(a=z_1\). Nevertheless it is fixed on each fiber, because \(M\ge1\). Equations (3) and (7) therefore give the exact identity
\[
 \boxed{
 V_\xi=
 \max_{c\in\mathfrak M_M^\circ}
 \left\{D\sum_{m=1}^M|c_m|^2/m-P_{\xi,c_1}(c)\right\}.
 }
 \tag{10}
\]
All global maximizing measures are exactly the fiber minimizers associated with maximizing vectors in (10). The maximum is attained in the interior: the first term is bounded and the second diverges at the boundary. The maximizing vectors stay in a common compact subset of the interior over the entire physical parameter set, since the pressure is at least zero and the divergence is uniform.

Equation (10) is a finite-dimensional **outer** variational problem with a uniquely defined convex fiber value. It is not a claim that the profile is an explicit finite polynomial, nor that an infinite-dimensional calculation has been evaluated. Unlike an increasing cutoff relaxation, it is an exact decomposition at one finite \(M\), with every higher Fourier mode still present in (7). It applies to the exact finite-displacement energy, not only to \(E-\epsilon L\) or to its first-order approximation.

In particular, small-phase-box computations are not required for the *validity* of the reduction. Full-phase control of the *value* in (10), and comparison with the gravitational target, are separate unresolved questions.

## Attained convex dual and a unique multiplier

Use the real pairing \(\langle\lambda,c\rangle=\operatorname{Re}\sum_{m\le M}\overline{\lambda_m}c_m\). For fixed \(\xi,a\), set
\[
 F_{\xi,a}(\lambda)=
 \max_\rho\{\langle\lambda,z_{\le M}(\rho)\rangle-J_{\xi,a}(\rho)\}.
 \tag{11}
\]
Its maximizing measure is unique and has finite Haar energy. The maximum exists by the same compactness argument as before. The exact dual formula is
\[
 \boxed{
 P_{\xi,a}(c)=\max_{\lambda\in\mathbb C^M}
                 \{\langle\lambda,c\rangle-F_{\xi,a}(\lambda)\},
 \qquad c\in\mathfrak M_M^\circ.
 }
 \tag{12}
\]
Indeed a supporting multiplier for the finite convex profile at an interior point exists. Its supporting inequality and (7) make the fiber minimizer a global minimizer of \(J-\langle\lambda,z_{\le M}\rangle\), proving attainment and equality.

There is exactly one supporting multiplier. If \(\lambda\) and \(\lambda'\) both support the profile at \(c\), the same fiber measure minimizes the two global functionals. Subtract their stationarity identities under arbitrary smooth circle transports. For the real trigonometric polynomial
\[
 T(\theta)=\operatorname{Re}\sum_{m\le M}
            \overline{(\lambda_m-\lambda'_m)}e^{im\theta},
\]
this gives \(\int h(\theta)T'(\theta)d\rho=0\) for every smooth real \(h\). Taking \(h=T'\) implies that \(\rho\) is supported on the zero set of \(T'\). Finite Haar energy excludes atoms, so a nonzero trigonometric polynomial cannot have that support. Hence \(T'\equiv0\), and the absence of a constant term forces \(\lambda=\lambda'\).

It follows that \(P_{\xi,a}\) is \(C^1\) on the interior and \(\nabla P\) is the unique multiplier. Also \(F_{\xi,a}\) is \(C^1\), and its gradient is the moment vector of its unique maximizing measure. More quantitatively, strong convexity gives
\[
 \langle\lambda-\lambda',c(\lambda)-c(\lambda')\rangle
 \ge2\mu\|\rho_\lambda-\rho_{\lambda'}\|_{-1/2}^2.
\]
Thus
\[
 \|c(\lambda)-c(\lambda')\|_{1/m}
 \le\frac{\|\lambda-\lambda'\|_m}{2\mu},
 \quad
 \|c\|_{1/m}^2=\sum_{m\le M}|c_m|^2/m,
 \quad \|\lambda\|_m^2=\sum_{m\le M}m|\lambda_m|^2.
 \tag{13}
\]
The gradient map \(\nabla F\) is a bijection onto the open moment body, with inverse \(\nabla P\). No claim of analytic dependence across changing support arcs, or of uniqueness of the *outer* maximizer in (10), follows from this result.

## Density theorem for the actual fiber optimizer

The preceding result does not justify imposing the old real-energy density formula unchanged. Instead the correct potential must be differentiated from (3).

Fix the unique fiber measure and its multiplier, abbreviating them by \(\rho,\lambda\). The smooth first variation of
\(-J_{\xi,a}+\langle\lambda,z_{\le M}\rangle\), apart from the Haar logarithm, is the real analytic function
\[
 U_\rho(\theta)=
 2\int B_{\xi,a}(\theta,\phi)d\rho(\phi)
 -2D\sum_{m\le M}\frac{\operatorname{Re}(\overline{z_m}e^{im\theta})}{m}
 +\operatorname{Re}\sum_{m\le M}\overline{\lambda_m}e^{im\theta}.
 \tag{14}
\]
Write its Fourier expansion as
\(U_\rho=U_0+\sum_{m\ge1}(u_m e^{im\theta}+\overline{u_m}e^{-im\theta})\), and put \(t_m=m\overline{u_m}\). These coefficients decay exponentially up to harmless polynomial factors.

Smooth circle transport is legitimate for every finite-Haar-energy measure: in the logarithmic derivative the difference of the transport field cancels the cotangent collision singularity before integration. Stationarity with fields \(\cos(n\theta)\), \(\sin(n\theta)\) gives
\[
 z_n+\sum_{k=1}^{n-1}z_kz_{n-k}
 =\sum_{m\ge1}(t_m z_{n-m}-\overline{t_m}z_{n+m}),
 \qquad n\ge1.
 \tag{15}
\]
Stationarity under constant rotation additionally gives
\(\operatorname{Im}\sum_m\overline{t_m}z_m=0\). This condition is needed for the reality of the constant term below; it must not be dropped for complex constrained moments.

Define on an annular collar of the unit circle
\[
 \mathscr A(\zeta)=\sum_{m\ge1}
            (t_m\zeta^m-\overline{t_m}\zeta^{-m}),
\]
\[
\begin{split}
 \mathscr B(\zeta)=\sum_{m\ge1}\bigg[&
 \frac{t_m\zeta^m+\overline{t_m}\zeta^{-m}}2
 +\operatorname{Re}(\overline{t_m}z_m)\\
 &+\sum_{k=1}^{m-1}
 (t_m\overline{z_k}\zeta^{m-k}
       +\overline{t_m}z_k\zeta^{k-m})\bigg].
\end{split}
\]
For the Herglotz function \(H(\zeta)=1+2\sum_{n\ge1}z_n\zeta^n\), summing (15) yields
\[
 H^2-2\mathscr A H=1+4\mathscr B,
 \qquad (H-\mathscr A)^2=Q:=\mathscr A^2+1+4\mathscr B.
 \tag{16}
\]
For each fixed \(m\), this generating-function calculation splits the sums at \(n=m\). The resulting constant is \(\overline{t_m}z_m\); its sum is real by the constant-rotation identity, so replacing it termwise by its real part leaves the sum unchanged. Normal convergence justifies every rearrangement.

On the unit circle \(\mathscr A\) is purely imaginary, \(\mathscr B\) is real and \(Q\) is real analytic. Equation (16) bounds \(H\) in an inner collar by \(|\mathscr A|+\sqrt{|Q|}\). Its positive real part selects the positive real square root when \(Q>0\), and tends to zero when \(Q\le0\). Since \(\operatorname{Re}H\) is the Poisson integral of the reflected measure, bounded convergence proves that the **actual optimizer** has continuous density
\[
 \boxed{
 d\rho(\theta)=w(\theta)\frac{d\theta}{2\pi},\qquad
 w(-\theta)=\sqrt{[Q(e^{i\theta})]_+}.
 }
 \tag{17}
\]
There is no unaccounted singular boundary component. Moreover
\[
 0\le w\le\sqrt{1+8\sum_{m\ge1}m|t_m|}.
 \tag{18}
\]
Indeed \(|\mathscr B|\le2\sum m|t_m|\) and \(\mathscr A^2\le0\) on the circle. Normalization prevents \(Q\) from being identically zero. Its zero set on the circle is finite, so the support is a finite union of closed arcs, or the full circle; no assumption about simple edges or a single arc is made.

This is a self-consistent density equation: \(t_m\) depends on the kernel, the measure and the constrained multiplier through (14). It is not the undeformed real-energy formula applied to a different optimizer. Every global maximizer in (10) inherits (17), because it is one of these fiber optimizers. The theorem does not assert this density constraint for arbitrary near-maximizing measures; their justified control is (8).

## Relation to the original task

Combining (10) with the companion theorem gives an exact analytic description of the pressure of the full total variation on a homologous finite-displacement graph, uniformly over the entire physical phase torus at compact strict radii. This removes both the small-box restriction from the *structural statement* and the Taylor majorant from the *energy being characterized*.

It does not show that this graph's total variation has the same pressure as the signed integral, evaluate (10) at gravity, or supply an original coefficient lower bound. The exact coefficient-window statement still requires cancellation-sensitive asymptotics with the prescribed all-integer-rank and shrinking-window order. The existing local numerical certificates are neither extended in value nor replaced by an unevaluated expression.
