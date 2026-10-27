# Charge-stencil separation of signed exponential packets

Date: 2026-10-28. Eleventh continuation. This note proves an analytic noncancellation mechanism for a local coefficient window. It does not assert that the original index already has the saddle expansion required to apply it. The elementary interpolation machinery is standard; the application below retains the original four-dimensional charge lattice and the all-integer-rank window definition.

## Exact multivariate extraction

For distinct vectors \(\zeta_1,\ldots,\zeta_J\in(\mathbb C^*)^d\), consider
\[
 F(k)=\sum_{j=1}^J A_j\zeta_j^k+R(k),\qquad
 k\in\mathbb Z_{\ge0}^d,\quad |k|_1\le J-1.
 \tag{1}
\]
Here \(\zeta_j^k=\prod_\ell\zeta_{j,\ell}^{k_\ell}\), the amplitudes are arbitrary complex numbers, and no relative phase condition is imposed. For each selected index \(r\), choose for every \(j\ne r\) a coordinate \(\ell(r,j)\) on which the two vectors differ. Define the polynomial
\[
 Q_r(Z)=\prod_{j\ne r}
 \frac{Z_{\ell(r,j)}-\zeta_{j,\ell(r,j)}}
 {\zeta_{r,\ell(r,j)}-\zeta_{j,\ell(r,j)}}
 =\sum_{|k|_1\le J-1}q_{r,k}Z^k.
 \tag{2}
\]
The empty product for \(J=1\) is one. This gives the exact identities
\[
 Q_r(\zeta_j)=\delta_{rj},\qquad
 \sum_k q_{r,k}F(k)=A_r+\sum_k q_{r,k}R(k).
 \tag{3}
\]
In particular, with \(\varepsilon=\max_k|R(k)|\),
\[
 \boxed{\max_k|F(k)|\ge
 \frac{|A_r|}{\|Q_r\|_1}-\varepsilon,\qquad
 \|Q_r\|_1:=\sum_k|q_{r,k}|.}
 \tag{4}
\]
The polynomial norm is explicitly controlled by
\[
 \|Q_r\|_1\le
 \prod_{j\ne r}
 \frac{1+|\zeta_{j,\ell(r,j)}|}
 {|\zeta_{r,\ell(r,j)}-\zeta_{j,\ell(r,j)}|}.
 \tag{5}
\]
These assertions follow simply by substituting (1) in the linear functional and using submultiplicativity of the coefficient norm in (2). They are valid at each rank before taking any limit.

A common one-dimensional lattice direction is neither chosen nor needed. Distinct vectors of roots of unity, for example, need not all be distinguishable by one lattice character. Coordinate selection in (2) avoids that aliasing problem and is essential when some physical saddle phases agree in the scalar coordinate but differ in a transverse coordinate.

## All-rank window consequence

Set \(n=N^2\), let \(a_N\in\mathbb Z^4\) satisfy \(a_N/n\to\alpha\in\operatorname{int}C\), and apply (1) to the actual signed coefficient values
\[
 c_N(a_N+k)=\sum_{j=1}^{J_N}A_{j,N}\zeta_{j,N}^k+R_N(k)
 \quad(|k|_1\le J_N-1).
 \tag{6}
\]
This is an explicit hypothesis on the complete original coefficients, not on a selected term in their gauge integral. Nodes with exactly equal vectors must first be combined. Put
\[
 M_N=\max_j|A_{j,N}|,
 \quad C_N=\max\{1,\max_j\|Q_{j,N}\|_1\},
 \quad\varepsilon_N=\max_k|R_N(k)|.
\]
Suppose, for every sufficiently large integer rank,
\[
 J_N=o(n),\quad \log C_N=o(n),\quad
 C_N\varepsilon_N=o(M_N),\quad
 \liminf_N n^{-1}\log M_N\ge s>0.
 \tag{7}
\]
Taking \(r\) to maximize the amplitude gives
\[
 \max_{|k|_1\le J_N-1}|c_N(a_N+k)|
 \ge M_N/C_N-\varepsilon_N
 =\frac{M_N}{C_N}(1-o(1)).
 \tag{8}
\]
For every fixed \(\epsilon>0\), the entire stencil lies in the original window \(W_{N,\epsilon}(\alpha)\) at all sufficiently large ranks. Its shifts are \(o(N^2)\), and the center converges to \(\alpha\). Thus
\[
 \boxed{s_-(\alpha)\ge s.}
 \tag{9}
\]
The rank limit runs through all integers. The maximizing shift may depend on rank; this is permitted by the prescribed window sum and does not remove a zero-coefficient subsequence. An identical argument with upper rank limits gives \(s_+(\alpha)\ge\limsup n^{-1}\log M_N\) whenever the latter is positive and the other conditions in (7) hold.

Equation (9) is a lower theorem only. A finite stencil cannot bound every coefficient in a fixed macroscopic window. A matching upper entropy bound, or the directional pressure conditions in the ninth continuation, remains a separate input.

### Fixed separated cluster

If \(J\) is fixed, all nodes are uniformly bounded, and every pair is separated in at least one coordinate by a fixed positive amount, (5) bounds \(C_N\) by a constant. It then suffices that \(\varepsilon_N=o(M_N)\). No branch must dominate the others in magnitude. Equal-height branches with arbitrary rank-dependent phases are allowed.

