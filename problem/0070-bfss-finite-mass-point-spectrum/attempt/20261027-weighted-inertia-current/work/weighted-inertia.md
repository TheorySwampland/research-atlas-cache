# Weighted inverse-inertia control on the original BFSS form domain

## Result

A new spectral cut improves the pointwise conversion from small full inertia to a block tube. Combined with a variable auxiliary spectral cutoff, it gives inverse-inertia fractional moments. A bounded-overlap annular partition also pays a quadratic radius weight, yielding an estimate directly applicable to the original curvature multiplier.

Set

$$
d=N^2-1,\qquad h=d^{-1},\qquad \rho(y)=\max\{1,|y|\},
$$
$$
L_N=-h^2\Delta+2U+2\Phi\ge0,\qquad
\|\Phi(y)\|\le4\sqrt2|y|,
$$
$$
g_N(y)=
\inf_{\substack{A=A^*,\ \operatorname{Tr}A=0\\A\ne0}}
\frac{\sum_i\|[A,\sqrt N\,y_i]\|_{\rm HS}^2}{\|A\|_{\rm HS}^2},
\qquad
\beta_N=\frac{8(N-1)}{9N-8}.
$$
Every traceless color direction is included in $g_N$, including any commutant. For $N\ge3$,

$$
\frac{16}{19}\le\beta_N<\frac89.
$$
Define

$$
\Gamma_N^{\rm w}(y)=2^{-14}N^{-9/4}\rho(y)^{-3},
\qquad
\delta_N^{\rm w}=2^{-20N}
+\frac{2\pi^2}{(\log2)^2d^2}.
$$
For every original physical form vector $u$ and $0<t\le1$,

$$
\boxed{
\|\rho\,\mathbf1_{\{g_N<t\Gamma_N^{\rm w}\}}u\|^2
\le t^{\beta_N}
\left[8q_{L_N}[u]+\delta_N^{\rm w}\|u\|^2\right].
}
\tag{1}
$$
In particular this proves finiteness and control of the weighted bad-region norm without assuming an upper position moment. At $t=1$,

$$
\rho^2\mathbf1_{\{g_N<\Gamma_N^{\rm w}\}}
\preceq8L_N+\delta_N^{\rm w}I
$$
as quadratic forms.

For $0<p<\beta_N$, layer cake gives

$$
\boxed{
\int \rho(y)^2
\left[\left(\frac{\Gamma_N^{\rm w}(y)}{g_N(y)}\right)^p-1\right]_+
|u(y)|^2\,dy
\le
\frac{p}{\beta_N-p}
\left[8q_{L_N}[u]+\delta_N^{\rm w}\|u\|^2\right].
}
\tag{2}
$$
The inverse weight is interpreted by monotone truncation on $g_N=0$. Equation (1) implies that this zero-gap set has zero mass for every form vector. At $p=1/2$, the coefficient in (2) is at most $19/13$, uniformly for every $N\ge3$.

There is also a stronger unweighted normalization,

$$
\Gamma_N^0(y)=2^{-10}N^{-9/4}\rho(y)^{-3/2},
\qquad
\delta_N^0=2^{-20N}+\frac{\pi^2}{7d^2},
$$
for which

$$
\boxed{
\|\mathbf1_{\{g_N<t\Gamma_N^0\}}u\|^2
\le t^{\beta_N}\left[4q_{L_N}[u]+\delta_N^0\|u\|^2\right],
}
\tag{3}
$$
and

$$
\boxed{
\int
\left[\left(\frac{\Gamma_N^0(y)}{g_N(y)}\right)^p-1\right]_+
|u(y)|^2\,dy
\le
\frac{p}{\beta_N-p}
\left[4q_{L_N}[u]+\delta_N^0\|u\|^2\right].
}
\tag{4}
$$
These statements retain the entire original form vector, all rotation sectors and both parities. They do not construct a positive point eigenvalue or prove massive-window exclusion.

## Provenance

