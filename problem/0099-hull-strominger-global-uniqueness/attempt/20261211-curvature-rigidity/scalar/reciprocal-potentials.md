# A reciprocal estimate allowing an indefinite closed coefficient

Consider [the scalar equation](analytic-source.md) on a fixed connected compact Kähler surface \((S,\kappa)\),

\[
Dv\wedge(\kappa-2Dw)=\sigma\,dV,\qquad
v>0,\quad w=v^{-1},\quad dV=\kappa^2/2,\quad D=i\partial\bar\partial.
\tag{1}
\]

Here \(v,\sigma\) are smooth, with \(\int_S \sigma\,dV=0\) as required by (1). Write \(m=\min w\), \(M=\max w\), \(K=\max(0,\max\sigma)\), and

\[
b(y)=\max\{0,\lambda_{\max}(\kappa^{-1}Dw(y))\},
\qquad
P=\sup_{x\in S}\int_S \frac{b(y)}{d_\kappa(x,y)^2}\,dV(y).
\tag{2}
\]

The estimates below involve the Newton potential of **only the upper eigenvalue**. For example \(P\le C_p\|b\|_{L^p}\) for \(p>2\) by Hölder's inequality in four real dimensions. Neither a pointwise upper bound on \(Dw\) nor a lower bound on the closed form \(B=\kappa-2Dw\) is assumed.

## Result

There is a constant \(C\) depending only on the background such that

\[
M-m\le C(1+P)\big[1+\log(1+K M^2)\big].
\tag{3}
\]

Consequently

\[
M\le C\big\{m+(1+P)\,[1+\log(1+K)+\log(1+P)]\big\}.
\tag{4}
\]

The earlier [reciprocal bound](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/reciprocal-bound.md) used \(B\ge0\), which in particular implies \(P\le C_\kappa\). Its contact argument needs positivity only on the contact set, where it holds automatically. The required exponential tail follows here from a complex-line mean estimate.

For any fixed \(0<\beta<1\), set \(s=\|\sigma\|_{C^\beta}\), \(L=\max(s,\sqrt{s})\). For \(\sigma\ne0\), there is a standard branch at mean \(N=\langle v\rangle\ge C_0 L\). Every other solution at that mean satisfies

\[
\boxed{\ (1+P)L\ge c_0>0.\ }
\tag{5}
\]

The constants in (5) depend on the background and \(\beta\). For instance, for all sufficiently small \(s\) the branch is unique among all solutions with \(B\ge0\), even when the principal form \(v\kappa+4D\log v\) is allowed to change type. The bound (5) also applies to solutions with \(B\) indefinite.

## Exponential tail from the upper eigenvalue

We prove for all smooth real \(w\) on this background, independently of (1), that

\[
\operatorname{Vol}\{w-m\ge t\}\le C\exp(-c\,t/P),\qquad t\ge0
\tag{6}
\]

when \(P>0\). If \(P=0\), then \(Dw\le0\) and integration of its trace gives constancy.

Choose finitely many relatively compact holomorphic coordinate charts with uniform Euclidean comparison, using smaller interiors to cover \(S\). In one such chart write \(\Delta_e\) for the real Euclidean Laplacian. The upper bound \(Dw\le b\kappa\) gives \(\Delta_e w\le C b\). Also

\[
\int_S |Dw|_\kappa\,dV
\le \int_S(4b-\operatorname{tr}_\kappa Dw)\,dV
\le C P,
\tag{7}
\]

by summing positive and negative eigenvalues, the trace integral being zero. In particular each chart has \(\int|\Delta_e w|\le CP\).

We first have \(\int_S(w-m)\,dV\le CP\). For a center \(x\) in a chart, let \(A_x(r)\) be the Euclidean spherical mean. The divergence theorem gives

\[
A_x'(r)=\frac{1}{|\mathbb S^3|r^3}\int_{B_r(x)}\Delta_e w.
\]

Integrating the upper bound in \(r\) from zero and changing the order of integration gives \(A_x(r)\le w(x)+C P\) for all balls within the chart. The same upper bound holds for ball averages. To pass to the compact surface, choose a uniform small metric radius \(\rho\) so every \(B_{4\rho}^{\kappa}(x)\) lies in a comparable Euclidean chart ball centered at \(x\). The nonnegative function \(w-m\) has average over \(B_{4\rho}^\kappa(x)\) at most \(C(w(x)-m+P)\). Starting from a minimizing point, follow a path of length at most the diameter to any given point, dividing it into steps at most \(\rho\). If \(w-m\le C_j P\) at a point within \(\rho\) of one path node, the entire radius-\(\rho\) ball about the next node is in its radius-\(4\rho\) ball. Its average is bounded by \(C(C_j+1)P\), so it contains a point with that bound. A bounded number of steps and a finite covering give the claimed integral estimate.

