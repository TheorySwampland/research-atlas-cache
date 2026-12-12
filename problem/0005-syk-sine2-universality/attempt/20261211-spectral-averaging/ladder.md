# A positive commutator for the quartic degree shifts

We estimate the raising and lowering parts of the actual commutator with the random Hamiltonian. This will give [the slow spectrum of the single-step transition matrix](chain.md). It is useful to distinguish an initial tensor obtained by multiplication by the alternating coefficient of $H$ from a generic initial tensor. All estimates are simultaneous over the whole indicated exterior power.

## Statement and conventions

Use $V=\mathbb C^N$ and the exterior powers with sorted wedges orthonormal. Denote exterior multiplication by $v$ by $c(v)$, its adjoint by $c(v)^*$, and put $a_i^*=c(e_i)$, $a_i=\iota_i$. As in [the tensor calculation](forest.md),
$$
b=\frac1{\sqrt M}\sum_e J_e e_e,\quad d_i=\frac{\sqrt N}2\iota_i b,\quad
D_i=c(d_i)^*,\quad F=\sum_i D_i^* a_i,\quad C=c(b).
$$
Thus $F+F^*$ is the action of $\operatorname{ad}_{B}/4$, $B=\sqrt N H$, in the Clifford basis, and $F$ raises the grade by two. Put $L=\lfloor N^{1/40}\rfloor$. With probability at least $1-N^{-A}$ for every fixed $A>0$, at all sufficiently large sizes and simultaneously for $0\le p\le L$ we have on $\bigwedge^p V$
$$
\begin{aligned}
\|C^*C-CC^*-I\|&\le N^{-1/2},\\
[F^*,F]&\ge \tfrac23 (pI-4 CC^*)-N^{-1/3}I,\\
F^*F&\le (p+3)(pI-4 CC^*+N^{-1/3}I).
\end{aligned}
\tag{1}
$$
Operator norms here use the exterior Hilbert spaces. In particular $[F^*,F]=F^*F-FF^*$, with the displayed sign.

Let $P_p$ be the orthogonal projection onto $b^{\wedge m}$ when $p=4m$, including the vacuum at zero, and zero at the other grades. On the same event, for even $p$,
$$
pI-4CC^*\ge 2(I-P_p)-O((p+1)N^{-1/2})I .
\tag{2}
$$
These statements do not require an eigenvector or a spectral selection.

## Tensor estimates used below

Work on the event (4)–(5) of [the forest proof](forest.md) with its error exponent $\epsilon=1/20$, and also take $|\|b\|^2-1|\le N^{-1}$ by Gaussian concentration. We give some details about exterior normalizations. The isometric embedding of $\bigwedge^q V$ into $V^{\otimes q}$ sends a sorted wedge to the alternating sum divided by $\sqrt{q!}$. An operator on $q$ slots lifted by one $q$-fold creation and one $q$-fold annihilation to grade $p$ is the sum of its copies over the $\binom pq$ choices of slots, restricted to the alternating space. This follows by applying $q$ contractions to a basis wedge and collecting the signs. In particular its norm is at most $\binom pq$ times the single-copy norm. Compression to alternating tensors on a fixed number of slots costs at most an absolute factor when the entries are written using ordered indices.

Every nontrivial flattening of the alternating tensor $b$ has norm $O(N^{-1/2})$. For a one-to-three split this follows from the Gram estimate on $d_i$ and $b_{iabc}=2d_{iabc}/\sqrt N$. The two-to-two norm is $O(N^{-1+1/20})$. On normal ordering $C^*C$, the uncontracted term is $CC^*$, since the degree is even, and the fully contracted term is $\|b\|^2 I$. A term with $1\le j\le3$ cross contractions has coefficient the product of a $j$-to-$(4-j)$ flattening with its adjoint, with a fixed permutation and sign. It lifts on at most three slots. This follows by using $a_i a_j^*=\delta_{ij}-a_j^*a_i$ on each pair, grouping the contracted indices together. Thus the remaining operator norm is $O((1+p)^3/N)$, proving the first line of (1), also through $L+4$.

