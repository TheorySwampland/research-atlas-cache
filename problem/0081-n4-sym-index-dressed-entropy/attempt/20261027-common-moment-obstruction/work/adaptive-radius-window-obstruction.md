# Adaptive-radius obstruction on an explicit charge neighborhood

Date: 2026-10-27. This continuation closes the rank-dependent-radius gap left by the first batch. It also covers the phase-integrated absolute Cauchy integral and gives an explicit four-dimensional charge neighborhood. Every bound concerns an upper estimator, not a lower bound on the signed index.

## Definition and inherited floor

On the full positive physical logarithmic-radius cone
\[
\mathcal C=\{\lambda>0:\lambda_1+\lambda_2+\lambda_3=\lambda_p+\lambda_q\},
\]
let \(T_N(\lambda)\) and \(M_N(\lambda)\) be the phase supremum and phase mean, respectively, of the gauge-integrand total variation of the original full SU index. Their exact definitions and finite-rank properties are in [finite-rank-total-variation.md](finite-rank-total-variation.md). In particular, the SU subtraction is retained and
\[
1\le M_N(\lambda)\le T_N(\lambda).
\]
For \(\alpha=(\alpha_1,\alpha_2,\alpha_3,\alpha_4)\), use the original four-variable Cauchy cost
\[
C_\alpha(\lambda)=\alpha_1\lambda_1+\alpha_2\lambda_2+
\alpha_3\lambda_3+\alpha_4\lambda_p,
\]
and define, at each finite rank,
\[
\mathcal U_N^X(\alpha)=\inf_{\lambda\in\mathcal C}
\left\{C_\alpha(\lambda)+\frac{\log X_N(\lambda)}{N^2}\right\},
\qquad X=T,M.
\tag{1}
\]
The inherited rational certificate supplies the safe floor
\[
m_0=6.15327079.
\tag{2}
\]
Its exact witness minimum is strictly larger than (2); no new evaluation of that minimum is needed here.

## Uniform finite-rank theorem

Write \(\alpha_A=(A,3,3,0)\). The exact finite-rank symmetry theorem reduces (1) to the two positive decays \((a,b)\), or \(s=e^{-a/2-b}<t=e^{-b}\). The complete SU Jensen bound and the uniform one-body estimate in [uniform-rank-radius-obstruction.md](uniform-rank-radius-obstruction.md) then give, for every \(N\ge116\) and \(A\ge4\),
\[
\boxed{\mathcal U_N^T(\alpha_A)\ge
\left(1-\frac{116}{N}\right)m_0-\frac{118+\log N}{N}.}
\tag{3}
\]
This holds before any large-rank limit, including when all radii vary with rank and approach several convergence faces at arbitrary rates.

For \(\omega=(2,2,2,3,3)\), the uniform annular comparison is
\[
T_N(\lambda+\tau\omega)\le\coth(\tau/4)^4M_N(\lambda).
\tag{4}
\]
It costs \((2A+12)\tau\) in the benchmark Cauchy exponent. Since \(\lambda_1>0\), both optimized estimators are nondecreasing in \(A\). Apply (4) at \(A=4\) and \(\tau=1/N\), then use
\(\coth z=1+2/(e^{2z}-1)\le1+1/z\). For every \(A\ge4\),
\[
\boxed{\mathcal U_N^M(\alpha_A)\ge
\left(1-\frac{116}{N}\right)m_0
-\frac{138+\log N}{N}
-\frac{4\log(4N+1)}{N^2}.}
\tag{5}
\]
There is no exchange of infimum and limit: (3) and (5) are finite-rank inequalities. In particular, any independently chosen sequence \(\lambda_N\in\mathcal C\) satisfies the same lower bound for its own objective.

At \(N_0=20000\), exact positive exponential partial sums prove \(\log N_0<10\) and \(\log(4N_0+1)<12\). Therefore the right side of (5) exceeds
\[
\left(1-\frac{116}{20000}\right)m_0
-\frac{148}{20000}-\frac{48}{20000^2}
=6.110181699418>6.11.
\tag{6}
\]
Both error terms in (5) decrease for \(N\ge N_0\). For the first this follows by differentiating \((116m_0+138+\log N)/N\); for the second, its derivative has the sign of \(4N/(4N+1)-2\log(4N+1)<0\). Thus
\[
\boxed{\mathcal U_N^M(\alpha_A)>6.11
\quad\text{for every integer }N\ge20000,\ A\ge4.}
\tag{7}
\]
The asymptotic result is stronger:
\[
\boxed{\liminf_{N\to\infty}\mathcal U_N^M(\alpha_A)
\ge m_0>\frac{\pi\sqrt{15}}2
=\widehat s_{\mathrm{dress}}(\alpha_A).}
\tag{8}
\]
Equation (4) also shows that the optimized phase supremum and phase mean have identical upper and lower large-rank limits for each fixed \(A\). Phase averaging cannot restore the missing exponent after the gauge integrand has been replaced by its modulus.

