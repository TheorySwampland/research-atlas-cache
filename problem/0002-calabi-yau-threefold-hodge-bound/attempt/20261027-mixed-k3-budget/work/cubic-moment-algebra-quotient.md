# Cubic moments, finite algebra quotients, and a smaller integration count

Date: 2026-10-28 (Asia/Shanghai). Status: new deductions for the actual full minimum-selector ring, relative to the pinned source and preceding cubic-obstruction manuscripts. Their pending independent mathematical review is retained. This note adds a cubic third-moment condition, an explicit fourth-moment associativity condition, a smaller sufficient dimension count when an actual common quotient exists, and finite spectral obstructions on low-rank second moments. No nonzero integrated class is asserted to exist.

## Results and hypotheses

Use the actual nonfibred source with $V=H^3\ge730$ and the fixed full minimal presentation, actual regular parameters, and centered gauge of the preceding notes. Retain

\[
K=\ker[c_3:T_R^1(-3)\to E_3^*],\qquad
C=R_3/(R_1R_2),\quad\mu=\dim C,
\tag{1}
\]

and assume

\[
\tau=V-3\dim R_1+9\ne0.
\tag{2}
\]

The source guarantees this on the genuine quartic branch. For a primary-zero class $\xi\in K$, write

\[
\rho:E_6\twoheadrightarrow\operatorname{Sym}^2C,
\qquad v_6=-\tau^{-1}\rho^*\beta_\xi,
\qquad L_\xi:E_6\to C.
\tag{3}
\]

Choose once a linear section $j:\operatorname{Sym}^2C\to E_6$ of $\rho$ and put

\[
T_\xi(x,y)=L_\xi(j(xy)),\qquad
U_\xi=L_\xi(\ker\rho).
\tag{4}
\]

The notation $T_\xi$ denotes this symmetric bilinear map, not a cotangent cohomology group. It is linear in $\xi$, whereas $\beta_\xi$ is quadratic. With $z_x$ the linear cubic coordinate associated with $x\in C$, the finite center algebra has presentation

\[
H_\xi=\operatorname{Sym}(C)\Big/
\left(
U_\xi,\quad
z_xz_y+z_{T_\xi(x,y)}-\tau^{-1}\beta_\xi(x,y)
\right)_{x,y\in C}.
\tag{5}
\]

Here $U_\xi$ is included as a space of linear polynomials. This is just the existing center equation $\Psi=0$ split along $j$ and $\ker\rho$; it is a finite algebra defined from the actual corrections, not the fiber at $t=1$ of a presumed deformation.

### A. New moment conditions and a sufficient center test

The preceding [trace-radical theorem](cubic-fixed-section-obstruction.md) gives the necessary cubic condition

\[
\mathcal B_\xi(F,z)=\beta_\xi(L_\xi(F),z)=0
\quad(F\in\ker\rho,\ z\in C).
\tag{6}
\]

A graded flat third-order lift additionally forces the following new cubic condition:

\[
\boxed{
\mathcal S_\xi(x,y,z):=
\beta_\xi(T_\xi(x,y),z)
-\beta_\xi(x,T_\xi(y,z))=0.
}
\tag{7}
\]

Equivalently, $\beta_\xi(T_\xi(x,y),z)$ is fully symmetric in its three arguments. For an integrated class one also has the homogeneous quartic identity

\[
\boxed{\begin{aligned}
\mathcal W_\xi(x,y,z,w):={}&
\tau\bigl[
\beta_\xi(T_\xi(x,y),T_\xi(z,w))
-\beta_\xi(T_\xi(y,z),T_\xi(x,w))
\bigr]\\
&+\beta_\xi(x,y)\beta_\xi(z,w)
-\beta_\xi(y,z)\beta_\xi(x,w)=0.
\end{aligned}}
\tag{8}
\]

**Center criterion.** For a primary-zero class, (6)–(8) suffice to construct a nonzero finite quotient of $H_\xi$, of dimension $1+\operatorname{rank}\beta_\xi$. Consequently the center equations have a complex solution. This removes the scalar weight-nine tertiary obstruction; the original

\[
q_0=\dim\ker[T_R^2(-9)\longrightarrow S_9^*]
\tag{9}
\]

residual cubic equations still have to vanish for integration.

If $\operatorname{rank}\beta_\xi\le1$, (8) follows from (6)–(7), and can be omitted from this center criterion. In particular, if $q_0=0$, a primary-zero rank-at-most-one class satisfying (6)–(7) is integrated. This is a conditional sufficiency theorem, not a claim that such an actual nonzero class exists or that $q_0$ vanishes.

