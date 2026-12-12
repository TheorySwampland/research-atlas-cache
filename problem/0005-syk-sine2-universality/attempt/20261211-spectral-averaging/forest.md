# A transfer law uniform in the quartic direction

The normalization here separates the variable of the original Hamiltonian $H=H_N$ from the energy difference for $B=\sqrt N H$. The averaged channel $S_4$ does not specify the action of a direction selected after seeing the sample. We study **all real quartic directions simultaneously**, including ones that depend on the Hamiltonian and its eigenvectors. The special direction $H$ must be excluded. There are two additional families with different limiting profiles.

## Statement

Identify exterior powers of $V=\mathbb C^N$ with Clifford grades by sending the sorted orthonormal exterior basis to the sorted products of Majoranas. This is an isometry for the normalized full trace inner product. Use real coefficients unless indicated. Let
$$
b=M^{-1/2}\sum_{|e|=4}J_e e_e,\qquad
M=\binom N4,\qquad H=-\Gamma(b),\qquad
d_i=\frac{\sqrt N}{2}\iota_i b .
$$
Here $e_e$ denotes the basis vector indexed by $e$, $\Gamma$ is the identification and $\iota_i$ is contraction by the coordinate vector $e_i$. Define
$$
\mathcal B X=\sum_{i,j} X_{ij}\,d_i\wedge e_j
\quad\text{for } X\in V\otimes V.
$$
The letter $\mathcal B$ designates this linear map, not multiplication by $B$. The image of the identity matrix is $-2\sqrt N\,b$. With high probability $\mathcal B$ is injective. Decompose a real quartic $A$ with $\tau A^2=1$, $\tau AH=0$, as
$$
\Gamma^{-1}(A)=A_0+\mathcal B X,\qquad A_0\perp\operatorname{im}\mathcal B .
$$
Let $X_+$ be the symmetric traceless part and $X_-$ the antisymmetric part. Put
$$
w_0=\|A_0\|^2,\quad w_+=\|X_+\|_{\rm HS}^2,\quad
w_-=\|X_-\|_{\rm HS}^2 .
$$
The ordinary matrix Hilbert–Schmidt norm on $X$ is unnormalized. The sum of the three weights is $1+o(1)$ uniformly over $A$.

Let $\mu$ have the [one-site law](transfer.md) in $B$ units. Define probability measures $\mu_0=\mu^{*4}$ and $\mu_+,\mu_-$ by
$$
\int h\,d\mu_\pm =
\int h(u+v)\frac{(u\mp v)^2}{32}\,\mu(du)\mu(dv).
\tag{1}
$$
The signs in (1) correspond respectively to $X_+$ and $X_-$. These laws have continuous bounded densities and exponential moments. Indeed $\mu$ is even with variance $16$ and has a bounded continuous density and exponential moment. Weighted convolutions with the second moment are bounded by putting the density bound on the other variable. Continuity follows by dominated convergence. In particular the antisymmetric profile vanishes at zero.

Let $I$ have length $h\to0$ with $hN^{5/2}\to\infty$ and center in a fixed compact subset of original energies. Write $P_I=\mathbf1_I(H)$. With $\lambda_i,u_i$ the positive-parity eigenpairs, define the measure
$$
\pi_{I,A}=\frac{1}{\operatorname{rank}_+ P_I}
\sum_{\lambda_i\in I}\sum_j
|\langle u_j,A u_i\rangle|^2\,\delta_{\sqrt N(\lambda_j-\lambda_i)} .
$$
Then, with probability at least $1-N^{-A_*}$ for arbitrary fixed $A_*$, simultaneously for these intervals and directions,
$$
\boxed{\quad
\pi_{I,A}-w_0\mu_0-w_+\mu_+-w_-\mu_-\ \longrightarrow\ 0
\quad}
\tag{2}
$$
in the sense of each fixed moment and uniformly in cumulative distribution. Uniformity of a little-oh refers to prescribed ranges satisfying the width limits. In particular if $h\sqrt N\to0$ we obtain
$$
\sup_{\tau A^2=1,\ \tau AH=0}
\frac{\operatorname{Tr}_+(P_I A P_I A)}
{\operatorname{rank}_+ P_I}=o(1).
\tag{3}
$$
The supremum is over the quartic space above. For a grade-four $A$, $\tau A^2=\tau_+ A^2$ at the sizes considered. Formula (3) includes the sum of squares of the diagonal matrix elements in an eigenbasis of the shell. The result gives no rate uniform down to the weight of a single level.

