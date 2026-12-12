# A positive current dominated by the critical defect

This conditional argument is a draft awaiting final independent review.

## Result

Use [the inverse trace theorem](inverse.md), with the original normalization and the definitions
\[
 r=(\omega^3/\omega_0^3)^{1/6},\quad b=r^{-2}g,\quad
 Z=\operatorname{tr}_g g_0,\quad Z_b=r^2 Z,\quad
 E=\{Z>A(1+r^\alpha)\}
\]
for fixed \(A,\alpha>0\). Suppose there is a sequence of additional solutions with
\[
 a(1+\|R_g\|_{\infty,g})\to0,\qquad
 \int_E Z_b^3\,dV_0\le K .
 \tag{1}
\]
This time there is no smallness or equiintegrability assumption on the cubes. Define the compact bundle of directions and the direction of a metric by
\[
 \mathcal P=\{(x,P):P\text{ positive semidefinite Hermitian contravariant},
                 \ \operatorname{tr}(P g_0)=1\},\qquad
 P_b=b^{-1}/Z_b=g^{-1}/Z .
\]
We use the coefficient matrix of a real \((1,1)\)-form after removing \(i\) in all matrix pairings. Let \(\pi:\mathcal P\to X\) be the projection.

For positive integers \(J\) take the measures on \(\mathcal P\)
\[
 \gamma_{n,J}=(x\mapsto(x,P_{b_n}(x)))_*
       \big(\mathbf1_{E_n\cap\{Z_{b_n}>J\}} Z_{b_n}^3\,dV_0\big).
\]
Take a common subsequence with weak measure limits \(\gamma_J\) for every \(J\), and define \(\gamma=\lim_{J\to\infty}\gamma_J\) by decreasing monotonicity. This order of limits retains the loss of uniform integrability. The measure is supported on singular directions, since \(\det(P_b g_0)=Z_b^{-3}\).

**Theorem.** There is a nonnegative \(h\in L^{3/2}(\gamma)\) such that
\[
 \int h\,d\gamma=1,\qquad \|h\|_{L^{3/2}(\gamma)}\le C(D),
 \qquad
 \mathcal C(\theta)=\int_{\mathcal P}\operatorname{tr}(P\theta)\,h\,d\gamma
 \tag{2}
\]
defines a positive \(i\partial\bar\partial\)-closed current of bidegree \((2,2)\) on \(X\). Its trace measure \(\sigma=\omega_0\wedge\mathcal C\) satisfies
\[
 \sigma(X)=1,\qquad
 \sigma(B)\le C(D)\big(\pi_*\gamma(B)\big)^{1/3}
 \tag{3}
\]
for every Borel set \(B\). We do not obtain \(d\)-closedness here.

In particular a purely atomic defect on \(X\), even at countably many points, cannot account for additional solutions under (1). More quantitatively the nonatomic part of \(\pi_*\gamma\) has mass at least \(C(D)^{-3}\). This is an obstruction for critical concentration. It does not prove a curvature gap from (1) alone. The bounded integral in (1) involves \(Z_b^3\) on \(E\), which need not be bounded just by a fixed integral of the ordinary \(Z^3\).

## A directional inequality

Write \(D_c=i\partial\bar\partial\) and \(\ell_p(x,P)=\operatorname{tr}(P D_c p)\) for smooth real \(p\) on \(X\). We show that
\[
 \inf_{p\in C^\infty(X,\mathbb R)}
 \int_{\mathcal P} (1-\ell_p)_+^3\,d\gamma\ \ge\ c(D)>0 .
 \tag{4}
\]

