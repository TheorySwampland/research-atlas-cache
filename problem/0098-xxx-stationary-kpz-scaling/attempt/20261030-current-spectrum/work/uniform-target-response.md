# A uniform target-size bound for the difference-current response

Date: 2026-10-31 (Asia/Shanghai). Status: analytic extension of the Pauli-weight absorption bound, not independently reviewed. No numerical calculation was performed.

## Result

Retain
\[
D_a=H-K_a,\qquad K_a=\frac{Q_a(0)}{2a^3\gamma_a},\qquad
\gamma_a=\frac{4a^2-1}{3a^2},\qquad h_a=1+\log(2a).
\]
The fixed-target constant in the current-response estimate can be replaced by explicit polynomial growth:
\[
\boxed{
zG_{D_a}(0,z)\leq C\min\{1,a^{48/17}h_a^4z^{6/17}\},
\qquad a\geq1,\ z>0.
}
\tag{1}
\]
The constant is independent of both parameters. A conservative finite-physical-momentum version is
\[
\boxed{
zG_{D_a}(k,z)\leq C\min\{1,a^{48/17}h_a^4z^{6/17}
+a^8h_a^8k^2\}.
}
\tag{2}
\]

The key dynamical estimate is uniform current averaging. For \(N\geq2\), choose an allowed auxiliary size
\[
c\asymp a^4h_a^{9/2}N^{2/3},
\tag{3}
\]
with a sufficiently large absolute proportionality constant. Then
\[
\boxed{
\left\|N^{-1}\sum_{r<N}\theta_c^rj_{D_a}\right\|_0^2
\leq Ch_a/N.
}
\tag{4}
\]
This includes all spatial overlap and nonoverlap contributions. It follows from the new Pauli-weight absorption theorem and quantitative target-current locality. The logarithmic numerator comes from clipping the contact bound by the uniform current norm before summing the iteration lag.

This is not a critical corner theorem. The exponent \(6/17\) remains below the required current-response threshold; making its constant explicit does not remove that exponent gap.

## Input and normalization

Use the full source and contact theorem in the [Pauli-weight absorption note](pauli-weight-absorption.md). Its estimates are uniform in the new carrier size \(c\) and row count \(r\); the target-current range moments had been left in a symbol \(C_a\).

The additional identities come from the following pinned reference notes, at commit 7b7fd2ff9a22eb2d646826bff4c6f459dd502062:

- [Charge locality](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/charge-locality-rate.md), equations (4b)–(4d), supplies the zero-rapidity density gap and prefactor.
- [Corrected-current covariance](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/mixed-current-source-gram.md), equations (9)–(10), supplies the full current norm.
- [Current anchoring and source cancellation](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/current-weight-source-lift.md) supplies the canceled quadratic current and the physical divergence lift.

All finite physical norms below are normalized tracial Hilbert–Schmidt norms. For a density all of whose Pauli words have leftmost occupied site zero, the physical norm and zero-momentum susceptibility norm agree: a nonzero translate has a distinct leftmost occupied site and is orthogonal. Exact-span pieces of such a density are also mutually orthogonal.

## Scalar interaction to spin current

Let \(k_{a,R}\) be the exact-span-\(R\), left-anchored scalar interaction density of \(K_a\). At zero rapidity the density-transfer gap is at least \(c/(a^2h_a)\). The normalization
\(K_a=X_{a-1/2}(0)/(2a^2\gamma_a)\) and the reference prefactor therefore give
\[
\boxed{
\|k_{a,R}\|_2\leq Ca^{-4}e^{-(R-2)/\ell_a},
\qquad \ell_a=C_0a^2h_a.
}
\tag{5}
\]
Indeed the squared prefactor for \(X_{a-1/2}(0)\) is
\(4(a^2-1/4)^2/(3a^8)\). Dividing by
\((2a^2\gamma_a)^2\), with \(\gamma_a\geq1\), bounds it by \(Ca^{-8}\). The absolute transfer gap proves (5).

Each \(k_{a,R}\) is SU(2)-scalar and commutes with the total spin on its interval. Its spin-current contribution through the cut after \(s\), \(0\leq s\leq R-2\), is, up to the common orientation sign,
\[
j_{a,R,s}=i\left[k_{a,R},\sum_{x=0}^sS_x^z\right].
\tag{6}
\]
Only crossing interactions contribute. The commutator bound gives
\(\|j_{a,R,s}\|_2\leq CR\|k_{a,R}\|_2\). Reanchoring all crossing translates yields
\[
J_{a,R}^{\rm an}=\sum_{s=0}^{R-2}j_{a,R,s},
\qquad
\boxed{
\|J_{a,R}^{\rm an}\|_2\leq Ca^{-4}R^2e^{-(R-2)/\ell_a}.
}
\tag{7}
\]
An on-site spin commutator rotates a nonidentity Pauli label without converting it into identity. Every nonzero term retains exact span \(R\), so the orthogonal span decomposition survives.

