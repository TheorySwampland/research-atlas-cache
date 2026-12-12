# A curvature gap when the inverse metric grows polynomially in the volume density

## Theorem

Fix the [Atlas datum](../source.md), a real number \(p\ge0\) and a finite \(C_0>0\). Write
\[
 \rho=(\omega^3/\omega_0^3)^{1/2},\qquad Z=\operatorname{tr}_g g_0 .
\]
There is a constant \(\epsilon_0(D,p,C_0)>0\) such that every smooth normalized solution satisfying
\[
 \boxed{\quad Z\le C_0\rho^p,\qquad a(1+\|R_g\|_{\infty,g})<\epsilon_0(D,p,C_0)\quad}
 \tag{1}
\]
is the perturbative pair. The first assumption includes a uniform lower metric bound at \(p=0\); no upper trace or higher moment is then required. It allows a collapsing eigenvalue if the volume density grows sufficiently rapidly. It also includes any fixed positive lower bound on the product of the two smallest eigenvalues. Indeed in that case \(\lambda_1\le C\rho^2\) for the largest eigenvalue, and \(1/\lambda_3\le C\lambda_2\le C\rho^2\) for the smallest.

The key is to apply a capacity estimate to **every** measure with a two-dimensional ball growth bound. This rules out concentration at a limiting Kähler class where stability might fail. We use only the Ricci-flat comparison in [the lower-bound proof](lower.md), through its (24), and the [localized estimate](estimate.md), (22). The later comparison of gauge connections in the possibly displaced class is unnecessary.

## Polynomial version of the weighted comparison

Assume for contradiction that there are additional solutions satisfying the first bound of (1), with \(\epsilon=a m\to0,\ m=1+\|R_g\|_{\infty,g}\). Set \(T=\operatorname{tr}_0 g,\ r=\rho^{1/3},\ f=\rho^{-1}\) and \(d\mu=\rho\,dV_0\). Pointwise,
\[
 \rho\ge c>0,\qquad T\le C\rho^2 Z^2\le C\rho^{2+2p},
 \qquad k\le C T Z\le C\rho^{2+3p}.
 \tag{2}
\]
The lower bound follows from \(Z\ge3\rho^{-2/3}\). As before, \(\int T\,dV_0=3\operatorname{Vol}_0(X)\). Here \(p\) is the fixed growth exponent. The log volume difference also called \(p\) in the lower-bound proof is just \(\log(f/f_*)\) there and is written out below. The quantity \(k\) is the two-trace product in (6) of [the lower-bound proof](lower.md) for uniformly comparable starred metrics.

