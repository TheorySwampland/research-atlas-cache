# Quantitative force coercivity from annular Green capacity

Date: 2026-10-28 (Asia/Shanghai). This note proves an annular-capacity bound for the full analytic force. It gives a fully explicit positive force lower bound for every measure in a bounded logarithmic-energy class. Neither a density bound nor real stationarity is needed. The complete analytic force is retained; there is no Fourier-tail deletion.

## General lemma

Let \(\rho\) be a probability measure on the unit circle with
\[
\mathcal H(\rho)=\sum_{m\ge1}\frac{|\widehat\rho_m|^2}{m}
=\iint-\log|z-w|\,d\rho(z)d\rho(w)\le S<\infty.
\tag{1}
\]
In particular \(\rho\) has no atoms. Let \(v\) be holomorphic on a neighborhood of the closed annulus
\[
\overline{\mathcal A_h}=\{e^{-h}\le|z|\le e^h\},\qquad h>0,
\]
with \(|v|\le B\) there and
\[
\max_{|z|=1}|v(z)|\ge c,\qquad 0<c<B.
\tag{2}
\]
For example, (2) follows if any Laurent coefficient of \(v\) on the unit circle has modulus at least \(c\). Define
\[
g_h=2\exp\left(-\frac{\pi^2}{2h}\right),\qquad
\Theta=\frac{g_h}{4[S+\log(2\cosh h)]}.
\tag{3}
\]
One has \(0<\Theta<1\): the numerator is less than two, while the denominator is at least \(4\log2>2\).

**Lemma.** If \(0<\eta<c\) and
\[
\Theta\log(B/\eta)>\log(B/c),
\tag{4}
\]
then
\[
\boxed{\int|v|^2\,d\rho>\frac{\eta^2}{2}.}
\tag{5}
\]
An unconditional explicit choice satisfying (4) is
\[
\eta=B(c/B)^{2/\Theta}.
\tag{6}
\]

## Green kernel normalization and bound

Use the positive Dirichlet Green kernel normalized to have local singularity \(-\log|z-w|\). For unit-circle points the annular kernel satisfies
\[
\boxed{
g_h\le G_{\mathcal A_h}(z,w)
\le\log\frac{2\cosh h}{|z-w|}.
}
\tag{7}
\]
The upper bound follows by domain monotonicity from the disk of radius \(R=e^h\), whose Green kernel is
\[
G_{D_R}(z,w)=\log\left|\frac{R^2-z\bar w}{R(z-w)}\right|.
\]
For \(|z|=|w|=1\), its numerator divided by \(R\) is at most \(R+R^{-1}=2\cosh h\).

For the lower bound, lift the annulus to the strip \(-h<\operatorname{Re}\zeta<h\). For two points on the central line separated by imaginary distance \(y\), its Green kernel is
\[
G_{\rm strip}(0,iy)=\log\coth\frac{\pi|y|}{4h}.
\]
This follows directly from the exponential conformal map to the upper half-plane and its reflection formula. The annular kernel is the positive, normally convergent sum over translates \(y+2\pi k\). Choose the representative \(|y|\le\pi\) and retain that one summand. Since
\[
\log\coth x
=\log\frac{1+e^{-2x}}{1-e^{-2x}}
\ge2e^{-2x},
\]
the lower bound in (7) follows, with precisely the normalization in (1). The diagonal value is positive infinity and causes no difficulty.

The upper kernel in (7) is nonnegative on the entire unit-circle square, since \(|z-w|\le2<2\cosh h\). This sign is needed when restricting a measure to a sublevel set.

## Conditional energy and the capacitary potential

Suppose, toward contradiction, that the left side of (5) is at most \(\eta^2/2\). The compact sublevel set
\[
E=\{z\in\mathbb T:|v(z)|\le\eta\}
\]
has \(\rho(E)\ge1/2\). Normalize the restriction to a probability measure \(\nu=\rho|_E/\rho(E)\). Using (7), nonnegativity of its upper kernel, and (1),
\[
\begin{aligned}
I_{\mathcal A_h}(\nu)
&=\iint G_{\mathcal A_h}(z,w)d\nu(z)d\nu(w)\\
&\le\rho(E)^{-2}\iint_{E\times E}
\left[\log(2\cosh h)-\log|z-w|\right]d\rho(z)d\rho(w)\\
&\le4[S+\log(2\cosh h)].
\end{aligned}
\tag{8}
\]
Thus \(E\) has positive Green capacity. Let \(\mu_E\) be its unit Green equilibrium measure, and let
\[
I_E=\iint G_{\mathcal A_h}\,d\mu_Ed\mu_E
\le I_{\mathcal A_h}(\nu),\qquad
h_E(z)=\frac1{I_E}\int G_{\mathcal A_h}(z,w)d\mu_E(w).
\]
The standard equilibrium theorem identifies \(h_E\) with the condenser potential: it is harmonic on \(\mathcal A_h\setminus E\), zero on the annular boundary, and one quasi-everywhere on \(E\). The lower kernel bound gives, at every unit-circle point,
\[
h_E(z)\ge\frac{g_h}{I_E}
\ge\frac{g_h}{I_{\mathcal A_h}(\nu)}\ge\Theta.
\tag{9}
\]
Both inequality directions in (9) are essential: a smaller minimizing energy produces a larger normalized potential.

