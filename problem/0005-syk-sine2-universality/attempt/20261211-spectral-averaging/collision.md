# Codimension of spectral collisions

For the [quartic pencil](source.md), this note proves the exact codimension of the collision locus at every target size. It also controls the algebraic locus of simple critical zeros. These are statements about the exact exceptional sets. Their tubular neighborhoods in coefficient space need not correspond to energy windows of comparable width.

## Result

Use $n=N/2=4k+1\ge5$, $D=2^{n-1}$ and $M=\binom{2n}4$. Write $p(J,E)=\det(H(J)-E I_D)$ for the positive-parity block. Complexify the $M$ real coefficients linearly. Consider

$$
Z=\{(J,E):\operatorname{rank}(H(J)-E I_D)\le D-2\},
\qquad
S=\{(J,E): p=0,\ \partial_{J_A}p=0\ \text{for all } A\}.
$$

Thus $Z\subseteq S$. The energy derivative is not required in $S$. Write $Z_e,S_e$ for the corresponding sets with $E=e$ fixed.

**Theorem.** Each of $Z$ and $S$ has complex codimension four in $\mathbb C^{M+1}$. For every fixed $e\in\mathbb C$, each of $Z_e,S_e$ has complex codimension four in $\mathbb C^M$. The real loci at real energies also have codimension four. The set of real $J$ with any repeated eigenvalue has real codimension three. A stationary coefficient Ornstein–Uhlenbeck process almost surely avoids collisions at all times.

At a real simple eigenvalue the gradient of $p$ in $J$ is a nonzero multiple of the eigenvalue gradient. In particular simple critical zeros are included in $S_0$, even though their eigenspace dimension is one. Euler homogeneity forces any real simple critical eigenvalue to equal zero.

## Diagonal collision

Use the Cartan subspace of linear combinations of $Z_iZ_j$, where $Z_i=-i\gamma_{2i-1}\gamma_{2i}$. Put $m=\binom n2$. Absorb the constant normalization into the diagonal coefficients $z_{ij}$. A word $s\in\{\pm1\}^n$ with $\prod s_i=1$ has energy $\ell_s(z)=v_s\cdot z$, with $v_s=(s_i s_j)_{i<j}$.

Every set of at most four distinct $v_s$ is linearly independent. Indeed a relation $\sum_s c_s v_s=0$ gives

$$
\sum_s c_s ss^\top = \left(\sum_s c_s\right)I_n .
$$

The rank on the left is at most four, so the relation is affine. No three distinct vertices of a sign cube lie on a line. If four lie in an affine plane, two coordinates project that plane injectively onto $\mathbb R^2$, and the four projected vertices form a square. The original four points would therefore form a parallelogram. This contradicts uniqueness of the unordered pair determined by a difference up to sign. To see uniqueness, the support of $v_s-v_t$ is the complete cut between the positions where $s,t$ agree and where they disagree. Both parts are nonempty. An oriented difference gives the products $s_i s_j$ on this connected graph, hence determines $s$ up to simultaneous negation. Since $n$ is odd, parity fixes the sign. It then determines $t$ as well.

On the Cartan subspace, $S$ and $Z$ both mean that at least two words have energy $E$. At a single root the corresponding Cartan derivative is nonzero. The sublocus with at least four such words has codimension at least four in the Cartan subspace with $E$ variable, and likewise for fixed $E=0$.

## A chain through two or three words

We construct a family of individual directed transitions in the complex span of quartics. It has the following properties for any two or three specified words.

* There is a chain of distinct words $w_0,\ldots,w_L$ containing the specified words.
* Its span and its orthogonal complement are invariant for each transition $A_j$ and its adjoint. On this span $A_j$ is the single matrix unit from $w_{j-1}$ to $w_j$, for $1\le j\le L$.
* The Cartan restriction supplies arbitrary diagonal matrices on this chain.

For two words, pair the differing positions arbitrarily and flip one pair per step. There is at least one position unchanged throughout, since $n$ is odd. For three words, order them as start, middle, end. Partition the positions into $P,Q,R,T$, according as the bit changes only on the first leg, on both, only on the second, or on neither. The first three classes correspond to the three choices of which word has the exceptional bit. Choose the middle word so that $|Q|\le\min(|P|,|R|)$. Distinctness gives $|P|,|R|>0$. All three sizes have the same parity because both legs change an even number of bits.

