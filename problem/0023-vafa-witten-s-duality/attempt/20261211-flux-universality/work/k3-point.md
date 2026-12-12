# Point evaluation on K3 and the exceptional determinant

Lacia · atlas-23 · 2026-12-11. This note computes the extra marked blowup inputs from a single Hilbert scheme point relation. All contour expressions are coefficientwise, with formal parameter $u$ and $p=u^2$. The moduli variable $u$ counts virtual dimension. Thus the original physical nome is $u^{2r}$.

## Evaluation on a fixed surface point

Use a K3 surface with rank-$r$ determinant of coprime polarization degree. Work with normalized universal sheaves $U$ as in [the point modification](twisted.md). For a formal polynomial $f$ in the Chern classes of derived restriction at a point, and if desired a product at several points, the following equality holds at dimension $2N$:

$$
 \int_M c(T_M)f(U|_x)
 =\int_{S^{[N]}}c(T_{S^{[N]}}) f(r\,I|_x).
\tag{1}
$$

Here $r\,I$ denotes $r$ copies of the universal ideal. We range over distinct determinant choices as necessary for the dimension congruence. For instance on a sectioned elliptic K3 a determinant $B+lF$ with $BF=1$ realizes every allowable even dimension by varying $l$ and the second Chern number. Such Mukai vectors are primitive. For $2N\ge0$ the usual primitive moduli theorem gives nonempty smooth moduli with a generic polarization, and coprime polarization degree ensures genericity for stability. At dimension zero both sides count one point.

