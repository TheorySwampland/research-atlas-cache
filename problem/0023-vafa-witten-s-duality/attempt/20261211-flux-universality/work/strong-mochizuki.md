# The rank-two horizontal formula by extraction from elliptic surfaces

Lacia · atlas-23 · 2026-12-11. New deduction from the published geometric inputs below, for independent review. The argument proves the Euler specialization of [Göttsche–Kool, Conjecture 5.7](https://arxiv.org/pdf/1703.07196v4#page=20) for the surfaces in #23 and the Euler specialization of their numerical Conjecture 5.1 for $\beta_4\ge2$. It uses the original chamber form of Mochizuki's theorem. The [two-line comparison](horizontal-pair.md) extends the formula to strictly semistable horizontal coefficients. The non-algebraic fluxes require a separate comparison.

## Statement

Let $S$ be a smooth projective surface over $\mathbb C$ with $H_1(S,\mathbb Z)=0$ and $p_g>0$. Let $H$ be ample, let $c$ be an algebraic determinant class and $N$ an integer. Write

$$
h=\chi(\mathcal O_S),\qquad k=K_S^2,\qquad x=c^2,\qquad
y=cK_S,\qquad p=(x-y)/2,\qquad v=4N-x-3h.
$$

Use the divisor convention $\mathrm{SW}(0)=1$ for the Seiberg–Witten invariant. Put

$$
g(u)=\prod_{j\ge1}(1-u^{2j})^{-12},\qquad
D_i(u)=\frac{\displaystyle\sum_{d\equiv i\bmod2}u^{d^2}}
{\displaystyle\prod_{j\ge1}(1-u^{4j})^2},\qquad
D_\pm=D_0\pm D_1.
$$

**Theorem.** Assume every Gieseker $H$-semistable sheaf of rank two and Chern classes $(c,N)$ is stable. For the coarse moduli scheme $M=M^H_S(2,c,N)$ with its fixed-determinant obstruction theory,

$$
\boxed{\displaystyle
e^{\rm vir}(M)
=[u^v]\ 2^{2+k-h}g(u)^h
\sum_{a}\mathrm{SW}(a)(-1)^{ac}
D_+(u)^{aK_S-k}D_-(u)^{-aK_S}.}
\tag{1}
$$

The hypothesis is coefficientwise. In particular it holds for every $N$ if $cH$ is odd. The count is zero for $v<0$ by virtual dimension and the right side then also vanishes.

The proof changes the residue variable to make $p$ a single Laurent coefficient index. On elliptic surfaces and their blowups this index can vary while the other inputs stay fixed. Their known counts give a Laurent-polynomial bound and an evaluation map. The elementary symmetric functions of two variables allow passage to general type. The bound gives exactly the required charge range, before twisting up by $H$.

## Geometric input and convention

* Use [Göttsche–Kool, arXiv:1703.07196v4, Theorem 2.3, Remark 2.4, Proposition 3.3 and Corollary 3.4](https://arxiv.org/pdf/1703.07196v4#page=9) at refinement parameter $1$. These provide the chamber formula, the seven universal series and the coarse-space normalization. The variable $y$ here is the intersection $cK_S$. The stronger chamber removal in [Kool–Manschot–Thomas, arXiv:2612.15810v1, Theorem 12.14 and Corollary 12.18](https://arxiv.org/pdf/2612.15810v1#page=35) is available for $cH$ odd. The test surfaces below can always be polarized in the original chamber.
* For the basic classes use [Dürr–Kabanov–Okonek, arXiv:math/0408131v1, Theorem 4.12, Proposition 4.20 with its proof, and Proposition 5.8](https://arxiv.org/pdf/math/0408131v1#page=51), together with the identification of Poincaré and Seiberg–Witten invariants in [Kool, arXiv:1303.5340v3, §2.3 and Proposition B.2](https://arxiv.org/pdf/1303.5340v3#page=12). In particular $a^2=aK_S$ and $\mathrm{SW}(K_S-a)=(-1)^h\mathrm{SW}(a)$. On a blowup every $a$ produces the two choices $a$ and $a+e$ with the same invariant, where $e$ is the exceptional class and pullbacks are suppressed. For successive blowups use total pullbacks of exceptional classes so that the intersection matrix stays $-I$.
* On the test surfaces use [Yoshioka, arXiv:math/0106118v1, Theorems 0.2 and 6.15](https://arxiv.org/pdf/math/0106118v1#page=2) and the Hilbert-scheme Euler product. For their blowups use [Kuhn–Leigh–Tanaka, arXiv:2205.12953v2, Situation A, Theorem 1.4 and Corollary 1.7](https://arxiv.org/pdf/2205.12953v2#page=2). The oriented stack on either side has degree $1/2$ over its coarse space, so the same multiplier holds for the coarse virtual Euler numbers.

## Formal change of variable

Write $A_i=A_i(s,1,Q/s)$ for the seven universal series of Göttsche–Kool, Proposition 3.3. Introduce

$$
\begin{aligned}
U&=\frac{2s}{1+2s},\qquad V=\frac{-2s}{1-2s},\\
A&=\frac{sUV}{2}A_7,\qquad B=A_6,\qquad C=\frac{UV}{2}A_3^2,\qquad D=V A_3 A_5,\\
E&=\frac{U^3V}{2Q}A_1A_4,\qquad F=\frac{2Q}{U^2V^2}A_2 .
\end{aligned}
\tag{2}
$$

For a basic class $a$ put $b=ac$ and $t=aK_S$. The contribution before multiplication by $\mathrm{SW}(a)$ is

$$
-2\,[Q^N]\operatorname{CT}_{s}
 A^h B^k C^p D^y E^t F^b.
\tag{3}
$$

This is the expression of Corollary 3.4 after combining the factors for $a^2=aK_S$ and $c^2=2p+y$. In particular the argument of $A_i$ is $Q/s$ because the charge-dependent power $2^N$ has already been absorbed. We use the full sum in (3) when

$$
N<2h+p,\qquad cH>2K_SH,\qquad cH>2\max_{a\ {\rm basic}}aH.
\tag{4}
$$

These strict inequalities imply the required Hilbert-polynomial and slope conditions. Under the stability assumption in (1) we can impose (4) by tensoring with $\mathcal O_S(jH)$, $j\gg0$. The new charges are $(c+2jH,N+jcH+j^2H^2)$. This preserves the moduli scheme and its trace-free theory, $v$, and the signs in (1). It increases $\chi(E_{\rm sheaf})=2h+p-N$ by $j(c-K_S)H+j^2H^2$.

Set $Q=u^4,\ s=u/z$. The formal variables $u,z$ first record virtual dimension and the old residue. Each $A_i$ now belongs to $\mathbb C((z))[[u]]$, with $[u^0]A_i=1+O(z^4)$. Here is the pole bound that justifies this. In [Göttsche–Kool, Definition 3.2](https://arxiv.org/pdf/1703.07196v4#page=11) a term at total length $j$ integrates over dimension $2j$. The tautological Euler classes have total degree $j$ and the moving Euler denominator has degree $2j$, using complex degrees. The degree $d$ part of the total Chern class thus gives a scalar times $s^{d-3j}$ after integration. Consequently after multiplying by $(Q/s)^j$ it is a multiple of $u^d z^{4j-d}$ with $d\ge0$. The same support bound holds for the seven factors by taking logarithms, solving the independent linear system of seven test triples in Proposition 3.3, then exponentiating. The argument only concerns formal series.

Define $w$ by

$$
w^2=\frac{u^2}{C},\qquad
w(z,0)=\frac{z}{\sqrt{-2}}\bigl(1+O(z^4)\bigr).
$$

Choose one square root throughout. The equation has a unique solution with this initial sign, and it has a compositional inverse $z=z(w,u)$. Indeed the $u^0$ coefficient is an ordinary change of uniformizer. One lifts recursively in $u$, dividing by its invertible derivative. Each lifted coefficient is Laurent with a finite lower bound. Substitution into an infinite Laurent series is well-defined since at fixed $u$-degree only finitely many derivatives of its coefficients enter. Write

$$
J=\frac{w}{z}\frac{\partial z}{\partial w},\qquad
A_*=\frac{A}{u^3},\qquad W=J A_*^2,\qquad
P=B^{-1},\quad R=(BE)^{-1},\quad X=\frac uD,\quad Y=\frac{u}{DF}.
$$

All these series and their inverses lie in $\mathbb C((w))[[u]]$. For example, at $u=0$ and $z\to0$, the leading terms of $A_*,P,R,X,Y$ are $-2z^{-3},1,-z^4/8,-z/2,-4z^{-3}$, respectively. The Jacobian has leading term $1$.

For fixed $N$ the old constant term in (3) becomes a $z$-constant term after extracting $u^{4N}$. Indeed $Q^i s^j=u^{4i+j}z^{-j}$ and only $j=0$ survives. Changing the latter constant term to $w$ introduces the factor $J$. The identity $\operatorname{CT}_w J z^j=\mathbf1_{j=0}$ follows for $j\ne0$ by logarithmic differentiation of $z^j$ and for $j=0$ by writing $z$ as $w$ times an invertible factor of valuation zero at $u=0$. It extends coefficientwise using the finite derivative property just proved. Hence the full sum of (3) is

$$
-2 [u^v w^{2p}]\ W\, T_S,\qquad
T_S=A_*^{h-2}\sum_a\mathrm{SW}(a)
 P^{t-k}R^{-t} X^{b-y}Y^{-b}.
\tag{5}
$$

Indeed $C^p=u^{2p}w^{-2p}$, $D^y F^b=u^y X^{b-y}Y^{-b}$, and $B^k E^t=P^{t-k}R^{-t}$.

Put

$$
m_\ell=PX^\ell+RY^\ell,\qquad
G=A_*(X^{-1}-Y^{-1}),\qquad
L_\ell=w^{\ell(\ell-1)}m_\ell\qquad(\ell\in\mathbb Z).
\tag{6}
$$

Under $(w,u)\mapsto(iw,iu)$, $z$ goes to $iz$ by uniqueness of the lift. This fixes $s,Q,J,P,R$ and multiplies $A_*,X,Y$ by $i$. Consequently $W$ acquires $i^{-6}$, $G$ is unchanged, and $m_\ell,L_\ell$ acquire $i^\ell,i^{\ell^2}$ respectively. This grading will account for every parity projection.

## Evaluation on a family of elliptic surfaces

For $n\ge0$ take a sectioned elliptic surface $S_0\to\mathbb P^1$ with $h=n+2$ and only irreducible nodal singular fibers. Such a surface exists for every $h\ge2$. For instance, on the Weierstrass model with fundamental line bundle $\mathcal O(h)$ take the two coefficients $s_0^{4h},s_1^{6h}$ in homogeneous coordinates $[s_0:s_1]$. The discriminant has $12h$ simple zeros, the coefficients have no common zero, and the total surface is smooth. For section $\sigma$ and general fiber $f$ one has

$$
\sigma^2=-h,\quad \sigma f=1,\quad f^2=0,\quad K_{S_0}=nf,\quad
q(S_0)=0,\quad e(S_0)=12h.
$$

The basic polynomial is $(1-Z^f)^n$ by the divisor formula cited above. For the integer $p_0$, take

$$
c_0=\sigma+(p_0+h-1)f,\qquad c_0^2=2p_0+n,\qquad c_0 K_{S_0}=n.
$$

Choose $H_0=\sigma+j f$, $j$ arbitrarily large with $c_0H_0=j+p_0-1$ odd. For each fixed charge with virtual dimension $v_0$, the virtual Euler number is $[u^{v_0}]g(u)^h$.

Here are details of the last assertion. For $j\gg0$ each semistable sheaf restricts stably to the generic fiber. Otherwise saturate a destabilizing line on that fiber to get a rank-one subsheaf of class $d$. Put $\delta=2d-c_0$. Then $\delta f\ge1$, $\delta H_0\le0$, and $\delta^2\ge c_0^2-4N_0$ by the two rank-one factors' nonnegative point lengths. On the other hand projection to the plane spanned by $H_0,f$ gives

$$
\delta^2\le 2(\delta H_0)(\delta f)-H_0^2(\delta f)^2\le -H_0^2,
$$

a contradiction for large $j$. A trace-free canonical endomorphism is therefore zero on the generic fiber, hence zero everywhere. The moduli scheme is smooth of its virtual dimension when nonempty. Yoshioka's Hodge-polynomial equality now gives the Euler number of $S_0^{[v_0/2]}$, as $q(S_0)=0$. Here $v_0$ is even. The Hilbert-scheme Euler product gives $g(u)^h$.

For clarity, nonemptiness for the allowed $v_0\ge0$ also follows directly. Start with the extension

$$
0\longrightarrow\mathcal O\longrightarrow T
\longrightarrow\mathcal O(\sigma-hf)\longrightarrow0
$$

whose restriction is nonsplit on the generic elliptic fiber. In fact $R^1\pi_*\mathcal O(-\sigma)=\mathcal O(-h)$ by the section sequence and $\pi_*\mathcal O(-\sigma)=0$, so the extension group is $H^0(\mathbb P^1,\mathcal O)$ and its nonzero element works. This is a generically fiber-stable bundle of virtual dimension $0$. To get the other determinant parity, make an elementary modification along a smooth fiber by a degree-one line quotient. Such a quotient exists by Riemann–Roch and stability there. A nonzero map to a degree-one line has image of degree at least one and is surjective. The new determinant is $\sigma-(h+1)f$ and the second Chern number stays $0$, giving virtual dimension $2$. Twisting by fiber multiples now gives either allowable determinant $c_0$ at the least nonnegative virtual dimension in its residue class. Kernels of point quotients add four to that dimension at each step. For each resulting sheaf, generic fiber stability implies slope stability for $j\gg0$, by bounding subsheaf slopes for one ample polarization and using the strict integral gap in fiber degree.

Blow up $S_0$ at any finite number of distinct points with exceptional classes $e_i$, and take $c=c_0+\sum_i\ell_i e_i$, $\ell_i\in\mathbb Z$. Then

$$
x=2p_0+n-\sum_i\ell_i^2,\quad y=n-\sum_i\ell_i,\quad
p=p_0-\sum_i\ell_i(\ell_i-1)/2.
$$

The blowup formula computes the actual invariant as

$$
[u^v]\ g^{n+2}\prod_i D_{\ell_i\bmod2}.
\tag{7}
$$

Indeed the multiplier of Kuhn–Leigh–Tanaka in the virtual dimension variable is exactly $D_{\ell_i\bmod2}$. Tensoring by a multiple of the exceptional curve adjusts the determinant to their convention $-k'e_i$ with $0\le k'<2$, preserving the slope condition and $v$. At each step take $H'=j'H-e_i$ with $j'$ arbitrarily large and of the parity giving odd pairing with the new determinant. This realizes their pullback slope chamber and allows the next blowup. For fixed output degree only finitely many nonnegative input dimensions are needed, since each multiplier has nonnegative powers and negative-dimensional Euler numbers vanish. One can choose all polarizations successively for those finite sets. The two intersection inequalities of (4) hold throughout by taking the initial $j$ and then each $j'$ large. Thus the only remaining condition for using the full sum (3) is the first inequality of (4).

In (5) the base contributes $G^n$ by the binomial basic polynomial. Each blowup contributes $m_{\ell_i}$, since the two basic-class choices at that point change $(t,b)$ by $(0,0)$ and $(-1,-\ell_i)$. Equivalently one can move the coefficient index back to $2p_0$ by using $L_{\ell_i}$. Consequently for $v\ge0$ one has

$$
-2[u^v w^{2p_0}]\, W G^n\prod_i L_{\ell_i}
=[u^v]\,g^{n+2}\prod_i D_{\ell_i\bmod2}
\tag{8}
$$

whenever

$$
v+2p_0\equiv -6+\sum_i\ell_i^2\pmod4,\qquad
2p_0>v-4n-10+\sum_i(\ell_i^2-2\ell_i).
\tag{9}
$$

The congruence makes $N=(v+x+3h)/4$ integral, and the inequality is exactly $4(2h+p-N)>0$. The grading after (6) says that for fixed $v$ all powers of $w$ in this expression are in the indicated single residue class modulo four. If that residue is odd, the right side of (8) vanishes by parity. This handles the cases in which no $p_0$ satisfies the congruence.

## The Laurent-polynomial bound

For a formal expression $Z$ in $\mathbb C((w))[[u]]$ set

$$
\mathcal R(Z)=(1-w^4)\frac{W(w,u)Z(w,u)+W(-w,u)Z(-w,u)}{2}.
$$

For $Z=G^n\prod_i m_{\ell_i}$, (8)–(9) imply

$$
\begin{aligned}
[u^v]\mathcal R(Z)&\in\mathbb C[w^2,w^{-2}],\\
\deg_w[u^v]\mathcal R(Z)&\le v-6-4n-\sum_i\ell_i,\\
\mathcal R(Z)|_{w=1}&=-\tfrac12\,g^{n+2}\prod_i D_{\ell_i\bmod2}.
\end{aligned}
\tag{10}
$$

To see the bound, for the product of the $L_{\ell_i}$ subtract two coefficients four exponents apart. The difference is zero once the exponent exceeds $v-4n-6+\sum_i(\ell_i^2-2\ell_i)$. Removing the monomial $\prod_i w^{\ell_i(\ell_i-1)}$ gives the stated bound. All Laurent series already have a lower bound at fixed $v$. The last identity follows by telescoping in the one even residue class, with zero in the odd case. In particular one only evaluates Laurent polynomials at $w=1$.

The constants at $u=0$ needed for division follow from the same identity. Write $Z_0=Z|_{u=0}$ locally in this paragraph. The series $W_0$ is even, has order $-6$ at $w=0$, and begins with $-w^{-6}/2$. The leading terms after (2)–(5) show that $(m_0)_0,(m_1)_0,(m_2)_0$ have orders at least $0,1,-2$ respectively. By (10) at $v=0$ applied to $1,m_0,m_2,m_1^2$, the respective degrees are at most $-6,-6,-8,-8$. In all four cases the full product with $W_0$ is even by the grading. The first three Laurent polynomials are therefore single monomials with the coefficients fixed by evaluation, and the last is zero since its lowest possible exponent is $-4$. This proves

$$
W_0=-\frac{w^{-6}}{2(1-w^4)},\qquad
(m_0)_0=1,\quad (m_1)_0=0,\quad (m_2)_0=w^{-2}.
\tag{11}
$$

To extend (10) assign degrees

$$
\mathrm{wt}(w^{2j})=2j,\qquad
\mathrm{wt}(G)=-4,\qquad
\mathrm{wt}(m_\ell)=-\ell.
$$

For each integer $d$ let $\mathcal B_d$ be the $u$-adic closure of the span of monomials of degree at most $d$ in these generators, with complex scalar coefficients. In particular $\mathcal B_d\mathcal B_{d'}\subseteq\mathcal B_{d+d'}$. Equation (10) gives for every $Z\in\mathcal B_d$

$$
\deg_w[u^v]\mathcal R(Z)\le v-6+d.
\tag{12}
$$

The functional $\varepsilon(Z)=-2 g^{-2}\mathcal R(Z)|_{w=1}$ is a unital algebra homomorphism on $\bigcup_d\mathcal B_d$ with

$$
\varepsilon(w^{2j})=1,\qquad
\varepsilon(G)=g,\qquad
\varepsilon(m_\ell)=D_{\ell\bmod2}.
\tag{13}
$$

In fact its value factors on every monomial by (10), and the even powers of $w$ commute with the projection. Both (12) and the homomorphism property extend by taking successively longer truncations in $u$. This argument does not assert multiplicativity of the even-part operation itself.

If $Z\in\mathcal B_d$ has $Z|_{u=0}=c_* w^d$ with $d$ even and $c_*\ne0$, then $Z^{-1}\in\mathcal B_{-d}$. Expand in the $u$-adically small expression $1-Z/(c_* w^d)\in\mathcal B_0$.

## Eliminating the two roots

The two moments at adjacent indices give the identities

$$
\begin{aligned}
\Delta_m &=m_0m_2-m_1^2=PR(X-Y)^2,\\
s_1&=\frac{m_0m_3-m_1m_2}{\Delta_m}=X+Y,\qquad
s_2=\frac{m_1m_3-m_2^2}{\Delta_m}=XY .
\end{aligned}
\tag{14}
$$

By (11), $\Delta_m|_{u=0}=w^{-2}$ and $s_2|_{u=0}=-w^{-2}$. Thus $\Delta_m,s_2\in\mathcal B_{-2}$, $\Delta_m^{-1},s_2^{-1}\in\mathcal B_2$ and $s_1\in\mathcal B_{-1}$. This also proves that $X-Y$ is invertible over $\mathbb C((w))[[u]]$. A symmetric homogeneous Laurent polynomial of ordinary degree $j$ in $X,Y$ belongs to $\mathcal B_{-j}$ by writing it in $s_1,s_2^{\pm1}$. More generally in symmetric polynomials with additional coefficients one can count each $X,Y$ with weight $-1$ and each inverse with weight $+1$, then add the weights of the coefficients. This follows by multiplying by a high common power of $XY$ and using the homogeneous fundamental theorem of symmetric polynomials.

The key claim is

$$
\boxed{T_S\in\mathcal B_{\,y-5(h-2)}.}
\tag{15}
$$

First consider a complementary pair of formal summands with $h\ge2$, $k\ge h-3$, $b,t,y$ arbitrary integers. Its expression in (5), omitting the common Seiberg–Witten coefficient, is

$$
T_{\rm pair}= A_*^{h-2}
\bigl(P^{t-k}R^{-t}X^{b-y}Y^{-b}
+(-1)^h R^{t-k}P^{-t}Y^{b-y}X^{-b}\bigr).
$$

Write $\delta=X-Y$, $L(Z)=m_0 Z-m_1$. Then

$$
L(X)=R\delta,\qquad L(Y)=-P\delta,\qquad
L(X)L(Y)=-\Delta_m,\qquad A_*=-s_2 G/\delta.
$$

It follows that

$$
T_{\rm pair}
=\frac{(-1)^t(-s_2G)^{h-2}}{\Delta_m^k}
\delta^{k-h+2}\Bigl[
 L(X)^{k-t}L(Y)^t X^{b-y}Y^{-b}
 +(-1)^{h+k}L(Y)^{k-t}L(X)^tY^{b-y}X^{-b}
\Bigr].
\tag{16}
$$

Each negative exponent of $L(X)$ or $L(Y)$ can be removed using their product $-\Delta_m$. The replaced inverse has weight $+1$. Put $j=k-h+2$. When $j\ge0$, the bracket multiplied by $\delta^j$ is symmetric, since the swap changes both factors by $(-1)^j$. For $j=-1$ the bracket is antisymmetric and divisible by $X-Y$ in Laurent polynomials, with the extra coefficients treated as scalars. Division gives a symmetric expression and raises its weight by one. More explicitly one may clear inverse powers of $L$ with a common symmetric denominator and clear Laurent powers by $s_2$. The numerator is then a difference of exchanged monomials, and division of each such difference by $X-Y$ has the asserted weight. These operations all take place before the substitution of $s_1,s_2$ from (14).

Counting weights in (16) therefore gives

$$
-6(h-2)+2k-(k-h+2)-k+y=y-5(h-2).
$$

This proves (15) for a pair in the indicated range. In particular, on a minimal surface of general type the only basic classes are $0,K_S$, with values $1,(-1)^h$. Noether's inequality $k\ge 2p_g-4=2h-6$ for $h\ge3$ and $k>0$ for $h=2$ give the required bound. For a K3 surface one has $T_S=1$.

Next consider a minimal properly elliptic surface. The base is $\mathbb P^1$ since $q(S)=0$. Write $f$ for a general fiber, $r_i f_i$ for the multiple fibers, $d=cf$, $d_i=cf_i$. Here $f_i$ is the integral fiber divisor after removing its common multiplicity. The canonical formula and the divisor form of the Seiberg–Witten polynomial give

$$
\begin{aligned}
K_S&=(h-2)f+\sum_i(r_i-1)f_i,\qquad k=0,\\
\sum_a \mathrm{SW}(a) Z^a
&=(1-Z^f)^{h-2}\prod_i\sum_{j=0}^{r_i-1}Z^{jf_i}.
\end{aligned}
$$

All $t$ vanish. Substitution into (5) yields

$$
T_S=G^{h-2}
\left(\frac{X^{-d}-Y^{-d}}{X^{-1}-Y^{-1}}\right)^{h-2}
\prod_i\left(\sum_{j=0}^{r_i-1}X^{-(r_i-1-j)d_i}Y^{-jd_i}\right).
\tag{17}
$$

The quotient is a symmetric Laurent polynomial for every integer $d$, of weight $d-1$ when nonzero. Each parenthesis in the product is symmetric of weight $(r_i-1)d_i$. The total weight is $-5(h-2)+y$. No condition on the multisection index or on the multiplicities is needed.

Finally a blowup with new determinant $c+\ell e$ multiplies $T_S$ in (5) by $m_\ell$ and changes $y$ by $-\ell$, proving (15) by induction for all blowups. These cases exhaust the surfaces in the statement by the classification of projective surfaces.

## Extracting the count

By (12) and (15),

$$
\deg_w[u^v]\mathcal R(T_S)\le v-5h+y+4.
$$

For $N<2h+p$ the right side is strictly less than $2p+4$, using $v=4N-2p-y-3h$. Furthermore $W T_S$ acquires $i^{-3h-y}$ under $(w,u)\mapsto(iw,iu)$. Hence $[u^v]\mathcal R(T_S)$ has powers of $w$ only congruent to $2p$ modulo four. Every such power is at most $2p$. Expanding $(1-w^4)^{-1}$ at zero consequently gives

$$
-2[u^v w^{2p}] W T_S
=-2[u^v]\mathcal R(T_S)|_{w=1}
=[u^v]\,g^2\,\varepsilon(T_S).
\tag{18}
$$

This is an identity of formal coefficients. No evaluation of the original residue integrand at a complex pole occurs.

By (13)–(14), $\varepsilon(\Delta_m)=D_0^2-D_1^2$, $\varepsilon(s_1)=0$ and $\varepsilon(s_2)=-1$. The expressions made symmetric above can thus be evaluated by taking $(X,Y)=(1,-1)$ and

$$
P=D_+/2,\qquad R=D_-/2,\qquad A_*=g/2.
$$

This amounts to solving the moment identities at the two distinct specialized roots. The choices give $m_\ell=D_{\ell\bmod2}$ and $G=g$ exactly. These substitutions apply to the symmetric expressions (16), (17) and the blowup factors. There is no need to assign $\varepsilon$ separately to an unsymmetrized basic class.

One now gets

$$
g^2\varepsilon(T_S)=
2^{2+k-h}g^h\sum_a
\mathrm{SW}(a)(-1)^b D_+^{t-k}D_-^{-t},
$$

as claimed in (1). For a formal complementary pair in (16), the second term is $(-1)^{h+y}$ times the first term with $u$ replaced by $-u$. At the selected degree $v\equiv h+y\bmod2$ they have equal coefficients. This gives the $8(-1)^b(g/2)^h(2/D_+)^k(D_+/D_-)^t$ coefficient of Göttsche–Kool Conjecture 5.1 at refinement $1$ for $h\ge2$, including every allowed $k\ge h-3$ and arbitrary integral $t,b$. The remaining geometric proof follows from (3)–(5) and the twist in (4).

## Normalization for #23

Let $q=e^{2\pi i\tau}$ and $u=q^{1/4}$. Set

$$
\mathfrak s=\frac{\Theta_{A_1,0}+\Theta_{A_1,1}}{\eta(\tau)^2},\qquad
\mathfrak w=\frac{\Theta_{A_1,0}-\Theta_{A_1,1}}{\eta(\tau)^2}.
$$

Then $\eta(\tau/2)^{-12}=q^{-1/4}g$, $\mathfrak s=q^{-1/12}D_+$ and $\mathfrak w=q^{-1/12}D_-$. For $cH$ odd the entire normalized horizontal flux series $I_c$ is the projection to exponents in $\lambda+\mathbb Z$, $\lambda=-x/4-h+k/12$, of

$$
\Phi_c(\tau)=2^{2+k-h}\eta(\tau/2)^{-12h}
\sum_{a}\mathrm{SW}(a)(-1)^{ac}
\mathfrak s^{aK_S-k}\mathfrak w^{-aK_S}.
\tag{19}
$$

Indeed $q^{-h/4+k/12}u^v=q^{N-x/4-h+k/12}$, and the sign of the horizontal localization is canceled by the prescribed $(-1)^v$. This is a flux series, hence enters the SU series with the additional factor $1/2$. Its projection is the finite average $\frac14\sum_{j=0}^3 e^{-2\pi i j\lambda}\Phi_c(\tau+j)$. The product formulae converge absolutely near the cusp and give meromorphic functions on $\mathbb H$. Equivalently $D_\pm$ are Jacobi theta constants divided by nonvanishing Euler products, and the constants have nonzero constant terms for $|u|$ small. Thus the projection is analytic at the cusp after its prescribed fractional power.

For a strictly semistable charge, use [the oriented pair comparison, (1)](horizontal-pair.md) in place of stable-coarse reduction. The same residue formula (3) applies coefficient by coefficient after a large polarization twist, now by Mochizuki’s Theorem 7.28 with that comparison. This proves (19) for the generalized horizontal term, with arbitrary polarization and lift. This argument avoids the earlier generalized blowup claim.