## Bounds for the random alternating tensor

Put $d_{iabc}=(d_i)_{abc}$ with full antisymmetric extension. Its distinct sorted entries are independent centered Gaussians of variance $1/\binom{N-1}3$. For each unordered pair $a<b$ write $(G_{ab})_{ij}=d_{ijab}$. In this section all operator norms are Euclidean. With probability at least $1-N^{-A_*}$ the following hold, for any fixed $\epsilon>0$,
$$
\begin{aligned}
\|(\langle d_i,d_j\rangle)_{ij}-I\|&=O(N^{-1+\epsilon}),\\
\|(d_{ijab})_{(ij),(ab)}\|&=O(N^{-1/2+\epsilon}),\\
\left\|\sum_{a<b}(G_{ab}\otimes G_{ab}
-\mathbb E(G_{ab}\otimes G_{ab}))\right\|&=O(N^{-1+\epsilon}).
\end{aligned}
\tag{4}
$$
In the second line one may use ordered or sorted pairs. We supply proofs also for the regrouped indices in the third line.

For a fixed real unit $v$, $\|\sum v_i d_i\|^2$ has law $\chi^2_L/L$ with $L=\binom{N-1}3$ by rotational invariance. A constant-mesh net of the real unit sphere of size $C^N$ and the chi-square tail prove the first claim, and give bounded fixed moments for the norm of the Gram matrix. For the second take two real unit vectors on the pair space. The bilinear pairing is Gaussian of variance at most $C N^{-3}$ by Cauchy on the bounded number of diagrams of a quartet into two pairs. Two constant-mesh nets of size $\exp(CN^2)$ suffice. The real estimates imply their complex operator norm versions by real singular value decomposition.

For the third, use an independent copy $G'$. A centered quadratic Gaussian expression in any Schatten moment is bounded by the same moment of its difference with an independent copy, by Jensen. Rotating the two Gaussian arrays by $45$ degrees expresses the difference as two decoupled terms, so it suffices to bound $\sum_{a<b} G_{ab}\otimes G'_{ab}$. Conditional on the first array this is a Hermitian Gaussian series in dimension $N^2$ with real symmetric coefficient matrices $C_e$ since both factors are real skew. Its variance operator satisfies
$$
\left\|\sum_e C_e^2\right\|\le
C N^{-3}\left\|\sum_{a<b}G_{ab}G_{ab}^*\right\|
\left\|\sum_{i<j}(E_{ij}-E_{ji})(E_{ij}-E_{ji})^*\right\|
=O\!\left(N^{-2}\|(\langle d_i,d_j\rangle)_{ij}\|\right).
$$
Indeed each $C_e$ is the standard deviation times at most six signed tensor products $G_{ab}\otimes(E_{ij}-E_{ji})$. Bound the square of their sum by six times the sum of their squares in Hermitian order, then free the pairs. The first sum in the bound is three times the Gram matrix, and the second is $(N-1)I$.

For a Hermitian Gaussian series $Z=\sum g_j C_j$ of dimension $D'$, the trace bound
$\mathbb E\operatorname{Tr} Z^{2p}\le D'(2p-1)!!\|\sum C_j^2\|^p$
follows by Gaussian integration by parts on one factor. In an eigenbasis of $Z$ the resulting terms of the form $\operatorname{Tr} C_j Z^a C_j Z^{2p-2-a}$ are bounded above by $\operatorname{Tr} C_j^2 Z^{2p-2}$ by the weighted arithmetic-geometric mean applied to the two absolute eigenvalues, then interchanging their indices. The $p=1$ case is immediate. Iteration proves the bound. Apply it conditionally and use the Gram moment bound above with $p$ sufficiently large. Markov proves (4).

In particular for tensors with two free inputs $p,b$ and two outputs $a,k$ the contraction
$$
\frac12\sum_{i,j} d_{p a i j}d_{k b i j}
=\frac3{N-1}(\delta_{pk}\delta_{ab}-\delta_{pb}\delta_{ak})
+\text{error}
\tag{5}
$$
has error of **operator norm** $O(N^{-1+\epsilon})$ with that grouping. It is the same tensor sum as in (4), with a permutation of legs respecting the split into one input and one output per factor, and a possible change of sign from antisymmetry. The expectation follows by counting $\binom{N-2}2$ choices when the external pair agrees. The second term of the expectation is a multiple of the orthogonal projection from a traced input pair to a traced output pair. It cannot in general be omitted.

