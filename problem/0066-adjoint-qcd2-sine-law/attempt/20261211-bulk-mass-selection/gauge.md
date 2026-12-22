# The canonical thermal history in a small axial box

This note verifies the geometric step in [the bounded mass packet](mass-packet.md). Only a prefix under the scalar law is used. All limits below take the spatial current cutoff away at **fixed** circle length $L$ and inverse temperature $T$. The argument follows the curvature cancellation in [the earlier calculation][curv] and uses a smooth finite Fourier window to simplify the area contraction. For the deterministic gauge theorem and the continuity criterion we use [Chevyrev, Klose and Mohamed, v1][ckm].

## A matched finite window

Use anti-Hermitian gauge coordinates $H=ih_{\rm c}$, with the isometric Lie metric corresponding to the generator convention of the problem. Let $D_H=\partial_x+[H/L,\cdot]$. On the open alcove its kernel consists exactly of the constant Cartan vectors. Use real orthonormal spatial/color Fourier coordinates $e_j$ for the orthogonal complement, in complete real planes. Take a smooth even real $w$ between zero and one, one on $[-1,1]$, zero outside $(-2,2)$, and write $w_R(n)=w(n/R)$. Include the whole soft set with weight one for large $R$. At the finite history stage use electric current squares with coefficients multiplied by $w_R(n)^2$, including the same weight on the angular scalar subtraction. The closures converge exactly as in [regulator](regulator.md), since the difference from the full centered tail satisfies the same absolute bounds. The whole constant Cartan rotor is retained. No center insertion is made at finite cutoff.

In the regular radial chart of (1) of [regulator](regulator.md) the real noise profiles are $g w_R(n_j)D_H^{-1}e_j$. Their squares give the required nonconstant electric form because $D_H$ is skew and $w_R$ is constant in each real plane. The profiles are smooth at fixed $R$ on every compact interior killing domain. The real basis avoids an ordering drift in a complex charge. A simultaneous reversal of the signs of the independent drivers has no effect on the law. Use the independent current kicks in the verification of (3) of [the packet argument](mass-packet.md) with the sign in which the inverse time-ordered vector implementer is $\Gamma(q_R)$. In that rotating frame the conjugated free form has spatial connection
$$
 A_x=q_R(H/L)q_R^{-1}-(\partial_x q_R)q_R^{-1},
 \qquad A_t=0 .
 \tag{1}
$$
This is the affine transformation of the covariant free form, with both real hands and all scalar terms. At the thermal seam retain the temporal transition consisting of the residual Cartan rotation times $q_R(T)^{-1}$. This identifies (1) at the two ends when $H_T=H_0$. On an interior time prefix there is no seam rotation.

The unconditioned rotor starts with normalized radial Haar measure $J\,dh$. The equations are
$$
 \begin{split}
 dH_t&=g\sqrt L\,dB_t+\frac{g^2L}{2}\nabla\log J(H_t)\,dt,\\
 dq_R(t,x)&=q_R(t,x)\circ
      g\sum_j w_R(n_j)(D_{H_t}^{-1}e_j)(x)\,dW_t^j,\qquad q_R(0,x)=1 .
 \end{split}
 \tag{2}
$$
The Brownian coordinates $B$ and $W$ are independent. This is the radial divergence form and the finite-coordinate kick limit. The sign in the second line is right multiplication because the inverse of each new kick is appended on the right. There is no mixed Itô correction from $H$. The rotor stays in the open alcove almost surely on any fixed finite time interval. For example conjugation by $\delta=\sqrt J$ identifies its semigroup with the ground-state transform of killed Brownian motion on the alcove by (7) of [regulator](regulator.md). The positive first Dirichlet eigenfunction gives a conservative transform and zero probability of boundary hitting in finite time. Thus one may localize to compact regular domains exhausting the alcove.

## The diagonal curvature drift

