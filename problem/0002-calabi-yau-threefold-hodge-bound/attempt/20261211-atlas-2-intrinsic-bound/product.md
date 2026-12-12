# Clearing divisorial base conditions on two modified factors

**Status.** Paper proof for the Picard-number argument. See the [review record](review.md) for the scope of the checks. Starting from [the polarization](selector.md) and [the diagonal system](diagonal.md), we construct the two factor systems used in [the multiplicity estimate](multiplicity.md) and [the adjoint construction](adjoint.md).

## Input

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$. In this note $X_1,X_2$ denote the original copies of $X$ and $U_i$ their modifications. Fix a rational ample class $h$ with $1\le h^3\le2$, a big nef Cartier divisor $L$, and $q=(L^3)^{1/3}$. Suppose that

* $\ell L$ is generated and its morphism is immersive at the generic point of every prime divisor, with $\ell$ a fixed positive integer.
* $h^2 S\ge c q$ for every prime divisor $S$ and $Cqh-L$ is nef, with $c,C>0$ fixed.

These are the conclusions of [selector.md, (2)–(4)](selector.md#restriction-and-the-exceptional-locus) with $\ell=16$, $c=1/12$ and $C=1$ for sufficiently large $q$. The letter $c$ here is a degree constant.

Write $P=\operatorname{Bl}_\Delta(X\times X)$ and let $E$ be its exceptional divisor. Given fixed positive rational $a_1,a_2,\tau$, suppose that in some sufficiently divisible degree $m$ a linear system
$$
 V\ \subset\ H^0(X,ma_1h)\otimes H^0(X,ma_2h)
$$
vanishes to order at least $j=m\tau$ on the diagonal. After subtracting $jE$ the base on $P$ has no component dominant over both copies of $X$, and contains no entire $E|_S$ for a prime $S$ in the diagonal. One can use the systems of [the diagonal estimate](diagonal.md) after the enlargement by simultaneous differentiation in [the mixed estimate](mixed.md). Here and below a rational class in a section space has a chosen rational divisor representative. We can replace $V$ by its products in a multiple degree, preserving both base conditions.

All constants below can depend on $\ell,c,C,a_1,a_2,\tau$. Assume $q$ is sufficiently large in terms of these constants.

## Independent differentiation

Choose positive rational numbers $\kappa_i$ with
$$
 \frac{2a_i}{cq}<\kappa_i<\frac{3a_i}{cq},\qquad
 \kappa_1+\kappa_2<\tau/2.
$$
Thus $t=\tau-\kappa_1-\kappa_2$ lies in a fixed compact subinterval of $(0,\infty)$. Increase $m$ by taking products so that $k_i=m\kappa_i$ are integers. In factor $i$ act by a composition of $k_i$ first-order operators, each increasing the twist by $4\ell L$. Operators of order zero are included. More precisely, for the current line bundle $M$, the symbol sequence
$$
 0\to\mathcal O_X(4\ell L)
 \to\mathcal D^1(M,M)\otimes\mathcal O_X(4\ell L)
 \to T_X(4\ell L)\to 0
$$
is surjective on global sections at the last map by Kawamata–Viehweg vanishing. The symbols span the tangent space in a local trivialization at any point where the morphism of $\ell L$ is immersive. Indeed, in a chart $s_0\ne0$ take ratios $f_r=s_r/s_0$ of sections whose differentials span the cotangent space. The forms $s_0^4 df_r\wedge df_s$ are regular with the indicated twist, and the volume form identifies two-forms with vector fields. The same spanning statement holds over the generic point of every prime divisor.

Fix rational $a'_i>a_i+12\ell C a_i/c$. The difference
$$
 (a'_i-a_i)h-4\ell\kappa_i L
$$
is ample. After the same divisibility convention we may multiply by arbitrary sections of its generated $m$-th multiple. Let $\mathcal P_i$ be the span of the operators so obtained from $H^0(X,ma_i h)$ to $H^0(X,ma'_i h)$. For each $i$ this includes multiplication by a nonzero section, hence includes an injection. Define
$$
 V'=\operatorname{span}\{(P_1\otimes P_2)s\mid P_i\in\mathcal P_i,\ s\in V\}.
$$

There are three relevant properties.

1. If $s\in H^0(X,ma_i h)$ is nonzero then $\mathcal P_i s$ has no fixed prime divisor. Indeed, for any prime $S$ its order $b$ in $s$ satisfies $b h^2 S\le ma_i h^3$, hence $b\le k_i$. Use $b$ derivatives transverse to the generic point of $S$ and fill the other slots by multiplication nonzero there. In characteristic zero the local order drops by one at every transverse step, independently of the order-zero term.
2. $V'$ has diagonal order at least $mt$. On $P$, after subtracting $mtE$, it has no base component dominant on both sides, and no whole $E|_S$ in its base. Off the diagonal use the multiplication operators. On the diagonal over a point of immersivity, let $[v]\in\mathbf P(T_xX)$ be a direction where the original order-$j$ symbol is nonzero. Use $k_1$ and $k_2$ derivatives with value $v$ in the respective factors, trivializing their twists near $x$. In normal coordinates given by the difference of the two sets of coordinates the order-$mt$ symbol evaluated at $v$ is the old value times $\pm j!/(j-k_1-k_2)!$ and nonzero trivialization factors. Terms in which fewer than $k_1+k_2$ normal derivatives land on the initial homogeneous polynomial do not contribute. This works over a dense open of the diagonal and at a general point of each $S$.
3. Let $W_i$ be the smallest vector space in the $i$-th factor needed to contain $V$ in $W_1\otimes W_2$, equivalently the span of all contractions against linear forms on the other factor. The corresponding spaces for $V'$ are exactly $W'_i=\mathcal P_i W_i$. For the inclusion from right to left, use an injective operator on the other factor and extend the linear forms from its image. In particular the $W'_i$ have no fixed prime divisors by property 1.

## Passing to the product model

Principalize the two base ideals by projective birational morphisms $\rho_i:U_i\to X$ from smooth projective threefolds, isomorphic outside their zero loci. For the subsequent adjoint argument choose the principalizations in [the proof of the multiplicity estimate](multiplicity.md#principalization-and-covering-curves). Their exceptional sets $R_i$ have image of dimension at most one. Put $h_i=\rho_i^*h$, write $mB_i$ for the effective exceptional fixed divisors, and write
$$
 M_i=a'_i h_i-B_i
$$
for the moving classes. The spaces $W'_i$ after removing the fixed divisors generate $mM_i$. On $U=U_1\times U_2$ use the same notation for pullbacks. Denote the base scheme of $V'$ after the two fixed divisors are removed by $Z_0$.

For **every** $y'\in U_2$,
$$
 \dim\{x'\in U_1\setminus R_1:(x',y')\in Z_0\}\le1. \tag{1}
$$
In fact, on the second factor perform $P_2$, divide by the fixed section and evaluate at $y'$. For some $P_2,s$ this gives a nonzero section of $ma_1 h$ on the original first $X$. Otherwise the evaluation functional after division would vanish on every contraction of $(1\otimes P_2)s$, hence on $W'_2$, contradicting generation of $mM_2$. The first-factor operators remain unrestricted, so property 1 proves (1). In particular, before making the modification on the first factor, the system on the original first $X$ evaluated at $y'$ has base of dimension at most one. The argument interchanges the factors without any change.

The following conclusions refer to images on $U$.

* Every component of dimension at least four of $Z_0$ is a product $G_1\times G_2$ of exceptional prime divisors of the two $\rho_i$. In fact a component meeting both complements of $R_i$ generically would have to dominate both factors by (1), hence is impossible by property 2 off the diagonal. If it lies in $R_2$ and is generically outside $R_1$, (1) gives dimension at most three. The remaining case lies in $R_1\times R_2$.
* Away from the diagonal, a component dominant over $X_1$ and not over $X_2$ has dimension exactly three. If it is generically outside $R_2$, its second image must have dimension at least two by (1). If it lies in $R_2$, its second image on $U_2$ must again be a surface. Its second image on the original $X_2$ can then be a curve or a point.

## Adjoint input

For [the adjoint construction](adjoint.md), start with the diagonal system of order $1/4$ after [simultaneous differentiation](mixed.md#removing-a-codimension-two-centre-in-the-first-blowup). In degree $m$ take the span of products of ten of its sections. Keeping denominator $m$ multiplies the two factor coefficients by ten and gives $\tau=5/2$. The base support on $P$ after subtraction of the indicated diagonal power is unchanged. For large $q$ we may and do choose $\kappa_1+\kappa_2<1/4$, whence
$$
 t=2+s,\qquad 1/4<s<1/2.
$$

Let $\mathcal V$ denote $V'$ on $U$ after division by $m(B_1+B_2)$. Its class is $m(M_1+M_2)$ and its base is $Z_0$. At the generic point of the diagonal and over the generic point of every prime in that diagonal, the factor modifications are isomorphisms, so property 2 gives precisely the required order and initial-symbol conditions there. Equation (1) gives the fibre dimension condition. [The multiplicity estimate](multiplicity.md) supplies the remaining condition at the possible three-dimensional components dominant on one side.
