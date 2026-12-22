# Quartic compression and a weighted level-repulsion bound

This is a finite-dimensional argument for [the repaired problem](../../problem.md). It gives an almost-sure rank statement, an unweighted lower bound and a determinant-weighted upper bound. The upper bound loses control when the compressed covariance is small. The uniform unweighted microscopic limit is open.

## Statement

Use $n=N/2=4k+1\ge5$, $D=2^{n-1}$, $M=\binom{2n}{4}$, $m=\binom n2$, and the positive-parity pencil $H(J)=M^{-1/2}\sum_A J_AQ_A$ from [the source record](source.md). Label its eigenvalues in increasing order. For a set $I$ of $r$ labels, let $U_I$ be the matrix of their orthonormal eigenvectors, $d=r^2$, and define

$$
L_I:\mathbb R^M\longrightarrow\operatorname{Herm}(r),\qquad
L_I x=U_I^*H(x)U_I,\qquad
w_I=\sqrt{\det(L_I L_I^*)}.
$$

Here $\operatorname{Herm}(r)$ is a real Euclidean space with inner product $\operatorname{Tr}(AB)$. The weight is independent of the choice of basis of the spectral subspace. It includes the two real components of every off-diagonal entry. The [earlier Rice estimate](https://github.com/TheorySwampland/syk-r-concentration/blob/2a42bc063500161827d075c5dac8dc182c114a87/research/syk-sine2-universality/work/mobility-wedge-rice.md) used the $r$ diagonal entries alone.

Write $\rho_r$ and $\omega_r$ for the expectation of the sum of point masses at $(\lambda_{i_1},\ldots,\lambda_{i_r})$ over ordered distinct labels, with weights $1$ and $w_{\{i_1,\dots,i_r\}}$, respectively. Put $\Delta_r(x)=\prod_{i<j}(x_j-x_i)$.

**Theorem.** For $1\le r\le m$ the following assertions hold.

1. Almost surely every $L_I$ is onto, simultaneously. Every selection of $r$ distinct labelled eigenvalues has an absolutely continuous law. With $f_r=d\rho_r/dx$, one has
    $$
    f_r\in L^{1+p}(\mathbb R^r),\qquad
    \int_{\mathbb R^r}\frac{f_r(x)^{1+p}}{|\Delta_r(x)|^{2p}}\,dx<\infty
    \quad\left(0<p<\frac{2}{D(D-1)d\binom Dr}\right).
    $$
2. There is a constant $C_r$ depending only on $r$ such that
    $$
    \omega_r(dx)\le C_r D^d|\Delta_r(x)|^2\,dx.
    \tag{1}
    $$
    In particular the expected sum of the weights over ordered distinct tuples in any interval of length $R/D$ is at most $C_r R^d$.
3. For $r<m$ there are absolute $c,C>0$ such that on $\|x\|_2\le c n^{-13}$,
    $$
    \rho_r(dx)\ge e^{-C n^4\log n}|\Delta_r(x)|^2\,dx,\qquad
    \omega_r(dx)\ge e^{-C n^4\log n}|\Delta_r(x)|^2\,dx .
    \tag{2}
    $$
    The estimate comes from an isolated $r$-fold zero of the actual quartic pencil.

No lower bound at a prescribed eigenvector configuration is implicit in the almost-sure assertion. The proof of (1) applies to any linear Hermitian Gaussian pencil with almost surely simple spectrum, including ones where the weight vanishes identically.

## A subspace with surjective compression

Choose the Jordan–Wigner basis and label its positive-parity words by even subsets $S\subset\{1,\ldots,n\}$. The $m$ words of size two span a space $V$. We prove the stronger quantitative fact that compression to $V$ has smallest row singular value at least $M^{-1/2}$, meaning $\|L_V^*B\|_2\ge M^{-1/2}\|B\|_{\rm HS}$. Restricting the output to any principal submatrix preserves this lower bound by extending the test matrix by zero.

For this calculation omit the factor $M^{-1/2}$. The diagonal quartics $Z_a Z_b$ with $Z_a=-i\gamma_{2a-1}\gamma_{2a}$ give the matrix

$$
B_{S,T}=(-1)^{|S\cap T|},\qquad |S|=|T|=2.
$$

It is the all-ones matrix minus twice the adjacency matrix for pairs sharing one vertex. The adjacency eigenvalues are $2(n-2),n-4,-2$. Indeed, with $A$ the vertex-pair incidence matrix the adjacency matrix is $A^\top A-2I$ and $AA^\top=(n-2)I+\mathbf1\mathbf1^\top$. Thus $B$ has eigenvalues $b=m-4(n-2),-2(n-4),4$, all nonzero integers for our $n$.

Non-diagonal entries split by the symmetric difference $T$ of the two words. The sets of input quartics used for different $T$ are disjoint.

* If $T=\{a,b'\}$, the pairs of words are $\{a,p\},\{b',p\}$ with $p\notin T$. Choose one Majorana at each of $a,b'$ and both at $\ell\notin T$. Up to fixed row and column phases the matrix of amplitudes is $(1-2\delta_{p\ell})_{p,\ell\notin T}$. Indeed the doubled position contributes $iZ_\ell$, and its two factors pass every other position together. Switching the chosen Majorana at $a$ multiplies each amplitude in this orientation by the same $\pm i$, since the input bit at $a$ is fixed. These two families control both real coordinates, with smallest singular value at least one before the extra factor $\sqrt2$ for off-diagonal Hilbert–Schmidt coordinates.
* If $|T|=4$, the words are the three unordered complementary pairs of two-subsets of $T$. Fix one input $S$ per pair. Choose one Majorana at every position in $T$ and let $R\subseteq T$ be the set at which the second Majorana is chosen. Relative to the all-first choice the amplitude on $S$ is $i^{|R|}(-1)^{|R\cap S|}$. This follows from $\gamma_{2a} = i\gamma_{2a-1} Z_a$. On the eight even $R$ the three signs as functions of $R$ are orthogonal, since two chosen inputs are neither equal nor complementary. The same holds on the odd coset. The even and odd choices therefore control independent real and imaginary coordinates after a phase change, with row norms at least one.

Restoring the normalization proves the asserted singular value bound.

## From one subspace to every generic selection

First complexify the coefficients, keeping the same linear pencil. The diagonal subfamily has eigenvalues

$$
\ell_s(z)=\sum_{a<b'} z_{ab'}s_as_{b'},\qquad
s_a\in\{-1,1\},\qquad \prod_a s_a=1.
$$

As $n$ is odd, each pair $s,-s$ has exactly one representative. The forms are distinct. Thus the discriminant is a nonzero polynomial and the real Gaussian spectrum is simple almost surely.

Every collision hyperplane $\ell_s=\ell_t$ is unique to its unordered pair. The support of the difference of the coefficient lists is the complete cut between the positions at which $s,t$ agree and those at which they differ. Both parts are nonempty. Proportional differences have the same cut and proportionality $\pm1$. After possibly interchanging a pair, the signs of the differences give all products $s_as_{b'}$ across the cut. Connectivity and the parity convention recover $s$, and then $t$.

The monodromy of the roots over the complex simple-spectrum locus is the full symmetric group. For two words differing in exactly two bits, use a generic point of their collision hyperplane and add $u Q_A$, where $Q_A$ flips just those bits. This involution pairs all words, so the matrix splits into two-dimensional blocks. In the chosen block the eigenvalues are

$$
(\ell_s+\ell_t)/2\ \pm\ \sqrt{(\ell_s-\ell_t)^2/4+u^2}.
$$

Take a nearby diagonal point with a small nonzero difference and loop $u$ from zero around just one of the two nearby simple branch points. All other roots remain separated in this small neighborhood. The resulting permutation is the single transposition $(s,t)$. The diagonal complement of finitely many complex hyperplanes is path connected, and the labels there are single-valued. Thus these transpositions can all be based at the same diagonal point. Their graph is connected by two-bit flips, proving the claim.

Here is an algebraic way to transfer the rank. Denote by $P_I$ the sum of the selected spectral idempotents. Define the $M$-square matrix

$$
G_I(A,B)=M^{-1}\operatorname{Tr}(P_I Q_A P_I Q_B),
\qquad h_I=e_d(G_I),
$$

where $e_d$ is the sum of all principal minors of order $d$. At real simple points $G_I=L_I^* L_I$ and $h_I=w_I^2$. In complex parameters these expressions are holomorphic on the local root sheets. By the subspace witness, $h_I$ is nonzero at a simple Cartan point for at least one $r$-subset. Monodromy makes every $h_I$ a nonzero germ at that base point, since continuation around a loop permuting the subsets is reversible.

With $\Delta_D=\Delta_D(\lambda)$, the product

$$
\mathcal P(J)=\prod_{|I|=r}\big(\Delta_D^{2d} h_I\big)
\tag{3}
$$

is a nonzero homogeneous polynomial of degree $a=D(D-1)d\binom Dr$. In fact $\Delta_D P_I$ is polynomial by the Lagrange formula for each spectral idempotent. The product is symmetric in the roots, so one can express it through the characteristic coefficients. Homogeneity follows by scaling the pencil. The product of the nonzero germs is nonzero, and a nonzero complex polynomial cannot vanish on all real points. Consequently all weights are strictly positive almost surely. Since the labelled eigenvalue derivative is the diagonal of $L_I$, every labelled selection is a submersion almost everywhere. Change of variables on a countable family of local charts proves the asserted absolute continuity.

## A matrix-valued Rice bound

Take independent standard real Gaussian vectors $J_0,\ldots,J_d$ in $\mathbb R^M$. Put $J(u)=\sum_{\ell=0}^d u_\ell J_\ell$ on the real unit sphere $S^d$. At fixed $u$ its derivatives $X_1,\ldots,X_d$ along an orthonormal tangent basis are independent standard Gaussians, independent of $J(u)$. Introduce a separate $r$-by-$D$ matrix $W$ of independent standard complex Gaussians. In this proof sum over **unordered** subsets $I$ with their eigenvalues listed in increasing order.

Write $U=U_I$, $\Lambda=\operatorname{diag}(\lambda_I)$ and $B=WU$. When the full spectrum is simple and $B$ is invertible, put

$$
V=B(B^*B)^{-1/2},\qquad F_I(u)=V\Lambda V^*\in\operatorname{Herm}(r).
$$

The map $F_I$ is smooth on this open domain because right multiplication of $U$ by phases acts the same way on $V$. At each fixed $u$ the excluded cases have probability zero.

### Derivative

Condition on $J(u)$, the $X_\ell$ and $B$, taking the eigenvectors in a local smooth gauge independent of $W$. Let $U_\perp$ be an orthonormal complement. The independent remaining matrix $W U_\perp$ is standard complex Gaussian. In a tangent direction write $\dot U=U\Omega+U_\perp Z$, with $\Omega^*=-\Omega$. Differentiating $U^*H U=\Lambda$ gives

$$
\dot\Lambda+[\Omega,\Lambda]=U^*\dot H U.
$$

By right equivariance of the polar map, the $B\Omega$ part of $\dot B$ gives $\dot V=V\Omega$. Thus the derivative of $F_I$ has columns

$$
V(L_I X_\ell)V^* + \mathcal E_\ell,\qquad 1\le\ell\le d,
$$

where the error is real-linear in $WU_\perp$ and may involve arbitrarily small exterior gaps. The entire $d$-by-$d$ error matrix is jointly centered real Gaussian, possibly singular, so it is a linear image of $g\sim N(0,I_{d^2})$. The determinant of the derivative matrix is a polynomial of degree at most $d$ in $g$, whose value at zero is the determinant of the first terms. On polynomials of degree at most $d$ in $d^2$ variables, evaluation at zero is bounded by $\gamma_d^{-1}$ times the Gaussian $L^1$ norm for some $\gamma_d>0$, by equivalence of norms in this fixed finite-dimensional space. This step does not replace the absolute determinant by the determinant of the mean.

After averaging also in the $X_\ell$ we obtain

$$
\mathbb E\big[|\det D_{S^d}F_I|\mid J(u)\big]
\ \ge\ \gamma_d c_d w_I,\qquad
c_d=\frac{2^{d/2}\Gamma((d+1)/2)}{\sqrt\pi}.
\tag{4}
$$

Indeed unitary conjugation preserves Euclidean volume and $c_d$ is the expected absolute determinant of a standard real Gaussian square matrix, obtained by multiplying independent chi means in Gram–Schmidt. The estimate remains valid for a singular compression.

### Number of regular preimages

Fix $W,J_0,\ldots,J_d$ and a target Hermitian matrix $Y=R\,\operatorname{diag}(y_1,\ldots,y_r)R^*$, $y_1<\cdots<y_r$. Replace $W$ by $\widetilde W=R^*W$, which reduces the target to its diagonal form. A regular encounter means a point of the open domain with $F_I(u)=Y$ and invertible derivative. At any encounter phases can be chosen so that $\widetilde W U$ is positive Hermitian, since its polar factor before this choice is diagonal unitary. In particular all its diagonal entries are strictly positive.

Put $H_u=H(J(u))$, $C_j=\operatorname{adj}(H_u-y_j I_D)$, $p_j=\operatorname{Tr}C_j$ and $q_j=(\widetilde W C_j \widetilde W^*)_{jj}$. At an encounter $C_j=p_j v_j v_j^*$ for the corresponding normalized eigenvector $v_j$, and $p_j q_j>0$. Use real variables $t_j$ to express the columns by $v_j=t_j C_j\widetilde W^* e_j$, choosing the sign for positive diagonal. The following equations are necessary.

* The sphere equation $u^\top u=1$ and the $r$ equations $\det(H_u-y_j I_D)=0$.
* The $r$ normalizations $t_j^2 p_j q_j=1$.
* The $r(r-1)$ real scalar equations expressing Hermitian symmetry off the diagonal of the matrix whose $j$th column is $t_j \widetilde W C_j\widetilde W^* e_j$.

These are real polynomial equations in $d+1+r$ real unknowns, with the same number of equations. Take real and imaginary parts on the real parameter space before complexifying the polynomials.

Each regular encounter with its chosen $t_j$ gives a nonsingular solution. In fact, a vector in the Jacobian kernel is tangent to the sphere and has all selected eigenvalue derivatives zero, by simplicity and the determinant equations. In computing first derivatives of $C_j,p_j,q_j$ along this vector one may therefore replace the fixed $y_j$ by the true moving eigenvalue. The normalizations fix the derivatives of $t_j$ uniquely. Hence the last equations say that in the positive-diagonal gauge the derivative of $\widetilde W U$ is Hermitian. The derivative of the polar factor then vanishes because the polar map is constant on the positive cone. This forces $\dot F_I=0$, so regularity gives $\dot u=0$, then $\dot t=0$.

For the degree count substitute $t_j=s_j^D$ in the complexified system. Since all $t_j\ne0$, every counted solution produces $D^r$ distinct nonsingular complex solutions. The degrees are bounded respectively by $2$, $D$ for each eigenvalue, $4D-2$ for each normalization, and $2D-1$ for each off-diagonal real equation. The [isolated-root Bézout bound, Theorem 2.1](https://franksottile.github.io/research/pages/ERAG/S2/1.html) gives

$$
\#\{\text{regular encounters summed over }I\}
\le\frac{2D^r(4D-2)^r(2D-1)^{r(r-1)}}{D^r}
\le 2^{1+d+r}D^d .
\tag{5}
$$

At a fixed $u$ with simple spectrum the prescribed distinct $y_j$ determine the subset uniquely. In particular there is no extra factor $\binom Dr$.

### Area and eigenvalue coordinates

Integrate (4) against a nonnegative test of the sorted eigenvalues. On the regular part of each open domain, use ordinary change of variables on a countable partition of inverse-function charts. Outside the regular part the absolute Jacobian vanishes. Summing and applying (5) bounds the resulting integral by $2^{1+d+r} D^d$ times the integral of the test against Hilbert–Schmidt Lebesgue measure on $\operatorname{Herm}(r)$. The sphere factor on the lower side is $|S^d|c_d=2(2\pi)^{d/2}$.

The pushforward of this Lebesgue measure to $y_1<\cdots<y_r$ is

$$
\frac{(2\pi)^{(d-r)/2}}{\prod_{j=1}^{r-1}j!}
|\Delta_r(y)|^2\,dy .
$$

Indeed each real and imaginary off-diagonal rotation at a diagonal matrix acquires a factor $y_i-y_j$, and unitary invariance gives a constant times the displayed square. To fix the constant integrate $e^{-\operatorname{Tr}Y^2/2}$. On the ordered chamber the integral of $e^{-\|y\|^2/2}\Delta_r(y)^2$ is the product of squared norms of the monic Gaussian orthogonal polynomials, $(2\pi)^{r/2}\prod_{j=1}^{r-1} j!$, by expanding the two Vandermonde determinants in the monic Hermite basis. The factor $r!$ from integrating over all of $\mathbb R^r$ is removed by sorting.

Consequently (1) holds on this chamber with $C_r=2^{d+r}(2\pi)^{-r/2}/(\gamma_d\prod_{j=1}^{r-1}j!)$. Each other chamber is obtained by permuting the labels once. This proves (1) for the ordered factorial measure. The interval estimate uses $d=r+r(r-1)$.

## Integrability after removing the weight

For this normalized pencil $\|H(x)\|_{\rm op}\le\|x\|_2$ by Cauchy–Schwarz and the involution property. Thus $\|L_I\|\le\sqrt r$, and (3) implies

$$
|\mathcal P(J)|\le C_{N,r}(1+\|J\|)^a w_I^2
$$

for every subset. For $p<2/a$, $\mathbb E[w_I^{-p}(1+\|J\|)^b]<\infty$ for every fixed $b\ge0$. To see this, take a unit direction where $\mathcal P$ is nonzero. In that coordinate, keeping the others fixed, the polynomial has degree $a$ with constant nonzero leading coefficient. Its negative $p/2$ power is uniformly integrable under a scalar Gaussian by factorization and Hölder with $a$ factors, since $ap/2<1$. All polynomial growth can be absorbed by increasing the Gaussian variance.

Normalize the ordered factorial sum to a probability by choosing an ordered distinct tuple uniformly. Write $\bar w(x)$ for the conditional mean of its weight given the tuple of energies. Then $\bar w f_r=d\omega_r/dx$. By (1),

$$
\frac{f_r(x)^{1+p}}{|\Delta_r(x)|^{2p}}
\le (C_rD^d)^p f_r(x)\,\bar w(x)^{-p}
$$

almost everywhere on the positive-density set. Conditional Jensen and the inverse moments just proved give integrability. Multiplying the right side by $|\Delta_r|^{2p}$ still gives a finite integral since all energies are bounded by $\|J\|$. This proves the two claims for $f_r$.

## An isolated zero with full compression

For a word $S$ of size $s$ let $v_S$ be its row of signs for the diagonal quartics. In the pair-row basis define $c_T(S)$ by $v_S=\sum_{|T|=2}c_T(S)v_T$. We claim that if $s\notin\{2,n-2\}$, then every $c_T(S)$ is nonzero. The sum of the coefficients is $\alpha=(m-2s(n-s))/b$ by summing all entries of the rows. Set $d_i=\sum_{T\ni i}c_T(S)$ and $\sigma_i=(-1)^{\mathbf1_{i\in S}}$. Evaluation at $\{i,j\}$ and summation over $j\ne i$ give

$$
\sigma_i\sigma_j=\alpha-2(d_i+d_j)+4c_{\{i,j\}}(S),\qquad
2(n-4)d_i=(n-5)\alpha+1-\sigma_i(n-2s).
$$

Thus, according as $|T\cap S|$ is $0,1,2$, the coefficients are

$$
a_0(s)=\frac{(s-2)((n-6)s-(n-4))}{2(n-4)b},\qquad
a_1(s)=\frac{(n-6)(\alpha-1)}{4(n-4)},\qquad
a_2(s)=a_0(n-s).
$$

The extra root $(n-4)/(n-6)=1+2/(n-6)$ is negative at $n=5$ and nonintegral for $n=4k+1\ge9$. Also $\alpha=1$ only at $s=2,n-2$. The claim follows. The parity restriction excludes words of size $n-2$. In particular all non-pair words have coefficients of magnitude at least $1/(4n^3)$ by the displayed denominators.

Fix $r<m$ pair words. Prescribe the diagonal eigenvalues $y$ on all pair words by giving the chosen ones value zero, one other word value one and all remaining pair words value $g=n^{-8}$. Use diagonal coefficients $\sqrt M\,B^{-1}y$ and zero for all others to get $J^0$. Then $\|J^0\|\le2\sqrt M$. Each non-pair word has eigenvalue of magnitude at least $1/(4n^3)-mg\ge g$, since $\|B^{-1}v_S^\top\|_2\le\sqrt m$. This gives a zero block of exactly the desired size separated from all other eigenvalues by at least $g$.

### Quantitative neighborhood

Let $U_0$ consist of the chosen basis vectors, $H_x=H(J^0+x)$ and $P(x)$ be the spectral projection of $H_x$ inside the circle of radius $g/2$. For $\|x\|_2\le g/8$, also in the complexified parameter space, the resolvent formula gives

$$
\|P(x)-P(0)\|_{\rm op}\le 1/3,\qquad
\|H_xP(x)\|_{\rm op}\le 2g/3 .
$$

Indeed the resolvent norm on the circle is at most $8/(3g)$ by the Neumann series. Set $T=U_0^*P(x)U_0$ and form the holomorphic matrix

$$
A(x)=T^{-1/2} U_0^* P(x)H_xP(x)U_0 T^{-1/2}.
$$

The inverse square root is its convergent series at the identity. For real $x$, $U(x)=P(x)U_0 T^{-1/2}$ is an orthonormal frame, and $A(x)$ represents the chosen cluster. Since $H_0 U_0=0$ (here $H_0=H(J^0)$), $D A(0)=L$ is the compression to $U_0$, whose smallest row singular value is at least $\sigma=M^{-1/2}$. We have $\|A\|_{\rm HS}\le\sqrt r\,g$ on the complex ball above. Cauchy estimates in two unit directions and integration of the second derivative show for $\|x\|\le g/32$ that

$$
\|D A(x)-L\|\le C\sqrt r\,\|x\|/g .
$$

The compression $h\mapsto U(x)^*H(h)U(x)$ for real $x$ is also within $C\sqrt r\,\|x\|/g$ of $L$, since the projection formula and the inverse square root series give $\|U(x)-U_0\|_{\rm op}\le C\|x\|/g$. These two bounds use absolute constants.

Choose $R=c_0 g\sigma/\sqrt r$ with sufficiently small absolute $c_0$ so that both errors are at most $\sigma/4$ on $\|x\|\le R$. Write $x=v+t$ with $v\in\ker L$, $t\in(\ker L)^\perp$. For each $\|v\|\le R/2$, $t\mapsto A(v+t)$ is injective on $\|t\|\le R/2$ and its image contains $\|Y\|_{\rm HS}\le\sigma R/8$. In fact the fixed-point map

$$
t\longmapsto (L|_{(\ker L)^\perp})^{-1}
\big[Y-(A(v+t)-Lt)\big]
$$

has Lipschitz constant at most $1/4$ and maps that ball into itself. The absolute Jacobian of $t\mapsto A(v+t)$ is at most $(2\sqrt r)^d$. The selected cluster's weight is at least $(\sigma/2)^d$ by the compression bound and invariance under changes of frame.

On this parameter ball the Gaussian density is at least $(2\pi)^{-M/2}e^{-C M}$. The volume available to $v$ is at least $(R/\sqrt M)^{M-d}$ by an inscribed cube. Therefore the law restricted to the ball and pushed to $A$ has Lebesgue density bounded below by $e^{-C n^4\log n}$ on $\|Y\|_{\rm HS}\le\sigma R/8$, both with and without the weight. Here $M=O(n^4)$, $\sqrt r\le n$ and $\sigma R/8\ge c n^{-13}$. Applying the same eigenvalue change of variables as in (1) and using $\log\prod_{j<r}j!=O(r^2\log(2r))$ proves (2) for this cluster's contribution alone. Other eigenvalues or collisions outside the cluster are immaterial.

## Remaining gap

At $r=1$ the local lower bound gives a positive Poisson lower limit, with the crude explicit factor $D^{-1}e^{-C n^4\log n}$. A density in $L^{1+p}$ can still have a divergent boundary value. At $r>1$ the weight in (1) measures the volume of the entire compressed Gaussian perturbation. Almost-sure positivity does not bound its reciprocal at the scale needed for unweighted repulsion. The inverse-moment exponent above deteriorates with $D$. Even a deterministic unitary-size compression covariance $L_I L_I^*\asymp D^{-1}\operatorname{Id}$ would give $w_I\asymp D^{-r^2/2}$, so removing this weight in (1) would still incur an exponential loss. None of these estimates supplies the canonically unfolded Sine₂ limit.
