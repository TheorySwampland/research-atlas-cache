# Closed three-current root moments and a dyadic gain

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 5. This note evaluates the finite root sums left explicit in [Three-current reconstruction](current-three-point-reconstruction.md). It retains the same actual trace tensors, current metric, orbit convention and original magnetic scalar. It gives a closed generating kernel and rational coefficient moments for the full one-step three-current channel. A permitted congruence for the auxiliary prime yields an additional factor two in that observed channel. This is not a statement about all positive-height returns or about the complete original source.

## 1. A closed kernel from actual mode traces

Retain the actual current form \(\kappa(x,y)=x_1y\), the alternating tensor \(t(x,y,z)=\kappa([x,y],z)\), and

\[
d_N=\dim V_N,\qquad
\tau_N(x,y,z)=\operatorname{Tr}_{V_N}(x_0y_0z_0),
\qquad 2\tau_N(x,y,z)=K_N([x,y],z).
\tag{1}
\]

The integral tensor is \(\tau_N\) itself. No division by two is performed on a source column. Use a formal grade variable \(u\), and write
\(d(u)=\sum_{N\ge0}d_Nu^N\),
\(\tau(u)=\sum_{N\ge0}\tau_Nu^N\). Define

\[
\begin{aligned}
L(z;u)&=\frac{z}{1-z}
+\sum_{r\ge1}u^r\sum_{a\mid r}(z^a-z^{-a}),\\
B(z;u)&=z\partial_zL(z;u),\qquad
\dot L(z;u)=u\partial_uL(z;u).
\end{aligned}
\tag{2}
\]

These are formal power series in \(u\) with rational-function coefficients in \(z\). No convergence at roots of unity is required. Equivalently, in its field-order expansion,
\(L(z;u)=\sum_{k\ne0}z^k/(1-u^k)\), with
\((1-u^{-a})^{-1}=-u^a/(1-u^a)\).

Let \(F_N(X,Y)=\operatorname{Tr}_{V_N}J_x(X)J_y(Y)J_z(1)\), as in the preceding note. The exact generating identity is

\[
\boxed{
\sum_{N\ge0}F_N(X,Y)u^N
=t\,d(u)\,H(X,Y;u)+\tau(u)\,G(X,Y;u),}
\tag{3}
\]

\[
\begin{aligned}
G&=1+2\{L(Y^{-1})+L(Y/X)-L(X^{-1})\},\\
H&=\{L(Y/X)-L(X^{-1})\}B(Y^{-1})-\dot L(Y^{-1}).
\end{aligned}
\tag{4}
\]

All functions on the right use the same formal variable \(u\). In particular, (4) is an explicit finite formula for each coefficient of (3).

Here is a direct derivation. For balanced modes \(k+\ell+r=0\), let \(T(k,\ell,r;u)\) be the generating function of the actual grade traces. Put

\[
P(k;u)=
\begin{cases}
2\tau(u),&k=0,\\
\dfrac{k}{1-u^k}\,t\,d(u),&k\ne0.
\end{cases}
\tag{5}
\]

Rectangular trace cyclicity and the two actual current commutators give, when \(k\ne0\),

\[
T(k,\ell,-k-\ell;u)
=\frac{P(k+\ell;u)-P(\ell;u)}{1-u^k}.
\tag{6}
\]

For the remaining modes \(k=0\), one has \(T(0,0,0;u)=\tau(u)\), and for \(\ell\ne0\),

\[
T(0,\ell,-\ell;u)
=\frac{2\tau(u)}{1-u^\ell}
-\frac{\ell u^\ell}{(1-u^\ell)^2}\,t\,d(u).
\tag{7}
\]

For example, (7) follows by first cycling the nonzero mode, then commuting the zero mode past it; its last term is retained. Summing (6)–(7) with the position monomials gives (3)–(4). The central terms in the three-field interchanges multiply a one-current trace and vanish for that stated reason. At \(u=0\), (4) gives

\[
H(X,Y;0)=\phi(X,Y)
=\frac{XY}{(X-Y)(X-1)(Y-1)},
\tag{8}
\]

with the positive vacuum sign fixed by the actual mode coefficient \(T_0(1,0,-1)=t\). Thus (3) agrees with the original finite normal-order algorithm, including its zero-mode part.

## 2. Exact orbit moments

Take the same prime \(m>\max(2n,3)\), and the same unordered three-slot translation orbits \(I\), with \(X_I,Y_I\) fixed as in the preceding note. Define

\[
h_r(m)=\sum_I\phi(X_I,Y_I)[u^r]H(X_I,Y_I;u),\qquad
g_r(m)=\sum_I\phi(X_I,Y_I)[u^r]G(X_I,Y_I;u).
\tag{9}
\]

The original state construction still sums each orbit once. In the calculation below one may replace a symmetric scalar orbit sum by one sixth of its ordered-root sum over \(X,Y\ne1\), \(X\ne Y\). This is an identity over the fraction field used to evaluate (9), not a division of an integral coevaluation or a new factor in the source. The original orbit sum proves directly that

