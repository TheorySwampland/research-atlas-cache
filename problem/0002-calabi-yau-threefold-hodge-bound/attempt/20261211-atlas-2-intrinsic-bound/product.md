# Clearing divisorial base conditions on two modified factors

**Status.** Proposed geometric lemma for the Picard-number argument, pending independent review. It assumes the lower bound for degrees of prime divisors stated below. The construction leaves possible three-dimensional centres dominating one factor, described in the last section.

## Input

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$. Fix a rational ample class $h$ with $1\le h^3\le2$, a big nef Cartier divisor $L$, and $q=(L^3)^{1/3}$. Suppose that

* $\ell L$ is generated and its morphism is immersive at the generic point of every prime divisor, with $\ell$ a fixed positive integer.
* $h^2 S\ge c q$ for every prime divisor $S$ and $Cqh-L$ is nef, with $c,C>0$ fixed.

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

Choose principalizations $\rho_i:U_i\to X$ of the two base ideals, smooth and projective, isomorphic outside their zero loci. Their exceptional sets $R_i$ have image of dimension at most one. Put $h_i=\rho_i^*h$, write $mB_i$ for the effective exceptional fixed divisors, and write
$$
 M_i=a'_i h_i-B_i
$$
for the moving classes. The spaces $W'_i$ after removing the fixed divisors generate $mM_i$. On $U=U_1\times U_2$ use the same notation for pullbacks. Denote the base scheme of $V'$ after the two fixed divisors are removed by $Z_0$.

