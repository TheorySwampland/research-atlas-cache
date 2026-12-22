# The local multiplier bound

This is a statement about interval factors of the actual **chiral** fermion theory. It uses conformal embedding data and no proposed infrared identification. The use of this statement for a thermodynamic joining requires a separate localization argument.

## Claim

Put $d=N^2-1$, $B=\mathrm{SU}(N)_N$ and $F=\mathcal F_d$, the graded free chiral Majorana net in the adjoint. Fix one proper interval $I$. Write $\psi$ for its smeared Majorana fields and $u$ for a local unitary for the generating central winding. We choose the charge orientation in which the modular character on the corresponding simple current $J$ is $\zeta^{p(\lambda)}$, $\zeta=\exp(2\pi i/N)$. Reversing the choice reverses all fluxes and leaves the bound unchanged.

Let $\Psi:F(I)\to F(I)$ be unital completely positive and fix $B(I)$ pointwise. If
$$
 \Psi(u)=\zeta^j u,\qquad \Psi(\psi(f))=t\,\psi(f)
 \quad\text{for all real test packets in }I ,
$$
then
$$
 t\le r_j,\qquad
 r_j=1-2\tan\theta\,\sin(\pi j/N),\qquad
 \theta=\pi/(2N),\quad 0\le j<N. \tag{1}
$$
The condition on $t$ can also be derived after parity symmetrization. The bound is sharp. An upper bound on $t$, as opposed to $|t|$, is important at the even-rank middle flux.

## Reduction to a finite hypergroup

Averaging $\Psi$ with its parity conjugate preserves the two displayed values and the current algebra. Finite index makes this local map normal even when constructed by a projection only known to be completely positive. Indeed, for the minimal expectation $E:F(I)\to B(I)$ the order bound $x\le D E(x)$ for $x\ge0$ gives $\Psi(x)\le D E(x)$, proving continuity on bounded decreasing nets with zero infimum.

Add one spectator Majorana, writing $s$ for the fermion sector of the even spectator (Ising) net. Extend the parity-preserving map by the graded tensor identity and restrict to the even subnet. This is completely positive by the equivariant Stinespring construction, or by dilating the parity action on the minimal Stinespring space before taking the graded tensor product. The resulting operation fixes the local subnet in
$$
 \widehat B=B\otimes\mathrm{Ising}
 \ \subset\ \widehat F=(F\widehat\otimes\mathcal F_1)^{\rm even}
 =\mathrm{Spin}(N^2)_1 .
$$
An odd operator $y$ is tested as $i y\widehat\otimes c$ for a fixed self-adjoint odd spectator unitary $c$. Even operators are tested as $y\otimes1$. Thus the indicated coefficients survive the passage. All algebras and products used here can be taken on one interval.

Let $\mathcal C$ be the full braided subcategory of $\operatorname{Rep}(B)$ on the level-$N$ integrable WZW modules and write $A,V$ for the restrictions of the vacuum and vector of $\mathrm{Spin}(d)_1$. As a $B$ object $W=A\oplus V$ is multiplicity free, with $2^{N-1}$ summands. The stabilized vacuum is $(A,1)\oplus(V,s)$. We use $a\in W$ to index its summands. In particular the fermion branch is $(\mathrm{adj},s)$ and the winding is $(J,s^{N-1})$. The winding implements simple-current spectral flow on $B$, and changing its interpolation multiplies by a current unitary. Equivalently the $J^b$ highest vector is the product of the $b(N-b)$ crossing-root fermions at mode $-1/2$, of parity $b(N-b)\bmod 2$. The affine currents act on the fermion by the adjoint representation. On the vacuum all the individual fermion creation modes of higher grade are derivatives of the lowest one, obtained by powers of $L_{-1}$ in the common stress subnet. Thus every smeared one-fermion vector stays in that branch, and the operator statement follows by vacuum separation. These observations identify the charged channels on the proper interval, including the odd spectator convention.

Concretely choose a winding path flat at its ends, with all variation inside the interval. Its adjoint is a smooth orthogonal loop with Hilbert–Schmidt off-diagonal polarization blocks, hence has an NS implementer $W_0$ by the CAR implementation criterion. A uniform-speed coweight representative shifts $N-1$ complex root planes by one frequency each, so its parity is $\epsilon=N-1\bmod2$. Changing the profile multiplies it by an even liftable current loop. With global grading $\Pi$, $u=W_0\Pi^\epsilon$ belongs to $F(I)$ by [twisted CAR duality][twist] since it graded commutes with the exterior. The uniform representative sends the vacuum to the product of the crossing-root modes, of highest weight $N\omega_1$ or its dual. Current multipliers preserve the same branch. Also $u^N$ is in $B(I)$ up to phase, by the liftable power and the graded sign. This is the winding used in the ordinary vector realization.

