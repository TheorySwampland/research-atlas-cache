# Nonempty canonical energy band and complete real-pressure cap

Date: 2026-10-28 (Asia/Shanghai). On the full four-dimensional physical phase box of halfwidth \(10^{-6}\) around the exact canonical phase fixed in source batch 61, the real gauge-energy pressure satisfies uniformly
\[
\boxed{2.03<V(\omega)<2.083543.}
\tag{1}
\]
Both inequalities are certified. In particular the bands \(E\ge1.9\) and \(E\ge2\), used in the new signed transport-residual estimate, contain explicit smooth positive densities. The upper bound is global over all probability measures at this phase, including nonsymmetric measures. This is not an estimate from a finite-rank sample or a finite-density optimization.

The pressure in (1) concerns the real gauge total variation. Its lower bound is not a lower bound on the signed index or its coefficients. This note does not establish the gravitational comparison or cover the entire physical fugacity-phase torus.

## Exact source

Use the displayed decimals as exact rational phase inputs:
\[
\alpha=0.3209109977740863,\qquad
\beta_1=\beta_2=\beta_3=-1.6732632256093569,
\]
\[
p=e^{-1/17+i\alpha},\qquad x_j=x=e^{-1+i\beta},\qquad
q=x^3/p=e^{-50/17+i(3\beta-\alpha)}.
\tag{2}
\]
All modes remain physically balanced, and
\[
f_m=1-\frac{\prod_{j=1}^3(1-x_j^m)}{(1-p^m)(1-q^m)}=A_m+ib_m.
\]
For circle moments \(z_m\), define
\[
E(\rho)=\sum_{m\ge1}\frac{A_m-1}{m}|z_m|^2,
\qquad V=\sup_\rho E(\rho).
\tag{3}
\]
The full negative Haar series is retained, with value \(-\infty\) at infinite logarithmic energy. The center phases in (2) are unchanged from the pinned source certificate. For the box theorem, \(\alpha\) and the three \(\beta_j\) vary independently by at most \(10^{-6}\), while the phase of \(q\) remains their physical combination \(\sum_j\beta_j-\alpha\). The three electric phases are not constrained to remain equal inside the box.

## Finite positive witness

Relative to normalized circle Haar measure \(d\lambda=d\theta/(2\pi)\), take
\[
w_{12}(\theta)=\frac{|1+e^{i\theta}|^{24}}{\binom{24}{12}},
\qquad
z_m=\frac{\binom{24}{12+m}}{\binom{24}{12}}\quad(0\le m\le12),
\qquad z_m=0\quad(m>12).
\tag{4}
\]
This is a nonnegative smooth probability density. Its source and Haar energies are finite sums, so there is no discarded Fourier tail.

Outward rational interval arithmetic gives
\[
E(w_{12}\lambda)=2.0346287739301085\ldots>2.03.
\tag{5}
\]
Equation (5) is the center value, saved in `../output/canonical-center-certificate.json`. The main certificate records exact rational endpoints for the whole box:
\[
2.03459236084130<E_\omega(w_{12}\lambda)<2.03466518734024.
\tag{5a}
\]
It also encloses the complete new residual and force quantities. At the center they are
\[
R_1=-0.06346367905704947\ldots,\qquad
D_1=-1.7220977831717121\ldots,
\]
\[
L=\int v_\rho^2d\rho=22.265738848883398\ldots.
\tag{6}
\]
For this even finite density the force square is evaluated exactly by the finite expression
\[
L=2\sum_{m,n=1}^{12}b_mb_nz_mz_n
\bigl(z_{|m-n|}-z_{m+n}\bigr).
\tag{7}
\]
All physical source modes that can contribute to (7) are retained.
Throughout the four-phase box, the certificate gives \(R_1\in(-0.063481,-0.063447)\), \(D_1\in(-1.722116,-1.722079)\), and \(L\in(22.265279,22.266199)\). These intervals are consequences of the exact rational enclosures, not definitions of the source.

## Complete source inequalities

The same outward computation establishes, uniformly on the independent four-phase box,
\[
A_1<\frac{31}{8},\qquad
A_2<-\frac{23}{80},\qquad
A_m<\frac25\quad(m\ge3).
\tag{8}
\]
For the last statement, modes 3 through 256 are checked individually with exact rational bounds. Put \(P=e^{-1/17}\). Every elementary modulus in (2) is at most \(P\). Expanding the full numerator of \(f_m\) therefore gives the independent all-mode majorant
\[
|f_m|\le\frac{10P^m}{(1-P^m)^2}.
\tag{9}
\]
The right side is decreasing in \(m\); its outward upper bound at \(m=257\) is below \(2/5\). This proves the entire omitted tail in (8), without extrapolating the finite source scan.

The interval source implementation uses only Python integers and fractions. It encloses the center complex exponentials by a finite Taylor expansion and an explicit rational remainder. It then encloses every original Adams phase separately, with phase widths \(m10^{-6}\) for each electric source and for \(p^m\), and \(4m10^{-6}\) for the physically dependent \(q^m\). The electric factors are multiplied independently inside the full numerator. Thus the box includes all four original phase directions and does not accumulate an unsupported repeated-product phase error. Every certificate assertion is rational. Floating-point values in the JSON are labeled informational and are not used in a proof comparison.

## One-variable upper bound

