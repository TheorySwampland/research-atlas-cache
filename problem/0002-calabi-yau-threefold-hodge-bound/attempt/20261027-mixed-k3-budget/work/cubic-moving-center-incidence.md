# Moving the cubic center: a finite incidence test for integration

Date: 2026-10-28 (Asia/Shanghai). Status: new deduction for the actual full minimum-selector ring, complete relative to the source inputs and the two preceding cubic-obstruction notes. Their pending independent mathematical review is retained. This result replaces the sufficient condition that the centered second trace moment vanish by a finite incidence construction which captures every integrated cubic direction. It does not produce such a direction on an actual source.

## Result

Use the actual nonfibred source with $V=H^3\ge730$ and its full minimal weighted presentation $R=P/I$. Retain

\[
K=\ker[c_3:T_R^1(-3)\longrightarrow E_3^*],\qquad
C=R_3/(R_1R_2),\qquad \mu=\dim C,
\qquad \nu=\frac{\mu(\mu+1)}2.
\tag{1}
\]

Here $E_d=(I/P_+I)_d$, $S_j=\operatorname{Tor}_2^P(R,\mathbf C)_j$, and the primitive cubic variables form a chosen basis $z_1,\ldots,z_\mu$ of $C$. All presentation choices and the actual parameters of weights $(1,1,2,2)$ are fixed. Suppose

\[
\tau=V-3\dim R_1+9\ne0.
\tag{2}
\]

This holds automatically on the genuine quartic branch $w>0$, since the source gives $\tau\ge2w-1>0$.

The [centered trace theorem](cubic-trace-centered-correction.md) gives a surjection

\[
\rho:E_6\twoheadrightarrow\operatorname{Sym}^2 C
\tag{3}
\]

and a linear centered choice of first representatives $u(\xi)$ for $\xi\in K$. For a primary-zero $\xi$, its unique second correction obeys

\[
v_6(\xi)=-\tau^{-1}\rho^*\beta_\xi.
\tag{4}
\]

Define the pure cubic part of the sextic first correction by

\[
L_\xi:E_6\longrightarrow C,
\qquad L_\xi(F)=[u(F)]\pmod{R_1R_2}.
\tag{5}
\]

This map descends to $E_6$: changing a sextic representative by a multiple of a lower equation changes its first value by a product in $R_1R_2$, since the values on equations of degree at most three are zero. The map $L_\xi$ is linear in $\xi$. For a possible new center $a\in C^*$, let $\operatorname{ev}_{a^2}\in(\operatorname{Sym}^2C)^*$ be evaluation of a quadratic polynomial at $a$. Put

\[
\boxed{
\Psi(\xi,a)=v_6(\xi)+a\circ L_\xi+\rho^*(\operatorname{ev}_{a^2})\in E_6^*.
}
\tag{6}
\]

Let $p$ be the dimension of the span of the actual primary obstruction values, and let

\[
q=\dim T_R^2(-9),\qquad
q_0=\dim\ker[\sigma_9:T_R^2(-9)\longrightarrow S_9^*].
\tag{7}
\]

As before, $q_0\le(\dim R_1)\dim S_{10}$. Define the new, computable rank

\[
\boxed{
\kappa=\operatorname{rank}\!\left[
\ker\rho\longrightarrow K^*\otimes C,
\quad F\longmapsto(\xi\longmapsto L_\xi(F))
\right].
}
\tag{8}
\]

**Theorem.** There is a homogeneous closed incidence scheme

\[
\mathscr Z\subset K\times C^*
\tag{9}
\]

cut out by at most $p+\nu+\kappa$ quadratic equations and $q_0$ cubic equations, with the following properties.

1. A complex point $\xi\in K$ is integrable if and only if $(\xi,a)\in\mathscr Z$ for some $a\in C^*$. Here integrability means the full graded cone deformation and, equivalently by the previous obstruction theorem, flatness of its exact polynomial family over $\mathbf C[t]$.
2. The projection $\mathscr Z\to K$ is finite. Each geometric fibre has scheme length at most $\mu+1$; it may be empty or nonreduced.
3. The fibre over $\xi=0$ is supported only at $a=0$.
4. Consequently,

