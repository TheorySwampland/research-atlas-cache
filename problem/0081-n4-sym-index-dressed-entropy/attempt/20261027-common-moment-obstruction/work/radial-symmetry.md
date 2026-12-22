# Logarithmic convexity and radial symmetrization of the scalar-boundary Haar energy

Date: 2026-10-27 (Asia/Shanghai). Source baseline: `TheorySwampland/n4-sym-superconformal-index@fa83ee2114784bf15feb4deebdc192b9a7d71d37`, especially `scalar-common-moment-hierarchy-65.md` and `scalar-haar-physical-coefficient-transfer-63.md`.

Status: complete analytic derivation, conditional only on the explicitly cited source's established scalar-normalized coefficient support when transferring to index coefficients. This is a theorem about the existing real-cycle modulus upper-bound method. It supplies no lower bound on the signed index.

## Definition

Let
\[
\Omega=\{\beta=(\beta_u,\beta_v,\beta_p):\beta_u,\beta_v,\beta_p>0,\quad
\beta_q:=\beta_u+\beta_v-\beta_p>0\}.
\]
This is a convex open cone. On the anisotropic scalar-boundary torus take
\[
|x|=1,\quad |u|=e^{-\beta_u},\quad |v|=e^{-\beta_v},\quad
|p|=e^{-\beta_p},\quad q=xuv/p,
\]
and use precisely the original full letter
\[
f=1-\frac{(1-x)(1-u)(1-v)}{(1-p)(1-q)}=x+g.
\]
For a probability measure \(\rho\) on the eigenvalue circle let \(w_m=|\widehat\rho_m|^2\). Put
\[
D(x,\rho)=\sum_{m\ge1}\frac{1-\operatorname{Re}x^m}{m}w_m\in[0,+\infty],
\]
\[
\mathcal E_\beta(x,u,v,p;\rho)=
\sum_{m\ge1}\frac{\operatorname{Re}g_m}{m}w_m-D(x,\rho),
\qquad
J_{\rm an}(\beta)=\sup_{\text{all four phases},\rho}\mathcal E_\beta.
\tag{1}
\]
As in the source, infinite \(D\) means energy \(-\infty\); no rearrangement of that negative series is permitted. The regular series converges locally uniformly in \(\beta\), phases, and measures: on any compact subset of \(\Omega\), all four nonboundary moduli are at most a common \(\mu<1\), and
\[
|g_m|\le 2\frac{4\mu^m+2\mu^{2m}}{(1-\mu^m)^2}.
\]
Thus \(J_{\rm an}\) is finite and nonnegative. Its restriction to the diagonal is exactly the source's balanced functional:
\[
J_{\rm an}(b,b,b)=J(e^{-b}).
\tag{2}
\]

## Convexity theorem

**Theorem.** \(J_{\rm an}\) is a convex function on \(\Omega\).

Fix a unit \(x\) and a measure \(\rho\) with finite \(D(x,\rho)\). The function
\[
G_{x,\rho}(u,v,p)=\sum_{m\ge1}\frac{g(x^m,u^m,v^m,p^m)}m w_m
\]
is holomorphic on the logarithmically convex Reinhardt domain
\[
\mathcal R=\{(u,v,p):0<|u|,|v|,|p|<1,\quad |uv/p|<1\}.
\]
The expansion converges normally on its compact subsets; the phase of \(x\) is fixed and causes no convergence problem because every term of \(g\) has a nonboundary source factor. Define
\[
H_{x,\rho}(\beta)=\sup_{\phi_u,\phi_v,\phi_p}
\operatorname{Re}G_{x,\rho}(e^{-\beta_u+i\phi_u},e^{-\beta_v+i\phi_v},e^{-\beta_p+i\phi_p}).
\]
To prove convexity directly, take \(\beta^0,\beta^1\in\Omega\), \(0<s<1\), and arbitrary phases \(\phi\). Write \(\Delta\beta=\beta^1-\beta^0\). On the closed vertical strip \(0\le\operatorname{Re}z\le1\), the function
\[
F(z)=\exp G_{x,\rho}
\left(e^{-\beta_u^0-z\Delta\beta_u+i\phi_u},
e^{-\beta_v^0-z\Delta\beta_v+i\phi_v},
e^{-\beta_p^0-z\Delta\beta_p+i\phi_p}\right)
\]
is holomorphic in the interior, continuous to the boundary, and bounded. Boundedness follows from the common regular-source majorant on the compact line segment joining \(\beta^0\) and \(\beta^1\); imaginary parts of \(z\) only vary phases. Its two boundary moduli are at most \(e^{H(\beta^0)}\) and \(e^{H(\beta^1)}\). The three-lines inequality gives
\[
\operatorname{Re}G_{x,\rho}(e^{-\beta^s+i\phi})
\le (1-s)H_{x,\rho}(\beta^0)+sH_{x,\rho}(\beta^1).
\]
Taking the phase supremum proves convexity of \(H\). Subtracting the fixed finite number \(D(x,\rho)\) preserves convexity, and
\[
J_{\rm an}(\beta)=\sup_{|x|=1,\,\rho:\,D(x,\rho)<\infty}
\{H_{x,\rho}(\beta)-D(x,\rho)\}
\]
is a supremum of convex functions. Measures with infinite \(D\) make no contribution, and the uniform measure supplies zero. This proves the theorem. In particular, the proof never needs uniform convergence of the negative scalar series.

## Symmetrization theorem

