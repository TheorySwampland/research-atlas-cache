# A proposed uniform Hodge bound for smooth projective Calabi–Yau threefolds

**Status.** Complete candidate argument assembled 2026-12-12 UTC. It is intended as a paper proof for scrutiny. It has no human verification or Lean certificate. The [continuous manuscript](manuscript.pdf) gives the entire proof in one file, with [TeX source](manuscript.tex) and a [versioned review record](review.md). This outline uses the linked notes as parts of its argument. The [source record](source.md) identifies the existing results and [middle.md](middle.md) explains how this use of the OpenAI diagonal estimate differs from the earlier conditional application.

## Theorem

There is a single nonnegative integer $B$ such that every smooth connected projective complex threefold $X$ with
$$
K_X\simeq\mathcal O_X,\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0
$$
satisfies $h^{1,1}(X)+h^{2,1}(X)\le B$.

## Organization of the argument

The middle Betti number is controlled by the Hodge structure of the volume form on a very general deformation. The same diagonal construction applied directly to divisors has a problem. Divisors can restrict nontrivially to the exceptional corrections. We modify each factor before forming the final diagonal system. Independent differentiation and adjunction serve different purposes. Differentiation bounds the dimensions of fibres of the residual base, and adjunction removes the residual components dominating one factor. We then use a mixed Hodge estimate to sum the contributions over the surfaces in the two factors.

The only dimension that occurs in the last estimate is the dimension of a space of primitive divisor classes. Its square root, divided by that dimension, tends to zero. Throughout the proof $C$ can change between displays and is absolute. A subscript $R$ allows the constant to depend also on the real parameter $R\ge1$, which will be fixed **before** taking the Picard number large.

## Reduction to large minimum volume

By Hodge symmetry and the Lefschetz theorem on $(1,1)$-classes,
$$
h^{1,1}=\rho=b_2,\qquad h^{2,1}=(b_3-2)/2.
$$
The [middle bound](middle.md) applies to every threefold in the statement. It uses only the [two-curve estimate](positivity.md), the [smooth diagonal estimate](diagonal.md), the unobstructed full deformation and the fibre case. The Picard argument below does not use smoothings or the value of the middle bound.

