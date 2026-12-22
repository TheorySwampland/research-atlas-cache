# Quartic detection of the full weighted cubic tangent

Date: 2026-10-27 (Asia/Shanghai). Status: new deduction from the source's stated full weighted multiplication, local polynomial, atomicity and full-cone HN results. The argument is complete relative to those inputs; those source deductions retain their own pending-review status. This note does not prove the unrestricted Hodge bound or produce a negative tangent.

## Result

Let the actual nonfibred minimum-selector source be as in the source's [universal weighted cutoff](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-quartic-negative-tangent-cutoff.md):

\[
R=\bigoplus_{n\ge0}H^0(X,nH)=P/I,
\quad V=H^3\ge730,\quad r=\dim R_1,
\quad c=c_2(X)H,\quad 12r=2V+c.
\tag{1}
\]

Here $X$ is smooth strict projective Calabi–Yau, $H$ is its actual minimum movable selector on the source model, and all the additional geometric properties of that selector are supplied by the cited source theorem. They are not asserted for an arbitrary nef and big divisor. Write the minimal weighted polynomial presentation as

\[
P=\mathbf C[x_i,y_j,z_k,u_a],
\qquad (\deg x,\deg y,\deg z,\deg u)=(1,2,3,4),
\tag{2}
\]

and put

\[
\mu_3=\dim\frac{R_3}{R_1R_2},\qquad
w=\dim\frac{R_4}{R_1R_3+R_2R_2},\qquad
E_j=(I/P_+I)_j.
\tag{3}
\]

For fixed minimal equation lifts, define the cubic constant map

\[
c_3:T_R^1(-3)\longrightarrow E_3^*.
\tag{4}
\]

It is well defined because an ambient derivation of degree $-3$ has zero value on every cubic equation. Let $\mathcal T_3$ be the image of the cubic-generator translations on the quartic equations:

\[
\mathcal T_3=
\left\{\left(\sum_{k=1}^{\mu_3}\lambda_k\partial_{z_k}F\right)_{F\in E_4}:
\lambda_k\in\mathbf C\right\}
\subseteq\operatorname{Hom}_{\mathbf C}(E_4,R_1).
\tag{5}
\]

**Theorem.** In the full weighted source class, with no freeness or no-Francia assumption,

\[
\boxed{
\ker c_3\hookrightarrow
\operatorname{Hom}_{\mathbf C}(E_4,R_1)/\mathcal T_3.
}
\tag{6}
\]

More generally, cubic constants and quartic linear values detect the whole group:

\[
\boxed{
T_R^1(-3)\hookrightarrow
\left(E_3^*\oplus\operatorname{Hom}_{\mathbf C}(E_4,R_1)\right)
/\left(0\oplus\mathcal T_3\right).
}
\tag{7}
\]

There is an accompanying dichotomy:

\[
\boxed{
r\le w+2\ \Longrightarrow\ T_R^1(-3)=0;
\qquad r\ge w+3\ \Longrightarrow\ \dim\mathcal T_3=\mu_3.
}
\tag{8}
\]

In particular a nonzero weight-minus-three tangent requires $r\ge w+3$. On that possible nonzero branch,

\[
\dim\ker c_3\le r\dim E_4-\mu_3,
\qquad
\dim T_R^1(-3)\le\dim E_3+r\dim E_4-\mu_3.
\tag{9}
\]

Globally, the same inequalities hold after replacing each right side by its maximum with zero. It is not claimed that $\mathcal T_3$ has dimension $\mu_3$ in the vanishing branch of (8).

The source already has a [cubic detector for its finite-base, cubic-generated branch](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/cubic-weight-quartic-detection.md). The new point is that (6)–(8) allow the actual primitive quartic generator space and the source's full fixed-curve/Francia alternative. They use the new universal rank-failure estimate instead of a finite-base Artin argument.

## Input from the source

Only the following explicit consequences are needed.

1. The full weighted ring is generated in weights at most four. It is finite over a homogeneous parameter subring with parameter weights $(1,1,2,2)$. The quartic budget is
   \[
   2w\le10+V-3r.
   \tag{10}
   \]
