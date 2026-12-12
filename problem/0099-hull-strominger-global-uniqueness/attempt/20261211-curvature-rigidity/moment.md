# A dimensionless threshold from two integral moments

## Theorem

Fix [Atlas data](source.md) \(D\), exponents \(p,q\in(1,\infty]\) satisfying
\[
 \frac1p+\frac1q<\frac29 ,
\tag{1}
\]
and a finite \(K\). There is a number \(\eta_0(D,p,q,K)>0\) such that any smooth normalized solution with
\[
 \|\operatorname{tr}_{g_0}g\|_{L^p(dV_0)}
 +\|\operatorname{tr}_g g_0\|_{L^q(dV_0)}\le K,\qquad
 a(1+\|R_g\|_{\infty,g})<\eta_0
\tag{2}
\]
equals the [local pair](local.md). Here \(a=\alpha'>0\), the curvature uses the unknown metric, and \(1/\infty=0\). In particular any common exponent greater than nine works. With a uniform lower metric bound it suffices to bound the upper trace in any \(L^p\) with \(p>9/2\).

The proof is by contradiction. Take extra solutions with the stated moments and \(\eta=a m\to0\), \(m=1+\|R_g\|_{\infty,g}\). All constants below are uniform along the sequence, after discarding an initial segment. Only the two trace moments, not pointwise equivalence, are assumed. This is a conditional theorem. For the flat reference no moments are needed by [the intrinsic gap](flat.md).

## Notation and metric conversion

Write
\[
 T=\operatorname{tr}_{g_0}g,\quad Z=\operatorname{tr}_g g_0,\quad
 \rho=\sqrt{\det(g_0^{-1}g)},\quad f=\rho^{-1},\quad
 d\mu=f\,dV_g=\rho\,dV_0,\qquad d\nu=(1+\rho Z)dV_0 .
\]
Write \(\mathcal T_g\) for Chern torsion. Norms with a subscript 0 use fixed metrics and \(dV_0\); unmarked pointwise tensor norms use \(g\), with bundle metrics specified separately. The connection \(\nabla\) is Chern unless explicitly indicated. As before, \(D_c=i\partial\bar\partial\).

We first need \(\sup Z\le Cm\). For a local holomorphic coframe the log of the sum of squared dual norms has Euclidean Laplacian bounded below by \(-Cm T\), by the vector-bundle log norm inequality for the tuple of covectors. It differs from \(\log Z\) by a bounded amount on fixed relatively compact charts. On a chart ball of radius \(r\), the submean inequality thus bounds the central log by its spherical or ball mean plus \(C m r^{2-6/p}\). This follows by integrating the radial identity for the spherical mean and using \(\int_{B_t}T\le C t^{6-6/p}\). At a maximum use \(r=c m^{-1/(2-6/p)}\) with a uniform chart margin. For finite \(q\), Jensen and (2) give
\[
 \sup Z\le C m^{3/(q(1-3/p))}\le C m .
\tag{3}
\]
The last inequality needs only \(1/p+1/q\le1/3\). For \(q=\infty\) it is immediate. We will not need \(\sup T\).

For eigenvalues \(\lambda_1\ge\lambda_2\ge\lambda_3\) relative to the background,
\[
 \rho Z\le C T Z^{1/2},\quad
 |\xi|_0\le C T^{1/4} Z^{1/2}\sqrt{\rho}\,|\xi|,\quad
 |b_3|_0\le C T Z^{1/4}\sqrt{\rho}\,|b_3|
\tag{4}
\]
for a one-form and a three-form. The maximal conversion factors before division by \(\sqrt\rho\) are \(\sqrt{\lambda_1}\) and \(\lambda_1\sqrt{\lambda_2}\), respectively. The first inequality follows from \(\rho Z\le3\sqrt{\lambda_1\lambda_2/\lambda_3}\). The one-form estimate also holds for any auxiliary fixed-norm bundle. Define
\[
 \tfrac1s=\tfrac12+\tfrac1{4p}+\tfrac1{2q},\quad
 \tfrac1t=\tfrac12+\tfrac1p+\tfrac1{4q},\quad
 \tfrac1r=\tfrac1p+\tfrac1{2q}.
\]
Thus gradients measured in \(L^2(\mu,g)\) are bounded in the fixed \(L^s\), and three-forms in the fixed \(L^t\). The density of \(\nu\) is bounded in \(L^r\). With \(s^*\) the six-dimensional Sobolev exponent, (1) gives
\[
 \frac2{s^*}+\frac1r=\frac23+\frac{3}{2p}+\frac{3}{2q}<1.
\tag{5}
\]
Hence bounded subsets of the fixed \(W^{1,s}\) are compact in fixed \(L^{2r'}\), where \(r'\) is conjugate to \(r\). Convergence there implies convergence of the difference in \(L^2(\nu)\) even for the varying measures. Also for some \(\chi>1\)
\[
 \|b\|_{2\chi,\nu}\le C\left(\||db|_g\|_{2,\mu}+\|b\|_{2,\nu}\right)
\tag{6}
\]
by the same embedding and \(\nu\ge dV_0\).

## The two regions

The starred pair is initially \((g_0,h_0)\), and later the local solution at the same \(a\). In either case it differs from the reference by \(O(a)\) in fixed \(C^2\). Put
\[
 v=\omega-\omega_*,\quad j=\min(1,|v|_0),\quad z^2=\int j^2d\nu,\qquad
 A=\nabla'_g-\nabla'_{g_*},\quad W=g^{-1}g_* .
\]
Choose a fixed small \(b>0\) and write \(U=\{|v|_0\le b\}\), \(V=X\setminus U\). Define
\[
 \begin{split}
 y^2&=\int_U |dv|^2d\mu+\int_V|d\omega|^2d\mu,\\
 J&=\int_U|D_cv|^2d\mu+\int_V|D_c\omega|^2d\mu,\\
 \mathcal B&=\int_U|R_g-R_*|^2d\mu+\int_V |R_g|^2d\mu .
 \end{split}
\tag{7}
\]
On \(\{|v|_0\le2b\}\) all metric comparisons are uniform. A transition layer with \(b/2\le |v|_0\le2b\) has both fixed and \(\mu\) volume \(\le Cz^2\). Shifting boundaries within this layer costs at most fixed factors and additive \(Ca^2 z^2\) in the first two energies and \(Cz^2\) in the last. We use smooth cutoffs in \(|v|_0\) constant off the layer, whose derivatives on it cost \(C(|A|+a j)\). In particular
\[
 \int_V Z\,d\mu\le C z^2,\qquad \int_V Z^2d\mu\le C m z^2 .
\tag{8}
\]

## Two global sections

We use two bundles of homomorphisms. In both, \(\pi\) denotes the orthogonal projection to the indicated holomorphic line, \(\beta=\nabla'\pi\), and \(P=\int|\beta|^2d\mu\), indexed by the section when needed. The two choices are
\[
\begin{array}{ll}
 \mathcal H_1=\mathbb C\oplus\operatorname{Hom}((B,g),(B,g_*)),
 &\sigma_1=(1,I),\\
 \mathcal H_2=\operatorname{Hom}(\mathcal V(B,g_*),\mathcal V(B,g)),
 &\sigma_2=I,
\end{array}
\quad B=T^{1,0}X,\qquad \mathcal V(B)=B\otimes\Lambda^2 B.
\]
A source copy equipped with \(g_*\) or \(g\) uses exactly that metric. For the first line, \(|\sigma_1|^2=1+\operatorname{tr}W\). The second is the [relative flag section](relative-flag.md). We prove
\[
 P_1+P_2\le C(y^2+z^2),\qquad
 \int_{\{|v|_0\le 2b\}} |A|^2d\mu\le C(y^2+z^2).
\tag{9}
\]
Write \(S_g=g^{i\bar j}R_{i\bar j}\), \(S_*^g=g^{i\bar j}(R_*)_{i\bar j}\). The integrated log norm formula is
\[
 P_i=\int\operatorname{tr}\big(Q_i(S_g-S_*^g)\big)d\mu .
\]
For the first bundle \(Q_1=-W/(1+\operatorname{tr}W)+I/4\). For the second \(Q_2=Q-I\) in (5) of [the relative flag argument](relative-flag.md). The constant multiples of \(I\) cost zero by the determinant difference and balance. Both matrices satisfy
\[
 |Q_i|_g+|Q_i|_0\le Cj,\qquad |\nabla_g Q_i|\le C|\beta_i|.
\tag{10}
\]
Indeed the unshifted matrices are the target or source partial trace of the corresponding line projection, composed with the dual of the tensor action. These operations are parallel contractions. In a simultaneous orthogonal eigenbasis they are diagonal with uniformly bounded entries; near equality use ordinary smooth dependence.

For detail on the second assertion of (9), use \(g_*\)-orthonormal frames diagonalizing \(g\) at a point. Set \(N=1+\operatorname{tr}W\) and \(c_i=\operatorname{tr}(A_i W)/N\). The log norm derivative square of the first section, summed over \(g\)-unitary base directions, is
\[
 |\beta_1|^2=\sum_i\frac{|c_i|^2+\operatorname{tr}((A_i-c_i I)W(A_i-c_i I)^{\dagger_*})}{N}.
\tag{11}
\]
This follows by projecting \((0,-A_i)\) off \((1,I)\). It controls \(|A|^2\) on \(|v|_0\le2b\). It also controls the derivative of
\[
 B_1=W/N-I/4,\qquad |B_1|_0\asymp j
\tag{12}
\]
in the starred fiber norm **everywhere**. In fact \(\nabla'_* (W/N)=-(A-c I)W/N\); use \((W/N)^2\le W/N\) in (11) and take adjoints for the other derivative. To verify comparability in (12), \(W\mapsto W/(1+\operatorname{tr}W)\) has smooth inverse near \(I/4\); convergence to \(I/4\) forces \(W\to I\). Its image is bounded in the starred norm.

To estimate the integrals for \(P_i\), use [the metric equation (5)](comparison.md). Take a cutoff \(\theta\) equal to one on \(U\) and zero on \(|v|_0\ge2b\). Write the second-order part as
\[
 -\theta L_g(D_cv)-(1-\theta)L_g(D_c\omega).
\]
On the low region all other differences cost \(C(|dv|^2+a|dv|+j)\) paired with \(O(j)\), as in [relative flag (6)](relative-flag.md). On the high region the remaining \(B_g\) term costs \(C|d\omega|^2\); the reference endomorphism costs \(CZ\) using its fixed fiber norm in the trace with \(Q_i\). Terms in the transition layer obey either estimate up to the volume cost in (8). This bounds the undifferentiated terms by \(C(y^2+z^2)\). For the two \(D_c\) terms integrate once by parts against the corresponding cutoffs times \(f[(\operatorname{tr}Q_i)\omega-g Q_i]\). Off the cutoff derivative, the \(g\)-norm of the exterior derivative divided by \(f\) costs \(C(|\beta_i|+j|d\omega|)\) by (10), balance and the Chern alternation formula. The cutoff costs \(C(|\beta_1|+a j)\) on the layer by (11). Thus
\[
 P_i\le C(y^2+z^2)+C(y+a z)(\sqrt{P_i}+\sqrt{P_1}).
\]
First take \(i=1\), then \(i=2\), proving (9).

## A compactness argument for relative coercivity

We claim
\[
 z\le C y
\tag{13}
\]
along a tail of the sequence, for either choice of reference. Otherwise take \(z>0\) with \(y/z\to0\). Since \(\nu(X)\le C\), we have \(y\to0\). Write \(w=\log(dV_g/dV_*)\). Conformal balance and (4) give
\[
 \|dv\|_{t,0}+\|dw\|_{s,0}\le C(y+a z).
\tag{14}
\]
On \(U\) use the Lee-form difference, with the inverse change acting on an \(O(a)\) starred derivative costing \(O(aj)\) there. On \(V\) use \(|d\log f|_g\le C|d\omega|_g\) and the \(O(a)\) starred derivatives directly in fixed norm on a set of fixed volume \(\le C z^2\). Here \(s,t\le2\). This also proves (14) if both exponents are infinite in (1), in which case \(s=t=2\).

We justify that \(v\to0\) in \(L^2(dV_0)\). With \(\Psi=f\omega^2/2\), both \(\Psi,\Psi_*\) are closed and bounded in \(L^2(dV_0)\), since \(|\Psi|_0\le C\rho Z\). The harmonic normalization gives \(v=d\theta+e\), \(e\) coexact, \(\|e\|_{t,0}\to0\) by the Green estimate and (14). Also \(e\) has a bounded \(L^{p_1}\) norm for some finite \(p_1>2\) by Hodge projection and the moment assumption on \(T\). Thus \(\|e\|_{2,0}\to0\). We obtain
\[
 I=\int \operatorname{tr}_*v\,d\mu_*=o(1),\quad
 I-\int \operatorname{tr}_g v\,d\mu
 =\int e\wedge(\Psi_*-\Psi)=o(1).
\]
Here the first bound uses the fixed projection and \(\Psi_*-\omega_0^2/2=O(a)\). The functions \(w\) are bounded in every fixed finite Lebesgue exponent by the trace moments of the metric and its inverse. Equation (14) gives convergence in measure along a subsequence to a constant \(w_\infty\). The inequalities
\(\operatorname{tr}_*v\ge w\ge\operatorname{tr}_g v\)
follow on each eigenvalue. Integrate the first against \(\mu_*\) and the second against \(\mu=e^{w/2}\mu_*\). Both \(w\) and \(e^{w/2}w\) are uniformly integrable by the moment bounds. We find \(w_\infty\le0\) and \(e^{w_\infty/2}w_\infty\ge0\), so \(w_\infty=0\). The integral of the nonnegative \(\operatorname{tr}_*v-w\) tends to zero. By strictness of the scalar log inequality this gives \(v\to0\) in measure and hence in \(L^2(dV_0)\). Also \(z\to0\) by uniform integrability of \(\nu\).

By (9), (11)–(12), \(B_1/z\) is bounded in fixed \(W^{1,s}\), since \(\nabla_*-\nabla_0=O(a)\), the derivative estimate in (11) uses the fixed-equivalent starred fiber norm, and (4) applies to its base covector. Its \(L^2(\nu)\) norm is bounded below by a positive constant. By (5) it has a subsequential nonzero limit in \(L^{2r'}(dV_0)\). The derivative of \(W\mapsto W/(1+\operatorname{tr}W)\) at \(I\) is the invertible map
\(D(Y)=Y/4-\operatorname{tr}(Y)I/16\). In fixed norms the errors in the following two first-order expansions are bounded by \(Cj(|v|_0+|w|)\):
\[
 B_1=-D(g_*^{-1}v)+\text{error},\qquad w=\operatorname{tr}_*v+\text{error}.
\]
This is Taylor's formula on \(U\), and follows by boundedness of \(B_1\) on \(V\). After division by \(z\), both errors tend to zero in \(L^1\), by \(\|j\|_{2,0}\le z\) and \(v,w\to0\) in \(L^2\). Thus \(v/z\) has a nonzero \(L^1\) limit \(v_\infty\), and \(w/z\) converges to its background trace. By (14), \(v_\infty\) is closed and its trace is constant, distributionally. But
\(*_0 v_\infty=(\operatorname{tr}_0 v_\infty)\omega_0^2/2-v_\infty\wedge\omega_0\)
is then closed as well. Distributional harmonicity implies smoothness. The zero harmonic projection of \(v/z\) passes to this limit, a contradiction. This proves (13).

## Curvature estimate in the two regions

We next show
\[
 \mathcal B\le C(J+m y^2).
\tag{15}
\]
Here we detail the modifications of [the projected Bianchi proof](relative-flag.md) which avoid pointwise metric bounds on \(V\). First
\[
 \begin{split}
 &\int_U\big(|S_g-S_*^g|^2+
       |\nabla''\mathcal T_g-\nabla_*''\mathcal T_*|^2\big)d\mu\\
 &\qquad+\int_V\big(|S_g|^2+|\nabla''\mathcal T_g|^2\big)d\mu
 \le C(J+m y^2).
 \end{split}
\tag{16}
\]
The mean terms follow from [the metric identity (5)](comparison.md), subtracting before estimating on \(U\), and using \(|\mathcal T_g|^2\le Cm\) by [the scalar bound (9)](gap.md). On \(V\) only the unstarred tensors are used.

For the derivatives take a low cutoff \(\theta\) supported on \(|v|_0<2b\), one on \(|v|_0\le b\); take a high cutoff supported on \(|v|_0>b/2\), one on \(|v|_0\ge b\). Apply the Hodge–Weitzenböck calculation of [flat (6)](flat.md) with the square of the corresponding cutoff times \(f\), to \(H_v=i(\partial-\bar\partial)v\) on the low region and \(H_g=i(\partial-\bar\partial)\omega\) on the high region. Derivatives of the cutoffs cost at most \(Cm\int_{\rm layer}(|A|^2+a^2)d\mu\le Cm y^2\) by (9),(13) and the pointwise torsion bound. This follows by the product rule and Young's inequality, which leaves squared cutoff derivatives times the squared three-form and absorbs a small fraction of the weighted derivative energy.
* On the high region, \(d(f *_g H_g)=0\), \(|dH_g|=2|D_c\omega|\), \(|\mathrm{Rm}^g|\le C(m+|\nabla^g_{\rm LC}H_g|)\). As in the flat calculation all errors are bounded by \(C(J+m y^2)\) after absorption.
* On the low region the metrics are uniformly comparable. Here \(|dH_v|=2|D_cv|\) and \(|d_g^*H_v|\le C(|\mathcal T_g||H_v|+a(|A|+j+|dv|))\), by subtracting the two weighted codifferential identities. The connection difference is \(O(|A|+|dv|+aj)\) by the contorsion formula, and the Lee-form difference is \(O(|dv|+aj)\). As in (10) of [the relative argument](relative-flag.md), the Riemannian curvature bound is \(C(m+|\nabla^g_{\rm LC}H_v|+a|A|)\). The \(a|A||H_v|^2\) integral is bounded by \(Ca\|A\|_{2,\rm low}\sqrt m\,\|H_v\|_{2,\rm low}\le Cm y^2\). In replacing the derivative of \(H_v\) by the difference of torsion derivatives the additional terms are controlled by \(C(|\mathcal T_g||H_v|+a(|A|+j+|dv|))\).

These arguments prove (16) without a derivative estimate on the starred metric measured in \(g\) on the high region.

For the second line \(\mathbb C\sigma_2\), the Hom curvature satisfies \(|\mathcal R|\le C(M+Z)\le Cm\), since its source curvature in the starred fiber norm with \(g\) on form indices costs \(CZ\). The projected Bianchi estimate (7)–(8) in [the relative argument](relative-flag.md) applies verbatim with (9),(13), giving
\[
 \int |(I-\pi)\mathcal R\pi|^2d\mu\le
 C\int |(I-\pi)\mathcal S\pi|^2d\mu+C m y^2 .
\]
The projected mean is bounded by \(C|S_g-S_*^g|\) on \(U\) and by \(C(|S_g|+Z)\) on \(V\). Thus the right side is \(O(J+m y^2)\) by (8),(13),(16). The pointwise recovery argument for (11) in the same note uses the tracefree infinitesimal action on \(U\). On \(V\) take the largest column of the identity in simultaneous singular bases. Its target direction \(e_1\otimes(e_1\wedge e_2)\) detects all strict lower triangular entries after projection. The source error now has size \(CZ\), covered by (8). Adjoint symmetry and (16) recover the remaining entries just as before. This proves (15).

## A test form equal to the relative one near the branch

Let \(\theta\) be the low cutoff above. Put
\[
 \Phi=f\omega-\omega_0-\theta(f_*\omega_*-\omega_0).
\tag{17}
\]
The fixed closed term is retained even on the high region. We have
\[
 \||d\Phi|/f\|_{2,\mu}\le Cy,\qquad
 \int_X D_cv\wedge\Phi\ge c y^2 .
\tag{18}
\]
On \(U\) the star identity of [comparison](comparison.md) gives these bounds with errors controlled by \(Ca\|j\|_{2,\mu;U}\le Ca z\) in the derivative norm. On \(V\), \(d\Phi\) equals \(-f *_g H_g\) up to a term supported on the transition layer of derivative norm at most \(Ca(\|A\|_{2,\rm layer}+z)\le Ca y\). Integrating by parts in the second formula pairs this with \(H_v=H_g-H_*\), where \(H_*=i(\partial-\bar\partial)\omega_*\). The extra error is small even on \(V\), since
\[
 \int_V|H_*|^2 d\mu\le Ca^2\int_V Z^3d\mu
 \le C a^2 m^2 z^2
\]
by (3),(8). Thus the positive integrals of \(|H_v|^2\) on \(U\) and \(|H_g|^2\) on \(V\) dominate the errors for small \(\eta\) by (13), proving (18).

For \(P_g=\operatorname{Tr}R_g^2\), the tangent pairing now has the bound
\[
 \left|\int (P_g-P_{g_*})\wedge\Phi\right|
 \le C(\mathcal B+m y^2).
\tag{19}
\]
Split (17) as \(\theta(f\omega-f_*\omega_*)+(1-\theta)(f\omega-\omega_0)\). The first part costs \(C(\mathcal B+z^2)\) by uniform metric comparison and expansion of the difference. In the second part the \(f\omega\) test costs at most \(C(\mathcal B+\int_V Z^2d\mu)\) by the fixed curvature bound on \(P_{g_*}\). For the remaining cutoff times \(\omega_0\), use the global transgression (3) of [gap](gap.md) to move the derivative to the cutoff alone. Equivalence of metrics on the layer and (9),(13) give a cost \(C m\|A\|_{2,\rm layer}(\|A\|_{2,\rm layer}+a z)\le C m y^2\), proving (19).

## The two applications of anomaly

First take \(g_*=g_0\). Write \(E_F=\int |F_h|^2_{g,h}d\mu\). As in (13) of [the relative proof](relative-flag.md), the pointwise gauge bound \(a^2 |F_h|^2\le C\eta\) and anomaly give
\[
 J\le C\eta^2(\mathcal B+1)+C\eta E_F,\qquad
 \mathcal B\le C(m y^2+1+\eta E_F)
\]
by absorption using (15). On \(U\) the starred curvature is uniformly bounded in comparable metrics. Pair the anomaly with \(f\omega\), which gives the same left side as (18) since \(\omega_0\) is closed. The fixed curvature square against \(f\omega\) is bounded by \(C\int Z^2d\mu\le C(1+m z^2)\) by estimating separately on \(U,V\). Thus by (19) and the HYM sign,
\[
 c y^2+a E_F\le Ca+C\eta y^2+Ca\eta E_F .
\]
We get \(y^2+z^2\le Ca\) by (13). Switching to \(g_*\) on the local branch preserves \(z^2\le Ca\), since \(j\) changes by at most \(Ca\) pointwise and \(\nu(X)\) is bounded. From here on use the local pair.

Write \(s_h=\log(h_*^{-1}h)\) in the starred bundle metric, with the determinant section fixed. We claim
\[
 \|s_h\|_\infty\le C,\qquad
 \|s_h\|_{2,\nu}+\||A_{h,h_*}|_{g,h_*}\|_{2,\mu}\le C z .
\tag{20}
\]
Indeed the relative HYM forcing \(g^{i\bar j}(F_{h_*})_{i\bar j}\) is bounded by \(CZ j\) in the starred norm. The tracefree Poincaré inequality for the limiting connection, its uniform version for \(\mathcal D=\nabla_{h_*}\), (4) and (5) give
\(\|s_h\|_{2,\nu}\le C\||\mathcal D s_h|_{g,h_*}\|_{2,\mu}\).
The calculation of (7) of [the initial theorem](gap.md) gives
\[
 \int|\mathcal D s_h|_{g,h_*}^2d\mu
 \le C(1+\|s_h\|_\infty)z\|s_h\|_{2,\nu}.
\]
The relative log trace \(b_h\ge0\) there satisfies \(\Delta_g b_h\ge-C Z\). Test with \((1+b_h)^{k-1}\) for \(k\ge2\), and apply (6) to \((1+b_h)^{k/2}\). Because \(Z\,d\mu\le d\nu\), the resulting iteration gives
\(\|1+b_h\|_\infty\le C\|1+b_h\|_{2,\nu}\).
Pointwise tracefreeness yields \(\|s_h\|_\infty\le C(1+\|s_h\|_{2,\nu})\). Small \(z\) gives (20) as in the original comparison.

For \(G=F_h-F_{h_*}\), \(E_G=\int |G|_{g,h_*}^2d\mu\), we have
\[
 \int(P_h-P_{h_*})\wedge\Phi\ge c E_G-C m y^2 .
\tag{21}
\]
Use \(G=\bar\partial A_{h,h_*}\) and expand the square. The nonunitary part in the \(h\)-norm and the nonprimitive contraction are bounded by \(C Z |s_h|\) and \(C Z j\), respectively. Therefore the real part of \(\int\operatorname{Tr}(G^2)\wedge f\omega\) is bounded below by \(c E_G-Cm z^2\) by (3),(20) and [the gauge algebra](gauge.md). Its pairing with \(\omega_0\) vanishes by Stokes. The cutoff correction is \(O(a E_G)\) since the base metrics are equivalent on its support. For the cross term move \(\bar\partial\) to \(\Phi\) using \(\bar\partial F_{h_*}=0\). Its cost is at most
\(C\sup Z\,\||A_{h,h_*}|_{g,h_*}\|_{2,\mu}\||d\Phi|/f\|_{2,\mu}\le C m zy\).
This proves (21).

On \(U\) use the subtracted anomaly equations to estimate \(D_cv\) and on \(V\) use the original equation to estimate \(D_c\omega\). On \(U\) the gauge metrics are comparable by (20), so the gauge difference enters as \(C\eta\int_U|G|^2d\mu\) after squaring. On \(V\) we use \(\int_V |F_h|^2d\mu\le C(E_G+m z^2)\) by (8). Thus
\[
 J\le C\eta^2\mathcal B+C\eta(E_G+m z^2),\qquad
 \mathcal B\le C(m y^2+\eta E_G)
\]
by (13),(15) and absorption. Finally pair the subtracted equations with (17). Equations (18), (19), (21) give
\[
 c y^2+ca E_G\le Ca(\mathcal B+m y^2)
 \le C'\eta y^2+C'a\eta E_G .
\]
This forces \(y=z=0\) eventually. The equality \(j=0\) gives the local base, and (20) gives the local bundle metric. This is the desired contradiction.

## Limitation

The normalized class gives an \(L^1\) trace integral, but the uniform integrability and compact embeddings above used (1)–(2). These hypotheses and the small curvature product are absent from the original quantifier.