For the map $\mathcal B$ we have
$$
\langle d_i\wedge e_j,d_k\wedge e_l\rangle
=\delta_{jl}\langle d_i,d_k\rangle-\langle\iota_l d_i,\iota_j d_k\rangle .
$$
The final contraction has the regrouping of (5), with its two free inputs $k,l$ and outputs $i,j$. Thus for $\Omega=N^{-1/2}\sum_i e_i\otimes e_i$,
$$
\mathcal B^*\mathcal B=I+3|\Omega\rangle\langle\Omega|+O(N^{-1+\epsilon})
\tag{6}
$$
in operator norm. This proves the assertions about the decomposition of $A$, since $\mathcal B\Omega=-2b$ and $\tau AH=0$ imply $|\langle\Omega,X\rangle|=O(N^{-1+\epsilon})$. In the remainder we may remove the trace part of $X$ at an error tending to zero, as quantified below.

## Creation and contraction on exterior tensors

On the Clifford space let $\mathcal L=\operatorname{ad}_B/4$. Under the exterior identification one has exactly
$$
\mathcal L=F+F^*,\qquad
F=\sum_i d_i\wedge\iota_i .
\tag{7}
$$
Here the symbol $F$ is independent of the energy $E$. Indeed the commutator of a quartic with a monomial vanishes for even intersection. An intersection of size one yields degree raised by two, with coefficient $2\sqrt N$ times $\iota_i b$ after using the minus sign in $H=-\Gamma(b)$ and the Clifford signs. The lowering term from intersection three is its Hilbert adjoint. In particular $F$ is an even derivation of the exterior algebra.

Let $\mathcal W_k: V^{\otimes k}\to\bigwedge^k V$ send a pure tensor to its ordered wedge. Its norm is $\sqrt{k!}$. Define the tensor map
$$
\mathsf D e_i=\frac1{6}\sum_{a,b,c}d_{iabc}\,e_a\otimes e_b\otimes e_c,
\qquad \mathcal W_3\mathsf D e_i=d_i .
$$
By (4) it has bounded norm. On any fixed degree the coefficients and operator norms in (7) are uniformly bounded as $N$ grows. For instance $F\mathcal W_k$ is the sum of the $k$ insertions of $\mathsf D$ followed by $\mathcal W_{k+2}$. Use the bounded right inverse $\mathcal W_k^*/k!$ for $\mathcal W_k$, and take adjoints for lowering.

We use two types of initial tensor.

* Four initial leaves with tensor $x=\mathcal W_4^* A_0/4!$. It is alternating. Contraction of any three of its indices against $d_{iabc}$ gives zero for every $i$, by $A_0\perp\operatorname{im}\mathcal B$.
* Two initial leaves with traceless input $X$. For $\mathcal B X$ the first leaf has already been replaced by three ordered children using $\mathsf D$.

A forest is any ordered list of these roots with successive insertions of $\mathsf D$ at individual leaves. Its output is the tensor on the leaves, in their inherited order, followed by $\mathcal W$. We use only a fixed finite number of vertices. Upper bounds on norms of maps and error constants may depend on this number. We claim the following rules with an $o(1)$ Hilbert norm error, uniformly over inputs of bounded norm.

1. $F$ sums all insertions of three children in the forest, exactly.
2. $F^*$ sums the operations of removing a vertex all of whose three children are current leaves, replacing them by the original parent. Each such removal has coefficient one.

Here are details of the second rule. On an ordered wedge, $F^*$ selects a triple of leaf positions, contracts the three indices against $d_{iabc}$ and inserts $e_i$, with the exterior sign. This follows directly by transposing the derivation in (7). A consecutive triple has positive sign when the resulting index occupies the position of that triple. In particular a sibling triple gives the Gram matrix $\langle d_i,d_j\rangle$, hence identity up to $o(1)$ by (4). There is no factorial left in this contraction because $\mathsf D$ includes the factor $1/6$.

We verify the other selections before applying the final wedge map. If all selected leaves were unchanged initial inputs the contribution vanishes by the first input condition, or there are just two roots. Otherwise choose a vertex of greatest depth among parents of the selected leaves. It can be expanded last for this estimate, postponing any descendants on **unselected** child lines to after the contraction. More explicitly all vertices not descended from it may be applied first, since maps on different branches act on different tensor factors. No selected leaf is a strict descendant of one of its child branches. The postponed maps cost only their bounded norms. Thus we must estimate the following local contractions on tensor products.