The Stratonovich product rule in (1) gives with $O_R=\operatorname{Ad}q_R$
$$
 dA_x=O_R\left(dH_t/L-g\sum_j w_R(n_j)e_j\circ dW^j_t\right).
$$
In the second term differentiation of $O_R$ contributes $-g^2 O_R T_R/2$ in drift, where
$$
 T_R=\sum_j w_R(n_j)^2[(D_H^{-1}e_j)(x),e_j(x)] .
$$
On a real root plane with $[H,X]=aY$, $[H,Y]=-aX$, $[X,Y]=\alpha^\sharp$, the diagonal inverse kernel is $-\mathsf J\sum_n w_R(n)^2/(2\pi n+a)$, with $\mathsf J X=Y$. Both plane directions contribute, giving twice this scalar sum times $\alpha^\sharp$ with positive sign. Cartan brackets vanish. Pairing $\pm n$ gives $2a/(a^2-(2\pi n)^2)$. Hence the sum tends to $\frac12\cot(a/2)$ with error $O(1/R)$ uniformly after retaining the soft terms. In particular
$$
 T_R=\nabla\log J+O_N(1/R).
$$
This cancels the rotor drift, including its singular parts. Combine the independent constant Cartan noise with the sign-reversed nonconstant noise as one cylindrical spatial noise $\mathcal W$. The full scalar Fourier window $P_R$ below includes the constant modes and acts by multiplication by $w_R(n)$ on **every color**. We obtain
$$
 dA_x=g O_R P_R\,d\mathcal W+b_R\,dt,\qquad
             |b_R|\le C_N g^2/R .
 \tag{3}
$$
The angular Coulomb scalar in the fermion trace has no role in this Lie-algebra-valued drift.

For each fixed regular domain the coefficients in (2) satisfy
$$
 \sum_j |v_j(x)|^2\le C,\quad
 \sum_j |v_j(x)-v_j(y)|^2\le C|x-y|,\quad
 \sum_{|n_j|>R}|v_j(x)|^2\le C/R,\quad
 v_j=D_H^{-1}e_j .
 \tag{4}
$$
Use the inverse Fourier denominators and split the increment sum at $|n|\asymp |x-y|^{-1}$. Smoothly extend the coefficients off this domain before estimating. Itô isometry and the martingale moment inequality in the matrix equation, followed by Gronwall, give moments of order $p$ of spatial and temporal increments bounded by $C_p(|x-y|^{p/2}+|t-u|^{p/2})$. Indeed the square-summed coefficient differences have the bound (4) plus $C|q_R(x)-q_R(y)|^2$, and the corresponding drift differences follow by Cauchy–Schwarz on the sums of products. The same estimates for two cutoffs on the same noise give pointwise $L^p$ Cauchy convergence by the tail bound. Kolmogorov and interpolation give convergence in every strictly smaller Hölder exponent below $1/2$, using arbitrarily high moments on this fixed domain. One need not estimate moments of the inverse wall distance.

## Bottom transition and independent limits

At the bottom $t_0$ of any one row of boxes make the time-independent spatial gauge change setting (1) to zero there. Its transport from $y$ to $x$ before that change is
$$
 q_R(t_0,x)\exp(-(x-y)H_{t_0}/L)q_R(t_0,y)^{-1}.
 \tag{5}
$$
Thus the gauge rotation used in (3) on a box is replaced by a predictable orthogonal matrix $\widetilde O_R$ with the same convergence and spatial Hölder bounds in the box. Only the reset factor is fixed from the past at the row bottom. The product still evolves with the noise inside the row. The reset is local and need not be a periodic gauge transformation on the cylinder.