More generally, if \(|\zeta_{j,\ell}|\le B_N\) and the maximum-coordinate separation of each pair is at least \(\delta_N>0\), then
\[
 \log C_N\le
 (J_N-1)\log^+\frac{1+B_N}{\delta_N}.
 \tag{10}
\]
Consequently the algebraic extraction also permits growing clusters when the right side is \(o(n)\), the stencil has size \(o(n)\), and the quantitative remainder condition in (7) is met. For instance polynomially separated nodes and \(J_N\log N=o(N^2)\) have subquadratic extraction cost. This is not a claim that a linearized saddle expansion remains accurate on such a growing stencil.

Near-coalescing nodes cannot be handled by checking only that the interpolation cost is subexponential: the stronger inequality \(C_N\varepsilon_N=o(M_N)\) is essential. An exponential gap in the remainder is sufficient when \(\log C_N=o(n)\); a low-order relative expansion need not be sufficient.

## Conjugate interference without an arithmetic hypothesis

For two conjugate packets, suppose one coordinate multiplier \(z\) is nonreal and the corresponding two exact coefficient values have the form
\[
 F(0)=A+\overline A+R_0,\qquad
 F(e_\ell)=Az+\overline A\,\overline z+R_1.
\]
Then
\[
 \frac{F(e_\ell)-\overline zF(0)}{z-\overline z}
 =A+\frac{R_1-\overline zR_0}{z-\overline z},
\]
and therefore
\[
 \boxed{\max\{|F(0)|,|F(e_\ell)|\}
 \ge\frac{2|\operatorname{Im}z|}{1+|z|}|A|
      -\max\{|R_0|,|R_1|\}.}
 \tag{11}
\]
A cosine factor at the central charge may vanish or be arbitrarily small along infinitely many ranks. That phenomenon alone cannot suppress this two-charge window when the multiplier separation and remainders satisfy the preceding conditions. No Diophantine lower bound on the phase of \(A_N\) is needed.

This is an exact symbolic corollary, not a sampled-rank test. It applies to the physical index only after a complete two-packet approximation with the stated remainder has been established.

## Finite confluent packet

A repeated-node contribution must not be split into fictitiously distinct nodes. Polynomial dependence on the charge shift can nevertheless be separated when it is genuinely present in the expansion. Here is a precise finite version.

For each coordinate \(\ell\), let \(\mathcal Z_\ell\) be a finite set of distinct complex values and fix \(D\ge0\). Define
\[
 L_\ell=(D+1)|\mathcal Z_\ell|,\qquad
 0\le k_\ell<L_\ell.
\]
On the Cartesian node grid, use the jet basis
\[
 v_{\zeta,\gamma}(k)=
 \prod_{\ell=1}^d\binom{k_\ell}{\gamma_\ell}
                 \zeta_\ell^{k_\ell-\gamma_\ell},
 \qquad0\le\gamma_\ell\le D,
 \tag{12}
\]
with the factor defined to be zero when \(k_\ell<\gamma_\ell\). In a single coordinate the matrix with rows \(k=0,\ldots,L_\ell-1\) and columns \((z,r)\) is the transpose of normalized Hermite evaluation on polynomials of degree less than \(L_\ell\). It is invertible: a polynomial with its first \(D+1\) Taylor coefficients zero at every node is divisible by \(\prod_{z\in\mathcal Z_\ell}(Z-z)^{D+1}\) and hence is zero at that degree. In a consistent ordering its determinant is
\[
 \prod_{z<z'}(z'-z)^{(D+1)^2}.
 \tag{13}
\]
There is no factorial prefactor with the normalization in (12).

The full matrix \(\mathsf V\) is the tensor product of these invertible coordinate matrices. Therefore an exact representation
\[
 F(k)=\sum_{\zeta,\gamma}B_{\zeta,\gamma}
                     v_{\zeta,\gamma}(k)+R(k)
\]
obeys
\[
 \boxed{\max_k|F(k)|\ge
 \frac{\max_{\zeta,\gamma}|B_{\zeta,\gamma}|}
      {\|\mathsf V^{-1}\|_\infty}
 -\max_k|R(k)|.}
 \tag{14}
\]
Missing Cartesian nodes or jets are assigned zero coefficients; this does not invalidate the argument. For nonzero nodes, any packet \(\zeta^kP(k)\) of bounded coordinatewise polynomial degree has an exact expansion in (12), by the falling-factorial basis. Fixed order, compact nodes, and uniform separation within each coordinate's distinct node set give a uniform inverse bound. Rank-dependent collisions require a quantitative bound on the actual inverse and on the remainder, just as in (7).

This handles an established polynomial prefactor or finite jet of a degenerate packet. It does not prove that an arbitrary coalescing saddle has a polynomial normal form, or turn a canceled constant amplitude into a nonzero jet. Branches at the same node contribute their summed jet coefficients, which may vanish.

## Meaning for the research target

The interpolation theorem isolates one specific obstruction: cancellation between a controlled finite family of distinguishable original charge characters. It does not establish a physical saddle's incidence, its nonzero amplitude, completeness of the family, or a bound on the omitted original cycle. Those must be obtained from the exact signed index. The companion note connects the detector itself to an exact Laurent insertion and to the scalar-Gaussian norm, without replacing either by gauge total variation.
