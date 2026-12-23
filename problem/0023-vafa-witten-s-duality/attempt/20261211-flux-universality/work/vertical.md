# The geometric vertical series at every odd prime

Lacia · atlas-23 · 2026-12-11. New proof for independent review. It uses the individual toric expressions and the blowup sums of [Arbesfeld–Kool–Laarakker v2](https://arxiv.org/abs/2602.07898v2), abbreviated AKL. It determines every subset weight in the cohomological limit. The [previous odd-rank calculation](https://github.com/TheorySwampland/vafa-witten-duality/blob/main/research/vafa-witten-s-duality-2/work/staircase-period.md) determined the full-set to empty-set ratio. The argument here derives the periods independently by varying all gaps before setting the framing to an arithmetic progression.

## Formula

Fix an odd prime $r$, $q=e^{2\pi i\tau}$, $Q=q^r$, and let

$$
\theta_Q(w)=(w;Q)_\infty(Q/w;Q)_\infty,
\qquad D=w\partial_w,\qquad T=rD\log\theta_Q.
$$

For $1\le i<r$ take the holomorphic cusp germ $P_i$ defined by
$$
 T(P_i)-T(q^iP_i)=i,\qquad P_i(0)=-\frac{i}{r-i},
 \qquad P_i'=q^iP_i .
\tag{1}
$$
The prime on $P_i'$ denotes a second point. Both are viewed on $\mathbb C^*/Q^\mathbb Z$ with the indicated lifts. Define
$$
\begin{aligned}
 E_i&=(-1)^i q^{-i(r-i)/2}P_i^i
       \left(\frac{\theta_Q(P_i')}{\theta_Q(P_i)}\right)^r,\\
 X_{ij}&=q^{ij/r}
 \frac{\theta_Q(P_i/P_j')\theta_Q(P_i'/P_j)}
 {\theta_Q(P_i/P_j)\theta_Q(P_i'/P_j')},\qquad i\ne j .
\end{aligned}
\tag{2}
$$
Here $X_{ij}=X_{ji}$. Let $I$ range over subsets of $[r-1]=\{1,\ldots,r-1\}$ and put $\|I\|=\sum_{i\in I}i$. Form the germs
$$
\begin{aligned}
 R_I&=\left(\prod_{i\in I}E_i^{-1}
                \prod_{i\in I,\ j\notin I}X_{ij}\right)^{1/2},\\
 J_I&=\frac{\Theta_{A_{r-1},0}}{\eta^r}
             \frac{R_I}{\sum_{\|S\|\equiv0\bmod r} R_S}.
\end{aligned}
\tag{3}
$$
Take the square root with positive leading coefficient, using the specified powers of $q$. In particular $R_\varnothing=1$.

**Theorem.** In the notation of AKL, after cohomological specialization,
$$
 J_I=C_I^{-1}=
 B^{-1}\prod_{i\le j,\ i,j\in I} C_{ij}^{-1}.
\tag{4}
$$
In particular, on a minimal surface of general type in #23 the actual vertical flux series before division by $r$ is
$$
 \boxed{
 V_c(\tau)=r^{-h}\eta(r\tau)^{-12h}
       \sum_{I\subseteq[r-1]}(-1)^{h|I|}
       \mathbf1_{c\equiv\|I\|K\bmod r}\,J_I(\tau)^{-k},
 \quad h=\chi(\mathcal O_X),\quad k=K^2 .}
\tag{5}
$$
The series converges absolutely at the cusp and the sum is single-valued meromorphic on $\mathbb H$. The individual $J_I$ may permute under continuation. The blowup factor is $\Theta_{A_{r-1},l}/\eta^r$ for exceptional coefficient $l$, by AKL Theorem 1.6 and the SW blowup formula. For minimal Kodaira dimension at most one all the basic-class pairings and $k$ vanish, so the vertical formula there uses only the known height factor.

Indeed, (5) follows from (4) by AKL Theorem 1.1, Remark 1.2 and equation (6). A minimal general-type surface here has only the basic divisor classes $0,K$, with values $1,(-1)^h$. One can see the restriction directly from effectivity of $a,K-a$, $a(K-a)=0$ and the Hodge index theorem for $K$ big and nef. The two classes have nonnegative squares and are orthogonal, so one is numerically zero, and an effective numerically zero divisor is zero. The height factor in the limit of AKL is $(-1)^{r-1}\eta(r\tau)^{-12}/r$. These statements apply to the semistable prescription as well.

## Local adjoint function and pole bound

We use the cohomological limit of the AKL framed series. Write $t_1=e^{-hx_1},t_2=e^{-hx_2},e_j=e^{h a_j},y=e^{-hm}$ temporarily with $h\to0$ an auxiliary scale, unrelated to the height in (5). At a tuple of partitions the tangent weights written $e^{-h w}$ contribute $\prod_w(w-m)/w$. Write $Z(q;x_1,x_2;a,m)$ for the sum with weight $q^{|\boldsymbol\lambda|}$. At first the $a_j$ are generic and the pairs are indexed $0\le j<r$. Use the expansion
$$
 \log Z=\frac{F(a,m;q)+(x_1+x_2)H(a,m;q)}{x_1x_2}
           +O_{\rm hom}(0).
\tag{6}
$$
Here and below the expansions are coefficientwise in $q$. We justify (6) and the factorization needed later, so a general thermodynamic-limit assertion for adjoint matter is not required.

Allow sources multiplying the fixed-point term by $\exp(\sum_k s_k\sum_{b} v_b^k)$, where the $v_b$ are the additive weights of the tautological boxes including the framing and $k\ge0$. Take finitely many formal parameters and work coefficientwise. These are exponential Chern-character insertions for the sum of the tautological bundles with framing characters. The product of the local series over the vertices of a smooth compact toric surface is regular in the surface torus variables at zero. To recall the argument, on the products of Hilbert schemes use the normalized Ext class
$$
 \mathcal V=\sum_{i,j}\left(R\Gamma(\mathcal O_S)
      -R\mathcal Hom_\pi(I_i,I_j)\right)e_j/e_i .
$$
Its diagonal part is the tangent bundle of the product. Integrate the mass Euler class of $\mathcal V$ divided by the Euler class of its off-diagonal part, with the stated tautological insertions. Use the character convention giving $(w-m)/w$ after dividing by the tangent localization denominator. At generic masses and framing the off-diagonal denominators are units in the surface torus variables. The difference of the two Ext terms is supported at the point schemes. It splits over toric charts at a fixed point, and the tautological insertions do too. Ordinary localization thus gives the claimed product, with the framed tangent character of AKL Section 3. The integral is regular by properness. This is the unshifted part of the [earlier compact regularity argument](https://github.com/TheorySwampland/vafa-witten-duality/blob/main/research/vafa-witten-s-duality-2/work/horizontal-regularity.md), with arbitrary rank and exponential insertions.

Compare this product on the surface and at one blowup, with no line shifts. A homogeneous negative-degree term $L$ in the local logarithm satisfies
$$
 L(x,z-x)+L(x-z,z)-L(x,z)=0.
\tag{7}
$$
It is symmetric by exchange of axes, and its only possible poles off the axes have $z/x$ positive rational, by self-color hook weights. A largest positive pole $p$ is impossible by (7) at $z/x=p+1$. Thus $L(x,z)=x^{-N}f(z/x)$ with $f$ Laurent polynomial and $N>0$. For $N\ge3$, at infinity
$$
 f(t-1)-f(t)=-(1-t)^{-N}f(t/(1-t))=O(t^{-N}).
$$
This excludes positive powers, and the first nonconstant negative power must have exponent at most $1-N$. Since $f(t)=t^{-N}f(1/t)$, only the two endpoint powers $0,-N$ can survive. Substitution shows they occur only for odd $N$. At $N=2,1$ substitution gives respectively $c/(xz)$ and $c(1/x+1/z)$. In particular on $(x,z)=(s,-s)$ all higher odd terms vanish. This last assertion holds for every coefficient of the sources, so every connected cumulant of finitely many $\sum_b v_b^k$ has pole order at most two in $s$.

In the absence of sources, AKL's framing inversion symmetry, homogeneity and the pairing of tangent weights $w,x+z-w$ give the exact identity
$$
 Z(x,z;a,m)= Z(-x,-z;a,m-x-z).
$$
Indeed reflection $m\mapsto x+z-m$ leaves each tangent product unchanged, and simultaneous negation of parameters followed by framing inversion gives the display. A highest pole of odd degree is therefore impossible. This proves (6) and
$$
 H=-\tfrac12 F_m .
\tag{8}
$$
The argument initially used generic masses. The partition coefficients are polynomial in $m$, and at any tuple of distinct $a_j$ the only poles of their homogeneous expansion coefficients in the framing are at coincidences. Consequently (6)–(8) hold with derivatives at $a_j=j,m=1$. Also $F$ is translation invariant in the framing and homogeneous of degree two.

## Reduction to first and mixed derivatives

Let $d_i=a_i-a_{i-1}$ and write $F_i=\partial_{d_i}F$ at fixed framing mean. The analogous two-index notation means two gap derivatives. Put $b_i=i(r-i)/2$ and $g_{ij}=\min(i,j)(r-\max(i,j))/r$. Define the two combinations at $a_j=j,m=1$
$$
 \begin{aligned}
 L_i &= F_i-b_i\log q+\log c_i,\qquad
       c_i=\frac{i^i(r-i)^{r-i}}{r^r},\\
 L_{ij}&=F_{ij}-g_{ij}\log q+
       \log\frac{j(r-i)}{r(j-i)},\quad i<j,\qquad L_{ji}=L_{ij}.
 \end{aligned}
\tag{9}
$$
We claim
$$
 \log \frac{J_I^{\rm geom}}{J_\varnothing^{\rm geom}}
  =-\tfrac12\sum_{i\in I}L_i+
      \tfrac12\sum_{i\in I,\ j\notin I}L_{ij},
 \qquad J_I^{\rm geom}:=C_I^{-1}.
\tag{10}
$$

Use the individual exceptional components of the proof of [AKL Theorem 1.6](https://arxiv.org/abs/2602.07898v2). Let $\ell_{i-1}-\ell_i=\mathbf1_{i\in I}$, with arbitrary common translation. The ratio to the empty subset is the product of three factors.

* The degree factor is $q^{\frac12\sum_{i,j\in I}g_{ij}}$, since $g$ is the Gram matrix of the mean-zero framing step vectors.
* The finite edge factor in the cohomological limit is
$$
 \prod_{i\in I}\binom ri
 \prod_{i<j,\ i,j\in I}\frac{r(j-i)}{j(r-i)}.
$$
This is the specialization of AKL's combinatorial edge lemma.
* The remaining factor is the nonequivariant limit of
$$
 \frac{Z(x,z-x;a-\ell x,1)\,Z(x-z,z;a-\ell z,1)}
      {Z(x,z-x;a,1)\,Z(x-z,z;a,1)}.
$$
The exceptional line has the two chart characters $t_1,t_2$. The two shifts therefore increase precisely the gaps in $I$ by $x,z$, respectively.

One may take the cohomological limit first in this last comparison. At fixed $q$-degree restrict to a generic ray in the surface weights and use the two variables given by the radial coordinate and the scale tending to zero. After canceling the common scale of each numerator and denominator, nonzero framing denominators are analytic units at the joint origin. Self-color denominators are a radial monomial times a unit. Negative radial Laurent coefficients vanish for nonzero scale by regularity of the compact products in AKL and hence vanish at scale zero. The two constant-term operations commute.

Writing $\partial_I=\sum_{i\in I}\partial_{d_i}$, (6) makes the logarithm of the last factor $-\tfrac12\partial_I^2 F+\partial_I H$. Euler homogeneity and (8) give $2H_i=-F_i+\sum_j F_{ij}$ at this framing. Thus all diagonal second derivatives cancel. For the remaining factors, $\sum_jg_{ij}=b_i$ and
$$
 c_i^{-1}\prod_{j\ne i}\frac{\max(i,j)(r-\min(i,j))}{r|j-i|}
  =\binom ri^2 .
$$
This proves (10). It remains to identify $\exp L_i=E_i$ and $\exp L_{ij}=X_{ij}$.

## Deriving the polynomial curve

Use the self-dual weights $(s,-s)$ and $m=1$ with generic framing $a$, so $a_i-a_j\notin\mathbb Z$ for $i\ne j$. For a tuple $\boldsymbol\lambda$ of partitions and a box $b$ of color $i$ at row $l$, column $m'$, choose $v_b=a_i+(l-m')s$. Denote normalized averaging against the local weights by $\langle-\rangle$. Set
$$
 Y_{\boldsymbol\lambda}(x)
 =\prod_{i=0}^{r-1}(x-a_i)
   \prod_{b\in\boldsymbol\lambda}
          \frac{(x-v_b)^2-s^2}{(x-v_b)^2}.
$$
This is the product over addable corners divided by the product over removable corners, using the same coordinates. Let $W_{\boldsymbol\lambda}$ be the tangent product without the power of $q$. For an addable box of coordinate $v$ one has
$$
 \frac{W_{\boldsymbol\lambda+\Box}}{W_{\boldsymbol\lambda}}
   =\frac{1-s^2}{s^2}
        \frac{Y_{\boldsymbol\lambda}(v-1)Y_{\boldsymbol\lambda}(v+1)}
             {Y_{\boldsymbol\lambda}'(v)^2}.
\tag{11}
$$
Indeed, in character notation write $V=\sum_b e^{v_b}$, $W=\sum e^{a_i}$, $U=(1-e^s)(1-e^{-s})$ and $\mathcal E=W-UV$. The self-dual tangent character is $W^*V+V^*W-UV^*V$, as follows from the ADHM complex or the Ext formula. Its change is $e^{-v}\mathcal E+e^v\mathcal E^*-U$. In this change the corner $v$ cancels the two constant terms of $U$, leaving weights $\pm s$ and the other corner differences with their negatives. Applying the adjoint product gives (11). The poles of
$$
 \left\langle Y_{\boldsymbol\lambda}(x)+
 q(1-s^2)\frac{Y_{\boldsymbol\lambda}(x-1)
                        Y_{\boldsymbol\lambda}(x+1)}
                       {Y_{\boldsymbol\lambda}(x)}\right\rangle
\tag{12}
$$
at the unshifted corner coordinates cancel in pairs. In fact the residue of $Y_{\boldsymbol\lambda+\Box}$ there is $-s^2Y'_{\boldsymbol\lambda}(v)$. The two shifted numerator factors are regular there at generic parameters.

The logarithm of the random part of $Y_{\boldsymbol\lambda}(x)$ is a sum of $O(s^2)$ box insertions at infinity in $x$, by expanding $\log(1-s^2/(x-v_b)^2)$. For each Laurent coefficient in $x^{-1}$ these are finite polynomials in the sources of the pole bound. Every connected cumulant of $d$ such logarithms is $O(s^{2d-2})$. Therefore the limit factors for any fixed finite product of powers of rational profiles, including at shifted arguments. Denote the limiting one-profile mean by $Y(x)$. This reasoning at infinity suffices as an identity of rational functions in $x$ at each $q$-degree. Indeed the sum before taking the limit has finitely many terms and a finite $s$-pole order. A nonzero rational polar coefficient would have a nonzero Laurent expansion at infinity. The only possible poles of $Y$ are at $a_i$. The order of limits in (12) is justified at each fixed $q$-degree also for the cancellation statement. After cancellation the only remaining $x$-poles are at shifted corner coordinates, whose limits are disjoint from every $a_i$. Thus
$$
 Y(x)+qY(x-1)Y(x+1)/Y(x)
 \quad\text{is regular at every }a_i .
\tag{13}
$$

Two coefficients of the profile fix the periods and the quadratic Hamiltonian. First, at each $a_j$,
$$
 \frac1{2\pi i}\oint x\,d\log Y(x)=a_j .
\tag{14}
$$
Beyond the vacuum, $\log Y$ at every positive $q$-degree is a sum of poles of order at least two at the $a_j$, as is clear by expanding the mean of the logarithm at $s=0$ before the finite $q$-degree sums. In particular its residues vanish. Second, at infinity, with $e_1,e_2$ the elementary symmetric polynomials of the framing,
$$
 Y(x)=x^r\left(1-\frac{e_1(a)}x+
 \frac{e_2(a)+\partial_{\log q}F}{x^2}+O(x^{-3})\right).
\tag{15}
$$
Indeed the extra coefficient in $\log Y$ is $-s^2\langle|\boldsymbol\lambda|\rangle$ in the limit, which is $\partial_{\log q}F$ by (6).

Form the product
$$
 \mathcal G(x,z)=Y(x)
 \prod_{n\ge1}\left(1-z q^{n-1}\frac{Y(x-n)}{Y(x-n+1)}\right)
 \prod_{n\ge1}\left(1-z^{-1}q^n\frac{Y(x+n)}{Y(x+n-1)}\right).
\tag{16}
$$
At fixed $q$-degree this is Laurent polynomial in $z$ with rational $x$-coefficients. At each $a_i$, combining the two factors for $n=1$ with $Y(x)$ gives (13) minus the two regular terms $zY(x-1)+qz^{-1}Y(x+1)$. All remaining factors are regular there. The product satisfies $\mathcal G(x,qz)=-z^{-1}\mathcal G(x+1,z)$. This can be checked in the two products with one end factor extracted. The $z^n$ coefficients have $q$-orders growing at least quadratically in $|n|$, so all the shifts are valid. It follows that all translated poles at $a_i+\mathbb Z$ are absent too. By degree at infinity each coefficient is a polynomial of degree at most $r$ in $x$.

Put $\Theta_q(z)=\prod_{n\ge1}(1-q^n)\theta_q(z)$. Normalizing the leading coefficient by Jacobi's triple product gives a monic polynomial $P(x)$ of degree $r$ such that
$$
 \prod_{n\ge1}(1-q^n)\mathcal G(x,z)=
 G(x,z)=\sum_{l\in\mathbb Z}(-z)^l q^{l(l-1)/2} P(x-l).
\tag{17}
$$
In particular $P$ is the constant Laurent coefficient in $z$ on the left. Its linear symmetric coefficient is $-e_1(a)$, since the first correction from the product in $x^{-1}$ is $-rD\Theta_q$ whose constant coefficient vanishes. Write $P=x^r-e_1(a)x^{r-1}+p_2 x^{r-2}+\cdots$. The quotient of any two translates of $Y$ in (16) through order $x^{-2}$ depends on the framing at most through $e_1$. By (15),
$$
 p_2=e_2(a)+\partial_{\log q}F+\text{a term depending only on }r,q,e_1(a).
\tag{18}
$$

## Holomorphic period coordinates including the arithmetic locus

At $q=0$ one has $P(x)=\prod(x-a_j)$. For a monic polynomial $P$ with simple roots near the intended framing consider (17) directly with its convergent theta sum. On a sufficiently small fixed circle $|z|=\rho$ label the $r$ roots $x_j(z)$ of $G$ by continuation from the simple roots of $P$ at $q=z=0$, first setting $q=0$, then taking $q$ small. The period map is
$$
 A_j(P,q)=\frac1{2\pi i}\oint_{|z|=\rho} x_j(z)\,\frac{dz}{z}.
$$
It is holomorphic by the implicit function theorem uniformly over the circle, and at $q=0$ it returns the ordered roots of $P$. Hence $A_j=a_j$ uniquely determines $P$ holomorphically for small $q$ and $a$ near any ordered tuple of distinct numbers.

This analytic solution agrees with (17) from the instanton series. First take generic framing. At $q=0$ the inverse coordinate $z=Y(x)/Y(x-1)$ has a simple zero at $a_j$. At higher orders the same expression solves $G(x,z)=0$ formally by the first factor of (16). Inverting on a small contour around $a_j$ gives
$$
 A_j=\frac1{2\pi i}\oint x\,d\log\left(Y(x)/Y(x-1)\right)=a_j
$$
by (14), since the denominator is regular and invertible near that point in the formal expansion. To justify the contour change without assuming convergence of the instanton series, truncate all coefficients through a fixed order in $q$. The $q=0$ inverse is univalent on a neighborhood of the contour, and small truncated analytic perturbations remain invertible there on a thinner annulus. Their inverse and contour change agree through that order. The period is independent of the sufficiently small fixed radius at the level of formal coefficients by Cauchy's theorem. This proves the claimed identification for generic framing. Equality extends to the arithmetic tuple by holomorphicity of the period solution and coefficientwise regularity of $F$ at distinct framing. In particular (18) holds there with any gap derivatives. The sum of the periods equals the first elementary coefficient of $P$ by Viète, since $\operatorname{CT}_z D\log\Theta_q(z)=0$ on this circle.

At $a_j=j$ the solution is
$$
 G(x,z)=\Theta_q(z)\prod_{j=0}^{r-1}
              \big(x-j-T(q^j z)\big).
\tag{19}
$$
Indeed the right side is holomorphic in $z\in\mathbb C^*$ since at each zero of $\Theta_q$ only one factor has a simple pole. Its quasi-periodicity is exactly that of (17), using $T(Qw)=T(w)-r$, and its leading coefficient is $\Theta_q$. Its constant Laurent coefficient in $z$ is analytic at $q=0$ on the chosen circle. The periods are $j$ since $D\log\theta_Q$ has zero constant in $|Q|<|w|<1$. The cusp polynomial is $\prod_{j=0}^{r-1}(x-j)$ as required. Thus (19) follows by uniqueness.

Write $w$ for the coordinate on the normalization in (19), with $x=T(w)$ and $z=w$ on the initial sheet. The $j$-th branch at $z$ is obtained from $w=q^jz$ by adding $j$ to the $x$-coordinate. A crossing with the $i$-th shifted sheet occurs where
$$
 D_i(w):=T(w)-T(q^i w)-i=0 .
$$
This elliptic function has just two simple poles on the $Q$-torus. The implicit function theorem gives the simple zero $P_i$ of (1) since $T(w;0)=-rw/(1-w)$ and $T(q^i w)\to0$. Its second zero is $Q/(q^iP_i)$ by $T(Q/w)=-T(w)$. Also $P_{r-i}=1/P_i$ by $T(1/w)=r-T(w)$. The full list of crossing pairs on the normalization is therefore $P_i,P_i'$ for $1\le i<r$. For small positive $q$ they are all distinct on the torus and each crossing is ordinary. One sees this from the distinct fixed limits at the $P_i$ and the distinct powers of $q$ at the $P_i'$. The following computations are made there, which suffices to identify the cusp germs.

## Variations at the crossing

Take period derivatives of $x$ at fixed $w$ on the initial sheet of the polynomial family, then evaluate at the arithmetic locus. Denote these derivatives by $v_i=\partial_{d_i}x$ and $v_{ij}=\partial_{d_i}\partial_{d_j}x$. These are meromorphic elliptic functions of $w$ by implicit differentiation, since $x\mapsto x-r$ under $w\mapsto Qw$ and the shift is constant. Derivatives on the other sheets are obtained just by shifting the $w$ argument. Away from crossings and $w=1$ the roots are simple and finite. At $w=1$, where $x$ has its pole, both derivatives are regular and vanish. More precisely, for $\xi=\log w$,
$$
 v_i(w)=-\frac{2}{r^2}\,(\partial_{d_i}p_2)\xi+O(\xi^2),
 \qquad
 v_{ij}(w)=-\frac{2}{r^2}\,(\partial_{d_i}\partial_{d_j}p_2)\xi+O(\xi^2).
\tag{20}
$$
To see this, the infinite root has $x=r/\xi+O(1)$ throughout the family, by the leading two $x$-powers of $G$. At that root $G_x\sim x^{r-1}\Theta_q$. At fixed first elementary coefficient the variation of $G$ through order $x^{r-3}$ is
$$
 (\delta p_2)x^{r-2}\left(\Theta_q-(r-2)D\Theta_q/x+O(x^{-2})\right)
       +O(x^{r-3}\Theta_q).
$$
The parenthesis is asymptotic to $2\Theta_q/r$. Implicit differentiation and then another derivative prove (20). The factor $2/r$ here is essential.

For the $j$-th sheet the period of $v_i$ on $|w|=|q|^j\rho$ is $i/r-\mathbf1_{j<i}$, by varying the $i$-th gap at fixed mean. The period of $v_{ij}$ is zero on every sheet. We integrate functions against $d\log w/(2\pi i)$ throughout. A first derivative has at most simple poles at crossings. The residues on the two branches of a crossing sum to zero because the sum of the corresponding two roots is holomorphic there in all polynomial parameters. Take $0<\rho<\min_i|P_i(0)|/2$ first and then $q>0$ sufficiently small. Between the radii $q^j\rho$ and $q^{j-1}\rho$ for $1\le j<r$ the only crossing point is $P_j'$. Subtracting periods gives residue $-\mathbf1_{j=i}$ for $v_i$ there and zero for $v_{ik}$ for every $k$. Consequently
$$
 v_i(w)=D\log\theta_Q(w/P_i)-D\log\theta_Q(w/P_i')+i/r.
\tag{21}
$$
The principal parts and any one period fix this formula. On the outer circle the two logarithmic derivatives have means $0,1$, respectively.

Let $p=DT$, $\Delta_i=p(P_i')-p(P_i)$. By differentiating (21) at $1$ and using $p(1/w)=p(w)$, equations (18),(20) give
$$
 \partial_{\log q} L_i=\partial_{d_i}p_2=\tfrac r2\Delta_i,
\tag{22}
$$
since $\partial_{d_i} e_2(a)=-b_i$. The heat equation
$$
 \partial_{\log q}T=(T-r/2)\,p+(r/2) Dp
\tag{23}
$$
follows from Jacobi's triple product and $\partial_{\log q}\Theta_Q=(r/2)(D^2-D)\Theta_Q$. In the logarithmic derivative of $E_i$ the motion of $P_i$ cancels by (1). Terms from $D^2\Theta_Q/\Theta_Q$ give the $p$-difference of (22), and the remaining terms are
$$
 -b_i+iT(P_i')+\tfrac12\big(T(P_i')^2-T(P_i)^2\big)
           -\tfrac r2\big(T(P_i')-T(P_i)\big)=0 .
$$
Thus $E_i=\exp L_i$ by their equal leading coefficients $c_i$.

## Distinct mixed derivative

For $i\ne j$ define
$$
 M_{ij}=\log\frac{\theta_Q(P_i/P_j)\theta_Q(P_i'/P_j')}
                 {\theta_Q(P_i/P_j')\theta_Q(P_i'/P_j)}.
$$
Write $M_i=\partial_{\log P_i}M_{ij}$ and $M_j=\partial_{\log P_j}M_{ij}=-M_i$ holding $q$ fixed, so $M_i=v_j(P_i)-v_j(P_i')$. The following computation only uses logarithmic derivatives. At a crossing $P_l,P_l'$ write the two local roots for variable parameters as $c\pm\sqrt{d}$, with $c,d$ holomorphic in the base coordinate and the parameters, using the local monic quadratic factor. Choose the plus root to agree with $T(w)$ on the arithmetic locus. Then $2\sqrt d=D_l(w)$ there. The $i,j$ second derivative of the plus root is
$$
 c_{ij}+\frac{d_{ij}}{D_l}-\frac{2d_i d_j}{D_l^3},
$$
where subscripts on $c,d$ now denote partial derivatives. For $l=i$, (21) gives $d_i(P_i)=D D_i(P_i)$ and $2d_j/D_i=v_j(w)-v_j(q^i w)$. Thus the coefficient of $1/\log^2(w/P_i)$ is $-M_i/(D D_i(P_i))$. At $l=j$ the analogous result holds, and at every other crossing there is at most a simple pole. All residues of the mixed derivative vanish as proved above. Put $K_0(w)=-D^2\log\theta_Q(w)=-p(w)/r$, whose logarithmic principal part is $1/\log^2 w$ at $1$. The prescribed periods now give
$$
 v_{ij}(w)=\sum_{l=i,j}\frac{-M_l}{D D_l(P_l)}
          \big(K_0(w/P_l)-K_0(w/P_l')\big).
\tag{24}
$$
Both kernels have zero means on circles avoiding their poles. Taking $D$ at $1$ in (24) and using (18),(20) gives
$$
 \partial_{\log q} L_{ij}=\partial_{d_i}\partial_{d_j}p_2
 =\frac r2\sum_{l=i,j} M_l\,\frac{D^2D_l(P_l)}{D D_l(P_l)}.
\tag{25}
$$
Here $\partial_{d_i}\partial_{d_j}e_2(a)=-g_{ij}$. By (23) and implicit differentiation,
$$
 \partial_{\log q}\log P_l=-T(P_l)+r/2-
          \frac r2\frac{D^2D_l(P_l)}{D D_l(P_l)}.
\tag{26}
$$

We evaluate the explicit nome derivative of $M_{ij}$ with $P_i,P_j$ held fixed. Let $u=\log P_i$, $v=\log P_j$, $t=\log q$, $U_m=u+mit$, $V_n=v+njt$ for $m,n=0,1$, and
$$
 L(x)=D\log\theta_Q(e^x)-\tfrac12,\qquad
 \sum^\pm f=\sum_{m,n=0}^1(-1)^{m+n} f(U_m,V_n).
$$
The logarithmic heat equation yields, with $x=U_m-V_n$,
$$
 \left.\partial_t M_{ij}\right|_{P_i,P_j}
   =\sum^\pm\left[\tfrac r2(L'(x)+L(x)^2)+(mi-nj)L(x)\right].
$$
The additive term independent of $x$ cancels. Since $r(L(U_m)-L(V_n))=T(P_i)-T(P_j)-mi+nj$, subtraction of $(T(P_i)-T(P_j))M_i$ leaves
$$
 \tfrac r2\sum^\pm
  \Big(L'(x)+(L(U_m)-L(V_n)-L(x))^2-(L(U_m)-L(V_n))^2\Big).
$$
For the lattice of periods $2\pi i,\log Q$, $L$ equals the Weierstrass zeta function plus a linear function, by its poles, oddness and quasi-periods. The zeta addition law squares the bracketed three-term difference to $\wp(U_m)+\wp(V_n)+\wp(x)$. Since $L'=-\wp+\mathrm{const}$, only $r\sum^\pm L(U_m)L(V_n)=ij/r$ remains. Combining with (25),(26) proves
$$
 \partial_t M_{ij}=ij/r-\partial_t L_{ij}.
$$
For $i<j$, at the cusp
$$
 e^{M_{ij}}\sim q^i\left(1-\frac{P_i(0)}{P_j(0)}\right)
       =q^i\frac{r(j-i)}{j(r-i)} .
$$
Thus $X_{ij}=\exp L_{ij}$. Equations (9),(10) prove the first formula of (3) for the actual ratio. Finally AKL's proved blowup equations give
$$
 \sum_{\|I\|\equiv l\bmod r} J_I^{\rm geom}
   =\frac{\Theta_{A_{r-1},l}}{\eta^r},\quad l\bmod r.
\tag{27}
$$
The equation with $l=0$ fixes the common scale and proves (4).

## Continuation of the subset sum

The theta products, simple roots at the cusp and nonzero leading coefficients in (2),(3) give convergent Laurent expansions after removing the stated fractional powers. The same holds for the inverse of each $J_I$. For continuation over $\mathbb H$, the points of (1) form a degree-two divisor on each smooth torus, since the two poles of $D_i$ remain distinct. Thus they continue on a finite branched analytic cover, by local Weierstrass preparation. The two formulas in (2) are independent of the lifts of each $P_i$ modulo $Q^\mathbb Z$ by the quasiperiod of $\theta_Q$. Consequently, taking square roots and quotients in (3) gives meromorphic functions on a further finite cover locally over $\mathbb H$. We explain why (5) descends.

Write $\bar i=r-i$. Because $P_{\bar i}=1/P_i$, the only possible changes of the choices of points are products of the following switches. For a pair $\{i,\bar i\}$ replace the two pairs of lifts by
$$
 (P_i,P_i')\longmapsto(P_{\bar i}',Q P_{\bar i}),\qquad
 (P_{\bar i},P_{\bar i}')\longmapsto(P_i',Q P_i).
$$
This takes $E_i$ to $1/E_{\bar i}$ and $E_{\bar i}$ to $1/E_i$. It leaves $X_{i,\bar i}$ unchanged and takes $X_{ij}$ to $1/X_{\bar i,j}$ when $j$ is outside the switched pair. These follow by $\theta_Q(Qw)=-w^{-1}\theta_Q(w)$ and $\theta_Q(Q/w)=\theta_Q(w)$. On subsets define $\pi$ by exchanging membership of the two labels and then toggling both. Thus it interchanges the empty and full choices in that pair and fixes the two singleton choices. It preserves $\|I\|\bmod r$ and $|I|\bmod2$. Directly from (3) the switched ratio squared is
$$
 \frac{R_{\pi I}^2}{R_{\pi\varnothing}^2}.
\tag{28}
$$
In particular, the factors joining a switched index to an unswitched one replace the cut indicator in the exponent by its complement and reverse the sign. Dividing by the switched empty choice gives exactly (28).

It remains to settle signs. The geometric germs satisfy
$$
 R_I=\prod_{i\in I} R_{\{i\}}
                 \prod_{i<j,\ i,j\in I} X_{ij}^{-1}
\tag{29}
$$
by (3) with the positive cusp roots, or by (10). The right side of (28) before squaring, $R_{\pi I}/R_{\pi\varnothing}$, has exactly the same mixed multiplicative ratios (29) with the switched $X$'s. This follows by replacing each switched Boolean coordinate by one minus its partner in the product (29). Thus the only possible additional signs are $\prod_{i\in I}\epsilon_i$, $\epsilon_i=\pm1$. The actual analytic continuation of $J_I$ must have the form
$$
 \widetilde J_I=c(\tau)\left(\prod_{i\in I}\epsilon_i\right)J_{\pi I}.
$$
The identities (27) hold on every continuation since their right sides are single-valued. In each sum for residue $l$, the unique lowest exponent comes from $I=\{l\}$ if $l\ne0$, and from $\varnothing$ if $l=0$. Indeed for fixed sum of the ordered entries $\ell_j$ the quadratic degree is minimized exactly when all entries differ by at most one. The entries are nonincreasing and their jumps determine the subset uniquely. The leading coefficient is nonzero by the edge factor. Comparing leading coefficients in the continued sums near the starting cusp first gives $c(0)\prod_{i\in\pi^{-1}\varnothing}\epsilon_i=1$, in the sense of leading germs. Each preimage of a singleton has the same sign product as $\pi^{-1}\varnothing$, while differing by precisely one coordinate. Hence every $\epsilon_i=1$, and (27) now forces $c=1$. Thus (5) is unramified and single-valued, including at the branch locus by meromorphic descent.

## Congruence-subgroup transformation

This section proves a scalar law for the individual universal weights up to permutations, then the full finite Fourier law for the induced analytic candidate. It does **not** identify that candidate's other cusps with the geometric horizontal invariants.

Let $\zeta=e^{2\pi i/r}$ and interpret fractions with denominator two in $\mathbb F_r$. For a word $g$ in $S,T$ acting on $\tau$ by $-1/\tau,\tau+1$, respectively, define the multiplicative factor $W_g$ by composition from
$$
 W_S(\tau)=(\tau/i)^{-1/2},\qquad W_T=e^{-2\pi i r/24}.
$$
Here $i=\sqrt{-1}$ in the weight factor and the right-half-plane logarithm is used. Let $\rho_-$ be the word in the matrices
$$
 (\rho_-(S))_{lm}=r^{-1/2}\zeta^{lm},\qquad
 (\rho_-(T))_{lm}=\mathbf1_{l=m}\zeta^{-l^2/2}.
$$
The vector $B_l=\Theta_{A_{r-1},l}/\eta^r$ satisfies $B(g\tau)=W_g\rho_-(g)B(\tau)$ by Poisson summation and the coset exponent. For
$g=\left(\begin{smallmatrix}a&b\\ c&d\end{smallmatrix}\right)$ with $r\mid c$ one has
$$
 (\rho_-(g)f)(l)=\lambda_g\,\zeta^{-ab l^2/2} f(al),
 \qquad \lambda_g^8=1 .
\tag{30}
$$
For clarity, one may verify this by using $f(l)\mapsto\zeta^{y(l+x/2)} f(l+x)$ for $x,y\in\mathbb F_r$. Conjugation by the two generator matrices sends $(x,y)$ to $(y,-x)$ and $(x,y+x)$ respectively. Thus for an upper triangular element it sends $(x,y)$ to $(dx,bx+ay)$, as does the displayed monomial operator. Commutation with all modulations and translations forces their ratio to be scalar. Every nonzero entry of any word is a normalized finite quadratic sum times a power of $r^{1/2}$. At row and column zero the phase of the nonzero sum is an eighth root of unity by diagonalizing the homogeneous quadratic form, and its modulus in (30) is one by unitarity.

To transform (2), use additive coordinates with $\sigma=r\tau$, $P_i=e^{2\pi i u_i}$. Put
$$
 \phi(u;\sigma)=\frac{\vartheta_1(u\mid\sigma)}{\vartheta_1'(0\mid\sigma)},\qquad
 \alpha_i=(p_i\sigma+t_i)/r.
$$
The symbol $i$ in $2\pi i$ denotes the imaginary unit. Initially $p_i=i,t_i=0$ for the index $i$. Apart from the sign $(-1)^i$ in $E_i$, (2) becomes
$$
 \begin{aligned}
 \mathcal E_i&=e^{\pi i p_i(2u_i+\alpha_i)}
      \left(\frac{\phi(u_i+\alpha_i)}{\phi(u_i)}\right)^r,\\
 \mathcal X_{ij}&=e^{\pi i(p_i\alpha_j+p_j\alpha_i)/r}
 \frac{\phi(u_i-u_j-\alpha_j)\phi(u_i-u_j+\alpha_i)}
 {\phi(u_i-u_j)\phi(u_i-u_j+\alpha_i-\alpha_j)}.
 \end{aligned}
\tag{31}
$$
The point condition is $\partial_{u_i}\log\mathcal E_i=0$. In the first row use $\theta_Q(e^{2\pi i u})=\mathrm{const}(\sigma)e^{\pi i u}\phi(u;\sigma)$.

For any $\left(\begin{smallmatrix}A&B\\ C&D\end{smallmatrix}\right)\in\mathrm{SL}_2(\mathbb Z)$, the theta transformation
$$
 \phi\left(\frac{u}{C\sigma+D};\frac{A\sigma+B}{C\sigma+D}\right)
 =(C\sigma+D)^{-1}e^{\pi i C u^2/(C\sigma+D)}\phi(u;\sigma)
$$
shows that the quantities (31) in the transformed coordinates equal those with $(p_i,t_i)$ replaced by $(p_i,t_i)\left(\begin{smallmatrix}A&B\\ C&D\end{smallmatrix}\right)$ in the original coordinates. Indeed the quadratic correction in the second row is $2\alpha_i\alpha_j$ times the common factor in the exponential. The same covariance holds for the critical-point condition.

For $g$ as in (30), the matrix on $\sigma$ is $\left(\begin{smallmatrix}a&rb\\ c/r&d\end{smallmatrix}\right)$. Thus $p_i=ai,t_i=rbi$ after pullback. Write $p_i=l_i+r m_i$ with $1\le l_i<r$, and $n_i=bi$. Replacing $\alpha_i=l_i\sigma/r+m_i\sigma+n_i$ by $l_i\sigma/r$ in (31), the theta quasiperiods give a sign $(-1)^{p_i n_i+r(m_i+n_i)}$ in the first row and the factor $e^{\pi i(p_i n_j+p_j n_i)/r}$ in the second. The first sign cancels against $(-1)^{i-l_i}$ since $(1+a)(1+b)$ is even. Thus, up to switches of the two critical points,
$$
 E_i(g\tau)=E_{l_i}(\tau),\qquad
 X_{ij}(g\tau)=\zeta^{abij}X_{l_i l_j}(\tau).
\tag{32}
$$
The choices for $i,\bar i$ are linked by negation in additive coordinates, so the switches are precisely the ones already considered. Since $\sum_{i=1}^{r-1}i\equiv0\bmod r$, the multiplier on $R_I^2$ is $\zeta^{-ab\|I\|^2}$. For the unsquared ratios the phase $\zeta^{-ab\|I\|^2/2}$ gives the correct mixed ratios by (29). The singleton signs and common scale are fixed exactly as for (28), now comparing with the transformed sums (27),(30). Thus, for some product $\pi$ of pair switches on the resulting labels,
$$
 J_I(g\tau)=W_g\lambda_g\,
           \zeta^{-ab\|I\|^2/2} J_{\pi(aI)}(\tau),
 \qquad aI=\{ai\bmod r:i\in I\}.
\tag{33}
$$
Here the comparison of signs uses the equalities of germs on a chosen continuation to a neighborhood of the cusp in the original variable $\tau$. The formula is independent of a choice of single-valued global labels.

## Induced analytic solution

Let $L=H^2(X,\mathbb Z)$ with intersection pairing, $e=e(X)$ and $N=e-2=\operatorname{rk}L$. For $\mathbb C[L/rL]$ take the matrices
$$
 \rho(S)_{uv}=r^{-N/2}\zeta^{-u\cdot v},\qquad
 \rho(T)_{uv}=\mathbf1_{u=v}\zeta^{u^2/2}.
$$
We use the negative sign temporarily to give the composition convention consistent with (30). On vectors invariant under $u\mapsto-u$ the sign is immaterial. The form over $\mathbb F_r$ is equivalent to $b_+=2h-1$ positive and $b_-=10h-1-k$ negative unit squares by unimodularity and the determinant. Hence $\rho$ factors into $b_+$ copies of $\overline{\rho_-}$ and $b_-$ of $\rho_-$. For the upper triangular reduction this gives
$$
 (\rho(g)f)(u)=\lambda_g^{8h-k}\zeta^{ab u^2/2} f(au).
\tag{34}
$$
The signs in $\eta(rg\tau)^{-12}=W_g^{12}\eta(r\tau)^{-12}$ agree because $\eta^{12}$ has weight six and sign character modulo two, $r$ is odd, and $g$ and its matrix on $r\tau$ have the same reduction modulo two. In (5) a nonzero summand has $u^2\equiv k\|I\|^2\bmod r$. Equations (33),(34) thus prove
$$
 V(g\tau)= W_g^e \rho(g)V(\tau)
 \qquad (g\in\Gamma_0(r)).
\tag{35}
$$
This derivation applies on a minimal general-type surface. In Kodaira dimension zero or one one can use the same argument with the full basic sum in AKL. In that case each tuple weight has no pair factors, every output flux is isotropic, and relabeling $i\mapsto ai$ permutes the tuple sum. Point blowups tensor (35) with the $B_l$ law.

These slash operators are consistent for words. Indeed a word representing the identity has $W_g\lambda_g=1$ from $B$, $W_g^{12}=1$ from the eta identity, and $\lambda_g^8=1$ by (30), giving $W_g^e\rho(g)=1$. Define a right action $f|g=W_g^{-e}\rho(g)^{-1}f(g\tau)$. Representatives of $\Gamma_0(r)\backslash\mathrm{SL}_2(\mathbb Z)$ are $1,ST^j$ for $0\le j<r$, as seen from the projective bottom row modulo $r$. Therefore
$$
 Z^{\rm an}=V+\sum_{j=0}^{r-1}(V|S)|T^j
\tag{36}
$$
is invariant under both generators in this slash convention. The vertical vector is even by reversal of indices $i\mapsto r-i$, and so is (36). Thus the $S$ law in (36) is exactly the required flux transformation with positive Fourier sign after division by $r$ for SU, since $1+N/2=e/2$.

Write $\Psi=r(V|S)$. The second term in (36) is the exponent filter of $\Psi$ to $-re/24-(r-1)u^2/(2r)+\mathbb Z$ in component $u$, provided one uses its actual convergent expansion at this other cusp. Indeed $(V|S)|T^r=V|S$ by (35), so the $r$ translates remove exactly the disallowed exponents. The following construction supplies that expansion.

## The other cusp

Use $p=e^{2\pi i\tau/r}$ and $u=p^{1/2}=q^{1/(2r)}$. Put $\omega_j=\zeta^{-j}$. On this torus take the following branches for $j=1,\ldots,r-1$, with $D=w\partial_w$:
$$
 \begin{aligned}
 D\log\theta_p(w_j)&=(D\log\theta_p)(w_j'),\qquad w_j'=\omega_j w_j,\\
 w_j&=i u\exp(\pi i j/r)(1+O(u)),\qquad w_{r-j}=p/w_j .
 \end{aligned}
\tag{37}
$$
Here the first expression on the left denotes evaluation of the logarithmic derivative. The implicit function theorem after scaling $w=u z$ applies, since $D\log\theta_p(uz)=u(-z+1/z)+O(u^2)$ and the limiting simple roots satisfy $z^2=-1/\omega_j$.

Define
$$
\begin{aligned}
 E_j^*&=\left(\frac{\theta_p(w_j')}{\theta_p(w_j)}\right)^r,\\
 X_{jl}^*&=\frac{\theta_p(w_j/w_l')\theta_p(w_j'/w_l)}
 {\theta_p(w_j/w_l)\theta_p(w_j'/w_l')},\\
 R_I^*&=\left(\prod_{j\in I}(E_j^*)^{-1}
               \prod_{j\in I,\ l\notin I}X_{jl}^*\right)^{1/2},\\
 \mathcal P_I(u)&=
 \frac{\sum_{l\bmod r}\Theta_{A_{r-1},l}(\tau)}
      {\prod_{n\ge1}(1-q^n)^r}
       \frac{R_I^*}{\sum_{\|A\|\equiv0\bmod r} R_A^*}.
\end{aligned}
\tag{38}
$$
All square roots are **positive at zero**. To check the formulas and this branch, apply (31) with matrix $S$ to $\sigma=\tau/r$. Now the transformed torsion parameters are $(0,-j)$ and the sign $(-1)^j$ from $E_j$ cancels against the conversion from $\phi$ to multiplicative theta. Thus (2) becomes the first two expressions of (38), up to switching point choices. The limiting values are
$$
 E_j^*(0)=1,\qquad X_{jl}^*(0)=\beta_{jl}^2,\qquad
 \beta_{jl}=\frac{\sin((j+l)\pi/(2r))}{\sin(|j-l|\pi/(2r))}>0.
\tag{39}
$$
We justify the sign and the match with the original cusp by continuation along the imaginary axis.

For $0<p<1$ the real function
$$
 f(x)=\frac{d}{dx}\log\theta_p(\sqrt p\,e^{2\pi i x})
$$
is odd, periodic, positive on $(0,1/2)$ by the product formula, and zero at the endpoints. It is strictly concave there. Indeed $f''$ is a nonzero constant multiple of $\wp'(x+\sigma/2)$ and that derivative has no zeros inside this interval. For $0<d<1/2$ the equation $f(x)=f(x-d)$ has a unique simple solution $x=x(d)\in(d,1/2)$. The point $x$ lies on the decreasing side of the maximum and $x-d$ on the increasing side. Implicit differentiation gives $0<x'(d)<1$. The other solution modulo the period lattice is $1-(x-d)$, by oddness and the degree-two divisor. The solutions of (37) for $j<r/2$ are given by $w_j=\sqrt p\,e^{2\pi i x(j/r)}$ and $w_j'=\sqrt p\,e^{2\pi i(x(j/r)-j/r)}$, as follows from the first harmonic at $p=0$. For larger $j$ use their reflected partners. These points are all distinct by the strict inequalities just derived. A pair switch exchanges the corresponding two pairs of points with the primed and unprimed labels interchanged. It preserves distinctness.

Under $S$ the original $P_j$ in (1) corresponds to some one of these solutions at every parameter along the imaginary axis, since the two solutions are simple and exhaust the divisor. No pole, zero or collision occurs in the factors of (2) there. The original $R_I$ thus continue as positive functions. They are real by the real initial condition and Schwarz reflection along this interval, and never vanish by (3). At the transformed end, (39) fixes the positive choices for (38). Any switches are absorbed by the subset permutation in (28), preserving both the norm modulo $r$ and the parity. The positive square roots agree exactly under (28) on this path. Normalizing by (27) at $l=0$ and using the $S$ law of $B_0$ gives
$$
 q^{r/24}(r\tau/i)^{1/2}J_I(-1/\tau)=\mathcal P_{\pi I}(u)
\tag{40}
$$
for some such permutation. Equations (37)–(39) show directly that these are convergent germs with nonzero constant terms. In particular
$$
 \mathcal P_I(0)=
 \frac{r\prod_{j\in I,\ l\notin I}\beta_{jl}}
 {\sum_A\prod_{j\in A,\ l\notin A}\beta_{jl}},
$$
since all residue sums in (27) after transformation and normalization have constant term one.

Put $g(u)=\prod_{m\ge1}(1-u^{2m})^{-12}$. For the minimal general-type surface, substitution of (40) into $\Psi=r(V|S)$ now gives
$$
 \boxed{
 \Psi_c(\tau)=q^{-h/(2r)+rk/24}\,
 r^{2-h+k} g(u)^h
 \sum_{I\subseteq[r-1]}(-1)^{h|I|}\zeta^{(cK)\|I\|}
 \mathcal P_I(u)^{-k}.}
\tag{41}
$$
The power of $r$ is $1-(e-2)/2-h+6h+k/2$. The sum is unchanged by $\pi$, and the powers of $\tau/i$ cancel because $e=12h-k$. For any fixed charge the required horizontal target is the coefficient of $u^{\operatorname{vd}}$ after removing the prefactor $q^{-h/(2r)+rk/24}$. This target also specifies the non-algebraic twisted coefficients, since the vertical vector vanishes there. The normal convergence near this cusp and meromorphic continuation of the induced candidate (36) are proved by (35)–(41). Verification of the geometric coefficients remains a separate task.