On any fixed finite grid in the prefix the limiting martingale measures in these frames are ordinary independent white noises on the disjoint boxes. More explicitly, the first stochastic integrals against deterministic square-integrable tests converge by the contraction of $P_R$, strong convergence to the identity and convergence of $\widetilde O_R$. In the limit the brackets of any finite family of spatial tests at time $t$ are their deterministic $L^2$ inner products, using orthogonality on each spatial interval. This also holds across a change of row. The continuous martingale characterization gives the joint white noise, with zero cross covariance on disjoint boxes. This argument does not condition on the rotating frame. On regular-domain extensions maintain orthogonality by solving the same group equation with smoothly extended coefficients. All comparisons on the event of no exit agree with the true ones. Alternatively pass first to the unconditioned true process in probability, where boundedness of the orthogonal matrices gives the same isometry proof.

We need the two enhanced levels of these same noises. We give details in unit-box coordinates, absorbing fixed constants in moment estimates. The pullback of the limiting curvature gives white noise of strength $gb$, for side length $b$, since curvature is a two-form and area noise scales as the square root of area.

## Uniform control of the line integrals and areas

Write a right-oriented nonvertical segment as $(x,h(x))$, $x\in I$, with $h$ affine, zero time at the row bottom. For the martingale part of (3) the first level is integration against $f_h(u,x)=1_I(x)1_{0<u<h(x)}$. For two segments with the same horizontal projection put $\Delta=\int_I|h-\bar h|$ and $l_*=\max(|\ell|,|\bar\ell|)$ for their larger length. The first difference has $L^p$ norm at most $C_p\sqrt\Delta$ by the martingale inequality and the covariance contraction. A single level has bound $C_p\sqrt{|I|}$.

The symmetric second level is half the tensor square. For the antisymmetric part test with an antisymmetric color tensor $T_0$. Up to fixed factors the deterministic kernel of the quadratic integral is
$$
 \operatorname{sgn}(y-x) f_h(u,x) f_h(v,y) T_0 .
 \tag{6}
$$
It is symmetric under exchange of both entries. The product rule in stochastic time splits it into an ordered double Itô integral and its same-time contraction. For the former two applications of the martingale inequality give an $L^{p/2}$ bound by $C_p$ times the Hilbert–Schmidt norm of the deterministic kernel. To see this for a nonsimple kernel approximate it by simple tensors on ordered time rectangles. At the outer time the adapted inner stochastic integral is a spatial vector, contracted by $P_R\widetilde O_R^*$, which has norm at most one. Use Minkowski in that spatial and time square integral and the inner martingale inequality for each deterministic row. Approximation in Hilbert–Schmidt norm proves the claim and also convergence at fixed segments from convergence of the first integrals. The kernel difference has squared norm at most $C|I|\Delta$, since at least one argument is in the difference strip.

For the contraction the kernel of $P_R^2$ is a scalar convolution $K_R$ with $\|K_R\|_1\le C$ and $\int |K_R(z)|\operatorname{dist}(z,0)^\rho dz\le C_\rho R^{-\rho}$ for $0<\rho<1$. These follow by Poisson summation of the smooth compact multiplier. At each noise time the spatial contraction integrates on $I_u^2$, $I_u=\{x\in I:u<h(x)\}$, the kernel
$$
 \operatorname{sgn}(y-x) K_R(x-y)
     \operatorname{tr}\big(T_0\,\widetilde O_R(u,x)\widetilde O_R(u,y)^t\big).
$$
At $x=y$ the trace vanishes. Its magnitude is bounded by the spatial $\rho$-Hölder norm times $|x-y|^\rho$ on the boxes, which are shorter than half the period. Therefore the contraction tends to zero by (4)–(5). Even without that rate its difference for the two segments costs at most $C\int|I_u\triangle\bar I_u|du=C\Delta$ by the uniform $L^1$ bound. This is at most $C\sqrt{l_*\Delta}$ on the unit box. This calculation is the reason to use a smooth window. The finite spatial contraction was retained before passing to the limit.