The capacity-zero boundary exceptions do not invalidate the extended maximum principle for the bounded-above subharmonic function used below. In the physical application one can avoid them altogether: the force is real analytic and nonconstant on the unit circle, so \(E\) is a finite union of closed arcs and isolated points. The isolated points have zero \(\rho\)-mass by (1) and can be discarded. The remaining slit boundary is regular for the Dirichlet problem. The same observation applies to a general analytic \(v\) unless \(|v|\) is constant on the unit circle, in which case \(E\) is empty because \(\eta<c\), contradicting \(\rho(E)\ge1/2\) immediately.

## Two constants and the contradiction

On \(\mathcal A_h\setminus E\), compare the bounded-above subharmonic function \(\log|v|\) with the harmonic function
\[
\log B-h_E\log(B/\eta).
\]
Its boundary values dominate \(\log|v|\): they are \(\log B\) on the two annular circles and \(\log\eta\) on \(E\). The maximum principle yields
\[
\log|v(z)|\le\log B-h_E(z)\log(B/\eta).
\]
At a unit-circle point outside \(E\), use (9). On \(E\), the same resulting bound follows directly from \(|v|\le\eta\) and \(\Theta<1\). Thus
\[
\max_{|z|=1}|v(z)|
\le B\exp[-\Theta\log(B/\eta)]<c,
\]
contradicting (2). This proves (5).

## Use for the complete physical force

For the index force
\[
v_\rho(z)=i\sum_{m\ge1}b_m
\left(z^m\overline{z_m}-z^{-m}z_m\right),
\qquad b_m=\operatorname{Im}f_m,
\]
the Laurent coefficient of \(z\) is \(ib_1\overline{z_1}\). Its modulus supplies \(c\). The real-energy bound supplies \(S\), since
\[
E(\rho)=\sum_{m\ge1}\frac{\operatorname{Re}f_m}{m}|z_m|^2-\mathcal H(\rho).
\]
On an energy band \(E\ge a\ge0\), one may use
\[
S\le\sum_{m\ge1}\frac{|\operatorname{Re}f_m|}{m}-a.
\]
A uniform geometric source bound supplies \(B\) on any strict annulus within its analytic range. Every mode of the correlated source remains in this analytic norm and in the force itself. No equilibrium-density, transport-residual, or truncated-moment hypothesis is necessary for the lemma.

In the [uniform signed-gap theorem](uniform-signed-pressure-gap.md), the bounds
\[
h=1/20,\quad S<193,\quad B=25000,\quad c=1/60
\]
give
\[
\Theta>e^{-100}/388
\]
using \(\pi^2<10\) and \(\log(2\cosh(1/20))<1\). The choice
\[
\eta=\exp[-12000e^{100}]
\]
satisfies (4), since
\[
\Theta\log(B/\eta)>12000/388>30>
\log(1500000)=\log(B/c).
\]
Therefore the full physical force obeys the explicit bandwise bound
\[
L(\rho)>\frac12\exp[-24000e^{100}]
\]
whenever the stated physical energy and coefficient estimates hold. The linked theorem supplies those source bounds and the contour remainder comparison; this lemma alone is not a benchmark entropy estimate.

## Primary-source check

The standard Green equilibrium facts used here are recorded in S. Pouliasis, *Invariance of Green equilibrium measure on the domain*, [arXiv:1101.2873](https://arxiv.org/abs/1101.2873), introduction and §2: minimizing unit measure, Green energy, quasi-everywhere equilibrium boundary value, and the extended maximum principle. The logarithmic singularity normalization, disk formula, and harmonic-measure convention are also explicitly stated in M. Kourou, *On the spectral value of semigroups of holomorphic functions*, [arXiv:2011.04972](https://arxiv.org/abs/2011.04972), §§2.4 and 2.6. Both primary manuscripts were read for these facts. The annular lower bound, conditional-energy estimate, and force coercivity above are derived in this note rather than attributed to either paper.
