# Quantitative rigidity of SU(3) threshold-minimizing configurations

Date: 2026-10-28. Batch 018, rigidity continuation. Status: new covariance- and color-resolved stability estimates, plus an additive classical core gap and its quantum radius-moment consequence. The global minimum itself was published concurrently as batch 017 and is not claimed as a second new result here. No positive quantum eigenvalue or quantum absence theorem is established.

## Input and result

The [preceding global theorem](su3-global-equal-angular-minimum.md) covers the original SU(3) bosonic Hamiltonian

\[
H_B=\tfrac12|P|^2+\tfrac12\sum_{I<J}\|[X_I,X_J]\|_{HS}^2
\]

with the entire spatial angular two-form having m equal nonzero skew singular values J>0, for m=3 or 4. Its global infimum, including exact Gauss law, is e_m J^(4/3), where

\[
e_3=3\,2^{-2/3},\qquad e_4=9\,2^{-4/3}.
\tag{1}
\]

It is attained only as an escaping infimum. The new task is to determine **which geometry must escape and at what rate**, rather than merely proving that |X| diverges.

Let q_1>=...>=q_8>=q_9=0 be the eigenvalues of the full spatial position Gram. Put k=m-1 and

\[
q_*=[J^2/(2(k-1))]^{1/3},\quad
n_k=3k(k-1)/2,\quad e_mJ^{4/3}=n_kq_*^2,
\quad \delta=H_B-e_mJ^{4/3}.
\tag{2}
\]

For sufficiently small **explicit** dimensionless excess delta/q_*^2, the estimates below show

\[
q_1\gtrsim J^2/\delta,\qquad
q_2,\ldots,q_m=q_*+O(\sqrt\delta),\qquad
q_{m+1},\ldots,q_8=O(\delta/q_*).
\tag{3}
\]

The constants and the admissible excess are displayed below. In addition, a normalized leading color direction approaches a repeated-eigenvalue U(1) generator and the next k color directions approach its embedded su(2) centralizer, with a quantitative O(sqrt(delta)/q_*) error. These are statements about normalized color frames and covariance eigenvalues, not an unproved full quantum channel approximation.

## 1. Retain the unmerged covariance defect

The prior theorem proves the orientation-independent angular kinetic inequality

\[
\tfrac12|P|^2\ge\frac{J^2}{2}\sum_{i=1}^{m}r_i^{-1},
\qquad r_i=q_i+q_{2m+1-i}.
\tag{4}
\]

It is valid at every position rank and does not assume a paired-rotator ansatz. We use this established inequality, retaining the original q's rather than merging away their error terms.

The exact SU(3) Cayley--Hamilton covariance identity and
\(\|B^2-I/3\|_{HS}^2=1/6\) for any trace-unit traceless Hermitian B imply, on the first 2m position rows,

\[
V_B\ge\frac{s_0^2}{4}-\frac12\sum_{i=1}^{2m}q_i^2
+\frac14(2q_1-s_0)_+^2,
\qquad s_0=\sum_{i=1}^{2m}q_i.
\tag{5}
\]

For m=3 the other rows are discarded only from the potential, whose commutator summands are nonnegative. Equation (4) still concerns the original complete angular tensor. No truncated configuration is declared to obey that tensor.

Only r_1 can dominate the sum of the remaining paired inertias. For i>=2, an outside pair of larger q's bounds r_i, so r_i<=s_0/2. If r_1>s_0/2, set

\[
a=q_1,\quad b=q_{2m},\quad R=\sum_{i=2}^{2m-1}q_i,
\quad d=a+b-R>0,\quad P_0=\sum_{i=2}^m q_iq_{2m+1-i}.
\]

Keeping every term in (5) gives

\[
\boxed{V_B\ge\sum_{2\le i<j\le m}r_ir_j+\epsilon_q,
\quad\epsilon_q=ab+P_0-d^2/4+(d-2b)_+^2/4\ge0.}
\tag{6}
\]

If d>=2b, epsilon_q=bR+P_0. If 0<d<2b, it is at least b(a-b)+P_0>=0. Thus (6) is stronger information than simply replacing V_B by the scalar function of the merged r_i.

Let

\[
F_k(r_2,\ldots,r_m)=\frac{J^2}{2}\sum_{i=2}^m r_i^{-1}
+\sum_{2\le i<j\le m}r_ir_j.
\]

Its unique minimum is n_k q_*^2 at r_2=...=r_m=q_*. Combining (4) and (6) gives the **additive excess decomposition**

\[
\boxed{\delta\ge\frac{J^2}{2r_1}+
[F_k-n_kq_*^2]+\epsilon_q.}
\tag{7}
\]

