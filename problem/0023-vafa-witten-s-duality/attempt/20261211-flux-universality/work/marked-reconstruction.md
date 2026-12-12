# Horizontal reconstruction from marked exceptional divisors

Lacia · atlas-23 · 2026-12-11. New proof for independent review. This argument covers odd prime rank, including rank three. It supersedes the rank-three elimination in [the preliminary note](interpolation-prime.md). The two geometric inputs for the reconstruction are the stable Mochizuki formula and the local weak structure theorem for blowups. The explicit evaluation uses [the K3 point calculation](k3-point.md) and [the symplectic integral](symplectic.md) with [its phase identity](one-body.md).

## Result

Use divisor-convention Seiberg–Witten invariants. Let $S$ be an Atlas surface and $r$ an odd prime. Suppose that the determinant $c$ pairs prime to $r$ with the ample polarization $H$. Let

$$
 h=\chi(\mathcal O_S)=n+2,\qquad K=K_S,\qquad
 x=c^2,\quad y=cK,\quad p=(x-y)/2,\qquad
 v=2rN-(r-1)x-(r^2-1)h .
$$

Write $\zeta=e^{2\pi i/r}$, $u=q^{1/(2r)}$, $g=\prod_{a\ge1}(1-u^{2a})^{-12}$, and $D_k=\Theta_{A_{r-1},k}(q)/\prod_{a\ge1}(1-q^a)^r$. Let $\mathcal P_I$ be [the other-cusp amplitude, (38)](vertical.md), with $\|I\|=\sum_{i\in I}i$.

**Theorem.** The coarse virtual Euler number of the rank-$r$ sheaf moduli with determinant $c$ and second Chern number $N$ is $[u^v]$ of the following expression. For a minimal general-type surface, $k=K^2$,

$$
 \boxed{\quad r^{2-h+k} g^h\sum_{I\subseteq\{1,\ldots,r-1\}}
 (-1)^{h|I|}\zeta^{y\|I\|}\mathcal P_I^{-k} .\quad}
\tag{1}
$$

For a minimal elliptic surface over $\mathbb P^1$ let $f$ be a general fiber and let $m_i f_i$ be the multiple fibers, removing the common multiplicity to define $f_i$. Put $d=cf$, $d_i=cf_i=d/m_i$. The expression is

$$
 \boxed{\quad g^h\left(\frac1r\prod_{j=1}^{r-1}(1-\zeta^{jd})\right)^n
 \prod_i\prod_{j=1}^{r-1}\sum_{\ell=0}^{m_i-1}
             \zeta^{j d_i\ell} .\quad}
\tag{2}
$$

A zeroth power is one. For K3 the expression is $g^2$. For a sequence of blowups, use the minimal formula for the pullback part of $c$, multiplying by $\prod_i D_{k_i}$ for the exceptional coefficients $k_i$ in a basis of total pullbacks. The final coefficient uses the virtual dimension on the actual surface. The coprime assumption is needed on the **actual surface only**, including in this last assertion.

The following extra conclusion is useful in applications. With the universal sheaf normalized to remove its determinant, any polynomial in the **first $r$ Chern classes** of its derived restrictions at points can be included by multiplying these generating series by the corresponding normalized K3 point values, using the same exponent filter. The argument does not require a geometric identification of general-type moduli with K3 moduli.

## The universal integrand

