# A curvature gap with a distortion moment above two

## Theorem

Let \(D\) be any fixed [Atlas datum](source.md), \(P>2\), and \(K<\infty\). There exists \(\epsilon(D,P,K)>0\) such that every smooth normalized solution with
\[
 \left\|\frac{\lambda_{\max}(g_0^{-1}g)}{\lambda_{\min}(g_0^{-1}g)}\right\|_{L^P(dV_0)}
 \le K,\qquad
 a\big(1+\|R_g\|_{\infty,g}\big)<\epsilon
\tag{1}
\]
is the perturbative pair. Neither the trace nor the volume ratio is assumed bounded. The quotient in the question has exactly one orbit among solutions in this regime whenever the local pair satisfies the stated bounds. The substantive conclusion for the unrestricted question is a necessary escape condition: along a sequence of additional solutions with \(a\to0\) and \(a\|R_g\|_{\infty,g}\to0\), **every** fixed distortion moment above two must diverge.

We give the two changes that lower the exponent from [the power-weight calculation](integral-distortion.md). The [weighted Sobolev lemma and cutoff comparison](integral-gap.md), with the [two projected sections](moment.md), are used below. The first change recovers the scale with an auxiliary scalar equation. The second adjusts the reference branch in the finite-dimensional harmonic directions before linearizing. This avoids dividing a possibly concentrated high-metric part of the class by a vanishing distance.

## Scale recovery

Suppose there are extra solutions violating the conclusion with \(\epsilon_n=a_n(1+M_n)\to0\), \(M_n=\|R_{g_n}\|_{\infty,g_n}\). Suppress sequence indices. Put
\[
 \mathcal K=\lambda_{\max}/\lambda_{\min},\quad
 \omega=r^2 b,\quad b^3=\omega_0^3,\quad
 T_b=\operatorname{tr}_0 b,\quad Z_b=\operatorname{tr}_b g_0,\quad
 k=T_bZ_b .
\]
Then \(T_b,Z_b\le3\mathcal K^{2/3}\), \(\mathcal K\le k\le9\mathcal K\), \(d(r b^2)=0\), and \(H_0(r^2b)=\omega_0\).

The derivation of (2) through (8) of [the power-weight calculation](integral-distortion.md) is intrinsic and applies for any distortion. Take \(t=\sqrt{\epsilon_n}\), and successively \(d=2,-4\). For each of these two exponents write
\[
 C_d=\left(\int_X r^d k^t Z_b\,dV_0\right)^{1/d},\qquad
 R=r/C_d .
\]
Here \(R\) is a scalar solely in this subsection. Thus
\[
 \int_X R^d k^t Z_b\,dV_0=1,\qquad
 \int_X R^d\big(|db|_b^2+|d\log R|_b^2\big)dV_0=o(1).
\tag{2}
\]
In particular \(R^{d/2}\) is bounded in fixed \(L^2\) and its fixed \(L^1\) gradient tends to zero, by \(|\xi|_0\le\mathcal K^{1/3}|\xi|_b\). It converges in measure along a subsequence to a finite constant.

