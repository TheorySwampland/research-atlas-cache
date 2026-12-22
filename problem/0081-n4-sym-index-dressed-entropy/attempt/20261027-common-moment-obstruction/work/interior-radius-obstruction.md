# Obstruction for every fixed interior fugacity radius on the original unitary contour

Date: 2026-10-27 (Asia/Shanghai). This note strengthens the scalar-boundary obstruction to the optimization over all fixed interior physical fugacity radii. The new input is an exact rational Bernstein certificate for a two-variable derivative inequality. It does not concern rank-dependent contour choices, deformed gauge contours, or signed integration.

## Complete interior pressure

Write the five positive logarithmic decays as
\[
\lambda=(\lambda_1,\lambda_2,\lambda_3,\lambda_p,\lambda_q),
\qquad
\lambda_1+\lambda_2+\lambda_3=\lambda_p+\lambda_q.
\tag{1}
\]
The fugacities retain their original four independent phases and satisfy \(pq=x_1x_2x_3\). At each fixed \(\lambda\), define
\[
K(\lambda)=\sup_{\theta,\rho}
\left\{
\sum_{m\ge1}\frac{\operatorname{Re} f_m}{m}|\widehat\rho_m|^2
-\sum_{m\ge1}\frac{|\widehat\rho_m|^2}{m}
\right\}.
\tag{2}
\]
The regular first series is absolutely and locally uniformly convergent because all five physical moduli are strictly below one. An infinite second series gives energy \(-\infty\). In particular the definition keeps the negative Haar energy intact.

Exactly the three-lines argument in [the anisotropic scalar-boundary note](radial-symmetry.md), now with the Haar penalty independent of every fugacity, proves that \(K\) is convex on the positive cone (1). The regular letter, all four phase variables, and the same eigenvalue measure remain together. The two commuting symmetries \(x_2\leftrightarrow x_3\) and \(p\leftrightarrow q\) leave \(K\) invariant.

For \(\alpha_A=(A,3,3,0)\), the Cauchy cost
\[
A\lambda_1+3\lambda_2+3\lambda_3
\]
is invariant under both symmetries. Their group average fixes \(\lambda_1=a\), replaces \(\lambda_2,\lambda_3\) by \(b=(\lambda_2+\lambda_3)/2\), and replaces both angular decays by \(a/2+b\). Convexity therefore proves the exact optimization reduction
\[
\inf_{\lambda\text{ satisfying }(1)}
\{A\lambda_1+3\lambda_2+3\lambda_3+K(\lambda)\}
=\inf_{a,b>0}\{Aa+6b+K(a,b,b,a/2+b,a/2+b)\}.
\tag{3}
\]
No statement about a maximizing measure or fugacity phase is needed.