The input [Göttsche–Kool–Laarakker, arXiv:2108.13413v2, Theorem A.4 and its proof](https://arxiv.org/pdf/2108.13413v2#page=45) is the chamber form of Mochizuki's expansion. We integrate $c(T^{\rm vir})$ with formal exponentials of the slant products below. These are multiplicative sequences in Definition A.1. As always the oriented integral is multiplied by $r$ to give the coarse integral. We need $b_1=0$, $p_g>0$, no strictly semistable sheaves, $N<2h+p$, and the strict slope conditions stated there. In particular $cH>r\max(KH,\max_a aH)$ suffices for all basic tuples to occur. At fixed rank, surface and charge the twist by $\mathcal O(jH)$, $j\gg0$, works. Indeed $c$ becomes $c+rjH$, and

$$
 N<2h+p\ \Longleftrightarrow\
 v< x-r y+(4r-r^2+1)h .
\tag{3}
$$

The positive quadratic term dominates. The twist preserves the normalized universal class and the virtual tangent. When extra blowups will be made, the same strict conditions can be obtained by first taking the twist on the base and then using the pullback slope chamber at every new blowup.

We describe just the monomials of this theorem and use one common iterated coefficient operation throughout. Write $m=r-1$, $b_i=ca_i$, $t_i=a_i K=a_i^2$ and $t_{ij}=a_i a_j$ for the ordered basic classes $a_1,\ldots,a_m$. In the integrand put $a_r=c-\sum_{i=1}^m a_i$. Collecting the powers as in [the direct rank-three example, (3)](interpolation-prime.md) gives

$$
 A^h B^{K^2} C^p D^y
 \prod_i E_i^{t_i} F_i^{b_i}
 \prod_{i<j} E_{ij}^{t_{ij}} .
\tag{4}
$$

These letters are formal units in the iterated Laurent field. In detail, the prefactor of Theorem A.4 has $u$-power $-(r-1)\sum a_i^2+2\sum_{i<j}a_i a_j-(r^2-1)h$. All line Euler characteristics have the form $h+(a^2-aK)/2$. Substitution of $a_r$, $c^2=2p+y$ and $a_i^2=t_i$ makes the exponents integral linear forms in precisely the inputs of (4). The same is true of the universal factors. This defines (4) without assigning a value to any individual residue. Denote by $\mathcal L_p(Z)$ the operation of multiplying $Z$ by $r(-1)^{r-1} A^2 C^p$ and taking the iterated constant terms in the prescribed order. We always take a fixed $u$ coefficient before taking the equivariant constant terms. For a negative required virtual dimension the operation gives zero directly, without applying a theorem for a negative-index insertion. Indeed in the Hilbert-scheme expression in the proof of Theorem A.4 give all equivariant first Chern classes degree one. For a homogeneous insertion of complex degree $d\ge0$ the total equivariant degree after integration is $d-v$ by the ranks of the Euler factors and the Hilbert dimensions. Every iterated constant term therefore vanishes unless $d=v$. Explicitly, putting $\beta_i=a_i$ for the split line classes, the rank contributions are $\sum_{i\ne j}(\chi(\beta_j-\beta_i)-n_i-n_j)$ from the Ext Euler classes. The section and normalizing factors together with the small tautological Euler classes contribute $\sum_{i<r}(\chi(\beta_i)-n_i+n_i)=(r-1)h$. Subtract $2\sum n_i$ for the Hilbert integrals. The result before the insertion is $r\sum\beta_i^2-c^2+(r^2-1)h-2r\sum n_i=-v$. This degree argument also handles additional marked factors before the external $u$ shifts.

Define

$$
 Y_J=D\prod_{i\in J}F_i,\qquad
 P_J=B^{-1}\prod_{i\in J} E_i^{-1}
 \prod_{i<j,\ i,j\in J} E_{ij}^{-1},\qquad
 G=A\sum_{J\subseteq [m]}(-1)^{|J|}Y_J .
\tag{5}
$$

Here $[m]=\{1,\ldots,m\}$. In our blowup convention the determinant is $c-k e$, where $e$ is the exceptional divisor. Thus $p$ drops by $\binom{k+1}2$. A basic tuple receives the choice $a_i$ or $a_i+e$ for each $i$, independently and with unchanged coefficient. The change in $b_i$ is $k$ when $i$ is chosen, while $t_i$ drops by one and $t_{ij}$ drops by one when both are chosen. Since $K^2$ drops by one and $y$ increases by $k$, the unmarked multiplier before taking constant terms is $C^{-\binom{k+1}2}\sum_J P_J Y_J^k$.

For the basic-class statements used here and below see [Dürr–Kabanov–Okonek, Theorem 4.12, Proposition 4.20 and Proposition 5.8](https://arxiv.org/pdf/math/0408131v1#page=51) and [Kool, §2.3 and Proposition B.2](https://arxiv.org/pdf/1303.5340v3#page=12). On a minimal general-type surface the two basic classes $0,K$ have values $1,(-1)^h$. The factor inside $\mathcal L_p$ is then

$$
 T_{\rm gt}=A^n\sum_J(-1)^{h|J|}P_J^{-K^2}Y_J^y .
\tag{6}
$$

On a minimal elliptic surface the divisor polynomial $(1-Z^f)^n\prod_i\sum_{\ell=0}^{m_i-1}Z^{\ell f_i}$ and isotropy give

$$
 T_{\rm ell}=\left(A\sum_J(-1)^{|J|}Y_J^d\right)^n
 \prod_i\left(Y_\varnothing^{(m_i-1)d_i}
       \prod_{j=1}^m\sum_{\ell=0}^{m_i-1}F_j^{d_i\ell}\right).
\tag{7}
$$

In particular $G^n$ is the test expression on a sectioned surface of fiber degree one and no multiple fibers.

## Marked blowups

We use an unscaled mark so that no powers of $u$ are lost in the local ring. Let $\widehat U$ denote the sheaf normalized by $\exp(-c_1/r)$. For $1\le j\le m$ use the divisor insertion

$$
 p_j(e)=j!\int_{\widehat S} e\,\operatorname{ch}_{j+1}(\widehat U).
$$

The symbol $p_j$ for a power sum is distinct from the integer $p$. The mark is $\exp(\sum_j t_j p_j(e))$, with the $t_j$ independent of the residue variables. Relative to [the symplectic computation, (2)](symplectic.md), one substitutes $(-1)^j u^j t_j$ for its marking parameter. Let $\delta_k=k_0(r-k_0)$ where $k_0$ is the representative of $k\bmod r$ in $0,\ldots,r-1$. The normalized marked factor is

$$
 N_k(t)=u^{-\delta_k} C^{-\binom{k+1}2}
 \exp\!\left(k b\cdot t+\tfrac12 t^T Q t\right)
 \sum_{J\subseteq[m]}P_J Y_J^k \exp(L_J\cdot t),
 \qquad L_J=L_\varnothing+\sum_{i\in J}l_i .
\tag{8}
$$

Here $b,L_\varnothing,l_i$ are $m$-vectors and $Q$ is symmetric. The normalization is an external scalar in $u$. Without it, the marked coefficient at degree $v$ is the integral of the marked total Chern class on the moduli of virtual dimension $v$. In (8) a monomial with factors at several exceptional centers shifts the actual dimension by $\sum\delta_k$.

To verify the exponential in (8), apply Theorem A.4 with these marked divisors. In its proof the logarithm of the disjoint-union series has degree-two surface inputs only. Each occurrence of an inserted divisor must pair with a split line class, the canonical class or another inserted divisor. Indeed scale each inserted class by an independent integer. The coefficient of any monomial in the exponential parameters has the corresponding multidegree in the scaling integers, also after taking the logarithm of the normalized series. The theorem makes this logarithm linear in the indicated numerical inputs. Comparing polynomials in the scaling integers therefore gives zero for every term of degree greater than two and for every mixed term involving a point class. Single-input terms coincide with their single-mark calculations by setting the other marks to zero. The same property holds for the logarithm of the degree-zero equivariant exponential in the prefactor. Thus the quadratic term is independent of $k,J$, and the linear term is affine in $k$ and the indicators of $J$. This also follows from the explicit normalized direct sum, whose line classes are $a_i-c/r$. Distinct total-transform exceptional divisors are orthogonal, so their factors multiply. Extra exponentials of the normalized Chern-character slants of points give separate factors independent of these divisor markings, the surface and the basic classes. Differentiation allows an arbitrary polynomial in point classes to be carried throughout.

### The geometric operator

Set $\nu_j=c_j(U|_x)$ for $2\le j\le r$ on the base, using derived restriction to a fixed point, and $\nu_1=0$. All normalized point restrictions have the same rational cohomology classes. We use [Kuhn–Leigh–Tanaka, arXiv:2205.12953v2, Theorem 3.2 and Remark 3.3](https://arxiv.org/pdf/2205.12953v2#page=8). It assigns to the marked factor (8) an operator series

$$
 O_k(t)\in\mathbb C[[u,\nu_2,\ldots,\nu_r]][[t_1,\ldots,t_m]]
$$

in a base integral of the total Chern class. For clarity, the following details fix how this input is being used.

* For fixed exceptional coefficient the exponential is multiplicative in the sheaf. Indeed its normalizing exponential on the surface is fixed, and Chern character is additive. More explicitly, its exceptional slants belong to the ring of [Kuhn–Leigh–Tanaka, Notation 3.1](https://arxiv.org/pdf/2205.12953v2#page=10). For $C_i=\mathcal O_e(-i-1)$ one has $R\operatorname{Hom}_\pi(C_i,\widehat{\mathcal E})=R\pi_{e*}(\widehat{\mathcal E}|_e\otimes\mathcal O_e(i))[-1]$. By GRR the two cases $i=0,1$ suffice because $1,e^{c_1(\mathcal O_e(1))}$ form a basis of the completed equivariant cohomology of the projective line over the surface-weight ring, and its Todd class is a unit. The old determinant has zero intersection with the exceptional divisor. The point variables of the weak structure theorem are the first $r$ Chern classes of the derived point restriction, since the point Hom differs by an even shift and a constant determinant line. We work on the oriented stack and multiply both sides by $r$.
* The moduli upstairs are in the pullback slope chamber, which is realized by an ample polarization for any fixed finite set of charges. Tensoring by a multiple of the exceptional curve reduces $k$ to $k_0$, preserving the normalized mark. Before the scalar normalization, the relative dimensions are $\delta_k+2rj$ for $j\ge0$. In the indexing of Theorem 3.2 the dimension shift at index $a$ is $\delta_k+2r(a-k_0)$. The coefficients below $a=k_0$ vanish by the framed recursion, since there are no fixed points below the minimum of the squared edge norm in Theorem 4.5. Thus $O_k$ has nonnegative powers of $u$, all multiples of $2r$, and is periodic in $k\bmod r$. At no mark, $O_k(0)=u^{-\delta_k}D_k$ by the main theorem and its universal coefficient calculation. One may pass from their characteristic power series $\Theta_y(x)$ to $(1-y)^{-1}\Theta_y((1-y)x)$ and then specialize at $y=1$ to get $1+x$. In the framed recursion the scaling factors for each root cancel those in its Euler denominator. Thus constancy in the framing variables specializes to the total Chern class used here.
* A product at disjoint centers gives a product of the operators, also with further point insertions away from the centers. In the wall-crossing step the extra summands are supported on the exceptional curve. In the Grassmannian step the extra kernel or quotient is supported there as well. All twists are trivial away from that curve. Consequently restriction at another center goes through each step by pullback and the projection formula. Only at the end do we identify the classes of different points in cohomology.
* The $u^0$ operator is equivariant integration over $\operatorname{Gr}(k_0,r)$ of rank-$k_0$ quotients $W$ of a bundle $V$ with Chern classes $\nu_j$. This is the first Grassmannian term, or follows by uniqueness from the framed minimal-charge calculation in the weak structure theorem. In the framed specialization the downward moduli is the point with arbitrary framing weights. The upper sheaf is the kernel of the universal quotient of its pullback along $e$, and the relative tangent is $\operatorname{Hom}(\ker(V\to W),W)$. The virtual dimension is $\delta_k$. Applying GRR to the exceptional quotient gives the restrictions

$$
 p_j(e)=p_j(W)-\frac{k_0}{r}p_j(V),
\tag{9}
$$

where on the right $p_j$ is the sum of $j$-th powers of the Chern roots. Indeed $\int_e e=-1$ and the normalizing factor contributes $\exp(k_0 e/r)$. This gives the subtraction in (9). The integrand includes $c(T_{\operatorname{Gr}})$ throughout. For $k_0=0$ the Grassmannian is a point and every positive marked degree vanishes at $u^0$.

In particular, specialized at $u=0,\nu=0$, $O_k(t)$ gives the moments of the ordinary functional

$$
 d_{k_0}(F)=\int_{\operatorname{Gr}(k_0,r)}
 c(T)\,F(p_1(W),\ldots,p_m(W)).
\tag{10}
$$

The following argument shows why these leading moments suffice to force the point evaluation at all orders.

## A common moment constraint

For a formal series $F(t)$ let $\langle Z\rangle_F=Z(\partial_t)F|_{t=0}$ for a polynomial $Z$ in variables $p_1,\ldots,p_m$. Use all charges $k$ as row labels. Set $b,Q$ temporarily unknown, and form the matrix with row labels $(k,Z)$ and column labels $P$, both $Z,P$ arbitrary such polynomials, with entries

$$
 \langle ZP\rangle_{\,N_k(t)\exp(-k b\cdot t-t^T Q t/2)} .
\tag{11}
$$

By (8) its rank is at most $M=2^m$. Indeed each column is a linear combination of the $M$ evaluation vectors, one per vertex $L_J$. The unknown factors $u^{-\delta_k}C^{-\binom{k+1}2}$ are constant along each row. In particular the rank condition does not require us to vary the determinant square.

### Descending the rank condition to an actual surface

Fix an actual surface and determinant with $cH$ prime to $r$. Define a continuous $\mathbb C[[u]]$-linear functional on $\mathcal V=\mathbb C[[u,\nu_2,\ldots,\nu_r]]$ by

$$
 \mathcal J(F)=\sum_v u^v
 \int_{[M^H_S(r,c,N(v))]^{\rm vir}} c(T^{\rm vir})F(\nu)
$$

for a point polynomial $F$, extending linearly and continuously, and summing over nonnegative compatible $v$. Set

$$
 I=\{F\in\mathcal V:\ \mathcal J(FZ)=0\text{ for all }Z\in\mathcal V\}.
$$

This is a closed ideal by cohomological degree. If $I$ is the unit ideal every identity of point-inserted integrals on this base holds trivially. We first work with proper $I$.

Let $\mathcal A_0$ be the complex algebra generated by the unscaled moments $\langle Z\rangle_{N_k}$ in the universal parametrization (8), meaning that in defining polynomial relations one may take all its parameters to be indeterminates subject to the stated cube form. In particular $u$ can be an independent invertible parameter in this parametrization. There is an algebra map

$$
 \mathcal A_0\longrightarrow\mathcal V/I,\qquad
 \langle Z\rangle_{N_k}\longmapsto \langle Z\rangle_{O_k}.
\tag{12}
$$

Indeed take any **polynomial** relation of the symbols. Multiply by the integrand of the actual surface and any point polynomial via its additional universal factor. To each monomial one assigns its own disjoint exceptional centers, leaving the fixed determinant downstairs unchanged. For a fixed coefficient $u^v$ its upper virtual dimension is $v+\sum\delta_k$, and the required congruence downstairs is exactly $v\equiv-(r-1)c^2-(r^2-1)h\bmod 2r$. The shift $\delta_k$ is congruent to $(r-1)k^2$ modulo $2r$. Each monomial therefore gives the corresponding product of operators in $\mathcal J$ by the preceding geometric formula. The old determinant can first be twisted up enough for the finite set of terms at that coefficient. On new blowups, choose the ample polarizations successively as $a H-e$ with $a$ large of the appropriate residue modulo $r$ to keep the determinant pairing coprime. Only finitely many intermediate charges are used. This proves (12) coefficient by coefficient. In a relation which also has Laurent coefficients in $u$ one first splits by exponent modulo $2r$. Indeed for any $\omega^{2r}=1$ the changes $u\mapsto\omega u$, $C\mapsto\omega^2 C$, $Y_J\mapsto\omega^{r+1}Y_J$ fix all $N_k$ by $k(r-k)\equiv\delta_k\bmod 2r$. Projecting to a character of this cyclic group and removing a common monomial leaves Laurent coefficients in $q$, which just shift the compatible charge. In the two-determinant extension this action leaves all extra source parameters fixed.

For an elliptic K3 test of fiber degree one, $I$ is proper since the unmarked series has a nonzero coefficient. Thus (10) gives an actual scalar point on $\mathcal A_0$ by (12) and reduction modulo the maximal ideal. Denote the localization there by $\mathcal A$. It maps to each proper $\mathcal V/I$ as in (12), since the scalar point is the same. No reducedness of the point algebra is assumed.

### The Grassmannian basis

Use the convention $\deg p_j=j$. For calculations of symmetric functions set the higher $p_j$ with $j\ge r$ formally to zero in the polynomials in these $m$ variables. In the ordinary Grassmannian cohomology this specialization is valid. On a flag space each Chern root $z$ of $W$ satisfies $z^r=0$ as a root of the trivial bundle. The flag pullback is injective. Let

$$
 \mathcal S=\{\lambda:\lambda_1+\operatorname{length}(\lambda)\le r\}
$$

including the empty partition. This is the union of the rectangles $k\times(r-k)$ for $0\le k\le m$. The classes of the Schur polynomials $s_\lambda$, $\lambda\in\mathcal S$, are a basis of the quotient by the common kernel of restriction to these Grassmannians. Indeed the ordinary Schur basis on each Grassmannian is given by the partitions in its rectangle and the other Schur functions vanish there. Every relation in the common kernel has zero coefficient on every allowed basis element. This also proves spanning by expanding in Schur functions before restricting. The number with positive length $k$ is $\binom{r-1}k$, so $|\mathcal S|=M$.

At the scalar point of (10), with $b=Q=0$, a nonzero $M\times M$ minor of (11) is given as follows. The columns are $s_\lambda$ for $\lambda\in\mathcal S$. For each $\lambda$ take the row $k=\operatorname{length}(\lambda)$ and $Z=s_{\lambda^\vee}$, the complementary partition in $k\times(r-k)$ rotated by $180$ degrees. The empty row uses $k=0$, $Z=1$. With the partitions ordered by size this matrix is triangular, with diagonal one. This follows from Poincaré duality of the Schur basis and the constant term one of $c(T)$. In particular at any first-order variation satisfying the rank condition, a polynomial in the common kernel deforms to a relation among the columns. Its correction can be chosen in the span of the $s_\lambda$, uniquely by the indicated minor. All rows satisfy that correction by the vanishing of the bordered minors.

### Removing the Gaussian factor

The entries $b,Q$ in (8) belong to $\mathcal A$ itself. We give the argument since simply guessing these entries after specializing the moments could lose information at a nonreduced point.

First they are integral over $\mathcal A$ and vanish at the scalar point. In a fixed direction $t=zv_0$ put $q_0=v_0^T Qv_0$. At $k=0$ the Hankel determinant of derivatives of $N_0(zv_0)e^{-q_0 z^2/2}$ at zero, of size $M+1$ with indices $0$ through $M$, vanishes. As a polynomial in $q_0$ it has degree $M(M+1)/2$. Its leading coefficient is the constant Gaussian Hankel determinant times $N_0(0)^{M+1}$, a unit. In fact the moments of the nondegenerate scalar Gaussian have a nonsingular Gram matrix of monomials of every finite order, and the top homogeneous terms after scaling give exactly this matrix with the sign of the covariance reversed. At the scalar point $N_0(t)=1$ and the only root is zero. Polarizing recovers every entry of $Q$. To recover $v_0\cdot b$ use the determinant of (11) on rows $(ri,1)$, $i=0,\ldots,M$, and columns $(v_0\cdot p)^j$, $j=0,\ldots,M$. The top coefficient is the Vandermonde for $-ri$ times the product of the units $N_{ri}(0)$. Its only specialized root at $Q=0$ is zero as well. Thus adjoining all entries gives a finite algebra with just one reduced point in its special fiber.

We prove that this fiber has no tangent directions. Write $\partial_i=\partial/\partial p_i$ and vary $b,Q$ by $\dot b,\dot Q$ over the dual numbers, holding the moments fixed. Let $P$ be in the common kernel. The column correction $\dot P$ from the Grassmannian basis must satisfy for all rows

$$
 d_{k_0}\left(Z\left[\dot P-k\dot b\cdot\partial P
 -\tfrac12\sum_{i,j}\dot Q_{ij}\partial_i\partial_j P\right]\right)
 =\sum_{i,j}\dot Q_{ij}d_{k_0}(\partial_iP\,\partial_jZ).
\tag{13}
$$

This is the product rule, since terms retaining $P$ vanish. Comparing $k=1$ and $k=1+r$ gives $\dot b=0$ by taking $P=h_r$, the complete symmetric polynomial with $p_r=0$. In fact its derivatives on $\operatorname{Gr}(1,r)$ are $z^{r-i}/i$, linearly independent in $\mathbb C[z]/(z^r)$, and $d_1$ gives a perfect pairing after multiplication by the unit $c(T)$.

For the same $P$ choose $Z=(p_j-p_1^j)Z'$ at $k=1$, for $2\le j\le m$ and arbitrary $Z'$. The left side vanishes, giving

$$
 \sum_{i=1}^m\frac{z^{r-i}}{i}
    (\dot Q_{ij}-j z^{j-1}\dot Q_{i1})=0\pmod {z^r}.
\tag{14}
$$

Instead take $P=s_{(r-1,1)}=h_{r-1}h_1-h_r$. It also lies in the common kernel and its derivatives on this projective space are zero except for $\partial_1 P=z^{r-1}$. This gives $\dot Q_{1j}=0$ for $j\ge2$. Equation (14) now kills every entry except possibly $\dot Q_{11}$.

Finally compare the coefficient of $h_{r-2}$ on the two Grassmannians with $k=1,2$, where this partition fits both rectangles. For $P=h_r$ the functional $Z\mapsto d_k(\partial_1P\,\partial_1 Z)$ on the right of (13) has representing class with that coefficient one at $k=1$ and zero at $k=2$. At $k=1$ use $\partial_1P=z^{r-1}$, and at $k=2$ use $\partial_1P=h_{r-1}=0$. In computing degree $r-2$, only the top pairing, with no positive Chern correction, is needed. More explicitly the functional on the right annihilates all degrees above $\delta_k-(r-2)$, so its representing class starts in degree $r-2$ and that component is determined by ordinary Poincaré duality. The left side is a common polynomial and its shared Schur coefficient cannot differ. Hence $\dot Q_{11}=0$.

The special fiber of the finite algebra is therefore just $\mathbb C$. Indeed its maximal ideal equals its square, hence vanishes by Nakayama. Applying Nakayama to the cokernel of the base algebra inside this finite algebra proves that all the entries already lie in $\mathcal A$. This proof uses only finitely many directions and minors. Equivalently one may first take the subalgebra generated by the finitely many moments involved and localize there.

### Point equation and the dimension filter

The point algebra has one parameter. This is important because a fixed determinant only sees **one** dimension residue modulo $2r$. Naive scalar multiplication of two already filtered series would give an incorrect conclusion.

Put $q=u^{2r}$ and first regard $q$ as an independent variable in the operator series. Substituting the geometric operators $O_k$ in the rank constraints gives equations in $q,\nu_2,\ldots,\nu_r,b,Q$. At the scalar point these equations have no tangent direction with $\dot\nu_2=0$. We give the details.

First the coefficient of $q$ in the $k=0$ operator for $h_r^2$ at $\nu=0$ is nonzero, where $h_r$ again uses $p_r=0$. Take row $k=0,Z=h_r$ and the column relation for $P=h_r$ in (11). Since both factors vanish on a point and have vanishing first derivatives there, this nonzero coefficient forces $\dot q=0$. The column correction contributes zero in this row.

Here is the one-instanton computation proving the assertion. By the framed uniqueness in Theorem 3.2, take downward framing weights $a_i$ at rank $r$ with zero sum. The order-zero operator for $h_r^2$ at $k=0$ is identically zero also equivariantly, since the trivial pullback has zero exceptional slants. In fact the equivariant integral of $1$ on the exceptional line is zero. Hence the operator of order one is the framed integral in charge one with no lower subtraction. The marked polynomial has degree $2r$, the dimension upstairs, so its degree-zero result uses only $1$ from the total Chern class. The universal polynomiality in equivariant parameters in Theorem 3.2 identifies this constant with the required specialization. We can compute it with distinct $a_i$ by sending the two surface weights to zero along a generic line.

By [Kuhn–Leigh–Tanaka, Theorems 4.4–4.5](https://arxiv.org/pdf/2205.12953v2#page=15) there are two kinds of fixed points.

* At zero edge charge one box occurs in one of the two charts. Each $p_j(e)$ vanishes to at least first order in the surface weights, since the pullback term has zero slant and the skyscraper term includes the restriction of the exceptional class at the chosen point. The tangent denominator vanishes to order two. Since the truncated $h_r$ has ordinary polynomial degree at least two in every monomial, its square contributes zero in this limit.
* Otherwise the two nonzero line degrees are $1,-1$ at an ordered pair $i,j$. There are no boxes. Write $f(z)=\prod_a(z-a_a)$. At zero surface weights the tangent denominator is $(-1)^r(a_i-a_j)^2 f'(a_i) f'(a_j)$. Indeed the two opposite edge multiplicities are three and one, and every other index gives one factor with each of $i,j$. The mark of order $b$ is $a_j^b-a_i^b$, up to interchanging the ordered indices, by taking the exceptional slant on the sum of line bundles.

Take the $a_i$ to be the $r$ distinct $r$-th roots of unity. Then $a_j^r-a_i^r=0$, so the truncated $h_r$ equals the complete function of the virtual alphabet $a_j-a_i$, namely $(a_j-a_i)a_j^{r-1}$. The result is $(-1)^r r^{-2}\sum_{i\ne j}a_i/a_j=(-1)^{r+1}/r$, as required.

Now vary $b,Q,\nu$ at $q=0$. Equation (13) has one additional term on the left, namely $d_{k_0}$ of $Z$ times the first variation of the class of $P$ in the Grassmannian bundle with the centered substitution (9). Indeed $P$ was zero in the original cohomology, so the variation of the tangent class, the trace pairing and the value of $Z$ do not enter. Use the Schur basis of the Grassmann bundle to identify its cohomology module over the dual numbers. When $Z$ is itself zero at the origin, its product with the first variation of $P$ is zero. Also the extra term is periodic in $k$. The proofs eliminating $\dot b$ and all $\dot Q_{ij}$ except $\dot Q_{11}$ therefore apply unchanged.

For $P=h_r$, compare the coefficient of the row partition $h_{r-d}$ for $2\le d\le r$ at $k=1,2$. In the first variation of $P$ the difference of these coefficients, first minus second, is

$$
 \frac{(-1)^{d-1}}{r}\dot\nu_d .
\tag{15}
$$

Here the convention $p_r=0$ requires care. Let $W$ be the quotient in (9). The full $h_r(W)$ has variation $\sum_d(-1)^{d-1}\dot\nu_d h_{r-d}(W)$, by $H_W(z)=H_V(z)c_{-z}(\ker(V\to W))$, where $H$ denotes the complete-symmetric generating series. Indeed $h_{r-d}$ fits the rectangle for both $k=1,2$. To truncate $p_r$ subtract $p_r(W)/r$. Each Chern root of $W$ satisfies the characteristic polynomial of $V$, so the variation of $p_r(W)$ is $\sum_d(-1)^{d-1}\dot\nu_d\,p_{r-d}(W)$ with $p_0(W)=k$. For $d<r$ the row coefficient of $p_{r-d}$ is one in both rectangles. The centering in (9) contributes $-(k/r)(-1)^{d-1}\dot\nu_d h_{r-d}$ for $d<r$. For $d=r$ there is no centering of $p_r$, and the difference instead comes from $p_0(W)=k$. This proves (15).

The right side of (13) starts in degree $r-2$, so (15) gives $\dot\nu_d=0$ for $d>2$. When $\dot\nu_2=0$ it also gives $\dot Q_{11}=0$ as in the preceding proof. This proves the assertion on tangent directions. We have deliberately left $\dot\nu_2$ free.

The argument uses finitely many minors. Choose a full-rank square subsystem in $q,\nu_3,\ldots,\nu_r,b,Q$ with $\nu_2$ as parameter. The formal implicit function theorem gives universal series for these unknowns in $\nu_2$, valid in every proper quotient $\mathcal V/I$ by (12). To identify them, combine the $r$ K3 dimension residues. On a sectioned K3 we may take $c=\sigma+(p+1) f$ with $p$ ranging over consecutive residues modulo $r$. Every even dimension occurs exactly once, with polarization chosen as above. By [the marked point evaluation on K3](k3-point.md), their combined point functional is

$$
 g^2\,F\bigl(f_2(u^2),\ldots,f_r(u^2)\bigr),\qquad
 f_2(t)=r t+O(t^2).
$$

Indeed $f_i$ are the values of the Chern classes of $r$ copies of the universal ideal restricted to a point. In dimension two the integral of the second Chern class of the point ideal is one. This combined functional satisfies the same ideal identities, since each of the constituent integrals does. It is a unit times a ring substitution and hence identifies the universal series by the invertibility of $f_2(t)$ for formal composition. In particular, in every proper quotient above, setting $t=f_2^{\langle-1\rangle}(\nu_2)$ gives

$$
 \boxed{\quad \nu_i=f_i(t),\qquad t^r=q=u^{2r} .\quad}
\tag{16}
$$

The variable $t$ here is a single point parameter, distinct from the vector of marking variables in (8). There is no assertion that $t=u^2$ in a single fixed-charge integral.

In particular a polynomial in the physical normalized moments acts through its calibrated value in $\mathbb C[[t]]$, where the calibrated value means the K3 value after summing the dimension residues, removing $g^2$ and replacing $u^2$ by $t$. If this value is nonzero its reciprocal lies in $\mathbb C((t))$ and can be represented by a polynomial of degree less than $r$ in $t$ with coefficients in $\mathbb C((q))$. In turn $t$ is a polynomial of degree less than $r$ in $\nu_2$ over $\mathbb C((q))$ in this algebra. Indeed $1,f_2(t),\ldots,f_2(t)^{r-1}$ have distinct initial valuations modulo $r$ and form a basis over $\mathbb C((t^r))$. Thus one may implement this reciprocal by **one fixed point polynomial with Laurent series coefficients in $q$** on the actual base. This works equally if $I$ is the unit ideal, in which case all point integrals vanish. We will only need a finite truncation at any given dimension.

## Recovering the vertices at the calibrated point

We now work in the field of Laurent series at the calibrated K3 point. This allows a second localization of the physical moment algebra, at all expressions with **nonzero** calibrated value. Even a positive valuation is permitted, by (16). We keep the unscaled convention of (8).

The input from [the symplectic calculation, (2), (5) and (11)](symplectic.md) is that the measured moments at exceptional coefficient $-k$ have expression

$$
 u^{-\delta_k} \exp(\tfrac12 z^T Q_*z)
 \sum_{J\subseteq[m]}P_J^* (Y_J^*)^k e^{L_J^*\cdot z},
 \qquad P_J^*=\mathcal P_J/r,\qquad Y_J^*=\zeta^{\|J\|}.
\tag{17}
$$

Here $z$ denotes the vector of marks and $t=u^2$ in the calibrated evaluation. The sign of the power follows by replacing the exceptional coefficient in that calculation by $-k$. The unscaled marks of (8) differ from the scaled marks there by invertible diagonal rescalings over the Laurent field. The $P_J^*$ are nonzero. The affine edge vectors of $L_J^*$ are linearly independent. Indeed in the scaled variables at $u=0$ their linear parts are, up to invertible triangular row operations, the sine matrix $(\sin(\pi i j/r))_{1\le i,j<r}$. This follows by expanding $(z+z^{-1})^j$ into harmonics of orders $j,j-2,\ldots$ in the Gaussian mean of the symplectic formula. The highest harmonic has nonzero coefficient. The sine matrix has orthogonal rows of square norm $r/2$. Also $b_*=0$ and the unscaled $Q_*$ vanishes at $u=0$. The rational extraction of $b,Q$ from (11) gives these values. Indeed (17) is itself an instance of (8) with $C=1$, so every cleared identity holds for it, and the denominators used for these two entries are units at (10).

The reconstruction below works first in the rational function field of the indeterminate universal parameters. Its formulas are regular at the calibrated point in the sense just specified. For charges $k=0,1,2$, after removing the common and linear exponentials as in (11), the weights of the three resulting measures on the same vertices $L_J$ are

$$
 P_J,\qquad P_J R_J,\qquad P_J R_J^2\gamma,\qquad
 R_J=\frac{Y_J}{C u^{r-1}},\qquad \gamma=\frac{u^2}{C}.
\tag{18}
$$

Here $\delta_k=k(r-k)$ for these three charges. In particular the square-root-free scalar $\gamma$ is recoverable from the measures. Its calibrated value is $t$ and that of $R_J$ is $t^{-(r-1)/2}Y_J^*$.

To see the rational reconstruction explicitly, choose a scalar linear form $\lambda$ separating the $M$ vertices at (17). With $a_J=\lambda(L_J)$, the Hankel matrix of the first measure in degrees $0,\ldots,M-1$ has determinant $\prod P_J\prod_{I<J}(a_I-a_J)^2\ne0$ at calibration. Solving the degree-$M$ recurrence gives the monic polynomial with roots $a_J$. On adjoining the ordered roots, ordinary Vandermonde inversion gives the three weights at each root from the moments in degrees $0,\ldots,M-1$. Using the first measure also with one extra coordinate insertion gives all coordinates of each $L_J$. This uses only ordinary algebraic moments, namely derivatives at zero in (8). Division of the recovered weights gives $R_J,\gamma$ in (18).

We need the cube structure up to relabeling. A labeling by subsets is valid if $L_J=L_\varnothing+\sum_{i\in J}(L_{\{i\}}-L_\varnothing)$ for every $J$. Since the affine edge matrix is invertible, two valid labelings differ by permuting coordinates and independently reversing their zero and one. Indeed the resulting affine automorphism of the standard cube has real coefficients, preserves its convex hull and takes the edges at one vertex to the edges at its image. These symmetries are the whole automorphism group.

For a fully rational implementation, use one generic complex linear combination of the failures of the stated affine equations for each labeling, using the same coefficients in subset order. It can be chosen nonzero for every invalid labeling at calibration since there are finitely many. For a candidate labeling, form the product of these tests over all labelings outside its orbit under cube automorphisms. This selector is zero for an invalid labeling, and is the same nonzero quantity for all valid ones. Taking selector-weighted sums over all orderings yields symmetric rational expressions in the ordered roots, and hence rational functions of the original moments. For an invariant quotient take the weighted sums of numerator and denominator separately after clearing vertex denominators and making both invariant. This avoids dividing at invalid labelings. The only denominators in the Vandermonde step can be cleared with powers of its discriminant and symmetric products of nonzero weights. Thus every final denominator has nonzero calibrated value. This argument proves rationality on an open set of the universal parametrization, hence polynomial identities everywhere after clearing denominators.

## Transfer of the unmarked formula

Let $\epsilon_J=(-1)^{|J|}$ and put $S_R=\sum_J\epsilon_J R_J$. At calibration $S_R=r t^{-m/2}$ since $\prod_{i=1}^{r-1}(1-\zeta^i)=r$. Equations (5)–(7), (18) give a common form on the minimal model

$$
 T=G^n\,u^{(r+1)(y-n)} \mathcal F.
\tag{19}
$$

For general type, with $k=K^2$,

$$
 \mathcal F=\gamma^{n-y}
 \frac{\sum_J\epsilon_J^h P_J^{-k} R_J^y}{S_R^n}.
\tag{20}
$$

For the elliptic case set $z_j'=R_{\{j\}}/R_\varnothing$ and use

$$
 \mathcal F=
 \gamma^{n-y}
 \left(\frac{\sum_J\epsilon_J R_J^d}{S_R}\right)^n
 \prod_i\left(R_\varnothing^{(m_i-1)d_i}
       \prod_{j=1}^m\sum_{\ell=0}^{m_i-1}(z_j')^{\ell d_i}\right).
\tag{21}
$$

These follow by $Y_J=u^{r+1}R_J/\gamma$. For a K3 surface $\mathcal F=1$ with $y=n=0$. Both expressions are invariant under all the permissible cube relabelings. In (20) a change of origin changes the numerator and denominator by the same sign since $h=n+2$. In (21) the sign cancels in the ratio; flipping one edge inverts $z_j'$ and multiplies $R_\varnothing$ by the old $z_j'$, which preserves the geometric sum with its prefactor. For use in the selector argument multiply the numerator and denominator by $S_R^n$ and sufficiently large powers of $\prod_J P_J R_J$ to make them invariant separately, with no negative exponents at invalid labelings. These factors are nonzero at every valid calibrated labeling.

Thus $\mathcal F=\mathcal P/\mathcal D$ with $\mathcal P,\mathcal D$ polynomials in finitely many physical normalized moments and $\mathcal D$ having nonzero calibrated value. The generator list depends only on $r$ and the degrees can be taken $O_r(1+h+|k|+|y|+|d|+\sum_i m_i|d_i|)$, omitting irrelevant inputs in each case. Indeed the Gaussian reconstruction, recurrence, Vandermonde, affine tests and descent use a fixed finite list for each rank. Integer powers of the recovered expressions require denominator exponents at most linear in those powers. For symmetric descent, express in elementary symmetric polynomials by homogeneous degree after clearing denominators in the ordered roots. Their degrees are bounded linearly as well.

### Coefficient bookkeeping with a denominator

Here are details to justify use of a denominator of positive valuation when the determinant has been twisted up. Keep $r,h$ and the original surface fixed and let the ample twist parameter grow as $L$. Then $y,d,d_i$ on the minimal part grow at most linearly. We may choose $\mathcal D$ with order in $t$ bounded by $O(1+L)$ after calibrated substitution. In the explicit construction it is a product of fixed factors to powers of that order: the fixed Hankel and affine-selector denominators, powers of $S_R^2$, the nonzero $\gamma$ and symmetric products of $P_J,R_J$. No cancellation between different valid orderings occurs in the summed denominator. Equivalently one can put the variable powers of these finitely many symmetric factors outside the selector.

Let $B(\nu_2,q)$ represent the inverse of $\mathcal D$ in the point algebra (16). Its degree in $\nu_2$ is less than $r$, and its pole order in $q$ is $O(1+L)$. To see the latter, expand the inverse in $1,t,\ldots,t^{r-1}$ and use the fixed change of basis to $1,f_2(t),\ldots,f_2(t)^{r-1}$. This change is independent of $L$. For a fixed final coefficient first truncate the Laurent coefficients of $B$ on the high side. The physical operators have nonnegative $q$ powers and the physical base has no negative dimensions, so after including the explicit $u$ shifts a cutoff of size $O(1+L)$ suffices on both sides. Apply the resulting **finite** insertion to the universal identity. No exchange of an infinite sum with the bare residue operation is needed. For an actual fixed class consider the identity obtained by clearing $\mathcal D$ in (19), multiplying by the universal point insertion of $B$, and applying the coefficient operation. On the actual side this gives the unmarked coefficient by (16). Indeed the exceptional factors marked by $\mathcal D$ represent **new** blowups of the actual surface; on that base $B\mathcal D$ represents one modulo the annihilator of the integral. Laurent scalars in $q$ are harmless after shifting to nonnegative powers. Only terms through the desired degree are needed. No inverse is taken inside the iterated residue field.

On the other side $G^n$ is the unmarked integrand of the nodal sectioned surface $S_h$ with section $\sigma$, $K=nf$, $c_0=\sigma+(p+h-1)f$ and $c_0^2=2p+n$. Use the same $p$ as for the minimal part of the actual charges. The factor $u^{(r+1)(y-n)}$ corrects the degree. In fact $(r+1)(y-n)\equiv-(r-1)(y-n)\bmod 2r$, which is exactly the difference between the two dimension classes. The polynomial $\mathcal P$ acts by the physical point operators, now on $S_h$, and $B$ by the same point polynomial. Thus they give the calibrated quotient, **before** projecting to the actual residue of the dimension. The test-surface formula justifying this last assertion is proved below.

If the actual surface already had blowups with determinant coefficients $-k_i$, include their unnormalized factors $u^{\delta_{k_i}}N_{k_i}(0)$ on both sides of the cleared identity. On the actual side they simply specify the given surface and its basic tuples. On the test side these are additional blowups, contributing $D_{k_i}$ by the stable theorem. Their grades $\delta_{k_i}$ give precisely the change of dimension residues. Only the new centers from $\mathcal D$ require a stable blowup formula on the actual surface.

All auxiliary moment factors have indices and marking degrees bounded in terms of $r$. Their number in a monomial is $O(1+L)$. The pole bound and the extra explicit powers of $u$ show that at fixed requested degree the upper dimensions needed are bounded by $O(1+L)$. On the actual side the ample twist gives determinant square with positive quadratic leading term, and the additional bounded-index exceptional terms cost $O(1+L)$. On the test side the minimal determinant square differs from the actual minimal one by $n-y$, linear in $L$. Subtracting the squares of the preexisting exceptional coefficients leaves the same positive quadratic leading term as on the actual surface. All other changes are linear or bounded. Hence (3) holds for every required use of the chamber theorem. The same holds for the strict intersection conditions by making the polarization first fiber-suitable on the test base, and choosing successive large pullback approximations on all the additional blowups. On the actual surface the ample twist enforces the inequalities for its own full basic set before adding any centers. Each input has coprime degree where the stable blowup theorem is used. This checks the argument without requiring a common polarization for unboundedly many charges.

### The elliptic test with point insertions

On $S_h$ as above the fiber degree one gives the unmarked coefficient $[u^v]g^h$ by [Yoshioka, Theorems 0.2 and 6.15](https://arxiv.org/pdf/math/0106118v1#page=2). Take any sectioned Weierstrass surface of height $h$ with irreducible nodal singular fibers, for example [the explicit construction in the rank-two note](strong-mochizuki.md), and choose the polarization $\sigma+af$ with $a$ sufficiently large and determinant pairing prime to $r$. Such stability forces stability on the generic fiber by the fiber-chamber criterion, also used in [Yoshioka, Proposition 3.16](https://arxiv.org/pdf/2010.03163v2). As $K$ restricts trivially, the trace-free obstruction vanishes.

For completeness, nonemptiness in each compatible nonnegative dimension can be checked without a Hodge-polynomial convention for empty moduli. Set $V_1=\mathcal O(\sigma)$ and take successive extensions $0\to\mathcal O\to V_{a+1}\to V_a(-hf)\to0$ with nonzero generic extension class. Inductively $\pi_*V_a^\vee=0$ and $R^1\pi_*V_a^\vee=\mathcal O(-h)$, starting with the section sequence. Thus the extension group is $H^0(\mathcal O_{\mathbb P^1})$, and the dual sequence with connecting map an isomorphism proves the induction. The restriction stays stable of degree one. A destabilizing subbundle would have positive degree and then map onto the previous stable factor of degree one, splitting the extension. This gives $V_r$ of virtual dimension zero with $c_1=\sigma-\binom r2 h f$. Quotients onto the earlier factors on one smooth fiber give elementary modifications of quotient rank $a=1,\ldots,r-1$ and degree one there. These change $c_1$ by $-af$, the second Chern number by $1-a$ and the virtual dimension by $2r-2a$. Point defects then add $2r$ each, and a fiber twist arranges the required determinant. The constructed sheaves are stable in the fiber chamber since their generic restriction is stable.

The choice of $p$ modulo $r$ selects the even dimension residue

$$
 v_p=-(r-1)(2p+n)-(r^2-1)h \pmod{2r}.
$$

For a fixed point polynomial $Z$ let $J_p(Z)$ be the point integral series on this surface as in (12). It depends only on $p\bmod r$, since adding $r f$ to the determinant corresponds to a line twist, preserving stability in the coprime fiber chamber. More precisely, one can choose the same fiber-suitable ample polarization with prime-to-$r$ determinant pairing on both sides at each finite set of coefficients. Point restrictions are unchanged by a line twist. We claim

$$
 J_p(Z)=\operatorname{proj}_{v_p}\bigl(g^h\,Z(f_2(u^2),\ldots,f_r(u^2))\bigr),
\tag{22}
$$

where $\operatorname{proj}_b$ retains exponents congruent to $b\bmod 2r$. This is also the conclusion needed from the separate geometric test-surface comparison.

Here is a deduction using the same moment algebra. By (18) the ratio of the product of the zeroth and second weights to the square of the first is $\gamma=u^2/C$ at every vertex. This is symmetric in the labeling and has calibrated value $t$. Thus $C=u^2/\gamma$ is available after clearing a polynomial denominator in the same physical normalized symbols. In the universal coefficient operation multiplying $G^n$ by $C$ increases $p$ by one. Applying this identity with any point polynomial $Z$ gives

$$
 J_{p+1}(Z)=u^2 J_p(t^{-1}Z).
\tag{23}
$$

For precision, write $1/\gamma=P'/D'$ with $D'$ nonzero at calibration. Use $C D'=u^2 P'$ and insert the reciprocal of $D'$ via (16) as a point polynomial on both bases. The left side is then unmarked apart from $Z$, and on the right $P'/D'$ is $t^{-1}$ in the point algebra. Here $t^{-1}=t^{r-1}/q$. The insertion is a point polynomial with Laurent $q$ coefficients, so one expands only a finite range for every coefficient. For any fixed finite calculation, choose the common integer representative $p$ sufficiently large in its residue class and then a sufficiently fiber-suitable ample polarization to ensure the original chamber conditions on both sides. No identification of $p$ and $p+1$ as determinants is assumed. Their grading difference is $2\bmod 2r$.

Equation (23) implies $J_p(t^a)=u^{2a}J_{p-a}(1)$ for $0\le a<r$. These $r$ powers form a basis over the Laurent series field in $q$, and $J_{p-a}(1)=\operatorname{proj}_{v_p-2a}g^h$. This proves (22), including its dimension filter.

### Evaluation

Inserting the calibrated values in (19)–(21) is now justified. In that evaluation $t=u^2$, $\gamma=t$, $C=1$ and $Y_J=\zeta^{\|J\|}$. The explicit power of $u$ in (19) cancels the common powers of $t$ in $\mathcal F$. For (20) the result is precisely

$$
 g^h\,r^{-n}\sum_J(-1)^{h|J|}(\mathcal P_J/r)^{-k}\zeta^{y\|J\|}.
$$

For (21) one gets (2) because $\sum_J\epsilon_J Y_J^d=\prod_{i=1}^{r-1}(1-\zeta^{id})$. Existing exceptional factors give the stated $D_{k_i}$, and tensoring up has preserved all relevant pairings modulo $r$. This proves the theorem. Carrying any additional point polynomial through the two sides of the cleared identity yields the extra conclusion with the same projection.

The result is an actual virtual Euler formula under the stated coprime hypothesis. A comparison of generalized horizontal integrals or non-algebraic twisted sectors with this answer must justify their own geometry. The analytic identification of (1) with the transformed vertical contribution uses [the other cusp calculation](vertical.md).
