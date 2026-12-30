# A marked Shannon information deficit for the source pair

**Status.** An exact finite geometric identity and a stability theorem for the already-proved marked compression. For the four-terminal source color law, the Shannon information width equals the independent-source wire price minus an explicit positive geometric factor times the mutual information of the two source labels. On the existing fixed crossed source sector, the factor is of order \(R\). The resulting deficit is continuous in the connection probability and survives any allowed local physical refinement with a quantitative entropy modulus. Its positive order-\(R\) lower bound remains equivalent to the missing original-law connection floor; no such lower bound is proved.

## 1. Shannon width with the paper's normalization

All entropies in this note use base-two logarithms. Let \(X=(X_1,\ldots,X_m)\) be a finite random vector placed at \(x_1,\ldots,x_m\in\mathbb R^3\). For normalized surface measure \(d\sigma\) on \(S^2\), set
\[
L(u,t)=\{i:u\cdot x_i\le t\},
\qquad
\mathcal W_1(X;x)
=2\int_{S^2}\int_{\mathbb R}
 I(X_{L(u,t)};X_{L(u,t)^c})\,dt\,d\sigma(u).
\tag{MI1}
\]
The mutual information is zero when one side is empty. The integrand vanishes outside the finite projection interval, so the integral is finite.

This functional is invariant under Euclidean isometries, homogeneous of degree one in the positions, additive for independent products at the same sites, and nonincreasing under independent local stochastic maps at the sites. The latter two statements follow cut by cut from the corresponding mutual-information identities and data processing. They concern normalized probability laws.

If a deterministic partition \(\pi\) carries independent uniform \(q\)-valued block labels, a cut shares exactly one independent label for each block crossing that cut. Therefore
\[
\mathcal W_1(X;x)
=\sum_{D\in\pi}W(D)\log_2q,
\qquad
W(D)=2\int_{S^2}\operatorname{width}_u(D)\,d\sigma(u).
\tag{MI2}
\]
This is the deterministic partition price in the tensor paper's [mean-width theorem][EW]. The normalization gives \(W(\{x,y\})=|x-y|\), because
\(E_{u\in S^2}|u\cdot(x-y)|=|x-y|/2\).
For a planar convex polygon the same normalization gives half its perimeter, as proved in [the primary source][EW]. These equalities do not identify \(\mathcal W_1\) with an algebraic spectral point for general tensors.

## 2. Exact four-terminal source identity

Fix four distinct physical sites \(a,b,c,d\), with the prescribed source pairs \(ac\) and \(bd\). Suppose their terminal partition is
\[
\pi_0=\{\{a,c\},\{b,d\}\}
\quad\text{with probability }1-p,
\qquad
\hat1=\{\{a,b,c,d\}\}
\quad\text{with probability }p.
\]
Color the partition blocks independently with fair bits. Then
\[
X_a=X_c=U,\qquad X_b=X_d=V,
\]
where
\[
P(U=u,V=v)
=\frac{p}{2}\mathbf1_{\{u=v\}}+\frac{1-p}{4}.
\tag{MI3}
\]
The two marginals are fair. With
\[
h_2(s)=-s\log_2s-(1-s)\log_2(1-s),
\qquad
j(p)=I(U;V)=1-h_2\!\left(\frac{1-p}{2}\right),
\tag{MI4}
\]
one has \(H(U,V)=2-j(p)\).

Write
\[
S(a,b,c,d)=|a-c|+|b-d|,
\qquad
g(a,b,c,d)=S(a,b,c,d)-W(\{a,b,c,d\}).
\tag{MI5}
\]
The sign of \(g\) depends on the placement; it is not positive for arbitrary four-site geometries.

**Theorem 1 (marked geometric deficit).** The source color law (MI3) obeys
\[
\boxed{\quad
\mathcal W_1(X_a,X_b,X_c,X_d;a,b,c,d)
 =S-g\,j(p).
\quad}
\tag{MI6}
\]
Consequently the deficit relative to the two independent source wires is
\[
\boxed{\quad
\Delta(a,b,c,d;p):=S-\mathcal W_1=g\,j(p).
\quad}
\tag{MI7}
\]

