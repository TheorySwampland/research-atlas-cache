# Recent magnetic shells and a lower bound for a physical meeting

Write \(Q_r=[-r,r]^3\cap\mathbb Z^3\), \(q(j)=\langle\sigma_0\sigma_{je_1}\rangle_{\beta_c}\), \(u_r=\sum_{Q_r}G\), \(B_r=\sum_{Q_r}G^2\), and define
\[
 b=1+B_{C_0 R},\quad L_b=\log(2+b),\quad
 b_r=1+B_{C_1r},\qquad A_r=1+r^{-1/2}\sum_{j\le4r}(j+2)q(j).
\]
Here \(C_1\ge 8\) and \(C_0\) is sufficiently large for all source and observation windows. The local thermal price in [the finite-radius meeting proof](bubble-native-intersection.md) can be reduced from \(b^{3/2}\) to \(b_r A_r\). The latter separates the historically accumulated squared two-point function from the amplitude on the recent distance shells.

For the four fixed equal-width profiles of (B1), put \(s=\lfloor c_0 R/L_b^{3/2}\rfloor\), \(t=K L_b\) and \(r=\lfloor s/t\rfloor\), with \(c_0\) sufficiently small and \(K\) large. The original exact meeting probability \(p_R\) in the fixed source-free slab satisfies, for every sufficiently large integer \(R\),
\[
              p_R\ \ge\ \frac{c}{b\,b_r^2 A_r^2 L_b^6}.             \tag{S2}
\]
For the fixed wider blue profiles of [the symmetric experiment](symmetric-source-window.md), there also exists an unbounded sequence of radii, with a fixed positive Wick fraction, on which
\[
              p_R\ \ge\ \frac{c\log R}{b^4L_b^4}.                   \tag{S3}
\]
Both estimates concern an actual shared lattice site of the independent native backbones. On the slowly varying bubble branch (S2) improves the bound (B1) by a factor tending to infinity. On that branch (S3) improves the fixed-comparison-scale bound \(c/(b^4L_b^3)\) by a factor of order \(\log R/L_b\) on the selected sequence. A scale-independent probability is still open.

## A measured cold length

Set \(H_r=u_r/r^{3/2}\). Shell counting and the Messager–Miracle-Solé (MMS) axial bounds give \(H_r\le C A_r\), \(H_r^2\le C b_r\), \(A_r^2\le C b_r\), the latter by Cauchy–Schwarz on \(\sum_{j\le4r}(j+2)q(j)\) and the \(\ell^1\) shells in \(Q_{C_1r}\). If \(L(\beta)\) exceeds a sufficiently large constant times \(r\), the inner-length lower bound gives \(q_\beta(r)\ge c/(r^{3/2}A_r)\): the two denominator terms are at most \(u_{4r}\le C r^{3/2}A_r\) and \(r\sum_{j\le4r}(j+2)q(j)\). Summing the MMS lower bound on \(|x|_1\le r\) gives \(\chi(\beta)\ge c r^{3/2}/A_r\). [Duminil-Copin–Panis, Theorem 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1).

At a temperature decrement \(d=D b_r A_r/r^{3/2}\), whenever it is sufficiently small, the actual susceptibility comparison [(4)][HEAT] gives
\[
 \chi(\beta_c-d)\le C\left(\frac{1+B_r}{d}
                   +\frac{H_r^3}{r^{3/2}d^2}\right)
 \le C\frac{r^{3/2}}{A_r}\left(\frac1D+\frac1{D^2}\right).
\]
The second term uses \(H_r^3\le C b_r A_r\le C b_r^2 A_r\). Take \(D\) large to conclude \(L(\beta_c-d)\le C r\). This form only needs the local amplitude at the cold comparison radius.

## Occupation and source weights

