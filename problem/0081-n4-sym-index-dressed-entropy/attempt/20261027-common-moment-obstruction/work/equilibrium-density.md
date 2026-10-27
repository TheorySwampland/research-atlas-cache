# Exact density of a real equilibrium from its Herglotz equation

Date: 2026-10-28 (Asia/Shanghai). This note concerns actual maximizers of the complete real gauge-measure energy. It neither assumes a density nor uses a presumed saddle, a one-arc support, or simple support edges.

## Statement

Let \(a_m\in\mathbb R\), and suppose that, for some \(h>0\),
\[
\sum_{m\ge1}m|a_m|e^{hm}<\infty.
\tag{1}
\]
For a probability measure \(\rho\) on the circle, write
\[
z_m=\int e^{im\theta}\,d\rho(\theta),\qquad
z_0=1,\qquad z_{-m}=\overline{z_m},
\]
\[
E(\rho)=\sum_{m\ge1}\frac{a_m-1}{m}|z_m|^2,
\qquad
\mathcal A_1=\sum_{m\ge1}m|a_m|.
\tag{2}
\]
The full negative Haar series is included, so infinite logarithmic energy means \(E=-\infty\). A maximizer exists and has finite logarithmic energy: the source part is continuous under weak convergence, the nonnegative Haar energy is lower semicontinuous, and normalized Haar measure has energy zero.

Every maximizing measure has a continuous density
\[
d\rho(\theta)=w(\theta)\frac{d\theta}{2\pi},
\qquad
0\le w(\theta)\le R:=\sqrt{1+8\mathcal A_1}.
\tag{3}
\]
More precisely, define the analytic Laurent series on \(e^{-h}<|\zeta|<e^h\)
\[
A(\zeta)=\sum_{m\ge1}a_m
\left(z_m\zeta^m-\overline{z_m}\zeta^{-m}\right),
\tag{4}
\]
\[
\begin{aligned}
B(\zeta)=\sum_{m\ge1}a_m\bigg[&
\frac{z_m\zeta^m+\overline{z_m}\zeta^{-m}}2+|z_m|^2\\
&+\sum_{k=1}^{m-1}\left(
z_m\overline{z_k}\zeta^{m-k}
+\overline{z_m}z_k\zeta^{k-m}\right)\bigg],
\end{aligned}
\tag{5}
\]
and \(Q=A^2+1+4B\). On the unit circle \(Q\) is real, and the exact density formula is
\[
\boxed{\quad w(-\theta)=\sqrt{\big[Q(e^{i\theta})\big]_+}.\quad}
\tag{6}
\]
The reflection is required by the convention \(z_m=\int e^{im\theta}d\rho\). Formula (6) holds also at zeros of \(Q\), without dividing by the density. All the conclusions also hold for any finite-logarithmic-energy probability measure stationary under every smooth circle transport.

## Derivation of the quadratic identity

For \(n\ge1\), smooth transport of a stationary measure gives the exact loop equation
\[
z_n+\sum_{k=1}^{n-1}z_kz_{n-k}
=\sum_{m\ge1}a_m
\left(z_mz_{n-m}-\overline{z_m}z_{n+m}\right).
\tag{7}
\]
For completeness, take the complex notation \(g(\theta)=e^{in\theta}\), representing the separate cosine and sine transports. The derivative of the Haar part is
\[
\frac12\iint\big(e^{in\theta}-e^{in\phi}\big)
\cot\frac{\theta-\phi}{2}\,d\rho(\theta)d\rho(\phi)
=i\left(z_n+\sum_{k=1}^{n-1}z_kz_{n-k}\right).
\]
The apparent collision singularity cancels in the integrand. The source derivative is
\(-i\sum_m a_m(z_mz_{n-m}-\overline{z_m}z_{n+m})\).
These bounded pair derivatives justify the calculation for finite logarithmic energy, without a preliminary density assumption. At a maximizer the two real derivatives vanish. This is also equation (8) of [the companion transport theorem](transport-residual-signed-bound.md).