The upper eigenvalue gives more than the trace bound. For \(\xi\) on the Euclidean unit sphere, take the circular mean of \(w(x+r e^{i\theta}\xi)\) in the complex line. In that plane the Laplacian equals four times the corresponding Hermitian Hessian entry. Averaging the radial Laplacian identity for the circles over \(\xi\) yields

\[
(rA_x'(r))'\le C r\,\operatorname{avg}_{\partial B_r(x)} b .
\tag{8}
\]

For centers in a smaller chart take a fixed admissible outer radius \(R>0\). Equation (7) bounds \(|R A_x'(R)|\) by \(C P\). Integrating (8) from \(r\) to \(R\), the right hand side is bounded by \(C\int_{B_R(x)}b(y)|y-x|^{-2}\,dy\le C P\). Thus \(rA_x'(r)\ge-CP\). Combining this lower bound with \(\int_{B_r(x)}(\Delta_e w)_+\le C P r^2\) gives

\[
\int_{B_r(x)}|\Delta_e w|\le C P r^2.
\tag{9}
\]

For clarity, an elementary argument converts (9) into (6). In a larger chart subtract the Euclidean Newton potential of \(\Delta_e w\) cut off to that chart, leaving a harmonic remainder on an interior chart. The potential has \(L^1\) norm at most \(CP\) there, by (7) and integrability of \(|x|^{-2}\). After subtracting \(m\), the harmonic remainder has \(L^1\) norm at most \(CP\), so its gradient on a smaller interior is bounded by \(CP\). The gradient of the potential has kernel of size \(C|x|^{-3}\). For a ball of radius \(r\) about \(x\), the sources within \(2r\) contribute at most \(C r\cdot CP r^2\) to the gradient integral on the ball by (9). Each dyadic outer shell of radius \(t\ge2r\) contributes at most \(C r^4 t^{-3} CP t^2\). The sum is at most \(CP r^3\). Sources beyond the fixed chart radius are controlled directly by (7). Hence

\[
\int_{B_r(x)}|\nabla_e w|\le CP r^3.
\]

Poincaré's inequality gives a mean oscillation bound \(C P\) on small coordinate cubes and all their subcubes. Cover by finitely many fixed such cubes. Within any one cube \(Q\), select the maximal dyadic subcubes where the average of \(|w-w_Q|\) exceeds \(2CP\), using \(w_Q=\operatorname{avg}_Q w\) with Euclidean measure. Their total volume is at most half, and on each the difference between its mean and the mean on the starting cube of this stage is at most \(16\cdot2CP\) by maximality. Outside these subcubes \(|w-w_Q|\le2CP\) almost everywhere. Repeating on the selected subcubes gives an exceptional fraction at most \(2^{-j}\) for oscillation exceeding \(C'(j+1)P\). The fixed initial averages differ from \(m\) by at most \(C''P\) by the integral bound. This proves (6) after volume comparison.

## Upper contact and reciprocal oscillation

At a maximum of \(w\), center a uniform coordinate ball of radius \(R\) and set \(U=-w+\delta |z|^2\), \(\eta=D|z|^2\), with fixed \(\delta>0\) small enough that \(\kappa\ge4\delta\eta\). All real slopes \(|\xi|<\delta R/4\) give an interior minimum of \(U-\xi\cdot z\). On their contact set \(E\),

\[
w\ge M-C,\qquad D^2_{\mathbb R}U\ge0,\qquad A=DU\ge0,\qquad
B=\kappa-2\delta\eta+2A>0.
\]

The slope ball is in the gradient image, so \(\int_E\det_{\mathbb R}D^2_{\mathbb R}U\ge c>0\) by the area formula. On this set (1) gives

\[
\sigma w^2dV
=-Dw\wedge B+\frac2w i\partial w\wedge\bar\partial w\wedge B
\ge2A^2-C\,dV,
\]

by expanding \((A-\delta\eta)\wedge B\). Hence \(\det_{\mathbb C}(U_{i\bar j})\le C(1+K M^2)\). For a nonnegative real Hessian \(T\), averaging it with \(J^TTJ\) increases its determinant by concavity of \(\log\det\) and continuity. The averaged Hessian has determinant \(16\det_{\mathbb C}(U_{i\bar j})^2\) in dimension two. Combining the area estimate with (6) proves (3), absorbing the fixed contact loss in \(1+P\). To see (4), in the case \(M>2m\) divide (3) by \(1+P\) and use \(\log(1+K M^2)\le\log(1+K)+2\log(1+P)+2\log(1+M/(1+P))\). The last logarithm is absorbed up to a fixed constant. The case \(M\le2m\) is immediate.

## Dependence of the sliding threshold on the source

This step quantifies the [sliding argument](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/sourced-scalar.md). For \(s>0\) let \(T=\sigma/s\), \(\rho=s/N,\ \tau=s/N^2\). Look for a standard solution \(V_N=N+s u\) with \(\langle u\rangle=0\). Write \(G_\rho(u)=\rho^{-1}\log(1+\rho u)\), extended by \(G_0(u)=u\). Its equation divided by \(s\) is