Use the two-stage count of [(B4)–(B6)](bubble-native-intersection.md). The scale \(s\) may be as above or \(s=\lfloor c_0R\rfloor\). The following bounds remain valid if \(K L_b\le t\le K' L_b\) for fixed \(K'\ge K\). First assume \(b\le R^{1/2}\). The first stage gives at least \(k_0\ge c s^{3/2}/(b^{3/2}\sqrt{\log R})\) distinct sites in the narrower region with fixed positive probability on the source-clear face event. At the second stage take \(v=\log[\beta_c/(\beta_c-d)]\asymp d\) with \(r=\lfloor s/t\rfloor\). The bounds on \(s,r,b_r,A_r\) ensure \(d\to0\). The estimate [(T1)](thermally-filled-backbone.md) at each thin site now holds with the factor \(C h e^{-ct}\), at the occupancy threshold
\[
                         k_1\ge c\frac{s^{3/2}}{b_r A_r\sqrt t}.
\]
Indeed one may take \(k_1=\lfloor c't/v\rfloor\); choosing \(c'\) small pays the positive exponent \(C v k_1\) by the negative cold exponent \(c s/(1+L)\). A path with \(k_0\) first-stage witnesses but fewer than \(k_1\) sites in the enlarged witness region contributes at least \(k_0\) thin sites. With \(h\le CR^{-3/2} b^{3/2}\), its probability is at most \(CR^3h e^{-ct}/k_0\), which is smaller than a fixed fraction of the face probability for \(K\) large. Here \(R/s\le C L_b^{3/2}\) and \(\log R\le C b\) as in (B4). Consequently the second-stage expectation, also after retaining a fixed positive fraction of records as in (B6), is at least a constant times the displayed threshold.

When \(b>\sqrt R\), the path from the face to an exterior endpoint supplies at least \(c s\) distinct sites. This also suffices for the displayed lower bound. Indeed
\[
                 b\le C b_r+C(R/r)^3 A_r^2 ,
\]
by bounding all terms of \(B_{C_0R}\) outside \(Q_{C_1r}\) by \(q(r)^2\le C r^{-3}A_r^2\). If the first term is at least \(b/2\), then \(b_r A_r\ge c\sqrt R\). Otherwise \(A_r\ge c R^{1/4}(r/R)^{3/2}\), \(b_r A_r\ge c A_r^3\), and \(r/R\ge c/L_b^{5/2}\), so again \(b_r A_r\ge c\sqrt R\) for large \(R\) (trivially \(L_b=O(\log R)\)). Thus \(s^{3/2}/(b_r A_r\sqrt t)\le C s\).

With the equal-width reflected profiles the retained endpoint comparison in (B6) and \(|W_1|\le C R^2s\) give
\[
        \mu=E|\Gamma_1\cap\Gamma_2\cap W_1|
                 \ge \frac{c s^2}{R^2 b_r^2 A_r^2 t}.
\]
The two-color visit prefactor obeys \(J\le C b^3\), and \(b_r A_r\le C b^{3/2}\), so \(1+\log_+(J/\mu)\le C L_b\). The [physical overlap truncation (N1)](native-backbone-overlap.md) proves (S2). More generally, for the wider blue profiles on any radii where the blue-to-red source normalizer ratio is bounded by a fixed constant, use \(s=\lfloor c_0 R\rfloor\) and the whole red path without endpoint thinning. The same comparison now gives
\[
             p_R\ge \frac{c}{b\, b_r^2 A_r^2 L_b^3}.                 \tag{S4}
\]
In (S4) the red and blue terminal profiles still each have eight fixed components.

## Selecting physical scales with a positive Wick fraction

Let \(a_i=2^{3i}q(2^i)^2\) for \(i\ge1\), \(a_0=1\), \(S_i=1+\sum_{h\le i}a_h\). By MMS, \(S_i\asymp 1+B_{2^i}\); an inner disjoint cube shell of radius \(2^i/8\) pays a fixed multiple of \(a_i\). Breaking the axial sum into dyadic intervals and using Cauchy–Schwarz with the summable weights gives, for \(m=\lfloor\log_2(4r)\rfloor\),
\[
 A_r^2\le C\left[1+\sum_{i\le m}2^{-(m-i)/2}a_i\right],\qquad
 b_r\ge c S_m .                                                       \tag{S5}
\]
If \(B_D\) is slowly varying and divergent, \(a_i/B_{2^i}\to0\) by the disjoint-shell lower bound for \(a_i\) and slow variation across fixed factors. The geometric sum, divided by \(b_r\), then tends to zero, by first dropping a fixed set of low indices. Hence \(b_r^2 A_r^2=o(b^3)\) in (S2).