\[
h_r(m),g_r(m)\in\mathbb Z[1/m].
\tag{10}
\]

Indeed every coefficient in the preceding finite three-current reconstruction has an integer polynomial numerator and a denominator dividing a product of distinct root differences. Those differences are units away from \(m\). The functions \(H,G\) are separately alternating under permutation of the three marked positions, by their actual locality identities (or directly from (4)); \(\phi\) has the same alternating sign. Thus \(\phi H\) and \(\phi G\) separately define scalar orbit sums, and each complete sum is Galois invariant.

For integers \(s\) with \(|s|\le n\), put \(a=|s|\), \(v=a(m-a)\), and define four rational polynomials

\[
\begin{aligned}
Q_s&=-\frac{m^2-1}{12}+\frac v2,\\
R_s&=\frac{(m^2-1)(m^2+11)}{720}-\frac{v(v+2)}{24},\\
W_s&=\frac{s(m-a)(m-2a)}6,\\
T_s&=-\frac{s(m-a)(m-2a)(3v+m^2+5)}{360}.
\end{aligned}
\tag{11}
\]

They are the exact root Fourier moments of \(q(z)=z/(1-z)^2\), \(q(z)^2\), \(w(z)=zq'(z)\), and \(q(z)w(z)\), respectively. The zero values of the odd moments are included. The formulas follow either by partial fractions of \(z^m-1\), or by the cyclic second-difference identities coming from \((2-z-z^{-1})q(z)=-1\). The even/odd symmetries and the values at zero determine the displayed periodic solutions.

The two constant moments are

\[
\boxed{
h_0(m)=-\frac{(m^2-1)(m^2-4)(m^2+47)}{181440},\qquad
g_0(m)=\frac{(m^2-1)(m^2-4)}{360}.}
\tag{12}
\]

For \(1\le r\le n\), the complete coefficient formulas are

\[
\boxed{
g_r(m)=2\sum_{a\mid r}W_a
=\frac13\sum_{a\mid r}a(m-a)(m-2a),}
\tag{13}
\]

\[
\boxed{
\begin{aligned}
h_r(m)={}&\frac13\sum_{a\mid r}
\left\{(m-2a)(R_a-R_0)-T_a
-a\left(\frac{m^2+5}{6}Q_a+6R_a\right)-rW_a\right\}\\
&+\frac13\sum_{j=1}^{r-1}\sum_{a\mid j}\sum_{b\mid r-j}
b\left\{(m-2a)(Q_{a+b}+Q_{a-b}-2Q_b)
-W_{a+b}-W_{a-b}\right\}.
\end{aligned}}
\tag{14}
\]

All Fourier subscripts in (14) satisfy \(|s|\le r\le n<m/2\), so no wrapped representative or hidden aliasing is used. Formula (10), rather than a term-by-term estimate of the displayed rational denominators, supplies their tame integrality.

For completeness, the root-sum calculation of (12)–(14) can be performed with three elementary identities. For fixed \(Y\ne1\), summing over \(m\)-th roots \(X\ne1,Y\) gives

\[
\begin{aligned}
\sum_X\phi(X,Y)&=-w(Y),\\
\sum_X\phi(X,Y)^2
&=-\frac{m^2+5}{6}q(Y)^2-6q(Y)^3,\\
\sum_X\phi(X,Y)
\left\{(Y/X)^a-(X/Y)^a-X^{-a}+X^a\right\}
&=(m-2a)q(Y)(Y^a+Y^{-a}-2)
-w(Y)(Y^a-Y^{-a}).
\end{aligned}
\tag{15}
\]

The last identity holds for \(1\le a<m\). To obtain it, use
\(\sum_{X\ne Z}X^a/(X-Z)=((m+1)/2-a)Z^{a-1}\), remove the other excluded root, and combine the two signs of \(a\). Expanding the two factors in (4), the first line of (14) collects their two linear terms and \(-\dot L\); its second line retains their entire convolution. The symmetry of the three position arguments gives (13). At order zero, use
\(\sum q^2=(m^2-1)(m^2+11)/720\) and
\(\sum q^3=-(m^2-1)(2m^4+23m^2+191)/60480\) in (15) to get (12).

## 3. The full original one-step scalar

Keep the original actual invariants

\[
\Xi=\operatorname{Tr}(\kappa^{-1}\operatorname{Kill}),\qquad
\Theta_s=\langle\tau_s,t\rangle_{B_V^{\otimes3}}
=\frac12\operatorname{Tr}(\kappa^{-1}K_s\kappa^{-1}\operatorname{Kill}).
\tag{16}
\]

The previously retained root sum now becomes the explicit finite convolution

\[
\boxed{
\ell_0(C_3^{111})
=\frac{\epsilon c}{m^5}
\left\{\Xi\sum_{r=0}^{n}h_r(m)d_{n-r}
+\sum_{r=0}^{n-1}g_r(m)\Theta_{n-r}\right\}.}
\tag{17}
\]

There is exactly one original magnetic scalar \(c\), and the same factor \(m^{-5}\) as before. No output current dual or trace form was replaced. The complete one-step formula remains

\[
\ell_0(C_3)=-\ell_0(C_2)
+\frac{\epsilon c\,d_1}{m^5}Y+\ell_0(C_3^{111}),
\tag{18}
\]

with the already evaluated integral derivative-current moment \(Y\).

There is one useful critical-grade reduction. The inherited current trace identity, proved in [Casimir vacuum arithmetic](casimir-vacuum-arithmetic.md), is

\[
K_n=\lambda_n\kappa,\qquad
\lambda_n=\frac D{12}-2\sum_{a=1}^{n}b_a.
\tag{19}
\]

Therefore \(\Theta_n=\lambda_n\Xi/2\), and the coefficient of \(\Xi\) in (17) can be combined with \(g_0\lambda_n/2\) before valuation. This is an equality of actual rational scalars, not permission to halve an integral source. The lower \(\Theta_s\) still remain.

## 4. An additional dyadic factor

For every positive \(r\le n\), (13) is an **even integer**. In each summand, \(a(m-a)\) is even because \(m\) is odd. Also one of \(a,m-a,m-2a\) is divisible by three because \(3\nmid m\). Division by three consequently preserves the even integer. If the permitted auxiliary prime satisfies

\[
m\equiv\pm1\pmod8,
\tag{20}
\]

then (12) gives \(g_0\in2\mathbb Z_2\) as well. In fact
\(v_2(g_0)=v_2(m^2-1)-3\ge1\). The preceding allowed choice \(m\equiv\pm1\pmod{144}\) already satisfies (20).

Let \(\delta_{\rm cur}\) be the actual inverse-current-metric exponent from the preceding note. Its original integral trace arguments give
\(\pi^{\delta_{\rm cur}}\Xi\in2R\) and
\(\pi^{2\delta_{\rm cur}}\Theta_s\in R\). Combining **all** terms in (17), using (10) and (13), proves at residue characteristic two

\[
\boxed{\pi^{2\delta_{\rm cur}}\ell_0(C_3^{111})\in2cR
\quad\text{under (20)}.}
\tag{21}
\]

This improves the earlier selected-channel bound by one factor of two. Thus the three-current contribution is integral whenever

\[
v_\pi(c)+v_\pi(2)\ge2\delta_{\rm cur}.
\tag{22}
\]

At three the preceding bound \(\pi^{2\delta_{\rm cur}}\ell_0(C_3^{111})\in cR\) remains available; no factor three is claimed for every coefficient in (13). Together with the allowed auxiliary-prime choice making \(\ell_0(C_2)\) integral, (22) suffices for the complete dyadic one-step observation (18). The actual dependence of \(c\) on the selected order is retained. Neither (21) nor (22) proves the six positive-height observations integral.

## 5. A direct current-content criterion and its scope

There is a simpler implication that should be stated before using unimodularity as an auxiliary hypothesis. Suppose \(V_1\ne0\), and let

\[
\gamma_{\rm cur}=\min_{i,j}v_\pi\bigl(\kappa(e_i,e_j)\bigr)
\tag{23}
\]

be the content exponent of the actual integral current Gram, in the supplied lattice. The matrix \(K_n\) is integral. Taking an entry of valuation \(\gamma_{\rm cur}\) in (19) gives
\(\pi^{\gamma_{\rm cur}}\lambda_n\in R\); the integer sum in (19) then implies

\[
\boxed{\pi^{\gamma_{\rm cur}}\frac{D}{12}\in R.}
\tag{24}
\]

In particular the original local target \(nD/12\in R\) already follows whenever \(\gamma_{\rm cur}\le v_\pi(n)\). A unit current pairing entry gives \(D/12\in R\), even when the whole current metric is not unimodular. Thus nonzero unimodular-current cases already satisfy the local target directly from (19). This observation does not cover \(V_1=0\), and it does not assume a unit pairing entry for the prescribed general order. Changing that order or its original magnetic scalar is not part of this argument.

The new scalar formulas (17) and (21) still concern a specified one-step channel. The complete-source normal form, positive-height two-step observations, physical-square placement, secondary records and exterior comparison remain separate requirements.

## 6. Retained exact check

The companion [checker](../script/check-three-current-moments.py) compares (3)–(4) with the previous independent normal-order reconstruction, evaluates (9) in exact cyclotomic algebras and compares every coefficient with (12)–(14), and checks the Fourier and parity identities used in (21). The [JSON record](../output/three-current-moments-check.json) retains the cases and their scope. Formal dimension and trace coefficients test identities; they are not proposed holomorphic VOA realizations or counterexamples.
