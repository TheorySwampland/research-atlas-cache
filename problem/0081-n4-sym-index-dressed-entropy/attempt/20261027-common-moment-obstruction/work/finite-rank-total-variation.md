# Finite-rank radial convexity and phase averaging for the original SU index

Date: 2026-10-27 (Asia/Shanghai). All statements concern the original full SU(N) integrand on the original unitary gauge contour. No scalar normalization, quotient removal, or large-rank limit is used in the finite-rank statements.

## Definition

Let the positive physical logarithmic decay cone be
\[
\mathcal C=\{\lambda=(\lambda_1,\lambda_2,\lambda_3,\lambda_p,\lambda_q)>0:
\lambda_1+\lambda_2+\lambda_3=\lambda_p+\lambda_q\}.
\]
Use independent coordinates \((\lambda_1,\lambda_2,\lambda_3,\lambda_p)\), with \(q=x_1x_2x_3/p\). For the four independent phases \(\theta\in\mathbb T^4\), set
\[
F_N(\lambda,\theta,U)=
\exp\!\left[\sum_{m\ge1}\frac{f_m}{m}
\bigl(|\operatorname{Tr}U^m|^2-1\bigr)\right].
\tag{1}
\]
The term \(-1\) is the original SU adjoint subtraction and is retained throughout. All angular and gauge measures below have total mass one. Define
\[
T_N(\lambda)=\sup_{\theta\in\mathbb T^4}
\int_{SU(N)}|F_N(\lambda,\theta,U)|\,dU,
\]
\[
M_N(\lambda)=\int_{\mathbb T^4}\int_{SU(N)}
|F_N(\lambda,\theta,U)|\,dU\,d\theta.
\tag{2}
\]
Thus \(M_N\le T_N\). These are respectively the maximal fixed-phase gauge total variation and the joint phase-and-gauge total variation. The latter is the direct absolute-value bound on a Cauchy coefficient integral.

For every fixed rank, (1) is a holomorphic function of the four physical fugacities on the defining chamber. It is uniformly bounded on compact subchambers, uniformly in \(U\) and phases, since \(|\operatorname{Tr}U^m|\le N\) and the letter series is normally convergent there.

## Exact finite-rank convexity

**Theorem 1.** Both \(\log T_N\) and \(\log M_N\) are finite convex functions on \(\mathcal C\).

Fix two points \(\lambda^0,\lambda^1\) and a phase vector. Along a complex strip parameter \(z\), replace each independent fugacity by
\[
\exp[-\lambda_j^0-z(\lambda_j^1-\lambda_j^0)+i\theta_j].
\]
The dependent \(q\) automatically follows the same affine physical decay relation. For \(0\le\operatorname{Re}z\le1\), the physical moduli stay on a compact line segment inside \(\mathcal C\); the imaginary part only changes the physical phases. Equation (1) gives a bounded holomorphic map from this strip into \(L^1(SU(N),dU)\).

The Banach-valued three-lines inequality follows directly by applying the scalar three-lines theorem to every bounded linear functional of norm at most one and taking the dual supremum. Its boundary norms are bounded by \(T_N(\lambda^0)\) and \(T_N(\lambda^1)\). Taking the middle phase supremum yields
\[
T_N((1-s)\lambda^0+s\lambda^1)
\le T_N(\lambda^0)^{1-s}T_N(\lambda^1)^s.
\]
For \(M_N\), use the same map into \(L^1(\mathbb T^4\times SU(N))\). Imaginary strip shifts translate the four phase variables and preserve their normalized Haar measure. Its two boundary norms are exactly \(M_N(\lambda^0)\) and \(M_N(\lambda^1)\), so the identical argument proves the second claim.

This proof applies to the full SU integrand and every finite rank. It does not replace the integral by its continuum variational pressure.

## Vacuum and radial monotonicity

The positive grading direction is
\[
\omega=(2,2,2,3,3)\in\mathcal C.
\]
Replacing \(x_i\) by \(\zeta^2x_i\) and \(p,q\) by \(\zeta^3p,\zeta^3q\) preserves the physical relation. The resulting integrand is holomorphic in \(|\zeta|\le1\) and takes the value one at zero. Averaging its boundary phase therefore gives one for every \(U\). A triangle inequality gives a lower bound of one for the grading-circle average of the modulus at every fixed phase and gauge point. Integrating over the four phase variables and using translation invariance therefore implies
\[
\boxed{1\le M_N(\lambda)\le T_N(\lambda).}
\tag{3}
\]