*Proof.* A nontrivial hyperplane cut has three possibilities.

| Source-pair placement across the cut | Mutual information |
|---|---:|
| Both pairs lie intact on opposite sides | \(j(p)\) |
| Exactly one source pair is split | \(1\) |
| Both source pairs are split | \(2-j(p)\) |

For the middle row one side observes one fair label and the other observes that label together with possibly the other label, so their shared information is exactly one bit. In the last row each side observes both labels, so the information is \(H(U,V)\).

Let \(e_{ac},e_{bd}\) indicate whether each source pair is split, and let \(h\) indicate whether the full four-site set is split. The table, including the empty-side case, is exactly
\[
I(X_L;X_{L^c})
=e_{ac}+e_{bd}
 +(h-e_{ac}-e_{bd})j(p).
\]
Integrating gives \(2\int e_{ac}=|a-c|\), \(2\int e_{bd}=|b-d|\), and \(2\int h=W(\{a,b,c,d\})\). This proves (MI6). \(\square\)

The identity is continuous at both \(p=0\) and \(p=1\). It distinguishes the certain source-pair wires, which contribute \(S\) even at \(p=0\), from the additional joining information. This distinction is necessary: a lower bound on the full information width alone can be paid entirely by the two already-present source wires.

## 3. A positive gap on the existing source sector

Use precisely the fixed compact profiles from [WC2--WC3][WC], with
\[
0<\rho<1/10,\qquad 0<\eta<\rho/20.
\]
Their centers at scale \(R\) are
\[
\begin{aligned}
a_0&=R(-\rho/2,0,-1/2),&
b_0&=R(\rho/2,0,-1/2),\\
c_0&=R(\rho/2,0,1/2),&
d_0&=R(-\rho/2,0,1/2).
\end{aligned}
\tag{MI8}
\]
Each sampled endpoint lies within Euclidean distance \(\eta R\) of its corresponding center. There is no constraint equating a sampled endpoint to the reflection of another sampled endpoint.

At the four centers the source pairs are the rectangle's diagonals. The planar polygon formula gives
\[
S_0=2\sqrt{1+\rho^2}\,R,\qquad
W_0=(1+\rho)R,
\]
and hence
\[
g_0=\gamma_\rho R,\qquad
\gamma_\rho=2\sqrt{1+\rho^2}-1-\rho
\ge(\sqrt2-1)(1+\rho)>0.
\tag{MI9}
\]

This gap is stable under all allowed endpoint displacements. Each of the two source distances changes by at most \(2\eta R\). Moving every site by at most \(\eta R\) changes the projection width by at most \(2\eta R\), and therefore changes \(W\) by at most \(4\eta R\). Consequently
\[
|g-g_0|\le8\eta R.
\]
Define the fixed constants
\[
g_-=\gamma_\rho-8\eta>0,\qquad
g_+=\gamma_\rho+8\eta.
\]
Then throughout the entire prescribed endpoint prior,
\[
\boxed{\qquad g_-R\le g(a,b,c,d)\le g_+R.\qquad}
\tag{MI10}
\]
Positivity follows already from
\(\gamma_\rho\ge(\sqrt2-1)(1+\rho)\) and
\(8\eta<2\rho/5<0.04\). Coplanarity of the perturbed endpoints is not needed.

Thus the positive geometric coefficient uses the actual fixed source sector with its already-retained weight. It does not require endpoint conditioning chosen from a sampled current, a vanishing near/far ratio, or an assertion about every endpoint under the auxiliary Gaussian comparison profile.

## 4. Original source weights and the Binder relation

