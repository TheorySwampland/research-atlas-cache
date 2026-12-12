# A fourth moment of the upper trace

## Theorem

Fix the [Atlas datum](../source.md) and \(K<\infty\). There is a number \(\tau>0\), depending only on these data, such that every smooth normalized solution with
\[
 \boxed{\qquad
 \int_X(\operatorname{tr}_0g)^4\,dV_0\le K,\qquad
 a(1+\|R_g\|_{\infty,g})^2<\tau
 \qquad}
 \tag{1}
\]
equals the [local pair](../local.md). A bound on the fourth moment suffices even when these fourth powers concentrate.

This is a conditional curvature gap. We argue by contradiction along additional solutions with the stated moment bound and \(a m^2\to0\), where
\[
 m=1+\|R_g\|_{\infty,g},\quad \epsilon=a m,\quad
 T=\operatorname{tr}_0g,\quad Z=\operatorname{tr}_g g_0,\quad
 \rho=(\omega^3/\omega_0^3)^{1/2},\quad f=1/\rho .
\]
Write
\[
 d\mu=\rho\,dV_0,\quad \Psi=f\omega^2/2,\quad H=\rho Z,\quad d\nu=(1+H)dV_0 .
\]
The proof uses the comparison with the local solution in the original class. We first keep both terms in the relative estimates so that the cost of the exterior derivative has a small factor.

## Relative estimate in the original class

The following estimate needs only small \(\epsilon\). Use the actual local pair \((\omega_*,h_*)\) at \(a\). Its deviation from the references is \(O(a)\) in fixed \(C^2\). Set
\[
 \begin{gathered}
 v=\omega-\omega_*,\quad j=\min(1,|v|_0),\qquad
 U=\{|v|_0\le b\},\quad V=X\setminus U,\\
 z^2=\int j^2d\nu,\qquad
 d\lambda=\big(\mathbf1_U |dv|_g^2+\mathbf1_V|d\omega|_g^2\big)d\mu,
 \qquad y^2=\lambda(X),\quad Y^2=y^2+z^2.
 \end{gathered}
\]
Here \(0<b<1/4\) is fixed sufficiently small. We claim
\[
 \boxed{\qquad y^2\le C\epsilon z^2 .\qquad}
 \tag{2}
\]
This comparison is independent of the relative coercivity estimate \(z\le C y\).

Let \(D_c=i\partial\bar\partial\) and use the energies
\[
 J=\int_U|D_cv|_g^2d\mu+\int_V|D_c\omega|_g^2d\mu,\qquad
 \mathcal B=\int_U|R_g-R_*|_g^2d\mu+\int_V|R_g|_g^2d\mu .
\]
Equation (9) of [the two-section calculation](../moment.md) bounds the sum of the projected derivative integrals and the squared \(L^2\) norm of the tangent connection difference \(A\) on \(\{|v|_0<2b\}\) by \(CY^2\). Hence
\[
 \int_{|v|_0<2b}|\nabla^0 v|_0^2dV_0\le C Y^2,\qquad
 \mathcal B\le C(J+mY^2).
 \tag{3}
\]
For the second bound use (6) of [the two-region calculation](../integral-gap.md), retaining \(Y^2\) in place of the final control by \(y^2\). Here are the relevant costs. The comparable transition has volume \(O(z^2)\), the squared derivatives of its cutoffs have integral \(O(Y^2)\), and the two-region Hodge estimate for torsion costs \(C(J+mY^2)\) by the pointwise torsion bound. In the projected Bianchi test, cutoff and projection derivatives cost \(CmY^2\). Both source pairings in the high test against the target alone cost \(Cm\int_{|v|_0>b/2} Z\,d\mu\le Cm z^2\). The recovery of the curvature uses the projected mean and torsion derivative as in that calculation.

Apply (2)–(6) of [the bounded bundle test](gauge-cutoff.md) with \(s=\log(h_*^{-1}h)\), \(A_h=\nabla'_h-\nabla'_{h_*}\). Its combined cutoff \(\theta=\theta_g\theta_s\) equals one where \(|v|_0\le b\) and \(|s|_{h_*}\le1\), with support in \(|v|_0<2b,\ |s|_{h_*}\le2\). The estimates there precede any use of relative coercivity and give
\[
 \|d\theta\|_{2,0}+\|A_h\|_{2,0;\operatorname{supp}\theta}
       +\|s\|_{2,0;\operatorname{supp}\theta}\le C Y,\qquad
 \operatorname{Vol}_0\{\theta\ne1\}\le C Y^2 .
 \tag{4}
\]
In these norms use \(h_*\) on bundle indices. In particular the derivative of \(\theta\) lies in the comparable base region on a set of volume \(O(Y^2)\).

