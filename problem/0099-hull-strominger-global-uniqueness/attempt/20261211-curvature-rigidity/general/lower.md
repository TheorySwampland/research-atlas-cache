# A lower metric bound, with no higher moments

This note first derives a limiting alternative. [The subsequent covering argument](volume.md) rules out that alternative completely, including the possible stability wall. In particular the lower metric bound alone, together with small dimensionless curvature and small coupling, now suffices.

## Theorem

Fix the [Atlas datum](../source.md) and \(c>0\). Suppose there is a sequence of additional solutions, meaning solutions other than the local pairs, such that
\[
 \omega\ge c\omega_0,\qquad a(1+\|R_g\|_{\infty,g})\longrightarrow0.
 \tag{1}
\]
There is a subsequence and a smooth Ricci-flat Kähler metric \(\eta\ge c\omega_0\) such that
\[
 \begin{gathered}
 \omega\longrightarrow\eta\ \text{in measure},\qquad
 f\omega^2\longrightarrow f_\eta\eta^2\ \text{in fixed }L^1,\qquad
 f=\|\Omega\|_g/\|\Omega\|_0,\\
 E\text{ is strictly slope-semistable for }[\eta],\qquad
 \int_X\operatorname{tr}_0\eta\,dV_0<3\operatorname{Vol}_0(X).
 \end{gathered}
 \tag{2}
\]
Here the convergence in measure is to a smooth metric. It does not assert smooth convergence. The weak measure limit of the positive forms \(\omega\) is \(\eta\) plus a nonzero positive matrix measure; its harmonic projection is still \(\omega_0\). The following are consequences.

* For a bundle stable in every Kähler class, (1) is impossible. This includes \(h^{1,1}(X)=1\) with any allowed bundle, since all Kähler classes are then proportional. More generally, stability throughout the possible limiting classes in (2) suffices.
* For every fixed datum, (1) is impossible if the traces \(\operatorname{tr}_0 g\) are uniformly integrable. No power above one is needed. In particular an arbitrarily small fixed gain above \(L^1\) suffices in the presence of a lower bound.
* For every fixed datum, there are \(c_*<1\) and \(\epsilon_*>0\) such that \(\omega\ge c_*\omega_0,\ a(1+\|R_g\|_{\infty,g})<\epsilon_*\) imply equality to the local pair. This requires no upper trace assumption at all.

The proof changes the weight throughout the base comparison. It also uses the fact that a nonnegative closed \((2,2)\)-form of bounded mass has a uniform ball mass bound of order radius squared, even if the coefficients are unbounded. This enters where the bundle equation must be tested in a different measure. The proof of (2) alone leaves the possibility of a stability wall. Neither (1) nor a lower bound is part of the question.

## Fixed notation

Suppress the index of the sequence and write
\[
 \rho=(\omega^3/\omega_0^3)^{1/2}=r^3=f^{-1},\quad
 d\mu=\rho\,dV_0,\quad T=\operatorname{tr}_0 g,\quad
 Z=\operatorname{tr}_g g_0,\quad
 M=\|R_g\|_{\infty,g},\quad m=1+M,\quad\epsilon=am.
\]
Use \(u=\log f,\ D=i\partial\bar\partial,\ \mathcal T\) for Chern torsion, \(S=\Lambda_g(iR_g)\) in coefficient notation, and \(\Psi=f\omega^2/2\). We have
\[
 \int T\,dV_0=3\operatorname{Vol}_0(X),\qquad
 \rho\ge c^{3/2},\quad Z\le3/c,\quad
 T\le C\rho^2,\qquad \rho Z\le C T .
 \tag{3}
\]
The integral is the prescribed harmonic projection. The other assertions follow by writing out the three eigenvalues. In particular
\[
 d\sigma:=Z d\mu=\omega_0\wedge\Psi,\qquad \sigma(X)\le C.
\]
We use the [pointwise torsion and gauge estimates](../gap.md)
\[
 |\mathcal T|_g^2\le C m,\qquad a^2|F_h|_{g,h}^2\le C\epsilon,
 \qquad |du|_g\le C|\mathcal T|_g.
 \tag{4}
\]

## A weighted comparison on the base