Every term on the right is nonnegative. The excess also includes any unaccounted positive kinetic cost and discarded spatial commutator terms; these have not been assigned a favorable sign by approximation.

## 2. An explicit balanced-case gap

Define

\[
b_3=\tfrac34\,25^{1/3},\qquad b_4=3\,2^{1/3},\qquad
\Delta_m=b_m-e_m>0.
\tag{8}
\]

When every r_i<=s_0/2, one has

\[
\boxed{H_B\ge b_mJ^{4/3}.}
\tag{9}
\]

Here is the additional scalar bound needed for a uniform balanced gap. For three or four positive balanced numbers, with D=(sum r_i)^2-2 sum r_i^2,

\[
(\sum r_i^{-1})^2D\ge C_m,\qquad C_3=25,\quad C_4=128.
\tag{10}
\]

The endpoint reduction in Section 3 of the preceding global theorem applies: order a>=b>=c(>=d), fix the other variables, and vary a between b and their sum. The derivative-sign polynomial is concave and is nonnegative at the left endpoint and negative at the right endpoint. Hence the minimum occurs at an endpoint.

For three variables, the left endpoint a=b has value at least 27. At a=b+c, put t=(b+c)^2/(bc)>=4. The value is 4(t+2+1/t)>=25. Thus C_3=25.

For four variables, the left endpoint has value at least 128. At a=b+c+d, put u=bc+bd+cd, v=bcd, R=b+c+d. The value is 4u(u+v/R)^2/v^2. Since u^2>=3Rv and t=u/v^(2/3)>=3, it is at least

\[
4t(t+3/t^2)^2=4(t^3+6+9/t^3)\ge400/3>128.
\]

This proves (10). These are elementary scalar bounds; the three-variable constant 25 is not replaced by its larger left-endpoint value 27.

From (5), after dropping its positive last term,
\(V_B\ge[s_0^2-2\sum r_i^2]/4\).
Equations (4), (10) and \(T+V\ge3(T^2V/4)^{1/3}\) prove (9). This balanced gap is not asserted to be the sharp BFSS energy in that region; it is a completely explicit positive separation from the breakup energy.

## 3. A global sum-of-squares stability budget for the child radii

Put y_i=r_i/q_*, i=2,...,m. In F_k/q_*^2, take k-1 copies of each number 1/y_i and one copy of every y_i y_j. There are n_k positive numbers in this list, their product is exactly one, and their sum is F_k/q_*^2. Applying AM--GM to their square roots gives

\[
\boxed{F_k-n_kq_*^2\ge q_*^2\left[
(k-1)\sum_{i=2}^m(y_i^{-1/2}-1)^2+
\sum_{2\le i<j\le m}(\sqrt{y_iy_j}-1)^2\right].}
\tag{11}
\]

Indeed for positive t_l with product one,
\(\sum_l(\sqrt{t_l}-1)^2\le\sum_lt_l-n_k\).
Thus (11) is a global identity-based lower budget, not a local Hessian expansion with an unknown neighborhood.

Assume

\[
0<\delta<\Delta_mJ^{4/3},\qquad
\delta\le (k-1)q_*^2/64,
\quad \varepsilon=\sqrt{\delta/[(k-1)q_*^2]}\le1/8.
\tag{12}
\]

The first condition excludes the balanced case by (9). Equations (7) and (11) give

\[
\boxed{\frac{q_*}{(1+\varepsilon)^2}\le r_i\le
\frac{q_*}{(1-\varepsilon)^2}\quad(2\le i\le m),
\qquad r_1\ge\frac{J^2}{2\delta}=\frac{q_*}{\varepsilon^2}.}
\tag{13}
\]

In particular r_1>=64q_*, whereas
\(R+2b\le m q_* /(1-\varepsilon)^2\le256q_*/49\).
Thus d>=2b automatically throughout (12), and the exact error in (6) is now

\[
\boxed{bR+\sum_{i=2}^m q_iq_{2m+1-i}\le\delta.}
\tag{14}
\]

No asymptotic transition condition is hidden in this simplification.

## 4. Explicit covariance collapse and outer scale

The ordering of q's gives \(q_i\ge r_i/2\) for i=2,...,m. Equations (13)--(14) yield

\[
\boxed{\begin{aligned}
q_{2m}&\le\frac{(1+\varepsilon)^2}{k}\frac{\delta}{q_*},\\
q_j&\le2(1+\varepsilon)^2\frac{\delta}{q_*}
&& (m+1\le j\le8),\\
q_1&\ge\frac{J^2}{2\delta}
-\frac{(1+\varepsilon)^2}{k}\frac{\delta}{q_*}
\ge\frac{J^2}{4\delta},\\
\frac{q_*}{(1+\varepsilon)^2}-2(1+\varepsilon)^2\frac{\delta}{q_*}
&\le q_i\le\frac{q_*}{(1-\varepsilon)^2}
&& (2\le i\le m).
\end{aligned}}
\tag{15}
\]