2. Set $J_4=P\cdot I_{\le4}$. On a homogeneous open the lower-equation quotient satisfies
   \[
   (P/J_4)_f\simeq R_f[v_1,\ldots,v_w],
   \quad v_a=u_a-a_a,
   \quad I/J_4=(v_1,\ldots,v_w),
   \tag{11}
   \]
   where each recovered $a_a$ belongs to the localized lower-generator algebra. No global product decomposition is assumed.
3. There are actual quintic equations
   \[
   F_\rho=\sum_a\ell_{\rho a}u_a-g_\rho,
   \qquad \ell_{\rho a}\in R_1,
   \tag{12}
   \]
   with $g_\rho$ in the generators of weights at most three. When $r\ge w+3$, their coefficient matrix has rank $w$ at the generic point of **every** prime on $X$, including primes of zero $H^2$-degree.
4. On the canonical local-complete-intersection ample model $Y$, $H=f^*A$, the prime Weil degree has lower bound $\delta=r-3>0$. The full cone group obeys
   \[
   c<m\delta-\delta^2/V\ \Longrightarrow\ T_R^1(-m)=0.
   \tag{13}
   \]

Inputs 1–3 and their original proof references are recorded together in [the universal cutoff, equations (5), (15), (18), (20) and (25)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-quartic-negative-tangent-cutoff.md). The full Tor input and the actual parameter sequence are in [the weighted Francia strand](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-francia-top-resolution-strand.md). Input 4 is the general inequality in [the full-cone HN criterion](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/cdv-full-cone-negative-tangent-vanishing.md), with the ample-model and cotangent-comparison hypotheses already checked for this source in the universal cutoff. Its later illustrative Chern ceiling is not part of its general inequality.

## Relative tangent rigidity in every negative weight

The key extension of the source argument is the following statement.

**Lemma.** Suppose $r\ge w+3$, let $m\ge1$, and let

\[
\varphi:I/I^2\longrightarrow R
\tag{14}
\]

be homogeneous of degree $-m$. If $\varphi(I_{\le4})=0$, then there are $q_a\in R_{4-m}$ such that

\[
\boxed{\varphi=\sum_a q_a\partial_{u_a}\quad\text{on }I/I^2.}
\tag{15}
\]

Thus $\varphi$ is an ambient derivation and defines the zero class in $T_R^1(-m)$. The convention is $R_j=0$ for $j<0$.

**Proof.** Since $\varphi$ kills $J_4$, the local product (11) writes it uniquely over the fraction field as

\[
\varphi=\sum_a q_a\partial_{u_a},
\qquad q_a\in\operatorname{Frac}(R)_{4-m}.
\tag{16}
\]

Applying this to the actual quintics gives identities

\[
\varphi(F_\rho)=\sum_a\ell_{\rho a}q_a\in R_{5-m}.
\tag{17}
\]

Fix any prime $B\subset X$. Source atomicity says $h^0(X,H-B)\le1$, while $r>1$, so there is $b\in R_1$ nonvanishing at its generic point. In the corresponding discrete valuation ring, (17) becomes a regular linear system with coefficient matrix $(\ell_{\rho a}/b)$, unknowns $q_a/b^{4-m}$, and right side $\varphi(F_\rho)/b^{5-m}$. Some rank-$w$ minor is a unit by Input 3. Inverting that minor proves that every unknown is regular at this prime.

The same argument works for every prime, without choosing a common minor. The rational sections $q_a$ therefore have no divisorial poles. Normality of smooth $X$ gives

\[
q_a\in H^0(X,(4-m)H)=R_{4-m}.
\tag{18}
\]

Choose polynomial representatives of these sections and subtract the ambient derivation in (15). The resulting conormal map vanishes on the product open. Its values lie in the domain $R$, so it vanishes everywhere. This proves the lemma. For $w=0$ the same proof has an empty coefficient tuple and gives $\varphi=0$ directly. ∎

