# Two flag tests for kernel compression

The [incidence argument](incidence.md) restricts how close a multiple zero that causes divergence can be to a generic matrix pencil. We use two independently chosen flags in the complex kernel, which need not be unitary. The complex argument gives a real volume bound via [the Bernstein–Sato criterion](depressed.md).

## Result

Let $x_0$ be the bad point forced by the hypothesis of unbounded central Poisson response, $K=\ker H(x_0)$ of complex dimension $r$ in the positive sector, and let
$$
L=\{P_K A|_K : A\text{ a complex quartic}\}\subseteq\operatorname{Mat}_r(\mathbb C),\qquad
W=L^\perp
$$
using the bilinear trace pairing. Write $c=\dim W$, the defect of the kernel compression. Both spaces are stable under taking the ordinary Hermitian adjoint because $H(x_0)$ is Hermitian. Then
$$
\boxed{\begin{aligned}
r\ge4&\quad\Longrightarrow\quad c\ge 2r-4,\\
2\le r<s_1&\quad\Longrightarrow\quad c\ge 2r-2 ,
\end{aligned}}
\tag{1}
$$
where $s_1$ is the local codimension of the rank-one cone. In particular the second assertion applies if $N/2\ge11r+8$. For $r=2$ the second assertion always holds by the [codimension-four bound](collision.md), since the rank-one cone lies in the singular locus. For $r=3$ it also always holds. The $r=1$ case already requires $c=1$.

More precisely let $W_k$ be the projective stratum in $W$ of matrices of rank exactly $k$, with dimension $-\infty$ if empty. For $r<s_1$ some $k$ must satisfy
$$
\dim W_k\ge k(2r-k-1)/2 .
\tag{2}
$$
For arbitrary $r\ge4$ some $k$ must satisfy
$$
\dim W_k\ge k(2r-k-3)/2+\mathbf1_{\{k=r\}}.
\tag{3}
$$

## Projection in independent bases

After separate invertible row and column changes let the prescribed entries be those with $j\le i+u$ in positions $(i,j)$, where $u=0,1$. The map from $L$ onto these entries is surjective precisely when the transformed annihilator does not meet the transpose of this coordinate space nontrivially. Use the dual row and column changes, which still range independently over all invertible matrices.

Within the rank-$k$ orbit, the codimension of the coordinate space just specified, or its transpose, is at least the right side of (2) for $u=0$ and (3) for $u=1$. Indeed order the columns from right to left. The $t$-th column lies in a coordinate space of dimension $\min(r,t+u)$, and these spaces are nested. On the chart where the rank increases at steps in a set $J$ of size $k$, each increasing step costs at most its allowed column dimension, and each dependent step costs the number of previous increases. The total dimension is bounded by
$$
\sum_{t\in J}\big(\min(r,t+u)+r-t\big)-\binom k2
\le k(r+u)-\binom k2-u\mathbf1_{\{k=r\}}.
$$
Subtract this from $2rk-k^2$, the full rank-$k$ stratum dimension. Projectivization leaves codimensions unchanged. Thus if every $\dim W_k$ is strictly below the corresponding bound, a general pair of changes gives surjectivity. To see it, for each prescribed projective matrix in $W_k$ the preimage of the coordinate space under the transitive orbit map has at least the indicated codimension in the product of the two general linear groups. Allowing that matrix to vary costs at most $\dim W_k$ in the incidence dimension. There are finitely many ranks.

## Why the two surjections suffice

Write $P(w)=\det H(x_0+w)$. The degree-$r$ term, if nonzero, is a nonzero scalar times the determinant of the linear kernel compression. There are no lower terms by the kernel and invertible complement splitting. Independent row and column changes in that compression only scale this polynomial by a nonzero constant.

If $u=0$ and surjectivity holds, use a linear right inverse to keep independent diagonal entries $x_1,\ldots,x_r$ and set the strictly lower entries to zero. The restriction of the degree-$r$ term to this $r$-space is a multiple of $\prod_i x_i$. It has log canonical threshold one by integration in the independent complex coordinates. Thus if $r<s_1$, [the strict incidence slice test](incidence.md) gives a contradiction. This proves (2).

For $u=1$ retain in addition independent superdiagonal entries $y_i$ for $1\le i<r$ and the bottom-left entry $z$, putting all other prescribed entries below the diagonal to zero. On this $2r$-space the remaining higher superdiagonals are unspecified linear forms. Give $x_i$ weight two, $y_i$ weight one and $z$ weight $r+1$. The retained entries have weights $2+i-j$, and every unspecified entry has strictly greater weight than $2+i-j$ at its position. Every permutation has sum of positional weights $2r$. Hence the weighted initial determinant of this linear compression is
$$
\prod_{i=1}^r x_i+(-1)^{r-1} z\prod_{i=1}^{r-1}y_i .
$$
It is the sum of two square-free products in independent variables, each with minimal exponent at least one by its threshold. By [Thom–Sebastiani](https://arxiv.org/pdf/1807.01935#page=28) the sum has minimal exponent at least two. First restrict the original determinant to the indicated space, then degenerate to its first **ordinary** homogeneous part, and only then take the indicated weighted degeneration. This order avoids any interference from higher Schur terms at the bottom-left position. By [restriction and semicontinuity](https://arxiv.org/pdf/1807.01935#page=5), $\widetilde\alpha_0(P)\ge2$, impossible at a bad point. This proves (3) without a restriction on the size of $r$ relative to $s_1$.

## Exploiting the real structure

For an adjoint-stable complex matrix space $W$ we have
$$
\dim W\ge 2\dim W_1
\tag{4}
$$
whenever $W_1$ is nonempty. Let $Z$ be a projective component of maximal dimension $m$ in the rank-one locus. If either factor in $[uv^\top]$ is fixed, $W$ contains a space of dimension at least $m+1$ with that factor fixed, and also its adjoint. Their intersection has dimension at most one, proving (4). Otherwise take two smooth points of $Z$ at which both pairs of factors are linearly independent. Such choices exist by irreducibility and nonconstancy of the projections. The two affine tangent spaces to the cone have dimension $m+1$ and lie in $W$. At $uv^\top$ the ambient rank-one tangent is $u\otimes\mathbb C^r+\mathbb C^r\otimes v$. For the two chosen points these ambient tangents meet in dimension two, seen by sending the two vectors on each side to the first two coordinate vectors. The span of the two cone tangents thus has dimension at least $2m$.

For $k=1$ the necessary dimensions in (2) and (3) yield (1) by (4). For $k\ge2$ the right side of (2) is at least $2r-3$ when $r\ge2$. The right side of (3) is at least $2r-5$ when $r\ge4$, by checking the two endpoints of the concave quadratic on $[2,r-1]$ and checking $k=r$ separately. Since $\dim W_k\le c-1$, this proves (1).

In particular a single missing real coordinate of the compression never suffices for divergence at a multiple zero, even though failure of surjectivity already prevents direct use of a matrix submersion there. The tests say nothing conclusive when the compression is severely deficient, as can occur on large kernels.