Define the Herglotz function
\[
H(\zeta)=1+2\sum_{n\ge1}z_n\zeta^n
=\int\frac{1+\zeta e^{i\theta}}{1-\zeta e^{i\theta}}\,d\rho(\theta),
\qquad |\zeta|<1.
\tag{8}
\]
Thus \(\operatorname{Re}H>0\). Set \(S=(H-1)/2\). Multiplying (7) by \(\zeta^n\) and summing gives the left side \(S+S^2=(H^2-1)/4\). For each fixed \(m\), the right side has generating function
\[
\begin{aligned}
\sum_{n\ge1}&\left(z_mz_{n-m}-\overline{z_m}z_{n+m}\right)\zeta^n\\
={}&\frac{H}{2}\left(z_m\zeta^m-\overline{z_m}\zeta^{-m}\right)
+\frac{z_m\zeta^m+\overline{z_m}\zeta^{-m}}2+|z_m|^2\\
&+\sum_{k=1}^{m-1}\left(z_m\overline{z_k}\zeta^{m-k}
+\overline{z_m}z_k\zeta^{k-m}\right).
\end{aligned}
\]
All rearrangements converge normally in the inner annular collar \(e^{-h}<|\zeta|<1\). Consequently
\[
\boxed{H^2-2AH=1+4B,\qquad (H-A)^2=Q.}
\tag{9}
\]

## Boundedness, boundary values, and the density cap

The functions \(A,B,Q\) are bounded on a closed annular neighborhood of the unit circle. Equation (9) therefore bounds \(H\) uniformly in an inner collar, since
\[
|H|\le |A|+\sqrt{|Q|}.
\tag{10}
\]
This estimate precedes any assumption about the boundary measure. On the circle, \(A(e^{i\theta})\) is purely imaginary and \(B(e^{i\theta})\) is real. Fix \(\theta\). Every limit point of \(H(re^{i\theta})-A(re^{i\theta})\), as \(r\uparrow1\), is a square root of the real number \(Q(e^{i\theta})\). If that number is positive, positivity of \(\operatorname{Re}H\) selects the positive real root. If it is nonpositive, both possible roots have zero real part. Hence at every \(\theta\), including every zero of \(Q\),
\[
\lim_{r\uparrow1}\operatorname{Re}H(re^{i\theta})
=\sqrt{[Q(e^{i\theta})]_+}.
\tag{11}
\]
The real part in (8) is the Poisson convolution of the reflected measure. Uniform boundedness (10), dominated convergence, and the Poisson approximate-identity property show that this reflected measure has exactly the density on the right side of (11). This proves absolute continuity and (6) directly; no unproved interchange with a singular boundary component is involved. Because \(Q\) is real analytic on the circle, its nonnegative square root is continuous.

Finally, \(|z_m|\le1\) gives
\[
|B(e^{i\theta})|
\le\sum_{m\ge1}|a_m|\,[1+2(m-1)+1]
=2\mathcal A_1.
\tag{12}
\]
On the circle \(A^2\le0\). Thus \(Q\le1+4|B|\le1+8\mathcal A_1\), proving (3) with the stated factor eight. Normalization implies \(Q\) is not identically zero. Its zeros on the circle are therefore finite, and the support is the closure of \(\{Q>0\}\); the formula permits any allowed zero multiplicities and multiple support arcs.

As a numerical specialization, the coarse full-source bounds used in [the uniform signed-contour theorem](uniform-signed-pressure-gap.md),
\[
|a_1|<57,\qquad |a_m|\le15(19/20)^m\quad(m\ge2),
\]
give
\[
\mathcal A_1<57+15\left(380-\frac{19}{20}\right)=\frac{22971}{4},
\qquad R^2<45943<215^2.
\tag{13}
\]
Thus those real equilibria satisfy \(w<215\), where density is relative to \(d\theta/(2\pi)\).

## Exact optimizer constraint and its limits

For every \(M\ge0\), let \(T_M=(z_{j-k})_{j,k=0}^M\). Equation (3) implies
\[
\boxed{0\preceq T_M\preceq R I_{M+1}.}
\tag{14}
\]
Indeed, the quadratic form is the integral of a trigonometric polynomial's squared modulus against \(w\,d\theta/(2\pi)\), and the corresponding normalized Haar integral is its coefficient norm squared. Since an actual maximizer exists, imposing this cap on finite moments remains valid when bounding the real pressure \(\sup E\).

This cap is an exact-equilibrium constraint. It has not been proved for arbitrary near-maximizing measures or for maximizers of \(E-\epsilon L\), whose transport equation has additional terms. It does not supply a numerical signed debit or settle the coefficient-window comparison. The full correlated source is retained throughout by taking \(a_m=\operatorname{Re}f_m\); no finite-mode replacement is made.

On the independently certified [four-phase box](phase-box-signed-debit.md), the sharper curvature bound \(\mathcal A_1<185\) gives \(R^2<1481<39^2\), hence \(w<39\) and \(T_M\preceq39I\) for real equilibria. This does not change the optimizer restriction stated above.