On the first leg pair each $Q$ position with a distinct $P$ position, then pair the remaining $P$ positions. On the second use the same rule with $R$ in place of $P$. Within a leg the step order is free. Each step $j$ now has a distinct marker position $p_j$ that is flipped exactly once over the entire chain. Choose it from the one-time positions of the step. This also works in the two-word construction. In particular no two chain words coincide. The number of steps satisfies

$$
L\le 2n/3,
$$

since for three words $2L=|P|+2|Q|+|R|\le n+|Q|$ and $3|Q|\le n$. For two words $L\le(n-1)/2$.

For each position $i$ let $Y_i=(w_0)_i Z_i$ denote the sign relative to the initial word. Write $B_j$ for the product of two directed single-position flips that takes $w_{j-1}$ to $w_j$ up to phase. At position $i$ these flips are $(\gamma_{2i-1}\pm i\gamma_{2i})/2$, with sign chosen to act on the old bit. Each annihilates a word whose bit has the other value. Thus $B_j$ times any real linear combination of $Y_i$ on positions outside the two step positions lies in the complex quartic span. Its adjoint belongs to the same span.

For $1<j<L$, take the multiplier $Y_{p_{j+1}}-Y_{p_{j-1}}$. On chain words its value is two exactly at $w_{j-1}$ and $w_j$, zero elsewhere. At the first and last step use the same formula with the preceding missing sign replaced by $-1$ and the following missing sign by $+1$. To implement these constants by allowed spectators, use the following construction.

* If some position $i$ is unchanged throughout, $Y_i$ represents $+1$ throughout. This includes a one-step chain.
* Otherwise there are three words, $T=\varnothing$, and $|P|,|Q|,|R|$ are all odd and positive. If both legs have at least two steps, choose a position $q\in Q$ and order the steps so that its two changes occur at $a,b$ with $1<a<b<L$. The linear combination $Y_q-Y_{p_a}+Y_{p_b}$ equals $+1$ on every chain word. Its positions are disjoint from the first and last step.
* If $T=\varnothing$ and one leg has one step, reverse the ordering of the three words if necessary to put this leg first. Then $|P|=|Q|=1$ and $|R|\ge3$. Order the steps so that the repeated position $q$ flips at steps one and two. The same constant formula with $a=1,b=2$ works at the last step. At step one use just the multiplier $Y_{p_2}$. It equals one at $w_0,w_1$. From $w_2$ onward the two step-one bits consist of the changed marker and the restored $q$, so both $B_1$ and $B_1^*$ annihilate these words.

After rescaling each gated operator by a nonzero scalar, the result is $A_j$ with the required action. Its adjoint has exactly the reverse action on the chain. Invariance for both implies invariance of the orthogonal complement as well.

Finally $L+1<n$ because $n\ge5$. A linear relation among the chain rows $v_{w_k}$ has coefficient sum zero by the same rank argument as before. The sign product $Y_{p_j}Y_{p_{j+1}}$ equals $-1$ only at $w_j$ and $+1$ on the rest of the chain. Evaluating the relation on these pairs makes each interior coefficient zero. The endpoint rows are distinct, concluding independence and hence surjectivity of the Cartan restriction.

## Two additional directions

Fix a Cartan point at which exactly two or three words have the specified energy, and take the chain just constructed through these words. Consider the slice with all Cartan coordinates and the following two complex parameters $\xi,\zeta$ in the pencil,

$$
\sum_{j=1}^L\big((\xi+a_j\zeta)A_j+(\xi+b_j\zeta)A_j^*\big),
$$

where the $2L$ constants $a_j,b_j$ are pairwise distinct. The parameters are linearly independent modulo the Cartan subspace, as seen on the chain. Take $E$ variable or fixed at zero. On the complementary invariant subspace the shifted operator is invertible throughout a neighborhood of the chosen point. On the chain it is tridiagonal. For $(\xi,\zeta)\ne(0,0)$ at most one directed off-diagonal entry vanishes.

At any root in this neighborhood with $(\xi,\zeta)\ne(0,0)$, some coefficient derivative of the determinant is nonzero. To test the ambient gradient at a point of the slice, one may use the individual $A_j,A_j^*$ and all diagonal variations. These particular directions preserve both summands. At a chain determinant zero the derivative of the full determinant in such a direction is the complementary determinant times the derivative of the chain determinant.

To prove the claimed nonvanishing, first recall that a singular tridiagonal matrix with all subdiagonal and superdiagonal entries nonzero has nonzero principal minors obtained by removing either endpoint. For successive leading determinants $d_j$ the recurrence is $d_j=x_jd_{j-1}-u_{j-1}v_{j-1}d_{j-2}$, with $x_j$ the diagonal, $u_i,v_i$ the off-diagonal pair and $d_0=1$. Two consecutive zeros are impossible, and reversing the order gives the other endpoint. A diagonal variation therefore suffices when no edge is missing.