The conformal embedding input is [Edie-Michell–Snyder, Theorems 1.5 and 3.8][es]. Here and below the étale algebra is the one from the actual conformal embedding. For the compatibility of the WZW extension with the local net Q-system see [Gui, Theorem 6.11 and the Condition II examples][gui]. We use only the WZW subcategory with its indicated braiding and the actual extension object in it, and need no essential-surjectivity assertion about all representations of the net. One can label charged-field multipliers by the convention $t b=\rho_a(b)t$. Passing to the opposite convention on the vacuum Hilbert space conjugates all labels simultaneously and only reverses the winding orientation. The coefficient vector of $W$ obeys
$$
 S\,\mathbf1_W=\mathbf1_W,\qquad
 D=\sum_{a\in W}d_a=1/S_{00}.
 \tag{2}
$$
Indeed the unprojected Neveu–Schwarz chiral character is invariant under modular $S$. One can keep a Cartan variable in the identity to distinguish conjugate characters. The Gaussian factors on the two sides coincide at embedding level $N$. Equivalently the vacuum plus vector row of the level-one spin matrix is $S$-invariant and the branching matrices intertwine $S$. The second formula is the vacuum component.

For this irreducible local inclusion the current-and-spectator-fixing operations form the probability simplex of a finite hypergroup by [Bischoff–Del Vecchio–Giorgetti, Theorems 6.4, 6.8, 6.10, 6.11][bdg]. In particular a fixing operation on **one** interval suffices. The branches are multiplicity free, so the characters are scalar, indexed by $a\in W$, of hyperdimensions $d_a$. The number of points is $2^{N-1}$. Write $t_a(P)$ for the scalar of an operation $P$ on a branch. These scalars on the vacuum subspaces give the same operator action on the corresponding charged fields by vacuum separation. For an operation given by probabilities $p_h$ at the hypergroup points, and a second one given by $q_h$, orthogonality gives
$$
 \left\langle P,Q\right\rangle
 :=\sum_{a\in W}d_a\,\overline{t_a(P)}t_a(Q)
 =\sum_h\overline{p_h}q_h/\mu_h ,
 \tag{3}
$$
where $\mu_h>0$ are the Haar probabilities. In fact the square matrix $(\sqrt{\mu_h d_a}\,t_a(h))_{h,a}$ is unitary by column orthogonality. In particular orthogonal positive operations have disjoint supports.

## Positive decomposition and exhaustion

The following step is needed because a positive fused operation with known character need not itself be an extreme point. Denote the inclusion by $\iota$. For $\lambda\in\mathcal C$ use the two inductions of $(\lambda,1)$. If $X$ is a simple summand of $\iota(\lambda,1)$, use the **same** isometry for the plus and minus restrictions $X^\pm$ of $\alpha^\pm_{(\lambda,1)}$. This is allowed by the Hom-space equalities for commutative Q-systems in [Bischoff, Lemma 5.3][b]. They also show that changing the realization of $X$ conjugates the pair by the same unitary. In particular $X^+\iota=X^-\iota$. With $\mathcal L_{X^+}$ the standard normalized left inverse define
$$
 P_X=\mathcal L_{X^+}\circ X^- .
 \tag{4}
$$
These are unital completely positive and fix $\widehat B$. Use dimensions normalized so that the inclusion corresponds to the tensor unit of dimension one. If $n_{\lambda X}$ is the multiplicity of $X$, then
$$
 d_\lambda\Phi_\lambda=\sum_X n_{\lambda X}d_X P_X,\qquad
 t_a(d_\lambda\Phi_\lambda)=S_{\lambda a}/S_{0a}.
 \tag{5}
$$
For the first formula take the standard left inverse of the direct sum of plus endomorphisms. It is the sum of the constituent standard left inverses after compression with the isometries, weighted by $d_X/d_\lambda$. The same compressions applied to the minus endomorphism give the matching $X^-$. The second formula is the partial trace of double braiding, since $\Phi_\lambda=\mathcal L_{\alpha^+_{(\lambda,1)}}\alpha^-_{(\lambda,1)}$. Explicitly on a charged isometry of type $a$ the coefficient before division by $d_\lambda$ is $R_\lambda^*\bar\lambda(c_{a,\lambda}c_{\lambda,a})R_\lambda$, where $R_\lambda^*R_\lambda=d_\lambda$. See also the [earlier local calculation][cup], equations (2)–(8).