We next record the identity
$$
[F^*,F]=pI-G_3+E_p,\qquad G_3=\sum_i D_i^*D_i,\qquad
\|E_p\|\le C(1+p)^3 N^{-9/10}.
\tag{3}
$$
Indeed the anticommutation relations give
$$
[F^*,F]=\sum_{ij}a_i^*\{D_i,D_j^*\}a_j-\sum_i D_i^*D_i .
$$
Normal ordering the anticommutator of the two triple operators cancels the uncontracted term. The complete contraction gives $\langle d_i,d_j\rangle$, producing $pI$ up to $O(p N^{-1+1/20})$. For two contracted letters the coefficients of $a_i^* a_u^* a_v a_j$ are up to sign
$$
\tfrac12\sum_{ab}d_{ivab}d_{juab}.
$$
Between the pairs $(j,v)$ and $(i,u)$, the centered matrix has norm $O(N^{-1+1/20})$ by the regrouped bound in [the forest proof](forest.md). Its mean is $3(\delta_{ij}\delta_{vu}-\delta_{iu}\delta_{vj})/(N-1)$. The trace term vanishes between alternating pairs and the other term has norm $O(N^{-1})$. For one contracted letter the coefficient map is, up to fixed signs and permutations, given by
$$
\sum_m d_{icdm}d_{jabm}
\quad\text{from }(j,c,d)\text{ to }(i,a,b).
$$
First apply the pair map $(c,d)\mapsto(i,m)$ and then $(j,m)\mapsto(a,b)$. Their product costs $O(N^{-1+2/20})$. The slot norm bound proves (3).

## Overlapping triples

