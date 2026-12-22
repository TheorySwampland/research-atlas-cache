# Explicit uniform gap for the signed index

Date: 2026-10-28 (Asia/Shanghai). The source's batch 58 proved a strict signed pressure improvement on the entire deep exceptional physical phase set by a compactness argument, leaving its positive constant unspecified. This note supplies a fully explicit constant and finite-rank bound. The constant is extremely small; this result does not reach the gravitational comparison.

## Physical setting and result

Fix the original physical moduli
\[
P=e^{-1/17},\quad Q=e^{-50/17},\quad X=e^{-1},
\]
\[
p=Pe^{i\alpha},\quad x_j=Xe^{i\beta_j},\quad
q=Qe^{i(\beta_1+\beta_2+\beta_3-\alpha)}.
\]
All four original phases are independent. Retain the complete source and original SU normalization:
\[
f_m=1-\frac{\prod_{j=1}^3(1-x_j^m)}{(1-p^m)(1-q^m)}=A_m+ib_m,
\quad
\mathcal C=\exp\sum_{m\ge1}\frac{f_m}{m},
\]
\[
\mathcal I_N=\mathcal C^{-1}\mathbb E_{U(N)}
\exp\sum_{m\ge1}\frac{f_m}{m}|\operatorname{Tr}U^m|^2.
\tag{1}
\]
The center-invariant expression (1) is the original SU index, not a version with its scalar removed.

For a genuine circle probability measure with moments \(z_m\), define
\[
E_\omega(\rho)=\sum_{m\ge1}\frac{A_m-1}{m}|z_m|^2,
\qquad V(\omega)=\sup_\rho E_\omega(\rho),
\]
\[
v_{\omega,\rho}(\theta)=-2\sum_{m\ge1}b_m
\operatorname{Im}(e^{im\theta}\overline{z_m}),
\qquad L_\omega(\rho)=\int v_{\omega,\rho}^2d\rho.
\tag{2}
\]
The complete negative Haar series is retained, giving \(E=-\infty\) at infinite logarithmic energy. Let
\[
\mathcal K=\{\omega:A_1\ge11/8\},\qquad
\epsilon_* =\exp[-25000e^{100}],\qquad
d_* =\exp[-50000e^{100}]=\epsilon_*^2.
\tag{3}
\]
Then, simultaneously for every \(\omega\in\mathcal K\) and every integer \(N\ge2\),
\[
\boxed{
|\mathcal I_N(\omega)|
\le |\mathcal C(\omega)|^{-1}
\exp\{N^2[V(\omega)-d_*]+330N\}
\le\exp\{N^2[V(\omega)-d_*]+330N+193\}.
}
\tag{4}
\]
This is an upper bound on the actual signed integral, with a specified improvement relative to its real total-variation pressure. It is not a coefficient lower bound and does not assert that \(V-d_*\) is below the source's gravitational canonical target.

## Inherited full-source input

Write \(r=19/20\). The source's [uniform first-mode separation](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/one-nome-uniform-first-mode-ray-and-pressure-57.md) and [complete bath estimate](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/one-nome-full-bath-pressure-strip-57.md) give
\[
|f_1|<57,\qquad |b_1|>1/20\quad(\omega\in\mathcal K),
\]
\[
|f_m|\le15r^m,\qquad A_m<14/15\quad(m\ge2).
\tag{5}
\]
These are bounds for the correlated original source with all four physical phases free. This note uses their proved inequalities, not sampled phase data.

The existing [admissible signed cycle](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/one-nome-adaptive-signed-cycle-58.md), equations (16)--(26), supplies
\[
|\mathcal I_N|\le|\mathcal C|^{-1}
\exp\{N^2[\sup_\rho(E-\epsilon L)+\epsilon^2C(\epsilon)]
+NK_\epsilon\},
\tag{6}
\]
provided \(2\epsilon B_0<1/17\), where
\[
B_0=2\sum_m|b_m|,\quad B_1=2\sum_m m|b_m|,
\quad A_{\rm tilt}(\epsilon)=\sum_m m|f_m|e^{2m\epsilon B_0},
\]
\[
C(\epsilon)=\tfrac12B_1^2
\left[\frac{\sinh(\epsilon B_0)}{\epsilon B_0}\right]^2
+2B_0^2A_{\rm tilt}(\epsilon),
\]
\[
K_\epsilon=\tfrac32+D_++4\epsilon B_0B_1+2\epsilon^2B_1^2,
\qquad D_+=\sum_m\max(A_m,0).
\tag{7}
\]
Thus the homology class, vector collision treatment, full scalar, and finite-rank Jacobian are inherited from an actual contour theorem. The new work estimates its complete variational term uniformly.

## Quantitative force bound on every high-energy measure