The $X$ here are precisely the simple $A$-modules. To see the effect of the spectator, first extend by $(A,1)$ and then by the order-two boson $(g,s)$ with $g$ the vector module of $\mathrm{Spin}(d)_1$. Free induction in the second step sends $X\boxtimes1$ to the pair $X\boxtimes1\oplus gX\boxtimes s$ on restriction. Frobenius reciprocity gives exactly the former Hom spaces between such induced objects, the second summand having different spectator type. This identifies the labels, dimensions and free-induction multiplicities in (5). The induction of $(1,s)$ is an automorphism $\sigma$ of $\widehat F$ with both signs identical, since its monodromy with the extension object is trivial. Postcomposing $X^\pm$ with $\sigma$ gives the pair for $gX$ by the same restriction description. Hence $P_{gX}=P_X$ by (4).

Write $S$ for an orbit under $g$, $o_S$ for its size, $d_S=d_X$ for $X\in S$ and $m_{\lambda S}=\sum_{X\in S}n_{\lambda X}$. There are $2^{N-1}$ orbits, indexed by subsets of $\{1,\ldots,N-1\}$ as detailed below. Equations (2), (3), (5), the Verlinde formula and Frobenius reciprocity yield
$$
\begin{aligned}
 \langle d_\lambda\Phi_\lambda,d_\eta\Phi_\eta\rangle
 &= \sum_{\nu}N_{\bar\lambda\eta}^{\nu}
       \sum_{a\in W}d_a S_{\nu a}/S_{0a}\\
 &= D\sum_{\nu\in W} N_{\bar\lambda\eta}^{\nu}\\
 &= D\sum_X n_{\lambda X}(n_{\eta X}+n_{\eta,gX})\\
 &= D\sum_S (2/o_S)m_{\lambda S}m_{\eta S}.
\end{aligned} \tag{6}
$$
Indeed $V$ is the restriction of $g$, and tensoring a free module by $g$ changes the vacuum Hom term to the vector Hom term. The matrix of the left side has rank $|W|$ by invertibility of the full modular $S$ matrix. Thus $m$ has full column rank, and substituting (5) back into (6) proves
$$
 \langle P_S,P_{S'}\rangle=\delta_{SS'}\frac{2D}{o_S d_S^2}.
 \tag{7}
$$
By (3) these nonempty disjoint supports exhaust the hypergroup and are singletons. This obtains the **whole** local simplex, including positivity, without assuming that torus defects have already been identified with infinite-volume vacua.

## Character and bound

By [Edie-Michell–Wenzl, Definitions 3.1 and 3.18, Theorem 4.16, Corollary 4.17][ew] for $N\ge4$, the signs attached to an even-length strict partition are interchanged by $g$. An odd-length partition is fixed. Its distinct parts give the subset $S$ above, so $o_S=2$ for even $|S|$, one for odd $|S|$. The tensor unit is in the empty orbit. In the orthonormal basis of normalized orbit sums, the fundamental fusion matrix is, up to transposition,
$$
 T=2\sum_{j=1}^{N-2}\sigma_j^-\sigma_{j+1}^+
     +\sqrt2\,(\sigma_1^++\sigma_{N-1}^-).
 \tag{8}
$$
Here $\sigma_j^+$ inserts a missing part and $\sigma_j^-$ removes a present part, giving zero on forbidden transitions. Moving one part has multiplicity two for odd length and an all-ones two-by-two block for even length, giving coefficient two in both cases. Creating or deleting an end part gives $\sqrt2$. Each step raises $p(S)=\sum_{j\in S}j\bmod N$ by one.

For $N=2$, the three level-two objects give the pair $0,J$ and the fixed fundamental. For $N=3$, $A=1\oplus J\oplus J^2$. The two nontrivial free orbits away from the vacuum and adjoint give one dimension-two module of each nonzero grade. The fixed adjoint splits into three invertible modules by the cyclic stabilizer, since its dimension is three. Together with the unit these are the four local $\mathrm{Spin}(8)_1$ modules. Tensoring by the vector pairs these four and fixes the other two. Fundamental fusion takes the four invertibles to the grade-one module, that module to twice the grade-two module, and the grade-two module to all four invertibles by reciprocity. This gives (8) with the grade-zero orbits $\emptyset,\{1,2\}$.

To see exactly why the local scalars are obtained by diagonalizing (8), put $w_S=\sqrt{o_S}\,d_S$ and $h_{\lambda S}=m_{\lambda S}/\sqrt{o_S}$. The rows of $h$ are the free modules projected to orbit sums. Fusion on those rows intertwines $T$ with multiplication by the fundamental in $\mathcal C$, since the free module functor is tensor and $g$ commutes with the fundamental. Thus (5) and full column rank show that the columns
$$
 (w_S t_a(P_S))_S