For \(P_g=\operatorname{Tr}R_g^2,\ P_h=\operatorname{Tr}F_h^2,\ \Phi_*=f_*\omega_*\), pair the two anomaly equations as in (7) of [the two-region calculation](../integral-gap.md). The left side is
\[
 \mathcal L=\int\theta D_cv\wedge(f\omega-\Phi_*)+
             \int(1-\theta)D_c\omega\wedge(f\omega-\omega_0).
\]
Denote the pairings obtained by replacing \(D_cv,D_c\omega\) with \(P_g-P_{g_*},P_g\) or \(P_h-P_{h_*},P_h\) by \(\mathcal R,\mathcal G\), respectively. Put
\[
 E=\int\theta|F_h-F_{h_*}|_{g,h_*}^2d\mu+
       \int(1-\theta)|F_h|_{g,h}^2d\mu .
\]
The estimates with both costs retained are
\[
 \mathcal L\ge c y^2-CaY^2,\qquad
 \mathcal R\le C(\mathcal B+mY^2),\qquad
 \mathcal G\ge cE-CY^2 .
 \tag{5}
\]

* In the [star identity](../comparison.md) on the comparable support the coefficient difference multiplies the starred torsion, of size \(O(a)\), at cost \(Ca z(y+az)\). In the principal integrals the difference between using \(dv\) and \(d\omega\) occurs only on \(U\cap\{\theta\ne1\}\) and \(V\cap\operatorname{supp}\theta\). There the squared-integral error is \(O(aY^2)\) by (4). The two terms involving \(d\theta\) contain either \(\Phi_*-\omega_0\) or starred torsion, each \(O(a)\). Use (4), the \(O(Y)\) derivative norm of \(v\) on this support from (3), and the support volume to bound both by \(CaY^2\).
* On the comparable support the tangent curvature difference paired with \(f\omega-\Phi_*=O(j)\) costs \(C(\mathcal B+Y^2)\), using \(2|R_g-R_*||R_*|j\) for the cross term. For the unstarred square in \(U\cap\{\theta\ne1\}\) add only the bounded starred square on this set. In the high fixed-form term subtract the starred square and use transgression against \((1-\theta)\omega_0\). Its derivative costs \(Cm\|A\|_{2,0;\operatorname{supp}d\theta}\|d\theta\|_{2,0}\le CmY^2\), and the smooth remainder costs \(CY^2\).
* In the gauge term the nonunitary and nonprimitive errors on the comparable support cost \(C\int\theta(|s|^2+j^2)d\mu\le CY^2\) as in [the bounded bundle test](gauge-cutoff.md). The unstarred high term against \(f\omega\) has the HYM sign. Combining the fixed-form terms by Chern–Weil costs \(C\operatorname{Vol}_0\{\theta\ne1\}\), and \(\Phi_*-\omega_0\) on the difference square costs \(CaE\). For the cross term move \(\bar\partial\) from \(\bar\partial A_h\) to \(\theta(f\omega-\Phi_*+\omega_0)\). The latter derivative has \(L^2\) norm \(O(Y)\) by the star identity and (4), so this term costs \(CY^2\).

Finally the squared anomaly equation on \(V\) and its difference on \(U\) give
\[
 J\le C\epsilon^2\mathcal B+C\epsilon(E+Y^2).
 \tag{6}
\]
Indeed the tangent bound uses \(|R_g|\le m\), and the gauge bound uses \(a^2|F_h|_{g,h}^2\le C\epsilon\) from [the intrinsic estimate](../gap.md). On \(U\) split the gauge difference using \(\theta\) and \(1-\theta\). Only the first term compares the two fiber metrics. For the second term, bound \(|P_h-P_{h_*}|_g\) by \(C(|F_h|_{g,h}^2+1)\) on a set of volume \(O(Y^2)\). On \(V\) the term with \(\theta\) lies in the comparable transition where changing to the difference also costs \(O(Y^2)\) in the curvature integral.

