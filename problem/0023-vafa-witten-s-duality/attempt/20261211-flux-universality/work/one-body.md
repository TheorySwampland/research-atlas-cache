# One-body and two-body factors on the torus of the horizontal formula

Lacia · atlas-23 · 2026-12-11. New contour proof for independent review. This note takes the Gaussian coefficients specified below as input and identifies them with the transformed vertical torus in [(37)–(38)](vertical.md). Proving that these Gaussian coefficients occur in the moduli integral is a separate step.

## Coordinate and notation

Fix $r$ odd and $p=u^2$. Write $\theta=\theta_p=(w;p)_\infty(p/w;p)_\infty$, and set
$$
 x(w)=-w\partial_w\log\theta(w),\qquad X(z)=c(z+z^{-1}).
$$
Use $c\sim i u$ so that the two small branch values of $x$ are $\pm2c$, and choose $W(z)\sim i u z$ with $x(W(z))=X(z)$. Put $V(z)=W(1/z)$. Here and throughout this note $\oint$ includes $1/(2\pi i)$.

For precision these coordinates exist analytically on any fixed compact annulus in the $z$-plane for sufficiently small nonzero $u$. Indeed $x(i u Z)/(i u)=Z+1/Z+O(u)$ there. The two critical points near $\pm1$ in $Z$ are simple by the implicit function theorem, with opposite critical values since $x(p/w)=-x(w)$. Set $2c$ equal to the one near $2i u$. Away from $z=\pm1$ use the implicit inverse close to $Z=z$. At the two critical points the differences from the matched critical values have a double zero times a unit. Taking their analytic square roots, with derivative chosen to give $Z=z$ at $u=0$, extends the inverse. Uniqueness gives
$$
 W(-z)=p/V(z),\qquad x(pw)=1+x(w),\qquad x(1/w)=-1-x(w).
\tag{1}
$$
All coefficients of $W/(iu z)$ and its logarithm are Laurent polynomials in $z$ at fixed order in $u$. Indeed the implicit recursion divides Laurent polynomials only by the initial derivative $1-z^{-2}$, and the preceding regularity removes those two possible poles.

Put $\zeta=e^{2\pi i/r}$, $\omega_j=\zeta^{-j}$ for $1\le j<r$. Choose $z_j\sim\exp(\pi i j/r)$ with $V(z_j)=\omega_j W(z_j)$ by the simple-root implicit function theorem, and set $w_j=W(z_j)$, $w_j'=V(z_j)$, $x_j=X(z_j)$. These are the points of (37) in [the vertical calculation](vertical.md). Write
$$
 h(z)=\log\frac{W(z)}{iu z},\qquad
 L(z)=\frac{h(z)-h(1/z)}{2},\qquad b(z)=z e^{L(z)}.
$$
Thus $b^2=W/V$ and $b(z_j)^{2r}=1$. Use positive Laurent projection $f_+(z)=\sum_{n>0}f_n z^n$. Let $v_n$ be the positive coefficients of
$$
 v(z)=\log\frac{W(z)^r-V(z)^r}
      {(iu)^r(z-z^{-1})\prod_{j=1}^{r-1}(z+1/z-z_j-1/z_j)}.
$$
The argument of this logarithm starts with one. Its apparent poles cancel because the indicated roots are simple and exactly those prescribed by $W^r=V^r$ near the initial set of $2r$ roots. Hence its coefficients at fixed order are Laurent polynomials.

For indices $n,m>0$ define
$$
\begin{aligned}
 B_{nm}&=n\delta_{nm},\qquad
 K_{nm}=[z^n y^m]\log(1-(X(z)-X(y))^2),\\
 \beta_{j,n}&=z_j^n-z_j^{-n},\qquad
 m_{*,n}=-\mathbf1_{2\mid n}-\tfrac12\sum_{j=1}^{r-1}(z_j^n+z_j^{-n}),\\
 d_j&=(1+BK)^{-1}\beta_j .