In the isometric tensor convention define $J:V\to V^{\otimes3}$ by $J e_i=d_i$, and let $Q=J(J^*J)^{-1}J^*$ be the projection onto its image. Here $J$ is only a tensor map. Write $P$ for the projection on the normalized alternating four-tensor $b$. Use subscripts $A,U$ to indicate copies on specified triples or four-sets of tensor slots. The following estimates are on the full tensor product, independent of the number $p$ of slots.
$$
\begin{array}{ll}
\|Q_A Q_{A'}\|=O(N^{-9/10}), & |A\cap A'|=1,\\
\|Q_A Q_{A'}-P_{A\cup A'}\|=O(N^{-9/10}),& |A\cap A'|=2,\\
\|P_U P_{U'}\|=O(N^{-1}),&1\le |U\cap U'|\le3,\quad U\ne U'.
\end{array}
\tag{4}
$$
For the first two estimates replace $Q$ by $JJ^*$ with error $O(N^{-1+1/20})$. For a single overlap, contracting the common output of the two $J$ maps gives two pair flattenings of $d$, as in the one-letter calculation above. With two common slots, contract $J^*$ on one triple against $J$ on the other, leaving the remaining one-site factors. For example on slots $123$ and $124$ the matrix between the parent and free labels is
$$
\frac16\sum_{a,b} d_{iabk}d_{jabl}
=\frac1{N-1}(\delta_{ij}\delta_{kl}-\delta_{il}\delta_{kj})
+\text{error}
$$
with row $(i,l)$ and column $(j,k)$. The error is $O(N^{-1+1/20})$ in operator norm by (5) of the forest proof. The leading term in operator norm is the negative projection onto $N^{-1/2}\sum_i e_i\otimes e_i$ up to $O(N^{-1})$. Applying the outer $J$ factors to these two trace vectors gives the alternating tensor $b$ up to opposite signs, since $d_i=(\sqrt N/2)\iota_i b$ and the alternating tensor factors are normalized by $1/\sqrt{3!}$ and $1/\sqrt{4!}$. This proves the second line including its positive sign. The last line uses two nontrivial flattenings of $b$ on their common slots, each of norm $O(N^{-1/2})$.

For a specified slot $i\in\{1,\ldots,p\}$ put
$$
R_i=\sum_{A\ni i}Q_A,\qquad B_i=\sum_{U\ni i}P_U .
$$
Equation (4) yields
$$
\|R_i^2-R_i-6B_i\|\le C(1+p)^4 N^{-9/10},
\qquad
\|B_i^2-B_i\|\le C(1+p)^6/N .
\tag{5}
$$
For each $U\ni i$ there are three triples in $U$ containing $i$ and thus six ordered pairs of distinct such triples. It follows that
$$
R_i\le I+2B_i+C(1+p)^6 N^{-9/10}I .
$$
To see this, $R_i\le(I+|2R_i-I|)/2$, and $(2R_i-I)^2$ differs from $I+24 B_i$ by the first error in (5) times four. Further $(I+4 B_i)^2$ differs from $I+24B_i$ by $16(B_i^2-B_i)$. Monotonicity of the positive square root and $I+4B_i\ge I$ give the result. No simultaneous diagonalization is required.

Sum over slots and compress to the alternating space. By the slot rule $\sum_A Q_A$ differs from $G_3$ by at most $C(1+p)^3 N^{-1+1/20}$, and $\sum_U P_U$ gives $CC^*/\|b\|^2$. Therefore
$$
G_3\le\tfrac p3 I+\tfrac83 CC^*+C(1+p)^7N^{-9/10}I.
\tag{6}
$$
Here changing the normalization by $O(1/N)$ costs at most $C(1+p)^4/N$ by the slot bound. Equations (3) and (6) prove the second line of (1).

## The raising bound

Write $Q_p=pI-4 CC^*$ on grade $p$. The first line of (1) implies iteratively
$$
\|CC^*|_{\wedge^p}\|\le \lfloor p/4\rfloor(1+N^{-1/2})
$$
by equality of the largest nonzero singular squares of $C$ and $C^*$. In particular (6) gives $G_3\le (p+1)I$ through $L+2$ for sufficiently large $N$.

For $x\in\bigwedge^p V$, set $y=C^*x$ (zero if $p<4$). We have the exact cancellation
$$
F x=\sum_i D_i^*\big(a_i x-c(\iota_i b)y\big)
$$
since $d_i\wedge d_i=0$. The squared norm of the row of $D_i^*$ into grade $p+2$ is $\|G_3|_{\wedge^{p+2}}\|\le p+3$. In the column of differences, $\sum_i c(\iota_i b)^* a_i=4C^*$ by the alternating Euler identity. Moreover
$$
\sum_i c(\iota_i b)^*c(\iota_i b)
=\frac4N\sum_i D_i D_i^*
\le 4(1+O(N^{-1}+(1+p)^2/N))I.
$$
Indeed sum the normal-ordering formula for $\{D_i,D_i^*\}$ and drop $-\sum D_i^*D_i$. The scalar term before multiplication by $4/N$ is $N\|b\|^2$. The contraction with two common letters is a negative one-body Gram matrix. The term with one common letter is bounded by $C(1+p)^2$ times the squared two-to-two norm of the tensor $d$, by collecting the index $i$ and the common letter into a pair. These give the stated bound. Thus the squared norm of the column of differences is at most
$$
\langle x,Q_p x\rangle+C(1+p)^3N^{-1}\|x\|^2 .
$$
This proves the last line of (1).

## The nearly conserved direction in each grade

On grade $p$ the nonzero eigenvalues of $CC^*$ are those of $C^*C$ on degree $p-4$. Iterating the first line of (1) bounds these by $\lfloor p/4\rfloor+O((1+p)N^{-1/2})$. On $p=4m>0$ the top eigenvalue is simple and the second is at most $m-1+O((1+p)N^{-1/2})$, by induction from the one-dimensional vacuum and the eigenvalue perturbation bound for self-adjoint matrices. The top vector is close to $b^{\wedge m}$ in the following sense. At level $j$ let $v_j=C^j1/\|C^j1\|$. The expectation of $CC^*$ there is at least the expectation of $C^*C$ on $v_{j-1}$ by the ratio of its second and first moments, hence at least $j(1-N^{-1/2})$ by induction. This also ensures all $v_j$ used here are defined. The distance in projection norm to the top line is $O(\sqrt{j}N^{-1/4})$. To get (2) with the smaller additive loss, decompose into the top line and its orthogonal complement. For a unit $x$ the squared norm of its component perpendicular to $v_j$ is at most twice the squared component perpendicular to the top line plus $O(jN^{-1/2})$. The gap of $4-O((1+p)N^{-1/2})$ in $pI-4 CC^*$ absorbs this factor two. On the other even grades the top bound alone suffices. In (2) the use is on **even grades**. For odd grades the same argument gives coefficient one instead of two because of grade one.
