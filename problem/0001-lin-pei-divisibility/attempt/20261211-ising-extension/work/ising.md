# A Ramond parity theorem for an Ising commutant

Let $V$ satisfy the problem's hypotheses, with $c=24n$, and let $e$ be an Ising vector with $L(1)e=0$. Write $I_h=L(1/2,h)$ and decompose
\[
 V=(I_0\otimes A)\oplus(I_{1/2}\otimes B)\oplus(I_{1/16}\otimes R).
\]
The grading on each multiplicity space is given by $L^W_0=L_0-e_1$. Put $W=A\oplus B$ and $c_W=24n-1/2$.

**Result.** Suppose $W$ has an odd $N=1$ superconformal vector $G$ for its full conformal vector $\omega-e$. Then every graded piece of $R$ has even dimension and $6\mid\dim V_n$. This proves the target when $n$ is even. If in addition some automorphism of $V$ fixes $e$ and the state $\psi\otimes G$ and has square $\tau_e$, then $12\mid\dim V_n$ for every $n$. Here $\psi$ spans the top of $I_{1/2}$ and $\tau_e$ is $-1$ on the spin sector and $+1$ on both other sectors. No positive definite form is used.

## Reduction to the spin sector

Put $D=\dim V_n$ and $s=\dim (I_{1/16}\otimes R)_n$. The vector $e-\omega/(48n)$ is primary of weight two. Its scalar trace has weight two and trivial multiplier by [Zhu modularity, in the formulation of Dong–Li–Mason](https://arxiv.org/abs/q-alg/9703016). Indeed, holomorphicity gives a one-dimensional representation and $T$ acts trivially since $c/24$ is integral. The constant coefficient vanishes by the residue theorem on the compactified modular curve. Hence
\[
 D=48\operatorname{Tr}_{V_n} e_1\equiv 3s\pmod {24}.
\]
If the spin sector is absent this already gives $24\mid D$.

Suppose now that $B,R$ are nonzero. By [Yamauchi, Theorems 3.6 and 3.8 and equation (3.2)](https://arxiv.org/pdf/math/0312164#page=13), $W$ is a superalgebra with even part $A$, $R$ is an ordinary parity-twisted $W$-module, and the action on the spin sector factors into the free fermion Ramond intertwiner and the twisted $W$ action. The $N=1$ hypothesis implies $B\ne0$. We use a single ungraded Ramond module, with no doubling by a parity conjugate.

## Trace of the supercurrent

For each integer $m$ let
\[
 R_m=\{r\in R:L^W_0r=(n-1/16+m)r\},\qquad H=L^W_0-c_W/24.
\]
These spaces exhaust $R$, since tensoring with the top of $I_{1/16}$ gives integral total weight. They vanish for $m<1-n$. On $R_m$ the Ramond relation is
\[
 G_0^2=H=(m-1/24)\,1.
\]
In particular the zero mode is diagonalizable and invertible. Set $a_m=\operatorname{Tr}_{R_m}G_0$. Then $a_m$ is purely imaginary for $m\le0$ and real for $m\ge1$.

The state $v=\psi\otimes G$ is primary of weight two. Its trace on the first two sectors vanishes since it interchanges them. In the spin sector only the product of the two zero modes preserves the separate $e_1$ and $L^W_0$ gradings, so only this product contributes to the trace. The free fermion Ramond zero mode has eigenvalue $\lambda=\pm1/\sqrt 2$ on the top and anticommutes with every negative fermion mode. The monomials in distinct negative modes give a basis, by [Yamauchi, §3.1](https://arxiv.org/pdf/math/0312164#page=9). Its trace is therefore $\lambda q^{1/24}\prod_{j\ge1}(1-q^j)=\lambda\eta(\tau)$. Absorbing any common normalization of the tensor intertwiner into a nonzero scalar $b$, we get a weakly holomorphic scalar modular form of weight two
\[
 f(\tau)= b^{-1}\operatorname{Tr}_V o(v)q^{L_0-n}
 =\eta(\tau)\sum_m a_m q^{m-1/24},\qquad q=e^{2\pi i\tau}.
\]

Coefficientwise complex conjugation preserves scalar modularity at level one, by $f^*(\tau)=\overline{f(-\bar\tau)}$. Thus
\[
 g(\tau)=\frac{f(\tau)-f^*(\tau)}{2i}
 =\eta(\tau)\sum_{m\le0}\operatorname{Im}(a_m)q^{m-1/24}
\]
is modular of weight two. Its second factor is a finite sum. Along $\tau=it$ as $t\downarrow0$, that factor stays bounded and $\eta(it)\to0$, already from the first factor in the infinite product. Consequently $g(i/t)=-t^2g(it)\to0$. If any imaginary coefficient were nonzero, the least such $m\le0$ would give a nonzero leading term of order $m$ at infinity, a contradiction. Therefore $a_m=0$ for $m\le0$. Also $f$ is now a cusp form of weight two on $\mathrm{SL}_2(\mathbb Z)$ and vanishes, since the modular curve has genus zero. This proves $a_m=0$ for every $m$.

The two eigenvalues $\pm\sqrt{m-1/24}$ have equal multiplicities. This proves evenness on every grade, and hence evenness of $s$.

## A second factor of two

The normalized invariant symmetric bilinear form of $V$ restricts nondegenerately to each $R_m$ embedded using the top of $I_{1/16}$. Indeed this is a joint eigenspace of the commuting self-adjoint operators $L_0,e_1$. The compression of $o(v)$ to this space is a nonzero scalar multiple of $G_0$ by the same factorization used in the trace. Since $v$ is primary of weight two, $o(v)$ is self-adjoint. Thus each of the two eigenspaces of $G_0$ has a nondegenerate symmetric form.

An automorphism as in the result preserves the two eigenspaces and these forms. Its square is $-1$ on each, so taking determinants shows that each has even dimension. Equality of their dimensions now gives $4\mid\dim R_m$. The same proof applies if a finite subgroup of the common stabilizer contains $\tau_e$ and every irreducible representation on which $\tau_e$ acts by $-1$ has even dimension.

Another sufficient condition, independent of $N=1$, is $\dim B_{1/2}\ge2$ with subscript denoting ordinary $W$-weight. The bilinear form on this piece is nondegenerate by the same joint eigenspace argument applied to $I_{1/2}\otimes B$. Under the free fermion factorization it is proportional to the scalar pairing $u_0 w$ in the superalgebra, as follows by taking the vacuum coefficient of the product of the two weight-one states $\psi\otimes u$ and $\psi\otimes w$. Choose two orthogonal vectors of nonzero norm. The corresponding Ramond zero modes anticommute and have nonzero scalar squares by the free fermion relations, since the only possible singular product in $W$ is the scalar pairing. They are skew-adjoint on $R_m$ by compression of the two weight-one zero modes. Rescale them to $P^2=Q^2=1$. The $+1$ and $-1$ eigenspaces of $P$ are totally isotropic and paired perfectly. On the first, $(x,y)\mapsto(x,Qy)$ is nondegenerate alternating, since $Q$ interchanges the eigenspaces. Hence $4\mid\dim R_m$. One free fermion alone yields evenness by the same perfect pairing.

One free fermion $u$ of nonzero norm also gives four-divisibility if $\tau_e\in[K,K]$ for some subgroup $K$ fixing $e$ and $\psi\otimes u$. Indeed $K$ preserves the two eigenspaces of its normalized zero mode, which have equal dimension by the perfect pairing. The determinant on either eigenspace is a character of $K$, so is trivial on $\tau_e$, which acts there by $-1$. Thus both dimensions are even. The commutator condition here is useful because these individual eigenspaces need not be orthogonal representations.

## Scope

For an $N=1$ structure with a positive Hermitian form on the Ramond sector making $G_0$ self-adjoint, the relation $G_0^2=H$ excludes every $R_m$ with $m\le0$. Thus $s=0$ and $24\mid D$ in that case. No such Hermitian form follows from the symmetric bilinear form used above.

There is no implication here from an arbitrary Ising vector to the existence of $G$. Even with $G$, equal dimensions of two orthogonal symmetric eigenspaces leave their common parity undetermined. For example, a two-dimensional symmetric space with $G_0=\operatorname{diag}(a,-a)$ and $a^2=m-1/24$ satisfies the individual zero-mode conditions and has dimension two. This example concerns only the linear algebra, with no claim of a VOA realization.

## Addendum on a permutation seed

Here is a conditional obstruction to producing an odd-dimensional Ising seed by a transposition. Let $U$ be a simple self-contragredient VOA of CFT type whose full current Lie algebra is $\mathfrak g=\mathfrak{so}_{25}$ at level four. There is no transposition-invariant quasiprimary Ising vector $e\in U\otimes U$ for which the diagonal currents have no $e_1$-eigenvalue $1/2$. In an ambient holomorphic VOA with odd critical dimension this last condition is necessary whenever the diagonal currents are in the ambient VOA, by the one-free-fermion argument above. Application to any proposed orbifold also requires verifying that its candidate vectors really belong to this tensor square with the stated current algebra and that their products agree there.

Use the current form $\langle u,w\rangle\mathbf1=u_1w$. Write $e=x^{(1)}+x^{(2)}+M$ by bidegree, identifying $M\in\mathfrak g\otimes\mathfrak g$ with an endomorphism by this form. Then $e_1$ on currents has diagonal blocks $X=x_1$ and off-diagonal blocks $M$. All blocks are self-adjoint and $M$ is symmetric by the swap. Write $M=\sum_i m_i u_i\otimes u_i$ in an orthonormal eigenbasis in the cases below. Projection of $e_1e=2e$ to bidegree $(1,1)$ gives
\[
 2M=2(XM+MX)+\sum_{i,j}m_i m_j[u_i,u_j]\otimes[u_i,u_j].
 \tag{1}
\]
Indeed, $x_1$ acts on each current, the reverse product has the same projection by skew symmetry, and only the two current brackets contribute from $M_1M$. The bracket sum with all $m_i=1$ is minus the Killing form in this identification, by invariance and skew-adjointness of the adjoint action.

Every current lies at the top of its Ising module since positive Ising Virasoro modes lower total degree and the mode of degree $-1$ kills currents by adjointness against $e_0\mathbf1=0$. Thus the possible eigenvalues are $0,1/2,1/16$. The [two Miyamoto automorphisms](https://arxiv.org/pdf/math/0605176#page=13) give $\tau$ acting negatively on the last space and $\sigma$ on the $\tau$-fixed algebra acting negatively on the middle one.

If $\tau$ exchanges the two simple current ideals, identify the second copy with the first by its transport under $\tau$. The diagonal blocks still agree and the cross block is still symmetric because $e_1$ commutes with $\tau$, now the pure swap. On the diagonal currents $\sigma$ defines an involution with eigenspaces $\mathfrak h,\mathfrak p$ for $+1,-1$. Anti-diagonal currents have eigenvalue $1/16$. Consequently $(X,M)$ have scalars $(1/32,-1/32)$ on $\mathfrak h$ and $(9/32,7/32)$ on $\mathfrak p$. If $\mathfrak p\ne0$, only mixed brackets contribute to its projection in (1). Since the Killing form equals $(46/4)\langle\ ,\ \rangle$, division by $7/32$ gives the impossible equality
\[
 2=4(9/32)+(46/4)/32.
\]
If $\mathfrak p=0$, the same computation gives $2=4(1/32)+(46/4)/32$, also impossible.

If $\tau$ preserves the two ideals, it acts by the same involution on both, since $e$ is swap-invariant. Let $\mathfrak l$ be its fixed subalgebra in one copy. On $\mathfrak l\oplus\mathfrak l$, $\sigma$ fixes the diagonal pointwise by hypothesis and commutes with the swap. Its negative subspace is anti-diagonal on an ideal $\mathfrak k$ of $\mathfrak l$ by equivariance for the diagonal bracket. Thus $M=-P_{\mathfrak k}/4$ with $P_{\mathfrak k}$ the orthogonal projection, and $X|_{\mathfrak k}=1/4$. All these eigenspaces are nondegenerate by orthogonality of the involutions.

For $\mathfrak k\ne0$, (1) forces the Killing form of $\mathfrak k$ to equal $4\langle\ ,\ \rangle$ there. Hence $\mathfrak k$ is semisimple. The [Sugawara formula](https://arxiv.org/pdf/math-ph/0302015#page=7) for the difference $f$ of the sum of the two $\mathfrak k$ stress tensors and the diagonal one gives
\[
 c_f=(2/3-1/2)\dim\mathfrak k=\dim\mathfrak k/6,
 \qquad M_f=-P_{\mathfrak k}/4 .
\]
In fact the two quadratic coefficients in an orthonormal basis are $1/6$ and $1/8$, respectively. Both $e$ and $f$ commute with diagonal $\mathfrak k$, since these currents are in the Ising vacuum top for $e$ and $f$ is the coset stress tensor. Their difference has no cross term. It therefore commutes with each copy of $\mathfrak k$ separately, by bidegree for the current modes $0,1$ and quasiprimary adjointness for mode $2$. Hence $e=f+(e-f)$ is a sum of commuting Virasoro vectors, allowing a zero summand. The case $\dim\mathfrak k=3$ is impossible. It would give $\mathfrak{sl}_2$ at level one by its Killing form, whereas on a coroot $H$ the ambient current form is $2\operatorname{Tr}_{25}H^2\ge4$ by the integral $\mathfrak{sl}_2$ weights in the faithful defining representation. Level one has value two.

If $\mathfrak k=0$, then $M=0$ and $e=x^{(1)}+x^{(2)}$ splits as two identical commuting Virasoro vectors of charge $1/4$. Thus in each remaining case $e=f+g$ splits into commuting nonzero Virasoro vectors with $c_f\ne0$. This is impossible even without positivity. The Ising relation
\[
 (64L_{-2}^3+93L_{-3}^2-264L_{-4}L_{-2}-108L_{-6})\mathbf1=0
\]
follows by applying $L_1,L_2$ to check singularity at $c=1/2$ and using simplicity. In its $L_0^f$-degree two component, apply $L_2^f$ and cancel $c_f/2$. One obtains $(192(L_{-2}^g)^2-264L_{-4}^g)\mathbf1=0$. Applying $(L_1^g)^2$ gives $4(192\cdot3-264\cdot5)g=0$, a contradiction.

## A finite criterion without a superconformal vector

Let $P$ be the space of odd weight-$3/2$ Virasoro primaries for $W$. Use parentheses for vertex-algebra mode indices and write $U=u_{(1/2)}^R$ for the Ramond zero mode of $u\in P$. Define
\[
 t(u)=\tfrac12u_{(0)}u,\qquad
 E(t)=t_{(1)}^R-\tfrac1{12}L^W_2t,
\]
where a vacuum multiple in the second formula acts by its scalar. Then $U^2=E(t(u))$. Indeed the twisted anticommutator gives
\[
 U^2=\tfrac12(u_{(0)}u)_{(1)}^R
 +\tfrac14 (u_{(1)}u)_{(0)}^R-\tfrac1{16}(u_{(2)}u)_{(-1)}^R.
\]
Odd skew symmetry gives $u_{(1)}u=0$, and the primary commutator gives $L^W_2t(u)=3u_{(2)}u/4$.

Write $C=(I_{1/16}\otimes R)_n$. Let $T_u$ on $C$ be the product of $U$ with the free fermion zero mode normalized to have eigenvalue one on its top. Thus $T_u^2=1\otimes E(t(u))$ and $\operatorname{Tr}_C T_u=0$. The latter follows from the vanishing constant term of the ordinary weight-two trace of $\psi\otimes u$ as above. No $N=1$ relation is required. In particular
\[
 Q(u)=[z^2]\det(1+z T_u)
 =-\tfrac12\operatorname{Tr}_C T_u^2
\]
is a quadratic form on $P$.

Work over any valued subfield carrying the finite data, extended as needed, whose valuation restricts to the $2$-adic valuation on $\mathbb Q$, and write $\mathcal O$ for its valuation ring. Suppose
\[
 24(\omega-e)=\sum_i b_i t(u_i),\qquad b_i\in\mathcal O.
 \tag{2}
\]
If $Q(u_i)\in\mathcal O$ for every $i$, then $6\mid D$. If $Q(u_i)\in 2\mathcal O$ for every $i$, then $12\mid D$. Indeed
\[
 -2\sum_i b_i Q(u_i)
 =\operatorname{Tr}_C(1\otimes24H)
 =\sum_{m\le0} (24m-1)\dim(I_{1/16})_{1/16-m}\dim R_m
 \equiv -s\pmod{24}.
\]
The right hand side is an integer. This also explains a limit of varying (2). The summed quadratic form is independent of the decomposition, so assuming its integrality directly is equivalent to assuming the required parity of $s$.

An independent sufficient test for the first hypothesis on $Q$ is integrality of the eigenvalues of each $E(t(u_i))$ on $R_m$ for $m\le0$. Their square roots are integral, hence so are the characteristic coefficients of $T_{u_i}$. This needs only spectra on finitely many grades, with no common lattice stable under all modes. For the stronger conclusion under the same eigenvalue test, it suffices that for each $i$ some orthogonal transformation of $C$ with square $-1$ commute with $T_{u_i}$. For instance one can use an automorphism fixing $e,\psi\otimes u_i$ and squaring to $\tau_e$. Indeed $T_{u_i}$ is self-adjoint by compressing $o(\psi\otimes u_i)$ separately to every joint Ising energy block. Each generalized eigenspace is nondegenerate and preserved by the orthogonal transformation, so it has even dimension. The characteristic polynomial is a square with integral monic square root. The root has vanishing second-highest coefficient by tracelessness in characteristic zero. Squaring shows $Q(u_i)\in2\mathcal O$.

A variant requires just one $u\in P$. If all eigenvalues of $E(t(u))$ on the contributing $R_m$ are integral and reduce to the same nonzero residue, then all eigenvalues of $T_u$ reduce to a single nonzero square root in characteristic two. Tracelessness implies $2\mid s$. With the same orthogonal symmetry one may halve each eigenvalue multiplicity before taking the trace, giving $4\mid s$. For example, if $u=\sqrt{24}G$ for a supercurrent whose stress tensor is a partial summand $t$ of $\omega-e$, the condition holds whenever the complementary energy $H_U=H-(t_{(1)}^R-c_t/24)$ has eigenvalues of valuation greater than $-3$ on all contributing grades. Indeed the eigenvalues in question are $24m-1-24H_U$.

## Negative energy for a partial supercurrent

This variant uses no valuation. Assume a partial supercurrent $G\in P$ generates the $N=1$ algebra for $t$ of charge $c_t$, with mutually commuting conformal vectors $e,t,w=\omega-e-t$. Assume $G$ lies in the commutant of $w$, and on $R$ the two commuting energies $H_t=t_{(1)}^R-c_t/24$, $H_w=w_{(1)}^R-c_w/24$ are diagonalizable with real spectra bounded below. Then each joint eigenspace with **negative** $H_t$ has even dimension. Consequently the target holds for even $n$ whenever $H_w>-1/24$ on all contributing $R_m$. Indeed $H_t=m-1/24-H_w<0$ there. For instance, this last bound on $H_w$ holds for $c_w<1$ and nonnegative $w$-weights.

To see this, group $e+t$ into one variable $\tau$ and $w$ into another $z$. The primary $\psi\otimes G$ has joint weights $(2,0)$, also in the bracket convention. Its normalized joint trace is
\[
 F(\tau,z)=\eta(\tau)\sum_{a,b} A_{a,b}\exp(2\pi i(a\tau+bz)),
 \qquad A_{a,b}=\operatorname{Tr}_{R[H_t=a,H_w=b]}G_0.
\]
The trace vanishes on the other two sectors by the same interchange. Since $a+b=m-1/24$ and both are bounded below, the absolute value of the coefficient is bounded by $\sqrt{|a|}$ times the dimension of that joint space. Thus the series converges normally on compact subsets by comparison with the ordinary character of $V$ at a smaller positive imaginary part, absorbing a polynomial factor in total weight. This verifies the analytic hypothesis of [Krauel–Miyamoto, Theorem 1](https://arxiv.org/pdf/1501.00124#page=4), which gives
\[
 F(-1/\tau,-1/z)=\tau^2 F(\tau,z).
\]
The last clause of that theorem supplies convergence for the descendants from convergence for the joint primary itself. The factor $\eta$ comes from the free fermion trace. The zero mode of $G$ preserves the two energies because it has degree zero for $t$ and commutes with $w$.

Define $B=(F(\tau,z)-\overline{F(-\bar\tau,-\bar z)})/(2i\eta(\tau))$. Since $G_0^2=H_t$, this is the series with coefficients $\operatorname{Im}A_{a,b}$ supported on $a<0$. The modular identity and the eta transformation give
\[
 |B(\tau,z)|=|\tau|^{-3/2}|B(-1/\tau,-1/z)|.
\]
For fixed $z$ and $\tau=x+iy$ with $y\ge1$, the factor on the right involving $B$ is uniformly bounded in $x,y$. Indeed $0<\operatorname{Im}(-1/\tau)\le1$, and the absolute series at $i,-1/z$ dominates all terms because $a<0$. It follows that $B(x+iy,z)=O_z(y^{-3/2})$ uniformly in $x$. Average against $\exp(-2\pi i a x)$ over $[-L,L]$ and let $L\to\infty$. Absolute convergence permits termwise averaging and gives
\[
 e^{-2\pi ay}\left|\sum_b\operatorname{Im}A_{a,b}\exp(2\pi i b z)\right|
 \le C_z y^{-3/2}.
\]
Letting $y\to\infty$ kills the inner sum for every $a<0$. For fixed $a$ the $b$-frequencies differ by integers, so each coefficient vanishes. The two nonzero eigenvalues of $G_0$ have equal multiplicities on those spaces. The argument allows irrational joint energies. It does not force equal multiplicities at positive $H_t$, and at zero energy invertibility fails.

## Application to a superconformal minimal subalgebra

Suppose $W$ contains a simple $N=1$ minimal superalgebra $\mathcal M(p,q)$ with coprime odd $3\le p<q$, with its own stress tensor $t$ and supercurrent $G\in P$. The inclusion respects parity and weights, and $\omega-e-t$ commutes with this subalgebra. No condition on the remainder of $W$ is needed. Then
\[
 6\mid D.
\]
In particular this covers the tricritical Ising superalgebra $\mathcal M(3,5)$. With three mutually supercommuting such subalgebras, allowing different parameters, one has $12\mid D$.

For the proof, let $c_t=3/2-3(q-p)^2/(pq)$. The spectrum of $G_0^2=t_{(1)}^R-c_t/24$ lies in
\[
 \left\{\frac{(qr-ps)^2}{8pq}+j:
 1\le r<p,\quad 1\le s<q,\quad r+s\text{ odd},\quad j\in\mathbb Z_{\ge0}\right\}.
\]
Here is a check of the restriction to $R$, which need not have an internal parity grading. The [twisted Zhu calculation of Blondeau-Fournier, Mathieu, Ridout and Wood, Theorems 4.11–4.12](https://arxiv.org/pdf/1606.04187#page=28) gives precisely the Ramond top weights $h_{r,s}$ with $h_{r,s}-c_t/24=(qr-ps)^2/(8pq)$. One can double an ungraded twisted module by its parity conjugate and use the swap as grading operator, which leaves the set of energy eigenvalues unchanged. Filter this doubled module by the submodules for the minimal algebra generated in successive ambient grades $m$. In each successive quotient the new generators are killed by all positive Ramond modes, since those lower $m$ by positive integers. Hence their finite-dimensional space is a twisted Zhu module and has the indicated top eigenvalues. Negative modes raise the partial energy by positive integers. The filtration has finitely many contributing steps in any fixed ambient grade, proving the spectral statement without a finiteness assumption on the multiplicity of a minimal-model module in the full restriction.

For odd $p,q$ the integer $qr-ps$ is odd. Thus $8pqG_0^2$ has odd integer eigenvalues on all $R_m$. Apply the single-field criterion with $u=\sqrt{8pq}G$. Each eigenvalue of $T_u$ is an algebraic integer whose square is odd, so it reduces to one above two. This proves $2\mid s$. For $p=3,q=5$, the two shifts modulo integers come from $1/120$ and $49/120$.

With three mutually supercommuting copies, fix one grade $R_m$. Their three zero modes are invertible, self-adjoint and pairwise anticommuting by the twisted anticommutator formula. Their squares commute with all three. Multiply each by a polynomial inverse square root of its square to obtain three self-adjoint anticommuting involutions $P_1,P_2,P_3$. The polynomial exists over $\mathbb C$ by taking a finite Taylor expansion at each nonzero eigenvalue and using the Chinese remainder theorem for the primary factors of the minimal polynomial. The two eigenspaces of $P_1$ are nondegenerate and exchanged by $P_2$. On the first, $P_2P_3$ is invertible and skew-adjoint, giving a nondegenerate alternating form. Thus each eigenspace has even dimension and $4\mid\dim R_m$. This last argument works for any three such supercurrents with invertible Ramond zero modes on the contributing grades.

## An obstruction from several Miyamoto involutions

The following test uses the original VOA alone. In this section only, let $A\subset\operatorname{Aut}(V)$ denote an elementary abelian group of rank $r$ and write it additively. Let $S\subset A$ consist of labels realized by Ising involutions $a=\tau_{e_a}$, with $L(1)e_a=0$. We require no relation between the different Ising vectors beyond the specified group action on $V$. For $S\ne\varnothing$ write $d=D/3$, and let $s(a)$ denote the negative multiplicity of $a$ on $V_n$. Then
\[
 s(a)\equiv d\pmod8\qquad(a\in S).
\]
If a label is zero, $24\mid D$ follows at once.

Choose coordinates $a_i$ on $A$. Suppose some subset $J\subset S$ has odd cardinality and satisfies, over $\mathbb F_2$,
\[
 \sum_{a\in J}a_i=0\quad(1\le i\le r),\qquad
 \sum_{a\in J}a_i a_j=0\quad(1\le i<j\le r).
 \tag{3}
\]
Then $12\mid D$. The first condition alone gives $6\mid D$. In fact, list the characters of $V_n|_A$ with multiplicities as linear forms $\ell_1,\ldots,\ell_D$ via $a\mapsto(-1)^{\ell_j(a)}$. Over $\mathbb F_2$,
\[
 \sum_j\ell_j(a)=s(a)\bmod2,\qquad
 \sum_{i<j}\ell_i(a)\ell_j(a)=\binom{s(a)}2\bmod2.
\]
The functions on the left are the restrictions of the first and second Stiefel–Whitney classes to the order-two labels, with their cohomological generators suppressed. Equivalently these are just the two lowest binary digits of the negative multiplicity. They have degrees at most one and two as Boolean polynomials, with no constant terms. Summing them over $J$ gives zero by (3), using $a_i^2=a_i$. On $S$ those digits agree with the digits of $d$. Odd cardinality forces both to vanish. This proof is coordinate-independent. Equivalently (3) asks for an odd relation among the vectors $(a_i,a_i a_j)_{i,\ i<j}$. Such a relation exists exactly when no polynomial of degree at most two with zero constant term takes the constant value one on $S$, by linear duality. Annihilation also of all squarefree cubic and quartic monomials suffices for $24\mid D$, by applying the same proof to $\binom{s(a)}4\bmod2$.

For the special case $S=A\setminus\{0\}$ with $r\ge1$ there is the sharper direct count
\[
 (2^r-1)d\equiv \sum_{a\ne0}s(a)
 =2^{r-1}\big(D-\dim(V_n)^A\big)\pmod8 .
\]
Each nontrivial character is negative on precisely half of $A$. Consequently $3\cdot2^{\min(r-1,3)}\mid D$, giving twelve at rank three and twenty-four at rank at least four.

There is a stronger test when $A\subset Z(K)\cap [K,K]K^2$ for some subgroup $K\subset\operatorname{Aut}(V)$, where $K^2$ denotes the subgroup generated by squares. Each nontrivial $A$-character space of $V_n$ is a $K$-stable nondegenerate orthogonal summand. Its determinant character is trivial on $A$, yet some element of $A$ acts as $-1$ throughout that summand. Hence every such multiplicity is even. This includes the case in which chosen generators of $A$ have pairwise commuting square roots, by taking $K$ generated by those roots. For nonempty $S$, we now have $2\mid d$ and can apply the two Boolean tests to $s(a)/2\equiv d/2\bmod4$, by repeating each nontrivial character half as many times. An odd linear relation therefore gives $12\mid D$, and (3) gives $24\mid D$. In the full-label case $S=A\setminus\{0\}$ the direct count gives $3\cdot2^{\min(r,3)}\mid D$.

There is also a nonabelian version. If $\tau_e$ belongs to a commutator subgroup, its determinant on $V_n$ is one and $6\mid D$. If a subgroup $K$ containing $\tau_e$ acts with determinant one on $V_n$ and this orthogonal representation lifts to $\operatorname{Spin}(V_n)$, then $12\mid D$. Indeed the form on the negative eigenspace is nondegenerate. An orthonormal basis of that space gives one lift by its Clifford product, whose square is $(-1)^{s/2}$ for even $s$. The other lift has the same square. A group lift forces this square to be one. For example, it suffices that $K$ have no sign character and $H^2(K,\{\pm1\})=0$, since the pullback of the spin cover is then split. Neither a spin lift nor determinant one for all Miyamoto involutions is assumed in the problem.

## Averaging a primary under a finite stabilizer

Let $K$ be a finite subgroup of the stabilizer of $e$ and assume
\[
 (A_2)^K=\mathbb C(\omega-e).
 \tag{4}
\]
Write $P_V=\psi\otimes P\subset V_2$ and suppose $P_V\ne0$. No superconformal vector is required in this section. There are two consequences.

* If $V$ has a unitary structure fixing $e$ and preserved by $K$, then $24\mid D$.
* Without unitarity, for every $m$ with $R_m\ne0$, the representation $P_V$ embeds $K$-equivariantly in $\operatorname{Sym}^2 R_m$. Here $R_m$ is identified with the corresponding Ising-top space in $V$. Thus the absence of such an embedding excludes that entire grade. In particular, if the embedding fails for every $1-n\le m\le0$, then $24\mid D$.

To prove these claims let $B(v,v)\mathbf1=v_3v$ on $P_V$. This is the restriction of the normalized invariant symmetric form. It is nondegenerate. Indeed the joint space of weight two and Ising energy $1/2$ is nondegenerate by self-adjointness. Its orthogonal complement to the $L_{-1}^W$ derivatives of $B_{1/2}$ is exactly $P_V$, since $L_1^W L_{-1}^W=1$ on $B_{1/2}$ and higher positive modes vanish on $B_{3/2}$. Those derivatives form a nondegenerate subspace by the same identity. The letter $B$ for the form in this paragraph is separate from the multiplicity space in the Ising decomposition.

For $v=\psi\otimes u$ put $t_V(v)=\tfrac12\operatorname{pr}_{A_2}(v_1v)$ and let $J_m(v)$ be the compression of $o(v)$ to the Ising-top copy of $R_m$. We claim
\[
 L^W_2t_V(v)=\tfrac34 B(v,v)\mathbf1,
 \qquad J_m(v)^2=\tfrac12 E(t_V(v))|_{R_m}.
 \tag{5}
\]
Indeed, choose a nonzero normalization $\beta$ with $Y_V(v,z)|_{\rm spin}=\beta\phi(z)\otimes Y_R(u,z)$ as in the Ramond factorization, where $\phi$ is the free fermion with leading OPE coefficient one. Comparing the leading singular coefficient in the product of two such fields gives $B(v,v)=\beta^2u_{(2)}u$ as a scalar. At the double pole the Ising vacuum part gives $t_V(v)=\beta^2t(u)$. More explicitly, in the iterated product the only other term there arises from the coefficient $2e$ of degree one in the free fermion self-OPE times the leading scalar of the other field. Equality of fields on the spin module suffices since $A$ is simple and its action is faithful. The first formula follows by the primary commutator above. On the top, $J_m(v)=\pm\beta U/\sqrt2$, giving the second formula. In the absence of any spin module the claims already follow.

For any endomorphism or vector depending on $v$ write $\operatorname{Av}_K$ for the mean over $v\mapsto kv$. Pairing (4) with $L^W_2$ and using (5) gives
\[
 \operatorname{Av}_K t_V(v)=\frac{3B(v,v)}{2c_W}(\omega-e),\qquad
 \operatorname{Av}_K J_m(v)^2
 =\frac{3B(v,v)}{4c_W}(m-1/24)\,1_{R_m}.
 \tag{6}
\]
In the unitary case the conjugation preserves $P_V$, so choose a nonzero fixed vector $v$. Then $B(v,v)>0$, and all $o(kv)$ are Hermitian by the primary adjoint formula at weight two. The joint energy projections are orthogonal for the Hermitian form as well. Thus the left side of the second equality in (6) is positive semidefinite, whereas the right side is strictly negative if $R_m\ne0$ and $m\le0$. This excludes all spin contributions to $D$.

In general, compression is $K$-equivariant and self-adjoint for the bilinear form. Taking the trace of (6) and polarizing gives
\[
 \operatorname{Tr}_{R_m}J_m(v)J_m(w)
 =\frac{3\dim R_m}{4c_W}(m-1/24)B(v,w).
\]
This proves the embedding because the scalar is nonzero when $R_m\ne0$. It gives the explicit restriction $2\dim P_V\le (\dim R_m)(\dim R_m+1)$ for every such grade.

## A twined refinement for the full supercurrent

In the first theorem let $K$ be any finite group fixing $e$ and $v=\psi\otimes G$. For $m\le0$ the two eigenspaces $R_m^\pm$ of $G_0$ are isomorphic as $K$-modules. In particular the critical spin space is twice a single orthogonal $K$-representation in the representation ring. The isomorphism is a character statement and does not specify an intertwiner.

Fix $h\in K$. The trace with insertion of $h$ factors as before, since $h$ commutes with the Ising modes and acts through the multiplicity space. Put
\[
 f_h=b^{-1}\operatorname{Tr}_V h\,o(v)q^{L_0-n}
 =\eta(\tau)\sum_m a_m(h)q^{m-1/24},\qquad
 a_m(h)=\sqrt{m-1/24}\left(\operatorname{Tr}_{R_m^+}h-\operatorname{Tr}_{R_m^-}h\right).
\]
The two traces on the right are real because the eigenspaces are orthogonal representations of a finite group. Thus the coefficientwise imaginary part $g_h$ of $f_h$ is again $\eta$ times a finite sum supported on negative exponents.

For clarity, one modular transformation suffices. By [Dong–Li–Mason, Theorems 10.3 and 11.1](https://arxiv.org/pdf/q-alg/9703016#page=50), the $S$-transform of $f_h$ in weight two is proportional to a twisted trace with bounded rational exponent denominators. Hence it is invariant under $T^L$ for some positive integer $L$. It follows that $f_h$ is invariant in weight two under
\[
 \gamma=ST^{-L}S^{-1}=\begin{pmatrix}1&0\\ L&1\end{pmatrix}.
\]
Coefficientwise conjugation takes this transformation into its inverse, so $g_h$ has the same invariance. As $y\to\infty$, $\gamma(iy)$ tends to $1/L$ and the finite sum stays bounded there. The absolute eta transformation gives
\[
 |g_h(iy)|=|Liy+1|^{-2}|g_h(\gamma(iy))|
 =O(|Liy+1|^{-3/2}|\eta(iy)|)\longrightarrow0 .
\]
The first nonzero term at infinity would have order $m\le0$, so every $a_m(h)$ for $m\le0$ vanishes. Equality of characters proves the claim.

If $K$ contains $\tau_e$ and no sign character of $K$ is negative on $\tau_e$, then $4\mid s$. Indeed $\tau_e$ acts negatively on the whole critical spin space, so it acts negatively on either half. The determinant of one orthogonal half gives the assertion. This includes $\tau_e\in [K,K]K^2$.

## Detecting a partial supercurrent in a one-dimensional space

Suppose $B_{1/2}=0$ and $\dim B_{3/2}=1$. Choose a generator $u$ of $B_{3/2}$. It is primary, and $a=u_{(2)}u$ is a nonzero scalar by nondegeneracy of the pairing on $\psi\otimes B_{3/2}$ and the vacuum coefficient in the free fermion factorization. Let $t=t(u)$ and $t_{(1)}u=\lambda u$. If $\lambda\ne0$, rescaling $u$ gives a partial $N=1$ supercurrent. If $\lambda=0$, every nonnegative product $t_{(j)}t$ vanishes despite $L_2^Wt=3a/4\ne0$.

Indeed $t_{(2)}u=0$ by the absence of weight $1/2$. The identity $u_{(0)}^2=t_{(0)}$ and skew symmetry give
\[
 t_{(0)}u=2u_{(0)}t=2(-t_{(0)}u+\lambda\partial u),
 \qquad t_{(0)}u=(2\lambda/3)\partial u .
\]
The commutator with $u_{(0)}$ gives
\[
 t_{(1)}t=(4\lambda/3)t,\qquad t_{(3)}t=\lambda a/2 .
\]
Skew symmetry gives $t_{(2)}t=0$ and $t_{(0)}t=\tfrac12\partial(t_{(1)}t)$. If $\lambda\ne0$, rescale $u$ to make $\lambda=3/2$, recomputing $t$ and $a$ after rescaling. These products are exactly the super-Virasoro OPE with charge $3a/2$. Moreover $\omega-e-t$ commutes with $u$ and $t$ by the displayed OPE and the primary commutator.

For a unitary $V$ with conjugation fixing $e$, the zero case is impossible. Choose $\psi\otimes u$ fixed by conjugation. Then the projection $t_V(\psi\otimes u)$ defined in (5) is a nonzero real quasiprimary of weight two, since $L_2^Wt_V\ne0$. Its third self-product is its positive squared norm. This contradicts the zero case because $t_V$ is a nonzero scalar multiple of $t$ by the tensor product on the first two sectors. The existence of such a unitary structure is an extra hypothesis. Even when $\lambda\ne0$, the argument does not bound the complementary energy or ensure the minimal-model hypothesis.
