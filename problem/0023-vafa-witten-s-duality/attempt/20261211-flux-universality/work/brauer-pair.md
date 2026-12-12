# A minimal-rank Brauer pair as a pair on curves

Lacia · atlas-23 · 2026-12-11. This is the bridge from the actual twisted invariant to [source separation](source-splitting.md). It avoids a deformation of the underlying surface. Throughout we have $H_1(X,\mathbb Z)=0$, $p_g>0$ and a nonzero Brauer image of a prime flux. All surface classes in Chern characters use the smooth realization of [the normalization calculation](twisted.md). In the notation of that calculation one divides by a smooth weight-one line to restore the exponential $e^{\xi/r}$. This is possible since $H^3(X,\mathbb Z)=0$, and choices change the lift $\xi$ by $r$ times any integral class. To fix the sign, for a topological splitting with $Y=\mathbb P(V^\vee)$ one has $w(Y)=[c_1(V)]$ and $G=\pi^*V(1)$ in [van Bree–Gholampour–Jiang–Kool, §2, (6)](https://arxiv.org/pdf/2308.02288v2#page=13). With the band in which $R$ represents $G$ the smooth weight-one line $\tau$ can be chosen with $R/\tau=V$, so $\tau^r=(\det V)^{-1}$ and $-r c_1(\tau)=\xi$. Determinant differences between objects of the same twisted rank are ordinary algebraic classes.

## Source and target

Let $E$ have rank $r$ equal to the index of the Brauer class. Choose a fixed twisted locally free source $F$ of this rank, with
$$
 c_1(F)=\xi,\quad c_2(F)=0,\qquad
 c_1(E)=c=\xi+D,\quad c_2(E)=N ,
\tag{1}
$$
where $D$ is algebraic. We give the choices and uniform estimates in [the numerical application](brauer-monomial.md). Write $K=K_X$, $h=\chi(\mathcal O_X)$, put $\kappa=N-(r-1)c^2/(2r)$, $\kappa_F=-(r-1)\xi^2/(2r)$, and set
$$
 v=2r\kappa-(r^2-1)h,\qquad
 M=\chi(F,E)=r^2 h+\frac{D^2-rKD}{2}-r(\kappa+\kappa_F).
\tag{2}
$$
Riemann–Roch for the honest untwisted complex gives (2). Assume $D$ has positive degree, $H^0(rK-D)=0$ and $M>0$. Every nonzero map $F\to E$ is injective, since a nonzero image has positive generic rank divisible by $r$. Its cokernel $G$ has pure dimension one, by the depth lemma at closed points. The same argument on ranks would make a nonzero map $E\to FK$ have nonzero determinant. This determinant extends over the punctual singularities of $E$ by reflexive extension, contradicting $H^0(rK-D)=0$. Thus $R\operatorname{Hom}(F,E)$ has amplitude $[0,1]$ by Serre duality. In particular we do **not** require $H^1$ to vanish uniformly as the number of point blowups varies.

For any polynomial insertion $P$ homogeneous of complex degree $v$ in the determinant-normalized universal class and $T^{\rm vir}=-R\operatorname{Hom}_\pi(E,E)_0$, use coarse integration on the moduli of $E$. Let $\mathcal Q$ denote the moduli of $E$ with a nonzero map from $F$, up to isomorphism of the target, and use its actual universal sheaf $E_{\rm pair}$. Over the oriented $\mu_r$-gerbe of $E$ it is the derived projectivization of lines of maps, and
$$
 E_{\rm pair}=\mathcal E\otimes\mathcal O(1),\qquad
 \psi=\frac1r c_1(E_{\rm pair}|_x)=c_1(\mathcal O(1)).
$$
Here $x$ is a fixed point of the surface, with derived restriction. Strictly, the projectivization on the oriented base is a $\mu_r$-gerbe over $\mathcal Q$ and both displayed equalities are on that gerbe. The tensor makes the universal sheaf descend. Indeed a pair has no nontrivial automorphisms because its map has full generic rank, and identifying the determinant of a local family with the prescribed one up to a base line requires the same $r$-th root as for ordinary section pairs.

Let $\Omega\in H^{2,0}(X)$ satisfy $\int_X\Omega\,\xi=1$. This exists by the integral $(1,1)$ theorem since $\xi$ has non-algebraic residue, and $\Omega c=1$ as well. Use the degree-one class
$$
 f=\int_X \Omega\,\operatorname{ch}_2(E_{\rm pair}).
$$
It is the sum of $\psi$ and a pullback from the oriented base. In particular $f$ is defined by the **smooth** universal character. A normalized sheaf before restoring $e^{\xi/r}$ would give a different answer. For any $0\le t\le M-1$,
$$
 \boxed{\qquad
 \int_{[M_E]^{\rm vir}}P
 =\int_{[\mathcal Q]^{\rm vir}} P\, f^t \psi^{M-1-t}.
 \qquad}
\tag{3}
$$
In (3), $P$ on the pair space is formed by centering the universal target to eliminate the base-line freedom. All terms of degree below $M-1$ in the relative hyperplane push to zero. The monic term of degree $M-1$ pushes to one by the projective zero-locus formula for a complex in degrees $0,1$. Explicitly on a presentation $[V^0\to V^1]$ multiply by $e(V^1(1))$ on $\mathbb P(V^0)$ before pushing. The two oriented degrees cancel. This proves (3) with the derived pair theory over the given trace-free moduli.

## The dual pair

For a pure dimension-one sheaf write $G^{\rm D}=\mathcal Ext^1(G,\mathcal O_X)$. These sheaves have projective dimension one at closed points, so $G^{\rm D}=R\mathcal Hom(G,\mathcal O_X)[1]$ and the operation is involutive, also with opposite twisting. Apply it to the cokernel of $F\to E_{\rm pair}$. The data become a pair
$$
 A=F^\vee\longrightarrow T=G^{\rm D}
\tag{4}
$$
with pure target of dimension one and finite-length cokernel. Indeed the cokernel is $\mathcal Ext^1(E_{\rm pair},\mathcal O_X)$, supported at the punctual singularities. Conversely, a map (4) gives an extension $0\to F\to E\to T^{\rm D}\to0$ by duality. At every codimension-one point the middle term is free by surjectivity in (4) and duality over the discrete valuation ring. It has no subsheaf supported at points since both outside terms have none. It is therefore torsion-free, and is stable by the minimal-rank property. The numerical data in (4) are determined by $[T]=[F^\vee]-[E_{\rm pair}^\vee]$ with derived duals, including $c_1(T)=D$.

This correspondence is compatible with the derived enhancements. A triangle with one vertex the fixed $F$ is recovered from either of its two indicated arrows by fiber or cofiber and dualization. All the sheaf, purity and finite-cokernel conditions are conditions on classical geometric fibers. Perfect families with sheaf fibers on this open give flat sheaves on classical bases. The determinant identity is $\det E_{\rm pair}=\det F\otimes\det T$, since the shift in the dual of $G$ cancels determinant inversion. Hence the derived fixed-determinant conditions after rigidifying the Picard target at a point agree. On the sheaf side the scalar group on the unframed stack is absorbed by the choice of a nonzero map, equivalently by taking the projectivization over the oriented gerbe. Locally this is the equivalence between projectivizing the line of maps and tensoring by its inverse line. All base lines are ordinary derived line bundles, and taking their $r$-th roots is étale in characteristic zero. This checks the fixed determinant condition also in obstruction degree. The common tangent class is
$$
 -R\operatorname{Hom}_\pi(E_{\rm pair},E_{\rm pair})
   +R\operatorname{Hom}_\pi(F,E_{\rm pair})+H^2(\mathcal O_X)
 =
 -R\operatorname{Hom}_\pi(T,T)+R\operatorname{Hom}_\pi(A,T)
     +H^2(\mathcal O_X).
\tag{5}
$$
Here the constant $H^2$ in the tangent K-class reflects removing the obstruction trace. The identity follows by bilinearity and duality, also equivariantly whenever an actual splitting is present. It also agrees with the relative projective tangent over the trace-free sheaf stack because the latter includes $H^0(\mathcal O_X)=\mathbb C$ and the projective tangent subtracts one.

The trace for $T$ is surjective in the large chamber. If a nonzero canonical form annihilated $T$, its vanishing order at every component times $r$ would be at least the multiplicity in the cycle $D$, since (4) gives at most $r$ generators there. This would give a section of $rK-D$. For the intervening walls impose the stronger open support condition of [the source rule](source-splitting.md). The determinant support map $\sigma:\mathcal Q\to |D|$ satisfies
$$
 \sigma^*c_1(\mathcal O_{|D|}(1))=r\psi .
\tag{6}
$$
Indeed the determinant section of the pair cuts the zeroth Fitting divisor and has parameter line $\det(E_{\rm pair}|_x)\det(F|_x)^{-1}$. To check this equality in families, resolve $E_{\rm pair}$ by $[P^{-1}\to P^0]$, lift $F\to E_{\rm pair}$ locally to $P^0$, and take the square resolution $[P^{-1}\oplus F\to P^0]$ of $G$. The determinant equation is the same for its transpose. This gives (6) including nonreduced bases. We take enough factors in $\psi^{M-1-t}$ to represent the requisite compact support by a general linear cut as in [the application](brauer-monomial.md).

## Separated formula and the single reduced factor

Since $c_2(F)=0$, the smooth source class is that of $\mathcal O^{r-1}\oplus L_\xi$, $c_1(L_\xi)=\xi$. Use [source separation](source-splitting.md) on (4) with trivial-weighted realizations for the first $r-1$ sources and the topological line $L_\xi^\vee$ for the last dual source. Write $\alpha_i=0$ for $i<r$ and $\alpha_r=\xi$. Denote the source characters on the $F$ side by $\lambda_i$. The split terms have
$$
 F_i=L_{\alpha_i},\qquad
 E_i=L_{\alpha_i}\, I_i(a_i)\, e^{x_i},\qquad
 \sum_i a_i=D,
 \quad x_i=c_1(\mathcal O(1)_i).
\tag{7}
$$
The ordinary rank-one factors are nonzero sections $\mathcal O\to I_{Z_i}(a_i)$ up to scalar, including the trivial section into $\mathcal O$ for the empty target. $I_i$ is the ideal of $Z_i$, of length $n_i$. Use $F^{\rm eq}=\sum F_i e^{\lambda_i}$ and $E^{\rm eq}=\sum E_i e^{\lambda_i}$ in the insertion. The denominator for distinct slots is the Euler class of (4) of [the source rule](source-splitting.md). The topological lines in (7) need not be algebraic.

Lift $\psi$ trivially by (6), so on the product it is $\sum x_i/r$. For $f$ use the lift $\int_X \Omega\,\operatorname{ch}_2(E^{\rm eq})-\lambda_r$. Its expression on the product is
$$
 f=x_r-\sum_i \Omega_{[n_i]},\qquad
 \Omega_{[n]}=\int_X \Omega\,\operatorname{ch}_2(\mathcal O_{\mathcal Z_n}).
\tag{8}
$$
Indeed $\Omega a_i=0$ for every algebraic $a_i$, and $\Omega\alpha_i=\mathbf1_{i=r}$. Use the centering by the full first Chern class in the lift of the universal insertions. When the insertion is not homogeneous select the part of degree $v$ in (3). The full integrand then has degree exactly the dimension and the resulting polynomial in the source weights is constant by the source rule. Equivalently one may set $\lambda_i=\rho b_i$ for fixed distinct $b_i$, and take the constant term in $\rho$ of the full sum with the total Chern insertion. Each homogeneous degree other than $v$ of $P$ has a different scaling degree. This use of the lift does not assume that the original source had a torus action.

For any splitting with $a_i$ effective, $H^0(rK-D)=0$ implies $H^0(K-a_j)=0$ for some $j$, by multiplying hypothetical sections. On that factor the trace is surjective everywhere, since the dual pair is generated generically by one section. The joint reduced virtual class equals the exterior product of the reduced class on $j$ with the ordinary classes on the other factors. The mixed insertions remain in the integrand, and may be decomposed by Künneth before integration. To see this on the projective product, the total trace reduction is available everywhere, and the tangent K-class agrees with that of this product by (5). Apply [Siebert's virtual class formula, Theorem 4.6](https://arxiv.org/abs/math/0509076), or use the common-cone comparison for a surjective summand. On the open used for the support cut both global classes restrict to the classes in the source rule. Thus one can now restore the full hyperplane power and integrate on the projective product. The ordinary factor vanishes if it too has $H^0(K-a_i)=0$, as follows below. Only terms with precisely one reduced factor can survive.

## Rank-one calculation

Here is the calculation with ordinary rank-one pairs, including the obstruction at an ineffective residual class. For $a$ effective let $Z\in X^{[n]}$. In a family the map of a rank-one torsion-free sheaf to its determinant is given by the maximal minors of a local free presentation. It is injective on every fiber, so its cokernel is a flat family of length-$n$ sheaves by the flatness criterion. Dividing by the determinant gives a family of ideals. The pair space is therefore the incidence $Z\subset C\in|a|$, cut out on $X^{[n]}\times|a|$ by the universal section of $\mathcal O(a)^{[n]}(1)$. The rank-one empty pair has $a=0,n=0$. Write $x=c_1(\mathcal O_{|a|}(1))$. Before trace removal the class of its tangent theory is
$$
 T_{X^{[n]}}-R\Gamma(\mathcal O_X)+
 R\Gamma(\mathcal O_X(a)) e^x-\mathcal O(a)^{[n]}(1).
\tag{9}
$$
This follows from (5) before adding $H^2$ and the trace-free rank-one Hilbert tangent. The last term is the zero-section operation. The middle terms give the usual effective-divisor tangent $R\pi_*\mathcal O_C(C)$, with obstruction **bundle** $\mathcal B=R^1\pi_*\mathcal O_C(C)$ on the smooth linear system. Indeed its ranks are constant by the exact sequence
$$
 0\to H^1(\mathcal O_X(a))\otimes\mathcal O(1)
 \longrightarrow\mathcal B\longrightarrow H^2(\mathcal O_X)\otimes\mathcal O
 \longrightarrow H^2(\mathcal O_X(a))\otimes\mathcal O(1)\to0 .
\tag{10}
$$
Surjectivity of the final map follows by duality and multiplication by a nonzero section. Thus for the ordinary theory the push to the product is
$$
 e(\mathcal B)\,e(\mathcal O(a)^{[n]}(1)).
\tag{11}
$$
For example one may add the pulled-back obstruction bundle to the ordinary section zero-locus theory. Its K-class is (9), so Siebert gives the same virtual class. If $H^0(K-a)=0$, (10) makes (11) zero since $p_g>0$. On this same type of factor the **reduced** push is instead
$$
 x^{h^1(a)}\, e(\mathcal O(a)^{[n]}(1)).
\tag{12}
$$
After integrating the projective variable, (12) is equivalently the coefficient $[x^{-1}]$ at infinity of the insertion divided by
$$
 e\big(R\Gamma(I_Z(a))\,e^x\big)=
             x^{\chi(\mathcal O_X(a))}/e(\mathcal O(a)^{[n]}(1)).
\tag{13}
$$
Here the insertion on a projective factor is polynomial in $x$ before expanding the cross Euler denominators in its nilpotent powers. Accordingly when using (13) one first expands mixed factors at $x=0$ with the distinct weight differences kept invertible, then takes the coefficient against the indicated Laurent monomial and polynomial. The result is finite. If $a$ has $H^0(K-a)=0$ but is ineffective, $\chi(a)\le0$, and the same rule gives zero since there is no negative power. This permits all such residual classes in a uniform formula.

For $a$ and $K-a$ both effective,
$$
 h^0(a)+h^0(K-a)\le p_g+1
$$
since the projective multiplication map to $|K|$ has finite fibers, there being only finitely many subdivisors of a given divisor. Riemann–Roch gives $a(a-K)/2\le0$. If strict, the degree of $e(\mathcal B)$ exceeds $\dim |a|$ and the ordinary factor vanishes. In case of equality $h^1(a)=0$ and the divisor contribution is the Seiberg–Witten number in divisor convention. Explicitly it is
$$
 \int_{|a|}e(\mathcal B)=
 (-1)^{h^0(a)-1}\binom{p_g-1}{h^0(a)-1}
$$
by (10). This is the usual $q=0$ effective-divisor rule in [Dürr–Kabanov–Okonek](https://arxiv.org/abs/math/0408131) and [Kool](https://arxiv.org/abs/1303.5340v3). Thus all $x_i$ of ordinary factors may be put equal to zero, retaining $\mathrm{SW}(a_i)\,e(\mathcal O(a_i)^{[n_i]})$. Only basic classes enter there.

## Selecting the distinguished slot

The class $\Omega_{[n]}$ in (8) pulls back by Hilbert–Chow from the sum of $\Omega$ on $\operatorname{Sym}^n X$. This follows by the cycle class of the universal length-$n$ family, which gives the universal zero-cycle with multiplicities. One can verify the identity on the finite cover by ordered points on the open of distinct points. The difference in degree two is then supported on the exceptional divisor, hence has type $(1,1)$, while both classes are of type $(2,0)$. For the latter assertion the symmetric class is the invariant sum under the finite quotient, or use the extension of the holomorphic two-form to the Hilbert scheme. The class on the symmetric product has $(n+1)$-st power zero, since the rational cohomology of a finite quotient injects into the invariant cohomology of the cover and $\Omega^2=0$ on a surface. It follows that
$$
 \left(\sum_i\Omega_{[n_i]}\right)^{1+\sum n_i}=0 .
\tag{14}
$$
For an ordinary factor with $a_i$ effective, $\Omega_{[n_i]}$ even vanishes after multiplication by $e(\mathcal O(a_i)^{[n_i]})$, since this class has a lift supported on the subschemes of a fixed divisor and $\Omega$ restricts to zero on any curve. The weaker (14) suffices.

Choose $t>\sum n_i$ for all potentially nonzero distributions, as justified in [the uniform bound](brauer-monomial.md). If $r$ is an ordinary slot then $x_r=0$ under (11), so (8) and (14) annihilate that distribution. Consequently **only slot $r$ is reduced**. Every other slot carries an ordinary basic class, and the large slot has determinant class
$$
 \alpha_r+a_r=c-\sum_{i<r}a_i .
$$
It now has exactly the form needed for a single ordered tuple expansion even though this last class is not algebraic. The topological line has been confined to the final position by a genuine integral identity.
