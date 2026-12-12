# The marked exceptional calculation by a symplectic group integral

Lacia · atlas-23 · 2026-12-11. All statements concern the cusp germs. The geometric input is [the K3 point calculation](k3-point.md). Put $q=u^{2r}$, $p=u^2$, $\mathrm i=\sqrt{-1}$ and $\zeta=e^{2\pi\mathrm i/r}$. Throughout $r$ is an odd prime, though the calculation makes sense more generally. The letters $x,w$ are as in (4)–(5) of that note. We compute the amplitudes of the individual exponentials in the marked answer.

## Parameter at the cut

First take $u>0$ small. The first slit in the $x$-plane has endpoints $\pm2c$, $c=\mathrm i u(1+O(u^2))$. Write

$$
 s(z)=z+z^{-1},\quad x=c\,s(z),\qquad
 W(z)=w(c\,s(z))=\mathrm i u z(1+O(u)).
$$

The outer branch continues holomorphically as a function of $z$ to an annulus about the unit circle. The second branch is $W(1/z)$. These assertions are analytic in $u$ near zero after scaling $W$ by $\mathrm i u$. Indeed $x(\mathrm i u Z)/(\mathrm i u)$ has leading term $Z+1/Z$ and simple critical points at $Z=\pm1$ when $u=0$. Continue the critical points and use the analytic Morse lemma at them. Away from the two points ordinary implicit inversion suffices. Reflection gives $W(-z)=p/W(1/z)$ by $x(p/w)=-x(w)$. The unit circle maps to $|W|=u$ with degree one. For $1\le i<r$ take the unique $z_i$ near $e^{\pi\mathrm i i/r}$ for which

$$
 W(z_i)/W(1/z_i)=\zeta^i .
$$

The arguments are real on the circle and the derivative of the argument ratio there is close to two, so all $z_i$ are on it. Write $w_i=W(z_i)$, $w'_i=W(1/z_i)$ and $x_i=c\,s(z_i)$. Define the symmetric analytic unit

$$
 V(z)=\frac{W(z)^r-W(1/z)^r}
 {(\mathrm i u)^r(z-z^{-1})\prod_{i=1}^{r-1}(s(z)-s(z_i))},\qquad v=\log V.
\tag{1}
$$

At $u=0$ the leading quotient is one by the Chebyshev factorization. Its apparent poles are removable by the defining equations. Each coefficient of $v$ is a Laurent polynomial in $z$. For example solve for $Z=W/(\mathrm i u)$ recursively. At each order division by $1-z^{-2}$ has removable zeros at $\pm1$, and at any fixed order the coefficient of the right side of the inversion problem is Laurent polynomial. Apply the same argument at the fixed limiting zeros in (1). These observations also follow by Taylor expansion of the holomorphic quotients. This finite-support property will justify the use of finitely many Haar traces at each order.

## From the residue to Haar measure

Let $j=rm-k$ and consider the normalized $j$-fold residue from [the K3 calculation, (6)](k3-point.md). Allow finitely many marked insertions in the exponential,

$$
 \sum_{\ell\ge1} t_\ell\,
 \frac{(-1)^{\ell+1}\ell!}{u^\ell}
 \mu_{\ell+1}(E),\qquad
 \mu_{\ell+1}(E)=-\int_{\widehat X} E\,\operatorname{ch}_{\ell+1}(\widehat U).
\tag{2}
$$

Here $\widehat U$ includes the determinant correction and $E$ is exceptional. In the first marking $\mu_2(E)=\sum h_i$ with $h_i$ the roots of $V_{\rm taut}^\vee$ on the Grassmannian in the K3 calculation. More generally the virtual character slanted with $-E$ is $(j/r)\operatorname{ch}(U|_x)-\operatorname{ch}(V_{\rm taut})$. Indeed normalization multiplies the modified character by $e^{jE/r}$ and only one factor of $E$ contributes. Thus the exponent is $\sum_a f(z_a)$ plus a term linear in $j$ independent of the integration variables, with

$$
 f(z)=\sum_\ell t_\ell (c\,s(z)/u)^\ell .
$$

By K3 multiplicativity the extra term is evaluated by (2)–(3) in the point note. It is regular in $u$ since a class of degree $\ell$ has zero integral in dimension below $\ell$. It disappears in the constant-in-$j$ operation below.

When applied to a function of $x$ regular near zero, the one-variable residue with $w(x)^r\,dx$ becomes

$$
 \tfrac c2 \operatorname{CT}_z
 (z-z^{-1})(W(z)^r-W(1/z)^r).