More generally, if \(\gamma\in\mathcal C\), then both norms tend to one along \(\lambda+h\gamma\) as \(h\to+\infty\). Every physical modulus tends to zero, so (1) tends uniformly to one. Their logarithms are convex in \(h\) by Theorem 1 and tend to zero. A convex function with a finite limit at positive infinity is nonincreasing. Hence
\[
\boxed{M_N(\lambda+\gamma)\le M_N(\lambda),\qquad
T_N(\lambda+\gamma)\le T_N(\lambda).}
\tag{4}
\]
By continuity, this also holds for nonnegative physical decay increments satisfying the balance relation, whenever the starting and ending points remain in the chamber. Thus monotonicity is available in the full positive physical cone, not just along the grading ray.

## Symmetry before the rank limit

The two commuting swaps \(x_2\leftrightarrow x_3\) and \(p\leftrightarrow q\) preserve the full letter, the gauge measure, and both norms. For \(M_N\), the corresponding changes of the four independent phase variables are torus automorphisms with determinant of absolute value one, so the phase measure is preserved as well.

Let \(\alpha_A=(A,3,3,0)\), with \(A>0\), and put
\[
C_A(\lambda)=A\lambda_1+3\lambda_2+3\lambda_3.
\]
The cost is invariant under both swaps. Averaging the four points in their symmetry orbit fixes \(a=\lambda_1\), gives \(\lambda_2=\lambda_3=b=(\lambda_2+\lambda_3)/2\), and gives \(\lambda_p=\lambda_q=a/2+b\). Convexity therefore proves, for \(X_N=T_N\) and separately for \(X_N=M_N\),
\[
\boxed{
\inf_{\lambda\in\mathcal C}
\left\{C_A(\lambda)+N^{-2}\log X_N(\lambda)\right\}
=\inf_{a,b>0}
\left\{Aa+6b+N^{-2}\log X_N(a,b,b,a/2+b,a/2+b)\right\}.
}
\tag{5}
\]
Equation (5) is exact at each finite \(N\). Every rank-dependent radial choice can be replaced by its symmetric average at that same rank without increasing the objective. No exchange of infimum and limit is involved.

## Uniform comparison of phase maximum and phase integral

**Theorem 2.** For every \(\lambda\in\mathcal C\), every \(\tau>0\), and every rank,
\[
\boxed{
T_N(\lambda+\tau\omega)
\le \coth(\tau/4)^4 M_N(\lambda).
}
\tag{6}
\]

Here the four independent logarithmic coordinates of the middle torus are
\((\lambda_1+2\tau,\lambda_2+2\tau,\lambda_3+2\tau,\lambda_p+3\tau)\). Around each independent circle use an annulus of logarithmic half-width \(\delta=\tau/2\). Its sixteen corner tori have independent logarithmic increments
\[
(2\tau+\varepsilon_1\delta,
 2\tau+\varepsilon_2\delta,
 2\tau+\varepsilon_3\delta,
 3\tau+\varepsilon_p\delta),\qquad \varepsilon_j\in\{-1,1\}.
\]
Their dependent \(q\) increment is
\[
3\tau+(\varepsilon_1+\varepsilon_2+\varepsilon_3-\varepsilon_p)\delta
\ge\tau>0.
\]
The other four increments are also strictly positive. The entire product annulus lies in the original physical chamber, and (4) bounds every corner's \(M_N\) by \(M_N(\lambda)\). These facts are uniform even when \(\lambda\) approaches an arbitrarily thin chamber boundary.

For one holomorphic annular variable, the Cauchy representation on the outer and inner circles gives, at the middle circle, an upper kernel bound
\[
\frac1{1-e^{-\delta}}
\quad\text{and}\quad
\frac{e^{-\delta}}{1-e^{-\delta}},
\]
respectively. Their sum is \(\coth(\delta/2)\). Iterating the annular representation in the four independent variables, taking absolute values, and then integrating over the unchanged gauge measure bounds every middle-phase gauge norm by a weighted sum of the sixteen corner \(M_N\)'s. The sum of the weights is \(\coth(\delta/2)^4\). The corner monotonicity bound proves (6).