Work first in a finite free graph \(\Gamma\) containing the four profile supports. Keep \(\beta=\beta_c\) and zero field. Let \(G_\Gamma\) be its two-point function, and define
\[
\begin{aligned}
C_{13,\Gamma,R}
 &=\sum_{a,c}f_{1,R}(a)f_{3,R}(c)G_\Gamma(a,c),\\
C_{24,\Gamma,R}
 &=\sum_{b,d}f_{2,R}(b)f_{4,R}(d)G_\Gamma(b,d),\\
\pi_{\Gamma,R}(a,b,c,d)
 &=\frac{\prod_{i=1}^4 f_{i,R}(x_i)\,
              G_\Gamma(a,c)G_\Gamma(b,d)}
             {C_{13,\Gamma,R}C_{24,\Gamma,R}},
\end{aligned}
\tag{MI11}
\]
where \((x_1,x_2,x_3,x_4)=(a,b,c,d)\).
Conditional on the endpoints, sample the two original independent sourced currents. Set
\[
p_\Gamma(a,b,c,d)
=P_\Gamma^{ac,bd}
 \bigl(a\leftrightarrow b\text{ in }\operatorname{supp}(n_r+n_b)\bigr).
\tag{MI12}
\]
Each individual sourced current connects its two sources in a finite graph. The full union therefore induces exactly the two-state partition used in Section 2. The color law (MI3) is obtained after averaging those currents at fixed endpoints. No FK reveal or favorable record is conditioned upon.

Define
\[
\bar p_{\Gamma,R}=E_{\pi_{\Gamma,R}}p_\Gamma,
\qquad
\mathcal D_{\Gamma,R}
=E_{\pi_{\Gamma,R}}\Delta(a,b,c,d;p_\Gamma).
\tag{MI13}
\]
The expectation in \(\mathcal D_{\Gamma,R}\) is taken **after** evaluating the information of the current-averaged channel at each fixed endpoint configuration. It is not the mean width of one tensor in which the random physical endpoint positions have been forgotten.

For \(0\le p\le1\),
\[
\frac{p^2}{2\ln2}\le j(p)\le p^2\le p.
\tag{MI14}
\]
Indeed,
\[
j(p)
=\frac1{\ln2}\sum_{k\ge1}
   \frac{p^{2k}}{(2k)(2k-1)}.
\]
All coefficients are nonnegative; the first gives the lower bound and their sum is \(j(1)=1\), giving the upper bound. Using (MI10), Jensen's inequality for \(p^2\), and the unchanged prior,
\[
\boxed{
\frac{g_-}{2\ln2}\,\bar p_{\Gamma,R}^{\,2}
\le \frac{\mathcal D_{\Gamma,R}}R
\le g_+\,E_{\pi_{\Gamma,R}}p_\Gamma^2
\le g_+\bar p_{\Gamma,R}.
}
\tag{MI15}
\]
In particular an order-\(R\) lower bound on \(\mathcal D_{\Gamma,R}\) is equivalent, at the level of a positive scale-independent floor, to one on \(\bar p_{\Gamma,R}\).

The exact switching identity from [WC19--WC20][WC] retains the full source normalizers:
\[
D_{4,\Gamma}(a,b,c,d)
=2G_\Gamma(a,c)G_\Gamma(b,d)p_\Gamma(a,b,c,d).
\tag{MI16}
\]
At each fixed \(R\), the compact endpoint sums are finite. Free exhaustion gives convergence of their spin correlations and positive two-point denominators, so (MI16) gives convergence of the scalars \(p_\Gamma\), the prior (MI11), and the continuous quantity (MI13). Denote the limits by \(p,\bar p_R,\mathcal D_R\). This argument needs no convergence of the entire random source components and no exchange of the growing-\(R\) and free-volume limits. It follows the inherited free-exhaustion prescription for the full switching probability.

