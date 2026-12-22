# Inhomogeneous carrier averaging and the primitive-cost frontier

Date: 2026-10-31. Status: new analytic extension and an exact optimization obstruction, not independently reviewed. No numerical calculation is used. The original stationary KPZ target remains unresolved.

## Result

The weighted absorption theorem extends to a sequence of unequal, fresh zero-rapidity carriers. The correct parameter is the cumulative inverse-size budget

\[
T_{i,j}=\sum_{s=i}^{j-1}c_s^{-2}.
\]

For an input of minimum Pauli weight \(m\) on \(L\) sites,

\[
\boxed{\|\Gamma_{i,j}(P)\|_2^2
\leq C_m(L^4T_{i,j})^m\|P\|_2^2.}
\tag{1}
\]

For an odd input orthogonal to the collective one-body spin, the same bound holds with degree three. In particular the composite physical channel of the unequal carriers satisfies

\[
\boxed{\|(\mathcal E_{i,j}-I)R_{i,j}^\alpha\|_2
\leq C T_{i,j}^{3/2}.}
\tag{2}
\]

This gives a controlled family of variable-bath gauges, including arbitrary convex weights on successive transformation prefixes. The resulting positive source/contact certificate is optimized by constant carrier size and the usual uniform average, at the level of powers. More precisely, define

\[
\mathcal E_m(\alpha,c)
=\sum_i\alpha_i^2+
\sum_{i<j}\alpha_i\alpha_j T_{i,j}^m,
\qquad
\beta_s=\sum_{r>s}\alpha_r,
\qquad
S(\alpha,c)=\sum_s\beta_sc_s^2,
\]

where \(\alpha_r\geq0\) and \(\sum_r\alpha_r=1\). Then

\[
\boxed{\mathcal E_m(\alpha,c)\leq\varepsilon
\quad\Longrightarrow\quad
S(\alpha,c)^2\geq c_m\varepsilon^{-(4+2/m)}.}
\tag{3}
\]

The implication is sharp in its power, realized by \(N\asymp\varepsilon^{-1}\) equal weights and \(c_s\asymp N^{(m+1)/(2m)}\).

For the actual difference current the absorption degree is \(m=3\). Thus nonuniform positive carrier schedules and nonuniform positive averaging weights cannot lower the \(N^{14/3}\) *triangle-bound primitive budget* at a certified current error \(O(N^{-1})\). Before subtracting conserved spin, the exact primitive norm is itself uniformly comparable to that budget. The optimized response exponent within this certificate remains \(6/17\).

For arbitrary finite absorption degree \(m\), the same certificate has response exponent

\[
\frac{2}{5+2/m}<\frac25.
\tag{4}
\]

Even arbitrarily high finite Pauli-weight cancellation would therefore fail to reach the exponent \(2/3\) needed for critical difference-flow freezing if the primitive is still estimated by its separate-carrier norms. The result does not forbid a better centered primitive estimate, a signed detector cancellation, a signed filter, or a direct joint-resolvent comparison. Those use information excluded from this positive certificate.

## Adopted input and convention

The microscopic model, charge normalization, tracial Hilbert space, fiber convention, and fixed-target charge groups are those in the first batch of this attempt. Let

\[
D_a=H-K_a,\qquad
K_a=Q_a(0)/(2a^3\gamma_a),\qquad
\gamma_a=(4a^2-1)/(3a^2),
\]

and keep \(a>1\) fixed. Write \(J=j_{D_a}\). The full positive response is

\[
G_{D_a}(k,z)=\operatorname{Re}\langle
J(k),(z-\delta_{D_a}(k))^{-1}J(k)\rangle_k.
\]

The construction uses the following adopted results:

- [Pauli-weight absorption and the collective-spin degree filtration](https://github.com/TheorySwampland/research-atlas-cache/blob/3c26d5af627aaed46ec81ac1b16495659f65edf1/problem/0098-xxx-stationary-kpz-scaling/attempt/20261030-current-spectrum/work/pauli-weight-absorption.md), including exact-span source/detector partition and physical-current anchoring;
- [fixed-interval rank-one contraction](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/fixed-carrier-current-bound.md);
- [the boundary transformation and half-chain factorization](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/boundary-spin-transform.md);
- [the finite-parameter current-height identity and primitive norms](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/iterated-current-gauge.md).

All \(c_s\) are allowed shifted auxiliary sizes, at least one. Let

\[
U_0=I,\qquad U_r=\theta_{c_{r-1}}\cdots\theta_{c_0},
\qquad r=1,\ldots,M.
\tag{5}
\]

The transformations commute, are tracial and fiber isometries, and commute with every admitted charge flow. Iterating the half-chain factorization extracts independent fresh carriers even when their representations differ. The finite rectangle can therefore be reordered into physical columns exactly as for equal representations. No independence between carriers driven separately by the same untransformed physical input is assumed.

## Unequal-row absorption

Use either the physical Pauli-number degree \(\mathsf N\), or the four-level collective-spin degree \(\mathsf D\) from the first batch. For one fresh row of size \(c_s\), the weighted row estimate is

\[
\|\lambda^{\mathsf D}\mathscr V_{c_s}\lambda^{-\mathsf D}P\|_2^2
\leq\left(1+\frac{CL^4}{c_s^2\lambda^2}\right)\|P\|_2^2
\tag{6}
\]

on either physical parity block, provided \(CL^2/(c_s\lambda)\leq1\). The same assertion holds with \(\mathsf N\). It follows from the exact one-gate identity/vector blocks; each row begins with a new auxiliary identity, so its auxiliary rank is again at most \(2L\), independently of all preceding rows.

The reduced operator-state covariance remains block diagonal in physical parity after each row, even when the row maps differ. Thus the weighted trace inequalities multiply. For an interval of rows \(i,\ldots,j-1\),

\[
\|\Gamma_{i,j}(P)\|_2^2
\leq\lambda^{2m}
\exp\left(\frac{CL^4T_{i,j}}{\lambda^2}\right)\|P\|_2^2
\tag{7}
\]

when the input has degree at least \(m\). Choose
\(\lambda^2=A L^4T_{i,j}\), with a sufficiently large absolute \(A\). If this is at most one, then every row condition holds, since
\(c_s^{-2}\leq T_{i,j}\). Otherwise ordinary contraction gives (1) after enlarging the constant. The argument retains all same-parity coherences. A parity-mixed input is split into its two physical parity components. After the final physical trace their auxiliary sources have opposite auxiliary parities and are orthogonal, so the squared estimates add without an iteration-dependent loss.

For collective-spin degree three, apply (7) to the two-site input
\(\sigma_0^\alpha-\sigma_1^\alpha\). Reordering the rectangle gives, up to orientation,

\[
\Gamma_{i,j}(\sigma_0^\alpha-\sigma_1^\alpha)
=(\mathcal E_{i,j}-I)R_{i,j}^\alpha.
\]

This proves (2).

The one-spin source norm is also explicit. With
\(t_c=1-4/(3c^2)+1/(3c^4)\), fresh auxiliary contractions give

\[
\|R_{i,j}^\alpha\|_2^2
=1-\prod_{s=i}^{j-1}t_{c_s}
\leq C T_{i,j}.
\tag{8}
\]

Consequently the exact calibrated quadratic cancellation and the higher-weight source lift give, for both orientations,

\[
\|F_{a;i,j}(k)\|_2
\leq C_a\left[T_{i,j}^{3/2}+|k|T_{i,j}^{1/2}\right].
\tag{9}
\]

The nonoverlap signed Fourier tail is therefore bounded by
\(C_a(T_{i,j}^3+k^2T_{i,j})\).

## Contact and convex current average

Let \(c_* =\min_{0\leq s<M}c_s\). On a physical interval of length at most \(\varepsilon_0\sqrt{c_*}\), every individual row channel contracts its entire total-spin-rank-one sector by at least a factor \(1/2\). The exact finite-interval compression of \(U_jU_i^*\) is the product of these possibly different row channels. Its norm is therefore at most \(2^{-(j-i)}\). They need not commute after compression for this product-norm estimate.

The reference's exact-span contact decomposition and fixed-target exponential locality now give

\[
\left|\langle U_iJ^{\rm an}(k),U_jJ^{\rm an}(k)\rangle_k\right|
\leq C_a\left[
2^{-|j-i|}+T_{i,j}^3+k^2T_{i,j}
+e^{-\gamma_a\sqrt{c_*}}\right],\qquad i<j.
\tag{10}
\]

All source phases from the last occupied sites are retained as in the preceding batch. The short overlapping translates are estimated by the finite-interval contraction, not by the remote-channel inverse.

For a convex average

\[
J_\alpha(k)=\sum_{r=0}^M\alpha_rU_r(k)J(k),
\qquad \alpha_r\geq0,\qquad\sum_r\alpha_r=1,
\]

Young's inequality for the summable sequence \(2^{-|r|}\) gives

\[
\sum_{i,j}\alpha_i\alpha_j2^{-|i-j|}
\leq3\sum_i\alpha_i^2.
\]

The physical-current anchoring correction adds \(C_a k^2\), by isometry. Hence

\[
\boxed{
\|J_\alpha(k)\|_k^2
\leq C_a\left[
\sum_i\alpha_i^2
+\sum_{i<j}\alpha_i\alpha_j(T_{i,j}^3+k^2T_{i,j})
+e^{-\gamma_a\sqrt{c_*}}+k^2\right].}
\tag{11}
\]

This is a full current estimate for arbitrary positive weights and unequal carrier sizes. It is stronger in scope than substituting one effective size into the equal-row formula, but its optimal zero-momentum power is unchanged, as shown next.

## Exact height and its conserved component

For each size choose the aligned boundary height \(B_{c_s}\), so that

\[
\delta_{D_a}B_{c_s}=(I-\theta_{c_s})J.
\]

Telescoping the prefix product gives

\[
J-U_rJ=\delta_{D_a}\sum_{s<r}U_sB_{c_s}.
\]

Thus the convex current average has the exact primitive

\[
\boxed{J-J_\alpha=\delta_{D_a}b_\alpha,
\qquad b_\alpha=\sum_{s=0}^{M-1}\beta_sU_sB_{c_s},
\qquad\beta_s=\sum_{r>s}\alpha_r.}
\tag{12}
\]

Every sum is finite and lies in the adopted fixed-parameter generator domain. At zero momentum write \(q=S^z\), \(\|q\|_0^2=1/4\), and
\(\chi_c=(c^2-1/4)/3\). Every prefix fixes \(q\), so

\[
(q,b_\alpha)_0=\sum_s\beta_s\chi_{c_s}.
\tag{13}
\]

The exact static height norm and its uniform upper bound are

\[
\|B_c\|_0^2=\chi_c(2c^2-1)\leq\frac23c^4,
\qquad \chi_c\geq\frac14c^2\quad(c\geq1).
\]

Positivity of all \(\beta_s\), (13), and Cauchy–Schwarz give

\[
\boxed{
\frac14 S(\alpha,c)^2
\leq\|b_\alpha\|_0^2
\leq\frac23 S(\alpha,c)^2,
\qquad S(\alpha,c)=\sum_s\beta_sc_s^2.}
\tag{14}
\]

The upper bound also holds in every momentum fiber. The lower bound is an actual norm lower bound for this uncentered height; it is not inferred from a rough upper estimate.

At zero momentum it is legitimate, and preferable, to remove the conserved part:

\[
\boxed{
b_\alpha^\perp=b_\alpha-
4\left(\sum_s\beta_s\chi_{c_s}\right)q,
\qquad \delta_{D_a}b_\alpha^\perp=J-J_\alpha.}
\tag{15}
\]

The exact norm decomposition is

\[
\|b_\alpha\|_0^2
=4\left(\sum_s\beta_s\chi_{c_s}\right)^2
+\|b_\alpha^\perp\|_0^2.
\tag{16}
\]

Equation (14)'s lower bound does not survive this subtraction. The elementary upper estimate for the centered primitive still uses the same budget \(S^2\), because the separate residual height norms remain of order \(c_s^2\). Reducing that estimate requires joint residual covariances, rather than a different allocation of the sizes or positive weights.

## Optimization over every convex weight and size schedule

The following deterministic lemma proves (3) without assuming uniform weights or uniform sizes.

**Lemma.** Fix an integer \(m\geq1\). For any finite probability vector \(\alpha\), positive carrier sizes \(c_s\geq1\), and \(0<\varepsilon\leq1/64\),

\[
\sum_i\alpha_i^2+
\sum_{i<j}\alpha_i\alpha_j
\left(\sum_{s=i}^{j-1}c_s^{-2}\right)^m\leq\varepsilon
\]

implies \(S(\alpha,c)\geq c_m\varepsilon^{-2-1/m}\).

**Proof.** Every atom satisfies \(\alpha_i\leq\sqrt\varepsilon\). Let \(u\) be the first index whose cumulative mass reaches \(1/4\), and let \(v\) be the first whose cumulative mass reaches \(3/4\). The mass at indices \(i\leq u\) and at indices \(j\geq v\) is at least \(1/4\) each. Their corresponding intervals all contain the steps \(u,\ldots,v-1\). Therefore, with

\[
T_*:=\sum_{s=u}^{v-1}c_s^{-2},
\]

\[
\frac1{16}T_*^m\leq\varepsilon,
\qquad T_*\leq(16\varepsilon)^{1/m}.
\tag{17}
\]

The mass strictly between \(u\) and \(v\) is at least
\(1/2-2\sqrt\varepsilon\geq1/4\). If \(\ell=v-u\), Cauchy–Schwarz gives

\[
\frac1{16}\leq
\left(\sum_{u<r<v}\alpha_r\right)^2
\leq(\ell-1)\sum_r\alpha_r^2
\leq\ell\varepsilon.
\]

Thus \(\ell\geq(16\varepsilon)^{-1}\). On every step \(u\leq s<v\), the remaining weight satisfies \(\beta_s\geq1/4\). Another Cauchy–Schwarz inequality gives

\[
S(\alpha,c)\geq\frac14\sum_{s=u}^{v-1}c_s^2
\geq\frac{\ell^2}{4T_*}
\geq\frac{\varepsilon^{-2-1/m}}{4\cdot16^{2+1/m}}.
\tag{18}
\]

This is the desired bound. No cancellation or ordering property of the sizes was used. \(\square\)

For sharpness choose \(N\) consecutive equal weights \(1/N\), and all sizes
\(c_s\asymp N^{(m+1)/(2m)}\), rounded to the allowed values. Then

\[
\sum_i\alpha_i^2=N^{-1},\qquad
\sum_{i<j}\alpha_i\alpha_jT_{i,j}^m
=O(N^mc_s^{-2m})=O(N^{-1}),
\]

\[
S(\alpha,c)\asymp Nc_s^2
\asymp N^{2+1/m}.
\tag{19}
\]

This realizes (3)'s power. For the actual degree-three source, the locality error in (11) is exponentially smaller than \(N^{-1}\) along this choice, since \(c_s\asymp N^{2/3}\).

## What the frontier means for the corner

The current-height variational estimate has the form

\[
zG_{D_a}(0,z)
\leq C\left[z^2\|b\|_0^2+\|J_\alpha\|_0^2\right].
\tag{20}
\]

If the current is certified only by the positive degree-\(m\) majorant above, and the primitive is estimated by the separate-height triangle budget, the optimal available bound balances

\[
\varepsilon+z^2\varepsilon^{-(4+2/m)}.
\]

Its minimizing power is

\[
\varepsilon\asymp z^{2/(5+2/m)}.
\tag{21}
\]

For \(m=3\) this reproduces \(6/17\), and the optimization lemma proves that a nonuniform positive schedule cannot improve that certified power. For the unsubtracted primitive, (14) makes the same budget an actual norm cost. After subtraction, the optimization remains a limitation of the triangle estimate, not a lower bound on the unknown centered norm.

More generally, if a genuinely new centered estimate gave
\(\|b_N^\perp\|^2\lesssim N^p c^q\), while a degree-\(m\) source certificate still required \(c\asymp N^{(m+1)/(2m)}\), the resulting response power would be

\[
\alpha_{p,q,m}
=\frac{2}{1+p+q(m+1)/(2m)}.
\tag{22}
\]

A sufficient strict power criterion for critical freezing is

\[
p+\frac{q(m+1)}{2m}<2.
\tag{23}
\]

For the presently proved \(m=3\), even an improvement from \(N^2c^4\) to \(Nc^4\) would give only \(\alpha=3/7\), still below \(2/3\). Thus improving the iteration factor alone by one power would not complete this growing-bath route. A fixed-probe current estimate, a much stronger size dependence of the centered primitive, cancellation in the signed tail, or a direct scalar comparison would be needed as well.

This statement concerns the specified proof certificate. It does not claim that a physical response exponent above (21) is impossible, nor that every carrier construction has this obstruction. In particular, the reference's fixed-probe route has a different opportunity: an \(O(N^{-1})\) current average combined with its \(O(N^{5/3})\) moving primitive would give power \(3/4\), sufficient for the corner with compatible label constants. The current estimate for that fixed probe remains unproved.

## Remaining covariance input

For the centered inhomogeneous height, write

\[
D_c^{\rm res}=B_c-4\chi_cq.
\]

Its complete squared norm is exactly

\[
\boxed{\|b_\alpha^\perp\|_0^2
=\sum_{s,t}\beta_s\beta_t
\langle U_sD_{c_s}^{\rm res},U_tD_{c_t}^{\rm res}\rangle_0.}
\tag{24}
\]

The same-size special case is the residual carrier covariance recorded in the reference. The new schedule theorem makes clear that optimizing only the separate static norms cannot improve the existing exponent. Formula (24), with a bound genuinely smaller than its absolute triangle estimate, is the next primitive target. No such bound is claimed in this note.