* If only one child is selected from that vertex, two other selected leaves enter the lowering tensor. Group these two as a pair and group the parent input and joining index as a pair in the raising tensor. The local operation factors as two two-by-two flattenings of $d$ with identities on the untouched indices. In indices it has kernel proportional to $\sum_a d_{p a b c}d_{k a i j}$ from $(p,i,j)$ to $(b,c,k)$. Apply first $(i,j)\mapsto(k,a)$, then $(p,a)\mapsto(b,c)$. Its norm is $O(N^{-1+2\epsilon})$ by (4).
* If two children are selected, the local operation has the form (5) up to signs and fixed factors. Only the normalized trace projection on the parent and the third selected leaf needs attention. On two raw initial indices this trace vanishes by alternation or tracelessness. Otherwise contraction with $\Omega^*$ on two current leaves is $o(1)$ in norm. To see this, choose a deepest parent of these two leaves and again postpone unselected descendants. If the two leaves are siblings the trace is zero by antisymmetry. With one selected child the map from the parent and the second leaf to the other two children is a two-by-two flattening of $d$ divided by $\sqrt N$, hence $O(N^{-1+\epsilon})$ in norm. The untouched indices and all other maps cost bounded factors.

These cases include a third leaf on an ancestor's other branch, since the factorization only uses the ordering of tensor operations. The remaining possibility of three siblings was already treated. This proves rule 2. Iterating the rules for any fixed number of steps is legitimate by the operator norm bounds on the finitely many grades involved.

## The limiting spectral measures on the full trace

For the normalized trace, the $m$-th moment of the transfer measure at $A$ in $B$ units is $\tau A(4\mathcal L)^m A$. We first identify these moments without restricting the starting interval. The symmetric tree rules above count the same one-root returns as the [fixed-grade first-return recursion](transfer.md). We spell out the correspondence.

In the formal graph of one rooted ordered ternary tree, adjoining children at a leaf or removing a terminal triple are mutually inverse steps. The matrix $J$ with these transitions has a symmetric matrix on the formal basis of trees. The empty tree with one unexpanded leaf is denoted by $o$ and the tree with just one expansion by $e$. Then $e=J o$. Only finite path counts are used. A return from $o$ opens a first triple, has three interleaved returns at its descendants, closes that triple and continues from the initial root. Hence the moments at $o$ for $4J$ are those of $\mu$, including the factor $16$ per pair of steps. At $e$ they are the moments of $v^2\,\mu(dv)/16$, and between $o$ and $e$ those of $v\,\mu(dv)/4$, since $J$ is symmetric. Independent roots interleave by the multinomial formula.

Starting at $A_0$ and projecting back to degree four, the terminal forest must have no expanded vertices. Thus the coefficient is the four-root return, giving $\mu_0$. Starting at $\mathcal B X$ with trace removed, the forest starts at $(e,o)$ and must end at $(e,o)$ or $(o,e)$ for degree four. These two endings yield $\mathcal B X$ and $-\mathcal B X^{\mathsf t}$, since moving a three-wedge over a one-wedge has negative sign. The corresponding path moments are the moments of the sum $u+v$ under $u^2\,\mu(du)\mu(dv)/16$ and $uv\,\mu(du)\mu(dv)/16$, respectively. Orthogonality to $A_0$, (6) on traceless tensors, and symmetry in $u,v$ give exactly (1) on symmetric and antisymmetric tensors. No assertion that all formal forest outputs are orthogonal is necessary. Only the projection back to degree four and (6) enter the computation.

Thus for each fixed $m$, uniformly on the indicated directions,
$$
\tau A(4\mathcal L)^m A=
\sum_{\sigma=0,+,-} w_\sigma\int v^m\,\mu_\sigma(dv)+o(1).
\tag{8}
$$
The removed trace part contributes $o(1)$ since the initial discrepancy is $o(1)$ in norm and each fixed power is bounded on this input. This also follows from $\mathcal B\Omega$ corresponding to the conserved Hamiltonian.

## Conditioning on the starting energy

For the transfer law in an interval, we need an orthogonality consequence of the same tensor estimates. Contracting **four** leaf indices of any of the above forest tensors against $b$ gives $o(1)$ in Hilbert norm for bounded initial inputs, uniformly. The claim applies before the exterior projection and for any selection of four distinct positions. If all four were initial raw indices the contraction vanishes by $A_0\perp b$. Otherwise choose a deepest parent of selected leaves as above, with $j=1,2,3$ selected children.

