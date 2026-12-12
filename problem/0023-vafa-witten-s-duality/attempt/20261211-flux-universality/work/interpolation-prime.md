# The rank-three horizontal formula with multiple fibers

Lacia · atlas-23 · 2026-12-11. New argument for independent review. It uses the published rank-three Mochizuki formula and stable blowup formula. No unreviewed claim about the generalized blowup, a vertical period or a projective obstruction cone enters this proof.

## Statement

Let $S$ be a projective relatively minimal genus-one surface over $\mathbb P^1$, with $h=\chi(\mathcal O_S)=n+2\ge2$ and $q(S)=0$. Denote a general fiber by $f$ and the multiple fibers by $r_i f_i$, where each $f_i$ has its common multiplicity removed. For a divisor class $c$ put

$$
 d=cf,\qquad e_i=cf_i=d/r_i,\qquad
 y=cK_S=nd+\sum_i(r_i-1)e_i,\qquad
 p=(c^2-y)/2.
$$

Let $N$ be the second Chern number, $v=6N-2c^2-8h$, $\zeta=\exp(2\pi i/3)$, and set

$$
 g=\prod_{j\ge1}(1-u^{2j})^{-12},\qquad
 D_\ell=
 \frac{\displaystyle\sum_{k_1+k_2+k_3=\ell}
 u^{\sum_{a<b}(k_a-k_b)^2}}{\displaystyle\prod_{j\ge1}(1-u^{6j})^3}.
$$

Then $D_{\ell+3}=D_\ell$, $D_\ell(0)=\mathbf1_{3\mid \ell}$, and its exponents are $2\ell^2\bmod 6$.

**Theorem.** For rank three, suppose all Gieseker $H$-semistable sheaves with charges $(c,N)$ are stable. For the coarse moduli space,

$$
\boxed{\displaystyle
 e^{\rm vir}(M^H_S(3,c,N))=[u^v]g^h \,\Xi,\qquad
 \Xi=\left(\frac{(1-\zeta^d)(1-\zeta^{2d})}{3}\right)^n
 \prod_i \prod_{a=1,2}\sum_{\ell=0}^{r_i-1}\zeta^{a e_i\ell}.
}
\tag{1}
$$

Here a zeroth power is one. In particular for $h\ge3$ the horizontal term vanishes at fiber degree divisible by three even with multiple fibers. At fiber degree prime to three it is the Hilbert-scheme term. For iterated point blowups, decompose the determinant into its pullback part and exceptional components $\ell_j E_j$ in the total-transform basis. Use (1) for the pullback part, multiply $g^h\Xi$ by $\prod_j D_{\ell_j}$ and use the virtual dimension of the blowup.

The scope of (1) is the geometric horizontal term for charges without strictly semistable sheaves. Extension to an arbitrary semistable charge requires an identification with the corresponding Mochizuki reduced integral. Non-algebraic fluxes are separate. The proof also constructs comparison surfaces with prescribed multiple fibers and determinant squares for use at any prime.

## A comparison surface for each determinant square

For $h\ge2$, arbitrary multiplicities $r_i\ge2$ and any positive $d$ divisible by them, there is a relatively minimal projective genus-one surface of the indicated type admitting a determinant $c$ of degree $d$ with any prescribed integer $p$. Moreover for any given prime $\rho$ one can ensure $cH$ is prime to $\rho$ for polarizations $H$ arbitrarily near the fiber ray.