For the second line, each smaller partner is controlled by its product in (14), using q_i>=q_*/[2(1+epsilon)^2]. The omitted rows, if m=3, are bounded by q_(2m) by ordering. The final coarse outer inequality follows directly from epsilon<=1/8. The useful positive lower bound q_i>=q_*/[2(1+epsilon)^2] remains available even when using the sharper interval in the last line.

These are scale-covariant estimates. The outer separation obeys

\[
\boxed{\sqrt{q_1}\ge J/(2\sqrt\delta).}
\tag{16}
\]

Thus a classical excess of order J^gamma, with gamma<4/3, requires separation of order at least J^(1-gamma/2), not merely the natural core radius J^(1/3). This is a statement about a prescribed classical energy budget, not an assumed size or sign of a quantum correction.

At fixed J and delta tending to zero, (15) proves the complete covariance rigidity

\[
q_1\to\infty,\quad q_2,\ldots,q_m\to q_*,\quad
q_{m+1},\ldots,q_8\to0.
\tag{17}
\]

The old statement |X|->infinity did not determine the number of escaping directions or the nonzero internal radii. Equations (15)--(17) do.

## 5. Quantitative color centralizer rigidity

After diagonalizing the spatial Gram, write the first m rows as sqrt(q_i) B_i, with trace-orthonormal traceless Hermitian B_i. Their individual commutator squares are actual nonnegative terms of V_B. Therefore

\[
\eta_i^2:=\|[B_1,B_i]\|_{HS}^2
\le\frac{2(e_mJ^{4/3}+\delta)}{q_1q_i},
\qquad 2\le i\le m.
\tag{18}
\]

Let \(S_\eta=\sum_{i=2}^m\eta_i^2\). There is a trace-unit matrix B_0 in the SU(3)-conjugacy orbit of plus or minus diag(1,1,-2)/sqrt(6) such that

\[
\boxed{\|B_1-B_0\|_{HS}^2\le\frac{S_\eta}{k-1}.}
\tag{19}
\]

For a proof, diagonalize B_1 with eigenvalues beta_1,beta_2,beta_3. On the seven-dimensional traceless Hermitian space perpendicular to B_1, the commutator-square operator has one diagonal zero eigenvalue and two copies of each squared eigenvalue gap. For k=2 or 3 orthonormal directions B_2,...,B_m, the trace min--max principle gives
\(S_\eta\ge(k-1)d^2\), where d is the smallest eigenvalue gap. Replace the closest pair by their mean and renormalize to trace norm one. The result is a repeated-eigenvalue B_0. Writing the pair as c+d/2,c-d/2 and the third value as -2c, the identity 6c^2+d^2/2=1 shows
\(\|B_1-B_0\|^2=2(1-\sqrt{1-d^2/2})\le d^2\).
This proves (19). In the already degenerate case choose B_0=B_1.

Let \(\mathfrak s(B_0)\) be the traceless two-by-two block su(2) in the repeated-eigenvalue plane, namely the part of the centralizer perpendicular to B_0. Then

\[
\boxed{\operatorname{dist}_{HS}(B_i,\mathfrak s(B_0))^2
\le\frac43\eta_i^2+\frac{19}{3}\|B_1-B_0\|_{HS}^2,
\qquad 2\le i\le m.}
\tag{20}
\]

The off-block commutator-square eigenvalue of B_0 is 3/2. Thus the off-block squared norm is (2/3)||[B_0,B_i]||^2. Use the triangle-square inequality and
\(\|[B_0-B_1,B_i]\|\le2\|B_0-B_1\|\), with ||B_i||=1. The component along B_0 has absolute value at most ||B_0-B_1|| since B_i is perpendicular to B_1. Adding these orthogonal contributions proves (20).

All constants are explicit. For example, (15) and (18) give

\[
S_\eta\le8k(1+\varepsilon)^2
[n_k+(k-1)\varepsilon^2]\varepsilon^2.
\tag{21}
\]

Thus the normalized color-frame errors in (19)--(20) are O(epsilon), uniformly under scaling in J. At the threshold the leading direction must acquire a double eigenvalue; a regular Cartan element has too small a centralizer to hold the remaining k orthonormal directions. This is a quantitative selection of the actual SU(2)+1 geometry, not merely compactness followed by a possible subsequence.

Neither (19) nor (20) is asserted to control the unnormalized full field error obtained after multiplying B_1-B_0 by sqrt(q_1). Such a channel-graph estimate, and the quantum fast response, require additional work. The present result must not be promoted to a paid Born--Oppenheimer remainder.

