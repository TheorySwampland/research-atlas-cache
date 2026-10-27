# Uniform finite-rank obstruction for arbitrarily moving radii

## Result

The earlier fixed-radius obstruction extends uniformly to every sequence of interior radii in the symmetric two-radius family, with no restriction on the rate of approach to a convergence boundary. In particular, exponentially or superexponentially small boundary distances do not evade it.

Let `V_N(s,t)` be the exact full SU(N) gauge-integrand total variation at the physical phase family

\[
c(s)=\frac{1-is}{1+is},\quad
u=v=-it,\quad p=q=is\,c(s),\quad
x=(s/t)^2c(s)^2,\qquad0<s<t<1.
\]

For `A≥4`, put

\[
C_A(s,t)=-2A\log s+(2A-6)\log t.
\]

Then, for every integer `N≥116` and every `0<s<t<1`,

\[
\boxed{
C_A(s,t)+\frac{\log V_N(s,t)}{N^2}
\ge
\left(1-\frac{116}{N}\right)6.15327079
-\frac{118+\log N}{N}.}
\tag{1}
\]

Consequently the left side exceeds `6.11` for every `N≥20000`, uniformly in the radii. Its `liminf`, even after taking an infimum over moving radii separately at each rank, is at least `6.15327079>pi sqrt(15)/2`.

This is a lower bound on a total-variation Cauchy estimator. It gives no lower bound on the signed index or its coefficients. The extension to completely arbitrary physical radii follows from the exact finite-rank log-convexity and symmetry theorem in [finite-rank-total-variation.md](finite-rank-total-variation.md). The phase-averaged form and an explicit open charge neighborhood are proved in [adaptive-radius-window-obstruction.md](adaptive-radius-window-obstruction.md).

## Exact SU Jensen identity

Let `lambda(dphi)=dphi/(2pi)` and use the fixed positive trigonometric-polynomial density

\[
w(\phi)=\frac{|1+e^{i\phi}|^8}{70},
\qquad \int w\,d\lambda=1.
\]

Its moments are `(4/5,2/5,4/35,1/70)` through degree four and vanish thereafter. Write `w_m=|rhohat_m|²`, so

\[
(w_1,w_2,w_3,w_4)
=\left(\frac{16}{25},\frac4{25},\frac{16}{1225},\frac1{4900}\right).
\]

Set

\[
E(s,t)=\sum_{m=1}^4\frac{w_m}{m}(\operatorname{Re}f_m-1),
\qquad H(s,t)=\operatorname{Re}\sum_{m\ge1}\frac{f_m}{m}.
\]

The complete SU total variation is

\[
V_N=\frac1{N!}\int |\Delta(z)|^2
\exp\left[\sum_{m\ge1}\frac{\operatorname{Re}f_m}{m}
(|p_m(z)|^2-1)\right]d\lambda^N.
\]

The original integrand is center-invariant, so the U(N) Weyl representation of the full SU expression is exact. The `−1` subtraction has been retained.

The change from `lambda^N` to the product law `w^{otimes N}lambda^N` and Jensen's inequality give exactly

\[
\boxed{\log V_N\ge
N(N-1)E+(N-1)H-\log N!-N\mathcal H(w),}
\tag{2}
\]

where `mathcal H(w)=int w log w dlambda`. This follows from

\[
\mathbb E|p_m|^2=N+N(N-1)w_m,
\qquad
\mathbb E\log|\Delta|^2=-N(N-1)\sum_{m=1}^4w_m/m.
\]

Every series is absolutely convergent at each strictly interior radius, even when that radius depends on `N`. No uniform interchange of an infinite series with a limiting radius is used. Also

\[
0\le\mathcal H(w)\le\log\|w\|_\infty
=\log(256/70)<2.
\tag{3}
\]

## Uniform one-body estimate

The potential difficulty in (2) is the complete rank-one plethystic term `H`, whose size need not be bounded as the radii approach the boundary. It suffices to control its negative part by the already retained finite-moment energy.

Write, mode by mode,

\[
f=x+2u-u^2+d,
\]

\[
d=-2xu+xu^2
-(1-x)(1-u)^2\big[(1-p)^{-2}-1\big].
\tag{4}
\]

The relations `|xu|=s²/t≤s`, `xu²=p²`, `|p|=s`, and `|x|≤1` imply

\[
|d_m|\le3s^m+\frac{16s^m}{(1-s^m)^2}.
\tag{5}
\]

For the last term, use the power-series estimate

\[
|(1-p^m)^{-2}-1|
\le(1-s^m)^{-2}-1
\le\frac{2s^m}{(1-s^m)^2},
\]

together with `|1-x^m|≤2` and `|1-u^m|²≤4`.

The potentially slowly convergent bare `u` terms cancel exactly in their real plethystic logarithm:

\[
\operatorname{Re}\sum_{m\ge1}\frac{2u^m-u^{2m}}m
=\log|1-u^2|-2\log|1-u|=0,
\qquad u=-it.
\tag{6}
\]