Here is a construction. Start from the Weierstrass equation $Y^2=X^3+B(t)$ with $B$ a section of $\mathcal O_{\mathbb P^1}(6h)$ having one zero of order five and $6h-5$ simple zeros. Its relatively minimal resolution $J$ has one $\mathrm{II}^*$ fiber and the other singular fibers are of type $\mathrm{II}$. Its $\mathrm{II}^*$ contains the negative $E_8$ lattice. See [Schütt–Shioda, §4.5, §6.7 and §11.7](https://arxiv.org/pdf/0907.0298v3). This fibration is isotrivial with generic fiber $E$. Around the order-five point $t=0$ its local equation can be written $Y^2=X^3+t^5$. The base change $t=s^6$ and division by $(s^{10},s^{15})$ in the coordinates make it constant, with monodromy a primitive sixth-root automorphism. In particular $\det(T-1)=1$ on $H_1(E,\mathbb Z)$ for this local monodromy $T$.

Put $m=\operatorname{lcm}_i r_i$ and use $m=1$ for an empty list. Remove the singular values and the selected smooth values for the new multiple fibers. On this open curve choose a cocycle in the local system $E[m]$ as follows. Around each selected smooth value prescribe a translation of exact order $r_i$. At every other puncture except the order-five point prescribe zero. At the order-five point solve the unique product-of-loops relation for its cocycle value. This last value is a coboundary because $T-1$ is invertible modulo $m$. Thus the cocycle is locally trivial at all original singular fibers. The finite monodromy construction is algebraic by Riemann existence. Equivalently take the finite covering killing the affine monodromy and descend the constant elliptic curve by the resulting affine action. Taking the relatively minimal regular model gives a projective surface. At each original singular fiber the local model agrees with the Jacobian by the coboundary and uniqueness of the relatively minimal regular model. At a selected smooth point the local model is the quotient of the product over the $r_i$-fold ramified disk by a rotation and a translation of exact order $r_i$. This action is free, and the special fiber is a smooth multiple of multiplicity $r_i$. The same local construction follows using the finite cover, quotient and surface resolution in the algebraic category.

The Euler number is unchanged, $10+2(6h-5)=12h$. The canonical bundle formula gives $K^2=0$ and hence $\chi=h$, $q=0$. This uses characteristic zero and the standard formula for $R^1\pi_*\mathcal O$ of degree $-h$. The resulting generic torsor is killed by $m$, so its $\operatorname{Pic}^m$ has a rational point. By Tsen's theorem the Brauer group of $\mathbb C(t)$ vanishes and this point gives a line bundle of degree $m$ over the function field. A divisor representing it extends by closure. Taking a multiple gives a class of degree $d$. The local common-multiplicity condition forces precisely the divisibility needed here.

Adjust that class orthogonally to the $E_8(-1)$ by unimodularity, giving $c_0$. Replacing it by $c_0+\alpha+b f$ for $\alpha\in E_8(-1)$ changes $p$ by $\alpha^2/2+bd$. The root lattice contains $D_8(-1)$ and represents $-2s$ for every $s\ge1$ by vectors with first coordinate $1$ and last three zero, by applying the four-square theorem to $2s-1$. These vectors are primitive in $E_8$ since division by a prime cannot give an integral vector or a vector with all coordinates half-integral. We can therefore prescribe $p$ and make $c$ pair nontrivially modulo $\rho$ on $E_8(-1)$. The ample cone contains an integral class $H_0$ with nonzero pairing modulo $\rho$ by adding a sufficiently large multiple of $\rho$ times a fixed ample class. Then take $H_0+j\rho f$ for arbitrarily large $j$.

Only $b_1=0$ is needed in these comparison surfaces. The temporary tests with several double fibers can have integral homology torsion. Their algebraic first Chern class fixes the determinant since $\operatorname{Pic}^0$ is a point.

## Universal coefficient operation

Use [Göttsche–Kool, arXiv:1808.03245v3, Theorem 2.2, Remark 2.3, equation (13), Proposition 2.6](https://arxiv.org/pdf/1808.03245v3#page=14) with refinement parameter $1$. Equivalently use [Göttsche–Kool–Laarakker, arXiv:2108.13413v2, Theorem A.4](https://arxiv.org/pdf/2108.13413v2#page=45), with the coarse-space factor as in the former paper. The full Seiberg–Witten sum applies if $N<2h+p$ and $cH$ is sufficiently large relative to all basic-class pairings and $K_SH$. More explicitly, it suffices that $cH>3\max(K_SH,\max_a aH)$. In terms of $v$ the first inequality becomes

$$
v<4h+2p-2y.
\tag{2}
$$

For a general surface put $k=K_S^2$, so the same virtual dimension and inequality hold. Take $a_1,a_2$ to be the two ordered basic classes of the summand and $a_3=c-a_1-a_2$. Write $t_i=a_i^2=a_iK_S$, $b_i=a_i c$ for $i=1,2$ and $t_{12}=a_1a_2$. The universal integrand of (13), after replacing residues by iterated constant terms and absorbing the factor $s_1s_2$, has the monomial form

$$
 A^h B^k C^p D^y E_1^{t_1}E_2^{t_2} E_{12}^{t_{12}}
 F_1^{b_1} F_2^{b_2}.
\tag{3}
$$

Here all letters are formal units in the iterated Laurent series field, first expanding in the virtual dimension variable $u$, then taking the two constant terms in the order in the paper. In detail these letters are defined by collecting the exponents in (13). Its $u$-monomial has exponent $-8h+2\sum_{i<j}a_i a_j-2\sum_i a_i^2$, each line Euler characteristic in the prefactor is $h+(a^2-aK_S)/2$, and the eleven factors of Proposition 2.6 have integral exponents given by the pairings. Substitution of $a_3$, $c^2=2p+y$ and $a_i^2=a_iK_S$ gives integral linear forms in precisely the variables of (3). All leading terms are nonzero monomials or rational functions in the equivariant parameters. This definition requires no evaluation of an individual universal series.

For $J\subseteq\{1,2\}$ introduce four nodes and four weights

$$
 X_J=D^{-1}\prod_{i\in J}F_i^{-1},\qquad
 P_J=B^{-1}\prod_{i\in J}E_i^{-1}
 \begin{cases}E_{12}^{-1}& J=\{1,2\},\\1&\text{otherwise}.\end{cases}
$$

They give the moments $m_\ell=\sum_J P_J X_J^\ell$. For a blowup with exceptional coefficient $\ell$, the full basic sum is multiplied by $m_\ell$ when $p$ is the **final** index. Indeed $y$ drops by $\ell$, $k$ drops by one and the choice of exceptional increment for each of the two basic classes is independent. The shift of $p$ from the base is $-\binom\ell2$. For a general monomial $Z$ write

$$
 \mathcal L_{p,v}(Z)=3[u^v]\operatorname{CT}_{s_2}\operatorname{CT}_{s_1}(A^2 C^p Z).
$$

The constant-term indices denote the iterated operation in equation (13). All algebraic identities below are applied before this operation.

Define $z_i=X_{\{i\}}/X_\varnothing=F_i^{-1}$ and

$$
 G=A X_\varnothing^{-1}(1-z_1^{-1})(1-z_2^{-1}),\qquad
 B_{m,e}=X_\varnothing^{-(m-1)e}
       \prod_{i=1,2}\left(\sum_{j=0}^{m-1} z_i^{-ej}\right),\qquad
 \phi_d=B_{d,1}\quad(d>0).
$$

There is no division by $G$. By the elliptic divisor formula cited in [the rank-two proof](strong-mochizuki.md), all $t_i,t_{12}$ are zero on the minimal surface and the Seiberg–Witten polynomial is $(1-Z^f)^n\prod_i(1+\cdots+Z^{(r_i-1)f_i})$. Substitution into (3) gives the normalized integrand

$$
 T=G^n\,\phi_d^n\prod_i B_{r_i,e_i}.
\tag{4}
$$

Here we work with $d>0$ and allow all multiples of the $r_i$. The eventual ample twist makes this sufficient. For the base charge the coefficient is $\mathcal L_{p,v}(T)$. For successive blowups it is $\mathcal L_{p,v}(T\prod_j m_{\ell_j})$ with $p$ again the final index.

## Cubic relation for the four nodes

We need an identity **polynomial** in the moments. It is important that all denominators be cleared before specializing the universal functions. Give $X_J$ weight one, $P_J,A$ weight zero. Hence $m_\ell$ has weight $\ell$, $G$ has weight $-1$ and $T$ has weight $-y$.

**Lemma.** There are homogeneous polynomials $R,R_1,R_2,R_3$ over $\mathbb Q$ in $m_0,\ldots,m_6$ satisfying

$$
 R\,T=\sum_{j=1}^{3} R_j\,T_j,\qquad
 T_j=G^n\phi_2^{n+2j}.
\tag{5}
$$

All terms in (5) have the same weight. Writing $\omega$ for the weight of $R$, this common weight is $\omega-y$. For fixed $n,r_i$ the ordinary polynomial degrees can be taken to be $O(1+d)$. At the sparse specialization

$$
 m_0=1,\quad m_3=a,\quad m_6=b,\qquad m_1=m_2=m_4=m_5=0
\tag{6}
$$

one has $R=c_* a^\alpha b^\beta$ for some $c_*\in\mathbb Q^\times$ and nonnegative integers $\alpha,\beta$. At $m_\ell=D_\ell$ one has

$$
 \sum_{j=1}^3 R_j(D)=\Xi\,R(D).
\tag{7}
$$

**Proof.** Work first with independent units $X_\varnothing,z_1,z_2,P_J$ and write

$$
 U=X_\varnothing X_{12}=X_1 X_2,\quad
 \sigma_+=X_\varnothing+X_{12},\quad
 \sigma_-=X_1+X_2,\quad
 s=\sigma_++\sigma_-,\quad t=\sigma_+\sigma_-+2U .
$$

Singleton subscripts denote their subsets. Define $Q_0=2$, $Q_1=z$, $Q_i(z,w)=zQ_{i-1}(z,w)-wQ_{i-2}(z,w)$. Thus $Q_i(x+y,xy)=x^i+y^i$. Put $V_\pm=U^{-e}Q_e(\sigma_\pm,U)$ for $e\ge1$. Then

$$
 B_{m,e}=\frac{Q_m(V_+,U^{-e})-Q_m(V_-,U^{-e})}{V_+-V_-}.
\tag{8}
$$

Indeed the numerator is $\sum_J(-1)^{|J|}X_J^{-em}$ and the denominator is the same expression for $m=1$. Division in the polynomial ring is exact, so (8) holds at coincident values after polynomial division. The quotient is symmetric in $\sigma_+,\sigma_-$, hence belongs to $\mathbb Q[s,t,U,U^{-1}]$. In particular $\phi_2=s/U$. With $s$ assigned weight one and $t,U$ weight two these expressions are homogeneous of weight $-(m-1)e$. Ordinary degrees and inverse exponents are $O(me)$ by (8) and homogeneous symmetric reduction. Consequently $\phi_d^n\prod_i B_{r_i,e_i}$ has a presentation of degree and inverse exponents $O(1+d)$ for the fixed list.

The moment recurrence from the four nodes is

$$
 s m_{i+3}-t m_{i+2}+(Us)m_{i+1}=m_{i+4}+U^2m_i,\qquad i=0,1,2.
\tag{9}
$$

Solve these three equations linearly for $s,t,Us$, giving $a_j+b_j U^2$ respectively. The rational functions $a_j,b_j$ have the determinant of this linear system as common denominator. Enforcing the third identity gives the cubic

$$
 b_1 U^3-b_3 U^2+a_1 U-a_3=0.
\tag{10}
$$

At (6) the determinant is $-a^3$, and (9) gives $s=U^2/a$, $t=0$, $Us=b/a$. Thus (10) becomes $U^3=b$ after multiplication by $a$. In particular its leading and constant coefficients are nonzero at generic (6).

Treat the $m_i$ as formal indeterminates in (9)–(10). Over their rational function field the cubic quotient is a free vector space with basis $1,U,U^2$ and $U$ is a unit. In this space the three elements $(s/U)^{n+2j}$ for $j=1,2,3$ are a basis. To check the determinant it suffices to use (6), where these elements are $(U/a)^{n+2j}$, a permutation and monomial rescaling of $1,U,U^2$. Express $\phi_d^n\prod_i B_{r_i,e_i}$ in this basis and clear denominators. All divisions have been by the linear-system determinant, the leading and constant coefficients of (10) and the basis determinant, each specializing to a nonzero Laurent monomial in $a,b$. Thus we may use $R$ with (6) as claimed. All these fixed-size linear operations preserve the grading, including Cramer's rule, since each row and column has the corresponding shift of weight. Concretely $a_j,b_j$ have weights $j,j-4$ respectively, and the relation (10) is homogeneous of weight three. Reduction of powers of $U^{\pm1}$ by (10) requires denominator powers at most linear in the absolute exponent. A common product of the fixed denominators raised to $O(1+d)$ suffices for all terms, so the same degree bound holds for the cleared polynomials. The identity in the cubic quotient, multiplied by $G^n$, gives (5) as a polynomial identity on the actual moment parametrization. Indeed the parametrization has a dense open set with these denominators nonzero. For example take the four nodes $1,\zeta,\zeta^2,1$ in subset order $\varnothing,1,2,12$ and give the two unit nodes total weight $1/3$, and each other node weight $1/3$. This realizes $a=b=1$ in (6). Clearing on the dense open proves the identity everywhere by Laurent polynomiality.

To prove (7), use the same nodes with the three grouped weights given by the inverse finite Fourier transform of $D_0,D_1,D_2$. Then $m_\ell=D_\ell$, $\phi_2=1$ and $\phi_d=(1-\zeta^d)(1-\zeta^{2d})/3$, while $B_{r_i,e_i}$ is the corresponding product of finite sums. Taking, for example, $A=1$ gives $G=3$, so that $G^n$ cancels. This proves (7). $\square$

## Geometric meaning of the identity

For each $j=1,2,3$ use the comparison surface with exactly $2j$ double fibers, $d=2$, and the prescribed $h$. Its expression (4) is precisely $T_j$, since $e_i=1$. Its $y$ equals $y_j=2n+2j$. All these test degrees are coprime to three. In the fiber chamber their coarse virtual Euler numbers are $[u^v]g^h$. We spell out the input because the printed length convention in one reference is inconsistent.

Use [Yoshioka, arXiv:2010.03163v2, Proposition 3.16, Theorem 4.13, Theorem 5.13 and its proof](https://arxiv.org/pdf/2010.03163v2#page=20). The theorem compares Hodge polynomials with those of a Hilbert scheme times $\operatorname{Pic}^0$. The defining class is the algebraic equivalence class in $\mathrm{NS}$ as in §1, so it specifies the determinant when $q=0$. The displayed formula for the Hilbert length in Theorem 5.13 misses a factor $1/2$. The proof explicitly uses $\dim M=2l+q$, which also follows from the rank-one transformed character and preservation of its self-Euler pairing. In the present case $l=v/2$: a rank-one ideal of length $l$ has $-\chi(I,I)=2l-h$ whereas $-\chi(E,E)=v-h$. The transformed elliptic surface has the same $h$ and topological Euler number. The proof by the rank-one chamber and Hodge wall crossing gives the comparison in this dimension, also for the double-fiber case of Theorem 4.13. With fiber degree two and rank three a fiber-suitable polarization forces stability on the generic fiber. Since $K$ restricts trivially there, trace-free obstruction vanishes and the smooth moduli's Euler characteristic is its virtual Euler number. A suitable polarization may be chosen with determinant pairing prime to three by varying the coefficient of $f$.

For a monomial $M=\prod_i m_{\ell_i}$ put

$$
 a(M)=\sum_i\binom{\ell_i}{2},\qquad
 b(M)=\sum_i\ell_i,\qquad
 D(M)=\prod_i D_{\ell_i}.
$$

For a minimal comparison surface of the target type, define $H_{p',v'}$ to be its rank-three virtual Euler number with input $p'$ and fiber degree $d$, with determinant and polarization chosen as in the construction. For large $p'$ at fixed $v'$ the precise choice does not matter, since (2) and the full basic sum compute it as $\mathcal L_{p',v'}(T)$. Set it to zero for negative virtual dimension or incompatible congruence. Use $H^{(j)}_{p',v'}$ for the analogous numbers of the three test types.

The stable blowup result of [Kuhn–Leigh–Tanaka, Corollary 1.7](https://arxiv.org/pdf/2205.12953v2#page=5) gives

$$
 \mathcal L_{p,v}(M T)
  =\sum_{e=0}^v [u^e]D(M)\, H_{p+a(M),v-e}.
\tag{11}
$$

This is used for compatible $v+4p+2(y-b(M))+8h\equiv0\bmod6$ and with $p$ sufficiently large. The same formula holds with $T_j,y_j,H^{(j)}$ in place of $T,y,H$. The determinant of the surface before blowups has $p'=p+a(M)$, available for every integer by construction. At each step choose the chamber polarization $L H-E$ for the new exceptional curve $E$, with $L$ large and chosen modulo three to retain a prime-to-three pairing. Tensoring by the exceptional divisor adjusts positive $\ell_i$ to the convention of the blowup theorem while preserving the slope condition and $v$. Only finitely many input dimensions $0\le v'\le v$ are needed. The choice of ample class and then of the successive $L$'s ensures the strict basic inequalities throughout. For (2), it suffices to take $p$ greater than a constant times $1+d+v$ uniformly for all monomials in (5). Indeed $a(M)\ge0$ and the only indices needed are $0$ through $6$. The final $y$ is at most the original $y$, which is linear in $d$ for fixed multiplicities. For the test surfaces $y_j$ are fixed. Finally any contributing $e$ is $2\sum\ell_i^2\bmod6$, so the displayed compatibility implies the correct congruence for $v-e,p+a(M),y$.

## Solving the coefficient relation

Apply $\mathcal L_{p,v}$ to (5). By homogeneity the same congruence $v+4p+2(y-\omega)+8h\equiv0\bmod6$ applies to every monomial on either side. The right side becomes $[u^v]g^h\sum_j R_j(D)$ by the three geometric tests and (11). On the left (11) is a linear combination of the coefficients $H_{p+a(M),v-e}$. The contribution with $e=0$ is exactly

$$
 c_*\,H_{p+3\alpha+15\beta,v}.
\tag{12}
$$

Indeed a monomial with a nonmultiple-of-three index has zero constant term in $D(M)$. Among the rest, the shift is the exponent of $z$ in its value under $m_0=1,m_3=z^3,m_6=z^{15}$. By (6) the resulting polynomial for $R$ is the single monomial $c_* z^{3\alpha+15\beta}$. Thus (12) holds after combining all terms, without an assumption of prior independence of the $p$ index.

The sequence $H_{p',v'}=[u^{v'}]g^h\Xi$ at compatible charges, zero elsewhere, solves the same recurrence by (7). Comparing (12) proves equality by induction in $v$ for all sufficiently large $p'$. More explicitly let $s_*=3\alpha+15\beta=O(1+d)$ and take $P(v)$ increasing in $v$ so (11) holds at $p\ge P(v)$, with $P(v)=O(1+d+v)$. At desired index $p'\ge P(v)+(v+1)s_*$ set $p=p'-s_*$. Then all lower-dimensional indices $p+a(M)$ are at least $P(v-1)+v s_*$ when $v>0$. The congruence at the desired index gives the common congruence for (5) since $\omega$ is a multiple of three by (6). This proves the claimed bound and uses no convergence of the formal residues.

For a fixed finite list of additional blowups, take $p$ still larger if necessary and apply (11) to the corresponding monomial, using the same comparison construction with arbitrary integer exceptional coefficients. If those coefficients also vary, the sufficient lower bound for the **final** $p$ only grows by $O(\sum_j|\ell_j|)$ at fixed $v$, since the shift $a(M)$ is always nonnegative and (2) involves $y-\sum\ell_j$. The full basic formula gives the same numerical expression for the actual surface once its slope inequalities hold. Finally tensor the actual determinant by $3L H$, i.e. twist the sheaves by $\mathcal O(LH)$. Then $d$ on the minimal part is eventually positive and linear in $L$, the exceptional coefficients are at most linear, the virtual dimension is fixed and the final $p$ grows quadratically. Gieseker stability is preserved under this twist. The factors in (1) and the $D_\ell$ are unchanged since all relevant pairings are unchanged modulo three. This proves (1) and its blowup statement.

## Limit for general type

On a minimal surface of general type (3) yields

$$
 A^{h-2}\sum_J(-1)^{h|J|} P_J^{-k} X_J^{-y}
$$

inside the same operation. Equation (5) does not determine this expression. At the nodes $1,\zeta,\zeta^2,1$ the entire sequence $D_\ell$ sees only the sum of the two weights at $1$. All $G$ and $B_{m,e}$ are independent of how this sum is split. Inverse powers of the individual weights retain their product. Thus the polynomial method above needs an additional geometric input for general type, even when the number of nodes is only four.

## Resolving the general-type ambiguity by exceptional insertions

Added 2026-12-11. This section gives an independent reduction of the **general-type** horizontal count to the first two marked K3 blowup moments. The final theta identity for those moments is an additional input. It also explains why the preceding unmarked calculation alone leaves a free parameter.

For a class $e$ of an exceptional divisor use $\mu(e)=-\operatorname{ch}_2(\mathcal E)/e$, slant product on the surface with the homology class dual to $e$. Work with fixed determinant on the oriented moduli stack and the coarse factor three. The formula is the same with the normalized Chern character, since the determinant comes from the surface. A line twist on the surface preserves this class.

In the preceding notation the marked counterpart of a single exceptional factor, keeping the **base** index $p$ fixed, has the form

$$
 N_\ell(t)=C^{-\binom{\ell}2}\sum_{J}P_J X_J^\ell
 \exp\!\left(t(L_J+\ell L_\infty)+\tfrac12 Kt^2\right),
 \qquad L_\varnothing+L_{12}=L_1+L_2 .
\tag{13}
$$

The insertion is $\exp(t\mu(e)/u)$. Here $K$ is a scalar, unrelated to $K_S$. To obtain (13) use [Göttsche–Kool–Laarakker, Theorem A.4 and its proof](https://arxiv.org/pdf/2108.13413v2#page=45) for the multiplicative class $c(T^{\rm vir})\exp(\sum_i t_i\mu(e_i))$, then substitute $t_i/u$ for $t_i$. An inserted divisor can occur in the logarithm only paired with another inserted divisor, $K_S$ or one of the three split line classes. This follows also directly from the disjoint-union logarithm in that proof, homogeneous of surface degree two in the characteristic inputs. Scaling the inserted classes shows that the dependence is linear or quadratic in their parameters. Since the exceptional divisors are mutually orthogonal, each contributes a separate exponential, with linear term affine in $\ell$ and in the two subset indicators. The same argument with extra exponentials of point slants gives scalar factors independent of the basic classes, the exceptional multiplicities and the surface. Differentiation permits any fixed point polynomial. These arguments concern the integrand before the two constant terms.

Use $N_{\ell,j}=\partial_t^j N_\ell(0)$ for $0\le j\le2$ and $N_{\ell,3}=u\,\partial_t^3N_\ell(0)$. Thus $j$ marks $\mu(e)^j$ with factor $u^{-\min(j,2)}$. We use the third derivative only for point insertions. Define the initial scalar values for $j=0,1,2$ by

$$
 n_{\ell,0}=\mathbf1_{3\mid\ell},\qquad
 n_{\ell,1}=0,\qquad
 n_{\ell,2}=\mathbf1_{3\nmid\ell}.
\tag{14}
$$

### Point operator and its filtration

For stable surfaces with $cH$ prime to three, [Kuhn–Leigh–Tanaka, §3, weak structure theorem and the following remark](https://arxiv.org/pdf/2205.12953v2) supply universal operators $O_{\ell,j}$ on the base in $\mathbb C[[u,\nu_2,\nu_3]]$. Here $\nu_i=c_i(\mathcal E|_x)$ for the **derived** point restriction and $\nu_1=0$. Indeed their point complex $R\mathcal Hom(\mathcal O_x,\mathcal E)$ has the same Chern classes by the even shift and a fixed one-dimensional factor. The additional exponential is multiplicative since $\operatorname{ch}_2$ is additive. Their Chern-class power series apply to the total Chern class and the exponential, with integration selecting the required degree. For each $\ell$ one can reduce to an exceptional coefficient $-k'$ with $k'=0,1,2$ by tensoring, so $O_{\ell,j}$ is three-periodic.

When blowing up disjoint points we get the product of these operators, also in the presence of arbitrary prescribed point insertions away from those points. One may see this directly in the proof of the weak structure theorem. The line twists are trivial off the exceptional locus. All wall terms replace the universal object by a sum with an exceptional summand, and the Grassmannian step uses a universal exact sequence with exceptional kernel or quotient. Restriction to another point consequently pulls through each map. Thus the extra factors go through by the projection formula. At the end all fixed point classes are equal **in cohomology**, enough for the integrated number. The same argument gives $O_{\ell,0}=D_\ell$ even with separated insertions by the constant universal coefficients of their main theorem.

For $k'$ as above the powers of $u$ in the operator are

$$
 k'(3-k')+6j'-\min(j,2),\qquad j'\ge0 .
$$

At $j'=0$ the operator is obtained by the universal Grassmannian of rank-$k'$ quotients at the point. This follows from the first term of the blowup algorithm, or by uniqueness in the framed case of charge zero with arbitrary framing weights. The latter case is $\operatorname{Gr}(k',3)$, with the sheaf obtained as the kernel of the universal quotient along the exceptional curve. At $k'=0$ every positive marked power vanishes at $j'=0$, so the indicated series all have nonnegative $u$-powers. For $k'=1,2$ the compact Grassmannian is a projective plane with $\mu(e)=-c_1(\det Q)$, $Q$ the tautological quotient. Setting the point classes to zero gives (14). In particular $O_{\ell,j}-n_{\ell,j}$ lies in the ideal $(u,\nu_2,\nu_3)$ for $j\le2$. An expression in its $(v+1)$-st power has zero contribution at virtual dimension index $v$ on any such base. Indeed a monomial with $u$-order $a$ and point degree $b$ can contribute only for $a+b\le v$, and each generator raises this filtration by at least one.

One further feature of the leading operator will be useful. At $k'=1$ and $j=3$, writing $H=c_1(Q)$, the horizontal degree-zero-in-$u$ term is

$$
 \pi_*\bigl(c(T_\pi)(-H)^3\bigr)=3\nu_2-3\nu_3.
$$

More explicitly for quotient lines of a rank-three bundle $V$ with $c_1(V)=0$ one has $c(T_\pi)=1+3H+3H^2+c_2(V)$ and $\pi_*(H^3,H^4,H^5)=(0,-c_2(V),c_3(V))$. Thus the value with $\nu_i=c_i(V)$ is $3\nu_2-3\nu_3$. For $k'=2$ replace $V$ by $V^\vee$, giving $3\nu_2+3\nu_3$. Only the invertible two-by-two linear part will be needed.

### A local algebra lemma

Work formally with independent parameters in (13), subject to the displayed affine constraint, the four-node product relation, and invertibility of the nodes and $C$. Let $\mathscr A$ be the algebra generated by the $N_{\ell,j}$ for $0\le\ell\le12$, $0\le j\le2$, localized at (14). The following is a statement about rational expressions in these symbols. Any conclusion used for integration will first be cleared to a polynomial identity. For integers $h\ge2$, $k>0$, $y\in\mathbb Z$, put

$$
 T_{\rm gt}=A^{h-2}\sum_J(-1)^{h|J|}P_J^{-k}X_J^{-y}.
$$

Then

$$
 \boxed{\quad T_{\rm gt}=G^{h-2}\,F,\qquad F\in\mathscr A[C,C^{-1}],
 \quad C\ \text{integral and invertible over }\mathscr A .\quad}
\tag{15}
$$

In particular a common denominator for $F$ can be chosen in the **physical** $N_{\ell,j}$ alone, nonzero at (14). The number of generators in each monomial, the $C$ exponents and the denominator degrees can be taken to grow at most linearly in $1+h+k+|y|$.

**First step.** The $5\times5$ Hankel determinant of $m_{a+b}=C^{\binom{a+b}2}N_{a+b,0}$ on row indices $0,1,2,4,6$ and column indices $0,2,4,5,6$ vanishes. It is a moment matrix on four nodes. The highest and lowest powers of $C$ occur uniquely at aligned and reversed permutations by the strict rearrangement inequality. In both permutations every index sum is divisible by three. Dividing by the lowest power gives a polynomial whose two extreme coefficients are units at (14). This proves finiteness for adjoining $C^{\pm1}$. In each closed fiber of this finite algebra above (14), the coefficient $C$ takes some nonzero value $\lambda$.

Use (9)–(10) next, with $m_\ell=C^{\binom{\ell}2}N_{\ell,0}$. The specialized values in (6) are $a=\lambda^3,b=\lambda^{15}$. Thus $s,t$ are regular expressions in $U$ there, and $U,U^{-1}$ are finite over the preceding algebra. The next recurrence at $i=3$ forces $b=a^2$. We have $\lambda^9=1$ and the node polynomial in this fiber is

$$
 P(z)=z^4-sz^3+tz^2-Usz+U^2=(z^3-a)(z-s),\qquad s^3=a .
$$

Use the letter $P$ for the quartic also before specialization. For $j\le2$ put $M_{\ell,j}=C^{\binom\ell2}N_{\ell,j}$. With $\mathcal E$ denoting forward shift in $\ell$,

$$
 P(\mathcal E)M_{\bullet,1}=L_\infty\,\mathcal E P'(\mathcal E)M_{\bullet,0}.
$$

At index zero the multiplier on the right specializes to $-3sa\ne0$. This recovers $L_\infty$ with specialized value zero. Remove the exponential of $\ell L_\infty t$ from the marked moments by the binomial rule, denoting the results by $R_{\ell,j}$, so $R_{\ell,0}=m_\ell$. Each adjusted sequence is killed by $P(\mathcal E)$. In the fiber $(\mathcal E^3-a)R_{\bullet,2}$ vanishes at index zero and is multiplied by $s$ at the next step. Its value at index one is $\lambda^6-\lambda^3$, forcing $\lambda^3=1$. Thus the four roots are the cube roots of unity with one repeated root $s$.

**Second step.** Define polynomials in $z$ by

$$
 \eta_j(z)=\sum_{\ell=0}^3
 \left([x^\ell]\frac{P(x)-P(z)}{x-z}\right)R_{\ell,j}.
$$

At any node $x=X_J$ their values for $j=0,1,2$ equal $P'(x)P_J$ times $1,L_J,L_J^2+K$ respectively. Consequently

$$
 \eta_0\eta_2-\eta_1^2=K\eta_0^2\pmod P .
\tag{16}
$$

This polynomial congruence follows first for distinct formal roots and then by polynomial division everywhere, including at multiple roots. Write $\operatorname{Tr}$ for the sum over all four roots with multiplicity, computed by Newton polynomials. The trace of $\eta_0^2$ at (14) equals $3$: at the two simple roots $s\zeta,s\zeta^2$ one has $\eta_0=1-\zeta^2,1-\zeta$ and it vanishes at the double root. Thus tracing (16) recovers $K$ over the finite algebra.

In the fiber the three periodic second moments are $(0,1,\lambda)$ and the first moments are zero. The variance at a simple root $\omega$ must be $\omega^{-1}+\lambda\omega^{-2}$, by taking the ratio of its second and zeroth discrete Fourier components. This is $2/\lambda$ at $\omega=\lambda$ and $-1/\lambda$ at either other root. By (16) the two simple roots have the same variance, so $s=\lambda$ and $U=\lambda^2$. This rules out both other branches of the cubic (10). More formally, over each maximal ideal of $\mathscr A[C,C^{-1}]$ the algebra with $U$ adjoined is a quotient of a square-free cubic algebra, and (16) leaves at most one factor. Thus the natural map without $U$ onto the algebra with $U$ is surjective by Nakayama applied to its finite cokernel. In particular $U$ already belongs to $\mathscr A[C,C^{-1}]$. Whenever a denominator was inverted at a step above, its value was nonzero at every surviving maximal ideal, so it was a unit of that finite algebra.

**Third step.** The complementary pairs are $(X_\varnothing,X_{12})$ and $(X_1,X_2)$, with common product $U$. Their sum coordinates $\sigma_+,\sigma_-$ have difference a unit, since in the fiber they are $2\lambda,-\lambda$ up to order. The common mean slope $b_*$ of either pair can be obtained as

$$
 b_*=
 \frac{\operatorname{Tr}\bigl(\eta_1(z)\eta_0(U/z)\bigr)}
 {\operatorname{Tr}\bigl(\eta_0(z)\eta_0(U/z)\bigr)} .
$$

The formula follows by pairing terms and using $L_J+L_{J^c}=2b_*$. The denominator has initial value $6$. To restrict a moment to the pair with sum $\sigma$, let $\sigma'$ denote the other sum and multiply the summand at node $x$ by

$$
 \frac{x+U/x-\sigma'}{\sigma-\sigma'} .
$$

This means taking a linear combination of consecutive moments. Negative indices, if needed, are obtained by the recurrence since $U^2$ is a unit. Denote by $q_0,q_1$ the zeroth and first node moments on this pair, by $\gamma$ its weight sum with inserted centered slope $L_J-b_*$ and by $\Lambda$ the average of the squared centered slopes. The latter is obtained by restricting $R_{\bullet,2}-2b_*R_{\bullet,1}+(b_*^2-K)R_{\bullet,0}$ at index zero and dividing by $q_0$. Both $q_0$ have nonzero initial values, $1/3$ and $2/3$. The two centered slopes are opposite. For the two weights $p_1,p_2$ in this pair their product is therefore

$$
 H_\sigma=\frac14\left(q_0^2-
 \frac{(2q_1-\sigma q_0)^2+\gamma^2}{\sigma^2-4U+\Lambda}\right).
\tag{17}
$$

Indeed the two numerator squares are $(p_1-p_2)^2$ times the node difference squared and the centered slope squared respectively. At the initial point the denominator is $-3/\lambda$ on the two simple nodes and $3/\lambda$ on the repeated pair. The initial products are $1/9$ and $1/36$ respectively, both invertible.

Let $Z(\sigma)$ denote the sum $p_1^{-k}x_1^{-y}+p_2^{-k}x_2^{-y}$ on this pair. It can now be computed from the preceding data. Namely replace $p_i^{-1}$ by $(q_0-p_i)/H_\sigma$, reduce powers by $p_i^2-q_0p_i+H_\sigma=0$, and reduce $x_i^{-y}$ by $x_i^2-\sigma x_i+U=0$. Summation needs only $q_0,q_1,\sigma$. Since $G=A(\sigma_+-\sigma_-)/U$, the desired expression for (15) is

$$
 F=\left(\frac{U}{\sigma_+-\sigma_-}\right)^{h-2}
 \left(Z(\sigma_+)+(-1)^h Z(\sigma_-)\right).
\tag{18}
$$

This is symmetric in the two sum coordinates. All divisions in (17)–(18) descend by using the product of the two conjugate denominators. These products are units in the finite algebra already constructed. This proves (15). For the growth assertion, all steps before $Z(\sigma)$ use a fixed finite set of elements of the finite algebra. Write each once as a Laurent polynomial in $C$ with denominator a unit at (14) in the physical moments. In the sums and products in (18) the number of factors is at most linear in $1+h+k+|y|$ by the two quadratic recurrences. Taking corresponding powers of the common fixed denominator proves the asserted bound.

### Determining the point substitution on every test surface

This step avoids assuming that K3 point identities hold on arbitrary surfaces. Fix the minimal nodal sectioned elliptic test $S_h$ with section $\sigma$, $h=n+2$ and fiber $f$, and take determinant $\sigma+(p+h-1)f$ as in [the rank-two proof](strong-mochizuki.md). This time take rank three. The fiber-degree-one integral without insertion is $[u^v]g^h$ by the same Yoshioka theorem. For fixed $v\ge0$ even, the congruence on $p$ fixes one class modulo three. Changing $p$ by three amounts to tensoring by $f$, so the corresponding genus integrals with any point polynomial are well-defined independently of the large representative. Indeed take a common fiber-suitable polarization with determinant pairing prime to three for the two charges. Such a twist preserves slope stability, the trace-free complex and the classes of derived restrictions to points.

Define a continuous $\mathbb C[[u]]$-linear functional $\mathcal J_h$ on $\mathscr V=\mathbb C[[u,\nu_2,\nu_3]]$ by sending a point polynomial $D(\nu_2,\nu_3)$ to the series of integrals of $c(T^{\rm vir})D$ on these test moduli in degree $u^v$, for all even $v\ge0$. Define the closed ideal

$$
 I_h=\{Z\in\mathscr V:\mathcal J_h(ZQ)=0\text{ for every }Q\in\mathscr V\}.
$$

Continuity follows from the degree filtration above. This is a proper ideal since $\mathcal J_h(1)=g^h$.

All polynomial identities of the universal marked symbols with $C^{\pm1}$ descend to the ring $\mathscr V/I_h$ by the rule

$$
 C\longmapsto1,\qquad N_{\ell,j}\longmapsto O_{\ell,j}.
\tag{19}
$$

Here the identities are among the universal parameters of (13), so they also hold for the geometric integrands. To justify (19), multiply an identity by $G^n$ and the universal factor for an arbitrary point polynomial $Q$. Apply the coefficient operation $\mathcal L_{p,v}$ and sum over three consecutive large $p$. A Laurent factor $C^a$ shifts $p$ by $a$ and does not affect this sum. In a monomial of physical exceptional factors, take distinct blowup centers. For each coefficient, its virtual dimension before the marked shift is $v+\sum\min(j,2)$, allowing also an ordinary scalar power of $u$ in the identity. At compatible parity there is exactly one $p$ among the three satisfying the charge congruence. The other two give zero by the virtual dimension grading. At incompatible parity the geometric operator series also gives zero. The blowup formula with separated point insertions now gives exactly the coefficient of $\mathcal J_h(Q\prod O_{\ell,j})$. The original chamber conditions hold for every fixed finite calculation by taking $p$ large and then choosing polarizations as in (11). This proves the ideal assertion, and allows all inverses of series with nonzero initial constant in the quotient.

In this quotient $O_{\ell,0}=D_\ell$ and all operators are periodic in $\ell$ modulo three. The same reconstruction with $C=1$ gives $U=1$ exactly. Indeed, periodicity and the unit linear-system determinant in (9) give $s=U^2,t=0,Us=1$ and $U^3=1$. The branch at the origin is $U=1$, so $U^2+U+1$ is a unit. Thus $P(z)=(z^3-1)(z-1)$, and periodicity of the first moments gives $L_\infty=0$.

Put

$$
 \widehat O_{a,j}=\frac13\sum_{\ell=0}^2\zeta^{-a\ell}O_{\ell,j},
\quad d_a=\widehat O_{a,0},\quad b_a=\widehat O_{a,1}/d_a,\quad
 c_a=\widehat O_{a,2}/d_a,\qquad a=0,1,2 .
$$

All $d_a$ have constant $1/3$. The simple roots $\zeta,\zeta^2$ give $K=c_1-b_1^2=c_2-b_2^2$ by (16). Here $c_a$ denotes a second moment. The third moment at either simple root satisfies

$$
 \widehat O_{a,3}=u d_a(b_a^3+3Kb_a),\qquad a=1,2.
\tag{20}
$$

For a polynomial justification, remove $\ell L_\infty$ also in the third derivative and retain its extra factor $u$. Then the corresponding polynomial satisfies $\eta_0^2\eta_3=u(\eta_1^3+3K\eta_0^2\eta_1)\bmod P$ by evaluation at each generic node and polynomial division. At the simple roots the ratio to $\eta_0$ is the ratio of the corresponding Fourier moments, proving (20).

Take $K=c_1-b_1^2$ and view the two differences in (20) as elements of $\mathscr V$ before quotient. They vanish at the origin. Their Jacobian there in $(\nu_2,\nu_3)$ is invertible. In fact the $u^0$ terms come entirely from the two Grassmannian third moments $3\nu_2\pm3\nu_3$, combined by the invertible matrix $(\zeta^{-a\ell}/3)_{a,\ell=1,2}$. The formal inverse function theorem therefore shows that their ideal is

$$
 (\nu_2-f_2(u),\,\nu_3-f_3(u))
 \quad\text{with }f_i\in u\mathbb C[[u]] .
$$

These series are universal since the equations involve only local operators. Consequently

$$
 \boxed{\ \mathcal J_h(Z)=g^h Z(u,f_2(u),f_3(u))\quad(Z\in\mathscr V).\ }
\tag{21}
$$

This establishes factorization on all $S_h$ and independence of the normalized marked factors from $h$. In particular the normalized isolated blowup moments needed in (15) are exactly the corresponding normalized K3 values. The third moments serve only to prove factorization.

### Division after taking virtual classes

For a general-type surface with determinant of prime-to-three polarization pairing, or its blowup with this pairing, let $h=n+2$ and let $k$ be the canonical square of the minimal model. The minimal part gives $T_{\rm gt}$ of (15) with $y$ computed there. The fixed exceptional coefficients of the actual surface give additional physical factors $N_{\ell,0}$, keeping the **minimal** index $p$. Tensor up by $\mathcal O(LH)$ on the actual surface. The minimal $p$ is quadratic with positive leading coefficient in $L$, and $y$ and the fixed exceptional coefficients are $O(1+L)$.

Choose a denominator $B_*(N)$ for (15), with $b=B_*(n_{\ell,j})\ne0$, and write $F=\mathcal P(N,C)/B_*(N)$. Let $v$ be the desired virtual dimension. The following division is purely polynomial. Write $Z=1-B_*/b$ and replace $T_{\rm gt}$ by

$$
 G^n\frac{\mathcal P(N,C)}b\sum_{j=0}^v Z^j .
\tag{22}
$$

The error is $Z^{v+1}T_{\rm gt}$. It gives zero under the coefficient operation with the fixed exceptional factors, since every factor $Z$ becomes an element of $(u,\nu_2,\nu_3)$ on the **actual** surface. This is precisely the point filtration following (14). This step uses the blowup theorem on the actual surface with new separated blowups only, so its prime-to-three hypothesis concerns the actual determinant. Although (15) was proved in a localized coordinate ring, clearing its denominator gives a polynomial identity in the universal parameters, valid also if the denominator vanishes at a particular integrand.

For use in (22) one can make the denominator homogeneous of grade zero modulo six. Under $u\mapsto \epsilon u$ with $\epsilon^6=1$, the grades of $C,A,X_J,P_J,G,N_{\ell,j}$ are $2,4,2,0,2,2\ell^2-j$ respectively for $j\le2$. These follow by the virtual dimension powers in (3) and the marked shift. All numerical constants in (14) respect this grading. Multiply the denominator by its other five translates and take the appropriate grade of the numerator. The numerator then has grade $2(n-y)$, that of $T_{\rm gt}/G^n$, and the degree bounds in (15) persist. Thus at the desired coefficient each monomial on the right side of (22) has the correct congruence to use (21) without summing over $p$. To check this explicitly, a term $C^aG^n\prod N_{\ell,j}$ with any fixed unmarked factors has grade $2a+2n+\sum(2\ell^2-j)$. The remaining factor $A^2 C^p$ contributes $2+2p$. Equality of the total grade to $v\bmod 6$ is exactly integrality of the test charge with base index $p+a$ and the marked virtual dimension. Every contributing power of the physical operators has the same required shift modulo six, so the base integral in (21) uses precisely that residue of $p+a$.

All monomials in (22) have at most $O_v(1+L)$ inserted factors, and the shifts $a$ are $O_v(1+L)$. Their exceptional indices are bounded by twelve apart from the fixed original blowups, of which there are only finitely many. To check (2) on these tests one must compare to the determinant square after subtracting the original exceptional squares. Its leading term is still the positive square of the actual ample twist times $9L^2$. The further bounded coefficients contribute only $O_v(1+L)$, including in the marked dimension. Hence (2) holds for all sufficiently large $L$, as do the strict intersection inequalities by successive choices of polarization. The same bound on the actual side applies to the error term. These arguments only require coefficientwise large twists.

Thus the answer is $[u^v]g^h$ times the value of (18) inside the coefficient extraction, evaluated at $C=1$ and the K3 normalized marked operators from (21), together with the factors $D_\ell$ for any fixed blowups. More explicitly put

$$
 s_0=d_0=(D_0+2D_1)/3,\qquad w_0=d_1=d_2=(D_0-D_1)/3,\qquad
 b_*=(b_1+b_2)/2,\qquad
 \Lambda_0=c_0-2b_*b_0+b_*^2-(c_1-b_1^2),
$$

using here the first and second normalized Fourier moments after point substitution. Then $\Lambda_0(0)=3$. Formula (17) for the two nodes at $1$ gives

$$
 \boxed{\quad p_*=\frac{s_0^2}{4}
 \left(1-\frac{(b_0-b_*)^2}{\Lambda_0}\right).\quad}
\tag{23}
$$

The other two weights both equal $w_0$. For the minimal model the final expression is

$$
 [u^v]\ g^h\,3^{2-h}
 \left(\frac{\mathcal N_k(s_0,p_*)}{p_*^k}
       +(-1)^h(\zeta^y+\zeta^{-y})w_0^{-k}\right),
\tag{24}
$$

where $\mathcal N_k$ is the Newton power sum of two roots with the displayed sum and product. Indeed the pair sums are now $2,-1$, so the factor $U/(\sigma_+-\sigma_-)$ in (18) is $1/3$ in that ordering. If the ordering is reversed, both signs cancel. Tensoring up has preserved $y\bmod3$ and $v$.

The remaining scalar identity for the predicted closed formula is exactly

$$
 \frac{(b_0-b_*)^2}{\Lambda_0}=1-\left(\frac{w_0}{s_0}\right)^3,
 \qquad\text{equivalently}\qquad p_*=\frac{w_0^3}{4s_0}.
\tag{25}
$$

The reconstruction and filtration prove the reduction to (25). They do not assume that the two individual weights at the repeated node are single-valued analytic functions.
