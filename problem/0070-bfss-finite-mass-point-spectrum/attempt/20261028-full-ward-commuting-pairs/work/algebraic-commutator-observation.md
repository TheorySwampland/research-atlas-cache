# From actual commutators to a spatial exclusion region

## Result

The [commuting-pair spatial theorem](commuting-pair-spatial-exclusion.md) excludes a neighborhood of a substantially enlarged matrix family. This note turns that geometric observation into an explicit condition on the actual matrix commutators. The construction has no operator-norm cap and does not assume a prescribed joint spectrum.

Fix a child rank $n\ge2$, put $d=n^2-1$, and use the native coordinates

$$
X_i=s_ny_i,\qquad s_n^2=dn^{-1/3},\qquad
|y|^2=\sum_{i=1}^9\operatorname{Tr}(y_i^2).
\tag{1}
$$

For $k\in\{1,2,3,4\}$, let $\mathcal F_{k,n}(R)$ consist of all traceless Hermitian tuples of radius at most $R$ which, after some spatial rotation, satisfy

$$
[y_1,y_2]=[y_3,y_4]=\cdots=[y_{2k-1},y_{2k}]=0.
\tag{2}
$$

Every other component is unrestricted. Define the invariant paired commutator defect

$$
\mathcal C_{k,n}(y)
=\min_{O\in SO(9)}
\left(n\sum_{j=1}^k
\bigl\|[y^O_{2j-1},y^O_{2j}]\bigr\|_{\rm HS}^2\right)^{1/2},
\qquad y^O_i=\sum_lO_{il}y_l.
\tag{3}
$$

The minimum exists by compactness. It is a continuous gauge- and spatially invariant function. The theorem proved below is

$$
\boxed{
\operatorname{dist}(y,\mathcal F_{k,n}(R))^3
\le\sqrt{\frac{27}{32}}\,\sqrt{k}\,R\,\mathcal C_{k,n}(y),
\qquad |y|\le R.
}
\tag{4}
$$

The constant and the exponent do not depend on the matrix size. In particular,

$$
\boxed{
|y|\le R,\quad
\mathcal C_{k,n}(y)\le\frac{\delta^3}{R\sqrt{k}}
\quad\Longrightarrow\quad
\operatorname{dist}(y,\mathcal F_{k,n}(R))<\delta
}
\tag{5}
$$

for every $\delta>0$, including the exact zero-defect case. The strict containment follows from $27/32<1$.

There is also a separate spatial-Gram criterion. If $\lambda_1(y)\le\cdots\le\lambda_9(y)$ are the eigenvalues of the positive matrix

$$
G(y)_{ij}=\operatorname{Tr}(y_iy_j),
$$

then

$$
\boxed{
\operatorname{dist}(y,\mathcal F_{k,n}(R))^2
\le\sum_{j=1}^k\lambda_j(y),\qquad |y|\le R.
}
\tag{6}
$$

Thus the same observation controls configurations close to losing one or more independent spatial directions.

For the original native low spectral projection and $n\ge400$, the explicit inner widths of the companion theorem are

$$
R=\frac95,\qquad \delta_1=2^{-49},\qquad
\delta_4=\frac1{4000}.
\tag{7}
$$

Define the actual algebraic region

$$
\mathcal A_{k,n}
=\left\{|y|\le R:
\mathcal C_{k,n}(y)\le\frac{\delta_k^3}{R\sqrt{k}}
\ \text{or}\
\sum_{j=1}^k\lambda_j(y)\le\delta_k^2\right\},
\qquad k=1,4.
\tag{8}
$$

Both alternatives lie in the same closed inner tube, so their union costs no additional factor. The whole low spectral space therefore satisfies

$$
\boxed{
\|\mathbf1_{\mathcal A_{1,n}}\Pi_{[0,1]}(L_n)\|^2
\le4e^{-45d/8},\qquad
\|\mathbf1_{\mathcal A_{4,n}}\Pi_{[0,1]}(L_n)\|^2
\le4e^{-29d/8}.
}
\tag{9}
$$

