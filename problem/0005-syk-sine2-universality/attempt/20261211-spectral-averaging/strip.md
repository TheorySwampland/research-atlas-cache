# A time strip in operator norm for the column of Majoranas

We give an estimate uniform over all spinor inputs. It uses the exact cubic evolution equation, including the Gaussian contractions created when the random coefficients depend on the evolving operators. The width of the strip is independent of the system size.

## Statement

Let $B=\sqrt{N/M}\sum_{|e|=4}J_e Q_e$, $M=\binom N4$, $Q_e=-\gamma_e$, and write
$$
\mathcal L X=[B,X],\qquad X_i^{(k)}=\mathcal L^k\gamma_i,\qquad
\gamma_i(z)=e^{izB}\gamma_i e^{-izB}.
$$
On arrays of spinor matrices use the norm
$$
R(X)=\max\left\{
\left\|\frac1N\sum_i X_i^*X_i\right\|_{\rm op}^{1/2},
\left\|\frac1N\sum_i X_i X_i^*\right\|_{\rm op}^{1/2}
\right\}.
$$
With probability $1-O(e^{-cN})$ for absolute $c,C>0$, simultaneously for all integers $k\ge0$,
$$
\boxed{\quad R(X^{(k)})\le C^k k! .\quad}
\tag{1}
$$
Consequently $R((\gamma_i(z))_i)\le2$ whenever $|\Im z|\le1/(2C)$. This follows by summing the series at imaginary time and then conjugating by a unitary at real time. The probability here only concerns the couplings. There is no exceptional set of eigenstates or input vectors.

## Two estimates for matrix arrays

We record a contraction rule. In an ordered product of matrices allow index labels appearing twice, with the two occurrences possibly far apart. At each occurrence use a family $Z_i$ indexed by that label, possibly a different family at each occurrence. Sum each paired label independently with factor $1/N$. The operator norm is at most the product of the $R$ norms of the families. One additional unpaired label is allowed with the output measured in $R$. Labels can be restricted to prescribed subsets by zero extension.

Indeed read the product from right to left. At the first occurrence of a label apply the column operator with blocks $Z_i/\sqrt N$, retaining the label in an extra tensor factor $\mathbb C^N$. At its second occurrence use the row operator with blocks $Z_i/\sqrt N$ on that factor, tensoring with identities on all other open labels. Permuting those factors is isometric, so crossing pairings cost nothing. For a lone label leave its column open and use adjunction of the entire construction for the row bound.

For a second estimate let $G_{iabc}$ be independent standard real Gaussians on four disjoint index subsets, and extend the output by zero to all $N$ sites. For deterministic arrays $X,Y,Z$ set
$$
W_i=\sigma\sum_{a,b,c}G_{iabc}X_aY_bZ_c,\qquad \sigma=\sqrt{N/M}.
$$
Then
$$
\|R(W)\|_{L^p}\le C R(X)R(Y)R(Z)\qquad(1\le p\le N).
\tag{2}
$$
First the deterministic coefficients $\sigma X_aY_bZ_c$ have both unnormalized row and column norms at most $b=\sigma N^{3/2}R(X)R(Y)R(Z)$ by summing one index at a time. In the expected normalized trace of $(N^{-1}\sum W_i^* W_i)^m$, fix an output word $i_1,\ldots,i_m$. Wick pairings must pair equal output labels. Each allowed pairing has absolute trace contribution at most $b^{2m}$ before the $N^{-m}$ normalization, by the contraction rule using the triple $(a,b,c)$ as one summation index and the unnormalized norms. Thus after summing words the bound is
$$
b^{2m}\,\mathbb E\left(\frac1N\sum_{j=1}^N g_j^2\right)^m
=b^{2m}\prod_{j=0}^{m-1}(1+2j/N)
$$
with $g_j$ independent real standard Gaussians. The opposite product has the same bound. Take $m=N$, pay the spinor dimension $2^{N/2}$ to pass from normalized trace to operator norm, and take the $2N$-th root. This proves (2) also at smaller exponents by monotonicity. It is important here to take the moment of the sum of squares.

## Decoupling the Gaussian first factor

Suppose $D_e(J)$ are polynomials of degree at most $k-1$ with values in a finite-dimensional normed space. For $1\le p<\infty$,
$$
\left\|\sum_e (J_e-\partial_{J_e})D_e(J)\right\|_{L^p}
\le C k\left\|\sum_e J'_e D_e(J)\right\|_{L^p},
\tag{3}
$$
where $J'$ is an independent standard Gaussian copy. To prove it put $J_\theta=J\cos\theta+J'\sin\theta$ and $W_\theta=J\sin\theta-J'\cos\theta$. The norm of $\sum W_{\theta,e}D_e(J_\theta)$ in $L^p(J,J')$ is the right-side norm without the factor $Ck$, for every real $\theta$. Average over $J'$ with $J$ fixed. The result is a trigonometric polynomial of degree at most $k$ with values in $L^p(J)$ of the given space. Its derivative at zero is precisely the expression on the left. The elementary Bernstein bound follows by applying scalar functionals and duality. For instance multiplying a scalar trigonometric polynomial by $e^{ik\theta}$ gives an ordinary polynomial in $e^{i\theta}$ of degree at most $2k$. With supremum one on the circle it is bounded by $(1+1/k)^{2k}$ within distance $1/k$ of that circle by the maximum principle inside and outside. Cauchy's derivative bound proves the required $Ck$ estimate.