The actual operator bound and native normalization are inherited from the source unit at
[104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/commit/104716666422a5bb310d009b335baf713fea58a5).
The preceding attempt is pinned at
[4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e](https://github.com/TheorySwampland/research-atlas-cache/commit/4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e);
its [global inertia proof](https://github.com/TheorySwampland/research-atlas-cache/blob/4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-global-inertia-response/work/global-inertia.md)
supplies the complete flag cover, partial-coordinate Kato observer, positive radial auxiliary operator, and elementary constants.

Those unchanged proofs are not repeated. The new pointwise cut, variable spectral parameter, annular assembly and singular-weight estimate are proved below. The earlier cap-dependent spectral cut is not needed for the new normalization.

## A radius-free spectral cut

Let $A$ attain the minimum in $g_N(y)$, normalized by
$\operatorname{Tr}A=0$ and $\operatorname{Tr}A^2=1$. Diagonalize it and order its eigenvalues

$$
a_1\le\cdots\le a_N,\qquad
\Delta_j=a_{j+1}-a_j\ge0.
$$
In this basis put
$w_{ab}=\sum_i|(y_i)_{ab}|^2=w_{ba}$.
For the binary split after the first $j$ eigenvectors define

$$
e_j^2=2\sum_{a\le j<b}w_{ab},
\qquad q_j=2j(N-j),
\qquad
\eta_A^2=\min_{1\le j<N}\frac{N^2e_j^2}{2j(N-j)}.
$$
Here $e_j$ is the actual native off-block norm; relative scalar centers are retained. The nonnegative increments give

$$
\begin{aligned}
\frac{g_N(y)}N
&=2\sum_{a<b}w_{ab}
\left(\sum_{j=a}^{b-1}\Delta_j\right)^2\\
&\ge\sum_{j=1}^{N-1}e_j^2\Delta_j^2\\
&\ge\frac{2\eta_A^2}{N^2}
\sum_{j=1}^{N-1}j(N-j)\Delta_j^2.
\end{aligned}
\tag{5}
$$
The weighted path inequality

$$
\sum_{j=1}^{N-1}j(N-j)\Delta_j^2
\ge2\sum_{i=1}^{N}a_i^2=2
\tag{6}
$$
has a direct proof. Since the mean is zero,

$$
\sum_i a_i^2
=\frac1N\sum_{a<b}(a_b-a_a)^2
\le\frac1N\sum_{a<b}(b-a)
\sum_{j=a}^{b-1}\Delta_j^2.
$$
For each $j$,

$$
\sum_{a\le j<b}(b-a)=\frac N2j(N-j),
$$
which gives (6). This weighted path constant is attained by equally spaced $a_i$; no optimality claim about every subsequent block minimization is needed.

Let $f_{\rm all}$ be the minimum of $Ne_{\boldsymbol n}/\sqrt{q(\boldsymbol n)}$ over every nontrivial block profile and every flag, as in the preceding attempt. It is no larger than $\eta_A$. Equations (5)--(6) prove

$$
\boxed{f_{\rm all}(y)^2\le\frac N4g_N(y).}
\tag{7}
$$
The bound holds at every tuple and needs no radius or matrix cap. Consequently, whenever $\eta(y)>0$,

$$
g_N(y)<t\,\frac{4\eta(y)^2}{N}
\quad\Longrightarrow\quad
f_{\rm all}(y)<\sqrt t\,\eta(y).
\tag{8}
$$
The square-root width in (8), rather than the fourth-root width of the earlier cap cut, is what permits the improved inverse-moment exponent.

## The variable spectral observation

Recall the auxiliary operator

$$
H_R=L_N+8\sqrt2(|y|-4R)_+I,\qquad R\ge1.
$$
It is nonnegative and agrees with $L_N$ on form vectors supported in $B(4R)$. Its potential has the global lower bound $-32\sqrt2 R$.

For a fixed flag with broken color dimension $q$, the normal coordinate dimension is $M=9q$. The preceding partial-coordinate observer gives

$$
\left\|\mathbf1_{\{e_P\le b\}}\mathbf1_{[0,F]}(H_R)\right\|^2
\le4\left[
\frac{2\sqrt{e(32\sqrt2 R+F)}\,b}
{h\sqrt{M(M+8)}}
\right]^M.
\tag{9}
$$
The constant-color and gauge restrictions need not factor into normal and tangent coordinates.

For tuples in $B(2R)$, the complete flag net and fixed-tube estimate combine as follows. If a profile width is
$\eta\sqrt q/N$, and $q\ge\theta N^2$, their total squared observation cost is at most

$$
4\left[
C_0\,\theta^{-5}\eta^8R
(32\sqrt2 R+F)^{9/2}
\right]^q,
\tag{10}
$$
where

$$
C_0=(1+64\pi)\left(\frac{\sqrt e}{4}\right)^9.
$$
Every relative scalar center remains in the tangent variables. Equation (10) follows from the same $q$-dimensional flag cover and width expansion by $9/8$ as in the preceding proof; its parameters are now left variable.

Write

$$
\theta=\frac1N,\qquad Q_N=2N-2,\qquad \eta_0=2^{-6}.
$$
Every nontrivial profile has $q\ge Q_N\ge\theta N^2$. The finite-rank identity

$$
\left(4-\frac92\beta_N\right)Q_N=\beta_N,
\qquad
4-\frac92\beta_N=\frac4{9N-8}>0
\tag{11}
$$
will synchronize the low observation and high spectral remainder.

## Annular partition

Let $R_k=2^k$. Define a radial cosine/sine partition as follows.

For $r=|y|\le1$, take $\chi_0=1$ and all other $\chi_k=0$. For
$r\in[R_k,R_{k+1}]$, put

$$
\chi_k(r)=\cos\left(\frac\pi2\log_2(r/R_k)\right),
\qquad
\chi_{k+1}(r)=\sin\left(\frac\pi2\log_2(r/R_k)\right),
$$
and set all other components to zero. This consistently defines continuous Lipschitz functions, with at most two nonzero components at every point. They satisfy

$$
\sum_{k\ge0}\chi_k^2=1,\qquad
\operatorname{supp}\chi_0\subset B(2),\qquad
\operatorname{supp}\chi_k\subset\{R_k/2\le r\le2R_k\}\quad(k\ge1),
$$
$$
\sum_{k\ge0}|\nabla\chi_k|^2
\le \frac{C_{\rm ann}}{\rho^2},
\qquad C_{\rm ann}=\frac{\pi^2}{4(\log2)^2}.
\tag{12}
$$
For each nonzero $\chi_k(y)$,

$$
R_k/2\le\rho(y)\le2R_k.
\tag{13}
$$
The original physical IMS identity gives

$$
\sum_{k\ge0}q_{L_N}[\chi_ku]
=q_{L_N}[u]+h^2\int\sum_k|\nabla\chi_k|^2|u|^2
\le q_{L_N}[u]+C_{\rm ann}h^2\|u\|^2.
\tag{14}
$$
For compactly supported core vectors the identity is finite. The nonnegativity of each physical form and the uniform multiplier bound extend it to the complete form domain. Thus no upper moment or tail truncation is assumed.

## Weighted tail proof

Fix $0<t\le1$. At shell radius $R$ choose

$$
F_{R,t}=R^2t^{-\beta_N},
\qquad
\eta_{R,t}=\sqrt t\,\eta_0N^{-5/8}R^{-3/2}.
\tag{15}
$$
Since $R\ge1$ and $t\le1$,

$$
32\sqrt2 R+F_{R,t}
\le(1+32\sqrt2)R^2t^{-\beta_N}.
$$
The elementary constants of the preceding attempt give

$$
(1+64\pi)
\left(\frac{\sqrt{e(1+32\sqrt2)}}4\right)^9\eta_0^8
<2^{-21}.
\tag{16}
$$
Indeed $1+64\pi<2^9$, the parenthesized factor is less than $4$, and
$\eta_0^8=2^{-48}$.

In (10), the factor $N^{-5/8}$ cancels $\theta^{-5}$. The radius and $t$ factors become

$$
R^{-2}t^{\,4-(9/2)\beta_N}.
$$
Sum all at most $2^{N-1}$ profiles. By (11), their entire tube has

$$
\boxed{
\left\|
\mathbf1_{\{|y|\le2R,\ f_{\rm all}\le\eta_{R,t}\}}
\mathbf1_{[0,F_{R,t}]}(H_R)
\right\|^2
\le
t^{\beta_N}A_N^{\rm w}(R),
}
$$
$$
A_N^{\rm w}(R)=2^{43-41N}R^{-4(N-1)}.
\tag{17}
$$
Now use the pointwise choice

$$
\eta^{\rm w}(y)=2^{-8}N^{-5/8}\rho(y)^{-3/2},
\qquad
\Gamma_N^{\rm w}=\frac{4(\eta^{\rm w})^2}{N}.
$$
On the support of $\chi_k$, (13) implies
$\eta^{\rm w}(y)\le\eta_0N^{-5/8}R_k^{-3/2}$.
Thus (8) places the actual bad set
$\{g_N<t\Gamma_N^{\rm w}\}$ in the tube of (17) wherever $\chi_k\ne0$.

Set $v_k=\chi_ku$. Its support lies in $B(2R_k)$, so
$q_{H_{R_k}}[v_k]=q_{L_N}[v_k]$. Split this unchanged vector at
$F_{R_k,t}$. Nonnegativity gives

$$
\|\mathbf1_{\{g_N<t\Gamma_N^{\rm w}\}}v_k\|^2
\le
2t^{\beta_N}A_N^{\rm w}(R_k)\|v_k\|^2
+\frac{2t^{\beta_N}}{R_k^2}q_{L_N}[v_k].
\tag{18}
$$
Multiply by the bound $\rho^2\le4R_k^2$ and sum. Because

$$
R_k^2A_N^{\rm w}(R_k)\le2^{43-41N},
\qquad
8\cdot2^{43-41N}\le2^{-20N}\quad(N\ge3),
$$
the partition identity and (14) prove

$$
\begin{aligned}
\|\rho\,\mathbf1_{\{g_N<t\Gamma_N^{\rm w}\}}u\|^2
&\le t^{\beta_N}
\left[
8\sum_k q_{L_N}[v_k]+2^{-20N}\|u\|^2
\right]\\
&\le t^{\beta_N}
\left[
8q_{L_N}[u]+
(8C_{\rm ann}h^2+2^{-20N})\|u\|^2
\right].
\end{aligned}
$$
Since $8C_{\rm ann}=2\pi^2/(\log2)^2$, this is (1). The unbounded radius weight was paid through the choice $F_{R,t}$; it was not assumed finite beforehand.

## Stronger unweighted normalization

For the unweighted result use the preceding attempt's nested-ball localization and shell sum, with

$$
F_{R,t}=Rt^{-\beta_N},\qquad
\eta_{R,t}=\sqrt t\,\eta_0N^{-5/8}R^{-3/4}.
\tag{19}
$$
Equation (10) now gives
$t^{\beta_N}2^{43-41N}R^{-(N-1)}$ for the entire low tube. The high component is divided by $F_{R,t}$, so it has the same factor $t^{\beta_N}$. The previous cosine IMS sum therefore gives

$$
\|\mathbf1_{\{f_{\rm all}<\sqrt t\,\eta_0N^{-5/8}\rho^{-3/4}\}}u\|^2
\le t^{\beta_N}
\left[4q_{L_N}[u]+\delta_N^0\|u\|^2\right].
$$
Using (8) gives (3), with $\Gamma_N^0=4\eta_0^2N^{-9/4}\rho^{-3/2}$.

At $t=1$, this improves the previous full-gap threshold
$2^{-26}N^{-7/2}\rho^{-5}$ to $\Gamma_N^0$, with exactly the same unweighted form constant. The ratio of the two thresholds is
$2^{16}N^{5/4}\rho^{7/2}>1$.

## Fractional inverse moment

Let $Z(y)=\Gamma(y)/g_N(y)$, where $\Gamma$ is either normalization. The corresponding tail theorem says, for $s\ge1$,

$$
\int w(y)\mathbf1_{\{Z>s\}}|u|^2\,dy
\le s^{-\beta_N}\mathcal E_w[u],
$$
where

$$
(w,\mathcal E_w)=
\begin{cases}
(\rho^2,\ 8q_{L_N}+\delta_N^{\rm w}\|\cdot\|^2),\\
(1,\ 4q_{L_N}+\delta_N^0\|\cdot\|^2).
\end{cases}
$$
The tail tends to zero, so the infinite-$Z$ set has zero mass. For
$0<p<\beta_N$, monotone layer cake yields

$$
\begin{aligned}
\int w[Z^p-1]_+|u|^2
&=p\int_1^\infty s^{p-1}
\int w\mathbf1_{\{Z>s\}}|u|^2\,dy\,ds\\
&\le\frac{p}{\beta_N-p}\mathcal E_w[u].
\end{aligned}
\tag{20}
$$
This proves (2) and (4). The useful uniform cases are

$$
p=\frac12:\quad\frac{p}{\beta_N-p}\le\frac{19}{13};
\qquad
p=\frac34:\quad\frac{p}{\beta_N-p}\le\frac{57}{7}.
\tag{21}
$$
Every fixed $p<8/9$ is valid for all sufficiently large ranks, explicitly when
$N>8(1-p)/(8-9p)$, in addition to $N\ge3$.

For either normalization, truncating at $K\ge1$ instead of $1$ gives

$$
\int w[Z^p-K^p]_+|u|^2
\le\frac{p}{\beta_N-p}K^{p-\beta_N}\mathcal E_w[u].
\tag{22}
$$
For the unweighted normalization, (22) implies an arbitrarily small relative form coefficient:

$$
\int \left(\frac{\Gamma_N^0}{g_N}\right)^p|u|^2
\le
4C_{N,p}K^{p-\beta_N}q_{L_N}[u]
+
\left[K^p+C_{N,p}\delta_N^0K^{p-\beta_N}\right]\|u\|^2,
$$
$$
C_{N,p}=\frac{p}{\beta_N-p}.
\tag{23}
$$
The coefficient of the original energy can be made as small as desired by choosing $K$ large. Equation (23) supplies a direct absorption estimate for a weighted inverse-inertia singular multiplier. For the radius-weighted version, no full $\rho^2$ moment is assumed, so the claim is precisely the excess-weight bounds (2) and (22), rather than an unproved bound on $\rho^2Z^p$.

## Actual source and current interface

For an actual source map $T$ with $\|T\|\le A$ and
$q_{L_N}[Tv]\le e_N\|v\|^2$, (1) gives

$$
\boxed{
T^*\rho^2\mathbf1_{\{g_N<\Gamma_N^{\rm w}\}}T
\preceq(8e_N+\delta_N^{\rm w}A^2)I.
}
\tag{24}
$$
The weighted inverse excess similarly satisfies

$$
T^*\rho^2
\left[\left(\frac{\Gamma_N^{\rm w}}{g_N}\right)^p-1\right]_+T
\preceq C_{N,p}(8e_N+\delta_N^{\rm w}A^2)I.
\tag{25}
$$
Thus bounded sources with $e_N=o(h)$ retain $o(h)$ bad-region Gram even after paying the quadratic radius weight. No spatial cutoff is applied to $T$, and all its original correlations remain. The unweighted counterpart uses the stronger $\Gamma_N^0$ and energy coefficient $4$.

The canonical curvature bound used in the source is proportional to the squared physical radius. For a rank-$n$ child,
$\mathfrak s_n^2=(n^2-1)n^{-1/3}\asymp n^{5/3}$, so
$r_{\rm phys}^2\le\mathfrak s_n^2\rho^2$.
Consequently (24) supplies the undamped bad-region curvature weight itself. The full stopped-current transfer must still retain its source residual and rank weights; those are supplied in the companion dynamical derivation, not dropped here.

For the whole actual spectral subspace,

$$
\|\rho\,\mathbf1_{\{g_N<\Gamma_N^{\rm w}\}}\Pi_E\|^2
\le8E+\delta_N^{\rm w}.
\tag{26}
$$
An exact original mass-window witness has
$E_N\le B/(dN^{4/3})$, so its weighted bad-region norm is
$O_B(N^{-10/3})+O(N^{-4})+O(2^{-20N})$.
This statement is valid even when the full squared-radius expectation is infinite.

## Remaining limit

The variable-cutoff balance is finite-rank and uniform in $0<t\le1$; no rank and resolution limits are interchanged. The exponent $\beta_N$ balances the paid block-volume power $t^{4q}$, the normal spectral cost $F^{9q/2}$, and the high-energy remainder $F^{-1}$.

The argument establishes moments $p<\beta_N$, tending to the range $p<8/9$. It does not establish the first reciprocal moment $p=1$, nor prove that larger moments are false for BFSS. Improvements would require an additional estimate rather than a change of constants.

The original massive-window point-spectrum existence question remains open. The present results provide actual all-radius source and singular-weight control, including the undamped quadratic-radius bad curvature; the surviving region still requires a dynamical argument.