This cut current equals the reference rapidity-derivative current. Both satisfy the same spin continuity equation; their difference is a centered spatially invariant physical \(L^2\) vector and vanishes by product-trace shift ergodicity. At each finite \(a\), the exponential series in (5), with its finite polynomial range moments, justifies the cut construction and the comparison. No bounded infinite-volume Hamiltonian sum is asserted.

## The exact current norm improves the range moment

The exact covariance gives
\[
\kappa_a^2:=\|j_{K_a}\|_0^2
=\frac{t_a(2a^2-1)}{4a^4\gamma_a^2}
\leq Ch_a/a^2,\qquad
t_a=\frac13\left(2H_{2a-1}-1+\frac1{2a}\right).
\tag{8}
\]
Reanchoring represents the same susceptibility vector, hence
\[
\sum_R\|J_{a,R}^{\rm an}\|_2^2=\kappa_a^2.
\tag{9}
\]
This is much better than summing the square of the individual bound (7).

Choose \(R_a=\lceil C_1a^2h_a^2\rceil\), with \(C_1\) sufficiently large. For any fixed integer \(m\geq0\), Cauchy–Schwarz gives
\[
\sum_{R\leq R_a}R^m\|J_{a,R}^{\rm an}\|_2
\leq C_m\kappa_aR_a^{m+1/2}.
\tag{10}
\]
Using half of the exponential in (7) to absorb the polynomial yields
\[
\sum_{R>R_a}R^m\|J_{a,R}^{\rm an}\|_2
\leq C_ma^{-4}\ell_a^{m+3}e^{-R_a/(2\ell_a)}.
\tag{11}
\]
Here \(R_a/\ell_a\) is a sufficiently large constant times \(h_a\), so its exponential absorbs the finitely many extra powers of \(a\) needed for \(m=0,1,6\). Thus
\[
\boxed{
\begin{aligned}
\sum_R\|J_{a,R}^{\rm an}\|_2&\leq Ch_a^{3/2},\\
\sum_RR\|J_{a,R}^{\rm an}\|_2&\leq Ca^2h_a^{7/2},\\
\sum_RR^6\|J_{a,R}^{\rm an}\|_2&\leq Ca^{12}h_a^{27/2}.
\end{aligned}}
\tag{12}
\]
Pauli-weight projection preserves these bounds. The higher-even-weight part of the difference current comes entirely from \(-j_{K_a}\), since \(j_H\) has weight two. Its sixth range moment is therefore bounded by
\[
S_a=Ca^{12}h_a^{27/2}.
\tag{13}
\]
The quadratic cancellation has only the first separation moment \((a^2-1)/2\), already smaller than this. Adding the local Hamiltonian current to the first two lines of (12) only changes the absolute constants.

## Uniform source and contact estimate

Write \(J_a^{\rm an}=j_{D_a}^{\rm an}\). The complete source lift from the Pauli-weight theorem now has explicit constants:
\[
\|F_{a,c,r}(k)\|_2
\leq C\left[S_ar^{3/2}/c^3+a^2|k|\sqrt r/c\right].
\tag{14}
\]
The first term uses the third-weight source bound and (13). The second uses the exact first separation moment of the quadratic current and the one-spin source norm \(O(\sqrt r/c)\). Both source orientations satisfy (14); their entire nonoverlap pairing is bounded by
\[
C[S_a^2r^3/c^6+a^4k^2r/c^2].
\tag{15}
\]

The complete rank-one finite-interval channel contracts by \(2^{-r}\) when the union interval has length at most \(\varepsilon_0\sqrt c\). Summing the permitted span pairs with (12) bounds the contact contribution by
\[
Ca^2h_a^52^{-r}.
\tag{16}
\]
For every remaining pair, at least one span exceeds a fixed multiple of \(\sqrt c\). Applying (7) with zero and first range moments, and then the first two lines of (12), bounds this contribution by
\[
E_{a,c}=Ca^4h_a^7
\exp[-c_0\sqrt c/(a^2h_a)].
\tag{17}
\]
The polynomial and shift in (7) are absorbed by reducing the absolute exponential constant. The same estimates hold with arbitrary Fourier phases.

There is independently a parameter-uniform full covariance bound:
\[
|\langle J_a^{\rm an},\theta_c(k)^rJ_a^{\rm an}\rangle_k|
\leq\|J_a^{\rm an}\|_k^2\leq C.
\tag{18}
\]
An anchored vector has a momentum-independent Hilbert norm; (8), the local Hamiltonian-current norm, and fiber unitarity prove (18).