The finite quotient constructed in the sufficiency direction may be nonreduced. For an already integrated class it is instead the reduced algebra of the fixed centers with nonzero local trace. These two conclusions have different hypotheses.

### B. A quotient that improves the sufficient dimension count

Let $M\subset K$ be a fixed linear space of actual tangent classes. Suppose a fixed subspace $N\subset C$ satisfies, for all $\xi\in M$,

\[
\boxed{
L_\xi(\ker\rho)\subset N,\qquad
T_\xi(N,C)\subset N,\qquad
\beta_\xi(N,C)=0.
}
\tag{10}
\]

The first two are actual linear matrix conditions. For the third, use a fixed quadratic extension of the actual second moment as in the preceding notes and verify the resulting quadratic identities on $M$. Requiring identities on all of $M$ is a convenient sufficient hypothesis; no arbitrary second moment is substituted for the actual one on its primary-zero locus.

Put $d=\dim(C/N)$, and let $p_M$ be the dimension of the span of the primary quadratic equations restricted to $M$. Then

\[
\boxed{
\dim M>p_M+\frac{d(d-1)}2+q_0
\quad\Longrightarrow\quad
\text{a nonzero integrated cubic tangent in }M.
}
\tag{11}
\]

Only $d(d+1)/2$ center quadratics remain on $M\times N^\perp$, and their finite fibers have length at most $d+1$. The old full-space rank $\kappa$ can be nonzero: its image is allowed to lie in $N$. For $d=1$ the condition is $\dim M>p_M+q_0$, and for $d=2$ it is $\dim M>p_M+q_0+1$.

A pointwise small rank of $\beta_\xi$ does not supply a fixed $N$ satisfying (10) on a linear family. These common-quotient conditions must be checked in the actual matrices.

### C. A new rank-one integral-spectrum obstruction

For a primary-zero class of rank one satisfying (6)–(7), choose $e$ spanning $C/\operatorname{rad}\beta_\xi$ and write

\[
\beta_\xi(e,e)=b\ne0,\qquad
\overline T_\xi(e,e)=\alpha e.
\tag{12}
\]

The finite quotient in A is

\[
\mathscr A_\xi=\mathbf C[e]/(e^2+\alpha e-b/\tau).
\tag{13}
\]

If the class is integrated, then

\[
\boxed{
D:=\alpha^2+4b/\tau\ne0,
\qquad
c_\pm=\frac\tau2\left(1\pm\frac\alpha{\sqrt D}\right)
\in\mathbf Z\setminus\{0\}.
}
\tag{14}
\]

In particular,

\[
\boxed{
\operatorname{rank}\beta_\xi=1,
\quad\overline T_\xi=0,
\quad\tau\text{ odd}
\quad\Longrightarrow\quad\xi\text{ is not integrated},
}
\tag{15}
\]

provided (6) holds; (7) is automatic when $\overline T_\xi=0$ in the sense that $T_\xi(C,C)\subset\operatorname{rad}\beta_\xi$. This exclusion makes no smoothness or local-complete-intersection assumption at the centers. A finite rational list of allowed values of $\tau\alpha^2/b$ is made explicit below.

Since (6)–(7) have already produced a center in rank one, failures of (14), including (15), force a nonzero *residual* tertiary obstruction in the $q_0$-dimensional kernel in (9). They are not merely failures of the scalar center test.

## Source and dependencies

The source pin remains `8fd695b4692cba500887221f9a827c61d0c0cb93`. The source-specific inputs are the generator, equation and obstruction bounds in the [weighted Francia strand](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-francia-top-resolution-strand.md), the [full negative-tangent cutoff](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-quartic-negative-tangent-cutoff.md), the [actual square-zero quotient](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/quintic-weight-linear-integration-kernel.md), and the [Gorenstein Artin quotient and its Hilbert vector](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/low-chern-quartic-ring-interface.md).

Locally, the proof depends on the [complete cubic obstruction](cubic-obstruction-kernel.md), [centered twisted trace](cubic-trace-centered-correction.md), [finite moving-center incidence](cubic-moving-center-incidence.md), and [fixed-section trace algebra](cubic-fixed-section-obstruction.md). In particular, the last note proves integrality of local traces from an invariant perfect pairing, rather than assuming that arbitrary Artin fixed factors have integer character traces.