These are observations on the original spatial operator, with all physical sectors and the entire low continuous spectral subspace retained. They do not assert that a global vector is spatially supported in the complement.

The geometric scalar masks of the companion theorem equal one on the regions in (8). Their signed hard-current deletion and their own Ward flux have the same complete-source bounds. No derivative of the minimizing rotation in (3), of a Gram eigenvector, or of a preceding current weight is needed.

## A trace-preserving approximation of one pair

Let $A,B$ be arbitrary traceless Hermitian $n$ by $n$ matrices. Write

$$
\|A\|_{2,n}^2=\frac1n\operatorname{Tr}(A^2),\qquad
c=\|[A,B]\|_{2,n},\qquad b=\|B\|_{2,n}.
\tag{10}
$$

There exist commuting traceless Hermitian matrices $A',B'$ such that

$$
\|A'\|_{2,n}^2\le\|A\|_{2,n}^2,\qquad
\|B'\|_{2,n}^2\le\|B\|_{2,n}^2,
\tag{11}
$$

and

$$
\boxed{
\|A-A'\|_{2,n}^2+\|B-B'\|_{2,n}^2
\le\frac3{2^{4/3}}(bc)^{2/3}.
}
\tag{12}
$$

By exchanging the roles of the two matrices, $b$ in (12) can be replaced by $\min\{\|A\|_{2,n},\|B\|_{2,n}\}$. If $c=0$, take the pair itself; if either norm is zero the same conclusion applies. It remains to prove (12) for $bc>0$.

Diagonalize $A$ once. For a width $\Delta>0$ and shift $t$ uniform in $[0,\Delta)$, partition its eigenvalues into intervals

$$
[t+j\Delta,t+(j+1)\Delta),\qquad j\in\mathbb Z.
$$

Let $P_j(t)$ be the corresponding spectral projections, with zero projections omitted, and set

$$
B_t=\sum_jP_jBP_j,\qquad
A_t=\sum_j
\frac{\operatorname{Tr}(P_jA)}{\operatorname{Tr}P_j}\,P_j.
\tag{13}
$$

The second matrix is scalar on each block and the first preserves each block, so $[A_t,B_t]=0$. Both maps preserve trace. Pinching is the Hilbert--Schmidt orthogonal projection onto the block-diagonal matrices; replacing each diagonal block of $A$ by its mean is another orthogonal projection. These facts prove (11) for every shift.

Each spectral interval has width $\Delta$. Its midpoint gives a scalar approximation with absolute error at most $\Delta/2$, and its actual mean minimizes the squared scalar error on that block. Consequently

$$
\|A-A_t\|_{2,n}^2\le\frac{\Delta^2}{4}
\tag{14}
$$

for every shift. This estimate does not require the midpoint approximation to be traceless; the chosen block mean is traceless after summation.

If $a_l,a_m$ are two eigenvalues of $A$, the probability that a shifted interval boundary separates them is exactly

$$
\min\left\{1,\frac{|a_l-a_m|}{\Delta}\right\}.
$$

For separation smaller than one width, this is the fraction of shifts for which the boundary lies between the two eigenvalues; for larger separation they are always in different blocks. Endpoint events have measure zero. Therefore

$$
\begin{aligned}
\mathbb E_t\|B-B_t\|_{2,n}^2
&=\frac1n\sum_{l,m}|B_{lm}|^2
\min\left\{1,\frac{|a_l-a_m|}{\Delta}\right\}\\
&\le\frac1{n\Delta}\sum_{l,m}
|a_l-a_m|\,|B_{lm}|^2\\
&\le\frac{\|[A,B]\|_{2,n}\|B\|_{2,n}}{\Delta}
=\frac{bc}{\Delta}.
\end{aligned}
\tag{15}
$$