Put \(t=A_1-1\ge3/8\). Since every higher real coefficient in (2) is negative,
\[
E_\omega(\rho)\le t|z_1|^2.
\]
On the band \(E_\omega(\rho)\ge t/8\), this gives \(|z_1|\ge1/\sqrt8\). The first Laurent coefficient of the holomorphic force
\[
v_{\omega,\rho}(z)=i\sum_{m\ge1}b_m
(z^m\overline{z_m}-z^{-m}z_m)
\]
has modulus \(|b_1z_1|>1/60\).

The full logarithmic energy of such a measure satisfies
\[
\mathcal H(\rho)=\sum_m\frac{|z_m|^2}{m}
\le\sum_m\frac{|A_m|}{m}
\le57+\frac{15r^2}{2(1-r)}
=\frac{1539}{8}<193.
\tag{8}
\]
Choose the annulus half-width \(h=1/20\). The elementary inequality
\(e^h<(1+h/2)/(1-h/2)=41/39\) implies
\[
re^h<\frac{779}{780}<1.
\]
Normal convergence therefore holds on a neighborhood of the closed annulus, and
\[
\sup_{e^{-h}\le|z|\le e^h}|v_{\omega,\rho}(z)|
\le2\left[57\frac{41}{39}
+15\frac{(779/780)^2}{1-779/780}\right]<25000.
\tag{9}
\]
Every mode of the force is included in (9).

Apply [the Green-capacity force lemma](green-capacity-force-bound.md) with
\[
S=193,\quad B=25000,\quad c=1/60,\quad h=1/20.
\]
Since \(\pi^2<10\) and \(\log(2\cosh h)<1\), its harmonic-measure lower bound is
\[
\Theta>\frac{e^{-100}}{388}.
\]
Set
\[
\eta=\exp[-12000e^{100}],\qquad
\ell_*=\frac12\exp[-24000e^{100}].
\tag{10}
\]
The sufficient condition holds with room to spare:
\[
\Theta\log(B/\eta)>\frac{12000}{388}>30
>\log(1500000)=\log(B/c).
\]
Consequently
\[
\boxed{E_\omega(\rho)\ge t/8\quad\Longrightarrow\quad
L_\omega(\rho)>\ell_*\qquad(\omega\in\mathcal K).}
\tag{11}
\]
The statement covers every high-energy measure, including singular continuous ones. It does not use a compactness-selected neighborhood of the maximizing-measure graph.

## Full contour remainder

Geometric sums in (5) give
\[
B_0<656,\qquad B_1<11486,\qquad D_+<1311/4.
\tag{12}
\]
If \(2\epsilon B_0\le1/40\), then \(e^{1/40}<81/79\) and
\(re^{1/40}<1539/1580\). Thus
\[
A_{\rm tilt}(\epsilon)
<57\frac{81}{79}
+15\frac{1539\cdot1580}{41^2}<22000.
\]
Also \(\sinh x/x\le\cosh x<2\) for \(0\le x\le1/80\), and therefore
\[
C(\epsilon)<2(11486)^2+2(656)^2(22000)
<C_0:=2\times10^{10}.
\tag{13}
\]
The chosen \(\epsilon_*\) is smaller than \(10^{-12}\), so all the strip conditions hold and (7), (12) give \(K_{\epsilon_*}<330\).

On the high-energy band, (11) gives
\[
E-\epsilon_*L+\epsilon_*^2C(\epsilon_*)
<V-\epsilon_*\ell_*+C_0\epsilon_*^2
\le V-d_*.
\tag{14}
\]
Indeed, \(d_*=\epsilon_*^2\) and
\[
\frac{\epsilon_*\ell_*}{\epsilon_*^2}
=\frac12\exp(1000e^{100})>C_0+1.
\]
On the complementary band, the genuine density \((1+\cos\theta)/(2\pi)\) has energy \(t/4\), so \(V\ge t/4\) and
\[
E<t/8\le V-3/64.
\]
Since \((C_0+1)\epsilon_*^2<3/64\), (14) also holds on this band. Substitution in (6) proves the first inequality in (4). Finally (8)'s source sum bounds \(|\mathcal C|^{-1}<e^{193}\), proving the second.

## Verification and meaning

[uniform_signed_gap_certificate.py](../script/uniform_signed_gap_certificate.py) checks the new rational comparisons, geometric sums, and the finite positive exponential-series inequalities used for the nested-exponential constants. Its [output](../output/uniform-signed-gap-certificate.json) keeps \(\epsilon_*\), \(\ell_*\), and \(d_*\) as exact symbolic expressions. It neither underflows them to zero nor tries to print an infeasible decimal expansion. The Green-capacity and contour arguments remain analytical proof steps, stated in full above and in the linked lemma.

The result fills the unspecified positive constant in source batch 58. Its extreme size reflects the conservative propagation estimate across a thin annulus and is not a numerically useful route to the gravitational threshold. A separate [phase-box residual certificate](phase-box-signed-debit.md) gives the much larger certified decrement \(2\times10^{-9}\) on a specified four-dimensional phase box. Neither result controls the full canonical pressure at the target value or solves the original coefficient-window entropy problem.