We now obtain a quantitative estimate on an unbounded subsequence **without** slow variation. Fix an integer \(C_2\) so large that all required source and observation distances and the distance cutoff \(C_0R\) are below \(2^{C_2}R\), including their \(\ell^1\) diameters. At the critical point the standard infrared bound gives \(u_x\le C x^2\) and hence \(q(x)\le C/x\) by MMS. Thus \(B_x\le C x\), and (B3) gives \(q(x)\ge c x^{-2}\). [Sliding infrared bound, Theorem 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6) · [Magnetic comparison (B3)](bubble-native-intersection.md).

For integers \(k\) put \(g_k=(5/2)k+\log_2 q(2^k)\). Its increments are at most \(5/2\) by monotonicity. On every long block \([n,16n]\) there are at least \(c n\) indices \(k\ge n+C_2\) at which \(g_k\) attains a new running maximum. Indeed \(g_{16n}\ge 8n-C\), whereas \(\max_{i\le n+C_2}g_i\le (5/2)n+C'\). At such a record, \(q(2^i)\le 2^{5(k-i)/2}q(2^k)\) for all \(i\le k\). Set \(R=2^{k-C_2}\). Summing \(2^{3i}q(2^i)\) over prior shells gives
\[
 u_{C_0R}\le C R^3q(2^k).
\]
MMS now makes every macroscopic separated leg comparable to \(q(2^k)\). The red and wider blue original source normalizers are each comparable to \(R^6 q(2^k)\); their ratio is bounded. The variance of a single fixed smooth nonnegative probe \(F\) covering all four supports with positive margin is at most \(C R^3 u_{C_0 R}\le C R^6q(2^k)\). This proves a fixed positive Wick fraction for their product in the four-point experiment. Constants may depend on the original support widths and on \(F\).

Write \(L(j)=\log(3+B_{2^j})\). There are infinitely many blocks \([n,16n]\), \(n=16^m\), with \(L(16n)\le32L(n)\), since otherwise iteration would contradict \(L(j)=O(j)\). In each such block set \(t=K' L(16n)\), with a fixed sufficiently large \(K'\), use \(s=\lfloor c_0R\rfloor\), and take \(r=\lfloor s/t\rfloor\). For every \(k\in[n+C_2,16n]\), \(t\asymp L_b\) and the lower constant in \(t/L_b\) is large enough for (S4). Here \(b\ge B_{2^n}\) up to a fixed comparison factor (indeed \(R\ge 2^n\)), and \(b\le1+B_{2^{16n}}\). As \(k\) ranges over the block, \(m=\lfloor\log_2(4r)\rfloor\) is a fixed translate of \(k\) up to a bounded rounding error and has bounded multiplicity. It lies between \(n/2\) and \(16n+C\) for large \(n\). Divide (S5) by \(b_r\) and sum it over these \(k\)'s. Each \(a_i\) contributes at most \(C a_i/S_i\) by the geometric weight and \(S_m\ge S_i\). The constant terms sum to \(O(1)\) by the [three-dimensional critical bubble bound \(B_r\ge c\log r\)][SHELL]. Hence
\[
       \sum_{n+C_2\le k\le16n}\frac{A_r^2}{b_r}
            \le C\left(1+\sum_{i\le16n+C}\frac{a_i}{S_i}\right)
            \le C' L(16n).
\]
The second inequality follows by summing \((S_i-S_{i-1})/S_i\le\log(S_i/S_{i-1})\) and by fixed-factor MMS comparison. Take a sufficiently large fixed \(M\). The number of indices at which \(A_r^2/b_r>M L(16n)/n\) is less than half the number of record highs in the same block. Choose any retained record. Its \(A_r^2\le C b_r L_b/\log R\), since \(n\asymp\log R\). Substitution into (S4) and \(b_r\le b\) gives (S3). In fact each of the chosen blocks supplies at least \(c n\) such dyadic radii. All original sources and the broad Binder probe are fixed before the scale selection; only the radius varies. On these radii the native event contributes its lower bound to the normalized Binder deficit with a fixed positive factor. The larger-event [inverse-bubble Binder estimate][BINDER] remains independently available.

[HEAT]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md
[SHELL]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/marginal-shell-scale.md
[BINDER]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md