The last step is ordinary finite-dimensional Cauchy--Schwarz. In particular some shift has total squared pair error at most

$$
\frac{\Delta^2}{4}+\frac{bc}{\Delta}.
\tag{16}
$$

Choose $\Delta=(2bc)^{1/3}$. Equation (16) becomes (12). The scale optimization is also the elementary identity

$$
u^2+\frac2u-3=\frac{(u-1)^2(u+2)}u\ge0,\qquad u>0.
\tag{17}
$$

This completes a direct proof of the approximation; no approximate-commuting-matrix theorem is imported.

The construction makes no assertion of a continuous choice of spectral basis, shift or approximating pair as the input varies. Such a choice is unnecessary for distance to the fixed closed family and its scalar distance cutoff.

## Several pairs and the exact normalization

Fix a minimizing rotation in (3). For each pair apply (12) to

$$
A_j=\sqrt n\,y^O_{2j-1},\qquad
B_j=\sqrt n\,y^O_{2j}.
$$

The normalized matrix norm becomes the native coordinate norm:

$$
\|A_j\|_{2,n}=\|y^O_{2j-1}\|_{\rm HS},\qquad
c_j:=\|[A_j,B_j]\|_{2,n}
=\sqrt n\,\|[y^O_{2j-1},y^O_{2j}]\|_{\rm HS}.
\tag{18}
$$

Use the better orientation of (12), and write

$$
b_j=\min\{\|y^O_{2j-1}\|_{\rm HS},
\|y^O_{2j}\|_{\rm HS}\}.
$$

After the $k$ replacements, keep all other coordinates unchanged and undo the spatial rotation. Each replacement is trace preserving and decreases the sum of the two squared norms. The resulting tuple therefore lies in $\mathcal F_{k,n}(R)$, with

$$
\operatorname{dist}(y,\mathcal F_{k,n}(R))^2
\le\frac3{2^{4/3}}\sum_{j=1}^k(b_jc_j)^{2/3}.
\tag{19}
$$

Concavity, followed by Cauchy--Schwarz and the disjoint-pair norm budget, gives

$$
\begin{aligned}
\sum_{j=1}^k(b_jc_j)^{2/3}
&\le k^{1/3}\left(\sum_jb_jc_j\right)^{2/3}\\
&\le k^{1/3}
\left[\left(\sum_jb_j^2\right)
\left(\sum_jc_j^2\right)\right]^{1/3}\\
&\le k^{1/3}
\left[\frac{R^2}{2}\,\mathcal C_{k,n}(y)^2\right]^{1/3}.
\end{aligned}
\tag{20}
$$

Taking the $3/2$ power in (19)--(20) proves (4), since

$$
\left(\frac3{2^{4/3}}\right)^{3/2}\frac1{\sqrt2}
=\frac{3\sqrt3}{4\sqrt2}
=\sqrt{\frac{27}{32}}.
\tag{21}
$$

For completeness, $\mathcal F_{k,n}(R)$ is compact: the unrotated commuting conditions define a closed subset of the finite-dimensional radius-$R$ ball, and its image under the compact rotation group remains compact. Its distance is therefore a well-defined invariant 1-Lipschitz function.

## Spatial Gram degeneration

Choose a spatial orthonormal eigenbasis for $G(y)$, with determinant corrected to $+1$ by changing the sign of one vector if necessary. In the rotated tuple, the squared Hilbert--Schmidt norms of the components are the nine Gram eigenvalues.

Place the $k$ smallest-eigenvalue directions in positions $1,3,\ldots,2k-1$. Replace those components by zero and leave all the others unchanged. Each of the $k$ designated commutators vanishes, the total radius decreases, and the squared distance is exactly $\lambda_1+\cdots+\lambda_k$. This proves (6).