The [exact total-variation theorem](total-variation-pressure.md#fixed-interior-radius) identifies this quantity with the large-rank modulus-integral pressure. The smoothed-Haar estimate also gives the ordinary fixed-radius coefficient upper bound with the expression on the left of (3). One may smooth the Haar factor at \(e^{-\tau/N^2}\), keep the physical radii fixed, and apply the same compact decreasing-maxima argument to the negative Haar series. The full SU subtraction is a rank-independent factor at fixed interior radii. Annular Cauchy extraction then gives the displayed linear cost; polynomial window counts and the prescribed order of limits introduce no quadratic correction. This is an upper-bounding expression for the original signed coefficient window, not an assertion of equality with it.

## Adapted positive-measure witness

Put
\[
t=e^{-b},\qquad s=e^{-a/2-b},\qquad 0<s<t<1,
\qquad c(s)=\frac{1-is}{1+is}.
\]
Choose the actual physical fugacities
\[
u=v=-it,\qquad p=q=is\,c(s),\qquad
x=\left(\frac{s}{t}\right)^2c(s)^2.
\tag{4}
\]
Their moduli are precisely those in (3), and \(pq=xuv\) holds identically. Use the fixed probability density
\[
\rho_4(d\phi)=\frac{|1+e^{i\phi}|^8}{2\pi\binom84}\,d\phi.
\]
Its only nonzero nonconstant Fourier moments are
\[
z_m=\frac{\binom8{4-m}}{70},\quad 1\le m\le4,
\qquad z_m=0\quad(m>4).
\]
Let
\[
(w_1,w_2,w_3,w_4)
=\left(\frac{16}{25},\frac4{25},\frac{16}{1225},\frac1{4900}\right)
\]
and define the complete finite energy
\[
E(s,t)=\sum_{m=1}^4\frac{w_m}{m}
\operatorname{Re}\left[-\frac{(1-x^m)(1-u^m)^2}{(1-p^m)^2}\right].
\tag{5}
\]
This is the full common-measure energy, including every Haar term. There is no truncation error: every omitted eigenvalue moment is exactly zero. Thus \(K\ge E(s,t)\), and the expression in (3) is bounded below by
\[
F_A(s,t)=-2A\log s+(2A-6)\log t+E(s,t).
\tag{6}
\]
At \(t=s\), the phase family and density reduce exactly to the already certified scalar-boundary witness, so
\[
F_A(s,s)=-6\log s+E(s,s)=F_{\mathrm{bd}}(s)
\tag{7}
\]
independently of \(A\). In the notation of the [one-variable certificate](common-moment-obstruction.md), this is \(F_{\mathrm{bd}}(s)=F(s^2)\).

## Exact derivative theorem

**Theorem.** For every \(0<s\le t<1\),
\[
\boxed{2+t\,\partial_t E(s,t)\ge0.}
\tag{8}
\]
The following exact algebraic certificate proves (8). It is reproduced by [interior_certificate.py](../script/interior_certificate.py) using only Python standard-library integer and rational arithmetic. No floating-point optimization or sampled inequality is an input.

Write
\[
D(s)=1+s^2,\qquad
P(s)=2s^2+is(1-s^2),\qquad p=P/D,
\]
and for each \(1\le m\le4\) let
\[
B_m=(-i)^m,\quad U_m=B_m t^m,\quad
V_m=D^m-P^m.
\]
Differentiation at fixed \(s\), hence at fixed \(p\), uses \(x=p^2/u^2\) and gives
\[
t\partial_t E
=\sum_{m=1}^4 w_m\operatorname{Re}
\frac{2(1-U_m)(U_m-p^{2m}/U_m^2)}{(1-p^m)^2}.
\tag{9}
\]
The factor \(m\) from differentiating the Adams power cancels the \(1/m\) in (5). For each summand, a real polynomial numerator is obtained as
\[
\operatorname{Re}\left[
2(1-B_mt^m)(B_mt^{3m}D^{2m}-B_m^{-2}P^{2m})
\overline{V_m}^{2}\right],
\tag{10}
\]
with real denominator \(t^{2m}|V_m|^4\). Consequently only Laurent powers \(-2m,-m,m,2m\) of \(t\) occur after division by \(t^{2m}\).

The certificate performs exact univariate polynomial GCD cancellation in \(s\), takes a common denominator, and multiplies by \(t^8\). It obtains
\[
2+t\partial_tE(s,t)=\frac{N(s,t)}{L\,t^8Q(s)},\qquad L>0.
\tag{11}
\]
The polynomial \(Q\) has no zero on \(0<s<1\): every initial denominator \(|D^m-P^m|^4\) is nonzero there because \(|p|=s<1\), and subsequent denominators are formed only by products and exact divisors of those polynomials. The certificate evaluates \(Q(1/2)\) as an exact rational and asserts it is positive. Its sign is therefore positive throughout this interval.

Substitute
\[
t=s+(1-s)v,\qquad 0\le v\le1.
\]
The exact numerator factors as
\[
N(s,s+(1-s)v)=(1-s)R(s,v).
\]
The polynomial \(R\) has bidegree \((51,16)\). Its tensor Bernstein expansion is
\[
R(s,v)=\sum_{i=0}^{51}\sum_{j=0}^{16}
\gamma_{ij}\binom{51}{i}s^i(1-s)^{51-i}
\binom{16}{j}v^j(1-v)^{16-j}.
\tag{12}
\]
All **884** rational coefficients are nonnegative: **847 are positive, 37 are zero, and none are negative**. The [saved output](../output/interior-certificate.json) stores the complete exact power coefficients and denominator, allowing the Bernstein array to be independently reconstructed. The certificate uses the finite conversion
\[
\gamma_{ij}=\sum_{k\le i,\,\ell\le j}
\frac{\binom ik\binom j\ell}{\binom{51}k\binom{16}\ell}
[s^kv^\ell]R,
\]
and checks both inverse binomial transforms exactly. Positivity of every Bernstein basis function on the unit square, the positive denominator in (11), and \(1-s>0\) prove (8) on the full triangle. No subdivision or limiting numerical sign test is used.

As a simple analytic consistency identity, the first mode alone obeys
\[
t\partial_t\operatorname{Re}(f_1-1)+2
=\frac{2(t^2-s^2)}{(1-s^2)^2}
\left[\frac{2s}{t}+(1-s^2)\left(1+\frac1{t^2}\right)\right]\ge0.
\]
The higher modes are retained in (9)–(12); the proof does not estimate them separately by their absolute values.

## Interior obstruction

For every \(A\ge4\), (8) gives
\[
t\partial_tF_A(s,t)=2A-6+t\partial_tE(s,t)
\ge 2A-8\ge0.
\]
Integrating at fixed \(s\) from \(t=s\) to an arbitrary \(t\ge s\) proves
\[
F_A(s,t)\ge F_A(s,s)=F_{\mathrm{bd}}(s).
\]
Combining this with (3), (5), and the scalar-boundary certificate therefore yields
\[
\boxed{
\inf_{\lambda\text{ satisfying }(1)}
\{A\lambda_1+3\lambda_2+3\lambda_3+K(\lambda)\}
\ge\inf_{0<s<1}F_{\mathrm{bd}}(s)>6.15327079,
\qquad A\ge4.
}
\tag{13}
\]
In particular the optimized complete interior expression at \((5,3,3,0)\) is separated from \(\pi\sqrt{15}/2=6.0836680139604178\ldots\). The displayed lower floor is a lower bound on an upper-bounding variational expression. It gives neither a signed-index lower bound nor a counterexample to the entropy equality.

The conclusion covers optimization after the large-rank limit over every fixed interior fugacity torus, together with their ordinary radial limits. Uniform bounds for arbitrary rank-dependent radii have not been proved here. Retaining signed phase cancellation or changing the gauge integration contour remains outside this obstruction.

## Open neighborhood

Define the optimized fixed-interior expression at general index charge by

\[
\mathcal U_{\mathrm{int}}(\alpha)
=\inf_{\lambda\text{ satisfying }(1)}
\{\alpha_1\lambda_1+\alpha_2\lambda_2+\alpha_3\lambda_3+
\alpha_4\lambda_p+K(\lambda)\}.
\]

It is finite, nonnegative, and concave on the open cone
\(\alpha_i>0,\ \alpha_i+\alpha_4>0\). Indeed \(K\ge0\), and the linear cost is positive there: if \(\alpha_4\ge0\) this is immediate; if \(\alpha_4<0\), use \(\lambda_p<\lambda_1+\lambda_2+\lambda_3\) to bound it below by \(\sum_i(\alpha_i+\alpha_4)\lambda_i>0\). A single fixed admissible radius gives a finite upper bound, while an infimum of affine functions is concave. A finite concave function is continuous on its open convex domain.

The source's [geometry proof](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/geometry.md) identifies that cone with the problem's \(\mathscr D\) and proves continuity of \(\widehat s_{\mathrm{dress}}\) there. Therefore the strict gap at \((5,3,3,0)\) persists on an open four-dimensional neighborhood of this genuinely dressed point. More concretely, some neighborhood has

\[
\mathcal U_{\mathrm{int}}(\alpha)-\widehat s_{\mathrm{dress}}(\alpha)>0.03480.
\]

This neighborhood's radius is not evaluated. The result is an open-region obstruction to the fixed-radius modulus method, not an open-region discrepancy in the signed-index entropy.

## Reproduction

From the attempt directory:

~~~sh
UV_CACHE_DIR=/tmp/n4-uv-cache uv run --no-project python script/interior_certificate.py --output output/interior-certificate.json
~~~

The certificate uses 847 strictly positive and 37 zero exact Bernstein coefficients and checks the inverse basis conversions. The denominator anchor is the exact positive rational
\(Q(1/2)=3368514261443409/17592186044416\), and its common positive coefficient denominator is \(L=2450\). All four original physical modes and the original phase balance are retained.