## Recursion and contractions

The identity for the first commutator is
$$
\mathcal L\gamma_i=2\sigma\sum_{\{a,b,c\}:\ i\notin\{a,b,c\}}
s(i,a,b,c) J_{\{i,a,b,c\}}\gamma_a\gamma_b\gamma_c,
\qquad Q_e=-s(i,a,b,c)\gamma_i\gamma_a\gamma_b\gamma_c .
\tag{4}
$$
The product with its sign does not depend on the chosen ordering of $a,b,c$. To sum independently, color the sites independently and uniformly in four colors, restrict $i,a,b,c$ respectively to colors one through four, average and multiply by $4^4/6$. In (4) each unordered triple then contributes exactly once in expectation. All estimates below may be made for a fixed coloring by the triangle inequality. In particular within a coloring the entries $J_{\{i,a,b,c\}}$ used in this outer sum are distinct independent coordinates. This does not make them independent of $X^{(j)}$.

Apply $\mathcal L^{k-1}$ to (4). Each summand after the Gaussian factor is
$$
X_a^{(j)}X_b^{(l)}X_c^{(q)},\qquad j+l+q=k-1,
$$
with multinomial coefficient $(k-1)!/(j!l!q!)$. Split multiplication by each $J_e$ as $(J_e-\partial_e)+\partial_e$, applying the derivative operations to the products only. For the first part use (3) in array norm, then (2) conditionally on $J$. The signs in (4) can be absorbed into the independent copy. The resulting $L^p$ bound for this part without the multinomial factor is at most
$$
C k\,\|R(X^{(j)})R(X^{(l)})R(X^{(q)})\|_{L^p}.
\tag{5}
$$

For the derivative part, use
$$
\partial_e X_a^{(j)}
=\sigma\sum_{s=0}^{j-1}\binom j{s+1}
[\mathcal L^s Q_e,X_a^{(j-1-s)}].
\tag{6}
$$
Indeed differentiate each of the $j$ commutators and expand those outside the insertion by Leibniz, summing $\sum_{u=s}^{j-1}\binom us=\binom j{s+1}$. In $\mathcal L^s Q_e$ use the ordering in (4). Its sign cancels the outer sign, leaving a sum of products
$$
X_i^{(a_1)}X_a^{(a_2)}X_b^{(a_3)}X_c^{(a_4)},\qquad \sum a_j=s ,
$$
with the ordinary multinomial coefficients and a common minus sign. In each of the two commutator terms, $i$ now occurs once as the output label and $a,b,c$ each occur exactly twice. The coefficient functions of each input label are arrays at the same sample. The contraction rule applies pointwise since the four color classes are disjoint and the three sums are independent. The normalization cost $\sigma^2 N^3$ is bounded. Thus for this derivative use the product of the seven $R$ norms in the word, times the indicated binomial and multinomial coefficients and an absolute constant. The cases differentiating $X_b^{(l)}$ and $X_c^{(q)}$ are identical with permuted degrees. In particular there is no loss from estimating an individual matrix derivative in operator norm.

## Uniform growth of the moments

Put $b_0=1$ and for $1\le k\le N$ put
$$
b_k=\frac{\|R(X^{(k)})\|_{L^{N/k}}}{k!}.
$$
All products above can be estimated by Hölder using the exponents $N/j$ for the positive orders $j$ of their factors. Their total order is at most $k-1$, and the factors of order zero have $R=1$. For (5), division by $k!$ cancels the extra $k$. For (6) the residual factor is bounded by an absolute constant, since
$$
\frac{(k-1)!}{k!\,j!l!q!}
\binom j{s+1}\frac{s!}{\prod a_i!}
(j-1-s)!\,l!\,q!\prod a_i!
=\frac1{k(s+1)}.
$$
Consequently, increasing an absolute constant $C_0$ if needed,
$$
b_k\le C_0\sum_{j+l+q=k-1} b_j b_l b_q
+C_0\sum_{u_1+\cdots+u_7=k-2}\prod_j b_{u_j}.
\tag{7}
$$
Each index is nonnegative. For a chosen differentiated slot, its four orders determine $s$ and the extra order $j-1-s$ determines $j$. Thus the second sum acquires only a constant multiplicity. The analytic solution at zero of $b(z)=1+C_0 z b(z)^3+C_0 z^2 b(z)^7$ has nonnegative Taylor coefficients majorizing $b_k$ by induction. The implicit function theorem and Cauchy's bound give $b_k\le C_1^k$.

Markov at $(2C_1)^k k!$ now costs at most $2^{-N}$ for each $1\le k\le N$. For $k>N$ use $\|B\|_{\rm op}\le C_2 N$ except on probability $O(e^{-cN})$, by the Gaussian trace moment calculation in [the escape proof](escape.md). Then $(2C_2 N)^k\le (2e C_2)^k k!$. This proves (1).