The starred metric \(g_*\) will be either a Ricci-flat Kähler metric in a fixed smooth compact neighborhood of a given such metric, or the base of a local branch near such a family. In the second case take \(g^\circ\) to be the Ricci-flat Kähler metric at coupling zero at the same local parameters. In the first case \(g^\circ=g_*\). We use uniform smooth reference bounds and
\[
 \|\omega_*-\omega^\circ\|_{C^2}\le Ca,\qquad
 \Phi_*=f_*\omega_*,\quad K=f^\circ\omega^\circ,\quad
 \|\Phi_*-K\|_{C^2}\le Ca .
 \tag{5}
\]
All these references are conformally balanced, and \(K\) is closed. We use background harmonic projection at \(\omega_0\) for the original normalization only.

Set \(v=\omega-\omega_*,\ j=\min(1,|v|_0)\), choose a fixed small \(b_0>0\), and put \(U=\{|v|_0\le b_0\},\ V=X\setminus U\). Take
\[
 \begin{gathered}
 k=\operatorname{tr}(g_*^{-1}g)\operatorname{tr}(g^{-1}g_*),\quad
 l=\log(k/9),\quad p=\log(f/f_*),\qquad
 w=e^{\gamma p+t l},\\
 z^2=\int j^2dV_0,\qquad
 y^2=\int_U w|dv|_g^2 d\mu+\int_V w|d\omega|_g^2d\mu .
 \end{gathered}
 \tag{6}
\]
Use \(0<t\le t_0\) with a small fixed \(t_0<1/4\). We take \(\gamma=2\), also using \(\gamma=4\) as an auxiliary weight. We have \(9\le k\le C\rho^2\), so \(w\rho\le C\). On every fixed comparable region, for example \(|v|_0<2b_0\), all weights are uniformly bounded above and below. In passing from \(d\omega\) to \(dv\) across the transition layer, the weighted \(L^2\) error is \(O(az)\) since the layer has volume \(O(z^2)\). The Lee form relation gives
\[
 \|dp\|_{2,g,w\mu}\le C(y+a z).
 \tag{7}
\]
On \(U\) subtract that relation at the two metrics. On \(V\) the reference derivative is \(O(a)\) in \(g\) by the lower bound and \(w\mu(V)\le Cz^2\).

### One projection