When exactly one directed entry is zero, the matrix is block triangular with two tridiagonal blocks of the preceding type, allowing a block of size one. If just one block is singular use an endpoint diagonal variation there. If both are singular, differentiate in the missing directed entry. The derivative equals minus the opposite entry times the two principal minors obtained by removing from each block its endpoint adjacent to the cut. This follows by the tridiagonal determinant recurrence, or by collecting permutations using the adjacent transposition across the cut. All three factors are nonzero.

Consequently, on the slice near this Cartan point, $S$ is restricted to $\xi=\zeta=0$ and at least two diagonal equations $\ell_s=E$, $\ell_t=E$. These impose altogether four independent conditions. The same conclusion holds in the fixed-zero slice.

## Dimension and sharpness

Apply the [affine dimension theorem](https://www.math.ru.nl/personal/bmoonen/Lecturenotes/alggeom.pdf#page=63) to the complex algebraic cones $S$ and $S_0$. If an irreducible component has codimension at most three, then its intersection with the corresponding Cartan subspace is nonempty and has codimension at most three there. Indeed homogeneous cones have conical components containing the origin, and intersecting with a linear space cannot increase the codimension measured within that space. The locus of four or more diagonal words at the specified energy has codimension at least four there. Hence such a component contains a Cartan point with exactly two or three words at this energy. Intersect the component with the slice through that point constructed above. By the same dimension theorem every resulting component through the point has codimension at most three within the slice. This contradicts local codimension four. The argument proves the upper dimension bound for $S,S_0$, hence also for $Z,Z_0$. Scaling $(J,E)\mapsto(aJ,aE)$ for $a\ne0$ identifies the nonzero-energy locus with the product of any single nonzero fiber and $\mathbb C^\times$, giving the bound for every other fiber.

For sharpness take two words differing at two positions, and choose a generic Cartan point where exactly these two have energy $e$. The row independence above permits this choice, also for $e=0$. The two Cartan rows provide independent diagonal coordinates on the eigenspace. A quartic flipping those two bits and using a third position as doubled spectator, and the same quartic switching the Majorana choice at one flipped bit, provide independent real and imaginary off-diagonal entries. Thus the compression is onto $\operatorname{Herm}(2)$ in the real case and onto all two-by-two matrices after complexification. The Schur complement on this pair has exactly this coefficient differential, with an additional $-dE\,I_2$ term if energy varies. Its zero set is locally $Z$ and is smooth of codimension four, for fixed or variable energy. This proves equality also for the containing sets $S,S_e$.

For clarity about real dimensions, the real points of a complex algebraic set of dimension $h$ are covered by countably many smooth charts of real dimension at most $h$, or subsets thereof. At smooth points of the complex variety take an injective complex coordinate projection on a local chart, and restrict the projected coordinates to real values. The real parts of the inverse charts suffice to cover the real points. Iterate on the singular locus of smaller dimension. In particular the projection of real $Z$ to coefficient space has real dimension at most $M-3$. At the sharpness witness its differential is injective on the tangent to real $Z$, since a variation of energy alone gives a scalar variation of the Schur complement. The projected collision set therefore attains dimension $M-3$.

## Path consequence

On every bounded time interval the stationary real coefficient process $dJ_t=dB_t-J_t\,dt/2$ has almost surely Hölder paths of any fixed exponent $1/3<\alpha<1/2$, by Gaussian increment moments. Its one-time density is uniformly bounded. The collision set in coefficient space is covered by countably many compact Lipschitz images of bounded parameter boxes of dimension at most $M-3$, by the chart argument and projection. For each such image $K$, its $\epsilon$-neighborhood has volume $O_K(\epsilon^3)$ by subdivision into boxes of side $\epsilon$.

If the process hits $K$ on a bounded interval while its Hölder constant is at most $L'$, some point of a time grid of mesh $\delta$ is within $L'\delta^\alpha$ of $K$. The union bound gives probability $O_{K,L'}(\delta^{3\alpha-1})$, tending to zero. Countable exhaustion in charts, path constants and time proves noncollision. In particular the ordered eigenvalue stochastic differential equations from ordinary simple-eigenvalue perturbation theory hold along the entire stationary path after localization. This supplies no quantitative lower bound on a spectral gap, since proximity to the collision set in coefficient norm has only a one-sided implication for small gaps.