\[
Du\wedge\kappa+2\tau(DG_\rho(u))^2=T\,dV.
\tag{10}
\]

For \(N\ge C_1 L\), both \(\rho,\tau\) are uniformly small if \(C_1\) is large. The mean-zero Poisson inverse maps \(C^\beta\) to \(C^{2,\beta}\) with bounded norm. Apply it to the right hand side minus the nonlinear term, which has integral zero. On a fixed ball containing twice the linear norm bound for all \(\|T\|_{C^\beta}\le1\), the nonlinear expression before multiplication by \(\tau\) is uniformly bounded and Lipschitz for sufficiently small \(\rho\). Thus the map is a contraction. The family is continuous in \(N\), smooth in space by elliptic bootstrapping, and satisfies

\[
\|V_N-N\|_{C^{2,\beta}}\le C s,\qquad
V_N\kappa+4D\log V_N
=N[(1+\rho u)\kappa+4\tau DG_\rho(u)]>0.
\]

For any smooth solution \(v\) with \(\min v\ge C_2 L\) and \(C_2\) sufficiently large, start with \(V_{C_1L}\le v\) and increase the parameter up to a contact from below. Such contact exists by continuity and uniform divergence. At a contact put \(q=\log v-\log V_N\ge0\), so \(q=dq=0\), \(H=Dq\ge0\). Subtraction gives

\[
H\wedge(V_N\kappa+4D\log V_N)+2H^2=0.
\]

Thus \(H=0\). The interpolated linear equation for \(q\) is uniformly elliptic near contact, since both logarithmic two-jets there agree and the standard principal form is positive. Replacing the zeroth order coefficient by its nonpositive part gives the strong minimum principle for \(q\ge0\). The contact set is open and closed, forcing \(v=V_N\). The mean determines \(N\). When \(s=0\), comparing from below with the constant \(\min v\) proves constancy by the same argument.

Every additional solution at mean \(N\ge2 C_2 L\) therefore has \(M>1/(C_2 L)\) and \(m\le1/N<M/2\). Put \(x=LM\), so \(x\ge1/C_2\) and \(K M^2\le x^2\). From (3),

\[
\frac{x}{1+\log(1+x^2)}\le C(1+P)L.
\]

The left hand side is bounded below by a positive constant on this range, proving (5).

## Geometric scope

The constants are uniform over smoothly compact families of positive Kähler metrics on the same complex surface, by the coordinate comparisons and uniform Poisson estimates in the proof.

For an elliptic-translation-invariant solution on \(S\times C\) with \(S\) a K3 surface, let \(\omega=a\kappa+c_0E_C\) be the [invariant reduction](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/elliptic-k3.md), with \(\kappa^2=\kappa_0^2\). Use \(v=a/\alpha'\), so \(w=\alpha'/a\) and \(\sigma=|R_\kappa|^2-|F_{h_\kappa}|^2\). Suppose \(\kappa\) ranges in a smoothly compact family, \(s=\|\sigma\|_{C^\beta}\le s_*\) and \(P\le P_*\), where

\[
(1+P_*)\max(s_*,\sqrt{s_*})<c_0'
\]

with \(c_0'\) the uniform constant from (5). Then for sufficiently small \(\alpha'>0\) every such solution is the standard reference-base branch.

Indeed, the trace moment \(\int a\kappa\wedge\kappa_0=\int\kappa_0^2\) gives uniform two-sided bounds on \(\langle a\rangle\). Hence \(N=\langle a\rangle/\alpha'\) diverges uniformly. By (5) and the zero-source case one has \(a=\langle a\rangle+O(\alpha's_*)\) uniformly. If a sequence has \(\alpha'\to0\), any limiting base and limiting average satisfy \(\langle a\rangle_\infty[\kappa_\infty]=[\kappa_0]\) by all the harmonic moments, so the volume constraint and Ricci-flat uniqueness force \(\langle a\rangle_\infty=1,\ \kappa_\infty=\kappa_0\). This identifies the limit of every such sequence.

To see that the class is eventually exactly fixed, write the \(\kappa_0\)-harmonic representative of \([\kappa]\) as \(t\kappa_0+\gamma\), with \(\gamma\) primitive, and let \(\epsilon=\|\gamma\|_{L^2(\kappa_0)}\). Equal volume gives \(t=1+O(\epsilon^2)\). The scalar Poisson inverse applied to the volume equation by the implicit function theorem gives \(\kappa=t\kappa_0+\gamma+O_{C^0}(\epsilon^2)\), since the first variation in a primitive direction has zero wedge with \(\kappa_0\). Pairing the harmonic normalization with \(\gamma\) now gives \(0=-\int a|\gamma|^2\,dV+O(\epsilon^3)\), impossible for small positive \(\epsilon\) since \(a\to1\) uniformly. Hence the base is the reference for sufficiently small coupling and (10) fixes the only remaining scalar branch. These compact-family, small-source and upper-eigenvalue hypotheses are additional conditions. The argument does not remove them for general #99 data.