\[
\boxed{
\dim K>p+\nu+\kappa+q_0-\mu
\quad\Longrightarrow\quad
\text{a nonzero integrated cubic tangent}.
}
\tag{10}
\]

The older centered slice is $a=0$, where (6) is exactly $\beta_\xi=0$. Allowing a moving center recovers every integrated direction; no claim that every primary-zero direction has such a center is made.

If $L_\xi|_{\ker\rho}=0$ for every $\xi\in K$, then $\kappa=0$ and (10) simplifies to

\[
\boxed{
\dim K>p+\frac{\mu(\mu-1)}2+q_0.
}
\tag{11}
\]

For $\mu=1$, this condition is $\dim K>p+q_0$. The factorization of $L_\xi$ required here is an additional actual matrix condition; it is not deduced from the factorization of $v_6$.

## Source and scope

The proof uses the following already recorded inputs, at source commit `8fd695b4692cba500887221f9a827c61d0c0cb93`.

- The [weighted Francia strand](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-francia-top-resolution-strand.md) supplies equation weights at most eight, the actual regular parameters $(1,1,2,2)$, and $T_R^2(-m)=0$ for $m\ge12$.
- The [full tangent cutoff](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-quartic-negative-tangent-cutoff.md) supplies $T_R^1(-m)=0$ for $m\ge4$. In particular the second correction is unique in a fixed first-order gauge.
- The [actual square-zero quotient](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/quintic-weight-linear-integration-kernel.md), equation (17), and the [all-Chern Artin Hilbert vector](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/low-chern-quartic-ring-interface.md), equation (18), are the inputs for (3)–(4) and the character trace used below.
- The preceding [complete cubic obstruction formula](cubic-obstruction-kernel.md) identifies the primary solve, detects $T_R^2(-9)$ by $S_9^*\oplus\operatorname{Hom}(S_{10},R_1)$, and proves that primary and tertiary vanishing give an exact flat polynomial family.

The map in (8) is independent of the first-order ambient gauge, even though the centered representatives are useful for writing (6). A degree-minus-three ambient derivation fixes variables of weights one and two, sends cubic variables to constants, and sends quartic variables to linear forms. On a sextic $F\in\ker\rho$, the pure cubic part of its derivative is zero: cubic translations see only the absent pure quadratic part of $F$, while quartic translations leave a product in $R_1R_2$. Changes of polynomial lifts also have no pure cubic part. Thus the restricted map $K\to\operatorname{Hom}(\ker\rho,C)$ and the rank $\kappa$ do not depend on which such gauge was chosen.