We record explicitly the changes needed in that proof. Use only Ricci-flat Kähler references \(g_*\), initially \(g_0\) and subsequently in a fixed small smooth family. Then \(D\omega_*=0,\ f_*\) is spatially constant. With \(D=i\partial\bar\partial\), the weight is still
\[
 w=(f/f_*)^\gamma(k/9)^t .
\]
Take \(0<t\le t_0<1/4\). For example choose \(\gamma=5+5p\), and for the auxiliary weight in the proof of (12) use \(\gamma'=2\gamma,\ t=t_0\). By (2),
\[
 w\rho(1+Z^2)\le C ,
 \tag{3}
\]
and the auxiliary weight divided by any of the first weights is bounded above. Both are comparable to positive constants on any fixed compact range of positive definite matrices. For all references in use the weighted \(y\) of (6) there is simply the weighted norm of \(d\omega\), since \(d\omega_*=0\). Changes by fixed constant factors in the torsion norm are immaterial.

* Equations (7)–(12) there hold. In (7) the starred log volume has zero derivative, and in (10) the high source integral costs at most \(C\int_V w Z d\mu\le C z^2\) by (3). Low derivative control, uniform in \(t\), uses the auxiliary weight ratio just noted.
* For (13), replace the global projected test on the high region by the projected **target** test in [the two-region calculation](../integral-gap.md), with weight \(w\). The Hodge calculation uses only (4) of the lower-bound proof, (11) there and the comparable transition layer. On the low region both curvature operators are \(O(m)\). On the high region only the target operator and target mean are used for the two Bianchi integrations. The initial source pairing and the source mean pairing at the end cost \(Cm\int_V w Z d\mu\le Cm z^2\), with the same bound on the transition. The differentiated weight costs \(CmLB\) in the notation of (11) there. The large singular column gives off-diagonal target control without a source term; the remaining entries follow by adjoints and torsion interchange. Consequently (13) holds with constants depending also on \(p,C_0\).
* For (14)–(15) there is just the absolute pairing \(\int D\omega\wedge w f\omega\). All reference derivative costs in (15) vanish. Namely the cross term of the weight is the left-hand pairing in the second inequality of (11) there. The original unstarred HYM sign is used later.

## Recovering one smooth limit

Instead of (17) of [the lower-bound proof](lower.md) use (2) of [the absolute power estimate](../integral-distortion.md) with \(d=1-3\gamma,\ t=\sqrt\epsilon,\ g_*=g_0\). Its right side before the small factor is bounded by (3). We obtain
\[
 \int \rho^{1-\gamma}(k/9)^t
       \left(|\mathcal T|_g^2+|d\log\rho|_g^2\right)dV_0=o(1).
\]
Thus the fixed \(L^1\) norm of \(d(\rho^{(1-\gamma)/2})\) tends to zero by Cauchy–Schwarz with \(\int T\,dV_0\). The scalar is bounded above by (2). By Poincaré it tends on a subsequence in measure to a constant. This constant is positive since \(\rho^{2/3}\le T/3\) has bounded integral. Hence \(\rho\to\rho_\infty\in(0,\infty)\) in measure.

Use the same cutoff in volume as in the lower-bound argument. Its support is a comparable metric range by (2). To obtain the uniform \(W^{1,2}\) bound for the cut form use (8)–(12) with any fixed admissible \(\gamma,t\) as above, for which \(\int w|\mathcal T|_g^2d\mu\) is bounded. The latter follows, for example, by applying the absolute power estimate first with \(\gamma_1=3+3p<\gamma\) in place of \(\gamma\). Its right side is bounded since \(1-\gamma_1+p+t(2+3p)<0\) on a tail. Its weight dominates a fixed multiple of \(w\) for \(t\le t_0\) by \(\gamma-\gamma_1>t_0(2+3p)\). This yields a bounded full derivative on the support by (9) and the first part of (11) there. The cut exterior derivative tends to zero. It follows exactly as after (17) there that \(\omega\) converges in measure to a bounded, uniformly positive, closed form with constant volume, hence to a smooth Ricci-flat Kähler metric \(\eta\) in measure. No assertion about stability in this class is used.

Modulate the **Ricci-flat** family near \(\eta\) by (18) of the lower-bound proof. Its cutoff is supported entirely on a comparable range. Hence (19) there, \(z\le C y\), holds uniformly for all \(0<t\le t_0\). Fix \(t\) small and use (20) and the first comparison giving (24) there. In detail,
\[
 \begin{aligned}
 \mathcal R&\le C_t(J+m(y^2+z^2)),\\
 J&\le C\epsilon^2(\mathcal R+1)+C\epsilon E_F,\\
 c y^2+a E_F&\le C a(\mathcal R+1),
 \qquad E_F=\int w|F_h|_{g,h}^2d\mu .
 \end{aligned}
\]
In the second line the intrinsic pointwise gauge estimate holds with no reference bound, and the starred curvature occurs only on the comparable region. Thus
\[
 \boxed{\quad y^2+z^2\le C a .\quad}
 \tag{4}
\]

## The size of the region of large volume

The pointwise torsion estimate now gives a global Lipschitz bound on a different reciprocal:
\[
 |d(\rho^{-1-p})|_0
 \le C\rho^{-1-p}\sqrt{T}\,|d\log\rho|_g\le C\sqrt m .
 \tag{5}
\]
Choose a fixed \(R_1\) sufficiently large that \(r\ge R_1/2\) implies \(j=1\). Let \(F\) be a smooth cutoff of \(r\), zero up to \(R_1/2\) and one above \(R_1\). Its transition has comparable metrics by (2), so
\[
 \int (F^2+|dF|_0^2)dV_0\le C(y^2+z^2)\le Ca.
 \tag{6}
\]
By (5), \(F\) is one on each ball of radius \(s=c_1/\sqrt m\) about a point of \(E=\{r\ge2R_1\}\), with fixed small \(c_1>0\).

Let \(\nu\) be **any** positive finite measure supported on \(E\) satisfying \(\nu(B(x,t'))\le C_1(t')^2\) for all \(t'\ge s\), with \(C_1\) fixed. The smoothing at scale \(s\) in (23) of [the capacity calculation](lower.md) uses just this growth, not the closedness or origin of that measure. The ball estimate for the smoothed measure at \(t'\le s\) follows directly from its density \(O(s^{-4})\). Thus by Fubini, (23) there, and (6),
\[
 \nu(E)\le C\int F^2d\nu_s\le C s^{-2}a\le C am .
 \tag{7}
\]

Here is the finite version of the covering argument to avoid any issue of uniformity in \(E\). Use finitely many closed coordinate cubes with uniform metric comparison covering \(X\). In each cube use dyadic subcubes down to a side length smaller than a fixed small multiple of \(s\), retaining those meeting the compact set under consideration. Assign to each bottom cube meeting the set the cost equal to its squared side length and to empty cubes cost zero. Inductively assign each larger cube the smaller of its own squared side length and the sum of the costs of its children. The root cost is realized by a finite covering. Also it is the total mass of a positive measure on that part of the set, with the mass assigned through each retained cube at most its squared side length. Indeed at each split distribute the assigned mass among the children up to their costs, and place each final mass at a point of the set in the corresponding cube. Boundary ties may be assigned arbitrarily. For any ball of radius \(t'\ge s\), at the comparable dyadic scale only a bounded number of cubes can contribute, so the resulting measure has the growth in (7). Increasing the constant handles large radii. Thus in every chart the covering cost is \(O(am)\). Enlarge the covering cubes to open background balls of fixed multiple radius. In total,
\[
 E\subset\bigcup_i B_0(x_i,s_i),\qquad
 \sum_i s_i^2\le C am\longrightarrow0.
 \tag{8}
\]
In particular their maximum radius tends to zero.

## Conclusion

On the complement of (8) the metrics are uniformly comparable to \(\omega_0\) by (2), since \(r<2R_1\). Hence for any fixed \(\lambda>3\) the exterior integral in (22) of [the localized estimate](estimate.md) is bounded. Its covering hypothesis holds on the tail by (8). That theorem uses the original harmonic normalization and the original stable bundle at \(g_0\), so it gives equality with the original local pair on the tail, a contradiction. This proves (1).

In particular a sequence of additional solutions with \(a(1+M)\to0\) would require
\[
 \sup_X \rho^{-p}\operatorname{tr}_g g_0\longrightarrow\infty
 \qquad\text{for every fixed }p\ge0 .
\]
This statement uses the small dimensionless curvature condition. It does not establish that condition or exclude the indicated collapse.