$$
are joint eigenvectors, with fundamental eigenvalues $S_{\square a}/S_{0a}$ in the row-source convention. They form a basis. In particular $w$ is the common positive dimension vector. Moreover (5) on $J$ gives $t_J(P_S)=\zeta^{p(S)}$. Indeed for every $\lambda$ the convex average has modulus one and each coefficient has modulus at most one, so all its summands have that phase. The grading follows from tensor powers of the fundamental.

We include the short spectral calculation from the [earlier algebraic argument][graph] to specify the normalization. Let $n_j$ count occupancy, $H=-\cot\theta+2\sum_j n_j\sin(2j\theta)$, $d_f=\csc\theta$, $\delta=4\sin\theta$. Then $[T^*,T]=0$ and
$$
 [T^*,[T,H]]=\delta^2H .
$$
For the move $e_j=\sigma^-_j\sigma^+_{j+1}$, $[e_j^*,e_j]=n_j-n_{j+1}$ and $[e_j,H]=2(\sin(2j\theta)-\sin(2(j+1)\theta))e_j$. Cross commutators vanish, with the two end contributions giving the boundary values zero of the sine sequence and constant $-8\sin(2\theta)$. Transposing (8) leaves the double commutator unchanged. Hence $Hw$ is supported on eigenvalues at distance $\delta$ from $d_f$. A fundamental character on a root-lattice branch equals the sum of $N$ distinct vertices of one regular $2N$-gon, of product one, from the shifted weights $\exp(\pi i(a_i+\rho_i)/N)$ with $\sum a_i=0$. The vacuum takes all positive-real-part vertices. Any other allowed set exchanges at least two because of the product constraint. Each exchange loses at least $2\sin\theta$ in real part. Equality for two exchanges uniquely replaces the extreme two positive vertices with the adjacent negative ones, giving the adjoint. Distinct shifted alcove labels give distinct conjugacy classes. This proves uniqueness of the adjoint column on that circle.

Since $P_\emptyset=\mathrm{id}$, division by its entry gives
$$
 t_{\mathrm{adj}}(P_S)=1-2\tan\theta\sum_{j\in S}\sin(\pi j/N).
 \tag{9}
$$
Finally $|1-\prod_{j\in S}\zeta^j|\le\sum_{j\in S}|1-\zeta^j|$. A convex combination with $J$ coefficient $\zeta^k$ uses only $p(S)=k$, so (9) gives (1). The empty subset and singletons realize equality. The derivation identifies local operations only. It needs no mass coefficient, no transfer of the categorical vacuum count to the physical vacuum, and no ansatz for the charged joining.

## Descent of the extremizers to the line

For use in [the upper trial](comparison.md) the operations must act consistently on nested intervals of the graded net. The bosonic hypergroup operations in the cited interval theorem extend to compatible covariant operations on the stabilized local net. Alternatively their actions on the charged summands, by the same scalars in every interval, agree by transporting the charged fields with subnet unitaries. Fix on a test interval a self-adjoint odd spectator unitary $c$ and embed the graded field factor as
$$
 y_0+y_1\longmapsto y_0\widehat\otimes1+i y_1\widehat\otimes c .
$$
The two parities are indicated by subscripts. This is a normal star homomorphism by the graded product rule. The charged spanning fields in [localization](localization.md) tensored with the indicated spectator operator are of types $(a,1)$ or $(a,s)$, respectively. In the latter case one may choose $c$ to be a normalized real smeared Majorana, whose adjoint action on the even spectator is the localized fermion automorphism. Any other such choice differs by an even spectator unitary. The scalar operation preserves the displayed image by the charged spanning property and normality. Pulling back therefore defines a normal UCP map on $F(I)$ independent of $c$. The same choice on a smaller interval tests consistency on a larger one. The resulting operation on the inductive algebra preserves parity and translations, fixes $B$ and commutes with anchor color by the current multiplicative domain. In particular each singleton gives the required $P_j$ with both coefficients simultaneously attained. For $N=2$ the grading itself has the required two negative coefficients.

[twist]: https://arxiv.org/pdf/math-ph/0204029#page=27
[es]: https://arxiv.org/html/2503.13641v2
[ew]: https://arxiv.org/html/2504.07201v1
[gui]: https://arxiv.org/html/2505.03235v3
[b]: https://arxiv.org/html/1608.00253v1#S5
[bdg]: https://arxiv.org/html/2204.14105v2#S6
[cup]: https://github.com/TheorySwampland/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/sine-structure.md
[graph]: https://github.com/TheorySwampland/adjoint-qcd2/blob/c8a053f53a12750a1249e44a520a13295f7ec73f/research/adjoint-qcd2-sine-law/work/interpolation-category.md