The drift primitive of (3) is uniformly $O(1/R)$ and its difference between the two heights is at most $C|h(x)-\bar h(x)|/R$. Its first level is an ordinary spatial integral. Mixed second levels can be integrated with the drift in the outer spatial variable, by the product identity for the two orders. The inner martingale primitive on $I\cap(-\infty,y)$ has moment bound $C_p\sqrt{|I|}$ and its difference bound $C_p\sqrt\Delta$, uniformly in $y$. Minkowski thus gives difference at most $C_p R^{-1}(|I|\sqrt\Delta+\Delta\sqrt{|I|})$, sufficient for the same area exponent. The pure drift term is easier. Consequently
$$
 \|\Delta X_R\|_{p}\le C_p\Delta^{1/2},\qquad
 \|\Delta\mathbb X_R\|_{p/2}\le C_p(l_*\Delta)^{1/2}.
 \tag{7}
$$
Vertical segments vanish, and reversal uses the two geometric identities. The estimates hold for each fixed grid without a uniform bound on the number of boxes when $L,T$ grow.

By [Theorem 2.24 of Chevyrev–Klose–Mohamed][kol] these two estimates at arbitrarily high moments bound the axial norm of any exponent $\alpha'<1/2$ above $1/3$, including the growth norm, after choosing $p$ large enough. The natural finite-$R$ continuous versions qualify because they are zero at the bottom and on vertical lines, and finite-$R$ smoothing in time gives ordinary smooth lifts converging in every strict exponent below $1/2$. To pass to any $\alpha<\alpha'$ one can use compactness directly. On a bounded $\alpha'$-set the two levels are equicontinuous in the segment endpoints. First remove the two small nonoverlapping horizontal pieces. Comparison to their bottom projections bounds their first levels by $C|\Delta x|^{\alpha'}$, their second levels by $C|\Delta x|^{\alpha'}$ as well by bounded length, and Chen's relation controls the cross terms. The common horizontal part is controlled by the area metric. Near a vertical segment comparison with the bottom suffices. Uniform convergence of the two levels on segments then gives convergence in the smaller exponent by interpolation of the growth and difference bounds. Tightness and the joint fixed-segment convergence just proved give joint convergence in the smaller axial norm, first on regular domains and then by exhaustion. The limiting second level is the geometric one for the limiting martingale noise, with ordered integral (6) and zero antisymmetric contraction, so it is a function of that noise in each box. In particular the **enhanced** limits are independent.

## From the unconditioned law to the thermal prefix

Let $p_t$ be the scalar radial heat kernel relative to normalized radial Haar measure. The prefix of length $T/2$ under the normalized scalar heat loop has density $p_{T/2}(H_{T/2},H_0)/Z_{\rm rad}$ relative to the stationary unconditioned process. It is uniformly bounded for large $g^2 L T$. Indeed the kernel is the class-function heat kernel of the compact group. The expansion in characters converges absolutely and uniformly away from time zero by the bound by the dimension and the quadratic Casimir growth, and $Z_{\rm rad}\ge1$. The additional independent current drivers and final residual Haar integration do not change this prefix comparison. No claim is made that the already fermion-weighted law has this pointwise bound.

Together with the norm convergence this proves the probabilistic input to (5)–(6) of [the packet argument](mass-packet.md). In particular a fixed ball strictly within [Theorem 6.1][coul] is missed with probability tending to zero on a single rescaled limiting box as $b\downarrow0$, by homogeneity of the two enhancement levels. For each finite grid the rare-event estimate may first take $R\to\infty$ using closed complements of open balls. Only after this operation are the cylinder sizes sent to infinity. The proof uses no interchange between the ultraviolet limit and a growing number of observations.

[curv]: https://github.com/TheorySwampland/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/current-driven-curvature.md
[ckm]: https://arxiv.org/html/2607.22236v1
[kol]: https://arxiv.org/html/2607.22236v1#S2.SS8
[coul]: https://arxiv.org/html/2607.22236v1#S6.SS1