The algebraic arguments below are proved here. For the elementary height bound and Artinian product decomposition, primary references are [Stacks, Lemma 10.60.12](https://stacks.math.columbia.edu/tag/00KD) and [Stacks, Lemma 10.53.6](https://stacks.math.columbia.edu/tag/00JB). Neither reference supplies the source-specific ring hypotheses.

## Translation of the actual second correction

Let $\xi$ have zero primary obstruction. Give $t$ weight three and write its actual flat two-jet as

\[
P[t]/(t^3,F_i+t u_i+t^2v_i)_i.
\tag{12}
\]

Make the homogeneous ambient coordinate substitution

\[
z_j=\widetilde z_j+t a_j,
\qquad a_j=a(z_j),
\tag{13}
\]

leaving every variable of weight one, two or four unchanged. This changes the representative, not the class $\xi\in T_R^1(-3)$: its first change is an ambient derivation. It preserves $u_i=0$ on equations of degree at most three. Indeed, by minimality, an equation of degree three has no linear term in a primitive cubic variable; such a term would eliminate that generator modulo $R_1R_2$.

For a sextic equation, the only monomials which can give a constant coefficient of $t^2$ under (13) are its pure quadratic terms in the $z_j$. For its first correction, the only monomials that can do so are the pure cubic generators in $u_i$. Thus the translated sextic second correction is precisely

\[
v'_6=\Psi(\xi,a).
\tag{14}
\]

There is no suppressed higher equation correction: any term of order $t^3$ in an equation would have negative coefficient weight, since its degree is at most eight. The substitutions of the other components $u'_i,v'_i$ are polynomial, with $u'$ linear and $v'$ quadratic in $(\xi,a)$.

On the locus $\Psi=0$, the entire scalar tertiary tuple vanishes:

\[
\tau'_9=-v'_6\circ B'_{9,\xi,a}=0.
\tag{15}
\]

The remaining obstruction therefore lies in the fixed $q_0$-dimensional kernel in (7). This is the full obstruction class of the translated two-jet. Its vanishing is equivalent to the corresponding class before translation: (13) is an isomorphism of the two-jets and induces the identity on the central ring and its cotangent cohomology. No freedom to choose a different second-order class is used.

## The quadratic equations and the residual cubic equations

As in the preceding notes, choose a fixed linear inverse for the injective second-correction map on its image and extend it to its full finite target. This gives quadratic formulas for the forced $v$ on all of $K$, which are actual deformation corrections only on the primary-zero locus.

For the sextic component, a useful extension is obtained by choosing a fixed section of $\rho$ and extending $\beta$ quadratically, then setting

\[
\widetilde v_6=-\tau^{-1}\rho^*\widetilde\beta
\tag{16}
\]

everywhere on $K$. It agrees with the forced correction on the primary-zero locus and vanishes on $\ker\rho$ identically. Off that locus it is only a polynomial extension. Use it in (6).

The restriction of $\Psi$ to $\ker\rho$ is

\[
\Psi(\xi,a)(F)=a(L_\xi(F)),\qquad F\in\ker\rho.
\tag{17}
\]

These bilinear polynomials span a space of dimension exactly $\kappa$. Fixing a vector-space complement to $\ker\rho$ supplies the remaining $\nu$ quadratic equations. Hence $\Psi=0$ is imposed by at most $\nu+\kappa$ homogeneous quadratics. In particular the potentially large dimension of $\ker\rho$ is replaced by the actual rank (8), not counted wholesale.

The primary equations are the same $p$ quadratics in $\xi$ as before; they do not involve $a$. On their common zero locus with $\Psi=0$, choose the syzygy decompositions for the translated two-jet. The weight-ten tertiary values are cubic polynomials in $(\xi,a)$, using fixed linear decompositions and extensions exactly as in the preceding obstruction note. Project them linearly onto the fixed image of

\[
\ker\sigma_9\hookrightarrow\operatorname{Hom}(S_{10},R_1).
\tag{18}
\]

This gives $q_0$ cubic polynomials on all of $K\times C^*$. On the specified quadratic locus their vanishing is equivalent to the full remaining tertiary obstruction vanishing. Define $\mathscr Z$ by these quadratic and cubic equations.

Every point of $\mathscr Z$ therefore gives an integrated tangent by the previous complete obstruction theorem. This implication uses only a two-jet, an actual coordinate change and the obstruction cutoff. It does not use a general fibre of a still-unintegrated family.

## Why all integrated tangents occur in this incidence scheme

Assume now that $\xi$ is already integrated. Its exact graded polynomial family is

\[
\mathcal R=P[t]/(F_i+t u_i+t^2v_i)_i,
\tag{19}
\]

flat over $\mathbf C[t]$. The fixed actual parameters $s_1,s_2,\theta_1,\theta_2$ remain a regular sequence in this family, and their quotient $\mathcal Q$ is finite free over $\mathbf C[t]$. Both assertions need a global justification before taking the fibre $t=1$.

Here is that justification. Suppose a positively graded algebra $A$ is $t$-torsion-free and $s$ is homogeneous and regular on $A/tA$. If $sa=0$ for homogeneous $a$, reduction modulo $t$ gives $a=ta_1$, and cancellation of $t$ gives $sa_1=0$. Repeating lowers degree by three and hence proves $a=0$. If $ta=sb$, reduction modulo $t$ gives $b=tc$, so cancellation proves $a=sc$. Thus $s$ is regular on $A$ and $t$ is regular on $A/sA$. Induct over the four parameters. Positive grading also shows that every polynomial in $t$ with nonzero constant term is regular, by taking the lowest nonzero homogeneous component. Consequently the parameter quotient is torsion-free, hence flat, over $\mathbf C[t]$.

Choose homogeneous lifts of a basis of its central Artin quotient $Q$. Any homogeneous element of $\mathcal Q$ reduces to a combination of these lifts modulo $t$; the error is $t$ times an element of lower degree. Induction proves that the lifts generate $\mathcal Q$ over $\mathbf C[t]$. The quotient is therefore finite and flat, and hence free over this polynomial principal ideal domain.

Let $\zeta$ be a primitive cube root. The degree-character automorphism $g$, acting by $\zeta^d$ on degree $d$, fixes $t$. Its three eigensummands in $\mathcal Q$ are finite projective, hence free over $\mathbf C[t]$, so their ranks are constant. Using the actual Hilbert vector

\[
(1,r-2,V-1,2V-2r+4,V-1,r-2,1),
\qquad r=\dim R_1,
\tag{20}
\]

gives on every fibre, including $t=1$,

\[
\operatorname{Tr}(g)=
(2V-2r+6)+(V+r-3)(\zeta+\zeta^2)=\tau\ne0.
\tag{21}
\]

The finite-dimensional algebra $\mathcal Q/(t-1)$ decomposes into its local Artin factors. If its spectrum had no $g$-fixed closed point, $g$ would permute these factors in orbits of length three. Each such cyclic block has trace zero, contradicting (21). Thus there is a fixed closed point. Its residue field is $\mathbf C$.

At this point every variable of weight one, two or four is zero, because its character is nontrivial. Write $a_j$ for the value of $z_j$. Among the equation weights at most eight, the only surviving equations are the sextics:

\[
\rho(F_i)(a)+a(L_\xi(F_i))+v_6(F_i)=0.
\tag{22}
\]

There are no pure cubic linear equations by minimality, and $u_i=0$ in degree three. The first corrections have pure surviving terms only in degree six, and second corrections have constants only there. Thus (22) is exactly $\Psi(\xi,a)=0$.

Equivalently, the formulas

\[
z_j=t a_j,\qquad
\text{all variables of weights one, two and four }=0
\tag{23}
\]

define an actual section of (19) over $\mathbf C[t]$. Translating this section to $\widetilde z=0$ gives $v'_6=0$. Since the family is already flat, its remaining cubic obstruction is zero, so $(\xi,a)\in\mathscr Z$. This proves the reverse implication in the theorem.

The order of the argument matters: the fibre $t=1$ is used only after integration is assumed, to prove that the incidence construction does not omit integrated classes. It is not applied to $\mathbf C[t]/(t^3)$ and does not prove existence of $a$ for an arbitrary primary-zero class.

## Finiteness and the dimension gain

Choose, for each $i\le j$, an equation combination $F_{ij}\in E_6$ with

\[
\rho(F_{ij})=z_i z_j.
\tag{24}
\]

The corresponding equations $\Psi(F_{ij})=0$ have the form

\[
a_i a_j+\sum_k\lambda_{ij,k}(\xi)a_k+\gamma_{ij}(\xi)=0,
\tag{25}
\]

where the $\lambda_{ij,k}$ are linear and the $\gamma_{ij}$ quadratic in $\xi$. Consequently every polynomial in the auxiliary variables reduces, over the coordinate ring of $K$, to a linear combination of

\[
1,a_1,\ldots,a_\mu.
\tag{26}
\]

This proves finiteness of the scheme cut out by $\Psi=0$ over $K$; imposing the primary and residual cubic equations preserves finiteness. It also proves the geometric fibre-length bound $\mu+1$. The assertion is a bound on a finite module's number of generators, not a claim of flatness or of a constant number of centers.

There is a useful rank refinement for an individual primary-zero class. Put

\[
U_\xi=L_\xi(\ker\rho)\subset C,\qquad s_\xi=\dim U_\xi.
\tag{26a}
\]

The kernel equations (17) require $a\in U_\xi^\perp$. They eliminate $s_\xi$ independent auxiliary coordinates. The remaining quadratic leading terms still span all quadratics on $U_\xi^\perp$, so

\[
\boxed{\operatorname{length}(\mathscr Z_\xi)\le1+\mu-s_\xi.}
\tag{26b}
\]

In particular, if $U_\xi=C$, the only possible center is zero. Under this rank condition an integrated class must have $\beta_\xi=0$. Thus $U_\xi=C$ together with $\beta_\xi\ne0$ is a concrete certificate that a primary-zero class is not integrable. This is a necessity statement obtained from the already-integrated fixed-point argument, not an assertion that the rank condition or a nonzero moment occurs on an actual source.

When $\xi=0$, the chosen homogeneous first and second corrections vanish. Formula (25) then gives $a_i a_j=0$ for every pair, so the only closed point is $a=0$. The fibre may still have nilpotent tangent directions.

The ambient affine space has dimension $\dim K+\mu$. All the defining polynomials of $\mathscr Z$ are homogeneous of ordinary degree two or three in $(\xi,a)$. If

\[
\dim K+\mu>p+\nu+\kappa+q_0,
\tag{27}
\]

the height bound gives a positive-dimensional common zero set. Homogeneity ensures the origin is present, and positive dimension gives a nonzero complex point. Such a point cannot have $\xi=0$, by the previous paragraph. This proves (10).

Equivalently, the set of integrated classes is the image of a finite closed incidence scheme, with at most $\mu+1$ centers over each class. This is an assertion about its complex points and a finite presentation of that set; no equality of a proposed incidence scheme with the entire deformation functor is claimed.

## Restricting the allowed translations

One can ensure the dimension count never loses the old centered criterion. For a fixed linear subspace $A\subset C^*$, let

\[
\kappa_A=\dim\operatorname{span}_{\mathbf C}\left\{
 (\xi,a)\longmapsto a(L_\xi(F)):
 F\in\ker\rho
\right\},
\qquad\text{with the span taken in }\mathbf C[K\times A]_2,
\tag{28}
\]

and set

\[
\Gamma=\max_{A\subset C^*}\bigl(\dim A-\kappa_A\bigr).
\tag{29}
\]

The maximum is a well-defined integer with $0\le\Gamma\le\mu$: the zero subspace gives zero, and the expression has only finitely many possible integer values. Applying the same argument in $K\times A$ gives

\[
\boxed{
\dim K>p+\nu+q_0-\Gamma
\quad\Longrightarrow\quad
\text{a nonzero integrated cubic tangent}.
}
\tag{30}
\]

For this restricted-incidence criterion only sufficiency is claimed; some integrated classes may need centers outside $A$. The unrestricted theorem continues to capture all of them.

Combining (30) with the original $p+q$ criterion yields

\[
\boxed{
\dim K>p+\min\{q,\nu+q_0-\Gamma\}
\quad\Longrightarrow\quad
\text{a nonzero integrated cubic tangent}.
}
\tag{31}
\]

Taking $A=0$ recovers the previous centered trace count. Taking $A=C^*$ gives the possible gain $\mu-\kappa$. If $\kappa=0$, then $\Gamma=\mu$, giving (11).

## What remains open

The new input is a finite, gauge-sensitive algebraic description of the full integration locus and a legitimate gain from auxiliary cubic translations. The rank $\kappa$ involves the actual pure sextic first corrections on $\ker\rho$; it has not been bounded by the source Hilbert vector, and $\kappa=0$ has not been proved on the actual remaining sources. Nor has a positive lower bound for $\dim K$ or the required inequality against $p$ and $q_0$ been established.

In particular, neither the nonzero character trace nor the second-moment factorization produces a fixed section of an arbitrary two-jet. The new incidence equations explicitly retain that missing condition. No nonzero integrated direction, absolute volume bound or unconditional Hodge bound is asserted. If the sufficient count succeeds on an actual source, the already specified intrinsic extension theorem gives $27V\le V_4$.
