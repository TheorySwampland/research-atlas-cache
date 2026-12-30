# A finite-radius inverse-bubble bound for two ordinary source paths

Write \(G(x)=\langle\sigma_0\sigma_x\rangle_{\beta_c}\) for the zero-field nearest-neighbor critical free two-point function on \(\mathbb Z^3\), \(u_t=\sum_{Q_t}G\), \(B_t=\sum_{Q_t}G^2\), and set
\[
 b=1+B_{C_0 R},\qquad l=\log(2+b)
\]
for a fixed sufficiently large geometric constant \(C_0\). There are four fixed nonnegative smooth compact endpoint profiles with mutually separated supports, a fixed-shape macroscopic source-free slab \(W_R\), and independently sampled native ordered backbones between the two original pairs, such that for all sufficiently large integer \(R\)
\[
 \Pr\{\Gamma_1\cap\Gamma_2\cap W_R\ne\varnothing\}
                     \ \ge\ \frac{c}{b^4 l^6}.                       \tag{B1}
\]
The four original pair weights include their two-point factors and each pair's own normalizer. The argument needs no assumed critical exponent. The remaining square-marginal case has \(b=R^{o(1)}\); (B1) specifies the subpower cost by a critical observable. For the wider blue profiles of [the previous every-radius construction](symmetric-source-window.md), the bound below is \(c/(b^5 l^3)\). For the pre-existing four-window reflected experiment on its scales of fixed-factor source comparison, it is \(c/(b^4 l^3)\). These are estimates of an actual unaugmented path intersection. The previously available larger-event Binder bounds apply on their own source geometries.

## A cold box with a measured sharp length

For \(r\le R\), put \(J_r=u_r^2/r^3\). At a sufficiently small temperature decrement \(d=\beta_c-\beta>0\), the finite-scale susceptibility estimate is
\[
 \chi(\beta)\le C\left[\frac{1+B_r}{d}+\frac{J_r^2}{d^2u_r}\right]. \tag{B2}
\]
In particular use \(d=D b^{3/2}r^{-3/2}\) with a large fixed \(D\) whenever this is small. Since \(u_r\le C r^{3/2}\sqrt b\), the right side of (B2) is at most \(C(D^{-1}+D^{-2})r^{3/2}/\sqrt b\). [Finite-scale susceptibility, Eq. (4)][HEAT]

Conversely, if the homogeneous free sharp length \(L(\beta)\) exceeds a sufficiently large constant times \(r\), the Duminil-Copin–Panis inner-length bound at distance \(r\) gives \(G_\beta(r e_1)\ge c/(r^{3/2}\sqrt b)\). Indeed the two terms in its three-dimensional denominator are bounded by \(u_{4r}\le C r^{3/2}\sqrt b\) and \(Cr\sum_{j\le4r}(j+2)G(j e_1)\le C r^{3/2}\sqrt b\). For the latter use Cauchy–Schwarz and the MMS lower envelope \(G(z)\ge G(|z|_1e_1)\) on \(\ell^1\) shells of order \(j^2\). The same MMS inequality at \(\beta\) then gives \(\chi(\beta)\ge c r^{3/2}/\sqrt b\), by summing over \(|z|_1\le r\). Increasing \(D\) in (B2) contradicts this inequality. Thus \(L(\beta_c-d)\le C r\). The multiplicative cooling parameter \(v=\log(\beta_c/(\beta_c-d))\) in (T1) is comparable to \(d\). The variant of sharp length with exit threshold \(1/4\) obeys the same estimate. [Theorem 1.3 and Remark 2.6][DCP] · [Application to the cold two-point function, Eq. (6)][FIELD]