To show that this constant is nonzero, fix a small \(\alpha\) of the same sign as \(d\), with
\[
 (2+3t)/P+3\alpha/d<1
\]
by a fixed margin along a tail. The density
\[
 1+R^{3\alpha}\big((k^t Z_b)^3+T_b^3\big)
\]
has a uniform \(L^{1+\delta}(dV_0)\) bound for some \(\delta>0\), by (2), Hölder and the distortion hypothesis. Normalize the density to mean one, solve the background complex Monge–Ampère equation, and normalize its potential \(\phi\) by \(\min\phi=0\). As in [the weighted Sobolev lemma](integral-gap.md), the [uniform estimate for \(L^{1+\delta}\) data](https://arxiv.org/abs/1112.1388) gives \(0\le\phi\le C\). Arithmetic and geometric means relative to \(b\), whose determinant ratio is one, give
\[
 \Delta_b\phi\ge c R^\alpha(k^t Z_b+T_b)- Z_b .
\]
The divergence measure is now \(R\,dV_0\), by \(d(R b^2)=0\). Set \(F=R^{(d-1)/2}\). Equation (2) gives \(\int R|dF|_b^2dV_0=o(1)\) and \(\int R F^2 Z_b\,dV_0\le1\). Integrate by parts against \(F^2\phi\) using \(\Delta_b\phi\ge-Z_b\) to get \(\int R F^2|d\phi|_b^2dV_0\le C\), by Young's inequality. Testing the displayed lower bound with \(F^2\) therefore gives
\[
 \int R^{d+\alpha}(k^t Z_b+T_b)dV_0\le C .
\tag{3}
\]
The products \(R^d k^t Z_b\) and \(R^d T_b\) are uniformly integrable. Indeed interpolate (3) with the uniform \(L^{1+\delta}\) bound on \(k^t Z_b+T_b\), taking the power \(d/(d+\alpha)\in(0,1)\) of (3)'s integrand. The normalization in (2) now excludes a zero limit for \(R^{d/2}\), since \(k^t Z_b\) is bounded in measure.

For \(d=2\), the fixed equality \(\int r^2 T_b\,dV_0=3\int dV_0\) bounds \(C_2\) above and below: \(\int R^2T_b\) is bounded above by (3) and below by \(T_b\ge3\) and the positive limit. Thus \(r\to r_\infty\in(0,\infty)\) in measure on a subsequence. For \(d=-4\) compare with this already established limit to bound \(C_{-4}\) above and below on a further subsequence. We have obtained
\[
 \int r^{-4}dV_0\le C,\qquad r^2(T_b+Z_b)\ \text{uniformly integrable},\qquad
 \int|db|_b^2dV_0\to0,
\tag{4}
\]
the last conclusion by adding (2) for the two powers after restoring the bounded factors \(C_d^d\).

## Identification of the limit

For three-forms, \(|db|_0\le\sqrt{\mathcal K}|db|_b\) by determinant one, so \(db\to0\) in \(L^{2P/(P+1)}(dV_0)\). The coexact part of \(b\) tends to zero in this exponent by the fixed Hodge inverse. It is also bounded in \(L^{3P/2}\) by Hodge projection and the bound on \(T_b\). As \(3P/2>3\), interpolation gives small \(L^3\) norm of this coexact part. Uniform integrability in (4) gives
\[
 \|(r^2-r_\infty^2)b\|_{1,0}\to0,\qquad H_0 b\to r_\infty^{-2}\omega_0 .
\]
Stokes for the harmonic plus exact part gives \(\int b^3-\int(H_0 b)^3\to0\). Hence \(r_\infty=1\), and \(T_b-3\ge0\) tends to zero in \(L^1\). The equality case of the determinant inequality gives \(b\to\omega_0\) in measure. Therefore \(g\to g_0\) in measure.

Let \(Z=\operatorname{tr}_g g_0\), \(\rho=r^3\), \(d\mu=\rho dV_0\), \(d\nu=(1+\rho Z)dV_0=(1+rZ_b)dV_0\). By (4) the measures \(\nu\) are uniformly absolutely continuous. We also have
\[
 \rho^2(Z+\rho^{-1})^3\le C(Z_b^3+r^{-3})
\]
bounded in some fixed \(L^{1+\delta}\), since \(P>2\). Thus [the weighted Sobolev estimate (4)](integral-gap.md) holds. A one-form measured intrinsically in \(L^2(\mu)\) is controlled in a fixed \(L^s(dV_0)\), \(s>1\): the coefficient converting after division by \(\sqrt\rho\) is at most \(r^{-1/2}\mathcal K^{1/3}\), bounded in an exponent strictly above two since \(1/8+1/(3P)<1/2\). These facts suffice for the projected-section compactness and the gauge comparison. We will not need a uniform conversion of arbitrary three-forms to \(L^1(dV_0)\).

## Choosing a comparison branch

For a small real harmonic \((1,1)\)-form \(h\) let \((\omega_*(a,h),H_*(a,h))\) denote a local pair solving the differential equations and the determinant normalization with
\[
 H_0\omega_*(a,h)=\omega_0+h,\qquad
 \|(\omega_*,H_*)-(\omega_0,h_0)\|_{C^2}\le C(|a|+|h|).
\tag{5}
\]
Here \(H_*\) denotes the bundle metric, not a harmonic projector. Existence follows by adding \(h\) to the definition of \(\chi\) in [the local map](local.md). The derivative in the unknowns at the origin is unchanged. All operators and the holomorphic bundle are fixed. The branch is smooth in the finite-dimensional variables and (5) follows by the harmonic projection of the first component. The comparison parameter is not an alteration of the problem's datum.

Fix a small number \(b_0\) for the low metric neighborhood in [the two-section proof](moment.md). Let \(\theta_n^0\) be a smooth cutoff depending on \(|\omega_n-\omega_0|_0\), equal to one up to \(b_0/4\) and zero from \(b_0/2\) on. By the preceding convergence it tends to one in measure. Set
\[
 \mathcal F_n(h)=H_0\big[\theta_n^0(\omega_n-\omega_*(a_n,h))\big] .
\]
Then \(\mathcal F_n(0)\to0\) by bounded convergence in measure on the cutoff support, and \(D_h\mathcal F_n\to-I\) uniformly on a small parameter ball: this uses (5), uniform boundedness of the branch derivatives and \(\|1-\theta_n^0\|_{1,0}\to0\). The contraction \(h\mapsto h+\mathcal F_n(h)\) has a fixed point \(h_n=o(1)\) on that ball for large \(n\). Choose this branch as the starred pair. Its \(C^2\) distance from the reference is \(O(\delta_n)\) where \(\delta_n=a_n+|h_n|\to0\).

## Coercivity after cutting off

Use the notation \(v=\omega-\omega_*,j,z,y,J,\mathcal B,U,V,A,W,B_1\) from (7)–(12) in [the two-section proof](moment.md), taking \(b=b_0\) there. The function \(j=\min(1,|v|_0)\) tends to zero in measure, and \(z^2=\int j^2d\nu\to0\). All estimates through its (12) apply with \(\delta_n\) replacing the bound \(a\) on the starred deviations. These estimates use only differential identities and \(\int_V Z d\mu\le C z^2\). The smallness parameter multiplying curvature in the actual equations is still \(a_n\).

We prove \(z\le C y\). If \(y/z\to0\) along a subsequence with \(z>0\), (9)–(12) of that proof bound \(B_1/z\) in \(L^2(\nu)\) and its derivative in the intrinsic base norm and starred fiber norm in \(L^2(\mu)\). By the one-form conversion, Rellich, and the weighted Sobolev estimate above, it has a nonzero limit in fixed \(L^1\) on a subsequence. Indeed a zero limit would imply convergence to zero in \(L^2(\nu)\) by the uniform higher moment and absolute continuity, contrary to \(|B_1|_0\asymp j\).

Use now the low differences \(\theta_n^0 v/z\), \(\theta_n^0 w/z\) where \(w=\log(dV_g/dV_*)\). On the support of \(\theta_n^0\), \(|v|_0\le b_0\) and the metrics are uniformly equivalent. The Taylor remainders for
\[
 B_1=-D(g_*^{-1}v)+O(|v|_0^2),\qquad
 w=\operatorname{tr}_*v+O(|v|_0^2),\qquad D(Y)=Y/4-\operatorname{tr}(Y)I/16
\]
on this support have \(L^1\) norms \(O(z^2)\). Also \((1-\theta_n^0)B_1/z\to0\) in \(L^1\) by its bounded \(L^2(dV_0)\) norm and convergence of the cutoff. Thus the two low differences converge in fixed \(L^1\) to a nonzero form and its trace.

Their exterior derivatives tend to zero in fixed \(L^1\). The terms where the cutoff is undifferentiated have norms \(O(y/z+\delta_n)\) by the low-region energy and the torsion trace difference there. On the transition layer of this cutoff \(j\ge b_0/8\) for large \(n\), and \(\|d\theta_n^0\|_{2,0}\le C(y+z)\) by (9) of [the two-section proof](moment.md), since \(|\nabla^0 v|_0\le C(|A|+\delta_n j)\) there and the layer has volume \(O(z^2)\). Multiplication by the \(L^2\) norms \(O(z)\) of \(v,w\) on the layer and division by \(z\) gives \(O(y+z)\). This proves the assertion.

The limiting \((1,1)\)-form is closed with constant trace, hence harmonic by the background Kähler star identity. Its harmonic projection vanishes because \(\mathcal F_n(h_n)=0\). This contradicts the nonzero limit. We have proved \(z\le C y\), without testing the high region of the normalized difference against background harmonic forms.

## Final comparison

Use (5)–(8) of [the two-region argument](integral-gap.md), starting immediately with the chosen nearby solution. We spell out why the rate \(\delta_n=O(a_n)\) is unnecessary.
* The projected curvature estimate and the Hodge argument need only a uniform starred curvature bound and \(o(1)\) bounds on the first two derivatives of \(\omega_*-\omega_0\). On the low region the codifferential and contorsion errors now contain \(C\delta_n(|A|+j+|dv|)\); their squared integral is \(O(\delta_n^2 y^2)\) by (9) of the two-section proof. On the high region these derivatives are never used. The mixed source terms cost at most \(Cm\int_V Z\,d\mu\le C m y^2\), with \(m=1+M\). Thus \(\mathcal B\le C(J+m y^2)\).
* In the low and high tests (7) of [the two-region argument](integral-gap.md), the error due to the reference difference and its first derivative is \(O(\delta_n y^2)\), which is absorbed on the left. The derivative of the cutoff always lies on a layer of \(\mu\)-volume \(O(y^2)\) where \(\|A\|_2\le Cy\). The tangent estimate stays \(C(\mathcal B+m y^2)\) before multiplication by \(a_n\).
* The gauge comparison uses \(z\to0\), simplicity, and the weighted Sobolev and compactness statements already verified. The low form correction \(\Phi_*-\omega_0\) costs \(O(\delta_n E)\) in the gauge energy \(E\) of that proof, leaving the same lower bound \(c E-C y^2\). The high test uses the unstarred HYM sign. There is no need for the preliminary comparison at zero coupling.
* Both pairs solve anomaly with \(a_n\). Thus \(J\le C\epsilon_n^2\mathcal B+C\epsilon_n(E+z^2)\) and \(c y^2+c a_n E\le C\epsilon_n y^2+C a_n\epsilon_n E\), as before.

Consequently \(y=z=0\), and the two pairs coincide. Their global harmonic projections now give \(h_n=0\) by (5) and the **original** normalization. The limiting contradiction proves (1).

This proof uses \(P>2\) for uniform integrability and scalar complex Monge–Ampère estimates. It does not supply a distortion moment for arbitrary solutions of the Atlas equations.
