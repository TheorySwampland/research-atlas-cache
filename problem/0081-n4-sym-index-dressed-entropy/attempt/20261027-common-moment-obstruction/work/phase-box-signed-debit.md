# A certified cancellation debit for the complete physical source

Date: 2026-10-28 (Asia/Shanghai).

## Result and phase domain

The first transport residual and the centered imaginary-force Gram constraint give a nonzero, explicitly evaluated debit for the complete original source. This closes the finite quantitative target left by the preceding transport-residual note on a four-dimensional phase neighborhood.

Keep the original one-nome moduli

\[
P=e^{-1/17},\quad Q=e^{-50/17},\quad X=e^{-1},
\qquad |p|=P,\quad |q|=Q,\quad |x_j|=X.
\]

Let the four independent physical phases range over the closed box

\[
|\alpha-0.3209109977740863|\le10^{-6},
\qquad
|\beta_j+1.6732632256093569|\le10^{-6},\quad j=1,2,3.
\tag{1}
\]

All displayed decimals are exact. Set `p=P exp(i alpha)`, `x_j=X exp(i beta_j)`, and `q=x_1x_2x_3/p`. The three electric phases are independent, and the dependent angular phase is their sum minus `alpha`.

At every phase in (1), put `A_m=Re f_m`, `b_m=Im f_m`,

\[
E(\rho)=\sum_{m\ge1}\frac{A_m-1}{m}|z_m|^2,
\qquad V=\sup_\rho E(\rho),\qquad
q(\rho)=V-E(\rho),
\]

and retain the complete imaginary-force square `L(rho)` from the transport note. The certified inequalities are

\[
\boxed{
E(\rho)\ge2
\ \Longrightarrow\
q(\rho)+\epsilon L(\rho)
\ge
\frac{9\epsilon/4}{16/3+16368\epsilon},
\qquad \epsilon>0.}
\tag{2}
\]

There is also a broader-band inequality,

\[
\boxed{
E(\rho)\ge19/10
\ \Longrightarrow\
q(\rho)+\epsilon L(\rho)
\ge
\frac{\epsilon/9}{88/15+16368\epsilon}.}
\tag{3}
\]

The [separate raised-cosine certificate](phase-box-real-pressure.md) supplies `V>2.03` throughout (1), so neither high-energy band is empty. Combining (2) with the source's actual adaptive contour bound at `epsilon=10^{-8}` gives the concrete signed-pressure improvement

\[
\boxed{
\limsup_{N\to\infty}N^{-2}\log|\mathcal I_N|
\le V-2\cdot10^{-9},}
\tag{4}
\]

for every physical phase in (1), with the same constant. This is a small but genuinely quantified full-source cancellation result. It does not reach the gravitational canonical comparison, which remains much lower. It supplies no coefficient lower bound or resolution of the dressed-entropy proposition.

The conclusion has an explicit finite-rank form, with the full SU factor retained:

\[
\boxed{
|\mathcal I_N(\omega)|
\le\exp\left\{N^2[V(\omega)-2\cdot10^{-9}]+187N+185\right\},
\qquad N\ge2,\quad\omega\text{ in (1)}.}
\tag{4a}
\]

## Telescope the correlated bath before bounding it

Use the exact residual expressions from the preceding note,

\[
R_1=z_1-\sum_{m\ge1}A_mC_{1,m},
\qquad D_1=\sum_{m\ge1}b_mC_{1,m},
\]

\[
C_{1,m}=z_m\overline{z_{m-1}}-\overline{z_m}z_{m+1},
\qquad z_0=1.
\]

Define `kappa_m=A_1 b_m-b_1 A_m`, so `kappa_1=0`. Absolute convergence of the complete source allows exact telescoping:

\[
Y:=b_1R_1+A_1D_1
=b_1z_1+\kappa_2\overline{z_1}z_2
+\sum_{m\ge2}(\kappa_{m+1}-\kappa_m)
\overline{z_m}z_{m+1}.
\tag{5}
\]

The differences in (5), rather than the absolute original coefficients `kappa_m`, are what make the energy-weighted bound useful. Every physical mode remains present and correlated. No first-mode replacement is made.

The interval certificate proves `A_m<1` for every `m≥2`. Set

\[
d_m=\frac{1-A_m}{m}>0,
\quad S=\sum_{m\ge2}d_m|z_m|^2,
\quad g=A_1-1.
\]

For finite-energy measures, `S=g|z_1|²-E` is finite. The complete weighted bath obeys

\[
\boxed{
\left|\sum_{m\ge2}(\kappa_{m+1}-\kappa_m)
\overline{z_m}z_{m+1}\right|\le12 S.}
\tag{6}
\]

## Exact weighted Schur certificate

Let `h_m>0` be the following fixed exact decimal weights for `m=2,...,40`, followed by `h_m=8` for every `m≥41`:

```text
4.335,7.397,5.543,4.660,5.066,5.229,5.353,5.537,
5.664,5.676,5.524,5.147,4.680,7.604,20.883,42.383,
54.700,46.512,24.669,8.215,10.389,14.770,17.844,
18.550,17.271,15.024,12.654,10.565,8.834,7.425,
6.562,7.167,9.031,11.319,13.228,13.773,12.583,
10.249,7.654
```

With the missing left term at `m=2` understood to be zero, the certificate proves

\[
\frac{|\kappa_m-\kappa_{m-1}|h_{m-1}
+|\kappa_{m+1}-\kappa_m|h_{m+1}}{2d_mh_m}<12
\qquad(m\ge2).
\tag{7}
\]

The first 255 rows, `2≤m≤256`, are evaluated with outward 120-bit dyadic intervals over the entire phase box. Their largest upper bound is approximately `11.20386118`, strictly below 12.

For all later rows, the weights are constant. The complete source bound

\[
|f_m|\le15P^m
\tag{8}
\]

gives, with `K_0=|A_1|+|b_1|`,

\[
\frac{|\kappa_m-\kappa_{m-1}|
+|\kappa_{m+1}-\kappa_m|}{2d_m}
\le\frac{15K_0\,mP^{m-1}(1+P)^2}{2(1-15P^m)}.
\tag{9}
\]

For `m≥257`, the numerator `mP^(m−1)` decreases and the denominator increases. Its value at 257 is certified below 12, which bounds every omitted row.

For self-containment, (8) is proved on this phase box rather than assumed. The exact letter numerator gives

\[
|f_m|\le
\frac{3X^m+3X^{2m}+P^m+Q^m+2(PQ)^m}
{(1-P^m)(1-Q^m)}
\le\frac{10P^m}{(1-P^m)^2},
\]

Since `X=P^17` and `Q=P^50`, dividing the first fraction by `P^m` and bounding every monotone term at `m=2` yields

\[
\frac{|f_m|}{P^m}
\le\frac{1+3P^{32}+3P^{66}+P^{98}+2P^{100}}
{(1-P^2)(1-P^{100})}<15,
\qquad m\ge2.
\]

The final strict rational-exponential inequality is enclosed by the certificate. For `m=1`, the box calculation gives `|f_1|≤|A_1|+|b_1|<8<15P`. The code additionally checks the finite head and the elementary tail bound `10/(1-P^257)²<15`. These estimates also prove `A_m<1` in the tail. No source mode is dropped.

Finally,

\[
2|z_m||z_{m+1}|
\le\frac{h_{m+1}}{h_m}|z_m|^2
+\frac{h_m}{h_{m+1}}|z_{m+1}|^2
\]

and (7) prove (6) after summing. The argument applies to arbitrary complex moment sequences with finite `S`; positivity of an eigenvalue measure is used in the next step.

## Toeplitz positivity closes the scalar lower bound

Use common eigenangle rotation to make `z_1=r≥0`. The elementary centered moment inequality

\[
|z_2-r^2|\le1-r^2
\]

gives `Re z_2≥2r²−1`. The interval certificate proves `b_1<0` and `kappa_2<0`. If `E≥a`, (5)–(6) imply

\[
\operatorname{Re}Y
\le b_1r+\kappa_2r(2r^2-1)+12(gr^2-a).
\tag{10}
\]

The cubic on the right increases throughout `0≤r≤1`. Indeed its derivative is

\[
6\kappa_2r^2+24gr+(b_1-\kappa_2)
\ge(6\kappa_2+24g)r+(b_1-\kappa_2)>0,
\]

where the final two coefficient inequalities are directly certified on (1). Hence

\[
\operatorname{Re}Y\le b_1+\kappa_2+12(g-a).
\]

The complete physical coefficients are enclosed near

\[
A_1\simeq3.8737623983,\quad b_1\simeq-3.2695079119,
\quad\kappa_2\simeq-8.7885658678.
\]

The exact box calculation proves

\[
E\ge19/10\Longrightarrow |Y|>1/3,
\qquad E\ge2\Longrightarrow |Y|>3/2.
\tag{11}
\]

The center-point margins are approximately `0.372925` and `1.572925`, respectively. The actual certificate uses the whole phase box and rational inequalities, not these center-point decimals.

## Convert the residual into a pressure debit

The exact source sums satisfy the certified bounds

\[
\mathcal A_1=\sum_{m\ge1}m|A_m|<185,
\qquad B_0=2\sum|b_m|<30,
\qquad B_1=2\sum m|b_m|<400.
\tag{12}
\]

The previous transport theorem gives

\[
q=V-E\ge\frac{|R_1|^2}{8(1+\mathcal A_1)}
\ge\frac{|R_1|^2}{8\cdot186}.
\]