The scalar term contributes `−log|1−x|≥−log2`. AM–GM gives

\[
1-s^m=(1-s)\sum_{j=0}^{m-1}s^j
\ge m(1-s)s^{(m-1)/2},
\]

and hence

\[
\sum_{m\ge1}\frac{s^m}{m(1-s^m)^2}
\le\frac{s\zeta(3)}{(1-s)^2}.
\]

Using `−log(1−s)≤s/(1−s)`, and the elementary bound `zeta(3)<5/4`, (4)–(6) prove the fully uniform estimate

\[
\boxed{H(s,t)\ge-\log2-\frac{23s}{(1-s)^2}.}
\tag{7}
\]

The zeta bound follows, for example, by separating `m=1,2` and comparing the remaining sum with `int_2^infty x^(−3)dx=1/8`.

## Absorb the one-body loss into the finite-moment energy

Let `a_m=Re(f_m−1)`. The complete first-mode expression is

\[
a_1(s,t)=
\frac{4s(t+s^2/t)-(1-s^2)(1-s^2/t^2)(1-t^2)}{(1-s^2)^2}.
\]

It gives the exact identity

\[
2+t\partial_ta_1
=\frac{2(t^2-s^2)}{(1-s^2)^2}
\left[\frac{2s}{t}+(1-s^2)(1+t^{-2})\right]\ge0.
\]

Therefore

\[
a_1(s,t)\ge\frac{8s^2}{(1-s^2)^2}-2\log(t/s)
\ge\frac{8s^2}{(1-s^2)^2}+2\log s.
\tag{8}
\]

For `m=2,3,4`, a deliberately coarse complete-source estimate is enough:

\[
a_m\ge-\frac8{(1-s^m)^2}.
\]

For `s≥1/2`, combine these inequalities with AM–GM to obtain

\[
E(s,t)\ge\frac{1}{(1-s)^2}
\left[\frac{128}{225}-\frac8{25}
-\frac{512}{33075}-\frac1{4900}\right]
+\frac{32}{25}\log s.
\]

The bracket is exactly `30853/132300>1/5`. Since `(32/25)log2<1`,

\[
\boxed{E(s,t)\ge\frac1{5(1-s)^2}-1,
\qquad s\ge\frac12.}
\tag{9}
\]

Write `E_+=max(E,0)`. Equations (7)–(9) give

\[
\boxed{H(s,t)\ge-116-115E_+(s,t),
\qquad0<s<t<1.}
\tag{10}
\]

Indeed, for `s≥1/2`, `(1−s)^(−2)≤5(E_++1)`; for `s<1/2`, `s/(1−s)²≤2`, so (7) is already greater than `−47`. This proof allows arbitrarily large positive `E` and arbitrarily large negative `H`; their magnitudes are compared directly instead of being incorrectly treated as uniform lower-order terms.

## Uniform conclusion

The previously proved exact Bernstein derivative certificate and scalar-boundary certificate give

\[
F_A=C_A+E\ge6.15327079,
\qquad A\ge4,\quad0<s<t<1.
\tag{11}
\]

Also

\[
C_A=-6\log s+(2A-6)\log(t/s)\ge0.
\]

Thus `E≤F_A` and `E_+≤F_A`. Divide (2) by `N²`, add `C_A`, and apply (3), (10), and `logN!≤NlogN`. The nonconstant terms satisfy

\[
\begin{aligned}
C_A+(1-N^{-1})E
-\frac{115(N-1)}{N^2}E_+
&=F_A-\frac EN-\frac{115(N-1)}{N^2}E_+\\
&\ge\left(1-\frac{116}{N}\right)F_A.
\end{aligned}
\]

For `N≥116`, (11) yields (1). This is a finite-rank inequality valid at every permitted radius, so arbitrary radius sequences and their rankwise infima are covered without exchanging an infimum with a limit.

For the explicit finite-rank separation, at `N=20000` use `log20000<10` to get

\[
6.15327079-\frac{116(6.15327079)+128}{20000}>6.11.
\]

The error `(116(6.15327079)+118+logN)/N` decreases for `N≥20000`, so the same bound holds for every larger integer rank.

## Inheritance and scope

The only inherited non-elementary inputs are the already certified inequality `F_A≥6.15327079` and its two-variable radial derivative certificate. The product Jensen formula is used in its exact full-SU form. The new ingredient is the uniform plethystic bound (10), which closes the previously explicit rank-dependent-radius loophole for the symmetric radial family.

No signed noncancellation, coefficient lower bound, or entropy equality is claimed. Deforming the gauge contour, preserving phase cancellation during integration, and other coefficient-transfer operations remain outside this obstruction.

The new rational constants and rank threshold are checked by [uniform_radius_certificate.py](../script/uniform_radius_certificate.py), with its saved [output](../output/uniform-radius-certificate.json). The inherited floor is supplied by [common-moment-obstruction.md](common-moment-obstruction.md) and [interior-radius-obstruction.md](interior-radius-obstruction.md).