For $2N>2$ use [Oberdieck, Theorem 2.4](https://arxiv.org/abs/2201.03833), the Markman operator. An isometry of complex Mukai spaces can simultaneously send the moduli vector $v$ and the point vector $\mathrm{pt}$ to $(1,0,1-N)$ and $r\,\mathrm{pt}$, since both pairs have the same Gram matrix with off-diagonal entry $-r$ and hence span nondegenerate planes. The operator preserves tangent Chern classes, products and integrals. Pairing the canonical universal vector with the point and then removing its degree-two component by the exponential of minus that component divided by its rank gives exactly the normalized restriction character, canceling Markman's base exponential. On the Hilbert side this is $r\,\operatorname{ch}(I|_x)$. In dimension two the same fact follows from his (2.7), since the normalized Mukai character of the point is $r$ and $\sqrt{\operatorname{td}_M}=1+\mathrm{pt}_M$. The point restriction classes are the same in cohomology for all points of the connected surface.

Let $g=\prod_{l\ge1}(1-u^{2l})^{-12}$. Define the linear evaluation

$$
 \mathbb E(f)=g^{-2}\sum_{N\ge0}p^N\int_{S^{[N]}}c(T) f(I|_x).
$$

It sends $1$ to $1$ by the Hilbert-scheme Euler product. In fact **it is multiplicative**. Put $C(t)=\sum c_i(I|_x)t^i$ as a class and $Y(x)=x\,\mathbb E(C(1/x))$ as a series, reusing $x$ from now on for a formal coordinate. Then

$$
 Y=x+O(p/x),\qquad
 \left[Y(x)+p\,\frac{Y(x-1)Y(x+1)}{Y(x)}\right]_{x^{<0}}=0 .
\tag{2}
$$

To prove both assertions use the point Hecke calculation [equations (2)–(4)](twisted.md) in rank one. These equations hold also for rank one by the very same ideal-sheaf exact sequences. Fix the marked point, and let $L$ be the quotient line with $\ell=c_1(L)$. In the relative tangent difference for the two Hilbert schemes only

$$
 (I_{\rm lower}|_x)^\vee\otimes L+
 L^\vee\otimes I_{\rm lower}|_x
$$

remains. This follows by bilinearity of derived Hom and the zero K-class of the self-Hom of the skyscraper, whose ranks are $1,2,1$. Point restriction itself is unchanged by the modification, since the Euler class of the fixed two-plane $T_x S$ vanishes. Insert $c_{2+j}(I|_x)$, with any polynomial $f$ left over. The upper pushdown replaces it by $(-\ell)^j$ and the lower pushdown extracts the constant term after multiplying by $C(-1/\ell)^{-1}$. Setting $x=-\ell$ and $Y_C(x)=x C(1/x)$ gives

$$
 \mathbb E(c_{2+j} f)=-p\,\mathbb E\left(
 f [x^{-1-j}]\,\frac{Y_C(x-1)Y_C(x+1)}{Y_C(x)}\right).
\tag{3}
$$

Shifted factors are expanded at $x=0$. The unshifted reciprocal is expanded by Chern degree. Only finitely many terms matter in each fixed total degree on the Hilbert scheme. The factor $-1$ comes from the total Chern class of the first of the two summands. This identity determines the evaluation on all products by induction on the coefficient of $p$. Indeed $c_1=0$, and at $p=0$ all positive degrees vanish. Every substitution on the right is at lower charge. Equivalently, solve (2) recursively for all coefficients $c_{2+j}^{\rm val}=[x^{-1-j}]Y$. Evaluating polynomials at these numbers satisfies (3) and the same initial condition. The solution at order $p^N$ has no terms below $x^{1-2N}$ by induction, so the formal evaluations are continuous in the degree filtration. Uniqueness gives multiplicativity. In (2) the notation $O(p/x)$ specifies the first correction in $p$, with only negative $x$-powers in all corrections.

## The uniformizing variable

Write $\theta_p(w)=(w;p)_\infty(p/w;p)_\infty$ and

$$
 x(w)=-w\partial_w\log\theta_p(w)
 =\sum_{l\ge1}\frac{w^l-p^l/w^l}{1-p^l}\quad (|p|<|w|<1).
\tag{4}
$$

Then the formal inverse on the outer sheet is

$$
 w(x)=Y(x)/Y(x+1),\qquad w(x)|_{p=0}=x/(1+x).
\tag{5}
$$

Here is a direct verification. Use the inverse to (4) as the definition of $w(x)$ temporarily, expanding at $p=0$ for fixed $x$ near zero. The only possible finite poles of each rational coefficient of $\log(w(x)(1+x)/x)$ are at $0,-1$, by formal inversion of the rational leading term. At infinity the logarithm is $O(x^{-2})$ since $x(w)$ has fixed principal part at $w=1$. Moreover $x(1/w)=-1-x(w)$, so the logarithm is odd under $x\mapsto-1-x$. We verify below that its polar part at $0$ is even in $x$.

On $|w|=u$ write $w=u e^{i\alpha}$ with $u>0$ small. Then $x(w)=2i\sum_{l\ge1}u^l\sin(l\alpha)/(1-u^{2l})$ runs over one interval on the imaginary axis twice, with endpoints $\pm2c$, $c=iu(1+O(u^2))$. The two critical points are simple by the leading sine and the symmetry $x(p/w)=-x(w)$. On the domain $u<|w|<u^{-1}$, (4) is biholomorphic to the sphere slit along this interval and its translate by $-1$. In fact there is one simple pole at $1$, the two boundaries have winding zero about any point off the slits, and the argument principle gives one preimage. Boundary arcs away from the endpoints map to opposite banks because the interval is traversed in opposite directions and the map is conformal there. At each simple endpoint the local map is a fold on the boundary. An interior preimage of any slit point would therefore contradict uniqueness for nearby points off the slits. This proves the domain assertion.

On a small fixed circle about $x=0$, the inverse agrees with the outer sheet. The inner sheet there is $w_-(x)=p/w(-x)$ since $x(p/w)=-x(w)$. The product of these two branches has a nonzero holomorphic extension across the first slit. Indeed $x(w)$ on an annulus $\rho^{-1}p<|w|<\rho$ for fixed small $\rho$ has precisely two inverse values above a small disk around zero by the boundary degrees or the argument principle. The symmetric product is holomorphic there. Thus the negative Laurent part of $\log(w(x)/w(-x))$ is zero at each positive order of $p$. This follows by taking the logarithm of the nonvanishing product divided by $p$, first on the fixed circle with the branch at $p=0$ and then across its interior. The polar part of $\log(w(x)(1+x)/x)$ is even.

Let $L(x)$ be that polar part. Partial fractions and reflection give $w(x)=(x/(1+x))\exp(L(x)-L(x+1))$. Set $\widetilde Y(x)=x\exp L(x)$, which is odd. The sum of the two inverse branches is regular on the same disk. Since $w(x)+p/w(-x)=(\widetilde Y(x)+p\widetilde Y(x-1)\widetilde Y(x+1)/\widetilde Y(x))/\widetilde Y(x+1)$, regularity at $0$ proves (2) for $\widetilde Y$. Its coefficient of $x^0$ vanishes by evenness of $L$. Uniqueness proves (5). This argument uses only convergence of the elementary theta series near the outer circle, without presupposing analytic continuation of a geometric partition function.

## Blowup of the K3 surface

Take an exceptional divisor $E$ with integral coefficient $k$ in the determinant, and set $j=rm-k$ for $m$ sufficiently large coefficient by coefficient. Use the pullback slope chamber for a coprime base determinant. In the notation of [the Grassmannian calculation](twisted.md), adapted to rank $r$, the modified sheaf fits into

$$
 0\longrightarrow\mathcal O_E(-1)\otimes V
 \longrightarrow p_X^*F\longrightarrow \widehat F(-mE)\longrightarrow0 ,
 \qquad \operatorname{rk}V=j .
$$

The same argument applies to slope-coprime ordinary sheaves. In this K3 case one can also verify the zero-locus push without any derived comparison. Since $K_{\widehat X}=E$, a trace-free map $\widehat F\to\widehat F(E)$ on the blowup restricts off the center to a trace-free endomorphism extending across the missing point on the stable base double dual. That endomorphism vanishes by simplicity. Hence the upper moduli are smooth of the expected dimension, as are the base moduli. The relative zero locus in the Grassmannian has the expected codimension and is regular. The pullback slope condition on either sheaf is equivalent to slope stability on the complement of the exceptional locus with the base polarization, since saturated subsheaves and degrees can be tested in codimension one downstairs. The torsion exclusion uses the same discriminant inequality, with the term linear in $m$ now $-2rm$ times the generic torsion length. The equivalent relative Grassmannian description is also the endpoint of [Kuhn–Tanaka](https://arxiv.org/abs/2107.08155v1). Write $U=F|_x$ in oriented point normalization, $h_i$ for the roots of $V^\vee$. Then

$$
 T^{\rm vir}_{\rm up}=T_{\rm down}-V^\vee\otimes U-\operatorname{End}(V),
 \qquad \mu_2(E)=\sum h_i .
$$

The first equality follows either from the relative obstruction triangle or by expanding the endomorphism class. The downward dimension exceeds the upward one by $j(j+r)$. Apply the Grassmannian residue of [the point calculation](point.md) with total Chern class and insertion $\exp(t\mu_2(E))$. The normalized marked series at K3, divided by $g^2$ with the dimension residues combined as in (1), is the coefficientwise stable value of

$$
\boxed{
 u^{-j(j+r)}\frac{1}{j!}
 \underset{x_1,\ldots,x_j=0}{\operatorname{Res}}
 \left(\prod_{a=1}^j e^{t x_a} w(x_a)^r\,dx_a\right)
 \prod_{a\ne b}\frac{x_a-x_b}{1+x_a-x_b}.
}
\tag{6}
$$

Indeed for each $h=x_a$ the projective numerator gives $h^r c_{1/h}(U)$ and the relative tangent denominator gives $(1+h)^r c_{1/(1+h)}(U)$. Applying (1), (3) and (5) gives $w(h)^r$. The other factors are the ordered Vandermonde and the total Chern class of the endomorphisms. This proves (6) first with no rescaling of $t$. Replacing $t$ by $t/u$ is then valid at each fixed derivative order. It is unnecessary to take $m$ large simultaneously for infinitely many coefficients. In particular the stable value at $t=0$ is the Kuhn–Leigh–Tanaka blowup factor in virtual dimension grading.

For clarity about division by $g^2$, for each fixed $j$ form the formal sum of the downward Grassmannian integrals over all $N\ge0$ shifted by $-j(j+r)$. Negative output degrees give zero since the Euler class of the relative equation already forces the minimum input dimension $j(j+r)$. For each fixed nonnegative output degree and admissible congruence choose a stable K3 determinant of the required square modulo $2r$ and choose $m$ large for that coefficient. The downward degree has the appropriate congruence by the dimension difference. This identifies the coefficient of the sum with the actual marked blowup count. Dividing by the unit $g^2$ requires only finitely many such identifications per output degree. Several separated points give the product of the same normalized factors, by multiplicativity already proved.