The source used this argument for $m\ge4$, after proving vanishing of lower equation values. The pole-removal step itself has no such lower bound on $m$. Its valid extension to $m=1,2,3$ is a statement about the **relative kernel**; it does not imply vanishing of those full tangent groups.

## The complementary branch already kills weight three

Assume $r\le w+2$. By (10),

\[
2(r-2)\le2w\le10+V-3r,
\quad 5r\le V+14,
\quad 0<\delta=r-3\le\frac{V-1}{5}.
\tag{19}
\]

Riemann–Roch gives $c=12\delta+36-2V$. Since $2V-36-9\delta-\delta^2/V$ is decreasing for $\delta>0$,

\[
\begin{aligned}
3\delta-\frac{\delta^2}{V}-c
&=2V-36-9\delta-\frac{\delta^2}{V}\\
&\ge\frac{4V-853-1/V}{25}>0
\qquad(V\ge730).
\end{aligned}
\tag{20}
\]

Input 4 with $m=3$ proves $T_R^1(-3)=0$. This is stronger than the $m\ge4$ use of the same complementary branch in the source. No additional geometric input has been inserted.

## Proof of the detector

An ambient derivation of degree $-3$ has exactly the form

\[
D=\sum_k\lambda_k\partial_{z_k}+\sum_a\ell_a\partial_{u_a},
\qquad\lambda_k\in\mathbf C,\quad\ell_a\in R_1.
\tag{21}
\]

Minimality means that equations of degree at most four do not contain $u_a$, and equations of degree three do not contain $z_k$. Thus the restrictions of (21) to those equations are precisely $(0,\mathcal T_3)$. This proves that (7) is well defined once minimal equation lifts are fixed. On $\ker c_3$, quartic restrictions are independent of modifying their lifts by multiples of lower equations.

If $r\le w+2$, the domain of (7) is zero by (20). Otherwise, suppose a tangent has zero image in (7). Subtract a cubic translation matching its quartic tuple. Its conormal representative now kills $I_{\le4}$. The relative rigidity lemma makes that representative a quartic-coordinate derivation. Hence its class is zero, proving (7) and then (6).

It remains to prove the translation rank in the nontrivial branch $r\ge w+3$. Suppose a cubic translation $D_3=\sum\lambda_k\partial_{z_k}$ has zero quartic restriction. It automatically vanishes on every lower equation. Applying (15) to its actual conormal map gives

\[
(D_3-\sum_a q_a\partial_{u_a})(I)\subset I,
\qquad q_a\in R_1.
\tag{22}
\]

Thus the difference descends to a derivation of $R$ of degree $-3$. It vanishes on all four homogeneous parameters of weights $(1,1,2,2)$. Since $R$ is a domain finite over their polynomial ring, its fraction field is a finite separable extension of the parameter fraction field. In characteristic zero a derivation vanishing on the smaller field vanishes on the extension. Hence the descended derivation is zero. Evaluating it on each cubic generator gives $\lambda_k=0$. This proves $\dim\mathcal T_3=\mu_3$ and (9).

## Scope and next question

The result removes independent quintic, sextic, septic and octic tails from a cubic tangent **after** its cubic constants and quartic linear data have been fixed. It does not identify arbitrary lower tuples with tangent classes: every surviving tuple must still satisfy all actual syzygies. It also does not show that those tuples are cubic translations.

The universal obstruction cutoff from the source is only $T_R^2(-m)=0$ for $m\ge12$. Therefore, in this full weighted setting, a pure weight-three tangent can still have a quadratic obstruction in $T_R^2(-6)$ and a cubic obstruction in $T_R^2(-9)$. The sharper finite-base obstruction vanishing cannot be imported without its finite-base hypotheses. In particular, a nonzero compatible quartic tuple is not an integrated Fano extension.

The next concrete question is to bound or eliminate the space of compatible quartic tuples in (6), or to compute their actual quadratic and cubic obstruction. The formula is a presentation-level reduction and contains no absolute bound for $\dim E_4$, $r$ or the source Hodge numbers.