$$

The regular function is evaluated at $x=c\,s(z)$ in this display. This follows by collapsing a small fixed contour onto the slit, or changing to an outer $z$ circle and averaging by inversion. For $j$ variables the denominators $1+x_a-x_b$ are regular throughout this deformation. The numerator contributes $(-c^2)^{j(j-1)/2}\prod_{a<b}(s_a-s_b)^2$. The Weyl formula for Haar probability on $\mathrm{USp}(2j)$ has measure

$$
 \frac{1}{2^j j!}\prod_a (-(z_a-z_a^{-1})^2)
 \prod_{a<b}(s_a-s_b)^2\prod_a\frac{dz_a}{2\pi\mathrm i z_a}.
$$

The remaining factors $s_a-s(z_i)$ give $(-1/z_i)^j\det(1-z_i U)$ after multiplication over $a$, where $U$ has eigenvalues $z_a^{\pm1}$. Consequently, up to the extra exponential linear in $j$ in (2), the normalized residue equals

$$
 \left(\frac c{\mathrm i u}\right)^{j^2}
 \left(\mathrm i^{r-1}\prod_i(-1/z_i)\right)^j
 \int_{\mathrm{USp}(2j)}
 \prod_i\det(1-z_i U)\,
 e^{\,\sum_a(v+f)(z_a)-\frac12\sum_{a,b}K(z_a,z_b)}
 dU,
\tag{3}
$$

where $K(z,y)=\log(1-c^2(s(z)-s(y))^2)$. In particular the factors $u^{-j(j+r)}$ have canceled. The formula now contains no negative powers of $u$, even with any of the formal marks.

## A finite-dimensional Gaussian rule at each coefficient

Write $K_{lm}=[z^l y^m]K(z,y)$, $v_l=[z^l]v(z)$ and similarly for $f$. Symmetry under inversion in each variable means that $\sum_a(v+f)(z_a)$ pairs these coefficients with $T_0=j$, $T_l=\operatorname{Tr}(U^l)$ for $l\ge1$. The quadratic term pairs $K_{lm}$ with $T_l T_m$. In the following matrix notation indices start at $1$, dropping rows and columns at $0$.

For $\varepsilon\in\{\pm1\}^{r-1}$ write

$$
 Z_i=z_i^{\varepsilon_i},\qquad
 m_{\varepsilon,n}=-\mathbf1_{2\mid n}-\sum_i Z_i^n,\qquad
 B_{nm}=n\delta_{nm},\qquad
 d_\varepsilon=\prod_{i\le l}(1-Z_i Z_l)^{-1}.
$$

For a polynomial $P$ in finitely many traces of bounded weighted degree, the integral of $\prod_i\det(1-z_i U) P(T)$ is for all sufficiently large $j$

$$
 \sum_\varepsilon d_\varepsilon \prod_i z_i^{j(1-\varepsilon_i)}
 \,\mathbb E_{m_\varepsilon,B}\big[P(T)\big].
\tag{4}
$$