The centered Gram bound gives `L≥|D_1|²/(1-r²)`. Finite logarithmic energy implies `r<1`. Since `Y=b_1R_1+A_1D_1`, weighted Cauchy--Schwarz yields

\[
q+\epsilon L
\ge\frac{\epsilon|Y|^2}
{A_1^2(1-r^2)+8\cdot186\,\epsilon b_1^2}.
\tag{13}
\]

From `E≥a` and `S≥0`, one has `r²≥a/g`. The box certificate also proves `A_1<4`, `g<3`, and `b_1²<11`. Therefore the denominator in (13) is at most

\[
16(1-a/3)+16368\epsilon.
\]

Together with (11), this proves (2)–(3). All real residuals, imaginary forces, source tails, and moment constraints refer to the same original physical measure and fugacity point.

## Full signed contour remainder

The source's adaptive contour theorem gives

\[
\limsup_NN^{-2}\log|\mathcal I_N|
\le\sup_\rho(E-\epsilon L)+\epsilon^2 C(\epsilon),
\]

\[
C(\epsilon)=\frac12B_1^2
\left[\frac{\sinh(\epsilon B_0)}{\epsilon B_0}\right]^2
+2B_0^2\sum_{m\ge1}m|f_m|e^{2m\epsilon B_0}.
\tag{14}
\]

For `0<epsilon≤10^(−6)`, the certified bounds (8), (12) imply

\[
P e^{2\epsilon B_0}<19/20,
\qquad
\sum m|f_m|e^{2m\epsilon B_0}
\le\frac{15(19/20)}{(1-19/20)^2}=5700.
\]

Also `sinh(u)/u≤e^u`, so the square of that factor is below 2. Thus

\[
C(\epsilon)
<160000+2\cdot30^2\cdot5700
=10420000<11000000.
\tag{15}
\]

The source's narrower Fourier-strip condition `2 epsilon B_0<1/17` also holds throughout this interval, so the actual contour theorem and its Taylor remainder are applicable.

At `epsilon=10^(−8)`, the debit in (2) is greater than `4*10^(−9)`, and

\[
\frac{9\epsilon/4}{16/3+16368\epsilon}
-11000000\epsilon^2
>3.1186205\cdot10^{-9}>2\cdot10^{-9}.
\tag{16}
\]

The separate finite-density certificate gives `V>2.03`. Accordingly the low-energy contribution `E<2` is below `V` by much more than (16), while every high-energy measure has the debit (2). This proves (4). Combined with a common certified cap `V≤U` on the phase box, it also gives the complete-box signed-pressure cap `U−2*10^(−9)`; that cap remains far above the gravitational target.

For (4a), use the source theorem's actual finite-rank form

\[
|\mathcal I_N|\le|\mathcal C|^{-1}
\exp\{N^2[U_\epsilon+\epsilon^2C(\epsilon)]+NK_\epsilon\},
\]

\[
K_\epsilon=\tfrac32+D_++4\epsilon B_0B_1+2\epsilon^2B_1^2,
\quad D_+=\sum\max(A_m,0),\quad
\mathcal C=\exp\sum f_m/m.
\]

Here `D_+≤mathcal A_1<185`, so the displayed constants give `K_epsilon<187` at `epsilon=10^(−8)`. Moreover,

\[
\log|\mathcal C|^{-1}
=-\sum A_m/m\le\sum |A_m|/m
\le\mathcal A_1<185.
\]

Every bound is uniform on the full phase box. This proves (4a) without taking any limit or dropping the SU subtraction, and justifies uniform phase suprema as well as the individual-phase assertion (4).

## Reproduction and exactness

`interval_source.py` encloses the physical exponentials by 96-term exact rational Taylor sums with a rational geometric remainder, rounds outward to a fixed 120-bit dyadic lattice, and performs all later arithmetic with integers. For the phase box it inflates each centered Adams power once using `cos h≥1−h²/2`, `|sin h|≤|h|`; the dependent `q` phase has width `4m*10^(−6)`. The three electric phase widths are independent. No floating-point result is used in a proof assertion.

Run:

```sh
UV_CACHE_DIR=/tmp/n4-uv-cache uv run --no-project python \
  script/phase_box_debit_certificate.py \
  --phase-halfwidth 1/1000000 \
  --output output/phase-box-debit-certificate.json
```

The saved output records the exact rational source enclosures, row bound, infinite tail bound, curvature/force constants, and rational debit. Its status is `PASS`. The [finite-density and real-pressure certificate](phase-box-real-pressure.md) uses the same source interval primitive and proves the required nonempty energy band throughout the same phase box.

The source contour theorem is pinned to [batch 58](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/one-nome-adaptive-signed-cycle-58.md), equations (16)--(26). The [saved certificate](../output/phase-box-debit-certificate.json) and [interval implementation](../script/interval_source.py) preserve every finite arithmetic input.
