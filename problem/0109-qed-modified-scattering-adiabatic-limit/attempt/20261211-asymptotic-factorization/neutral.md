# Neutral kernel at a null ray

This is a mathematical argument for the [uniform-domain problem](source.md) at Atlas commit `a722fed`. It gives an all-order estimate for the complete connected, amputated, neutral numerical distributions, including their internal photon cuts. The normalization hypothesis concerns only the vacuum and photon two-point jets. Joint compatibility with any supplementary charged normalization must be checked separately. The conclusions control a soft or collinear region of the scattering forms. A hard process with an attached collinear cluster requires a further gluing argument.

The earlier exploration of this problem in the QED repository, unit `qed-modified-scattering-adiabatic-limit-2`, identified the isotropic indices, the first three-photon bridge, the four-derivative local jet cancellation, and the loss from boosting narrow tests. See `work/neutral-photon-forest.md`, `work/neutral-collinear.md`, and `work/neutral-ward-detail.md` there. The argument below includes the needed proofs. Its extra steps are the moving-center cut estimate, splitting on thin tests, and the resulting collinear bounds. For the causal conventions and splitting framework see [Duch, arXiv:1801.10147v2, §§2–4](https://arxiv.org/pdf/1801.10147v2), especially Definition 3.6 and Lemma 3.7.

## Notation and hypothesis

Of \(n\) labelled vertices take \(h\) to be \(J^\mu\) and the others \(\mathcal L\). Write \(T_h\) for the connected numerical vacuum expectation of their time-ordered product, Fourier transformed with the overall translation delta removed. Use lower current indices, lowering with \(g\) if necessary. The order \(n\) and assignment of labels are left implicit. The \(n\) arguments \(q_i\) sum to zero. Any \(n-1\) are coordinates. No momentum inside a numerical kernel is put on a singular shell by an unproved trace. Every assertion involving \(T_h(z+WQ)\) concerns the distribution in the \(4(n-1)\) independent \(Q\)'s under this invertible affine substitution, tested on a fixed compact set. A bound means a constant times a single finite test seminorm, uniform for the indicated centers. A fixed invertible change among vertex coordinates preserves these bounds.

Use A.1–A.10 and assume the central vanishing of the connected isotropic jets through degree four for \(h=0\) and through degree two for \(h=2\). Equivalently for what follows one can assume that, in the sense of tests in \(Q\),
\[
 T_0(sQ)=o(s^4),\qquad T_2(sQ)=o(s^2).
\]
These are the neutral central choices. The distinction between full and connected coefficients here is harmless if one starts with the corresponding full central choices. An inductive subtraction of disconnected terms in the vacuum case leaves factors of degree at least six per component and a cost of four per extra component delta. For two ports a disconnected nonzero term has one two-port component and at least one vacuum component, since odd port counts vanish. The same count works using degree four for the two-port component. One-point vacuum values are zero by Wick ordering.

At fixed order the notation \(\lesssim_{\log}\) permits a finite power of \(1+|\log t|+|\log R|\) or of \(1+|\log s|\) for isotropic scale \(s\). Constants may depend on the order, finite test support, fixed aperture constants and \(m\). In bounded small-scale estimates take \(0<t\le R\le1\). Set
\[
 \lambda=\sqrt{Rt},\qquad a=\sqrt{t/R},\qquad
 B^{-1}=\operatorname{diag}(a,a^{-1},1,1)
\]
in null coordinates \(q^\pm=(q^0\pm q^3)/\sqrt2,\ q_\perp=(q^1,q^2)\). The axis may be rotated arbitrarily. The tube of centers in the original frame is
\[
 |z_i^+|\le CR,\qquad |z_i^\perp|\le C\lambda,\qquad |z_i^-|\le Ct. \tag{1}
\]
In the boosted frame the center \(b_i=B^{-1}z_i\) is \(O(\lambda)\) and the test width is \(W=tB^{-1}\), with largest width \(\lambda\) and smallest \(ta\ge\lambda^3\). All original momenta occur with width \(t\), including the interaction vertices. The coordinates \(Q\) do not acquire any thin test seminorms.

## Main estimate

In the boosted frame the following hold for every even \(h\ge2\).
\[
 \boxed{\quad
 T_h(b+WQ)=O_{\log}(\lambda^4).
 \quad} \tag{2}
\]
The same estimate holds for the anti-time-ordered kernel. In particular the worst original-frame component is bounded by \(a^{-h}\lambda^4\) up to logarithms. There is no external polarization condition.

Let \(P_4\) denote the degree-four isotropic Taylor polynomial for the given kernel, with \(P_4=0\) for \(h\ge6\). If every odd subset of current labels, together with any subset of interaction labels, has plus-momentum sum of magnitude at least \(cR\) at the center in the original frame, then
\[
 \boxed{\quad
 (T_h-P_4)(b+WQ)=O_{\log,c}(\lambda^6).
 \quad} \tag{3}
\]
Here and below \(c>0\) is fixed. Constants for (3) grow at most polynomially in \(1/c\) for \(0<c<1\). In particular (3) applies at a nonzero null momentum in the two-port problem with only \(O(t)\) interaction injections and \(R\) comparable to the photon energy. For a smooth test covering the range \(t\asymp R\), the isotropic estimate alone gives the same result.

There is also a gain without a subset condition in the components that matter most after undoing the boost. If all interaction centers are \(O(t)\) and \(h\ge6\), there is a \(\beta>0\) at each fixed order such that in the original frame
\[
 \boxed{\quad
 T_h(z+tQ)=O_{\log}\big(a^{-h}\lambda^{4+\beta}\big).
 \quad} \tag{4}
\]
The weaker universal (2), the two-point consequence of (3), and a local jet cancellation below already give positive powers for integration of the full common collinear tube. The gain in (4) is useful when the microlocal application has other losses.

## Causal representation of the connected kernel

Select one distinguished label. Use the advanced and retarded products generated by \(S(f+j)S(f)^{-1}\) and \(S(f)^{-1}S(f+j)\), with one derivative in the distinguished \(j\) and the remaining derivatives in the independently labelled \(f\)'s. Remove the standard powers of \(i\). The two vacuum coefficients \(A,H\) have the respective cone supports \((\overline V^+)^{n-1}\) and \((\overline V^-)^{n-1}\) in relative position coordinates, by causal factorization. Each is \(T_h\) plus a linear combination of connected cuts of strictly smaller factors. Here is the connectedness argument.

In the product of the two formal series, use the Wick expansion on each side and contract all remaining fields across the cut. Resolve the numerical moment on each side into its cumulants. Regard each cumulant as a vertex of a graph, and each cross contraction as an edge. On disjoint label sets the associated vacuum factors multiply, including the signs from the inverse series. All original labelled insertions are even. For charged sub-polynomials in an intermediate Wick expansion the graded tensor signs cancel those from reordering the contractions into separate components, as each complete disconnected component consists of even original insertions. Equivalently, one may group the labels of a component contiguously before performing the Wick expansion. The sum of all components disjoint from the distinguished label is exactly the corresponding coefficient of \((\Omega\mid S(f)S(f)^{-1}\Omega)=1\), or its reversed product. It vanishes on a nonempty complement. The only connected term with an empty inverse side is \(T_h\). Every other connected term has a nonempty side in each factor, with at least one cross contraction. Thus \(C=A-H\) and \(A'=A-T_h\) are sums of those lower cuts.

On a compact \(O(\lambda)\) set of external arguments in the boosted frame, each cross momentum has energy \(O(\lambda)\). Indeed all cross momenta are future-directed with the same cut orientation, and their sum is the total on one side. For sufficiently small \(\lambda\) a massive cross contraction is impossible. All remaining cross contractions are photons. They change a slot \(\mathcal L\) into a current on each end, with its full momentum \(q_i\pm k\). There is at most one cross photon per slot. All lower components are of the same neutral type, time-ordered or anti-time-ordered. A.7 gives the latter estimates from the former by complex conjugation and reversal of the momenta. A.8 gives zero for odd \(h\). A.10 gives exact transversality in every current momentum, also for cumulants by subtracting partitions. No Ward identity in an unshifted physical photon momentum has been used.

In a contributing connected cut let \(c_0\ge2\) be the number of lower cumulants, \(r\ge c_0-1\) the number of cut photons and \(L=r-c_0+1\). Their port counts satisfy
\[
 h_j\ge2\ \text{even},\qquad \sum_j h_j=h+2r. \tag{5}
\]
For clarity, at fixed cross momenta use the relative external injections in each component and \(c_0-1\) component totals as integration coordinates. The latter are eliminated by the component deltas. The remaining relative injections, shifted by the prescribed cross momenta, give a tensor product of the lower reduced kernels on independent variables. A bounded test on this product is controlled by the product of the individual bounds and a finite joint derivative seminorm, by successive evaluation. The totals impose restrictions on the integration region of the cross momenta. There are no test derivatives with respect to the cross momenta in this argument. This also justifies the estimate for cut graphs with cycles.

## Splitting on a thin test

Here is a version of the splitting estimate used throughout the proof. Write \(d=4(n-1)\). In a fixed frame choose a smooth separator \(\Theta(y)\), zero near \(y=0\), homogeneous of degree zero for \(|y|\ge1\), equal to one near the positive support cone and zero near the negative cone outside the unit ball. The Fourier transform \(K=\widehat\Theta\) is a degree-\(-d\) homogeneous distribution plus a smooth function near zero. Indeed the homogeneous function continued from infinity is bounded and locally integrable, and the difference has compact support. Off the origin its transform is smooth by integration by parts on dyadic shells. Derivatives of \(K\) off zero are \(O(|u|^{-d-j})\) at order \(j\) near zero and rapidly decreasing at infinity. The latter follows by using sufficiently many integrable derivatives of \(y^\alpha\Theta(y)\). Consequently, in the same frame,
\[
 T_h=K*C+E-A', \tag{6}
\]
with Fourier constants understood. Here \(E\) is smooth since \(A-\Theta C\) has compact support in position space. The splitting is performed on the fixed distribution in the boosted coordinate system. Lorentz covariance identifies that distribution with the same kernel family, so the separator and \(E\) are fixed, independent of \(\lambda\).

Suppose the isotropic tested bound for \(C\) is \(O_{\log}(s^D)\) at \(s\downarrow0\), \(D\) a positive integer. On a test at \(b+WQ\), \(|b|+\|W\|\lesssim\lambda\), split the convolution into \(|u|\lesssim b_0\lambda\) and its smooth-cutoff complement, \(0<b_0\le1\). Denote the smallest width of \(W\) by \(w\).

* On the inner part assume the bound for \(C(b-u+WQ)\) is \(M\), uniform in all the indicated translates. The contribution is \(O(M(1+\log_+(b_0\lambda/w)))\). To see this, integrate the ordinary kernel \(O(|u|^{-d})\) from \(\min(w,b_0\lambda)\) to the outside of the inner part. At smaller radii rescale \(u\) by \(\min(w,b_0\lambda)\). The homogeneous distribution has a fixed finite order on this ball and the translation derivatives fall on the \(Q\)-test with bounded coefficients. The smooth local remainder is harmless.
* On the complementary part the result is a fixed polynomial of degree \(<D\) in the evaluation point \(q=b+WQ\), plus \(O_{\log}(\lambda^D b_0^{-M_0})\) for a finite constant \(M_0\). The polynomial is independent of \(b_0,W,\lambda\). Its coefficients are the dyadic pairings of \(C(v)\) with \(\partial^\alpha K(-v)/\alpha!\), \(|\alpha|<D\), away from \(v=0\). At radius \(s\le1\) the bound for such a pairing is \(O_{\log}(s^{D-|\alpha|})\), summable at zero. At \(|v|\gtrsim1\) use temperedness and rapid decay. On \(|v|\ge C_1\lambda\) for a sufficiently large fixed \(C_1\), Taylor-expand \(K(q-v)\) to degree \(D-1\). Each dyadic remainder on \(\lambda\lesssim s\lesssim1\) is \(O_{\log}(\lambda^D)\), including the finite rescaled derivatives needed to test \(C\). On \(|v|\lesssim\lambda\), the complementary kernel is smooth with rescaled seminorms bounded by \(O(\lambda^{-d}b_0^{-M_0})\). Use one isotropic test on \(C\) there, and sum the omitted low-radius polynomial coefficients by their convergent bounds. All estimates hold pointwise in bounded \(q/\lambda\) on this smooth part. In particular there is no cost from the narrow widths of \(W\).

The smooth \(E\) in (6) has the ordinary Taylor bound. The combined polynomial is intrinsic. Indeed taking an isotropic test first gives uniqueness of all powers below \(D\) by testing the first nonzero homogeneous difference. We will always use \(D\) for which \(A'\) itself obeys the same isotropic bound as \(C\). The tensor character of these jets consequently follows from covariance of \(T_h\).

## Isotropic induction

We give the details since the degree of the remainder matters at a nonzero null point. In isotropic variables \(q=sQ\) the connected bounds for \(T_h\) have degrees
\[
 d_0=6,\qquad d_2=4,\qquad d_h=h\quad (h\ge4\text{ even}). \tag{7}
\]
In addition \(T_2,T_4\) have remainders \(O_{\log}(s^6)\) after \(P_4\) is removed. Induct on the vertex count. For the one-vertex case Wick ordering gives zero. A lower cut costs \(s^{-4(c_0-1)}\) from the remaining component deltas, gains \(s^{2r}\) from the bounded shell integrations, and has the lower-component factors. Its resulting degree is
\[
 \sum_j d_{h_j}+2r-4(c_0-1)
 = h+4L+2b_2,\qquad b_2=\#\{j:h_j=2\}. \tag{8}
\]
This is at least six for every such cut, also seen directly from \(d_{h_j}\ge4\) and \(r\ge1\), and it is at least \(h\). Thus the isotropic version of (6), using \(W=sI\), gives a polynomial below \(\max(6,h)\) and a remainder of that degree up to logarithms. Only even degrees occur by Lorentz tensor parity for even \(h\). For \(h=0,2\) apply the central choices. For \(h\ge4\) apply transversality in the independent current momenta to each homogeneous polynomial. A polynomial transverse in an independent argument vanishes when that argument is zero, by taking the first degree in that Ward identity. With a residual interaction slot all \(h\) arguments are independent and there must be at least \(h\) powers. For \(n=h\), take any \(h-1\) independent ports. Even degree then again requires at least \(h\) powers. This proves (7) and identifies all jets below six.

## Moving-center cut and split

The proof of (2) now uses a second induction on the number of vertices. Compute the cut in the boosted frame. Estimate the momenta of the cross photons by positivity as before, so each free shell integral costs at most \(C\lambda^2\). Select a spanning tree and hold the \(L\) non-tree momenta fixed. For each tree edge the component totals on one side of the tree determine its momentum to within a translate of \(W\) times a fixed ball. This follows by summing the vertex constraints on that side and subtracting the already fixed non-tree terms. In the original frame the allowed set is inside a ball of radius \(Ct\) about some four-vector \(p\). The shell measure obeys
\[
 \int_{|k-p|\le Ct}d\mu_0(k)\;\lesssim_C\;
 \frac{t^3}{|p|+t}\le C' t^2. \tag{9}
\]
For \(|p|\lesssim t\) integrate \(r\,dr\,d\omega\). Otherwise use the three-dimensional volume of the ball and the lower bound on photon energy whenever the intersection is nonempty. This estimate is Lorentz-transferred to the thin window by invariance of the measure. Each component delta costs \(|\det W|^{-1}=t^{-4}\), in four dimensions. Hence, in boosted components, the cut is bounded by
\[
 (\lambda^4)^{c_0}t^{-2(c_0-1)}(\lambda^2)^L
 = \lambda^4 R^{2(c_0-1)}\lambda^{2L} \tag{10}
\]
up to logarithms. Internal indices pair by the fixed metric in this same frame. This is uniform down to zero longitudinal fractions and requires no separation among the cross photons. Apply (6) with \(b_0\) fixed, using (8) for the smooth complement, and the polynomial restrictions just proved. This gives (2).

If \(L\ge1\), (10) gains \(\lambda^2\). For a tree, removal of any edge separates an odd number of exterior current ports on each side, by (5). Under the hypothesis of (3) each tree momentum is therefore bounded below in the original frame by a constant times \(cR\), also on translates by \(|u|\lesssim c\lambda\) in the boosted frame with sufficiently small implied constant, provided \(t\ll cR\). Replacing one \(t^2\) in (9) by \(O(t^3/(cR))\) gives a gain \(O(\lambda^2/c)\) after using one \(R^2\) in (10). If \(t\gtrsim cR\), that \(R^2\) is itself \(O(\lambda^2/c)\). In (6) take \(b_0\) a sufficiently small constant times \(c\) and \(D=6\). This proves (3).

For \(R\ge1\) one can allow a fixed polynomial loss in \(1+R\) in these estimates. On \(\lambda\) small the proof just given keeps those powers in (10), with \(w=\lambda^3/R^2\) and only an extra logarithm in the inner split. If \(\lambda\) is bounded below, \(t^{-1}\lesssim R\), so temperedness suffices. The same observation applies for a hard scale comparable to \(m\).

## Gain in the worst component

Here is a proof of (4) which permits arbitrary cancellations among plus momenta. Work for a fixed maximum number of vertices. In the splitting lemma choose \(D=6\). Choose \(0<\beta<1/2\) so small that \(6-\beta M_0\ge4+\beta\) for every required \(M_0\) up to this order. Write \(\delta=\lambda^\beta\).

If \(R\le\lambda^{1/2}\), the factor \(R^2\) from any nonempty tree in (10) already gives the gain in every component. For \(h\ge6\) there is no polynomial below six. Otherwise \(a=\lambda/R\le\lambda^{1/2}\). In this case, in the boosted frame, call a momentum small in the selected directions when its plus and transverse components are \(O(\delta\lambda)\). The minus component is only required to be \(O(\lambda)\). Tests of width \(W\) preserve this property. Suppose all residual interaction centers are small in the selected directions. This includes the interaction centers \(O(t)\) in the original frame.

Use the following simultaneous induction on the vertex count, in the boosted frame. Each of the following components is \(O_{\log}(\lambda^{4+\beta})\).

* All free current indices are minus, and either \(h\ge6\) or at least one current momentum is small in the selected directions.
* All but one are minus, and the remaining index is transverse with its current momentum small in the selected directions.

The polynomial jet has the needed bound. For \(h=2\), if one current has the small components, both do by conservation. With the small components set to zero all momenta are multiples of the same null vector \(e_-\), so the four momenta in the rank-two tensor require a zero inner product. For \(h=4\) choose the small current as an independent momentum and eliminate a different slot. Ward implies that its momentum occurs at least once in each monomial. More explicitly, retain the terms of positive degree in that variable in a covariant polynomial written using metric contractions. Such an expression exists by Lorentz invariance and parity. Terms of degree zero in that variable sum to zero by Ward. At zero small components, the marked momentum is a multiple of \(e_-\). Together with the three or four testing vectors \(e_-\) this leaves at least four parallel null factors. There are only three other momentum factors and possibly one transverse testing vector, orthogonal to \(e_-\). A complete pairing is zero. The polynomial therefore gains \(O(\delta)\) on the bounded rescaled set. This argument uses the full momentum of a current, including its injection. For \(h\ge6\) there is no \(P_4\).

For the cut, allow translations of the center by \(O(\lambda\delta)\) as needed in (6). A cycle already gives the gain. In a tree, a cross energy at least \(\delta^2R\) in the original frame gains at least the required power by (9), since
\[
 R^2\,\frac{t}{\delta^2R}=\frac{\lambda^2}{\delta^2}.
\]
Here \(t/R=a^2\le\lambda\ll\delta^2\). For the other case every cross energy is at most \(\delta^2R\). Positivity in the boosted frame, the null-shell equation, and the inverse boost then give
\[
 |k_{\rm boost}^+|\lesssim\delta^2\lambda,\qquad
 |k_{\rm boost}^\perp|\lesssim\delta\lambda .
\]
Every cut endpoint is consequently a current with small plus and transverse components. All remaining interaction centers still have this property.

In a nonzero index contraction each edge pairs a minus and a plus, or two transverse indices. Orient the former edges from the minus to the plus and contract the transverse edges in the combinatorial tree. Take a source in the resulting directed tree. Its uncontracted transverse subtree has no incoming plus. If it is a singleton, the corresponding block has only minus indices, except possibly the one exterior marked transverse index. It has at least one incident cut edge. If the subtree has at least two vertices, choose a leaf of it avoiding the possible exterior marked transverse index. This block has only one transverse index, on a cut edge, and otherwise only minus indices. Thus in every case one lower block has the inductive gain, and all others obey (2). This proves the claimed better cut bound. Apply (6) with \(b_0\) comparable to \(\delta\) and use the choice of \(\beta\) on the complement. This closes the induction.

Finally, in the original frame each lower minus index costs \(a^{-1}\), each transverse index costs one, and each lower plus index costs \(a\). Unless all indices are minus this gives at least one \(a\le\lambda^{1/2}\) relative to the worst bound. Together with the all-minus estimate this proves (4). As in (10), polynomial growth in \(R\ge1\) can be retained. The estimate makes no assertion of a gain in every component of a freely boosted tensor without the subset condition.

## Integral over the full common collinear tube

Consider a single connected numerical factor tested in all its injections, with a physical null-shell photon at each of the \(h\) current ports. The testing momenta before imposing the overall delta are
\[
 q_i=\sigma_i k_i+tQ_i\quad(i\le h),\qquad
 q_i=tQ_i\quad(i>h),\qquad k_i\in H_0,\quad \sigma_i=\pm1 .
\]
Take compact \(Q\)-support first. Allow arbitrary signs, all four polarizations and a bounded angular dependence, including at zero energy. Assume that the weights, including any required finite \(Q\)-test seminorm, are bounded in modulus by
\[
 C_N(1+\max |k_i|)^{-N}\prod_{i=1}^h (k_i^0+t)^{-1} \tag{11}
\]
for every \(N\). Ordinary packet legs are included by increasing the decay required at infinity. One may also attach an independent switched half-line source per leg with compact velocity support. Indeed, the Fourier transform of \(g(tx)j^\mu(f,p;x)\) on \(k\in H_0\) is a convolution with a one-dimensional boundary value in \(v\cdot(k-tQ)\), multiplied by a Schwartz factor in \(k-tQ\). For \(k^0\lesssim t\) extract \(t^{-1}\) and use a uniform test seminorm for the translated boundary value, with \(v^0\ge1\) and \(v=p/m\) compact. For \(k^0\gg t\), on \(|Q|\le c k^0/t\) with small \(c\), \(v\cdot k\gtrsim k^0\) gives the ordinary bound. On the complement, rapid decay of the source switching test absorbs the \(t^{-1}\) and any required large-\(k\) power. This proves (11) for such a source after its own independent integration. A finite signed measure of compact support is allowed. In (11) test uniformity is with respect to the microscopic \(Q\)'s. The two-point jet below has an additional symmetry requirement.

Partition the largest energy dyadically at \(R\). In the case \(R\lesssim t\), eliminate one \(Q\) by the total delta at cost \(t^{-4}\). The rest are independent relative momenta. Each weighted photon measure contributes \(O(t)\). By (7) the bound is \(O_{\log}(t^{h+d_h-4})\), positive for every \(h\ge2\). The vacuum term with its delta separately gives \(O_{\log}(t^2)\).

For \(R\gg t\), choose the axis along a largest photon. Restrict the integral to
\[
 k_i^-\le C t\quad\text{for every }i. \tag{12}
\]
All estimates are also valid with a bounded measurable restriction depending only on the physical photons in this tube. The on-shell equation implies (1). One \(Q\) is eliminated by the total delta, again at cost \(t^{-4}\), and the shell sum must have size \(O(t)\). Hence at least one additional photon has energy comparable to \(R\), in a ball of radius \(O(t)\) about a momentum fixed by the others. Cover by the finitely many choices of the two distinguished labels. The first has weighted measure \(O(R)\). The second has weighted measure \(O(t^3/R^2)\) by (9). Each of the other \(h-2\) photons has weighted measure \(O(t(1+\log(R/t)))\), since its angular area at radius \(r\) is \(O(\min(1,t/r))\). Multiplying (2) in the worst original component by these volumes and the total delta yields
\[
 O_{\log}\big(R^{1+h/2}t^{h/2-1}\big),\qquad h\ge4. \tag{13}
\]
Extra polynomial growth at large \(R\) is absorbed by (11). In particular the sum of these shells vanishes by a positive power. There is no lower bound on any longitudinal fraction.

For \(h=2\), (3) applies and gives the original-frame remainder \(O_{\log}(R^4t^2)\). The two weighted shell measures with the delta cost \(O((Rt)^{-1})\). This gives \(O_{\log}(R^3t)\). The polynomial \(P_4\) requires the same microscopic switching function at all labels, or a joint symmetric switching test in the \(Q_i\), and any other factors may depend on \(Q\) only via \(B_0=\sum Q_i\). With the signs opposite write the photons as \(p,p'=p+tB_0\), reversing \(B_0\) if required. Express the polynomial on the total hyperplane in terms of \(p\) and the \(tQ_i\). Its constant term vanishes. Lorentz covariance, parity and \(p^2=0\) restrict its linear term in \(t\) to
\[
 t\,p_\mu p_\nu \sum_i c_i(p\cdot Q_i).
\]
At fixed total \(B_0\), symmetry of the test replaces each \(Q_i\) by \(B_0/n\) in this linear integral. This follows by averaging over relabellings before using the delta. No positivity or evenness is required. Since \(p\cdot B_0=-tB_0^2/2\) on the two external shells, the tested polynomial is \(O(R^2t^2)\) before the final shell cost. The form is \(O(Rt)\) on the dyadic piece. This cancellation does not apply to a singular factor depending on the individual microscopic injections.

The same conclusions hold with diagonal Schwartz switching. Partition the normalized \(Q\)'s by symmetric smooth dyadic shells of common radius \(M\ge1\). On \(Q=MZ\) repeat the proof with \(u=Mt\) in place of \(t\). The physical tube remains within the enlarged tube. Use \((r+t)^{-1}\le M(r+u)^{-1}\), and keep all Jacobians and derivatives as fixed powers of \(M\). On \(u\lesssim1\) the rapid decay of the switching test absorbs these powers, including the power from replacing \(u\) by \(Mt\) in the result. For \(u\gtrsim1\), temperedness gives fixed polynomial losses in \(u,t^{-1}\) and the physical energies. Arbitrary decay in \(M\gtrsim t^{-1}\) and in (11) absorbs them. This proves the asserted tube result for the specified tests.

The region (12) includes the full active two-photon shell near removal of the switching, up to the same dyadic tails, by momentum conservation. For \(h\ge4\) it is a restriction. Neither a noncollinear collection of photons nor a product with an unestimated charged hard amplitude is covered merely by (13).


## A refinement with individually small photon energies

The next estimate is in the **original** frame. It keeps the size of each current port and isolates the contribution of a large relative-position shell. The small-port Ward projection and the use of a lab-frame dyadic decomposition arose in discussion with the obstruction investigator of this attempt. We prove them here, including how to keep a dependent interaction injection small. The proof uses (2), (3), (7) and the cut representation. It does not require (4).

Let
\[
 r_i=t+|z_i|,\quad x_i=r_i/R,\quad d=t/R,\quad
 X=\prod_{i\le h}\sqrt{x_i}.
\]
Use \(0<t\le R\le1\) and the following restrictions on the centers, with \(C\) fixed:
\[
 \begin{array}{ll}
 |z_i|\le CR,\quad |z_i^-|\le Ct,\quad
 |z_i^\perp|\le C\sqrt{r_it} & (i\le h),\\[2pt]
 |z_i|\le Ct & (i>h).
 \end{array} \tag{14}
\]
In particular the light-cone signs of the currents may differ. The individual aperture in (14) holds for actual null momenta with \(k_i^-\lesssim t\), shifted by \(O(t)\). It also holds for the cut endpoints generated below.

Choose any finite maximum order. There exists \(0<\gamma<1/2\), possibly decreasing with that order, such that the following bounds hold as tests in independent injections of width \(t\):
\[
\begin{array}{c|c|c}
 h & \text{bound on }T_h & \text{bound on }T_h-P_4\\ \hline
 2 & R^4 d X & R^6 d^2 X\\
 4 & R^4 X   & R^6 d^\gamma X\\
 h\ge6\ \mathrm{even} & R^h d^{\,2-h/2+\gamma}X &
 R^h d^{\,2-h/2+\gamma}X .
\end{array} \tag{15}
\]
Logarithms as above are allowed. In the middle column, the entries for \(h=2,4\) get an additional factor \(d^\gamma\) whenever at least one lower index is different from minus. If the kernel is multiplied in relative position \(y\) by any fixed smooth annulus test \(\vartheta(ty)\), then its Fourier transform evaluated at \(z\), with any \(j\) derivatives, has the following bounds up to logs:
\[
 t^{-j}X
 \begin{cases}
 R^6 d^{\,1+\gamma} & h=2,\\
 R^6 d^\gamma       & h=4,\\
 R^h d^{\,2-h/2+\gamma} & h\ge6.
 \end{cases} \tag{16}
\]
Bounded smooth families of annulus tests work with one finite seminorm. Derivatives here are in the reduced arguments before specializing the centers. For purely summability purposes the logarithm can be absorbed by a small power loss.

### Cut at one relative-position scale

Use induction in \(n\). Let \(0<\alpha<1/2\) be a common positive gain valid for the lower products. For the induction step disregard the gain except where there is a non-minus index. The two-port case can be initialized directly from (2) and (3) by taking the scale \(R'\) comparable to \(\max(r_1,r_2)\). Both \(r_i\) are comparable to \(R'\) by conservation and (14). If \(R'\gg t\), the two hard plus components are comparable in magnitude to \(R'\), by the transverse and minus restrictions. This gives the odd-subset condition at scale \(R'\). Otherwise use the isotropic estimates. The worst bound from (2) at that scale is \((R')^4(t/R')\), improved by a factor \(\sqrt{t/R'}\) for a non-minus index. The remainder from (3) is bounded by \((R')^6(t/R')^2\). These imply all the stated two-point entries since \(X\asymp R'/R\). Harmless fixed factors in the definition of \(R'\) may be incorporated in the aperture constants.

For a cut, each cross photon now has \(k^0\lesssim R\), \(k^-\lesssim t\), \(|k_\perp|\lesssim\sqrt{k^0t}\), by the sign of the complete cut and the total momenta. This holds also for signed ports, since \(k^-\) is nonnegative for each cross photon. A slot \(\mathcal L\) is turned into a current at \(q_i\pm k\). The two endpoint factors in the lower \(X\)'s therefore give at most a constant times \((k^0+t)/R\) jointly. The component-coordinate choice remains valid if the eliminated slot of a lower component has to be recentered by \(O(t)\) to impose its total constraint. All its \(r_i\)'s change by at most fixed factors.

For each tree edge the improved version of the shell bound, including these two endpoint factors, is
\[
 t^{-4}\int_{|k-p|\le Ct}
       \frac{k^0+t}{R}\,d\mu_0(k)
 \ \lesssim\ (Rt)^{-1}=R^{-2}d^{-1}. \tag{17}
\]
For each non-tree edge the allowed shell with its two bounded endpoint factors has measure \(O(Rt)=O(R^2d)\). At least one non-minus index occurs on a contracted pair. An arbitrary nonzero contraction therefore contributes an additional \(d^\alpha\). The original exterior factors give \(X\), even when some of the incoming or outgoing photon energies are arbitrarily small.

Using (5), the \(R\) and \(d\) powers combine to give for a connected cut
\[
 R^{\,h+4L+2b_2}d^{\,2-h/2+\alpha}X . \tag{18}
\]
Indeed the lower \(d\)-power before the edge integrations is \(2c_0-(h+2r)/2\), the tree edges subtract \(c_0-1\), and the non-tree edges add \(L\). In the \(R\)-power the lower blocks contribute \(h+2r+2b_2\), and the tree and non-tree edges respectively subtract \(2(c_0-1)\) and add \(2L\). For \(h=2,4\), \(h+4L+2b_2\ge6\) by (8). This proves the sizes in (16) with \(j=0\) and \(\alpha\) in place of \(\gamma\) for compact injection tests on \(C,A'\). For scales bounded away from \(\lambda=0\) and \(R\le1\) all estimates follow by temperedness, so the mass gap used in the cut is sufficient.

These compact-test estimates for \(C,A'\) also hold with a fixed Schwartz seminorm for Schwartz tests. To check this, partition the normalized argument into dyadic shells \(Q=MZ\), \(M\ge1\). For \(u=Mt\le R\), use (18) at scale \(u\). The factors \(x_i(u)=(|z_i|+u)/R\) increase by at most \(M\), and all other changes cost fixed powers of \(M\). For \(R<u\le1\), use the isotropic cut estimate \(O_{\log}(u^{\max(6,h)})\). The target is at least \(R^{\max(6,h)}d^{2+\alpha}\) since \(X\ge d^{h/2}\), and \(M\ge1/d\). The ratio is bounded by a fixed power of \(M\). For \(u>1\), use temperedness and \(M\ge t^{-1}\). In each case Schwartz decay absorbs all Jacobians, derivatives and fixed powers.

On the support of \(\vartheta(ty)\), use the homogeneous cone separator \(\Theta_0(y)\) on \(y\ne0\), smooth there and equal to one on the future cone and zero on the past cone. There is an exact identity in relative position,
\[
 \vartheta(ty)T_h
 =\vartheta(ty)\Theta_0(y)C-\vartheta(ty)A' .
\]
Here a kernel in relative position denotes the inverse Fourier transform of its reduced distribution. The resulting tests on \(C,A'\) have scale \(t\) and fixed Schwartz seminorms. Every derivative costs at most \(t^{-1}\) by extracting \(ty\) from the differentiated exponential. This proves (16). The same argument gives a direct estimate at width \(t\) for the high part \((1-\chi(ty))T_h\), where \(\chi\) is smooth and compactly supported and equals one near zero. In this use the original injection test supplies a Schwartz function of \(ty\). The product with \((1-\chi)\Theta_0\) is again Schwartz. This last observation avoids a sum over scales below the test width.

### Ward projection for the low part

First consider \(n>h\), and use an interaction slot to eliminate total momentum. All current momenta are then independent. Define \(K_v=\mathcal F[\chi(vy)T_h]\) and let \(E_i\) evaluate a smooth tensor at \(q_i=0\) in these coordinates. For \(P=P_4\) or \(P=0\), write \(F_v=K_v-P\). The low-pass map fixes every polynomial since \(\chi\) equals one near the origin. The exact Ward identity implies
\[
 q_i^\mu (F_v)_{\ldots\mu\ldots}
 = \text{a constant phase times }v\,
   \mathcal F[(\partial_{i,\mu}\chi)(vy)(T_h)_{\ldots\mu\ldots}]. \tag{19}
\]
Use coordinates dual to the independent momenta, with the obvious metric placements. This is just the commutator of multiplication by a momentum with the position cutoff. Differentiating (19) once in \(q_i^\nu\) and setting \(q_i=0\) recovers \((E_iF_v)_{\ldots\nu\ldots}\). Thus (16) controls every zero evaluation at scale \(v\), with the derivative cost canceled by \(v\). Further derivatives in other momenta cost \(v^{-1}\) each. This identity does not assume that the low-pass regularization commutes with Ward.

Use dyadic \(v\) from \(t\) to a last \(v_*\asymp R\), increasing the last fixed comparison constant so all \(r_i\le v_*\). Define
\[
 I_v=\{i\le h:r_i\le v\},\qquad
 \Pi_v=\prod_{i\in I_v}(1-E_i).
\]
One may keep these label sets fixed on the test \(z+tQ\), enlarging the constants in the aperture by the test support. Then
\[
 \Pi_tF_t=\Pi_{v_*}F_{v_*}+
 \sum_{v<v_*}
 \left[\Pi_v(F_v-F_{2v})+(\Pi_v-\Pi_{2v})F_{2v}\right]. \tag{20}
\]
The sum is over successive dyadic steps. The first difference is an annulus term. The second equals \(\Pi_v\) applied to a sum of evaluations, each involving at least one label in \(I_{2v}\setminus I_v\). Use (19) at such a label and leave the other evaluations in place. The endpoint \(F_t-\Pi_t F_t\) is also a sum of evaluations with the scale-\(t\) bound. If there are no such labels the evaluation difference is zero.

At each step the projection \(\Pi_v\) gains a factor \(\prod_{i\in I_v}(r_i/v)\), by integrating one derivative on the segment to zero in each projected argument. All these operations move the dependent interaction slot by \(O(v)\), since **only** labels with \(r_i\lesssim v\) are changed. At the finitely many last scales \(v\asymp R\) with \(v>R\), use (16) at outer scale \(v\), which changes only fixed constants. Thus the fully evaluated and interpolated centers satisfy (14) at scale \(v\), with the unchanged argument \(R\). At derivative points the corresponding current radii are bounded by constants times \(v\). Consequently
\[
 \prod_{i=1}^h\sqrt{\frac{|z_i|+v}{R}}\,
 \prod_{i\in I_v}\frac{r_i}{v}
 \ \lesssim\ X\prod_{i\in I_v}\sqrt{\frac{r_i}{v}}. \tag{21}
\]
This is why no loss in a small external energy is incurred when the relative-position shells are added. The last scale \(v_*\) is controlled by the isotropic derivative estimate after smoothing. In particular its projected bound is \(R^h\prod_i x_i\) for \(h\ge6\), and \(R^6\prod_i x_i\) for \(h=4\) with \(P=P_4\). To see the derivative estimate directly, differentiate the normalized smoothing test, costing \(v_*^{-1}\) per derivative, and use (7) and the isotropic remainder after \(P_4\). The same argument extends isotropic compact tests to Schwartz tests by dyadic enlargement.

For \(h\ge6\), \(2-h/2+\alpha<0\). Apply (16), (20) and (21), with \(P=0\), and sum the geometric series, including the high part already estimated. This gives the \(h\ge6\) entry of (15) with \(\alpha\). For \(h=4\) use \(P=P_4\). Write \(x_*=\min(1,\min_i x_i)\). The \(v\)-sum of \((v/R)^\alpha\prod_{i\in I_v}\sqrt{r_i/v}\) is \(O(x_*^\alpha)\), as one sees by splitting at \(v=Rx_*\) and using one square-root factor above it. The last scale and high part satisfy the same bound. We have therefore obtained
\[
 (T_4-P_4)(z+tQ)=O_{\log}(R^6 X x_*^\alpha). \tag{22}
\]

### Closing the four-port induction

Choose a small \(\varepsilon>0\). In (22), \(x_*\le d^\varepsilon\) already gives a gain \(d^{\varepsilon\alpha}\). If \(x_*>d^\varepsilon\), each current has plus magnitude at least \(c_1 R d^\varepsilon\) for \(d\) sufficiently small. Indeed its minus and transverse components are \(O(t)\) and \(O(\sqrt{r_it})\). Every odd subset has one or three of the four labels, so conservation and the \(O(t)\) interaction momenta give the condition of (3) with \(c=c_2d^\varepsilon\). Undoing the boost in (3) gives
\[
 |T_4-P_4|_{\rm tested}\lesssim_{\log}
 R^6 d\,d^{-M_1\varepsilon}
\]
for some fixed \(M_1\). Here \(X\ge d^{2\varepsilon}\), so a sufficiently small \(\varepsilon\) gives the required positive power multiplying \(R^6X\). For \(d\) bounded away from zero use (22) directly.

The polynomial obeys \(|P_4|\lesssim R^4\prod_i x_i\) by Ward in all four independent momenta. In non-minus components one also has \(|P_4|\lesssim R^4\sqrt d\) by the boost, since its boosted momenta are \(O(\lambda)\) and it has degree four. The geometric mean gives \(|P_4|\lesssim R^4 Xd^{1/4}\) in these components. This proves the remaining entries of (15) for \(n>h\).

When \(n=h\) there are no cross photons in the two-factor cuts. The massive cross terms vanish in an isotropic neighborhood of zero, hence \(T_h\) is smooth there by (6). When all momenta are small in the original frame, choose a largest port as dependent. Apply the fundamental theorem of calculus in every independent port, using the vanishing at that port's zero from Ward. This gives a factor of each independent momentum. The resulting coefficients for \(h\ge6\) vanish to order at least one at the origin by (7), and for \(h=4\) after removal of \(P_4\) to order at least three. This gives \(R^h\prod x_i\) and \(R^6\prod x_i\), respectively, with a fixed-small-support qualification if all current radii are much less than \(R\). To justify the last factor precisely, for a physical argument in the test let \(r_{\max}=\max_i(|z_i|+t)\). The remaining powers are at most \(C r_{\max}\) or \(C r_{\max}^3\), respectively, and \(r_{\max}\lesssim R\). Take the dependent label at a maximal \(r_i\). The same reasoning gives \(R^4\prod x_i\) for \(P_4\). Thus (22), the four-port closure using (3), and the \(h\ge6\) bound follow for these pure-current terms. The two-port case was already established.

For completeness, working first at sufficiently small \(R\) causes no restriction on these lab-frame estimates. To make a larger \(R\) small, take a boost with plus scaling \(b=R_0/R\le1\) and minus scaling \(b^{-1}\), \(R_0\) a sufficiently small fixed constant. The center obeys (14) at \(R_0\) and \(t'=t/b\) up to fixed constants if \(t'\le R_0\). In the transverse bound use \(|z_i|' +t'\gtrsim b r_i\), hence \(r_i' t'\gtrsim r_i t\). The transformed test of width \(t\) has widths between \(b^2t'\) and \(t'\), so converting it to a test at \(t'\) costs only fixed powers of \(1/b\) in finite seminorms. All \(x_i\)'s and \(d\) change by at most such powers, and the tensor boost is diagonal in null indices. If \(t'>R_0\), one has \(t^{-1}\lesssim 1+R\) and temperedness suffices. For (16) at large scales one may instead use directly (18) and the same polynomial losses on the lower kernels. The aperture constants can increase a finite number of times at each fixed order, since the induction can take an arbitrarily small starting \(R_0\) for each prescribed aperture and test support. For noncompact normalized tests use the dyadic enlargement already described.

Taking a common smaller positive \(\gamma\) after each finite step closes the induction. In particular a purely geometric power count of a massless propagator graph was not needed. All cut components in the proof are complete lower connected distributions, and the high part is obtained by causal factorization with a smooth multiplier outside the total diagonal.