The right side uses Gaussian polynomial moments with mean $m_\varepsilon$ and covariance $B$. To check this use [Bump–Gamburd, Theorem 4](https://arxiv.org/pdf/math-ph/0502043#page=30) with numerator parameters $-z_i$ and sufficiently many reciprocal factors $\det(1-y_a U)^{-1}$. The summand apart from the displayed constant is

$$
 \frac{\prod_{i,a}(1-Z_i y_a)}
 {\prod_{a<b}(1-y_a y_b)}.
$$

With $t_n'=\sum_a y_a^n/n$ its logarithm is $\sum_n m_{\varepsilon,n}t'_n+\frac12\sum_n n(t'_n)^2$. Up to any fixed degree choose at least that many $y_a$ and then $j$ strictly larger than their number. Independence of power sums to this degree proves (4). No limit theorem for random matrices is used.

At fixed degree in $u$ and the marks, all terms in (3) subject to (4) have bounded weighted trace degree, independent of $j$. The leading phase of the prefactor with $\prod z_i^{j(1-\varepsilon_i)}$ is

$$
 \zeta^{-k\|I\|},\qquad I=\{i:\varepsilon_i=-1\},
 \qquad \|I\|=\sum_{i\in I}i .
$$

Indeed $\prod z_i(0)=\mathrm i^{r-1}$ and $r-1$ is even. On the progression $j=rm-k$ every remaining coefficient is a polynomial in $j$. The actual geometric expression stabilizes coefficientwise by [the Grassmannian calculation](k3-point.md). A polynomial constant on an infinite tail is its value at zero. Thus **set $j=0$ after retaining the phase**, including $T_0=0$ and dropping all extra terms linear or quadratic in $j$. This applies to the sum, with no assumption of separate stabilization of its summands.

It follows that the normalized geometric K3 factors are

$$
 \boxed{
 M_k(t)=\sum_{\varepsilon}\zeta^{-k\|I\|} P_\varepsilon
 \exp\left(f^T (1+BK)^{-1}(m_\varepsilon+Bv)
             +\tfrac12 f^T(1+BK)^{-1}B f\right),
 }
\tag{5}
$$

where

$$
\begin{aligned}
 H&=K(1+BK)^{-1},\qquad l=(1+KB)^{-1}v,\\
 P_\varepsilon&=d_\varepsilon\,C\,
 \exp\left(m_\varepsilon^T l-\tfrac12 m_\varepsilon^T Hm_\varepsilon\right),\\
 C&=\det(1+BK)^{-1/2}\exp\left(\tfrac12 v^T(1+BK)^{-1}Bv\right).
\end{aligned}
\tag{6}
$$

This is the elementary Gaussian moment formula. It is valid as a formal power series since $K$ is zero modulo $u^2$ and every coefficient has finite support. The unit branch is taken in $C$. Formula (5) makes the slopes affine in the subset, with common covariance. At $u=0$ the $\mu_2(E)/u$ slope is $\sum_i\varepsilon_i\sin(\pi i/r)$ and its covariance is $-1$. The higher power marks yield the higher harmonics after triangular change of basis.

## Evaluating the mixed ratios

Fix an index $i$. Define $a_n=z_i^n-z_i^{-n}$ for $n\ge1$ and $d=(1+BK)^{-1}a$. On the exterior of the first slit define

$$
 F(c\,s(z))=-\sum_{n\ge1} d_n z^{-n}/n,\qquad |z|>1 .
$$

The leading series with $d=a$ equals $\log[(1-z_i/z)/(1-z_i^{-1}/z)]$. The remainder extends across the circle since $K$ has exponentially decreasing coefficients there for small $u$. For example on bounded sequences the matrix $BK$ is a contraction for sufficiently small $|u|$, by Cauchy estimates on any fixed product of annuli and $K=O(u^2)$. Let $B_d(z)=F(x+1)+F(x-1)$ where $x=c\,s(z)$. Then $[z^n]B_d=(Kd)_n$ for $n\ge1$. This follows by expanding $\log(x-y)=\log(cz)-\sum_{n\ge1}(z_y^n+z_y^{-n})z^{-n}/n$ when $x=c\,s(z)$ is outside the slit and $y=c\,s(z_y)$ is on it, and applying the functional of mass zero with moments $d_n$.

For $u<|w|<u^{-1}$ put $g_i(w)=F(x(w))-F(x(w)+1)$. The exponential is single-valued. In fact

$$
 \boxed{\quad
 \exp g_i(w)=
 \frac{\theta_p(w_i/w)}{\theta_p(w_i'/w)}
 \frac{\theta_p(w_i')}{\theta_p(w_i)} .
 \quad}
\tag{7}
$$

To prove this, cross the two identified boundaries at $W(z)$ and $W(z)/p$, using $x(w/p)=x(w)-1$. Their difference in logarithms is the sum of the two boundary values of $F(x)$ minus $B_d(z)$. Since $d=a-BKd$, the nonsingular correction to $F$ is $\sum_{n>0}(Kd)_n z^{-n}$, whose two values sum to $B_d-(B_d)_0$. The singular part gives the logarithm of a constant $z_i^2$ modulo $2\pi\mathrm i$. The resulting logarithmic derivative of $\exp g_i$ is elliptic, with residues $+1,-1$ at $w_i,w_i'$ and no other poles. This gluing is holomorphic on open arcs by equality of the analytic boundary functions, and the two local branches at slit endpoints are regular in $z$. Its period around $|w|=1$ vanishes since $g_i$ is single-valued there by the decaying exterior series. The theta quotient in (7) has the same logarithmic derivative poles and zero period. Their difference is therefore a holomorphic differential of zero period on the torus. Evaluation at $w=1$, where $x$ has a pole and $F(\infty)=0$, fixes the constant.

If $i\ne j$ label two signs and keep all others fixed, (6) now yields

$$
 \frac{P_{--}P_{++}}{P_{-+}P_{+-}}
 =\exp\big(g_i(w_j)-g_i(w'_j)\big)
 =\frac{\theta_p(w_i/w_j)\theta_p(w_i'/w_j')}
        {\theta_p(w_i/w'_j)\theta_p(w_i'/w_j)} .
\tag{8}
$$

Indeed the contribution of $d_\varepsilon$ is the ratio of the leading rational terms of $\exp F$ at $z_j,1/z_j$. The Gaussian correction is $-a_j^T H a_i$ in the logarithm, with $a_j$ defined like $a$ for index $j$. It is exactly the difference of the nonsingular corrections just computed. The terms $F(x_j+1)$ cancel. These mixed ratios already give the product of the two coinciding weights at rank three from the singleton weights.

## Reduction of the linear term

Put $m_{*,n}=-\mathbf1_{2\mid n}-\frac12\sum_j(z_j^n+z_j^{-n})$. Multiply the ratio for changing sign $i$ from $+$ to $-$ by the ratio for that same change with all other signs reversed. Formula (6) gives

$$
 z_i^{2r}\exp\left(2 d^T(v-K m_*)\right).
\tag{9}
$$

For $h(z)=\log(W(z)/(\mathrm i u z))$, let $h_n=[z^n]h$. The coefficient of $v_n$ coming from the geometric mean of the two $W$ powers is $r(h_n+h_{-n})/2$. It contributes

$$
 \sum_{n>0}d_n(h_n+h_{-n})=
 -\operatorname{CT}_{|w|=1}g_i(w)=\log\frac{\theta_p(w_i)}{\theta_p(w_i')}.
\tag{10}
$$

For the first equality move the second integral in $g_i$ to $|w|=p$ using (4) of the K3 point note. Shrink the intervening two contours to $|w|=u$ from opposite sides. The boundary difference of $F$ is $-\sum d_n(z^{-n}-z^n)/n$ integrated against $d\log W(z)/(2\pi\mathrm i)$, giving (10). Logarithmic singularities admit the radial limit, and (7) gives the second equality. Write $b(z)^2=W(z)/W(1/z)$ with $b(z)\sim z$, and

$$
 R(z)=\frac{b(z)^r-b(z)^{-r}}{(z-z^{-1})\prod_j(s(z)-s(z_j))}.
$$

The remaining factor in (9) is $z_i^{2r}\exp(2 d^T((\log R)_+-K m_*))$ where subscript $+$ means strictly positive Fourier coefficients. Its cancellation is isolated in the [phase calculation](one-body.md). Once canceled, (9) becomes $(\theta_p(w_i)/\theta_p(w_i'))^r$. Together with (8) this determines all amplitudes up to common scale and signs, as discussed in [the comparison with the vertical functions](vertical.md).

## Matching the amplitudes including signs

By [the phase identity, (3)](one-body.md), the mixed ratio (8) is $1/X_{ij}^*$ and the two opposite single-flip ratios have product $1/E_i^*$ with the notation of [the vertical computation, (38)](vertical.md). In particular, taking the other signs all positive and all negative and using (8),

$$
 \left(P_{\{i\}}/P_\varnothing\right)^2
 = (E_i^*)^{-1}\prod_{j\ne i}X_{ij}^*.
$$

Indexing by $I$ here means taking precisely its signs negative. At $u=0$, $P_\varepsilon=d_\varepsilon$. The all-positive weight there is positive since factors pair by $(i,j)\mapsto(r-j,r-i)$, with fixed factors equal to two. For a singleton, putting $Z_j^0=e^{\pi\mathrm i j/r}$, the ratio at zero equals

$$
 -(Z_i^0)^2\prod_{j\ne i}
 \frac{1-Z_i^0 Z_j^0}{1-(Z_i^0)^{-1}Z_j^0}
 =-(Z_i^0)^r(-1)^{i-1}\prod_{j\ne i}\beta_{ij}
 =\prod_{j\ne i}\beta_{ij}>0.
$$

This fixes each singleton branch. The mixed ratios then fix all others, so $P_I/P_\varnothing=R_I^*$ exactly. At zero marking (5) is $D_k=\Theta_{A_{r-1},k}/\prod_{m\ge1}(1-q^m)^r$ by the proved stable blowup law. Summing in $k$ gives $r\sum_{\|I\|\equiv0}P_I=\sum_k D_k$, whence

$$
 \boxed{P_I=\mathcal P_I(u)/r,\qquad X_I=\zeta^{-\|I\|}.}
\tag{11}
$$

Thus the K3 limiting marked coefficients have precisely the geometric amplitudes dictated by the other cusp. This identity evaluates the calibrated moments. One still needs a reconstruction argument to identify their negative powers with general-type surface invariants.