At criticality the same pointwise lower bound on distances comparable to \(R\), and the upper one from MMS and the bubble sum, give
\[
 \frac{c}{R^{3/2}\sqrt b}\le G(z)\le
        \frac{C\sqrt b}{R^{3/2}},\qquad c_0R\le |z|_\infty\le C_2R. \tag{B3}
\]
Increase \(C_0\) once for all the fixed endpoint geometry. Each source normalization with two disjoint positive macroscopic profiles is between \(c R^{9/2}/\sqrt b\) and \(C R^{9/2}\sqrt b\). The convolution of either profile with \(G\) at the working slab and its fixed small margin is at most \(C R^{3/2}\sqrt b\). Hence an ordered chain of native visits there has two external legs divided by its actual source normalization bounded by \(h=C R^{-3/2} b^{3/2}\). The prefactor of the local cooling bound (T1) can be taken to be this \(h\). For the two-path tail estimate (N1) use \(J=R^3 h^2\le C b^3\). The three-dimensional [critical bubble theorem][SHELL] gives \(b\ge c\log R\) for large \(R\). These inequalities and the finite-scale cold estimate concern the actual lattice measure. Work in finite free hosts before taking exhaustion at fixed \(R\) as in (T1) and (N1).

## Two nested cooled regions

Use the red start and terminal centers, the rotation mixture for the native exploration order and the prescribed-face event of [the symmetric-source proof](symmetric-source-window.md). The first hit of the positive first-coordinate face of the radius \(4R\) source cube has probability at least \(1/6\). It occurs on \(x_1=0\), \(|x_\perp|_\infty\le4R\). The constant-probability source-clear crossing used in the inherited reflected-window experiment works in its place. Let \(s\) be either a sufficiently small fixed multiple of \(R\) or \(\lfloor c_1 R/l^{3/2}\rfloor\) with \(c_1>0\) small. Cubes of half-width \(2s\) about the face are inside a slab \(W_0\) of half-thickness \(2s\); cubes of half-width \(2s\) about \(W_0\) fit in a slab \(W_1\) of half-thickness \(4s\) and tangential width \(O(R)\). Take finite tangential cutoffs with the necessary margins. Both slabs stay inside the fixed observation window and away from every endpoint.