* For $j=1$ the remaining three selected leaves contract with one output index of $b$ viewed as a three-to-one matrix. This matrix has norm $O(N^{-1/2})$ by (4) and $b_{iabc}=2d_{iabc}/\sqrt N$. The other flattening, two-to-two on $d$, has norm $O(N^{-1/2+\epsilon})$.
* For $j=2$ the local kernel is a constant times $N^{-1/2}\sum_{ab}d_{pabl}d_{abij}$ from $(p,i,j)$ to $l$. First apply the two two-by-two maps from $(i,j)$ to $(p',l)$ by the intermediate pair $(a,b)$. Then take the **normalized** trace of $p,p'$, with its factor $N^{-1/2}$ already present. This costs $O(N^{-1+2\epsilon})$.
* For $j=3$ one obtains a fixed constant times a contraction of the parent and the last selected leaf with the vector of entries $N^{-1/2}\langle d_i,d_j\rangle$. This vector differs from $\Omega$ in norm by $O(N^{-1+\epsilon})$ by (4). The trace contraction was estimated in the proof of rule 2.

For any fixed $m$ let $Y=(4\mathcal L)^m A$. We claim
$$
\tau(\Pi_{4s}H^s) A Y=o(1),\qquad s\ge1\ \text{fixed}.
\tag{9}
$$
By the tree rules, $Y$ is approximated in normalized Hilbert–Schmidt norm by a bounded sum of such forest tensors followed by exterior projection. Products of two matrices of any fixed Clifford grades have bounded Hilbert–Schmidt norm when each has bounded Hilbert–Schmidt norm, by Hölder and the fixed-degree Boolean fourth moment bound. Hence all approximation errors cost $o(1)$.

The degree $4s$ component of $H^s$ is the exterior product of $s$ copies of $-b$. In the trace pairing with $A Y$, an index from one of these copies must be paired with one in $A$ or one in $Y$. For a precise tensor description, the scalar part of a product of generators is the signed sum over pairings of indices by Kronecker deltas, obtained by the Clifford relations and cyclicity. For homogeneous exterior factors use the alternating tensor representative, so any pair within a factor vanishes. The degree $4s$ projection antisymmetrizes all $4s$ slots together, and can be expanded into a fixed number of permutations of $b^{\otimes s}$ after those internal pairings are discarded. Within $A$ and $Y$ take fixed sums of permutations of the raw leaf tensors. Their degrees are bounded.

If one copy of $b$ sends slots to both $A$ and $Y$, it acts across these two tensors as a one-to-three or two-to-two matrix, with norm $o(1)$ by (4). The pairing can be evaluated as a matrix coefficient between the remaining tensors of $A,Y$ with a tensor product of these maps on split copies and identities on directly paired indices. Entire copies paired on a single side cost at most $\|b\|=O(1)$ by Cauchy–Schwarz. If there is no split, one entire $b$ contracts against $A$ or against a forest output on the $Y$ side, and the preceding four-leaf result or the imposed orthogonality gives $o(1)$. This proves (9) for every fixed term, hence for the sum.

Now use [the low-grade spectral projection theorem](grade.md) through the degree of $A Y$. Only grades divisible by four occur in $P_I$, and grades above the degree of $A Y$ do not pair with it. The normalized Hilbert–Schmidt norm of $A Y$ is bounded, so (9), (1) of that theorem and $hN^{5/2}\to\infty$ give
$$
\frac{\tau P_I A Y}{\tau P_I}=\tau A Y+o(1).
\tag{10}
$$
The denominator is bounded below by a constant times $h$ on the joint event by [the scalar law](endpoint.md). Only real coefficients of $A$ are used. The numerator is real by spectral expansion, and the antiunitary intertwines all matrices in this expression between the parity blocks, so the full result is exactly the positive-block one. This proves the fixed moment version of (2).

Finally, a sequence of nonnegative weights with sum tending to one has a convergent subsequence. On such a subsequence the limiting mixture is determined by its moments since it has an exponential moment. Uniform second moments give tightness and the higher even moments justify passage of each fixed moment. Weak convergence to the continuous limit implies uniform convergence of distribution functions. Equivalently, for any fixed tolerance only a finite number of moments with sufficiently small errors are needed, by this compactness argument. Their simultaneous estimates with arbitrary polynomially high probability imply the asserted uniform version of (2), taking a diagonal sequence of tolerances if necessary. The interval $[-\sqrt N h,\sqrt N h]$ then has vanishing transfer mass when $\sqrt N h\to0$, proving (3).

## A bound for the compressed covariance

Let $\mathcal I$ denote the positive-block indices starting in $I$. Using the gradient covariance $K$ and its radial component from [the grade note](grade.md), (3) implies
$$
\left\|(K-K^{\rm rad})_{\mathcal I,\mathcal I}\right\|_{\rm op}
=o\left(\frac{|\mathcal I|}{M}\right).
$$
Indeed this is the squared norm, divided by $M$, of the map from unit coefficient vectors perpendicular to $J$ to the vector of diagonal entries of their quartic in the shell. Those squared entries are bounded in sum by the full compressed Hilbert–Schmidt square. The estimate also bounds transfer between any subshells of $I$ with the same denominator $|\mathcal I|$. This controls all quartic directions after removing the conserved one. It does not give the size of a single entry or the covariance at mean-spacing resolution.

## A fixed multiple at the lower endpoint

The compression conclusion, with its unnormalized trace scaled by the width, has an extension down to **each fixed multiple** of $N^{-5/2}$. The traces below are normalized in the positive block.
$$
\sup_{\tau A^2=1,\ \tau AH=0}\tau_+(P_I A P_I A)=o(h)
\quad\text{if }h\ge c_0 N^{-5/2},\quad h\sqrt N\to0,
\tag{11}
$$
for any fixed $c_0>0$ and centers in a fixed compact set. We emphasize that (11) does not require the number of levels of $I$ to have a sharp equivalent.

In fact the proof of (2) holds with starting weights $\varphi((H-E)/r)$ divided by their trace, with $\varphi\ge0$ Schwartz of integral one and fixed bounded Fourier support and $r=C_\varphi N^{-5/2}$. For each fixed moment only finitely many grades are needed in (10). To use the same $C_\varphi$ for all moment orders we justify a uniform choice of the intermediate-time cutoff $a$ in (9) of [the grade note](grade.md).

For $l$ fixed, the following count keeps the degree of the marked vertex. By the Prüfer code on $m+1$ vertices the number of trees weighted by $b$ to the degree of that vertex is
$b(m+b)^{m-1}$ for $m\ge1$. This follows directly by counting occurrences of that vertex in the code of length $m-1$. Take $b=\max(1,l/4)$. The edge probability factor in the proof of (9) of [the grade note](grade.md) is at most $(16/N)^m$ times this weight. Since
$b(m+b)^{m-1}\le b e^b m^{m-1}$, only a prefactor depends on $l$. The convergent power series there therefore admits a common radius $a\sqrt N$ for all fixed grades. Consequently the fixed multiple in [the escape estimate](escape.md) can be taken the same for every such grade. The rest of (10) of [the grade calculation](grade.md) is unchanged, with constants depending on the finite list. Direct inversion against the chosen test costs $O(r)$ times the integrated error and has no endpoint cost. This proves the asserted smoothed version of (2).

Choose $\varphi$ positive on $[-1,1]$. For any $I$ with $h\ge c_0 N^{-5/2}$ use at most $C_{c_0} h/r$ such translates at centers inside or within distance $r$ of $I$ to majorize its indicator, allowing a fixed scalar factor. For energies of the initial and final levels both in $I$ their scaled difference has absolute value at most $\sqrt N h$. For each translate the smoothed transfer mass of this difference interval is $o(1)$ relative to the trace of the starting weight, which is $O(r)$. Positivity and summation give (11).

In particular the absolute variation on any interval of length $1/T$ in a compact set of the signed measure $\tau_+ A\mathbf1_{dE}(H)$ is $o(1/T)$ for all these $A$, by Cauchy–Schwarz, (11) and the scalar upper count. In the smoothing step for (2) of [the grade note](grade.md) this improves the additional error from $O(N^{-5/2})$ to $o(N^{-5/2})$ on compact sets. For endpoints in a fixed compact set use a slightly larger compact set for the variation estimate, with the remaining spatial tail negligible by rapid decrease of the kernel. The deterministic profile removal costs $O(\|W\|_2/T)=o(1/T)$. Thus the asymptotic nonradial covariance (12) there holds also for sharp widths $h\ge c N^{-3/2}$ for **fixed** $c>0$ and $h\to0$.
