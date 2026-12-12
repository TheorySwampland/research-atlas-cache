# An inverse trace condition restricted to the low volume side

## Statement

Use the [Atlas datum](../source.md) and write
\[
 r=(\omega^3/\omega_0^3)^{1/6},\qquad b=r^{-2}\omega,\qquad
 Z=\operatorname{tr}_g g_0,\qquad Z_b=r^2 Z,\qquad
 \mathscr L(x)=\log(e+x).
\]
There is \(\kappa_*>0\) depending only on the fixed datum with the following property. Fix \(A>0,\ \alpha>0,\ H_0>0\). There is \(\epsilon_0>0\) depending only on the datum and these constants such that every normalized solution satisfying
\[
 \boxed{\quad
 \int_{\{Z>A(1+r^\alpha),\ Z_b>H_0\}} Z_b^3\,dV_0\le\kappa_*,
 \qquad a(1+\|R_g\|_{\infty,g})<\epsilon_0
 \quad}
 \tag{1}
\]
is the local solution. Here \(a=\alpha'\). The proof is a paper derivation.

Several sufficient hypotheses follow.

* It suffices that the functions \(\mathbf 1_{\{Z>A(1+r^\alpha)\}} Z_b^3\) be **uniformly integrable** over the family of solutions being considered. The threshold can depend on a common modulus of uniform integrability. There is no positive power gain or logarithmic gain required. A uniform bound on \(\int_{\{Z>A(1+r^\alpha)\}} Z_b^3\mathscr L(Z_b)^\lambda\) for any \(\lambda>0\) is one example.
* In particular **any fixed \(L^{3+\delta}(dV_0)\) bound on the ordinary inverse trace \(Z\)** suffices for a curvature gap. Take \(\alpha>6/\delta\) in (1), since \(r^6 Z^3\le C Z^{3+6/\alpha}\) on the indicated set. If a bound on \(Z^{3+\delta}\) is available only where \(Z\ge\max(1,r^{\alpha_0})\) for some fixed \(\alpha_0>0\), take \(A\ge1,\ \alpha\ge\alpha_0\) with the same strict margin.
* A pointwise polynomial bound \(Z\le A(1+r^\alpha)\) is included as a special case.

No pointwise restriction on the smallest eigenvalue is imposed by the integral criterion. The small tail mass and curvature bounds are additional to the question. An arbitrary fixed \(L^3\) bound without tail control is not proved sufficient here.

We argue by contradiction with additional solutions and \(a(1+\|R_g\|_\infty)\to0\). The aim is a covering to which (22) in [the localized estimate](estimate.md) applies. For this we may rescale all tangent metrics by spatially constant factors, since the shape \(b\) is unchanged. We never apply a prescription of harmonic part to the rescaled metrics.

## Rescaling

Use the background average \(\fint\), and set
\[
 \ell=(\fint r^{-1}dV_0)^{-1},\quad 0<\ell\le1 .
\]
Indeed \(\fint r^2\le 1\) by the trace inequality and the prescribed harmonic part. Temporarily replace the variables by
\[
 \omega\gets\ell^{-2}\omega,\quad g\gets\ell^{-2}g,\quad
 r\gets r/\ell,\quad Z\gets \ell^2 Z,\quad a\gets a/\ell^2 .
\]
The differential equations are preserved since the Chern curvature forms are unchanged. In the new variables put
\[
 M=\|R_g\|_{\infty,g},\qquad \varepsilon=a M,\qquad
 T=\operatorname{tr}_0g,\qquad \rho=r^3,\qquad
 f=\rho^{-1}=e^u,\qquad d\mu=\rho\,dV_0 .
\]
Thus \(\varepsilon\to0,\ \fint r^{-1}=1\). We do not yet know that the rescaled \(a\) tends to zero. The integral in (1) still satisfies the same bound because the new exceptional set is contained in the old one. We have the pointwise inequalities
\[
 Z\ge 3r^{-2},\qquad T\le C r^6 Z^2 .
 \tag{2}
\]
The latter follows by multiplying \(r^6\), the determinant, by the two largest eigenvalues of the inverse and using the trace bound on that product.

## A joint weight for the scalar equation and two holomorphic sections

Let \(g_*\) be Ricci-flat Kähler in a fixed smooth compact family, with form \(\omega_*\) and curvature \(R_*\). Put
\[
 \begin{gathered}
 Z_*=\operatorname{tr}_g g_*,\qquad
 k=\operatorname{tr}_{g_*}g\, Z_*,\qquad
 j=\min(1,|\omega-\omega_*|_0),\\
 W=f^d Z_*^P k^t,\qquad d>0,\quad P\ge0,\quad 0<t\le t_0 .
 \end{gathered}
 \tag{3}
\]
The constants may depend on \(d,P\) and the family. Take \(t_0\) sufficiently small depending on these. Denote Chern torsion by \(\mathcal T\) in the exterior norm, mean tangent curvature by \(S=\Lambda_g(iR_g)\), and use
\[
 \sigma=I:\operatorname{End}(TX,g_*)\longrightarrow \operatorname{End}(TX,g).
\]
Its squared norm is \(k\). Let \(\pi\) be the orthogonal projection onto this holomorphic line and \(\beta=\nabla'\pi\). With all pointwise norms intrinsic unless indicated, define
\[
 \begin{split}
 (E_T,E_F,E_R,L^2,B^2)&=\int W\left(|\mathcal T|^2, |F_h|^2,
                  |R_g|^2,|\partial\log W|^2,|\beta|^2\right)d\mu,\\
 I&=\int WZ\,d\mu,\qquad I_j=\int j^2 W Z\,d\mu,\qquad
 \mathcal D=E_T+aE_F+L^2+tB^2 .
 \end{split}
\]
We claim
\[
 \mathcal D\le C\left(a E_R+(P+t)I_j\right).
 \tag{4}
\]

Indeed by [the metric identity](../comparison.md), HYM and the [primitive contraction inequality](estimate.md), (6), we have
\[
 \begin{gathered}
 \Delta_g u=|\mathcal T|^2+a|F_h|^2-a(|R_g|^2-|S|^2),\\
 S\ge -Ca|R_g|^2 I_{\rm id},\qquad
 |S|\le C\big(|\mathcal T|^2+a|F_h|^2+a|R_g|^2\big).
 \end{gathered}
\]
Here \(I_{\rm id}\) denotes the identity. In particular by \(|S|\le CM\), for small \(\varepsilon\)
\[
 |\mathcal T|^2+a|F_h|^2\le CM,\qquad |\partial u|\le C|\mathcal T|.
 \tag{5}
\]
Use the log norm identities for the holomorphic identity from \((TX,g)\) to \((TX,g_*)\) and for \(\sigma\), respectively. They give
\[
 \begin{split}
 \Delta_g\log Z_*&\ge -Ca|R_g|^2-Cj^2 Z,\\
 \Delta_g\log k&\ge |\beta|^2
           -C\big(|\mathcal T|^2+a|F_h|^2+a|R_g|^2+j^2 Z\big).
 \end{split}
 \tag{6}
\]
For the first identity the curvature from \(g\) has the positive sign and is averaged against a positive trace-one endomorphism. For the second the multiplier on \(S\) is the difference of the two normalized metric ratios as in [the lower bound calculation](lower.md), (8). In the terms coming from \(g_*\) the contracted curvature \(S_*^g=\Lambda_g(iR_*)\) has \(g_*\)-norm \(O(j Z)\), since \(S_*^{g_*}=0\). Also \(\operatorname{tr} S_*^g=0\) by Ricci flatness. The coefficient from the first section is \(g^{-1}g_*/Z_*\) up to sign, and subtracting \(I_{\rm id}/3\) gives \(O(j)\) in the fixed norm. For the second section the difference of the normalized ratios is already \(O(j)\). This accounts for both powers in \(j^2 Z\).

Add the scalar identity, \(P/d\) times the first inequality in (6) and \(t/d\) times the second. The left side is exactly \(\Delta_g\log W/d\). Integrating against \(W d\mu\) gives \(-L^2/d\) by the divergence identity from balance. Absorb the small losses in the coefficients of \(|\mathcal T|^2,a|F_h|^2\) by choosing \(t_0\) small. This proves (4), with no separate estimates for the mixed logarithmic derivatives.

## Two curvature estimates

The first, valid without a lower bound on \(M\), is
\[
 E_R\le C\left[
 M(E_T+L^2+B^2+I)+\varepsilon^2 E_R+\varepsilon E_F
 \right].
 \tag{7}
\]
The second is used only for \(M\ge 1\). It reads
\[
 E_R\le C\left[
 1+M(E_T+L^2+B^2+I_j)+\varepsilon^2 E_R+\varepsilon E_F
 \right].
 \tag{8}
\]
These are versions of [the weighted curvature argument](../integral-distortion.md). We detail the weights, the choice of curvature in the Bianchi test and the origin of the constant term.

First the squared integrals of \(S\) and \(i\partial\bar\partial\omega\) in \(W d\mu\) are bounded by
\[
 C(ME_T+\varepsilon^2 E_R+\varepsilon E_F)
\]
by the metric equation, anomaly and (5). The Hodge argument of [the flat calculation](../flat.md), (6), with \(H=i(\partial-\bar\partial)\omega\) tested against \(f W H\), gives
\[
 \int W|\nabla\mathcal T|^2d\mu
 \le C\left[M(E_T+L^2)+\varepsilon^2 E_R+\varepsilon E_F\right].
 \tag{9}
\]
Indeed \(d^*H=O(|\mathcal T|^2)\) by balance, the \(dH\) term is covered by the second derivative bound and the density derivative costs \(CM(E_T+L^2)\). The Levi-Civita curvature error uses
\(|\operatorname{Rm}_g|\le C(|R_g|+|\nabla^{\rm LC}H|+|\mathcal T|^2)\), absorbing a fraction of the derivative square as there.

For the Hom bundle of \(\sigma\), let \(\mathcal R_t,\mathcal R_s\) denote the target and source curvature actions. Use \(Y^\perp=(1-\pi)Y\pi\). The [projection identity](../relative-flag.md) is
\[
 (\nabla_{\bar j}\beta_i)^\perp
       =-(\mathcal R_t-\mathcal R_s)_{i\bar j}^\perp .
\]
For (7) test everywhere against \(\mathcal R_t^\perp\) with weight \(W d\mu\). In the two integrations by parts of [the integral comparison](../integral-gap.md), the source costs at most \(CM I\) through the products of source and target curvature or mean. Indeed the target is \(O(M)\) and the source is \(O(Z)\), and the differential Bianchi identity is applied only to the target. The derivative of the projection costs \(C M B^2\). The torsion term involves only the projected curvature after contraction on base indices, so costs an absorbable fraction of its square and \(C M B^2\) by (5). Each derivative of the weight costs \(C M L B\). The target mean square was estimated before (9).

The largest singular column of \(\sigma\) in simultaneous ordered frames is a fixed fraction of its norm with target direction \(E_{13}\). The projected commutator with that direction detects the three strict lower entries as in the [intrinsic power estimate](../integral-distortion.md). Adjoint symmetry, interchange of holomorphic curvature indices at cost \(\nabla''\mathcal T\), and the mean give the remaining entries as in (8) of [the flat calculation](../flat.md). This proves (7). In particular no lower bound for \(M\), and no term independent of \(M\) in the coefficient of \(I\), entered the argument.

For (8) choose a small fixed \(b_0<1/4\) so that the metrics are uniformly comparable when \(|\omega-\omega_*|_0\le 2b_0\). On this range
\[
 |\nabla^0(\omega-\omega_*)|_0\le C(|\beta|+|\mathcal T|+j).
 \tag{10}
\]
Indeed the off-line part of the commutator action controls the connection difference modulo the scalar matrices by the argument of [the lower bound calculation](lower.md), (9). The trace of the difference is \(-2\partial u\) since \(g_*\) is Ricci-flat. Changing the comparison derivative to \(\nabla^0\) contributes \(O(j)\). The same argument applies with a range-dependent constant on any fixed region of uniform comparability.

Use a low cutoff equal to one up to \(b_0\) and zero by \(2b_0\), and a high cutoff equal to one from \(b_0\) and zero up to \(b_0/2\). Their squared derivative integrals in \(W d\mu\) cost \(C(B^2+E_T+I_j)\) by (10), since \(Z\) is bounded below on this transition. On the high cutoff repeat the target test with its square in the weight. The source now costs \(CM I_j\) since \(j\ge b_0/2\). The two cutoff derivatives cost \(CM(B^2+E_T+I_j)\) using the target bound. On the low cutoff test against the **full difference** \((\mathcal R_t-\mathcal R_s)^\perp\) with the cutoff squared, applying Bianchi to that difference. Its norm is \(O(M)\) since \(M\ge1\) and the metrics are comparable. Its projected mean square is bounded by the earlier mean estimate plus \(C I_j\) since \(S_*^g=O(j)\) here. All derivative costs satisfy the same bounds as on the high cutoff. The projection controls the tracefree part of the curvature difference in this region by the commutator argument of (10), applied to each curvature coefficient. The scalar part is recovered by interchange and mean as above. In detail, off-diagonal entries are already controlled, so for a diagonal entry with holomorphic base index different from the endomorphism index, interchange gives an off-diagonal entry plus the derivative of torsion. The case with both indices equal follows by the mean. The reference obeys the exact Kähler interchange. Passing from the squared difference to the full square here adds at most \(C\), because the reference is smooth and \(W d\mu\) is uniformly bounded on the comparable region. This proves (8).

It follows from (4), (7) and \(B^2\le\mathcal D/t\) that, for \(\varepsilon/t\) sufficiently small,
\[
 \mathcal D\le C(P+t+\varepsilon)I.
 \tag{11}
\]
When \(M\ge1\), (8) gives instead
\[
 \mathcal D\le C\left[a+(P+t+\varepsilon)I_j\right].
 \tag{12}
\]
For either absorption multiply the curvature estimate by \(a\), absorb the \(\varepsilon^2 a E_R\) term first, and then absorb \(C(\varepsilon/t+\varepsilon)\mathcal D\). Constants in (11)–(12) are uniform as \(t\downarrow0\) for fixed \(d,P\).

## Negative moments after normalization

For every sufficiently large fixed \(N\) we claim that on a tail
\[
 \int r^{-N}(1+Z)^{40} dV_0\le C_N .
 \tag{13}
\]
This finite exponent will suffice for all subsequent estimates. On each \(\{r\le R_0\}\) with \(R_0\) fixed it gives uniformly bounded fortieth moments of \(Z\). The proof uses an auxiliary potential in the weight, and requires only exponential integrability of that potential.

Use \(g_*=g_0,\ P=80\), take \(t=1\), and choose \(d\) sufficiently large. The argument of (4) allows this \(t\) since the adverse terms from \(\Delta_g\log k\) have coefficient \(1/d\) there. Fix \(0<\delta<1\) so small that
\[
 \sup_{\phi}\int e^{-\delta\phi}dV_0\le C,
\]
where \(\omega_0+i\partial\bar\partial\phi>0,\ \sup\phi=0\). This is [positivity of Tian's alpha invariant](https://arxiv.org/pdf/0801.4179#page=45) on the fixed compact Kähler manifold.

Let \(L_0>1\) be a fixed large constant chosen below using only the datum. Make \(\kappa_*\) sufficiently small that \(2\kappa_* L_0^3\le\operatorname{Vol}_0(X)\). Take \(J\) so large that \(H_0^3\operatorname{Vol}_0(X)/J\le\kappa_*\). Use a smooth cutoff \(0\le\zeta\le1\) supported where
\[
 Z>A(1+r^\alpha),\qquad (Z_b>H_0\ \text{or}\ r^{-1}>J),
\]
and equal to one on the corresponding set with \(A,H_0,J\) all doubled. We have \(\int\zeta Z_b^3 dV_0\le2\kappa_*\) by (1) and \(\fint r^{-1}=1\). Solve the background complex Monge–Ampère equation with smooth positive density \(1+L_0^3\zeta Z_b^3\) divided by its background mean, which lies in \([1,2]\). Normalize the potential by \(\sup\phi=0\). The arithmetic and geometric mean inequality gives
\[
 \Delta_g\phi\ge c L_0 \zeta^{1/3} Z-Z
\]
for a dimensional \(c>0\), since \(Z_b=r^2 Z\).

Put \(\widehat W=e^{\delta\phi} W\) and use hats on the corresponding energies and \(I\), with \(\widehat L^2=\int\widehat W|\partial\log\widehat W|^2d\mu\). Apply the proof of (4) directly to \(\Delta_g\log\widehat W\) without dividing by \(d\). The integrated gradient is exactly \(-\widehat L^2\). The added term is \(\delta\Delta_g\phi\). With the choice of large \(d\) this gives
\[
 c_1 d(\widehat E_T+a\widehat E_F)+
 \widehat L^2+\widehat B^2+
 c\delta L_0\int\zeta^{1/3}\widehat W Z\,d\mu
 \le C_1 \widehat I+C_d a\widehat E_R .
\]
Here \(C_1\) is independent of \(d,L_0\) since only the two section equations and \(\delta\Delta_g\phi\) have a negative source proportional to \(Z\), and \(P,t\) are fixed. In (7) the only derivative of the weight occurs through its full logarithmic gradient, so (7) holds with hats and the same constant. Using it and absorbing for small \(\varepsilon\), with \(d\) fixed, gives
\[
 c\delta L_0\int\zeta^{1/3}\widehat W Z\,d\mu\le (C_1+1)\widehat I .
 \tag{14}
\]
No oscillation or separate derivative bound on \(\phi\) is used.

Choose \(L_0\) with \(c\delta L_0>2(C_1+1)\). Thus the part of \(\widehat I\) where \(\zeta=1\) is at most half its total. Where \(\zeta<1\), either \(Z_b\le 2H_0,\ r^{-1}\le 2J\), or \(Z\le2A(1+r^\alpha)\). In the first case \(W Z\rho\) is bounded by \(Z=r^{-2}Z_b,\ k\le C Z_b^3\), and \(d\ge1\). In the second case \(r\) is bounded below by (2) and
\[
 W Z\rho\le C r^{3-3d+6} Z^{P+1+3}
\]
is bounded if \(d\) is sufficiently large. Since \(\phi\le0\), we get \(\widehat I\le C_d\).

Finally
\[
 \int (W Z\rho)^{1/2}dV_0
 \le \widehat I^{1/2}\left(\int e^{-\delta\phi}dV_0\right)^{1/2}\le C_d' .
\]
Since \(k\ge9\), this proves (13) with \(N=(3d-3)/2\) on \(Z\ge1\). On \(Z<1\) use the lower bound for \(r\) in (2). The factor \(e^{\delta\phi}\) was used only to derive (13). Below all weights are the original ones from (3).

## Scale and a Kähler limit

For \(P=0\) or \(P=5\), choose \(d\) sufficiently large. Then (2), (13) and uniform equivalence of the references to \(g_0\) give
\[
 \|W Z\rho\|_{L^4(dV_0)}\le C
 \tag{15}
\]
uniformly for \(0<t\le t_0\le1\). Indeed this density is bounded by \(C r^{3-3d+6t} Z^{P+1+3t}\). Split into \(r\le1\) and \(r\ge1\) and use (13) with the two endpoints for the power of \(r\), and \(4(P+4)\le 40\).

Use \(P=0,\ g_*=g_0,\ t\to0,\ \varepsilon/t\to0\) in (11). With \(N=3d-3\) large we obtain
\[
 \int r^{-N}|\mathcal T|^2 dV_0=o(1),\qquad
 \int r^{-N}T\,dV_0\le C .
 \tag{16}
\]
For the latter use \(T\le C r^6 Z^2\) and (13). Thus \(\int|d(r^{-N})|_0dV_0=o(1)\) by Cauchy–Schwarz, using (5) and \(|\xi|_0\le\sqrt T|\xi|_g\) on covectors. Poincaré and (13) give convergence of \(r^{-N}\) in \(L^1\) along a subsequence to a finite constant at least one, by \(\fint r^{-1}=1\). The same normalization then forces the constant to equal one, since \(N>1\). In particular
\[
 r\to1\quad\text{in measure}.
 \tag{17}
\]

For the case \(M\to\infty\) we will need a stronger compactness assertion. We prove that on a subsequence
\[
 \omega\to\eta\quad\text{in measure for a smooth Ricci-flat Kähler form }\eta.
 \tag{18}
\]
There is no specified class at this point.

First take a smooth cutoff \(\chi(r)\) supported in a fixed compact subinterval of \((0,\infty)\) and identically one near \(1\). On its support \(T,Z\) have bounded twentieth and fortieth moments respectively by (2), (13). Cut \(\chi\omega\) further by a smooth function of \(Z/J\), equal to one up to one and zero from two on. For each fixed \(J>1\) the resulting forms have uniformly bounded \(W^{1,2}\) norms. Indeed on their support the metrics are uniformly comparable, (10) applies with a range-dependent constant, and (11), (15) give a bound on \(E_T+B^2\) with \(P=0\) and **fixed** positive \(t\). The cutoff derivatives are bounded there by the same derivative estimate. By Rellich and diagonal extraction these cut forms converge in measure on a subsequence for all positive integer \(J\). The measure of the omitted part within \(\operatorname{supp}\chi\) is uniformly small for large \(J\). Thus \(\chi\omega\) converges in measure, and in \(L^p\) for every \(1\le p<20\) by the moment bounds. By (17) this is also the measure limit of \(\omega\). Denote it by \(\eta\).

The limit is a positive Hermitian form almost everywhere, \(\eta^3=\omega_0^3\) there, by (17) and continuity of determinant. Its trace and inverse trace lie in \(L^{20}\) and \(L^{40}\) respectively by Fatou. Also \(d\eta=0\) distributionally. Indeed \(|d(\chi\omega)|_0\le C_\chi T^{3/2}|\mathcal T|_g\) on the support, so the \(L^1\) norm tends to zero by (16) and the moments there.

Here is a regularization argument to justify smoothness even though no uniform pointwise lower metric bound is known. Let \(P_s\) be scalar heat flow at \(g_0\), and \(Q_s,U_s\) the rough connection and Hodge heat flows on real \((1,1)\)-forms respectively. The Hodge flow preserves type and closedness by Kähler Hodge theory. Fix \(p=8\). For \(0<s\le1\) we have
\[
 \|P_s b_1\|_\infty\le C s^{-3/p}\|b_1\|_p,\qquad
 \|U_s\eta-Q_s\eta\|_\infty\le C s^{1-3/p}\|\eta\|_p .
\]
For the first bound one may use the scalar heat kernel estimate, or interpolate the \(L^1\)-to-\(L^\infty\) bound \(Cs^{-3}\) with the supremum contraction. The former follows by applying
\(\|v\|_2^{8/3}\le C\|v\|_1^{2/3}(\|\nabla v\|_2^2+\|v\|_2^2)\)
from Sobolev to \(v=e^{-s}P_s b_1\), integrating the squared \(L^2\) decay inequality and using duality and the semigroup property. The rough flow is dominated in norm by \(P_s\) by the scalar maximum principle. The Hodge flow differs by a bounded curvature term by Weitzenböck, hence is dominated by \(e^{Cs}P_s\). Duhamel's formula and the first bound give the second.

The rough flow preserves semipositivity by the tensor maximum principle, since parallel transport preserves the cone. This extends to \(L^p\) data by approximation in local unitary frames, using nonnegative mollifiers and a partition of unity. Write \(H=\operatorname{tr}_\eta g_0\). Then \(\eta\ge H^{-1}\omega_0\) almost everywhere and
\[
 Q_s\eta\ge (P_s H^{-1})\omega_0
          \ge (P_s H)^{-1}\omega_0\ge c s^{3/p}\omega_0 .
\]
We used parallelness of \(\omega_0\) and Jensen's inequality for the positive scalar heat flow preserving constants. Thus \(U_s\eta\) is positive for small \(s>0\), since \(1-3/p>3/p\). Its cohomology class is constant by closedness and heat evolution. The class is Kähler and \(U_s\eta\to\eta\) in \(L^8\).

Let \(\eta_0\) be the smooth Ricci-flat representative in this class. Integrating cubes by approximation gives \(\eta_0^3=\omega_0^3\), since the two smooth Ricci-flat volume forms are proportional. Likewise \(\int\eta\wedge\eta_0^2=\int\eta_0^3\). The pointwise arithmetic and geometric mean inequality with the equal determinants forces \(\eta=\eta_0\) almost everywhere. This proves (18).

## A relative estimate on the high curvature subsequence

After taking a subsequence, either \(M\) is bounded or \(M\to\infty\). For the latter case \(a\to0\) in the rescaled variables, and we now prove
\[
 \int_{\{R_1\le r\le 2R_1\}} (1+Z^5)|\mathcal T|^2dV_0\le Ca
 \tag{19}
\]
for any fixed \(R_1>1\). Limits and comparisons below use the rescaled metric throughout.

Use the Ricci-flat Kähler family \(\omega_*(\xi)\) with harmonic projection \(H_\eta\omega_*=\eta+\xi\) for small real harmonic \((1,1)\)-forms \(\xi\) at \(\eta\), with \(\omega_*(0)=\eta\). It depends smoothly on \(\xi\) by the scalar Monge–Ampère implicit function theorem. Take \(\vartheta\) a smooth function of \(|\omega-\eta|_0\), one up to \(b_0/4\) and zero from \(b_0/2\) onwards, with \(b_0\) as in (10) for this family. By (18), \(\vartheta\to1\) in measure. Choose \(\xi=o(1)\) so that
\[
 H_\eta\big[\vartheta(\omega-\omega_*)\big]=0.
 \tag{20}
\]
Indeed the left side at zero tends to zero by boundedness on the cutoff and convergence in measure. Its derivative is \(-I_{\rm id}+o(1)\) uniformly on a small parameter ball by the harmonic normalization and uniform bounds on the family. Adding the left side to the parameter therefore gives a contraction on this ball eventually. This choice is independent of \(t,d,P\).

Use \(v=\omega-\omega_*,\ z^2=\int j^2dV_0\). Thus \(z\to0\). We claim
\[
 z^2+\|j\|_{L^3(dV_0)}^2\le Ca.
 \tag{21}
\]
For \(P=0\) and \(d\) large enough for (15), we have
\[
 \|j\|_3^2\le C(z^2+E_T+B^2),\qquad
 I_j\le \tau (E_T+B^2)+C_\tau z^2
 \tag{22}
\]
for any \(\tau>0\), uniformly in \(t\le t_0\). Indeed use the Lipschitz function \(\min(|v|_0,b_0/8)\) comparable to \(j\), whose fixed squared derivative integral is bounded by (10). The weights are uniformly comparable to one on the derivative support. Sobolev gives the first assertion. By (15) and Hölder, \(I_j\le C\|j\|_{8/3}^2\), and interpolation between two and three proves the second.

Suppose on a subsequence that \(z^2/a\to\infty\). Choose
\[
 t=\sqrt{\varepsilon}+\sqrt{a/z^2}.
\]
Then \(t\to0,\ \varepsilon/t\to0,\ a/t=o(z^2)\). Equation (12) gives
\[
 E_T+B^2\le C\big(a/t+I_j\big)
\]
and (22) with small \(\tau\) gives \(E_T+B^2+I_j\le Cz^2\). Returning to (12) without dividing by \(t\) gives \(E_T=o(z^2)\).

We give the resulting harmonic contradiction. The support of \(\vartheta\) is contained in \(\{|v|_0\le b_0\}\) on a tail. Its transition has volume \(O(z^2)\), since \(\omega_*-\eta=o(1)\) uniformly and \(j\ge c>0\) there. By (10),
\[
 \|d\vartheta\|_{2,0}=O(z),\qquad
 \|\vartheta v/z\|_{W^{1,2}(g_0)}\le C .
\]
Here the derivative of \(\omega_*-\eta\) in the transition is uniformly bounded. The \(L^2\) norm of \(\vartheta v/z\) tends to one. Indeed \(\|j/z\|_3\le C\) by (22), the set where \(\vartheta\ne1\) has vanishing volume and \(j=|v|_0\) on the support. Extract a nonzero strong \(L^2\) limit \(v_\infty\). Its harmonic projection vanishes by (20).

The exterior derivative of \(\vartheta v/z\) tends to zero in \(L^1\), using \(E_T=o(z^2)\) on the comparable support, \(d\omega_*=0\), and \(\|v\|_{2,\operatorname{supp}d\vartheta}=O(z)\) on the cutoff transition. The same estimate holds for the derivative of \(\vartheta(u-u_*)/z\), where \(u_*=\log(\|\Omega\|_*/\|\Omega\|_0)\) is spatially constant. This uses (5), and \(|u-u_*|\le Cj\) on the support. By the determinant expansion,
\[
 \frac{\vartheta(u-u_*)}{z}
       =-\frac12\operatorname{tr}_*\left(\frac{\vartheta v}{z}\right)+o(1)
       \quad\text{in } L^1(dV_0),
\]
since the integral of the unscaled quadratic remainder is \(O(z^2)\). Thus \(v_\infty\) is closed with constant \(\eta\)-trace. The Kähler star identity makes it co-closed, hence harmonic, a contradiction.

We have \(z^2=O(a)\). Take \(t>0\) small and fixed in (12), still with \(P=0\). Dividing by \(t\) as before and using (22) gives \(E_T+B^2\le Ca\) and proves (21). Finally use \(P=5\) in (3), with \(d\) large enough for (15) and \(t\) small and fixed. By Hölder and (21), \(I_j\le C\|j\|_{8/3}^2\le Ca\) for this new weight too. Equation (12) gives \(E_T\le Ca\). On any fixed \(r\)-annulus the density \(W\rho\) is bounded below by a positive constant times \(1+Z^5\) by (2), (3) and uniform equivalence of \(g_*,g_0\). This proves (19).

## Covering by two derivative estimates

Take \(R_1>1\) fixed and let \(F\) be a smooth function of \(r\) equal to zero up to \(R_1\) and one from \(2R_1\) onwards, between zero and one. By (17), \(F\to0\) in fixed \(L^1\). Put \(m=1+M\) in the rescaled variables. We claim that the positive measure
\[
 d\nu=\left(m|dF|_0^2+m^{-1/2}|dF|_0^5\right)dV_0
 \tag{23}
\]
has total mass tending to zero. On the transition annulus (2), (5) give
\[
 |dF|_0\le C\sqrt T\,|\mathcal T|_g\le C Z\,|\mathcal T|_g .
\]
If \(M\) is bounded, \(|dF|_0\le C Z\) there, its support has volume tending to zero and (13) supplies higher fixed moments on the annulus. This proves the claim without requiring the rescaled \(a\) to be small. If \(M\to\infty\), (19) gives \(\int|dF|_0^2dV_0\le Ca\). Moreover \(\int |dF|_0^5dV_0\le C a M^{3/2}\) by (5), (19). Hence the mass in (23) is at most \(C a m\to0\).

For completeness take a fixed small background radius \(s_0\) within a uniform coordinate scale. At any point \(x\) suppose
\(\nu(B_0(x,s))\le c s^2\) for all dyadic radii \(s=2^{-i}s_0\), \(i\ge0\). The difference of averages of \(F\) on the balls of radii \(s,s/2\) is bounded by \(C s(\fint_{B_s}|dF|_0^p)^{1/p}\) by Poincaré and uniform volume comparison. By (23) this is at most
\[
 \begin{cases}
 C c^{1/2}(\sqrt m\,s)^{-1},&s\ge m^{-1/2}\quad (p=2),\\
 C c^{1/5}(\sqrt m\,s)^{1/5},&s<m^{-1/2}\quad (p=5).
 \end{cases}
\]
The sum is less than \(1/2\) for small fixed \(c\), uniformly in \(m\). The average at \(s_0\) tends uniformly to zero. Thus every \(x\) in the compact set \(\{r\ge 2R_1\}\) has a ball of radius \(s\) with \(\nu(B_0(x,s))>c s^2\). Take a finite subcover, select disjoint balls greedily in order of decreasing radius and triple the selected radii. The enlarged balls cover the set and the sum of their squared radii is at most \(9\nu(X)/c=o(1)\).

Outside this covering \(r\le2R_1\), so by (13) the integral of \(Z_b^3\mathscr L(Z_b)^4\) there is bounded, for instance by a constant times the integral of \(1+Z^4\) on this range. Return to the original variables. The covering and exterior integral are unchanged, and the original \(a(1+\|R_g\|_\infty)\) tends to zero. The assumptions of (22) in [the localized estimate](estimate.md) now hold, including the radius bound since the squared-radius sum tends to zero. That result gives equality to the local pair, contradicting the choice of additional solutions.

The proof does not supply (1) for arbitrary Atlas solutions. In particular it leaves open concentration of the cubed normalized inverse trace on the regions where \(Z\) exceeds every prescribed polynomial in the volume scale, as well as the regime in which the curvature product is not small.
