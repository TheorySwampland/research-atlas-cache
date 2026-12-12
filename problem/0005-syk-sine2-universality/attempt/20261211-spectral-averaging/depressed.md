# Two additional tests at a possible divergence

Keep [the notation for the fixed-size jet conditions](finite-jet.md), with $H=H(x_0)$, $K=\ker H$, $r=\dim_\mathbb C K$, $P$ the projection onto $K$, $u\in K$ a quartic-flat unit vector, and $R$ the inverse on $K^\perp$, zero on $K$. The two tests below concern the same bad point in that proof, chosen so that **every** neighborhood of its coefficient and eigenprojector pair violates the linear sublevel bound. We give separate arguments for splitting according to the position within the colliding cluster and for a simple critical zero with a rank-one Hessian.

## Position in the cluster

Define
$$
d=\operatorname{rank}_{\mathbb R}\big(w\mapsto P H(w)u\big).
$$
If there are $p$ lower and $q$ upper neighboring eigenvalues in the $r$-cluster for the chosen branch, then
$$
d\le 2\min(p,q)+1,\qquad p+q=r-1.
\tag{1}
$$
In particular any branch at either end of the cluster must have $d\le1$ in order to be responsible for divergence.

Here is a direct proof. On the open set where the chosen eigenvalue $f$ is simple, write $u(x)$ for a local unit vector, and $a=\|\nabla f\|$. At any sequence of regular points tending to the bad pair, the cluster spectral projection tends to $P$ and the chosen projectors tend to $uu^*$. Consequently the map of $w$ into the other $r-1$ eigendirections of the cluster, applied to $H(w)u(x)$, has its first $d$ real singular values bounded uniformly below, after a consistent local phase choice. The contribution of the cluster to the real Hessian of $f$ is the pullback by this map of the diagonal form with coefficients $2/(f-\lambda_j)$, repeated twice for each complex neighbor. The contribution of the outside spectrum stays bounded.

If (1) failed, choose the $d$-dimensional real right singular space and within that space impose the vanishing of the components on the side with fewer neighbors. This leaves at least two real dimensions. All remaining denominators in the cluster have one sign and tend to zero. The restricted Hessian on this space is thus definite with absolute eigenvalues tending to infinity. In particular, in a sufficiently small neighborhood of the pair, the two largest singular values of the full Hessian are bounded below by one.

For completeness, **two** Hessian directions with a fixed positive lower bound suffice here. Let $\mathcal Z$ be the real zero set of the determinant and its coefficient gradient. It has codimension four by [the collision calculation](collision.md). On a compact coefficient annulus, $|f(x)|\le C a$ by homogeneity, and using the eigenprojector as in (6) of [the jet argument](finite-jet.md) gives
$$
\operatorname{dist}(x,\mathcal Z)\le C a^\theta
$$
for some $\theta>0$. Indeed on the product of that annulus with the unit sphere, apply the [compact semialgebraic Łojasiewicz inequality used for weighted contact](contact.md) to $\|H(x)v\|+\sum_e|\langle v,Q_e v\rangle|$ and the distance. Its zero pairs lie over $\mathcal Z$ also at multiple eigenvalues.

In a band $s/2<a\le s$, there is a coordinate derivative $\partial_j f$ with
$\|df\wedge d(\partial_j f)\|\ge c s$. To check this, project the rows of the Hessian perpendicular to $df$ and use its second singular value. Choose a two-column minor of size $\ge c' s$. As in the semialgebraic change of variables in [the jet argument](finite-jet.md), use $(f,\partial_j f)$ and the remaining $M-2$ coordinates, with uniformly bounded multiplicity on this set. The first two output coordinates for $|f|\le t$ have area $O(ts)$ and the inverse Jacobian is at most $C/s$. The remaining output belongs to the $C s^\theta$-neighborhood of the projected compact part of $\mathcal Z$. Its dimension is at most $M-4$, so the tube in $M-2$ dimensions has volume $O(s^{2\theta})$ by [the semialgebraic tube estimate](contact.md). Summing $O(t s^{2\theta})$ over dyadic bands gives the required linear bound, contradicting the choice of pair. This proves (1), and also reproves the exclusion of rank at least two at a simple bad point.