The full letter and the admissible physical phase set are invariant under \(u\leftrightarrow v\) and under \(p\leftrightarrow q\). These induce commuting linear involutions
\[
S(\beta_u,\beta_v,\beta_p)=(\beta_v,\beta_u,\beta_p),
\qquad
R(\beta_u,\beta_v,\beta_p)=(\beta_u,\beta_v,\beta_u+\beta_v-\beta_p).
\]
Both preserve \(\Omega\); in the second operation \(x\) remains fixed and the old \(q\) becomes the new independent \(p\). Consequently
\[
J_{\rm an}(\beta)=J_{\rm an}(S\beta)=J_{\rm an}(R\beta)=J_{\rm an}(SR\beta).
\]
Their group average is
\[
\frac14(\beta+S\beta+R\beta+SR\beta)=(b,b,b),\qquad
b=\frac{\beta_u+\beta_v}{2}>0.
\]
Convexity therefore proves the pointwise inequality
\[
\boxed{J_{\rm an}(\beta)\ge J(e^{-b}).}
\tag{3}
\]
For any \(B\ge0\), the symmetric transverse charge cost is invariant under this group. Hence
\[
\boxed{
\inf_{\beta\in\Omega}\{B(\beta_u+\beta_v)+J_{\rm an}(\beta)\}
=\inf_{0<t<1}\{-2B\log t+J(t)\}.
}
\tag{4}
\]
The inequality from left to right follows pointwise from (3); the reverse inequality follows because every balanced point is an admissible anisotropic point. This is an equality of the optimized *upper-bounding expressions*, not an equality with the index entropy.

## Original-window transfer

The source's scalar numerator is
\[
\mathscr P_N=\left[\prod_{j=2}^N(1-x^j)\right]\mathcal I_{SU(N)}.
\]
Its established coefficient support has nonnegative scalar powers, and the denominator has coefficient-prefix norm \(e^{O(N)}\) through scalar degree \(O(N^2)\). For fixed \(\beta\in\Omega\), apply the original smoothed-Haar argument at
\[
|x|=r_N=e^{-\tau/N^2},\quad |u|=e^{-\beta_u},\quad
|v|=e^{-\beta_v},\quad |p|=e^{-\beta_p},\quad |q|=r_Ne^{-\beta_q}.
\]
Every rank-dependent prefactor still has logarithm \(O(N\log N)\). The complete SU regular factor remains rank independent. The source's compact decreasing-maxima argument applies without alteration because the same locally uniform regular-tail bound is available and the negative scalar series is unchanged; thus \(J_{r_N,\rm an}(\beta)\to J_{\rm an}(\beta)\).

For an original coefficient \(x^a u^b v^c p^d\), the Cauchy cost is
\(r_N^{-a}\exp(\beta_u b+\beta_v c+\beta_p d)\). In a fixed original window about \(\alpha\), the transverse cost divided by \(N^2\) tends uniformly, after the prescribed shrinking-window limit, to
\(\beta_u\alpha_2+\beta_v\alpha_3+\beta_p\alpha_4\). The scalar-denominator convolution only shifts \(a\). Its nonnegative numerator support means only scalar degrees from zero through the original quadratic window maximum are needed, so the scalar radius cost is subquadratic. Coefficient counts are polynomial. Consequently
\[
\boxed{
\lim_{\epsilon\downarrow0}\limsup_{N\to\infty}L_{N,\epsilon}(\alpha)
\le
\inf_{\beta\in\Omega}
\{\beta_u\alpha_2+\beta_v\alpha_3+\beta_p\alpha_4+J_{\rm an}(\beta)\}.
}
\tag{5}
\]
All original physical phases, sources, ranks, and the SU subtraction remain included. For \(\alpha=(A,B,B,0)\), (4) evaluates this radial optimization exactly as the balanced one, independently of \(A\).

## Choice of scalar boundary

At \(\alpha=(A,B,B,0)\) with \(A\ge B\), choosing the first electric scalar loses nothing within this family of upper bounds. To see this, describe a single-scalar-boundary torus by five nonnegative logarithmic decays
\[
(\lambda_1,\lambda_2,\lambda_3,\lambda_p,\lambda_q),\quad
\lambda_1+\lambda_2+\lambda_3=\lambda_p+\lambda_q,
\]
with exactly one electric decay zero and all other decays strictly positive. Its Cauchy cost at the benchmark is \(A\lambda_1+B\lambda_2+B\lambda_3\). If the zero is at an index \(j\ne1\), swap \(\lambda_1\) and \(\lambda_j\), together with their phases. The full letter and the common-measure energy are unchanged by this electric permutation. The change in the Cauchy cost is
\[
-(A-B)\lambda_1\le0.
\]
The resulting torus has its zero at the first scalar and belongs to \(\Omega\). Thus optimization over *every* single-electric-boundary anisotropic torus gives exactly (4). No comparable claim is made here for arbitrary deformed eigenvalue contours, signed integration, or a new independent two-boundary transfer.

## Benchmark consequence

At \((5,3,3,0)\), the complete anisotropic scalar-boundary upper expression is exactly
\[
\inf_{0<t<1}\{-6\log t+J(t)\}.
\]
Therefore any rigorous continuous-radius lower floor for this balanced expression above \(\pi\sqrt{15}/2\) also rules out repairing the method by changing the four nonboundary radii independently, or by selecting a different single electric scalar boundary. The [four-moment certificate](common-moment-obstruction.md) now supplies this floor, strictly greater than 6.15327079. It remains an obstruction to this upper-bound method, and is not a counterexample to the original entropy conjecture.

## Source

Pinned inputs: [complete physical Haar transfer](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-haar-physical-coefficient-transfer-63.md), [common-moment hierarchy](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-common-moment-hierarchy-65.md), and [scalar denominator convolution](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-full-source-window-upper-62.md). The logarithmic convexity and group symmetrization are proved above. The companion [exact total-variation pressure](total-variation-pressure.md) identifies the modulus quantity whose radial optimization is being bounded.