By (3) and (6), \(\mathcal B\le C(mY^2+\epsilon E)\). Since \(\mathcal L=a(\mathcal R-\mathcal G)\), (5) now gives
\[
 c y^2+c a E\le C\epsilon Y^2+Ca\epsilon E .
\]
Absorption proves (2). If \(z=0\), the two base metrics agree and (2)–(5) of [the bounded bundle test](gauge-cutoff.md) give \(h=h_*\). Thus \(z>0\) on the sequence of additional solutions.

## A set of centers

Return to (1). Equations (2)–(5) of [the upper trace proof](../trace.md), valid for any fixed upper trace exponent greater than three and \(a m^2\to0\), give
\[
 \rho\ge c>0,\qquad H\le C T^2 .
 \tag{7}
\]
The second assertion follows by cofactors. In particular \(T,H\) are bounded in fixed \(L^2\), so the finite-level truncation in [the closed current calculation](closed.md) gives \(\omega\to\omega_0\) in measure. Consequently \(z\to0\). By (2), \(y=o(z)\).

Use \(F=\min(1,8|v|_0/b)\), \(A_n=\{|v|_0\ge b/8\}\), and a smooth cutoff \(\vartheta\) in \(|v|_0\) equal to one up to \(b/4\) and zero from \(b/2\) onwards. From (3) we have
\[
 \int F^2d\nu+\int|dF|_0^2dV_0\le Cz^2,\qquad
 H\le C\ \text{a.e. where }dF\ne0,\qquad |A_n|\le C z^3 .
 \tag{8}
\]
The last assertion uses fixed Sobolev in dimension six. The normalized cutoff \(\vartheta v/z\) has zero limiting harmonic projection because \(H_0 v=0\) and
\[
 \int_{\{\vartheta\ne1\}}\frac{|v|_0}{z}dV_0
 \le C z^{-1}|A_n|^{3/4}=O(z^{5/4}).
\]
In particular no harmonic parameter change is necessary. The proof of (9) of [the closed current calculation](closed.md) now gives \(\vartheta v/z\to0\) in fixed \(L^2\). Indeed (3) gives fixed \(W^{1,2}\) compactness into \(L^2\), and (2) makes the limiting form closed with constant trace by the torsion trace identity.

Use the measures and ball averages
\[
 d\sigma_n=z^{-2}F^2H\,dV_0,\qquad F_s(x)=\fint_{B_0(x,s)}F\,dV_0 .
\]
By (10)–(13) of [the closed current calculation](closed.md), with \(\eta=1/4\), there are constants \(C,D,c>0\) independent of \(n\) such that
\[
 \begin{gathered}
 1-o(1)\le\sigma_n(X)\le C,\qquad
 \sigma_n(B_0(x,s))\le C s^2,\qquad
 \int F_s^2d\sigma_n\le C z^2/s^2,\\
 \sigma_n(B_0(x,Dz))\ge c z^2
 \quad\text{outside a set of }\sigma_n\text{-mass at most }1/4 .
 \end{gathered}
 \tag{9}
\]
Use small \(s\) in the averaging estimate. The proof of (9) needs only (8), the vanishing normalized low difference, and the \(L^2\) bound on \(H\). It precedes the use of analytic curves.

## Simultaneous control of the radii

Fix \(0<\delta<1/2\) and form the measures
\[
 d\Lambda_n=T^4dV_0+z^{-2}|dF|_0^2dV_0+(\epsilon z^2)^{-1}d\lambda .
\]
Their masses are bounded by (1), (2), (8). For each dyadic \(R=2^k\), \(k\ge0\), Fubini and (9) give
\[
 \int_X\Lambda_n(B_0(x,Rz))d\sigma_n(x)\le C R^2 z^2 .
\]
Thus except on a set of \(\sigma_n\)-mass at most \(C M^{-1}\sum_{k\ge0}2^{-k\delta}\), we have simultaneously
\[
 \Lambda_n(B_0(x,Rz))\le M R^{2+\delta}z^2 .
 \tag{10}
\]
Take \(M\) large enough for the exception to cost less than \(1/8\). By (9), increasing a fixed dyadic \(R_0\) as necessary, the union of the failures of \(F_{Rz}(x)\le1/2\) for dyadic \(R\ge R_0\) with \(Rz\) below a fixed small chart radius costs at most \(C\sum_{2^k\ge R_0}2^{-2k}<1/8\). Choose a center \(x_n\) outside both exceptions and satisfying the last inequality in (9).

