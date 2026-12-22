# Signed affine geometry and the witness Gram matrix

**Status.** Exact finite-dimensional identities and a finite obstruction are proved below. They do not assert any new critical FK estimate. Coefficients of tensors are complex; the index spaces and constraint ranks are binary.

## 1. Keep the affine character

Let \(z\) be uniform on a finite vector space \(V\) over \(\mathbb F_2\).
For each individually compatible physical certificate
\[
 E_\alpha=\{z:L_\alpha z=d_\alpha\}
\]
write \(U_\alpha=\operatorname{row}L_\alpha\), \(r_\alpha=\dim U_\alpha\),
\(p_\alpha=2^{-r_\alpha}\), and choose \(z_\alpha\in E_\alpha\).
For \(u\in U_\alpha\), the sign
\[
 s_\alpha(u)=(-1)^{u(z_\alpha)}
\]
is independent of this choice. With \(\chi_u(z)=(-1)^{u(z)}\), character orthogonality gives
\[
 f_\alpha(z):=\frac{\mathbf1_{E_\alpha}(z)}{p_\alpha}
 =\sum_{u\in U_\alpha}s_\alpha(u)\chi_u(z).
 \tag{1.1}
\]
For any probability \(\nu\) on the certificates, put \(X=\sum_\alpha\nu_\alpha f_\alpha\).
Then
\[
 \mathbb EX=1,\qquad
 D=\mathbb EX^2
 =1+\sum_{u\ne0}
   \left(\sum_{\alpha:\,u\in U_\alpha}\nu_\alpha s_\alpha(u)\right)^2.
 \tag{1.2}
\]
This follows directly from Parseval. It is also exactly the old expression
\[
 D=\sum_{\alpha,\gamma}\nu_\alpha\nu_\gamma
 I_{\alpha\gamma}\,2^{\dim(U_\alpha\cap U_\gamma)}.
\]
The signs implement affine incompatibility. They cannot be dropped in a proposed quantitative bound without changing the problem.

Define the real vector \(v_\alpha\), indexed by \(V^*\setminus\{0\}\), by
\[
 v_\alpha(u)=\mathbf1_{u\in U_\alpha}s_\alpha(u).
\]
Optimizing the old prior gives the exact convex-geometric formula
\[
 \min_{\nu\ge0,\ \sum\nu=1}D
 =1+\operatorname{dist}\!\left(0,
          \operatorname{conv}\{v_\alpha\}\right)^2.
 \tag{1.3}
\]
The Euclidean space here is the ordinary \(L^2\) Fourier coordinate space. It is not the Euclidean spectral flat of the tensor paper. Equation (1.3) does not identify those two geometries.

## 2. Complete local-invariant data still miss the probability

Let \(A:V\to\mathbb F_2^r\) be surjective and take \(N=2^r\) copies of this map, with uniform prior.

* If every affine offset is zero, all events coincide and \(D=2^r\).
* If the offsets enumerate all \(b\in\mathbb F_2^r\), the events partition \(V\) and \(X\equiv1\), so \(D=1\).

The full multiway affine relation tensor
\[
 T_{\mathbf b}
 =\sum_{z\in V}e_z^{(0)}
     \otimes\bigotimes_{\alpha=1}^N e_{Az+b_\alpha}^{(\alpha)}
\]
is taken to \(T_{\mathbf0}\) by an invertible basis permutation on each output leg. Thus every spectral price at every placement agrees, not just the two-cut prices. In these coordinates the event \(Az=b_\alpha\) is the distinguished output-zero event, and the permutations move that event as well.

Consequently no assertion depending only on these local-invertible tensor invariants can distinguish \(D=1\) from \(D=2^r\). A construction intended to estimate the event must also retain the distinguished event covectors, or their affine signs and normalization. These two families are an algebraic obstruction; no claim is made that both are realizable by the Ising cuts at a fixed source record.

This explains precisely why the spectral-price identity in the initial attempt was insufficient. To make the two-cut deficit small one needs a lower bound for the pair price relative to its separate rank costs; an upper bound for the whole FK tensor does not provide that lower bound. A separate extraction theorem identifying the relevant shared modes would be required.

## 3. Allow a signed auxiliary function with valid support

The restriction that \(\nu\) be a probability is unnecessary for a general second-moment lower bound. Let \(h_1,\ldots,h_m\) be real functions that vanish outside a valid connection event \(A\). Set
\[
 p_i=\mathbb Eh_i,\qquad G_{ij}=\mathbb E(h_i h_j).
\]
For every real coefficient vector \(w\),
\[
 \mathbb P(A)\ge
 \frac{(w^\top p)^2}{w^\top G w}
 \tag{3.1}
\]
whenever the denominator is nonzero. Indeed \(Y=\sum_iw_i h_i\) vanishes off \(A\), and
\[
 (\mathbb EY)^2
 =(\mathbb E[\mathbf1_A Y])^2
 \le \mathbb P(A)\mathbb EY^2.
\]
No sign assumption on \(Y\) is used.

Because \(G\) is a Gram matrix, \(p\) is orthogonal to its kernel:
\(w^\top Gw=0\) means \(Y=0\) almost surely and hence \(w^\top p=0\).
The optimized value is therefore
\[
 \boxed{\mathbb P(A)\ge p^\top G^\dagger p.}
 \tag{3.2}
\]
Here \(G^\dagger\) is the Moore--Penrose inverse. This is the squared \(L^2\) norm of the projection of the constant function onto the span of the \(h_i\).

For affine witness indicators and their finite intersections, every entry of \(p\) and \(G\) is either zero for an incompatible system or \(2^{-\operatorname{rank}}\) for its stacked binary constraint map. This remains an exact, normalized probability calculation on the original uniform cycle space.

Including all nonempty intersections allows the inclusion--exclusion formula for the union indicator to lie in the span, so (3.2) then becomes the exact union probability. That observation is not an efficient general solution: the number of intersections can be exponential. The research task is to find a small intersection structure that removes the dominant repeated contribution.

## 4. A concrete extension beyond the old prior

[Affine core subtraction](affine-core-subtraction.md) adds the indicator of a common affine intersection as one more function. It evaluates (3.1) after exactly removing the common part and pays that part directly. In its binary-line example, optimizing the old nonnegative prior still gives only \(O(2^{-m})\), whereas the new finite bound is a fixed positive number.

This is a strict enlargement of the available certificate. The Ising-specific question is whether actual marked cuts, possibly first using the [guaranteed source quotient](source-quotient.md), supply such an intersection structure on a set of records whose original source-weighted mass is bounded below.

## Read-only input

The physical support implication and the source-weighted denominator come from [shared-parity-routing.md](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/shared-parity-routing.md). Tensor price invariance is from [the price calculus](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/prices.tex).