Suppose for a contradiction there is a sequence with $\rho\to\infty$. Passing between smooth projective flop models preserves both Betti numbers by [Batyrev](https://arxiv.org/abs/alg-geom/9710020). By [Engel et al., Corollary 8.3](https://arxiv.org/pdf/2507.00973v1), we may discard the case of any fibred smooth projective flop model. Choose on a smooth model an integral big nef $L$ minimizing the volume of actual positive-dimensional movable integral systems as in [the selector argument](selector.md). Put $V=L^3$, $q=V^{1/3}$. The bounded-$V$ case has bounded Picard number, so we may take $q\to\infty$.

The [second Chern estimate](chern.md) and [the selector argument](selector.md) give the following data on that smooth model, still denoted $X$.

* The morphism associated to sufficiently divisible multiples of $L$ is a small birational morphism $X\to T$, possibly an isomorphism. It has $L=f^*A_T$ for an ample Cartier divisor $A_T$ and a fixed multiple $\ell A_T$ is very ample.
* There is an ample rational $h$, $1\le h^3\le2$, with $qh-L$ nef, $\epsilon(h;x)>1/7$ very generally and $h^2S\ge c q$ for every prime divisor $S$.
* After normalization $h^3=1$ the primitive divisor space $U=\{u:h^2u=0\}$ with norm $\|u\|^2=-h u^2$ satisfies
    $$
    |S h u|\le C h^2S\,\|u\|
    \qquad\text{for all prime divisors }S .
    \tag{1}
    $$

Use the rational $h$ for constructions with sections. Rescale to cube one for real cohomology afterwards, absorbing a factor between $1$ and $2^{1/3}$ into the constants.

## The modified diagonal

Use the polarization construction in [diagonal.md](diagonal.md), up to the proof that the stable base of $a_0 h_1+b_0 h_2-\frac14E$ on the ordinary diagonal blowup has no component dominant on both sides. The [simultaneous differentiation argument](mixed.md#removing-a-codimension-two-centre-in-the-first-blowup) ensures, at bounded cost, that the entire exceptional bundle over any prime surface is not contained in the base. Use the original unperturbed order $1/4$ here. Pass to a multiple realizing the stable base locus, then take tenfold products, keeping the denominator and multiplying the coefficients by ten.

The [independent differentiation lemma](product.md) now gives a system of order $2+s$ per unit degree with $1/4<s<1/2$. Its two minimal tensor factors become free on individual modifications after removal of their fixed divisors. The base on each geometric generic projection fibre away from the diagonal consists of finitely many points. Their orders after division by the degree tend to zero by [the multiplicity estimate](multiplicity.md). For exceptional surface images that estimate uses a nef class from the incidence and the degree of a covering curve at the blowup creating the surface. The first diagonal exceptional is free over a very general coordinate after subtraction of the prescribed order.

Apply [the adjoint construction](adjoint.md) to obtain smooth projective varieties $X_i,Y$ and projective birational morphisms $f_i:X_i\to X$ and $g:Y\to X_1\times X_2$. We use the notation $A_i$ of that construction for the classes called $D_i$ in [Proposition 3 of the mixed estimate](mixed.md#a-version-on-modified-factors). Suppressing pullbacks,
$$
D=A_1+A_2-tF-Z,\qquad 1/4\le t\le1.
\tag{2}
$$
Here $A_i$ are ample on the two threefolds, $A_i\ge\delta f_i^*h$ in nef order and $f_{i*}A_i=d_i h$, with $0<c\le d_i\le C$. The form $D$ is Kähler and dominates $\delta(A_1+A_2)$ in smooth representatives for an absolute $\delta>0$. Its volume is bounded above by $20A_1^3 A_2^3\le C$, and $A_i^3\ge\delta^3$. The resolution also maps to the ordinary blowup of the original diagonal.

The only $g$-exceptional prime dominant on either side is the strict diagonal exceptional $F$. A general fibre of $Y\to X_i$ is the other modified factor blown up at the one diagonal point. The effective $Z$ consists of the other exceptional primes with nonnegative coefficients. Each four-dimensional centre of $g$ is the product of two surfaces exceptional on the individual modifications. No extra divisor on $Y$ has centre the full first exceptional bundle over a prime surface. Thus the hypotheses of the modified-factor estimate really concern the **final** system. These properties come from taking the span of the two systems in [adjoint.md](adjoint.md), not just the preliminary system of [product.md](product.md).

## Divisor classes on the two factors

In $U$ take the common kernel $U_0$ of the two linear forms $u\mapsto A_i^2 f_i^*u$. Write $r=\dim U_0\ge\rho-3$, and choose an orthonormal basis $e_j$ of $U_0$. Define
$$
P_{ij}=f_i^*(h e_j),\qquad
A_i\alpha_{ij}=P_{ij}\quad\text{on }X_i .
$$
Hard Lefschetz gives the unique $(1,1)$ classes $\alpha_{ij}$. They satisfy $A_iP_{ij}=0$. The matrices
$$
B_i(j,k)=-\int_{X_i} A_i\alpha_{ij}\alpha_{ik}
$$
lie between $c I$ and $C I$ as quadratic forms, by the primitive lift estimate (17) of [mixed.md](mixed.md). This is a bound on the operator norm as well as on the normalized trace.

For fixed $R\ge1$ set
$$
\omega_R=D+R A_1,\quad \lambda=(1+R)^{-1},\quad
v_R=\frac1r\sum_{j=1}^r
     \left(P_{1j}\alpha_{2j}-\lambda\alpha_{1j}P_{2j}\right).
\tag{3}
$$
It is a real $(3,3)$ class. Multiplication by $(1+R)A_1+A_2$ annihilates it, since the cross terms cancel and $A_iP_{ij}=0$. Squaring and integrating gives
$$
\int_Y v_R^2=-2\lambda r^{-2}\operatorname{tr}(B_1B_2),
\qquad
\left|\int_Y v_R^2\right|\le C/r .
$$
On a resolution of the closure of the diagonal in $X_1\times X_2$ the integral of (3) equals
$$
\kappa_R=\frac{-\operatorname{tr} B_2+\lambda\operatorname{tr} B_1}{r}.
$$
Indeed each $P_{ij}$ comes from $X$, so the indicated integrals push forward to $X_2$ and $X_1$ respectively. In particular $c_0\le|\kappa_R|\le C$ whenever $R\ge R_0$ for absolute $c_0,R_0>0$. Since top cohomology on the resolution is one-dimensional, the projection formula gives
$$
F v_R=\kappa_R F h_1^3,\qquad h_1=f_1^*h .
\tag{4}
$$
For precision one may resolve $F$ and its map to the diagonal resolution to compute this equality, then push forward. Also $h_1^3=A_1^3/\int_{X_1}A_1^3$ in cohomology.

## The error and the fixed intersection

Apply Proposition 3 of [mixed.md](mixed.md) to $\omega_R$ with the first class rescaled by $1+R$ and the second unchanged. Its first primitive lifts are rescaled by $(1+R)^{-1}$. Using both orders of the factors therefore gives
$$
\|Z v_R\|_{\omega_R}\le C_R/\sqrt r .
\tag{5}
$$
The hypotheses of that proposition use (1), with no bound on the number of correction surfaces. Combining (2)–(5),
$$
\omega_R v_R=-t\kappa_R F h_1^3-Zv_R,\qquad
\|\omega_R v_R\|_{\omega_R}\le C R^{-3/2}+C_R/\sqrt r .
\tag{6}
$$
For the last step use the fibre proof of (5) in [diagonal.md](diagonal.md) with $A_1$ as base Kähler form. The fibre divisor is the exceptional plane, $D_x|_{F_x}=t\mathcal O(1)$ numerically, $D_x^3\ge\delta^3 A_2^3\ge c$. Normalizing the base measure by $A_1^3$ costs a bounded factor. The constants of this fibre estimate are independent of $R$.

The ordinary Lefschetz decomposition argument of [diagonal.md](diagonal.md) gives
$$
\|v_R\|_{\omega_R}\le C R^{-3/2}+C_R/\sqrt r .
\tag{7}
$$
We need an intersection with $D^3$, whereas (6) uses $\omega_R$. The required cancellation is
$$
\int_Y A_1 v_R D^2=0.
\tag{8}
$$
In fact $A_1v_R=-\lambda\sum_jP_{1j}P_{2j}/r$. The difference $g_* D^2-(A_1+A_2)^2$ is supported on the four-dimensional centres. Both $P_{ij}$ terms restrict to zero on the corresponding exceptional surfaces because their maps to $X$ have image of dimension at most one. The product term is zero by $A_iP_{ij}=0$ and degree. This proves (8), without asserting that the class $A_1v_R$ is zero.

Intersecting (6) with $D^2$ and using (8) gives
$$
\left|\int v_R D^3+t^3\kappa_R\right|\le C_R/\sqrt r .
\tag{9}
$$
Indeed $\int Fh_1^3D^2=t^2$ by the plane calculation and the $\omega_R$-norm of $D^2$ is bounded for fixed $R$ by pointwise comparison and volume. Finally, set
$$
z=D^3-\frac{\int A_1^3D^3}{\int A_1^3 A_2^3}\,A_2^3 .
$$
Then $A_1^3 z=0$, $\int v_R A_2^3=0$ by degree, and $\|z\|_{\omega_1}\le C$ by (2) and the volume comparisons. The metric estimate (4) in [diagonal.md](diagonal.md) applies to the fixed class $z$ with stretching form $A_1$, whose pointwise rank is at most three. Hence (7) and (9) imply
$$
4^{-3}c_0
\le C_R/\sqrt r+
\big(C R^{-3/2}+C_R/\sqrt r\big)R^{(3-1/22)/2}
\qquad (R\ge R_0).
$$
Fix $R$ so large that $C R^{-1/44}<4^{-3}c_0/2$. With this $R$ fixed, the remaining terms tend to zero as $r\to\infty$. This contradiction bounds $\rho$. Together with the middle bound it proves the stated sum bound. $\square$

The argument does not assert a numerical optimum, a universal polarization degree, or finiteness of deformation types.