The fixed envelope \(\varphi\) and the selected SQ scales satisfy the already-paid [WC21][WC] bound
\[
\frac{2C_{13,R}C_{24,R}}{V_R(\varphi)^2}\ge w_*>0.
\]
Writing \(\mathfrak B_R(\varphi)\) for its normalized fourth deficit, positivity of the four-point deficit yields
\[
\mathfrak B_R(\varphi)
\ge w_*\bar p_R
\ge\frac{w_*}{g_+}\frac{\mathcal D_R}{R}.
\tag{MI17}
\]
Thus the unpaid quantitative target has the exact alternative form
\[
\boxed{\qquad
\limsup_{R\to\infty\ {\rm along\ SQ}}
\frac{\mathcal D_R}{R}>0.
\qquad}
\tag{MI18}
\]
Equivalently, it is a strict order-\(R\) upper saving in the source-averaged Shannon width relative to \(E_{\pi_R}S\). The equivalence is useful bookkeeping, not a new lower bound.

## 5. Stability under marked physical refinement

The entropy form has a useful advantage for the existing approximation theorem. For \(0\le p'\le p\le1\), let \(e=p-p'\). Then
\[
0\le j(p)-j(p')
\le h_2(e/2).
\tag{MI19}
\]
To verify the upper bound directly, put \(x=(1-p)/2\), so the difference is
\(h_2(x+e/2)-h_2(x)\). For fixed \(e\), concavity of \(h_2\) makes this increment maximal at \(x=0\), where it equals \(h_2(e/2)\).

First work in a finite free graph \(\Gamma\). Let a stochastic refinement of the original physical partition retain only true connections, with the same original syndrome and endpoint prior. If the refinement has forgotten one of the certain source-pair connections, first join its retained terminal partition with
\[
\pi_0=\{\{a,c\},\{b,d\}\}.
\]
This remains a refinement of the original terminal partition, since both source-pair identifications were true in every original configuration. Restoring them cannot increase the marked loss. It only restores known logical equivalences for this final readout: all four physical positions and their baseline cost \(S\) are still retained. No wire is contracted to zero geometric length.

Define \(p'_\Gamma(a,b,c,d)\) to be the joining probability **after** this restoration. It dominates the raw refinement's joining probability and satisfies \(p'_\Gamma\le p_\Gamma\). Its terminal law again has the form (MI3). Set
\[
\mathcal D'_{\Gamma,R}
=E_{\pi_{\Gamma,R}}\Delta(a,b,c,d;p'_\Gamma).
\]
Then (MI10), (MI19), and concavity of \(h_2\) give the finite-volume bound
\[
\boxed{
0\le\mathcal D_{\Gamma,R}-\mathcal D'_{\Gamma,R}
\le g_+R\,h_2\!\left(
 \frac{E_{\pi_{\Gamma,R}}(p_\Gamma-p'_\Gamma)}{2}
\right).
}
\tag{MI20}
\]
Here \(h_2\) is increasing on \([0,1/2]\).

No convergence of the complete refined record is needed to pass this bound. At fixed \(R\), define
\[
\mathcal D'_R=\liminf_{\Gamma\uparrow\mathbb Z^3}
 \mathcal D'_{\Gamma,R},
\qquad
\limsup_{\Gamma\uparrow\mathbb Z^3}
 E_{\pi_{\Gamma,R}}(p_\Gamma-p'_\Gamma)\le\delta_R\le1.
\]
Because \(\mathcal D_{\Gamma,R}\to\mathcal D_R\), (MI20) and continuity of \(h_2\) imply
\[
0\le\mathcal D_R-\mathcal D'_R
\le g_+R\,h_2(\delta_R/2).
\tag{MI20a}
\]
The same bound holds for any justified fixed-\(R\) subsequential four-terminal limit. Thus a unique global compressed-component law or a pointwise limit of \(p'_\Gamma\) is not assumed.

In particular, [marked-partition-estimate.md](marked-partition-estimate.md), (MP10)--(MP12), proves that all physical refinements supported inside one fixed source-free box \(Q_\ell(z)\), with the stated macroscopic source margin and full exterior retained, have
\[
\delta_R\le
\min\!\left\{1,\frac{C\ell^2 A_R^2\mathcal L_R}{R}\right\},
\qquad
A_R=R^{3/2}h_R,\quad
\mathcal L_R=1+\log_+(R/A_R^2).
\tag{MI21}
\]
Those estimates use the original four-profile source law, including its normalizers, and bound the fixed-\(R\) free-exhaustion loss used in (MI20a). Applying them to the full joining event and then restoring the two certain source pairs gives the displayed entropy control. If the starting partition contraction was only a lower certificate, the same finite-volume statement compares its information deficit with its refined certificate's deficit; it does not upgrade the starting certificate to full joining.

Thus whenever this paid \(\delta_R\) tends to zero,
\[
\frac{\mathcal D_R-\mathcal D'_R}{R}
=O\!\left(\delta_R\log(1/\delta_R)\right)=o(1).
\tag{MI22}
\]
There is no factor depending on the number of hidden partition classes. The number and geometry of physical edits still obey (MP11)--(MP12); this does not authorize deleting a macroscopic tiling or selecting a favorable box for free. An adaptive selector must first pay its actual original-law loss by the estimates in that note.

For two exact source-family channels one also has
\[
\|P_p-P_{p'}\|_{\rm TV}=\frac{|p-p'|}{2},
\qquad
|\Delta(p)-\Delta(p')|
\le g\,h_2\bigl(\|P_p-P_{p'}\|_{\rm TV}\bigr)
\tag{MI23}
\]
on the positive-gap sector. This is continuous even at complete joining. It concerns the final four-terminal law, not a claim that low-color tensors can be sewn faithfully at intermediate interfaces.

## 6. What the deficit permits, and what it does not

The finite result gives a geometric observable with three properties available simultaneously: exact recovery of deterministic shared-label mean width, explicit sensitivity to the actual source-joining amplitude, and stability in the already-controlled marked compression error. In particular, retaining a positive deficit after an allowed approximation would suffice for non-Gaussianity by (MI17).

The deficit itself is **not** a universal stochastic resource monotone. The width \(\mathcal W_1\) decreases under arbitrary local stochastic maps; subtracting it from a fixed \(S\) reverses that inequality. Erasing all four output labels would create a large formal value \(S-\mathcal W_1\), even starting from independent source wires. Such erasure leaves the calibrated fair-color source family and has no connection meaning. Every application of (MI7), (MI17), or (MI20) retains that family and its two certain source-pair identifications.

Nor does geometry alone force a positive deficit. The valid two-state family permits \(p=0\) at exactly the same four positions and then has \(\Delta=0\). The gap \(g>0\) says what genuine coalescence would save; it does not supply coalescence. The tensor paper's algebraic crossing theorem does not prove an upper bound on this Shannon width with a strict saving, because its allowed linear maps, signed decompositions, and normalization are different.

The remaining task is concrete: construct a probability-preserving source partition approximation, under its original critical weights, whose retained \(\mathcal D'_R/R\) stays positive, while paying any refinement or selection loss through (MI20). No current estimate in this attempt proves that positive retained deficit.

## Verification and source

The cut table proves (MI6) by exhausting all source-label possibilities. The series for \(j\), the mean-width Lipschitz estimate, and the entropy increment prove the quantitative bounds directly; no simulation or critical exponent estimate is used.

* [Mean-width theorem and planar polygon formula][EW], pinned source openai/math@3344da59991ed94f9ba711217b29c1d760badfa6, build/ew.tex.
* [Original source sector, switching identity, and retained Wick weight][WC], WC2--WC3 and WC19--WC21.
* [Marked physical compression estimate](marked-partition-estimate.md), MP10--MP16.
* [Probability-sensitive max-information width](probabilistic-euclidean-price.md), for comparison with the order-\(\infty\) functional.
* [Rooted target-set readout](rooted-target-set-decoder.md), for the distinction between final marked decoding and compositional partition information.

[EW]: https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/ew.tex
[WC]: https://github.com/TheorySwampland/ising-model-cache/blob/768da88023e158f48f0911797915bda126b4b060/research/critical-3d-ising-non-gaussian-tangent/work/native-window-connection.md