## A simple zero with a rank-one Hessian

Now take $r=1$ and assume the Hessian has real rank one at the critical zero. Use the scalar Schur complement at **fixed energy zero**
$$
F(w)=u^*H(x_0+w)u-
u^*H(x_0+w)Q(QH(x_0+w)Q)^{-1}QH(x_0+w)u,\qquad Q=I-P.
$$
The inverse acts on $K^\perp$. This is the determinant times a nonvanishing analytic factor. So is the simple eigenvalue near this point. Thus a linear sublevel estimate for $F$ suffices. Its homogeneous terms are the signed $p_j$ in [the jet argument](finite-jet.md). By real analytic splitting of the nondegenerate coordinate, and a possible change of sign, use coordinates
$$
F=s^2+h(w'),\qquad \operatorname{ord}_0 h\ge3 .
$$
Indeed the critical point in the $s$ direction is an analytic function of the remaining coordinates by the implicit function theorem. Translate by it and absorb the nonzero quadratic coefficient by a square root. The residual cubic equals the original cubic on the Hessian radical up to the common sign, since the shift starts at order two.

Suppose this cubic is nonzero. Take an axis $x$ in the residual variables on which it is nonzero, with the other variables denoted by $z$. By Weierstrass preparation and an analytic translation of $x$, write
$$
h=e(x,z)(x^3+a(z)x+b(z)),\qquad e(0,0)\ne0 .
\tag{2}
$$
The translation eliminates the quadratic term in $x$. Then **a necessary condition for divergence** is
$$
\operatorname{ord}_0 a\ge4,\qquad \operatorname{ord}_0 b\ge6 .
\tag{3}
$$
This must hold for every allowed axis. In particular, if the cubic is nonzero it must be a cube of a real linear form times a scalar. The statement also excludes some cases with a pure cube and low higher-order terms.

To prove it, the discriminant $\Delta=-4a^3-27b^2$ is not identically zero. If it were, the monic cubic would have a repeated factor over the meromorphic field of $z$. On a complex open set where the root is regular as a meromorphic function, both $h$ and its full gradient vanish on its graph. The roots tend to zero at the base. At $s=0$ this gives complex singular points of the original determinant of codimension at most two, contrary to [the codimension-four theorem](collision.md). The analytic coordinate changes and units complexify in a sufficiently small neighborhood.

For each $z$ off the zero set of $\Delta$, call the three complex roots $\xi_i$ and put $L=\max|\xi_i|$. Their sum is zero, so at least two are separated by at least $L$. Shrink the box to ensure $L\le1$. We claim
$$
\int_{|x|\le c}|x^3+a x+b|^{-1/2}\,dx
\le C L^{-1/2}\big(1+|\log|\Delta||\big).
\tag{4}
$$
Scale the roots to maximum modulus one and integrate on the entire real axis. Outside $[-3,3]$ the integral is uniformly bounded. Inside, at least one root has distance at least $1/2$ from the current point. For the other two, with scaled separation $l$, the integral of the two inverse square roots costs at most $C(1+\log^+(1/l))$. Indeed in the portion closer than $l/2$ to one root, bound the other inverse square root by $(2/l)^{1/2}$ and integrate the first over length $l$. In the remainder, on the portion closer to one root bound by the inverse distance to it, with the lower cutoff $l/2$. Since the unscaled separations are at most two, the discriminant formula yields $l\ge|\Delta|^{1/2}/4$. This proves (4).

The relations among roots and coefficients yield
$L^{-1/2}\le C|a|^{-1/4}$ and $L^{-1/2}\le |b|^{-1/6}$ when the corresponding coefficient is nonzero. If (3) fails, one of these bounds belongs locally to $L^{1+\epsilon}$ in $z$ for some $\epsilon>0$. Indeed an analytic function of finite order $m$ has a directional derivative of order $m$ bounded away from zero on a small box, and its sublevel volume is $O(t^{1/m})$ by the univariate divided-difference bound on slices. Apply this also to $\Delta$ to get all finite moments of $|\log|\Delta||$. Hölder and (4) show that $|h|^{-1/2}$ is locally integrable. Finally the length in $s$ of $\{|s^2+h|\le t\}$ is at most $C t |h|^{-1/2}$ whenever $h\ne0$, by direct evaluation of the two square roots. This proves the required linear bound with the bounded density factor of the coordinate change. Thus (3) follows.

In the original coordinates the coefficient of $x^2$ removed in the preparation has zero constant term. Under (3) the homogeneous cubic before translation is therefore a nonzero scalar times the cube of a linear form, as claimed. The case of vanishing residual cubic and the case in (3) are not excluded by this calculation.

## A tangent cone test

There is also a simple algebraic necessary condition on the first nonzero homogeneous term of the determinant. This condition can be useful for a rank-zero Hessian at a simple zero. For a large multiple zero it can be weak.

Let $P(w)=\det H(x_0+w)$, $m$ its order at zero and $P_m$ the first nonzero homogeneous part. At a bad point $m\ge2$, and
$$
\operatorname{codim}_{\mathbb C}\{\nabla P_m=0\}\le m.
\tag{5}
$$
In particular for $r=1$, $p_2=0$ and $p_3\ne0$, the cubic has critical set of complex codimension at most three. This strengthens the common-gradient codimension bound four in [the jet argument](finite-jet.md) for this case. More generally when $r=1$ this test applies to the first nonzero $p_j$ because the scalar Schur complement differs from the determinant by a unit.

Here is the local analytic input. By [Mustaţă and Popa, Theorem E(3)](https://arxiv.org/pdf/1807.01935#page=5), the local minimal exponent is at least the complex codimension of the affine critical set of $P_m$ divided by $m$. The theorem uses the dimension of the singular locus of the projectivized tangent cone, giving this formula also in the smooth projective case. If (5) fails, the minimal exponent is greater than one. By definition the local Bernstein–Sato polynomial $b(s)$ then has a simple root at $-1$ and no other root with real part at least $-1$.

We include the implication for the real sublevel estimate rather than assuming continuity of an unweighted determinant density. In a small neighborhood use the local functional equation
$b(s) P^s=\mathcal D(s)P^{s+1}$ with analytic coefficients polynomial in $s$. For compactly supported nonnegative smooth $\psi$ there, the signed-side integrals
$$
Z_\pm(s)=\int_{\{\pm P>0\}}\psi(w)|P(w)|^s\,dw
$$
are holomorphic for $\Re s>0$. For sufficiently large $\Re s$ integration by parts gives
$b(s)Z_\pm(s)=\pm\int_{\{\pm P>0\}}(\mathcal D(s)^{\mathsf t}\psi)|P|^{s+1}\,dw$
with the formal transpose. This is valid across the zero set by taking the real part of $s$ large relative to the finite differential order. Applying the same equation once more extends the right side meromorphically past $-1$, with the additional denominator $b(s+1)$. The numerator has at most polynomial vertical growth there by the compact support. Hence on a strip $-1-\epsilon\le\Re s\le1/2$ with small $\epsilon>0$, $Z_\pm$ have only a possible simple pole at $-1$ and polynomial growth away from it.

Apply Mellin inversion to a smooth nonnegative cutoff supported in $(1/4,2)$ and at least one on $[1/2,1]$, evaluated at $|P|/t$. In the integral of the resulting expression against $\psi$ use $Z_+(s)+Z_-(s)$ and move the line from $\Re s=1/2$ to $-1-\epsilon$. The integrand contains $t^{-s}$ and the rapidly decaying Mellin transform of the cutoff at $-s$. The residue costs $O(t)$, and the new line $O(t^{1+\epsilon})$. Summing the bounds on dyadic annuli of $|P|$ proves the linear sublevel estimate where $\psi=1$. If an eigenvalue has size at most $t$ there, the bounded remaining eigenvalues force $|P|\le C t$. Hence this linear estimate suffices for the eigenvalue as well, proving (5). No converse is used.