Use the rescaling of [the inverse trace proof](inverse.md) before its (2). We keep \(E_n,\gamma_{n,J}\) defined with the original variables. In the rescaled variables \(r'=r/\ell,\ Z'=\ell^2 Z\) with \(0<\ell\le1\), the new exceptional set \(E_n'=\{Z'>A(1+(r')^\alpha)\}\) is contained in \(E_n\). Both \(Z_b\) and \(P_b\) are unchanged. In the estimates in this subsection suppress primes for the rescaled variables, so that \(\fint r^{-1}=1\), and use \(E_n'\) for the new set. In particular
\[
 \Delta_g p=Z\,\ell_p(x,P_b)
\]
in the new variables with exactly the same function on \(\mathcal P\).

We recall the needed weighted inequality explicitly. Take \(W=f^d Z^{80} k\), \(f=r^{-3}\), \(k=(\operatorname{tr}_0 g)Z\), with \(d\) sufficiently large and the Ricci-flat reference \(g_0\). Let \(\widehat W=e^{v}W\) with any smooth real \(v\), and \(\widehat I=\int\widehat W Z\,d\mu\), \(d\mu=r^3dV_0\). For any fixed such \(d\) on a tail we have
\[
 \int\widehat W\,\Delta_g v\,d\mu\le C_0\widehat I ,
 \tag{5}
\]
where \(C_0\) depends only on the datum and the fixed powers \(80,1\), independently of \(v\) and \(d\). The threshold for the tail may depend on \(d\).

Indeed, integrate the equation for \(\Delta_g\log\widehat W\) against \(\widehat W d\mu\). Its integral is the negative squared logarithmic gradient in the full weight. The two inequalities (6) and the scalar identity preceding them in [the inverse trace proof](inverse.md) give
\[
 c d(\widehat E_T+a\widehat E_F)+\widehat L^2+\widehat B^2+
 \int\widehat W\,\Delta_g v\,d\mu
 \le C_1\widehat I+C_d a\widehat E_R .
\]
The hats use \(\widehat W\) for all the energies defined there, including \(\widehat L\) for the full logarithmic gradient. The bound on the adverse source proportional to \(Z\) comes only from the two section equations. Their coefficients \(80,1\) are fixed. Equation (7) there holds with the full modified weight, since derivatives of it occur only through \(\widehat L\). The small invariant product \(a\|R_g\|_{\infty,g}\) therefore absorbs the last term up to at most \(\widehat I\) for fixed \(d\) on a tail. This proves (5) with \(C_0=C_1+1\), even if the rescaled \(a\) is not small.

Fix \(0<\delta<1\) below the [Tian integrability exponent](https://arxiv.org/pdf/0801.4179#page=45) at \(\omega_0\). Take \(D_1=C_0+\delta+1\). Suppose some fixed smooth \(p\) has very small integral on the left of (4). Choose a smooth nonnegative \(q\) on \(\mathcal P\) such that
\[
 (1-\ell_p)_+\le q\le(1-\ell_p)_++\eta
\]
by applying a scalar smoothing from above, with \(\eta>0\) arbitrarily small. Fix \(L_0\) sufficiently large, depending only on \(D_1,\delta\) and the datum, as specified below. If the integral is less than \(c(D)=\operatorname{Vol}_0(X)/(16L_0^3)\), take \(\eta\) small enough that
\(\int q^3d\gamma<2c(D)\).
Then choose \(J\) large using \(\gamma_J\downarrow\gamma\), and next pass to a tail in \(n\), so that
\(\int q^3d\gamma_{n,J}<4c(D)\).
All these estimates concern the original measures.

Take a fixed \(J_1\) sufficiently large that
\[
 J^3 \|q\|_\infty^3\operatorname{Vol}_0(X)/J_1\le 4c(D).
\]
Use a smooth cutoff \(0\le\zeta\le1\) supported where
\[
 Z>A(1+r^\alpha),\qquad (Z_b>J\ \text{or}\ r^{-1}>J_1)
\]
and equal to one on the set with \(A,J,J_1\) doubled. These are the rescaled variables. By \(E_n'\subset E_n\), and the normalized average of \(r^{-1}\) for the part with \(Z_b\le J\), we have
\[
 \int \zeta q(x,P_b)^3 Z_b^3\,dV_0\le8c(D).
\]
Let \(\phi\) be the background complex Monge–Ampère potential with density
\[
 1+L_0^3\zeta q(x,P_b)^3 Z_b^3
\]
divided by its mean, and \(\sup\phi=0\). The mean lies in \([1,2]\). The arithmetic and geometric mean inequality gives
\[
 \Delta_g\phi\ge c_2 L_0\zeta^{1/3}q(x,P_b)\,Z-Z,\qquad
 c_2=3\cdot 2^{-1/3}.
\]
Choose \(L_0\) so \(c_2\delta L_0\ge D_1\). In (5) set \(v=D_1 p+\delta\phi\). On \(\zeta=1\),
\[
 \Delta_g v\ge Z\big(D_1\ell_p+c_2\delta L_0 q-\delta\big)
      \ge(C_0+1)Z .
\]
Everywhere else \(\Delta_g v\ge-C_p Z\), with \(C_p\) finite for the chosen \(p\). It follows from (5) that
\[
 \widehat I\le (1+C_p+C_0)
       \int_{\{\zeta<1\}}\widehat W Z\,d\mu .
\]
On this latter set either \(Z_b\le2J,\ r^{-1}\le2J_1\), or \(Z\le2A(1+r^\alpha)\). Taking \(d\) sufficiently large, \(W Z r^3\) is bounded there by the estimates after (14) of [the inverse trace proof](inverse.md). Since \(\phi\le0\) and \(p\) is fixed, we get a bound on \(\widehat I\). Cauchy–Schwarz with the uniform estimate on \(\int e^{-\delta\phi}dV_0\) now gives
\[
 \int (W Z r^3)^{1/2}dV_0
 \le \widehat I^{1/2}\left(\int e^{-D_1 p-\delta\phi}dV_0\right)^{1/2}
 \le C_{d,p,J,J_1}.
\]
This gives the entire family of negative moment bounds (13) there, for every sufficiently large fixed \(d\). No uniform estimate of \(p\) as it varies is required to get a contradiction for one fixed \(p\).

All the arguments after (13) there apply. They produce a covering of the high rescaled volume set by balls with sum of squared radii tending to zero, and an exterior bound on \(\int Z_b^3\log^4(e+Z_b)dV_0\). These statements use the original background geometry for balls and the invariant shape for the integral. On returning to the original metrics the localized uniqueness theorem contradicts the choice of sequence. This proves (4).

## Separation and atoms

In the real space \(L^3(\gamma)\) let \(S\) be the linear subspace of functions \(\ell_p\) and \(N_-\) the cone of almost everywhere nonpositive functions. For a fixed \(\ell_p\), the distance of \(1-\ell_p\) from \(N_-\) is exactly \(\|(1-\ell_p)_+\|_3\). Thus (4) says the distance of \(1\) from the closed convex cone \(\overline{S+N_-}\) is at least \(c(D)^{1/3}\). By separating that cone from the open ball of half this radius about \(1\), there is a dual functional of norm one nonpositive on the cone and taking value at least \(c(D)^{1/3}/2\) on \(1\). Its density in \(L^{3/2}(\gamma)\) is nonnegative since \(N_-\) is in the cone, and it annihilates \(S\) by linearity. Normalizing its value at \(1\) to one gives \(h\) of (2) with \(C(D)=2c(D)^{-1/3}\).

The matrix directions have trace one and are positive. Thus (2) defines a positive current with trace measure \(\pi_*(h\gamma)\). The annihilation of \(S\) gives \(\mathcal C(D_c p)=0\) for every smooth \(p\), and Hölder proves (3).

The measure \(\sigma\) has no atoms. In a chart at a point \(x\) test \(\mathcal C\) against \(D_c(|z|^2\chi(z/s))\), taking \(z(x)=0\), a smooth cutoff equal to one near zero and \(s\downarrow0\). The Hessians are uniformly bounded and converge to zero off \(x\), while at \(x\) they induce a positive definite matrix independent of \(s\). Dominated convergence and \(D_c\)-closedness force \(\sigma(\{x\})=0\). The countable set of atoms of \(\pi_*\gamma\) is therefore \(\sigma\)-null. Applying (3) to its complement proves the stated lower bound on the nonatomic mass.

If the defect is carried by a set of sigma-finite two-dimensional Hausdorff measure, the further implication in [the support theorem](support.md) applies to this current. In particular, using the preprint result specified there, its support must then contain a compact analytic curve.