## Explicit four-dimensional neighborhood

The physical charge domain is
\[
\mathscr D=\{\alpha_i>0,\ \alpha_i+\alpha_4>0\ (i=1,2,3)\}.
\]
For every \(N\), \(\mathcal U_N^M\) is finite, nonnegative, and concave on \(\mathscr D\). Finiteness follows by using any fixed interior radius. Concavity follows from its definition as an infimum of affine functions of \(\alpha\). Nonnegativity uses \(M_N\ge1\) and \(C_\alpha>0\): when \(\alpha_4<0\),
\[
C_\alpha(\lambda)=\sum_{i=1}^3(\alpha_i+\alpha_4)\lambda_i
-\alpha_4\lambda_q>0;
\]
the case \(\alpha_4\ge0\) is immediate.

Set \(\alpha_0=(5,3,3,0)\). The closed sup-norm cube of radius one around \(\alpha_0\) lies strictly inside \(\mathscr D\). If \(\|h\|_\infty=r\le1\), concavity and nonnegativity at \(\alpha_0+h/r\) imply
\[
\mathcal U_N^M(\alpha_0+h)\ge(1-r)\mathcal U_N^M(\alpha_0).
\tag{9}
\]
The case \(r=0\) is understood directly.

The source's exact global core inequality, including its nonnegative dressing cost, gives the supporting plane
\[
\widehat s_{\mathrm{dress}}(\alpha)
\le\frac{\pi}{\sqrt{15}}
\left(\alpha_2+\alpha_3+\alpha_4+\frac32\right).
\tag{10}
\]
This is the inherited finite-beta geometry result, equations (20)--(23) in [finite-beta-geometry.md](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/finite-beta-geometry.md), rather than a continuity assumption with an unspecified modulus.

For the explicit cube
\[
Q=\{\alpha:\|\alpha-(5,3,3,0)\|_\infty\le10^{-3}\},
\tag{11}
\]
equations (7), (9), and (10) prove, simultaneously for all \(N\ge20000\),
\[
\mathcal U_N^M(\alpha)>\frac{999}{1000}\,6.11=6.10389,
\]
\[
\widehat s_{\mathrm{dress}}(\alpha)
\le\frac{\pi}{\sqrt{15}}\left(\frac{15}{2}+\frac3{1000}\right)
<6.086101481167,
\]
\[
\boxed{\mathcal U_N^M(\alpha)
-\widehat s_{\mathrm{dress}}(\alpha)>0.01778
\quad(\alpha\in Q,\ N\ge20000).}
\tag{12}
\]
The constants in (6) and (12), including outward bounds for the transcendental comparison, are checked by [uniform_radius_certificate.py](../script/uniform_radius_certificate.py). The [saved certificate](../output/uniform-radius-certificate.json) records their exact rational lower and upper enclosures. The large threshold is a deliberately conservative theorem, not an estimate of the physical onset rank.

## Relation to the original coefficient window

If \(c_N(a)\) is an original four-variable Laurent coefficient, direct absolute Cauchy integration gives
\[
|c_N(a)|\le
\exp\left[\sum_{j=1}^3a_j\lambda_j+a_4\lambda_p\right]M_N(\lambda).
\tag{13}
\]
For \(\alpha=a/N^2\), (1) is exactly the best exponential estimator obtained from (13) by varying its interior radii. Hence (12) also applies to every scaled lattice point in \(Q\), with radii chosen separately for each point and rank.

For a common-radius local-window bound, replacing \(C_\alpha\) by the supremum of the Cauchy cost over a window containing \(\alpha\) can only increase the objective. The polynomial lattice count in a fixed four-dimensional window introduces no negative exponential correction. Thus the prescribed local-window limit is not a way around this direct modulus obstruction.

This is still a statement about this explicit estimator. It neither gives a positive coefficient nor excludes cancellations in the signed gauge integral, the signed Cauchy integral, or a coefficient filter used before taking absolute values. A separate boundary normalization and coefficient-transfer construction is not automatically covered merely because its radii resemble an interior sequence. Admissible gauge-contour deformation also remains available; the original unitary contour is fixed in (1)--(13).

## Continuation

The fixed-radius loophole is now closed with a uniform finite-rank proof, and the formerly qualitative neighborhood is explicit. The new forward route is [transport-residual-signed-bound.md](transport-residual-signed-bound.md), which turns failure of a real-equilibrium loop equation into a quantitative loss in the signed contour variational problem. Its remaining task is a certified full-source phase-uniform numerical upper bound after the complete contour remainder is included. No such target crossing, new coefficient lower bound, or resolution of the original entropy proposition is claimed here.