Let \(r=|z_1|\). The exact constrained Haar-energy inequality from the source is
\[
\sum_{m\ge1}\frac{|z_m|^2}{m}\ge J(r),\qquad
J(r)=
\begin{cases}
r^2,&0\le r\le1/2,\\
\displaystyle\frac14-\frac12\log[2(1-r)],&1/2\le r<1.
\end{cases}
\tag{10}
\]
Using (8) before dropping any negative term yields
\[
E(\rho)\le\frac{139}{40}r^2
-\frac{11}{32}|z_2|^2
-\frac35J(r).
\tag{11}
\]
If \(r\le3/4\), the right side is at most
\(\frac{139}{40}\frac9{16}=\frac{1251}{640}<2.083543\).

For \(r\ge3/4\), rotate the measure so that its first moment is real. The elementary covariance inequality
\(\mathbb E\cos^2\theta\ge(\mathbb E\cos\theta)^2\)
gives \(\operatorname{Re}z_2\ge2r^2-1>0\). Thus \(|z_2|^2\ge(2r^2-1)^2\), and (11) is at most
\[
F(r)=\frac{139}{40}r^2
-\frac{11}{32}(2r^2-1)^2
-\frac3{20}+\frac3{10}\log[2(1-r)].
\tag{12}
\]
The function is strictly concave throughout \([3/4,1)\):
\[
F''(r)=\frac{97}{10}-\frac{33}{2}r^2
-\frac{3}{10(1-r)^2}
\le\frac{97}{10}-\frac{33}{2}\frac9{16}-\frac{48}{10}<0.
\tag{13}
\]
Choose the rational tangent point \(r_0=584/625\). Its derivative is an explicitly computed positive rational number, so its tangent is largest at the right endpoint:
\[
F(r)\le F(r_0)+F'(r_0)(r-r_0)
\le F(r_0)+F'(r_0)(1-r_0).
\]
The logarithm in the last expression is bounded with the rational atanh series and its complete geometric remainder. The outward certificate gives
\[
F(r_0)+F'(r_0)(1-r_0)
=2.083542789174925\ldots<\frac{2083543}{1000000}=2.083543.
\tag{14}
\]
This covers every finite-energy probability measure. Infinite-energy measures cannot increase the supremum. Equations (5) and (14) prove (1).

## Diagnostic for the choice of force projection

The bounded floating exploration is saved in [the diagnostic directory](../explore/force-projection/README.md), including its scripts and recorded outputs. The exploratory family is parameterized by nonnegative mixtures of finite degree-96 Fejer densities. Optimizer outputs satisfy constraints only to floating tolerance, and their feasibility has not been interval-certified. The complete physical source is used through every mode surviving that density cutoff.

The first exploration minimizes only
\[
\frac{|R_1|^2}{8(1+\mathcal A_1)}
+10^{-4}\frac{|D_1|^2}{1-|z_1|^2}
\]
under fixed lower energy constraints. At the band \(E\ge0.306827\), a located feasible trial has objective about \(8.69\times10^{-6}\), but its actual force square is approximately \(2.73475\). Four real sine probes already capture a lower projection value about \(2.54198\). The low first-mode projection therefore misses most of the force at this trial.

A second bounded run minimizes the actual finite-density force square together with the real residual penalty. At the same band it locates a trial debit about \(1.9965\times10^{-4}\), with actual force square about \(1.99649\), of which four sine probes capture about \(1.72365\). These are feasible upper values for a minimization, not certified lower bounds. No conclusion about the true minimizers follows.

The sine-projection Gram matrix for an even trial is
\[
S_{jk}=\frac{z_{|j-k|}-z_{j+k}}2,
\quad 1\le j,k\le4,
\qquad L\ge D^{\mathsf T}S^{-1}D
\]
when the displayed matrix is invertible. Its use here is diagnostic; the general centered complex Gram formulation remains the appropriate complete source certificate for arbitrary measures.

The search imposing \(R_1=D_1=0\) did not locate a positive-energy trial. Some initializations converge near zero energy, and others to a negative-energy branch. This is recorded as an unsuccessful search, not a theorem excluding such a measure. The exact high-band certificate uses the separate analytic weighted-tail argument, not this optimizer outcome.

## Source and verification

The exact phase comes from source `one-nome-global-curvature-certificate-61.json`, blob `5b359e28d67e317b9c7b4c3345e51a81b95ce2e2`, at commit `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. The sharp constrained Haar inequality (10) is the inherited exact circle-energy result quoted in `one-nome-adaptive-signed-cycle-58.md`, equation (35), blob `35acae0998212aad2dadde8218808390ef80d420`. The positive witness, full canonical real-pressure cap, and numerical comparison of force projections are new calculations in this note.

The exact computation is `../script/phase_box_pressure_certificate.py`, with `../output/phase-box-pressure-certificate.json` preserving its box enclosures and `../output/canonical-center-certificate.json` preserving the zero-width specialization. It shares the standard-library `interval_source.py` implementation with the weighted-tail certificate. The present proof does not overcome the source's global-curvature obstruction or convert the real-pressure interval into a signed-index lower bound. Its role is to establish that the new high-energy cancellation bands are substantial and to supply the certified uniform cap \(U=2083543/1000000\) for their signed variational inequality.

The same exact tangent enclosure also proves the sharper rational cap \(V<208354279/100000000=2.083542790\). Combined with [the signed decrement](phase-box-signed-debit.md), it gives the complete-box signed upper rate strictly below \(2.083542788\). This is sharper than the certified real-pressure cap and still far above the gravitational comparison.