Define the two fully optimized finite-rank expressions
\[
\mathcal U_N^X(A)=\inf_{\lambda\in\mathcal C}
\{C_A(\lambda)+N^{-2}\log X_N(\lambda)\},
\quad X=T,M.
\]
Combining (3) and (6), including the cost of the radial shift, yields the explicit uniform comparison
\[
\boxed{
0\le\mathcal U_N^T(A)-\mathcal U_N^M(A)
\le (2A+12)\tau+\frac4{N^2}\log\coth(\tau/4).
}
\tag{7}
\]
Take \(\tau=1/N\). The right side is \(O_A(N^{-1})\), so the optimized phase-maximum and phase-integrated total-variation expressions have identical lower and upper large-rank limits. This conclusion is uniform over all possible rank-dependent fugacity radii. It does not require an a priori compact radial region or a radius-dependent phase Lipschitz estimate.

Consequently any uniform finite-rank lower bound for \(\mathcal U_N^T\), such as the separate adapted-density bound, also gives the same limiting obstruction for the direct joint phase-and-gauge absolute-value method \(\mathcal U_N^M\).

## Scalar projector and finite-rank coercivity

For completeness, exact scalar projections also control the remaining noncompact radial directions. Fix one electric scalar \(x\), and multiply the other two electric fugacities and \(p,q\) simultaneously by \(\zeta\). The physical relation is preserved and the integrand is holomorphic for \(|\zeta|\le1\). Its constant term is the full one-scalar SU integrand. The corresponding Haar integral is the established half-BPS product
\[
H_N(x)=\prod_{j=2}^N(1-x^j)^{-1}.
\]
Phase projection is a contraction for both relevant norms, giving, for each electric decay \(a=\lambda_i\),
\[
T_N(\lambda)\ge H_N(e^{-a}),\qquad
M_N(\lambda)\ge\frac1{2\pi}\int_{-\pi}^{\pi}
|H_N(e^{-a+i\phi})|\,d\phi.
\tag{8}
\]
The scalar product retains the SU degrees \(2,\ldots,N\), rather than inserting a decoupled degree-one factor.

Since \(1-e^{-ja}\le ja\),
\[
T_N(\lambda)\ge\frac{a^{-(N-1)}}{N!}.
\tag{9}
\]
For \(0<a\le\pi\), restrict the phase integral in (8) to \(|\phi|\le a/\sqrt N\). The elementary integral identity for \(1-e^{-z}\) gives
\(|1-e^{-j(a-i\phi)}|\le j\sqrt{a^2+\phi^2}\). Thus
\[
\boxed{
M_N(\lambda)\ge
\frac{a^{-(N-2)}}{
\pi\sqrt N(1+1/N)^{(N-1)/2}N!}.
}
\tag{10}
\]
Together with (3), these are quantitative finite-rank coercivity bounds. In the reduced variables, a bounded objective \(\le C\) implies \(a\le C/A\), \(b\le C/6\). For \(T_N\), it also implies
\[
\log(1/a),\ \log(1/b)
\le\frac{CN^2+\log N!}{N-1},
\]
whenever the left sides are positive; (10) gives the corresponding \(N-2\) bound for \(M_N\), with its displayed extra constant. These bounds permit boundary approaches on exponential-in-rank scales, so they are not by themselves a rank-uniform compactness theorem. The uniform comparison (7) does not depend on such compactness.

For each fixed \(N\ge3\), the reduced objectives for both norms attain their minima in \(a,b>0\): they diverge at \(a=0\) or \(b=0\) by (9)–(10), diverge at infinity by the positive Cauchy cost and (3), and are continuous in the interior by Theorem 1. This exact existence statement is compatible with minimizers moving toward the boundary as \(N\) grows.

The adapted-density estimate and its uniform treatment of the full SU one-body term are in [uniform-rank-radius-obstruction.md](uniform-rank-radius-obstruction.md). Their combination, including an explicit finite-rank threshold, is in [adaptive-radius-window-obstruction.md](adaptive-radius-window-obstruction.md).