## 6. An additive finite-radius gap

Equations (7) and (9) imply, for every configuration on either equal-angular ray,

\[
\boxed{H_B\ge e_mJ^{4/3}+
\min\{\Delta_mJ^{4/3},\ J^2/(2|X|^2)\}.}
\tag{22}
\]

Unlike (12)--(21), this has no small-excess hypothesis. In the dominant case simply discard the last two nonnegative terms in (7) and use r_1<=|X|^2. The balanced case gives the first alternative.

Consequently the fixed scaled-radius excess is
\(\widehat\Delta_m(R)=\min\{\Delta_m,1/(2R^2)\}\).
This is an additional explicit bound, not a replacement of the valid bound already published in batch 017. Its inverse-square coefficient at large R is 1/2. No uniform quantum remainder at growing R is inferred from it.

## 7. The quantum radius-moment consequence

The prior [quantum escape note](su3-equal-angular-quantum-escape.md) supplies the semiclassical bridge for ordinary types rho^(J)/J approaching Lambda_3=(1,1,1,0) or Lambda_4=(1,1,1,1). The full Yukawa bound is ||V_F(X)||<=16 sqrt(3)|X|. For a normalized sequence with

\[
J^{-1/3}\langle|X|\rangle\le C<\infty,
\tag{23}
\]

its contribution after energy scaling is O(J^(-1) C). Bounded scaled full energy then bounds the nonnegative kinetic and potential terms and gives a probability semiclassical measure with the complete classical angular constraint. The limiting measure has first radius moment at most C.

Applying (22) at J=1 yields an explicit improvement of the moment-budget calculation. Put

\[
t_m=\sqrt{3/(2\Delta_m)},\qquad
\gamma_m(C)=
\begin{cases}
\Delta_m-C/t_m^3,&0\le C\le t_m,\\
1/(2C^2),&C\ge t_m.
\end{cases}
\tag{24}
\]

Then

\[
\boxed{\liminf_J q_3[\psi_J]/J^{4/3}
\ge e_m+\gamma_m(C)>e_m.}
\tag{25}
\]

Indeed gamma_m is convex and decreasing. Its linear part is tangent to 1/(2R^2) at t_m and is below the constant Delta_m. Hence gamma_m(R)<=min{Delta_m,1/(2R^2)} for every R>=0. Jensen's inequality for the probability measure and its first-moment budget gives (25). This is the greatest convex minorant of that displayed pointwise gap, not a claim of the optimal actual quantum energy bound.

The assertion also holds for arbitrary normalized vectors in one ordinary isotypic space, not only a chosen highest-weight column. To preserve the energy and radius budget simultaneously, decompose the vector along a basis of its finite rotation factor and place the resulting positive multiplicity density matrix on the highest-weight line. H and radial observables act on the multiplicity factor, so the norm, energy and moment sums are unchanged. Every column obeys the same angular equations; the positive trace semiclassical measure has the same support and estimates. Selecting a single low-energy component without paying its possibly larger moment would not suffice.

A fixed support condition |X|<=R J^(1/3) gives the stronger direct gap e_m+widehatDelta_m(R). The standard measure construction and symbol localization are the same as in batch 017; primary background is Evans--Zworski, [Lectures on Semiclassical Analysis, version 0.2](https://math.mit.edu/~vwg/semiclassicalEvansZworski.pdf), Theorem 5.2, printed pp. 75--77. No new universal semiclassical theorem is claimed.

The comparison with the *actual ordinary-sector essential threshold* still uses the separately inherited sharp source asymptotic. No sharp upper threshold for an independently prescribed superspin/conjugation sector is substituted for it. First-moment divergence remains distinct from a theorem that all quantum probability mass escapes.

## Research consequence and boundary

The new information is the rate and rigidity of approach to the threshold: one and only one position covariance eigenvalue becomes large, all surviving internal scales approach the SU(2) optimizer, unused position directions collapse with an explicit error, and the normalized color frame is forced toward a repeated-eigenvalue centralizer. This materially narrows the dynamical next step to a controlled extended-cluster calculation rather than another compact-core shape search on these two rays.

No quantum effective force, signed subleading coefficient, positive eigenstate, or full quantum absence result is proved. Unequal angular rays, extended binding, finite labels, and higher matrix ranks remain open. In particular the classical excess scale in (16) is not an estimate on a missing quantum correction.

A short classical exploration and symbolic derivative check preceded the proof, but no numerical minimum is used in any statement. No quantum diagonalization, toy spectral calculation, new research script, independent audit or machine verification was added. Existing batch-017 files are preserved. The present continuation is new stability analysis, not an overwrite or re-attribution of the concurrently published global minimum.