For **every** $y'\in U_2$,
$$
 \dim\{x'\in U_1\setminus R_1:(x',y')\in Z_0\}\le1. \tag{1}
$$
In fact, on the second factor perform $P_2$, divide by the fixed section and evaluate at $y'$. For some $P_2,s$ this gives a nonzero section of $ma_1 h$ on the original first $X$. Otherwise generation of $mM_2$ by the minimal tensor factor in property 3 would fail. The first-factor operators remain unrestricted, so property 1 proves (1). The argument interchanges the factors without any change.

The following conclusions refer to images on $U$.

* Every component of dimension at least four of $Z_0$ is a product $G_1\times G_2$ of exceptional prime divisors of the two $\rho_i$. In fact a component meeting both complements of $R_i$ generically would have to dominate both factors by (1), hence is impossible by property 2 off the diagonal. If it lies in $R_2$ and is generically outside $R_1$, (1) gives dimension at most three. The remaining case lies in $R_1\times R_2$.
* Away from the diagonal, a component dominant over $X_1$ and not over $X_2$ has dimension exactly three. If it is generically outside $R_2$, its second image must have dimension at least two by (1). If it lies in $R_2$, its second image on $U_2$ must again be a surface. Its second image on the original $X_2$ can then be a curve or a point.

## Ample class and support

Take a smooth common resolution $\nu:Y\to U$ principalizing $Z_0$ and dominating $P$, with simple normal crossings for the exceptional support. Use the ordinary blowup of the diagonal where both $\rho_i$ are isomorphisms, followed there by a resolution supported on the remaining base after division by the diagonal power. More precisely, one can first resolve the closure of the ordinary diagonal in $U$ by embedded resolution preserving its smooth open over $X\setminus(\rho_1 R_1\cup\rho_2 R_2)$, blow up that smooth strict transform, then principalize the remaining diagonal ideal and the remaining base ideal. Use log principalization with the preceding exceptional boundary. Extra centres needed only over the bad part of the diagonal map to the locus
$$
 \{(x',y'):\rho_1 x'=\rho_2 y'\in \rho_1 R_1\cup\rho_2 R_2\}.
$$
Within this set any four-dimensional irreducible subvariety is a product of two exceptional surfaces over the same point. Indeed a threefold birational morphism has fibres of dimension at most one over the generic point of any curve. At the good part of the diagonal the remaining base misses the generic point of $E|_S$ for every $S$. One may start with log resolutions of the two factor ideals with simple normal crossings exceptional support, so the product boundary requires no extra centres off the indicated loci.

Let $F$ be the divisor above the generic point of $\Delta$. The base divisor of the transformed $V'$ divided by $m$ is $t F+Z_1$, with $Z_1\ge0$ exceptional for $\nu$ and with no component over the generic point of the diagonal other than the displayed $F$. Here the last statement concerns the actual base resolution chosen over the good open. In particular
$$
 M_0=M_1+M_2-tF-Z_1
$$
is semiample on $Y$. Choose effective exceptional divisors $N_i$ and $N$ with $-N_i$ relatively ample for $\rho_i$ and $-N$ relatively ample for $\nu$. For a sequence of blowups these can be chosen inductively by adding successively smaller positive multiples of the next exceptional divisor to the previous pullback. Zero is allowed for an identity map. Choose sufficiently small positive rational $\epsilon_i$ and $u$ so that
$$
 J_i=h_i-\epsilon_i N_i,\qquad J_1+J_2-uN
$$
are ample on the respective spaces $U_i$ and $Y$. Put
$$
 D_i=M_i+h_i+J_i,\qquad A_i=M_i+D_i+J_i=2M_i+h_i+2J_i.
$$
Both are ample on $U_i$, with $D_i\ge h_i$ and $A_i\le 2D_i$ in the nef order. On $Y$ define
$$
 \begin{split}
 D&=M_0+D_1+D_2+(J_1+J_2-uN)\\
  &= A_1+A_2-\tau' F-Z,\qquad
 \tau'=t+u\,\operatorname{ord}_F N,\qquad
 Z=Z_1+u(N-\operatorname{ord}_F(N)F).
 \end{split}\tag{2}
$$
We can take $\tau'\in[\tau/2,2\tau]$. In smooth representatives $D\ge D_1+D_2\ge h_1+h_2$, by choosing the positive and semipositive summands separately on their indicated spaces. Volume monotonicity gives
$$
 \int_Y D^6 \le 20 A_1^3 A_2^3
 \le 20(2a'_1+3)^3(2a'_2+3)^3 (h^3)^2 .
$$
All lower and upper comparisons used here are independent of the number of blowups and of the sizes of the small corrections.

The centre of any $\nu$-exceptional divisor other than $F$ either has dimension at most three or is a product of two exceptional surfaces on $U$. At a general first coordinate, the ordinary exceptional plane of the diagonal is unchanged. Its normal bundle in the threefold fibre is $\mathcal O_{\mathbf P^2}(-1)$, and the restriction of $D$ to this plane is $\tau'$ times the hyperplane class. This follows because no further centre dominates the diagonal and all $\rho_i$ are isomorphisms near this coordinate.

## A useful vanishing and the remaining centre

Let $e_j$ be a basis of the primitive real divisor classes on $X$ orthonormal for $-h(-)(-)$, of size $r>0$. Use subscripts on these classes to indicate pullback from the original copies and put $Q=r^{-1}\sum_j e_{j,1}e_{j,2}$. For every $L_2\in H^{1,1}(U_2)$ one has
$$
 \int_Y Q\,h_1\,D^2\,\nu^*L_2=0. \tag{3}
$$
In fact $(\tau' F+Z)$ is exceptional for $\nu$. The only terms in $\nu_*D^2-(A_1+A_2)^2$ can be supported in dimension four, hence on products of two exceptional surfaces. There $h_1 e_{j,1}$ restricts to zero since the first original image has dimension at most one. In the remaining product integral the only possible term by bidegree uses $A_1 A_2$, and $h_1 e_{j,1} A_1=0$ as an intersection number on $U_1$ by primitivity and the exceptional nature of $B_1,N_1$. This proves (3), and similarly with the two sides interchanged. The same pushforward calculation allows arbitrary total pullbacks from the two factors to be tested by the product expression. For a test from $U_1$ the result need not vanish.

Equation (3) does not apply to every exceptional prime of $\nu$ dominating $X_1$. For instance, $W\subset U_1\times G_2$ with $\dim W=3$, where $G_2\subset U_2$ is exceptional over a curve $C\subset X_2$, could dominate both $U_1$ and $G_2$. Its generic fibre over $U_1$ is finite. Its image on the original product can be a graph or a multivalued correspondence over $X_1$. The fibre over a general $c\in C$ maps to a surface cycle $S_c$ on $X_1$. If $W$ pushes forward to the original product with this multiplicity included, then
$$
 \int_W Q h_1 = \frac1r \sum_j (h e_j S_c)(e_j C).
$$
This follows by factoring the second projection through the normalization of $C$ on a resolution of $W$. A point as second original image instead gives zero. In particular, (1) excludes divisorial fibres over $G_2$ outside $R_1$ but does not by itself make the displayed trace vanish. The case of a centre dominant over $X_1$ with second image a nonexceptional surface is also allowed by (1). Any application requiring all remaining centres to be proper on both sides needs an additional argument.