At such a center \(F=1\) on \(A_n\), so for the last range of radii Poincaré and (10) give
\[
 |A_n\cap B_0(x_n,Rz)|
 \le C(Rz)^2\int_{B_0(x_n,Rz)}|dF|_0^2dV_0
 \le C R^{4+\delta}z^6 .
 \tag{11}
\]
By passing to the next larger dyadic radius, the bounds (10) and (11) apply to arbitrary fixed \(R\ge R_0\) for all sufficiently large \(n\), with constants independent of \(R\).

## A positive closed limit after rescaling

Choose holomorphic coordinates with a uniform margin at \(x_n\) and uniform metric comparison to Euclidean space. Let \(\iota_n\) denote the map from expanding Euclidean balls to the chart given by \(w=w(x_n)+z\xi\), where \(\xi\in\mathbb C^3\). Set
\[
 \Omega_n=z^{-1}\iota_n^*\omega,\qquad T'_n=z\, T\circ\iota_n .
\]
The Euclidean trace of \(\Omega_n\) is uniformly comparable to \(T'_n\). Increasing \(R_0\) by a fixed factor if necessary, (10) and (11) imply for each \(R\ge R_0\) and large \(n\)
\[
 \int_{B_R}(T'_n)^4\le C R^{2+\delta},\qquad
 |B_R\cap\iota_n^{-1}(A_n)|\le C R^{4+\delta} .
 \tag{12}
\]
The balls \(B_R\) here are Euclidean and centered at zero. On the complement of the rescaled high set we have \(T'_n\le Cz\). Therefore Hölder gives
\[
 \int_{B_R}T'_n\le C R^{7/2+\delta}+C z R^6 .
 \tag{13}
\]
At some fixed radius \(R_1\ge R_0\) the image contains \(B_0(x_n,Dz)\), and
\[
 \int_{B_{R_1}}(T'_n)^2
 \ge c z^{-4}\int_{B_0(x_n,Dz)} H\,dV_0\ge c'>0
\]
by (7) and (9). By interpolation with (12) the integral of \(T'_n\) there is bounded below as well.

We claim \(d\Omega_n\to0\) in \(L^1_{\mathrm{loc}}\). First the intrinsic pointwise bound on torsion gives
\[
 |d\Omega_n|_{\mathrm{Eucl}}\le C\sqrt{mz}\,(T'_n)^{3/2},
 \qquad
 \|d\Omega_n\|_{1,B_R}\le C_R\sqrt{mz}.
\]
For a second estimate use (10) on \(B=B_0(x_n,C Rz)\) containing the image of \(B_R\). It gives \(\lambda(B)\le C_R\epsilon z^4\) and \(\int_B T^4dV_0\le C_R z^2\), whence \(\int_B T^3dV_0\le C_R z^3\). Convert three-forms with the factor \(C T^{3/2}\) and use (7). On \(U\) the difference between \(d\omega\) and \(dv\) is \(O(a)\) in fixed norm. Thus
\[
 \begin{aligned}
 \|d\Omega_n\|_{1,B_R}
 &\le C z^{-4}\int_B |d\omega|_0dV_0\\
 &\le C z^{-4}\left[\lambda(B)^{1/2}
                   \left(\int_B T^3dV_0\right)^{1/2}+C a |B|\right]
 \le C_R\left(\sqrt{\epsilon/z}+a z^2\right).
 \end{aligned}
\]
The smaller of \(\sqrt{mz}\) and \(\sqrt{\epsilon/z}\) is at most \((am^2)^{1/4}\), proving the claim.

After extraction the forms converge weakly in \(L^4_{\mathrm{loc}}\) to a positive closed \((1,1)\)-current \(\Omega_\infty\) on \(\mathbb C^3\). Its trace has positive mass on \(B_{R_1}\) by the lower bound above. By (13) it has mass at most \(C R^{7/2+\delta}\) on each \(B_R\). But for a positive closed \((1,1)\)-current in complex dimension three the trace mass divided by \(R^4\) is nondecreasing, by the [ball monotonicity calculation](trace-pairing.md) at (10). Since \(\delta<1/2\), these bounds contradict each other. This proves (1).

The argument does not bound the fourth moment or \(a m^2\) on arbitrary solutions of the question.