Assume first \(b\le R^{1/2}\). For \(t=K\log R\) followed by \(t=K'\log(2+b)\), choose \(r=\lfloor s/t\rfloor\), \(d=D b^{3/2}r^{-3/2}\), \(v=\log(\beta_c/(\beta_c-d))\), and \(k=\lfloor c_2 t/v\rfloor\). Both choices have \(r\to\infty\) and \(d\to0\) since \(s\ge cR/l^{3/2}\). By (B2), \(s/(1+L)\ge c_3 t\). With \(c_2\) sufficiently small, (T1) gives
\[
 \Pr\{x\in\Gamma_1,\ |\Gamma_1\cap Q_{2s}(x)|<k\}
                             \le C h\,e^{-c_4 t},\qquad
 k\ge \frac{c s^{3/2}}{b^{3/2}\sqrt t}.                             \tag{B4}
\]
In the first application a union bound over \(O(R^3)\) potential sites with \(t=K\log R\) costs \(o(1)\). On the face event the mass in \(W_0\) is then at least the first-stage \(k_0\), except with small probability. For the next application a path with at least \(k_0\) sites in \(W_0\) and fewer than \(k_1\) in \(W_1\) supplies at least \(k_0\) witnesses to (B4), with \(t=K'l\) and \(k=k_1\). Its probability is at most
\[
        C R^3 h\,k_0^{-1} e^{-c_4 K'l}.
\]
The prefactor is at most \(C b^3(R/s)^{3/2}\sqrt{\log R}\). Since \(R/s\le C l^{3/2}\) and \(\log R\le Cb\), \(K'\) can make this probability less than \(1/48\). Thus with a fixed positive probability the red path visits at least
\[
              k_1\ge \frac{c s^{3/2}}{b^{3/2}\sqrt l}                 \tag{B5}
\]
distinct vertices in \(W_1\). This two-step count spends a logarithm of the bubble rather than a logarithm of the radius at the second, larger occupation threshold. [Local cooling and the nested-window counting inequality (T1), (T3a)](thermally-filled-backbone.md)

For \(b>R^{1/2}\), the first face hit already supplies \(c s\) distinct sites of \(W_1\) on that same record. Follow the path until first leaving the radius-\(s\) cube about the hit: both magnetic endpoints are farther away. The red occupation lower bound therefore holds with \(c s\) in place of (B5) in this range.

## Original reflected source laws

For the previous wider blue profiles, use \(s=\lfloor c_1 R\rfloor\). The magnetic weight ratio between red and blue source normalizers is at least \(c/b\) by (B3). Reflection in the layer through each \(x\in W_1\) is allowed by their original supports. For \(b\le R^{1/2}\), if \(N=|\Gamma_1\cap\Gamma_2\cap W_1|\), then (B5) and Cauchy–Schwarz give \(\mu=EN\ge c k_1^2/(bR^3)\ge c/(b^4l)\). In the inherited reflected geometry the normalized domination by the auxiliary source pair has a constant coefficient on each color, so \(\mu\ge c/(b^3l)\) there. The [native overlap tail (N1)](native-backbone-overlap.md) gives \(\Pr(N>0)\ge c\mu/[b(1+\log_+(J/\mu))^2]\). This yields \(c/(b^5l^3)\) and \(c/(b^4l^3)\), respectively. In the large-bubble range the corresponding first moments are at least \(c/(Rb)\) and \(c/R\); here \(\log R\le2\log b\), and (N1) gives the same displayed lower bounds.

For the improved every-radius experiment take equal-width profiles in both colors. Use the same red centers and take a red starting bump \(f(z)=\exp[-(1-|z|_2^2/d_0^2)^{-2}]\) inside its support ball of fixed radius \(0<d_0\le1/10\), zero outside. Use the eight identical translates in the terminal profile. The blue profiles are the images of these two red profiles under reflection through \(x_1=0\). Their product pair normalizer is exactly the red one. All four smooth profiles, the slab and their mutual macroscopic separations are fixed before \(R\).

Call a red endpoint pair retained if both individual bumps at their endpoints are at least \(b^{-D_1}\), with \(D_1\) large fixed. The discarded probability is \(O(b^{1-D_1})\): use (B3) to bound the discarded unnormalized sum by \(C R^{9/2}\sqrt b\, b^{-D_1}\) and the original denominator from below by \(cR^{9/2}/\sqrt b\). Removing these records therefore leaves a fixed positive probability of the mass event in \(W_1\). Take \(s=\lfloor c_1 R/l^{3/2}\rfloor\) with \(c_1\) small depending on \(D_1\). On each retained bump \(1-|z|_2^2/d_0^2\ge (D_1\log b)^{-1/2}\). A displacement of size \(8s/R\) leaves at least half this margin and \(|\nabla\log f|\le C_{D_1} l^{3/2}\) on the traversed segment. Thus the ratio of the two bump weights under this displacement is bounded above and below by fixed constants. Disjoint support components keep the eight-term terminal profile in the same single bump after displacement.

For each \(x\in W_1\), reflection through its layer differs from the fixed profile reflection by translation through \(2x_1\), of magnitude at most \(8s\). Therefore the ordinary blue visit probability dominates \(c p_x^{\rm ret}\), where \(p_x^{\rm ret}=\Pr(x\in\Gamma_1,\text{red endpoints retained})\). The unfiltered red visit probability dominates the same \(p_x^{\rm ret}\) with coefficient one. This domination preserves the path and source weights under reflection and uses their exactly equal pair normalizers. Since \(|W_1|\le C R^2 s\), independent colors and Cauchy–Schwarz now give
\[
 \mu\ge \frac{c k_1^2}{R^2s}\ge\frac{c}{b^3 l^4}\quad(b\le R^{1/2}),\qquad
 \mu\ge\frac{c s}{R^2}\ge\frac{c}{R l^{3/2}}\quad(b>R^{1/2}).       \tag{B6}
\]
Apply (N1) with \(J\le C b^3\) in both ranges. In the latter \(R<b^2\), so \(\log_+(J/\mu)\le C l\). This proves (B1) on \(W_1\subset W_R\). The smaller observation strip is used only to lower-bound the event in the same fixed thick slab.

The estimate decays with the accumulated bubble. At criticality that bubble diverges, and (B1) still allows the literal meeting probability to tend to zero. A uniform fourth-cumulant deficit requires further information about true connections on the original source law.

## A quantitative bound on the number of near approaches

Use the original separated-window near-pair count \(\mathcal N(s,g)\) of [(C1)](near-approach-count.md), with \(s\ge40g+10\) and a working region whose \(10g\) enlargement still has the required macroscopic clearance from both pairs of endpoint profiles. Write \(b_g=1+B_{C_0g}\), \(l_g=\log(2+b_g)\), and \(\mathcal J=R^3 h_1 h_2\) where the single-visit and local cooling prefactors for color \(i\) are at most \(C h_i\) throughout this enlargement. For example \(\mathcal J=J_R\) up to constants in the inherited fixed-factor geometry. Then
\[
              E\mathcal N(s,g)\le C\mathcal J\,b_g^3 l_g.             \tag{B7}
\]
All radii here are integer; increasing the fixed clearance to cover the cold comparisons only changes the geometry constants.

For bounded \(g\) the one-visit bound for nearby pairs gives the result directly. For \(b_g\le\sqrt g\) and large \(g\), apply (B4) with local radius \(g\) and two successive \(t\)'s, \(K\log g\) and \(K'l_g\). This gives \(k_0\ge c g^{3/2}/(b_g^{3/2}\sqrt{\log g})\), \(k_1\ge c g^{3/2}/(b_g^{3/2}\sqrt{l_g})\). The expected number of selected approaches where either color has fewer than \(k_0\) sites in the radius-\(2g\) cube about its mark is at most \(C\mathcal J g^3 e^{-cK\log g}\le C\mathcal J\) by (T1) and the other color's independent one-visit bound. Distinct approaches have distinct centers; all ordered pairs of such sites were counted.

In a remaining approach, if the radius-\(6g\) cube about either mark contains fewer than \(k_1\) sites of its color, each of its \(k_0\) first-stage sites is a valid second-stage sparse tag. Its own radius-\(2g\) cube lies inside the deficient radius-\(6g\) cube. Pair these tags with the \(k_0\) first-stage sites of the opposite color. The two ends of any such pair are at most \(5g\) apart. In any packing these ordered red-blue pairs are distinct between approaches since the red radius-\(2g\) cubes are disjoint. Summing over the possible thin color, marks and nearby opposite sites, the expected number of these approaches is at most
\[
 C\mathcal J\,\frac{g^3}{k_0^2}\,e^{-cK'l_g}
 \le C\mathcal J\, b_g^3\log g\, e^{-cK'l_g}\le C'\mathcal J .
\]
The last inequality uses \(b_g\ge c\log g\) and a fixed large \(K'\). Every fully retained approach supplies \(k_1^2\) distinct ordered site pairs within distance \(13g\); the red radius-\(6g\) cubes are disjoint. The expectation of the total number of such nearby pairs in the enlarged work region is at most \(C\mathcal J g^3\). Division by \(k_1^2\) proves (B7), uniformly for a packing chosen after inspecting both paths. If \(b_g>\sqrt g\), each path deterministically visits at least \(c g\) sites in its radius-\(2g\) cube about any selected mark, by leaving that cube on the way to a distant source. The same packing bound gives \(C\mathcal J g\le C\mathcal J b_g^2\). This completes the large-bubble case.

[HEAT]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-free-tangent/work/near-critical-length-amplitude.md
[FIELD]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/critical-field-alternative.md
[SHELL]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/marginal-shell-scale.md
[DCP]: https://arxiv.org/html/2404.05700v2#S1.SS1
