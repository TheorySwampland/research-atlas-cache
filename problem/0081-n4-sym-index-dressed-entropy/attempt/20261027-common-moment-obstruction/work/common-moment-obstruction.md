# A finite-moment obstruction for the balanced Haar envelope

Date: 2026-10-27 (Asia/Shanghai). Complete derivation with exact arithmetic certificate; separate independent review remains pending.

## Result

Let `J(t)` be the complete physical common-measure variational value defined in source batch 65, at source commit `fa83ee2114784bf15feb4deebdc192b9a7d71d37`. Then

\[
\inf_{0<t<1}\{-6\log t+J(t)\}>6.15327079
>\frac{\pi\sqrt{15}}2.
\]

This is a rigorous lower obstruction on an upper-bounding variational expression. It is not a lower bound on the signed index, and does not decide Physics Atlas #81. It proves that even exact optimization of the balanced common-moment hierarchy cannot settle the benchmark `(5,3,3,0)` by producing its conjectured entropy or an upper rate below it.

## One physical measure

Use the positive probability measure

\[
d\rho(\phi)=\frac{|1+e^{i\phi}|^8}{140\pi}\,d\phi.
\]

The binomial theorem gives

\[
z_m=\widehat\rho_m=\frac{\binom8{4-m}}{70}
\quad(0\le m\le4),\qquad z_m=0\quad(m>4).
\]

Thus `(z1,z2,z3,z4)=(4/5,2/5,4/35,1/70)`. These are the moments of one fixed positive measure, so every Toeplitz PSD constraint is satisfied. Every mode after the fourth vanishes exactly, including the negative scalar tail.

For `0<t<1`, choose the original balanced physical fugacities

\[
r=\frac{1-it}{1+it},\qquad
x=r^2,\quad u=v=-it,\quad p=q=itr.
\]

They obey `|x|=1`, `|u|=|v|=|p|=|q|=t`, and `pq=xuv`. Every Adams mode is obtained from the same four physical phases. Put

\[
a_m(t)=\operatorname{Re}\left[-\frac{(1-x^m)(1-u^m)^2}{(1-p^m)^2}\right].
\]

The exact feasible energy is

\[
E(t)=\frac{16}{25}a_1+\frac{2}{25}a_2
+\frac{16}{3675}a_3+\frac1{19600}a_4,
\qquad J(t)\ge E(t).
\]

## Rational expression

Write `s=t²` and

\[
H_2=1+6s+s^2,\quad H_3=1+5s+24s^2+5s^3+s^4,
\quad H_4=1+14s^2+s^4.
\]

Direct rational algebra gives

\[
a_1=\frac{8s}{(1-s)^2},\qquad
a_2=\frac{-32s(1+s)^3}{(1-s)H_2^2},
\]

\[
a_3=\frac{P_3}{(1-s)^2H_3^2},\qquad
a_4=\frac{P_4}{H_2^2H_4^2},
\]

where the coefficients in ascending powers of `s` are

```text
P3 = [0,-72,288,152,-944,-336,-608,632,-336,72]
P4 = [0,-128,1280,-1920,-6656,-1792,0,1792,6656,1920,-1280,128]
```

The exact polynomial arithmetic in [the certificate](../script/certificate.py) verifies these expressions directly from the fugacity formula, without symbolic or numerical dependencies. The common denominator of `R(s)=E(sqrt(s))` is

\[
D(s)=(1-s)^2H_2^2H_3^2H_4^2.
\]

Its numerator `N(s)` is stored in [the certificate output](../output/certificate.json) and has strictly positive coefficients in every nonconstant degree, with zero constant coefficient.

## Unique global minimum

Set `F(s)=-3log(s)+R(s)`. Its derivative is exactly

\[
F'(s)=-\frac{P(s)}{1225s(1-s)^3H_2^3H_3^3H_4^3},
\]

with the following ascending coefficient list for `P`:

```text
[3675,107506,1574798,15859495,117340630,670087096,
2854788401,8096348468,3192319407,-127380181993,
-954604336416,-4484428441023,-16179597459380,
-46096975378358,-107183913030057,-190435534914726,
-270713251341857,-227727491994847,-171312749058906,
-102026994701911,-52879909833546,-23266827430220,
-8933602611777,-2977990638304,-868924570903,
-221094473903,-49029146932,-9378563377,-1536033464,
-210043606,-23426855,-2000782,-120050,-3675]
```

There is exactly one coefficient sign change. Descartes' rule gives exactly one positive root, since `P(0)>0` while `P(1)=-1226436501307392<0`. Call it `s*`. The derivative denominator is positive on `(0,1)`, so `F` decreases before `s*` and increases after it. Therefore `s*` is the unique global minimizer.

Exact rational substitution brackets it by

\[
a=\frac{2290655170101747}{10^{16}}<s_*<
b=\frac{2290655170101748}{10^{16}},
\qquad P(a)>0>P(b).
\]

The central decimal descriptions are `s*=0.22906551701017472...`, `t*=0.47860789484731103...`, and `F(s*)=6.153270791320769...`. These decimals are descriptive; the proof uses the rational comparison below.

## Rational lower certificate

The positivity of the coefficients of `N` and of the three `H` polynomials gives

\[
R(s_*)\ge
\frac{N(a)}{(1-a)^2H_2(b)^2H_3(b)^2H_4(b)^2}.
\]

Put `z=(1-b)/(1+b)`. The positive power series for the logarithm gives

\[
-3\log s_*\ge-3\log b
\ge6\sum_{k=0}^{95}\frac{z^{2k+1}}{2k+1}.
\]

Consequently the sum of these two explicit rational expressions is a lower bound for the global minimum. Exact integer comparison proves that it exceeds `615327079/100000000 = 6.15327079`. Its floating display is approximately `6.153270791320764`.

The certificate also encloses the gravitational comparison using Machin's identity and exact alternating-series bounds for arctangents, together with a rational square-root bracket. It proves

\[
6.083668013960417845<\frac{\pi\sqrt{15}}2<6.083668013960417847,
\]

while the unique minimum lies in the outward interval

\[
6.153270791320763295<F(s_*)<6.153270791320773699.
\]

The gap therefore exceeds `0.06960`. Decimal endpoints in these displayed intervals are exact outward bounds, not floating evaluations.

## Meaning and limitation

Every finite certified upper hierarchy value satisfies `U_M(t)≥J(t)≥E(t)`. Thus neither increasing the common moment order nor refining a rigorous phase-and-moment grid can drive this balanced-radius bound to the benchmark prediction. The obstruction already comes from a degree-four positive trigonometric density and is independent of discretization, source-tail loss, or separately chosen Adams phases.

The original coefficient-window transfer remains valid. It supplies an upper bound on the signed coefficients; the inequality proved here is a lower bound on its right-hand side. The exact signed index may still have the predicted entropy through cancellation. The companion [radial symmetry theorem](radial-symmetry.md) also excludes all independent transverse radii and all choices of a single electric scalar boundary at the benchmark. The [total-variation theorem](total-variation-pressure.md) identifies this energy with the exact pressure of the corresponding modulus integral. Signed integration, deformed eigenvalue contours, and coefficient methods that preserve phase information remain possible. No conclusion about their success is asserted.

## Source

The physical phase family is inherited from [the batch-64 obstruction](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-haar-envelope-obstruction-64.md). The functional and original-window upper transfer are inherited from [the batch-65 hierarchy](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-common-moment-hierarchy-65.md). The finite positive density, complete four-mode rational energy, one-sign-change minimum proof, and exact global certificate are new to this attempt. The benchmark geometry is the source's [global one-charge plateau](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/geometry.md).