Use the identity section
\[
 \sigma_0:\operatorname{End}(TX,g_*)\longrightarrow
                      \operatorname{End}(TX,g)
\]
of squared norm \(k\), its orthogonal line projection \(\pi\), and \(\beta=\nabla'\pi\). Denote the weighted \(L^2(g,w\mu)\) norms of \(\beta,\partial\log w\) by \(B,L\) respectively. The log norm formula gives
\[
 B^2+\int \operatorname{Re}\langle\partial\log w,\partial l\rangle_g\,w\,d\mu
   =I:=\int w\operatorname{tr}\big(Q(S-S_*^g)\big)d\mu,
\quad
 Q=\frac{g_*^{-1}g}{\operatorname{tr}(g_*^{-1}g)}
   -\frac{g^{-1}g_*}{\operatorname{tr}(g^{-1}g_*)},
 \tag{8}
\]
with \(S_*^g=\Lambda_g(iR_*)\). This is the tensor product of the vector and covector identity sections after permuting the tensor factors. The target derivative and metric bounds are \(|\nabla_g Q|\le C|\beta|\) and \(|Q|_0+|Q|_g\le C j\), by taking partial traces of the projection as in [the two-section proof](../moment.md). In the comparable region the projected differential detects the connection difference \(A=\nabla'_g-\nabla'_*\) modulo scalar matrices. Indeed the off-line action of the commutator on the identity vanishes only if the commutator is scalar as an operator on endomorphisms. It annihilates \(I\), so then it vanishes. By finite-dimensional compactness and \(\operatorname{tr}A=-2\partial p\),
\[
 |A|\le C(|\beta|+|\partial p|)\qquad (|v|_0<2b_0).
 \tag{9}
\]

We give the weighted bound that will be used twice:
\[
 |I|\le C\{y^2+z^2+(y+a z)(B+L)\}.
 \tag{10}
\]
Insert \(S=\mathcal B_g-g^{-1}\Lambda_g D\omega\) from [the metric identity](../comparison.md), where \(\mathcal B_g\) is the torsion input Gram endomorphism. Use a smooth cutoff \(\theta=\theta_g\) equal to one on \(U\), zero from \(|v|_0=2b_0\). The second-order part is \(-g^{-1}\Lambda_g(\theta Dv+(1-\theta)D\omega)\). On the low region all remaining terms in the difference, including the change of contraction of the reference curvature, cost \(C(j+|dv|^2+a|dv|)\) before multiplying by \(Q\). On the high region they cost \(C(Z+|d\omega|_g^2)\) in the trace pairing, since \(S_*^g\) has fixed norm \(O(Z)\). Its integral there costs \(O(z^2+y^2)\) by (3) and \(w\rho\le C\).

In the two second-order terms move one derivative to the multiplier \(wf[(\operatorname{tr}Q)\omega-gQ]\) times the respective cutoffs. Away from their derivatives the cost in intrinsic norm after dividing by \(wf\) is at most \(C(|\beta|+j|\mathcal T|_g+j|d\log w|_g)\), by metric compatibility and Chern alternation. On \(U\) use \(|\mathcal T|_g\le C(|dv|+a)\). On the transition, \(|d\theta|\le C(|A|+a j+ j)\) by fixed smooth bounds, and (7), (9) control its \(L^2\) norm by \(C(B+y+z)\). This proves (10), with constants independent of \(t\).

Since \(t\partial l=\partial\log w-\gamma\partial p\), equation (8) reads
\[
 L^2+t B^2=\gamma\int \operatorname{Re}\langle\partial\log w,\partial p\rangle_g w\,d\mu+t I.
\]
In particular by (7), (10) and Young's inequality
\[
 L^2+tB^2\le C(y^2+z^2),\qquad
 \int\operatorname{Re}\langle\partial\log w,\partial p\rangle_g w\,d\mu
          \ge-C\sqrt t\,(y^2+z^2).
 \tag{11}
\]
For the second inequality use the first and (10) in the identity before it. The lower bound on this pairing is needed because the derivative of the scale part of the weight has a fixed, non-small coefficient.

For the low derivative estimate the constant can be made independent of \(t\). Apply the first bound of (11) with the auxiliary weight \(\gamma=4,\ t=t_0\). Its ratio to the weight with \(\gamma=2\) is bounded above by (3). The corresponding \(y\) is thus at most a fixed multiple of the original one. Equation (9) now gives
\[
 \int_{\{|v|_0<2b_0\}} |\nabla^0 v|_0^2dV_0\le C(y^2+z^2)
 \tag{12}
\]
uniformly in \(t\), using \(|\nabla^0 v|\le C(|A|+j)\) there. We can use the same argument on any fixed comparable range by using (9) there, with \(d\omega\) on its part in \(V\).

### Curvature

For clarity write
\[
 J=\int_U w|Dv|^2d\mu+\int_V w|D\omega|^2d\mu,\qquad
 \mathcal R=\int_U w|R_g-R_*|^2d\mu+\int_V w|R_g|^2d\mu.
\]
For fixed \(t>0\),
\[
 \mathcal R\le C_t\big(J+m(y^2+z^2)\big).
 \tag{13}
\]
Here are the weight and projection details of the [Hodge and Bianchi argument](../integral-gap.md).

* Use \(H_v=i(\partial-\bar\partial)v\) on \(U\) and \(H_g=i(\partial-\bar\partial)\omega\) on \(V\). The squared estimates for the Chern mean and the Hodge derivatives of torsion are bounded by \(C_t(J+m(y^2+z^2))\). Indeed the low mean uses (10)'s unintegrated metric identity and the high mean the original identity. Move the boundary in the comparable layer with \(O(z^2)\) cost for curvature and \(O(a^2 z^2)\) for the differentiated reference torsion. In the Hodge test against \(fw\) times the corresponding three-form, the additional weight derivative costs at most \(Cm L^2\) by (4). Cutoffs cost \(Cm(y^2+z^2)\) by (12). The remaining terms are precisely the contorsion and codifferential estimates after (16) of [the two-section proof](../moment.md), with (5) and (12) on the comparable range. In particular no full connection difference is used on the high region.
* The curvature of the Hom bundle of (8) is everywhere \(O(m)\) in intrinsic norms because its source costs only \(CZ\). Apply the projected identity \((\nabla_{\bar j}\beta_i)^\perp=-\mathcal R_{i\bar j}^{\perp}\) for that bundle's curvature, with the superscript denoting the off-line projection. The [two Bianchi integrations](../relative-flag.md) in \(w d\mu\) give the bound \(C(E_S+mB^2+mL B)\) on its projected curvature square integral. Here \(E_S\) is the integral of the projected mean square, bounded by \(C_t(J+m(y^2+z^2))\) by the preceding step, since the starred mean on \(V\) costs \(O(z^2)\) in square integral. The two additional product terms from the weight both cost \(C m L B\).
* On \(U\) the commutator controls the traceless part of the curvature difference as in (9). On \(V\) its largest singular column has direction \(E_{13}\) after ordering the simultaneous eigenbasis, so it detects all strictly lower entries of the target curvature as in [the intrinsic power calculation](../integral-distortion.md). The source error costs \(O(z^2)\) in square integral. In either case use adjoints, the Chern curvature interchange with the derivative of torsion, and the mean to recover the remaining entries. On \(U\) the adjoint of the starred curvature changes by \(O(j)\), which costs \(O(z^2)\) in square integral. These are all terms in (13).

### Anomaly pairing

Use only the base cutoff \(\theta\) in
\[
 \mathcal L=\int\theta Dv\wedge(w f\omega-\Phi_*)+
        \int(1-\theta)D\omega\wedge(w f\omega-K).
 \tag{14}
\]
Then
\[
 \mathcal L\ge c_1 y^2-C(\sqrt t+a)(y^2+z^2)
 \tag{15}
\]
for a fixed \(c_1>0\). Indeed \(f *_g H_g=-d(f\omega)\), \(dH_g=-2D\omega\), and
\[
 -\tfrac12 H_g\wedge dw\wedge f\omega
 =\operatorname{Re}\langle\partial\log w,\partial u\rangle_g w\,d\mu
\]
by conformal balance (as a density). On \(U\) the corresponding term with \(H_v\) has \(\partial p\) on the right up to \(O(aj|d\log w|_g w\,d\mu)\) by (5) and comparability. On \(V\) replacing \(\partial u\) by \(\partial p\) costs \(O(azL)\) in the integral, including the change from \(H_v\) on the transition layer. The other star terms give the two positive torsion squares up to \(O(az(y+az))\), since \(w f *_g-f_* *_*\) is \(O(j)\) on the comparable region. The cutoff derivatives multiply \(H_v\) with \(K-\Phi_*\), and \(H_*\) with \(w f\omega-K\), as in (7) of [the integral comparison](../integral-gap.md). The former coefficient and \(H_*\) are \(O(a)\) and the layer has volume \(O(z^2)\). Apply (11), (12) to obtain (15).

In the local solution comparison the tangent curvature pairing on the right before multiplication by \(a\) is bounded above by
\[
 C_t\big(\mathcal R+m(y^2+z^2)\big).
 \tag{16}
\]
To see this expand the difference on \(\theta\)'s support. In terms tested against \(w f\omega\) the difference square is bounded by \(\mathcal R\) plus a layer error \(Cz^2\). Fixed-form contributions with \(K\) use \(\int(P_g-P_{g_*})\wedge K=0\) where \(P_g=\operatorname{Tr}R_g^2\). Equivalently on the high region use the endpoint transgression
\[
 P_g-P_{g_*}=\bar\partial\operatorname{Tr}\big(A\wedge(R_g+R_*)\big)
\]
against \((1-\theta)K\); this costs \(Cm(y+z)^2\) by (12) on the layer and the starred remainder is \(O(z^2)\). On the low difference square the deviation \(\Phi_*-K\) costs \(Ca\mathcal R+Ca z^2\). In the low cross term against \(w f\omega-\Phi_*\), either integrate by parts as in the cited comparison using (11)–(12), or, for the piece involving the bounded starred curvature, use \(|w f\omega-\Phi_*|_0\le Cj\) and Cauchy–Schwarz. Keeping the low difference against \(-\Phi_*\) directly is also harmless since the two metrics are comparable there. This proves (16).

## Compactness to a possibly different Kähler class

We first use the absolute estimate (2) of [the power calculation](../integral-distortion.md) with \(d=-2\), \(t=\sqrt\epsilon\), at the original reference. Its right side before the small factor is \(\int k^t Z\,dV_0\), bounded by (3) since \(k\le C T\). Consequently
\[
 \int_X |\mathcal T|_g^2dV_0=o(1),\qquad
 \int_X |d\log r|_0 dV_0\le
 C\Big(\int T\,dV_0\Big)^{1/2}
       \Big(\int|\mathcal T|_g^2dV_0\Big)^{1/2}=o(1).
 \tag{17}
\]
Since \(r\) is bounded below and \(r^2\le T/3\), Poincaré gives \(r\to r_\infty>0\) in measure on a subsequence.

Cut off \(\omega\) by a smooth function of \(r\) with compact support in \((0,\infty)\), equal to one near \(r_\infty\). On this support the metrics are uniformly comparable by (3). Estimate (12), with \(g_* =g_0\), gives a uniform fixed \(W^{1,2}\) bound for the cut form, since \(z\) is bounded and \(y=o(1)\) by (17). Its exterior derivative tends to zero in \(L^2\) by (17). Hence by Rellich and the convergence of \(r\), the original forms converge in measure to a bounded distributionally closed positive \((1,1)\)-form \(\eta\ge c\omega_0\), with \(\eta^3=r_\infty^6\omega_0^3\) almost everywhere.

Here \(\eta\) is actually smooth. For detail, apply fixed Hodge heat smoothing to this essentially bounded closed form. It preserves type, closedness and class on a Kähler background. The smoothings converge in every finite \(L^p\), remain uniformly bounded, and are bounded below by \((c-O(s))\omega_0\) for small heat time \(s\). One justification for the last assertions is the Weitzenböck formula. The rough connection heat operator preserves the positive cone by parallel transport and the scalar maximum principle, and is a contraction on the supremum norm. The curvature term is bounded, so Duhamel's formula gives a uniform \(O(s)\) difference on bounded inputs. The rough heat assertions extend to bounded measurable inputs by approximating locally in unitary frames with mollification and a partition of unity, preserving the lower bound. Thus the class is Kähler. Let \(\eta_0\) be its smooth Ricci-flat representative. Integrating cubes by approximation gives \(\eta_0^3=r_\infty^6\omega_0^3\). Since \(\int\eta\wedge\eta_0^2=\int\eta_0^3\), the pointwise arithmetic and geometric mean inequality with this identical determinant gives \(\eta=\eta_0\) almost everywhere.

## Modulation and uniform coercivity

There are two local families we use at the new limit \(\eta\). The first consists just of Ricci-flat Kähler metrics parametrized by \(H_\eta\omega_*=\eta+\xi\) for small real harmonic \(\xi\), independent of \(a\). The second is available if \(E\) is stable for \([\eta]\), using the differential equations near the normalized HYM metric there, with the same harmonic parameters and coupling \(a\). This is the [local implicit function theorem](../local.md) with reference \(\eta\) and variable harmonic part. At \(a=0\) the base of the second family is the first, so (5) holds uniformly for small parameters. The comparison need not use the original harmonic class. It will be restored only at the end.

For either family choose \(\xi_n=o(1)\) so that
\[
 H_\eta[\theta^0_n(\omega-\omega_*)]=0,
 \tag{18}
\]
where \(\theta^0_n\) is one for \(|\omega-\eta|_0\le b_0/4\), zero from \(b_0/2\) onwards and smooth. Indeed its support is in a fixed bounded metric range, \(\theta^0_n\to1\) in measure, and the derivative in the parameters of the left side is \(-I+o(1)\) uniformly on a small ball. Its value at zero tends to zero. The contraction argument of [the harmonic modulation](../distortion-threshold.md) gives (18). Then \(j\to0\) in measure and \(z\to0\).

For either family, with \(\gamma=2\), there is a constant independent of \(0<t\le t_0\) on the tail such that
\[
 z\le C y .
 \tag{19}
\]
Suppose \(z>0,\ y/z\to0\), allowing \(t\) to vary. Take a smooth scalar function of \(v\) equal to \(|v|_0\) for small positive \(|v|_0\) and saturated at a positive constant for \(|v|_0\ge b_0/8\), comparable to \(j\). A Lipschitz function at zero suffices. Divided by \(z\) this function has bounded fixed \(W^{1,2}\) norm by (12). Its squared norm cannot concentrate on the set where \(\theta^0_n\ne1\), since the latter has vanishing volume and fixed \(W^{1,2}\) embeds in \(L^3\). Therefore \(\theta_n^0 v/z\) has a nonzero \(L^2\) limit along a subsequence. In detail its fixed \(W^{1,2}\) norm is bounded too, by (12) on the support, (5) and the fact that the transition has volume \(O(z^2)\) and lies in \(U\). Its \(L^2\) norm tends to one since \(|v|_0=j\) there on the support for large \(n\).

The exterior derivatives of \(\theta_n^0 v/z\) tend to zero in fixed \(L^1\). This uses \(y/z\to0\) on the support and the \(O(y+z)\) derivative bound for the cutoff in \(L^2\), with \(\|v\|_2=O(z)\) on that layer. By (7) the same assertion applies to \(\theta_n^0 p/z\), which differs from \(-\tfrac12\operatorname{tr}_* (\theta_n^0 v/z)\) by \(o(1)\) in fixed \(L^1\) by Taylor expansion. The limiting form is therefore closed with constant \(\eta\)-trace. The Kähler star identity makes it harmonic for \(\eta\), contradicting (18). This proves (19).

We can now fix \(t>0\) so small that by (15) and (19)
\[
 \mathcal L\ge c_2 y^2 .
 \tag{20}
\]
When using (13) and (16) after this choice, constants may depend on that \(t\).

## From a base-volume bound to a balanced-mass bound

The following estimate applies to either modulated family:
\[
 \boxed{\qquad \sigma(V)\le C m(y^2+z^2).\qquad}
 \tag{21}
\]
This step is needed because the gauge test uses \(\mu\) without the decaying weight \(w\).

The positive closed form \(\Psi\) and (3) give, on all sufficiently small background balls,
\[
 \sigma(B_0(x,s))\le C s^2.
 \tag{22}
\]
Indeed in holomorphic coordinates with comparable flat form this follows from the monotonicity of \(s^{-2}\int_{B_s}\Psi\wedge D|z|^2\). Its difference on nested balls is \(\int\Psi\wedge D\log|z|^2\) on their annulus by Stokes and is nonnegative. Uniform coordinate margins and the total mass bound finish the estimate.

For \(0<R<R_0\) let \(d\sigma_R(q)=R^{-6}\sigma(B_0(q,R))dV_0(q)\). Its mass on a ball of radius \(s\le R\) is at most \(C R^{-4}s^6\), and on a ball of radius \(s\ge R\) at most \(C s^2\), by (22) and Fubini. Thus for any smooth scalar function \(F\),
\[
 \int F^2d\sigma_R\le C R^{-2}\int(|dF|_0^2+F^2)dV_0 .
 \tag{23}
\]
To see this, the positive Green kernel of \(1+\nabla_0^*\nabla_0\) on functions is bounded by \(C(1+\operatorname{dist}_0^{-4})\) by the ordinary six-dimensional Green estimate. Integrating against \(\sigma_R\) over dyadic annuli, the two mass bounds give a potential bounded above by \(C R^{-2}\). For the positive solution \(q\) of \((1+\nabla_0^*\nabla_0)q=d\sigma_R/dV_0\), testing against \(F^2/q\) gives
\[
 \int (F^2/q)\,d\sigma_R\le\int (F^2+|dF|_0^2)dV_0
\]
by completing a square, proving (23). One may equivalently use smooth bump averages instead of balls throughout.

By the lower metric bound the scalar \(f\) has the uniform Lipschitz estimate
\[
 |df|_0\le C f\sqrt T\,|\mathcal T|_g\le C\sqrt m .
\]
Choose a fixed large \(R_1\) so that \(r\ge R_1\) implies \(|v|_0>2b_0\). For \(R=c_3/\sqrt m\) with \(c_3>0\) sufficiently small, every ball of this radius centered where \(r\ge 2R_1\) lies in \(r\ge R_1\), by the preceding estimate for \(r^{-3}\). Choose a smooth cutoff \(F\) equal to one for \(r\ge R_1\) and zero for \(r\le R_1/2\), taking \(R_1\) large enough that its support lies in \(V\). By (4), or directly by the torsion trace and (6) on the bounded transition, \(\int |dF|_0^2dV_0\le C y^2\). Also \(\int F^2dV_0\le Cz^2\). Fubini and the lower volume bound for balls give
\[
 \sigma\{r\ge2R_1\}\le C\int F^2 d\sigma_R\le C m(y^2+z^2).
\]
On \(V\cap\{r<2R_1\}\) the density of \(\sigma\) is bounded. This proves (21).

## First use of the estimates

For the first family \(D\omega_*=0,\ \Phi_*=K\), so \(\mathcal L=\int D\omega\wedge w f\omega\) by Stokes. Write \(E_F=\int w|F_h|^2d\mu\). The unstarred anomaly, HYM sign and (20) give
\[
 c_2 y^2+a E_F\le Ca(\mathcal R+1).
\]
Indeed on \(U\) the reference curvature has bounded norm in the comparable metrics. Equation (4) and the anomaly give \(J\le C\epsilon^2(\mathcal R+1)+C\epsilon E_F\). With (13) and (19), absorption gives
\[
 y^2+z^2+a E_F\le C a .
 \tag{24}
\]
By (21), \(\sigma(V)\le C\epsilon=o(1)\). Thus \(\Psi\to f_\eta\eta^2/2\) in fixed \(L^1\), since its norm is comparable to the density of \(\sigma\) and on \(U\) the coefficients are uniformly bounded and converge in measure.

It follows that \(E\) is semistable for \([\eta]\). Here is one way to see this using only smooth bundle curvature inequalities and cohomology. The classes of the closed forms \(\Psi\) tend to the class of \(f_\eta\eta^2/2\). By hard Lefschetz at \(\sqrt{f_\eta}\,\eta\), the Kähler classes \(\zeta\) near \([\sqrt{f_\eta}\,\eta]\) map diffeomorphically onto a neighborhood by \(\zeta\mapsto\zeta^2/2\). Hence for large \(n\) there is such a \(\zeta_n\) with \(\zeta_n^2/2=[\Psi_n]\). Every coherent subsheaf of \(E\) has degree at most zero against \(\Psi_n\). In fact its determinant line, extended by double dual, has a nonzero holomorphic map into the corresponding exterior power of \(E\). Give the determinant line a metric of constant mean curvature for \(g_n\) by solving the scalar Poisson equation in the divergence measure \(\mu_n\). The sign of this constant is the sign of its degree against \(\Psi_n\). The exterior power is HYM of slope zero for \(g_n\), so a positive degree would make the log of the norm of the map strictly subharmonic near a positive maximum, by the section Bochner formula. This is impossible. Passing to the limit proves semistability. Equivalently one may take the degree limit directly without choosing the Kähler square roots.

## Stable limiting class

Suppose that \(E\) is stable for \([\eta]\). Use the second family and make the modulation (18) anew. Write \(h_*\) for its smooth normalized bundle metric. All estimates through (21) apply. Only the original pair is used in (1), and all \(O(a)\) terms in (5) follow by smooth dependence at the **current** parameter \(\xi_n\).

### The bundle region

Use \(s_h=\log(h_*^{-1}h)\) and the bounded multiplier \(P=\tanh s_h\) of [the gauge cutoff proof](gauge-cutoff.md). Put \(q_h=\min(1,|s_h|_{h_*})\). With \(D_h\) the nonnegative left side of (2) in that proof, use its (3) unchanged in \(d\mu\), **without** the factor \(w\). The forcing estimate is now
\[
 D_h\le C\sigma(V)+C z\|q_h\|_{2,U,0}.
\]
The fixed tracefree Poincaré estimate there gives
\[
 \|q_h\|_{2,U,0}\le C(\sqrt{D_h}+y+z)
\]
by (12), since the limiting HYM connection is simple. Hence (19), (21) imply
\[
 D_h+\|q_h\|_{2,U,0}^2\le C m y^2 .
 \tag{25}
\]
Use \(\theta'=\theta\theta_s\), where \(\theta_s\) is a smooth cutoff equal to one for \(|s_h|\le1\), zero from 2 onwards. The derivative of this combined cutoff and the integral of the connection difference \(A_h=\nabla'_h-\nabla'_{h_*}\) on its support satisfy
\[
 \int |d\theta'|_0^2dV_0+
 \int_{\operatorname{supp}\theta'} (|A_h|_{0,h_*}^2+|s_h|_{h_*}^2)dV_0
 +\operatorname{Vol}_0\{\theta'\ne1\}\le C m y^2 .
 \tag{26}
\]
This follows from the divided differences in (3) of [the gauge cutoff proof](gauge-cutoff.md), (12), (19) and (25). Both metrics are comparable to the starred ones on the support of \(\theta'\). Only the **base** cutoff \(\theta\) is used for the metric derivative test (14) and for (16), avoiding an extra factor \(m\) in those estimates.

### Pairing and closure

Set \(G_h=F_h-F_{h_*},\ P_h=\operatorname{Tr}F_h^2\), similarly for the reference, and
\[
 E_h=\int\theta' w|G_h|_{g,h_*}^2d\mu+
     \int(1-\theta') w |F_h|_{g,h}^2d\mu .
\]
The gauge term in (14) before multiplication by \(a\) has the lower bound
\[
 \mathcal G=
 \int\theta(P_h-P_{h_*})\wedge(w f\omega-\Phi_*)+
 \int(1-\theta)P_h\wedge(w f\omega-K)
 \ \ge\ c_4 E_h-C m y^2.
 \tag{27}
\]
To verify it, combine the terms with \(K\) by Chern–Weil. Up to a term bounded by \(Cz^2\) from \((1-\theta)P_{h_*}\wedge K\), this gives
\[
 \int P_h\wedge w f\omega-\int\theta P_{h_*}\wedge w f\omega
 -\int\theta(P_h-P_{h_*})\wedge(\Phi_*-K).
\]
Replacing \(\theta\) by \(\theta'\) now costs at most \(C m y^2+C a E_h\). Indeed the difference of the cutoffs is supported on a comparable base region with volume bounded in (26), the starred curvature is bounded, and the unstarred square against the \(O(a)\) form deviation is estimated by the second part of \(E_h\) because \(0\le\theta-\theta'\le1-\theta'\).

For the \(\theta'\) part expand the curvature difference. The real part of \(\operatorname{Tr}(G_h^2)\) against \(w f\omega\) controls the first part of \(E_h\) up to the nonunitary and nonprimitive errors \(C\int_{\operatorname{supp}\theta'}(|s_h|^2+j^2)dV_0\), as in [the bundle lower bound](../gauge.md). The starred form deviation costs at most \(Ca E_h\) in this term. For the cross term
\[
 2\int\theta'\operatorname{Tr}(G_h\wedge F_{h_*})
       \wedge(w f\omega-\Phi_*+K)
\]
use \(G_h=\bar\partial A_h\) and move \(\bar\partial\) to the last multiplier including \(\theta'\). Its \(L^2\) derivative on the comparable region is \(O(\sqrt m\,y)\), by (26), (11), (19) and the balance star identity for the difference. On the same support \(A_h\) has \(L^2\) norm \(O(\sqrt m\,y)\) by (26). Finally the unstarred term with factor \(1-\theta'\) tested against \(w f\omega\) is precisely the second part of \(E_h\) by HYM. These estimates prove (27).

For (13) the required curvature-square error is
\[
 J\le C\epsilon^2\mathcal R+C\epsilon(E_h+m y^2).
 \tag{28}
\]
Indeed on \(U\) estimate the square of the subtracted anomaly by (4), separating the gauge term by \(\theta'\) and \(1-\theta'\). For the former use the difference in comparable metrics. For the latter use the original curvature and a bounded reference contribution on the set of volume \(O(m y^2)\). On \(V\) estimate the unstarred equation, adding the reference only on the transition where \(\theta'\ne0\), of volume \(O(z^2)\). The weight is included on both sides and bounded above and below wherever a reference term is used. This gives (28).

Combining (13), (19), (28) gives \(\mathcal R\le C_t(m y^2+\epsilon E_h)\) for sufficiently small \(\epsilon\). Equations (14), (16), (20), (27) now yield
\[
 c_2 y^2+c_4 a E_h
 \le C_t a(\mathcal R+m y^2)
 \le C'_t\epsilon y^2+C'_t a\epsilon E_h .
\]
Therefore \(y=z=0\) on the tail. The pairs agree by (25) as well.

## Restoring the original class

If this stable case occurred, the original solutions would be equal to the local pairs at the modulated parameters. They would converge smoothly to \(\eta\) and its normalized HYM metric. But \(H_0\omega=\omega_0\) passes to this limit, so \([\eta]=[\omega_0]\). Calabi–Yau uniqueness gives \(\eta=\omega_0\), and the limiting bundle metric is \(h_0\) by simplicity and determinant normalization. Local uniqueness in the **original** class contradicts the premise of additional solutions. Thus \(E\) is semistable but not stable at \([\eta]\).

By the fixed trace mass, take a weak measure limit of the positive forms on the same subsequence. Convergence in measure and positivity give a nonnegative matrix-measure difference from \(\eta\), by Fatou against positive tests after taking a further almost everywhere converging subsequence. This difference cannot be zero, since its vanishing gives \(H_0\eta=\omega_0\) and the same stability contradiction. The trace deficit is therefore strict, proving (2). Uniform integrability would already pass the harmonic projection to the limit. Finally, if the last consequence of the theorem failed, take a sequence with lower bound \((1-1/n)\omega_0\) and \(\epsilon<1/n\). Its limit would be at least \(\omega_0\), contradicting the strict deficit. This completes the proof.