The new algebra calculations below are proved directly. Primary references for the elementary finite Artin decomposition and dimension estimate are [Stacks, Lemma 10.53.6](https://stacks.math.columbia.edu/tag/00JB) and [Stacks, Lemma 10.60.12 in Section 10.60](https://stacks.math.columbia.edu/tag/00KD). Neither supplies the actual weighted-ring inputs or existence of a source direction satisfying the new tests.

## 1. Third and fourth moments of the actual family

Suppose first only that the primary-zero class lifts flatly through order three, over $\mathbf C[t]/(t^4)$ with $\deg t=3$. Its actual parameter quotient is finite free, so the same twisted trace $\Lambda(b)=\operatorname{Tr}(g m_b)$ is defined. It annihilates the ideal generated by variables of weights one, two and four. In the centered gauge,

\[
\Lambda(1)=\tau,\qquad
\Lambda(z_x)=0,\qquad
\Lambda(z_xz_y)=t^2\beta_\xi(x,y).
\tag{16}
\]

Homogeneity gives a symmetric cubic moment $M_3$ with

\[
\Lambda(z_xz_yz_z)=t^3M_3(x,y,z).
\tag{17}
\]

For $F=j(xy)$, the pure cubic-variable part of its actual sextic equation is

\[
z_xz_y+t z_{T_\xi(x,y)}-t^2\tau^{-1}\beta_\xi(x,y).
\tag{18}
\]

Every omitted monomial belongs to the nontrivial-character ideal and is killed by the twisted trace even after multiplication by another polynomial. Multiply (18) by $z_z$ and take the trace. Since $t^3$ survives in this base,

\[
M_3(x,y,z)=-\beta_\xi(T_\xi(x,y),z).
\tag{19}
\]

Symmetry of the left side proves (7). Together with (6), this also makes the condition independent of the chosen section $j$: changing it changes $T_\xi$ by a map valued in $U_\xi$, which $\beta_\xi$ annihilates.

For higher moments now assume actual integration. In the finite free global Artin quotient over $\mathbf C[t]$, homogeneity gives, for every $n\ge0$,

\[
\Lambda(z_{x_1}\cdots z_{x_n})
=t^nM_n(x_1,\ldots,x_n),
\quad M_0=\tau,\ M_1=0,\ M_2=\beta_\xi.
\tag{20}
\]

The same equation (18) gives the exact recursion

\[
\boxed{\begin{aligned}
M_n(x,y,x_3,\ldots,x_n)
={}&-M_{n-1}(T_\xi(x,y),x_3,\ldots,x_n)\\
&+\tau^{-1}\beta_\xi(x,y)M_{n-2}(x_3,\ldots,x_n).
\end{aligned}}
\tag{21}
\]

For $n=4$, applying the two product relations for the pairs $(x,y)$ and $(z,w)$ yields

\[
M_4(x,y,z,w)
=\tau^{-1}\beta_\xi(x,y)\beta_\xi(z,w)
+\beta_\xi(T_\xi(x,y),T_\xi(z,w)).
\tag{22}
\]

Comparison with the pairing $(y,z),(x,w)$ proves (8). The quartic condition is not asserted from a two-jet. A graded third-order lift is enough if one also invokes the preceding complete-obstruction theorem, which integrates that lift using the source cutoff; the direct calculation (20)–(22) is made only in the integrated family.

## 2. Constructing the finite algebra from the moment conditions

For a fixed primary-zero class satisfying (6)–(7), put

\[
N_\xi=\operatorname{rad}\beta_\xi,
\qquad \overline C_\xi=C/N_\xi,
\qquad k=\dim\overline C_\xi=\operatorname{rank}\beta_\xi.
\tag{23}
\]

Condition (6) puts $U_\xi$ inside $N_\xi$. Condition (7) gives

\[
\beta_\xi(T_\xi(n,x),y)
=\beta_\xi(n,T_\xi(x,y))=0
\quad(n\in N_\xi),
\tag{24}
\]

so $T_\xi(N_\xi,C)\subset N_\xi$. It descends to a symmetric map $\overline T_\xi$ on $\overline C_\xi$, independent of $j$, and the descended form $\overline\beta_\xi$ is nondegenerate.

On the vector space

\[
\mathscr A_\xi=\mathbf C\mathbf1\oplus\overline C_\xi
\tag{25}
\]

define a commutative unital product by

\[
\boxed{x*y=\tau^{-1}\overline\beta_\xi(x,y)\mathbf1
-\overline T_\xi(x,y).}
\tag{26}
\]

Define a linear functional $\lambda$ by

\[
\lambda(\mathbf1)=\tau,\qquad
\lambda(\overline C_\xi)=0.
\tag{27}
\]

Its bilinear multiplication form has matrix $\operatorname{diag}(\tau,\overline\beta_\xi)$, so is nondegenerate. Condition (7) says exactly that this form is invariant under the product: the expression $\lambda((x*y)*z)$ is symmetric in $x,y,z$. This statement alone does not make the product associative.

The scalar part of $(x*y)*z-x*(y*z)$ is zero by (7). Its vector part is

\[
\begin{aligned}
&\tau^{-1}\bigl(\overline\beta_\xi(x,y)z
-\overline\beta_\xi(y,z)x\bigr)\\
&\hspace{1em}+\overline T_\xi(\overline T_\xi(x,y),z)
-\overline T_\xi(x,\overline T_\xi(y,z)).
\end{aligned}
\tag{28}
\]

Pairing (28) with $w$ using the nondegenerate form, and using (7) again, gives $\mathcal W_\xi(x,y,z,w)/\tau$. Therefore (8) is precisely the remaining associativity condition. Under (6)–(8), (25) is a nonzero finite commutative associative Frobenius algebra of dimension $k+1$.

Its generators satisfy every relation of (5), so there is a surjective algebra homomorphism

\[
H_\xi\twoheadrightarrow\mathscr A_\xi.
\tag{29}
\]

Every finite nonzero commutative complex algebra has a complex residue field. A character of (25) therefore gives a center $a\in C^*$ solving $\Psi(\xi,a)=0$. The construction uses only the explicit center algebra and the actual first two corrections. It does not specialize an unintegrated deformation to $t=1$.

If $k=0$, the quotient is simply $\mathbf C$. If $k=1$, every commutative unital algebra structure on $\mathbf C\mathbf1\oplus\mathbf C e$ is associative: the only generator satisfies one quadratic relation, as in (13). Thus (8) is automatic in these two cases once (6)–(7) hold.

By the moving-center theorem, translating any center from (29) to the origin makes the sextic second correction zero and kills the scalar tertiary tuple. The remaining obstruction lies in the fixed kernel of dimension $q_0$ in (9). The original $q_0$ residual cubics, evaluated after that translation, vanish if and only if the class integrates. Different choices of center give isomorphic two-jets inducing the identity on the central ring; the vanishing of the complete residual class is therefore the same. Neither the moment conditions nor associativity remove the need for this residual test.

## 3. The quotient is reduced after genuine integration

Assume now that the class is integrated. The preceding fixed-section note gives integer local traces $c_a$ and the exact moment identities

\[
\sum_a c_a=\tau,
\qquad \sum_a c_a a=0,
\qquad \beta_\xi=\sum_a c_a a\otimes a,
\tag{30}
\]

where $a$ ranges over the distinct fixed centers. It also proves that their number with $c_a\ne0$ is $k+1$. Let $Z_*$ denote that set of $k+1$ centers. Evaluation gives a surjective map

\[
\mathbf C\mathbf1\oplus C\longrightarrow\mathbf C^{Z_*},
\tag{31}
\]

since $1,z_1,\ldots,z_\mu$ linearly span $H_\xi$. The pullback of the nondegenerate diagonal pairing with entries $c_a$ is $\operatorname{diag}(\tau,\beta_\xi)$. Its kernel is exactly $0\oplus N_\xi$. Consequently (31) identifies the algebra constructed above with

\[
\boxed{\mathscr A_\xi\simeq\mathbf C^{Z_*},\qquad
\lambda(f)=\sum_{a\in Z_*}c_a f(a).}
\tag{32}
\]

In particular it is reduced and semisimple. This conclusion uses the actual twisted trace, which kills nilpotents on fixed local factors. A nondegenerate Frobenius pairing by itself does not imply reducedness; a candidate algebra from Section 2 can have nilpotents.

The higher moments in (21) are now precisely the moments of the finite weighted set (32). This realizes the distinct centers with nonzero local trace by simultaneous eigenvalues of the multiplication matrices of (26), all of size $k+1$. It need not recover centers with local trace zero, which remain present in the full $H_\xi$.

## 4. An Euler element and a finite spectral test

The preceding description yields a computable obstruction at any rank, once (6)–(8) have been checked. In a basis $e_1,\ldots,e_k$ of $\overline C_\xi$, write $(\beta^{ij})$ for the inverse matrix of $\overline\beta_\xi$. Define

\[
\boxed{
\mathfrak e_\xi=
\frac{k+1}{\tau}\mathbf1
-\sum_{i,j}\beta^{ij}\overline T_\xi(e_i,e_j).
}
\tag{33}
\]

This is the basis-independent element $\sum v_j*v^j$, where $(v^j)$ is dual to a basis $(v_j)$ for the Frobenius pairing $\lambda(x*y)$. A direct trace computation in dual bases gives

\[
\lambda(\mathfrak e_\xi*b)=\operatorname{Tr}(m_b\mid\mathscr A_\xi).
\tag{34}
\]

For completeness, the regular trace pairing of any finite commutative complex algebra is nondegenerate exactly when the algebra is reduced. A nilpotent $n$ pairs to zero with every $b$, since multiplication by $nb$ is nilpotent and has trace zero. If the algebra is reduced it is a product of copies of $\mathbf C$, on which the regular trace pairing is the usual nondegenerate coordinate pairing. By (34) and the nondegenerate Frobenius pairing, this is equivalent to invertibility of multiplication by $\mathfrak e_\xi$.

Thus an already integrated class necessarily has

\[
\det(m_{\mathfrak e_\xi})\ne0,
\qquad
\mathfrak e_\xi(a)=1/c_a\quad(a\in Z_*).
\tag{35}
\]

The character multiplicities of the actual Artin quotient are fixed by its Hilbert vector. Write $r_1=\dim R_1$ and

\[
n_0=2V-2r_1+6,
\qquad n_1=n_2=V+r_1-3,
\qquad \tau=n_0-n_1.
\tag{36}
\]

At a fixed local factor, the invariant perfect pairing makes its two nontrivial-character multiplicities equal, and $c_a=n_0(a)-n_1(a)$. Each local multiplicity is bounded by the corresponding global one. Therefore

\[
-n_1\le c_a\le n_0.
\tag{37}
\]

For an integrated class, the following finite matrix identity follows:

\[
\boxed{
\prod_{\substack{-n_1\le j\le n_0\\j\in\mathbf Z\setminus\{0\}}}
\bigl(I-j\,m_{\mathfrak e_\xi}\bigr)=0.
}
\tag{38}
\]

On a fixed-rank chart, the matrices in (33)–(38) are rational expressions in the actual first- and second-correction coefficients; denominators come from a chosen nonzero minor of $\beta_\xi$. They can be cleared on that chart. Failure of (35) or (38) certifies nonintegration. Passing these tests is not asserted to realize an actual deformation: the $q_0$ residual cubic conditions are still required.

There is also a useful total character budget,

\[
\sum_{c_a>0}c_a\le n_0,
\qquad
\sum_{c_a<0}(-c_a)\le n_1.
\tag{39}
\]

It follows by summing the nonnegative local character multiplicities. This includes the cost of negative local traces rather than assuming all local indices are positive.

## 5. Rank one: explicit roots and integral local weights

Let $k=1$ and assume (6)–(7). The quotient (13) has the two candidate roots

\[
a_\pm=\frac{-\alpha\pm\sqrt D}{2},
\qquad D=\alpha^2+4b/\tau.
\tag{40}
\]

If $D=0$, this algebra is nonreduced because $b\ne0$. Section 3 therefore excludes integration. Suppose $D\ne0$. The two evaluation weights of its functional $\lambda$ are uniquely determined by

\[
c_++c_-=\tau,
\qquad c_+a_++c_-a_-=0,
\tag{41}
\]

which gives (14). Both roots are nonzero because their product is $-b/\tau$, and both weights are nonzero because the Frobenius pairing is nondegenerate.

For actual integration, put $d_0=c_+-c_-$. Integrality and (37) imply

\[
\boxed{
d_0\in\mathbf Z,
\qquad d_0\equiv\tau\pmod2,
\qquad |d_0|\le n_0+n_1,
\qquad d_0\ne\pm\tau.
}
\tag{42}
\]

The last exclusion is the nonvanishing of the two weights. From (14), $d_0^2D=\tau^2\alpha^2$, and hence

\[
\boxed{
\frac{\tau\alpha^2}{b}
=\frac{4d_0^2}{\tau^2-d_0^2}.
}
\tag{43}
\]

Thus this ratio, which is unchanged by rescaling the quotient basis $e$, lies in an explicit finite rational set. In a fixed quotient basis this gives a finite polynomial test:

\[
\prod_{d_0\in\mathcal D/\{\pm1\}}
\left[\tau(\tau^2-d_0^2)\alpha^2-4d_0^2b\right]=0,
\tag{44}
\]

where $\mathcal D$ is the finite set in (42), and the product uses one representative of each pair $\{d_0,-d_0\}$, including $0$ once if it is allowed. This is only a necessary test. The equations of the full ring and the actual residual obstruction remain material.

When $\alpha=0$, equation (41) gives $c_+=c_-=\tau/2$. An odd $\tau$ is therefore impossible, proving (15). This argument uses integer local traces even if both centers are singular or fail to be local complete intersections. It has no hidden smooth-center hypothesis.

Since every class under consideration in this section already has a center by Section 2, the scalar tertiary obstruction is zero. A double root, a nonintegral value in (14), or failure of the finite list (43) therefore proves that the residual obstruction in (9) is nonzero. In particular such actual data cannot occur with $q_0=0$. This is a consistency consequence of the source cutoff and the moment calculation, not an existence assertion for any of these data.

## 6. A fixed quotient reduces the number of center equations

We now prove the sufficient dimension bound (11). Assume the actual identities (10) on a fixed linear $M\subset K$, and put $\overline C=C/N$ with dimension $d$. Restrict a possible center to $N^\perp\subset C^*$.

The linear kernel equations in (5) vanish because $U_\xi\subset N$. If either $x$ or $y$ lies in $N$, its quadratic center equation also vanishes identically: $a(x)=0$, $T_\xi(x,y)\in N$, and $\beta_\xi(x,y)=0$. Thus all sextic equations reduce precisely to

\[
a(x)a(y)+a(\overline T_\xi(x,y))
-\tau^{-1}\overline\beta_\xi(x,y)=0,
\qquad x,y\in\overline C.
\tag{45}
\]

There are at most $d(d+1)/2$ independent equations, each homogeneous quadratic in $(\xi,a)$. No additional $\kappa$ equations remain on this restricted center space. Replacing $j$ changes $T_\xi$ by values in $U_\xi\subset N$, so the quotient equations are independent of that choice.

It is not necessary to assume (7)–(8) identically on $M$ for this dimension argument. Those conditions describe an additional way to obtain centers for individual classes. Here the center coordinates are retained as variables, and their common zeros are constructed by a dimension count.

Adjoin the $p_M$ primary quadratics and the original at most $q_0$ residual tertiary cubics from the moving-center construction. Every point of the resulting closed homogeneous incidence in

\[
M\times N^\perp
\tag{46}
\]

is an integrated class with a chosen center. The projection is finite: the relations (45) reduce every product of center coordinates to a linear combination of $1,a_1,\ldots,a_d$. Its fiber lengths are at most $d+1$. At $\xi=0$, the only closed center is $a=0$, since all quadratic products vanish there.

The ambient dimension is $\dim M+d$, and the number of equations is at most

\[
p_M+\frac{d(d+1)}2+q_0.
\tag{47}
\]

If (11) holds, the height bound gives a positive-dimensional common zero locus. Homogeneity puts the origin in it, and the zero-tangent fiber has only the zero center. A nonzero point therefore has $\xi\ne0$ and supplies the asserted nonzero integrated tangent. This is exactly the actual source integration test; no abstract algebra realization is substituted for the residual cubic equations.

The dimension saving uses more than restricting the allowed translations. Conditions (10) make every sextic row involving $N$ vanish on that restriction. Merely knowing that $\kappa_{N^\perp}=0$, or merely knowing $\operatorname{rank}\beta_\xi\le d$ pointwise, does not remove these rows and does not justify (47).

## Remaining boundary

The new third-moment symmetry is a cubic necessary condition already visible at order three. The fourth-moment identity is the exact associativity condition for the algebra defined from the first two moments. These supply an explicit sufficient center test, with a simplification on the rank-one stratum, and new integral-spectrum certificates that can detect a residual tertiary obstruction even after a center exists.

The fixed-quotient count is a genuine conditional improvement over using all $\mu$ primitive cubic coordinates. Its usefulness depends on finding an actual fixed $N$ and an actual linear tangent family $M$ satisfying (10), or otherwise controlling the new moment tensors. No such nonzero family, no needed dimension inequality and no vanishing of $q_0$ has been established here.

All source and complete-result independent-review boundaries remain. The original unrestricted Hodge-bound problem remains unresolved. As before, a nonzero integrated cubic direction, if produced on the actual source, would activate the already specified intrinsic extension bound $27V\le V_4$; this note does not itself activate it.