\end{aligned}
\tag{2}
$$
The order of $K_{nm}$ is at least $n+m$ in $u$, so the matrix operations are well-defined coefficientwise. We prove the two identities
$$
 \boxed{\quad z_i^{2r}\exp\big(2d_i\cdot(v-Km_*)\big)
   =\left(\frac{\theta(w_i)}{\theta(w_i')}\right)^r,\qquad
 \exp\big(\beta_j\cdot B^{-1}d_i\big)
   =\frac{\theta(w_i/w_j)\theta(w_i'/w_j')}
          {\theta(w_i/w_j')\theta(w_i'/w_j)}
       \quad(i\ne j).\quad}
\tag{3}
$$
The second pairing at distinct marked points denotes radial continuation of the order-zero logarithm as made precise below. Thus the factors are exactly $(E_i^*)^{-1}$ and $(X_{ij}^*)^{-1}$ of (38) there.

## Exterior decomposition

Fix $i$ and put $d=d_i$. Denote by $Z(x)$ the inverse of $X(z)$ with $Z(x)\sim x/c$ at infinity. For a sequence $a_n$ of the type used in (2), define
$$
 F_a(x)=-\sum_{n>0}\frac{a_n}{n} Z(x)^{-n}.
$$
For $x$ fixed off zero this is formal in $u$ with coefficients polynomials in $x^{-1}$ with zero constant. Write $F=F_d$. Factoring the two linear terms of $1-(X(z)-X(y))^2$ as Laurent polynomials in $y$ gives
$$
 (K a)_n=[z^n]\big(F_a(X(z)+1)+F_a(X(z)-1)\big),\quad n>0 .
\tag{4}
$$
Indeed $[y^m]\log(A-X(y))=-Z(A)^{-m}/m$ for $m>0$ when $A$ stays near $\pm1$.

The normalized elliptic logarithm is
$$
 g_i(w)=\log\left(\frac{\theta(w_i/w)}{\theta(w_i'/w)}
                            \frac{\theta(w_i')}{\theta(w_i)}\right),
 \qquad g_i(1)=0 .
$$
It satisfies on the middle annulus, away from its two moving points,
$$
 g_i(w)=F(x(w))-F(x(w)+1).
\tag{5}
$$
We give the decomposition argument to keep track of both contours. One can work for small real positive $u$ and use a fixed large $R$. The exterior inverse $w=w_{\mathrm{ext}}(x)$ of $x(w)$ starts as $x/(1+x)$ on the sphere minus disks of radius $O(Ru)$ around $0,-1$. This inverse follows on compact subsets by the implicit function theorem. It reaches the two disk boundaries by the local coordinates above, where the branches are $W(z)$ for $x=X(z)$ and $V(z)/p$ for $x=X(z)-1$ with $|z|=R$. For a direct overlap argument, on $|x|$ small with $|u/x|$ small solve after setting $w=x Z_0$, obtaining $Z_0$ analytic in $x,u/x$ near $(0,0)$ with leading value one. The chart at $-1$ follows by (1). At infinity use the simple pole at $w=1$. The two expansions match the local inverse choices by their leading terms.

On this exterior $g_i(w_{\rm ext}(x))$ is single-valued, using $|p|<|w_i/w|,|w_i'/w|<1$ on the fixed middle domain and continuing to the two boundary ellipses. The same inequalities hold at the ellipses for $R$ sufficiently large. The function vanishes at infinity. Decompose it by the two boundary Cauchy integrals as
$$
 A(x)-\widehat A(x+1),
$$
where $A,\widehat A$ are holomorphic off the respective small disk at zero in their own argument and vanish at infinity. The two functions coincide. In fact $g_i(W(z))+g_i(V(z)/p)$ extends across the small ellipse as a holomorphic function of $X(z)$. In its exponential the two simple zeros at $z_i$ and $z_i^{-1}$ cancel against the opposite poles by the theta quasiperiod. The remaining nonvanishing analytic factor is invariant under $z\mapsto1/z$ and has a logarithm across the ellipse. Equivalently, after removing $(1-z_i/z)/(1-z_i^{-1}/z)$ from the exponential of the first term and the inverse factor from the second, the regular factors have nonzero constant leading terms uniformly on a fixed annulus containing the unit circle. Thus $A-\widehat A$ has no interior singularity, since the two shifted terms are already holomorphic there. It vanishes at infinity, giving $A=\widehat A$.

Write $A(X(z))=-\sum_{n>0}a_n z^{-n}/n$ for $|z|=R$. The same factorization gives, for
$$
 U(z)=g_i(W(z))-g_i(V(z)/p),
$$
the coefficient relation $[z^n+z^{-n}]_{\rm sum}U=-2\beta_{i,n}/n$ for $n>0$, where the notation means the sum of the two Laurent coefficients. Indeed write $R_0(z)=(1-z_i/z)/(1-z_i^{-1}/z)$. Then $R_0(1/z)=z_i^2/R_0(z)$ and
$$
 \theta(w_i/W(z))/\theta(w_i'/W(z))=R_0(z)\eta(z)
$$
with $\eta=1+O(u)$ nonvanishing on the fixed annulus by cancellation of the two simple divisors. The quasiperiod gives $U=2\log R_0-\log(\omega_i z_i^2)+\log\eta(z)-\log\eta(1/z)$ up to a constant logarithm period. This is twice $\log R_0(z)$ plus a constant and a Laurent function odd under inversion. On the other hand $U=2A(X)-A(X+1)-A(X-1)$, so (4) gives $(1+BK)a=\beta_i$. This proves (5). In this argument boundary Cauchy integrals give analytic germs for each coefficient at $u=0$ by scaling the contour with $c$ and using a smaller fixed ellipse for the interior singularities. Equivalently one can project the Laurent expansion of the exterior inverse coefficientwise onto the poles at $0,-1$. The resulting sequence is unique by the order bound following (2).

For the second assertion of (3), compare (5) at $w_j,w_j'$ from the two sides of the cut. Equivalently, analytically continue $g_i(W(z))=F(X(z))-F(X(z)+1)$ to $z=z_j,z_j^{-1}$ with the first $F(X)$ represented by the exterior $z^{-1}$ series. The shifted term is the same at both points. The difference of the two series is $\sum_n d_n\beta_{j,n}/n$, with the leading logarithm taken by continuation from $|z|>1$. The only singular points on this annulus are $z_i,z_i^{-1}$, distinct from the two arguments because $j\ne i$. Exponentiating gives exactly (3), independently of logarithm lifts.

## Symmetric logarithm

For any Laurent polynomial coefficient $P(z)$,
$$
 d\cdot P_+=\oint_{|z|=R}P(z)\,dF(X(z)).
$$
In this identity $dF$ denotes the ordinary differential. Integration by parts therefore gives
$$
 d\cdot(h_n+h_{-n})_{n>0}=-\oint F(X(z))\,d\log(W(z)V(z)).
$$
In the $W$ term deform the contour from $W(|z|=R)$ to the unit circle, since $F(x(w))$ is exterior in the intervening region. For the $V$ term use $w=V/p$, so $X=x(w)+1$. This contour is large with reversed orientation and deforms to the negatively oriented unit circle for $F(x(w)+1)$. These deformations also follow by applying the exterior inverse to nested $x$ contours around the two removed disks. Thus the last display is
$$
 -\operatorname{CT}_{|w|=1}g_i(w)=\log\frac{\theta(w_i)}{\theta(w_i')}.
\tag{6}
$$
The constant term follows by expanding both theta products in their convergent annulus.

## The antisymmetric phase

Put
$$
 D_-(z)=(1-z^{-2})\prod_{j=1}^{r-1}(1-z_j/z)(1-z_j^{-1}/z),\qquad
 R(z)=\frac{b^r-b^{-r}}{z^r D_-(z)},\quad H(z)=\log(1-b^{-2r}).
$$
$R$ here is a function, with the fixed contour radius still denoted by $R$ in subscripts. Then $\log D_-=\sum_{n>0}2m_{*,n} z^{-n}/n$ on the exterior. Since $W^r-V^r=(iu)^r\exp(r(h(z)+h(1/z))/2)(b^r-b^{-r})$, (6) accounts for the symmetric part of $v$. We prove
$$
 d\cdot\big((\log R)_+-Km_*\big)=r L(z_i).
\tag{7}
$$
Indeed $\beta_i\cdot L_+=L(z_i)$. Using $\beta_i=(1+BK)d$, symmetry of $K$, and $H=\log R+\log D_--r L$, the difference of the two sides of (7) is
$$
 \mathcal D=d\cdot(H_+-K\mu),\qquad
 \mu=m_*+rB L_+.
$$
Write $G=F_\mu$. On the exterior,
$$
 2G(X)=-\log D_- -2r L_+(1/z),\qquad
 H+2G(X)=\log R-r\big(L_+(z)+L_+(1/z)\big).
$$
The right side is symmetric and holomorphic across the small ellipse in $X$. This is immediate coefficientwise since every symmetric Laurent polynomial is polynomial in $z+z^{-1}$. The same conclusion follows analytically by cancellation of the simple zeros defining $R$ and the inversion invariance of the displayed sum.

By (4), for $x=X(z)$ on the exterior contour around the small cut at zero,
$$
 \begin{aligned}
 \mathcal D
 &=\oint dF(x)\,[H-G(x+1)-G(x-1)]\\
 &=\oint \big[dF(x)\, H+d(F(x+1)+F(x-1))\,G(x)\big]\\
 &=\tfrac12\oint H\,d\big(2F(x)-F(x+1)-F(x-1)\big)
   =\tfrac12\oint H\,dU .
 \end{aligned}
\tag{8}
$$
The second line uses the integral around both small cuts of $F'(x)G(x\pm1)$, which is zero at infinity, and translates the contour at the other cut to zero. The third uses the regularity of $H+2G$ against the two shifted differentials.

For the final cancellation put $y=V/W=b^{-2}$. On a small perturbation of the outer contour, $|y|=\delta$ with fixed $0<\delta<1$, the change of variable is a two-sheeted cover with reversed orientation, by $y=z^{-2}+O(u)$. The two points are $z,-z$ by (1). We may take $\delta=R^{-2}$ and deform slightly, avoiding all marked points. In (8) the logarithm becomes $\log(1-y^r)$. The sum of the two differentials $dU$ over the preimages is the logarithmic derivative in $y$ of
$$
 \boxed{\quad
 \frac{f_i(y w_i) f_i(w_i'/y)}{f_i(y w_i')f_i(w_i/y)},
 \qquad f_i(t)=\theta(t)(x_i-x(t)).
 \quad}
\tag{9}
$$

To prove (9), after using the quasiperiod of theta the exponential of $U$ is a constant times
$$
 \frac{\theta(w_i/W)\theta(w_i'/V)}
      {\theta(w_i'/W)\theta(w_i/V)} .
$$
The other preimage replaces $(W,V)$ by $(p/V,p/W)$. For fixed $y$ the elliptic function $x(t)-x(yt)$ has two simple poles at $1,1/y$ and zeros $W,p/V$. For the small annular choice of $y$ these points are distinct, as is seen at $u=0$ after scaling the two zeros by $u$. Comparing divisors and quasiperiods gives
$$
 \theta(t/W)\theta(tV/p)=C_y\,t\,\theta(t)\theta(yt)\big(x(t)-x(yt)\big).
$$
The corresponding expression with $W,V$ exchanged uses $1/y$. In the product of the two preimage ratios the factors $C_y,C_{1/y}$ and $t\theta(t)$ cancel. Since $x(w_i)=x(w_i')=x_i$, this proves (9). The factors of (9) have no zeros on the $y$ circle for small $u$, by the same scaled leading functions, whose relevant zeros have modulus one.

Each of the two pairs in the logarithmic derivative of (9) integrates to zero against $\log(1-y^r)$ on this circle. Indeed $w_i'=\omega_i w_i$ with $\omega_i^r=1$, so rotating $y$ by $\omega_i$ or its inverse interchanges the corresponding integrals. Thus $\mathcal D=0$. Equation (7) follows, and the first assertion of (3) now follows from (6), (7) and $z_i^{2r}\exp(2rL(z_i))=b(z_i)^{2r}=1$.

The contour comparison uses a two-sheeted trace only after forming the logarithmic derivative. Before differentiation the additive choice of logarithm and the theta quasiperiods can change the phase. The last equality in (3) is an identity of multiplicative germs, as required.