In particular $\mathcal F_{1,n}(R)$ contains every tuple with linearly dependent spatial components, while allowing arbitrary matrices in the remaining directions. This is larger than the four-unitary or four-commuting-pair classes. The Gram observation uses neither gauge reducibility nor a small total bosonic potential.

## Original spectral and current consequences

The two tube rates used in (9) are proved in the companion theorem for all $n\ge400$, on the original native operator

$$
L_n=-h_n^2\Delta+2U_n+2\Phi_n,\qquad h_n=d^{-1}.
$$

They follow from the full ambient spatial volume, the original negative fermion bound and the whole-volume observer, with no change of Fock fiber or Gauss constraint. Combining those rates with (5)--(6) proves (9).

One may equivalently state the commutator threshold in the original physical coordinates. Define

$$
\mathcal C^{\rm phys}_{k,n}(X)
=\min_{O\in SO(9)}
\left(\sum_{j=1}^k
\|[X^O_{2j-1},X^O_{2j}]\|_{\rm HS}^2\right)^{1/2}.
$$

Equation (1) gives the exact conversion

$$
\mathcal C_{k,n}(y)
=\frac{n^{5/6}}d\,\mathcal C^{\rm phys}_{k,n}(X).
\tag{22}
$$

Thus the first region in (8) is

$$
|X|\le Rs_n,\qquad
\mathcal C^{\rm phys}_{k,n}(X)
\le\frac{d}{n^{5/6}}\,
\frac{\delta_k^3}{R\sqrt{k}}.
\tag{23}
$$

The physical Gram criterion is
$\lambda_1(G_X)+\cdots+\lambda_k(G_X)\le s_n^2\delta_k^2$.
These formulas prevent confusing a normalized commutator threshold with an unscaled matrix norm.

For the original stopped current, use the companion cutoff which equals one on the closed inner tube and is supported in the buffered outer tube. It equals one throughout $\mathcal A_{k,n}$ by (5)--(6). The complete-source deletion applies with every already retained scalar curvature weight and with the cutoff's own Ward form. For $m_N=\max\{400,\lceil2\sqrt{\log N}\rceil\}$ and the inherited residual $r_N=O(N^{-13/4})$, the relative bounds are

$$
\begin{array}{ll}
k=1:&
O_{A,B,\delta_1}\!\left(
N^{-37/2}(1+\log N)^{1/3}+N^{-10/3}\right),\\[2mm]
k=4:&
O_{A,B,\delta_4}\!\left(
N^{-5/2}(1+\log N)^{1/3}+N^{-10/3}\right).
\end{array}
\tag{24}
$$

The constants depend on the stated fixed tube widths; especially $\delta_1$ is very small. No practical finite-rank onset is inferred from these asymptotic current estimates.

This application retains the actual hard columns and all source feedback. It is a scalar current restriction. It does not assert a new simultaneous replacement of the entire parent coefficient by a product of all these geometric masks.

## Scope and verification

The paired commutator condition in (8) constrains only the selected disjoint pairs after a spatial rotation. All cross-pair commutators and the arbitrary remaining matrices are unconstrained. It therefore does not reduce to a low sublevel of the complete bosonic potential. For example, set one spatial component to zero and choose two other components to be noncommuting Hermitian matrices. The tuple belongs to $\mathcal F_{1,n}$ although its bosonic potential is positive; scaling the two matrices up to the allowed radius does not alter that membership.

There is no claim that all remaining good-inertia configurations satisfy (8), or that their curvature current has a forbidden sign. The original finite-mass point-spectrum question remains open.

The accompanying exact certificate checks the shifted spectral-bin calculation on rational diagonal and symmetric matrix examples, including repeated eigenvalues and intervals wider and narrower than the spectral gaps. It verifies trace preservation, nonincrease of each matrix norm, exact commutation of the approximants, the integrated separation probability and the weighted Cauchy bound. It also checks the optimization identity and all normalization constants. These are reproducible algebraic tests; the general argument is the proof above.