For nonnegative \(A,B\), \(\min(C,A+B)\leq\min(C,A)+B\). Combining the two covariance bounds therefore gives
\[
|\langle J_a^{\rm an},\theta_c(k)^rJ_a^{\rm an}\rangle_k|
\leq C\min\{1,Ca^2h_a^52^{-r}\}
+CS_a^2r^3/c^6+Ca^4k^2r/c^2+E_{a,c}.
\tag{19}
\]
Only \(O(\log(2+a^2h_a^5))=O(h_a)\) terms of the clipped geometric sequence can be of order one. The rest sums geometrically. Hence
\[
\sum_{r\geq1}\min\{1,Ca^2h_a^52^{-r}\}\leq Ch_a.
\tag{20}
\]
Inserting (19) into the exact Cesàro covariance identity yields
\[
\boxed{
\left\|N^{-1}\sum_{r<N}\theta_c(k)^rJ_a^{\rm an}\right\|_k^2
\leq C\left[h_a/N+S_a^2N^3/c^6
+a^4k^2N/c^2+E_{a,c}\right].
}
\tag{21}
\]

Now choose (3), rounding upward. Since \(S_a^2\leq Ca^{24}h_a^{27}\), the second term is \(O(N^{-1})\), and the third is at most \(Ck^2\). Also
\[
\sqrt c/(a^2h_a)\geq C_2h_a^{5/4}N^{1/3}.
\]
A sufficiently large absolute \(C_2\) makes (17) at most \(C/N\), uniformly in \(a,N\). Indeed \(h_a^{5/4}N^{1/3}\geq c(h_a+\log N)\), so the exponential absorbs \(a^4h_a^7N\). Thus
\[
\boxed{
\left\|N^{-1}\sum_{r<N}\theta_c(k)^rJ_a^{\rm an}\right\|_k^2
\leq C[h_a/N+k^2].
}
\tag{22}
\]
At zero momentum this is the physical current and proves (4).

## Explicit anchoring correction

Before reanchoring, (6) carries translation multiplier \(e^{-iks}\). Since
\[
\left|\frac{e^{-iks}-1}{e^{-ik}-1}\right|\leq s,
\]
the cut count, commutator bound, and translation antiderivative give
\[
j_{D_a}^{\rm phys}(k)=J_a^{\rm an}+(e^{-ik}-1)g_a(k),
\]
\[
\boxed{
\sup_k\|g_a(k)\|_k
\leq C\sum_RR^3\|k_{a,R}\|_2
\leq Ca^4h_a^4.
}
\tag{23}
\]
This uses the physical cut representation directly and no Pauli coefficient \(\ell^1\) estimate. The Hamiltonian term is local. The estimate is conservative and can be improved independently.

Unitarity and (22) imply
\[
\left\|N^{-1}\sum_{r<N}\theta_c(k)^rj_{D_a}^{\rm phys}(k)\right\|_k^2
\leq C[h_a/N+a^8h_a^8k^2].
\tag{24}
\]

## Resolvent optimization

The established graph identity gives
\[
j_{D_a}-N^{-1}\sum_{r<N}\theta_c^rj_{D_a}
=\delta_{D_a}b_{N,c},\qquad
\sup_k\|b_{N,c}(k)\|_k^2\leq N^2c^4/6.
\]
For (3),
\[
\|b_{N,c}\|_k^2\leq Ca^{16}h_a^{18}N^{14/3}.
\tag{25}
\]
The positive current variational principle and (24) therefore give
\[
zG_{D_a}(k,z)
\leq C[h_a/N+a^8h_a^8k^2
+z^2a^{16}h_a^{18}N^{14/3}].
\tag{26}
\]
In the regime where the asserted small-frequency expression is below a fixed constant, choose
\[
N\asymp z^{-6/17}a^{-48/17}h_a^{-3}
\tag{27}
\]
and round to an integer. In that regime \(N\) is at least a constant times \(h_a\), so \(N\geq2\) causes no loss after enlarging absolute constants. Balancing the first and last terms proves (1)–(2).

Outside that regime, contraction gives the constant branch of the minimum. The physical current norm is uniform in both parameters: the exact corrected-current Poisson kernel is maximized at \(k=0\), where (8) applies. No parameter-dependent high-frequency threshold is hidden.

## Scope of a growing-target diagonal

The explicit estimate gives
\[
a(z)^8h_{a(z)}^{34/3}z\longrightarrow0
\quad\Longrightarrow\quad
zG_{D_{a(z)}}(0,z)\longrightarrow0.
\tag{28}
\]
This is a uniform low-frequency current statement along growing target sizes, not merely unrelated fixed-\(a\) limits.

For the integrated difference current, positive spectral comparison also gives
\[
\boxed{
\left\|\int_0^t\alpha_s^{D_a}(j_{D_a})\,ds\right\|_0^2
\leq C\min\{t^2,a^{48/17}h_a^4t^{28/17}\}.
}
\tag{29}
\]
For example use \(|\int_0^te^{is\omega}ds|^2
\leq Ct^2/(1+t^2\omega^2)\) and then (1) at \(z=1/t\).

These bounds do not yet freeze physical spin on \(k=\delta^2p\), \(z=\delta^3z_0\). Its resolvent defect carries an additional \(\delta^{-2}\), whereas (1) supplies only \(\delta^{18/17}\) before target-size factors. A sharper primitive or more efficient joint-current construction remains necessary. This calculation makes its target-size growth explicit and removes the former unspecified \(C_a\) and threshold from the absorption route.

