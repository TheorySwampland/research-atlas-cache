# A native four-terminal meeting on a long excursion

For four deterministic sources with all separations of order \(n\), the probability that the two native backbones share a bond in a prescribed distant cube of radius \(\ell\) is \((1+\ell)^3 n^{-3+o(1)}\) on the square-marginal branch. The [pointwise result (X3)–(X5)](#four-deterministic-sources-and-an-arbitrary-target-direction) also allows unequal source scales. The following fixed-profile proof gives an independent route when the target is axial.

Take the square-marginal branch and the uniform directional two-point and cold-side length estimates in [the thermal comparison](thermally-filled-backbone.md). Fix distinct red sources \(a,v\) on the cubic lattice, with \(1\le t=|a-v|_\infty\le n/4\). Center a target cube \(S=Q_{\lfloor m/20\rfloor}(a+n\nu)\) along a chosen signed coordinate axis \(\nu\), for \(m_0\le m\le n/100\). Put the **blue** source pair at scale \(m\) around this target, using the enlarged red profiles of [(Y2)](macroscopic-loop-relay.md), translated to \(a+n\nu\). Both blue endpoints are clear of \(S\) by a fixed multiple of \(m\), are mutually separated on that scale, and stay at distance comparable to \(n\) from both red sources. Choose \(m_0\) as a fixed sufficiently large lattice constant. The two currents and the priority laws are independent. Every admissible predetermined red priority order works; the blue priority law is that of (Y2).

For their native backbones write \(M=\{\Gamma_r\cap\Gamma_b\cap S\ne\varnothing\}\), and let \(J\) denote full four-source joining. At **all** such scales,
\[
 P(M)\ \le\ P(J),\qquad
 P(M)=\frac{m^{3/2} n^{-3+o(1)}}{G(a,v)},\qquad
 P(J)=\frac{m^{3/2} n^{-3+o(1)}}{G(a,v)} .                          \tag{X1}
\]
The \(o(1)\) is in \(n\); equality specifies the logarithmic exponent. For \(t=n^{\alpha+o(1)},m=n^{\delta+o(1)}\) this exponent is \(-3+3(\alpha+\delta)/2\). A red bridge with preassigned endpoints has to travel distance of order \(n\), meet a second *native* source backbone in the prescribed cube, and come back to \(v\). Both backbones belong to the original two currents and keep their original partners. There is no vacuum comparison in (X1).

## Counting the actual shared sites

The [thermal estimate leading to (A11)](energy-native-excursion.md) gives
\[
       \sum_{x\in S}P^{a,v}(x\in\Gamma_r)
                 \ge m^3 n^{-3-o(1)} /G(a,v).
\]
For clarity the same estimate holds up to \(t=n/4\): in the Gram triangle proof the distances of \(a,a'\) and \(v\) to each remote energy bond are all between fixed positive multiples of \(n\). The \(n^{o(1)}\) comparison of the three magnetic weights applies on this whole range; the local replacement at \(a\) has fixed radius, with the two-root version for bounded \(t\). The target cube has a fixed positive fraction of radius \(m\). The proof applies to that smaller cube with its constants unchanged up to fixed factors.

By (Y2) in the translated blue experiment, uniformly on \(S\), its one-visit probability is at least \(m^{-3/2-o(1)}\) (absorb bounded \(m\ge m_0\) into constants). Let \(N=|\Gamma_r\cap\Gamma_b\cap S|\). Independence yields
\[
                  EN\ge m^{3/2}n^{-3-o(1)}/G(a,v).
\]
In the red two-visit chain for \(x,x'\in S\), the two outer legs cost at most \(q(\lfloor cn\rfloor)^2/G(a,v)\). The blue two-visit bound is at most \(m^{-3/2+o(1)}g(x-x')\) from (Y2). Each chain includes its internal magnetic leg \(g(x-x')\), so
\[
 EN^2\le C |S| \,\frac{q(\lfloor cn\rfloor)^2}{G(a,v)}
                   m^{-3/2+o(1)}(1+B_{Cm})
       \le \frac{m^{3/2}n^{-3+o(1)}}{G(a,v)}.                        \tag{X2}
\]
Cauchy–Schwarz proves the lower estimate in (X1). It also shows that, conditional on red reaching \(S\), the native blue path meets it there with probability at least \(n^{-o(1)}\), using the matching red hitting upper from the proof of (A11). This condition selects only a red visit, so the blue pair still has its original law.

## Comparison with the entire four-spin deficit

For blue endpoints \(b,d\), ordinary switching gives
\[
 2G(a,v)G(b,d) P^{av,bd}(J)
 =-U_4(a,v,b,d)
 =G(a,b)G(v,d)+G(a,d)G(v,b)
             -\operatorname{Cov}(\sigma_a\sigma_v,\sigma_b\sigma_d).
\]
Ferromagnetic positivity bounds the right side by the two displayed crossed products. On the four supports they are \(n^{-3+o(1)}\), uniformly. Integrate against the two fixed blue profiles, whose product mass is \(O(m^6)\) and whose magnetic pair normalizer is \(m^{6-3/2+o(1)}\). This gives the upper estimate for \(J\) in (X1) and hence also for \(M\). In particular the ratio \(P(M)/P(J)\) is at least \(n^{-o(1)}\). The marked native event in a prescribed remote window retains the power of the full physical four-point deficit, even for two source separations that are different powers of the distance between them.

Equivalently, upon integrating over the blue profiles, the negative cumulant divided by the sum of the two crossed Wick products lies between \(n^{-o(1)}\) and one. At \(m,t\) fixed small fractions of \(n\), (X1) gives a subpower lower probability. At smaller \(m,t\) the original uncrossed Wick product \(G(a,v)G(b,d)\) is larger by a power. The estimate still allows a vanishing Binder deficit for a fixed macroscopic probe. The red return here is prescribed by its two source endpoints. For a return in the *interior* of a macroscopic source path the [conditional continuation factor (SR3)](source-rooted-return.md) still has to be paid.

## Four deterministic sources and an arbitrary target direction

There is a pointwise version with **no source averaging**. In particular, for any four fixed sites at pairwise distances comparable to \(n\), any cube \(S=Q_\ell(z)\) of radius \(1\le\ell\le c n\) at distance comparable to \(n\) from each of them, and any two prescribed backbone priority orders,
\[
 P^{av,bd}(\Gamma_r\cap\Gamma_b\cap S\ne\varnothing)
               =\ell^3 n^{-3+o(1)},\qquad
             -U_4(a,v,b,d)=n^{-3+o(1)}.                              \tag{X3}
\]
The first statement also holds for \(\ell=0\) with the factor \(\ell^3\) replaced by one. The second follows by choosing \(\ell\) a small fixed multiple of \(n\). All assertions here are on the square-marginal branch. Along any fixed nondegenerate rescaled geometry the estimates allow logarithmic or other subpower decay of the normalized deficit.

Here is the pointwise input and the form of the estimate for unequal source scales. For a fixed source pair \(a_i,v_i\) write
\[
 H_i(x)=\frac{G(a_i,x)G(v_i,x)}{G(a_i,v_i)},\qquad
 H_i^+(S)=\frac{\sup_{x\in S}G(a_i,x)\,\sup_{x\in S}G(v_i,x)}{G(a_i,v_i)} .
\]
The [thermal Gram and diagonal-reflection bound](energy-native-excursion.md) gives
\(P_i(x\in\Gamma_i)\ge c H_i(x) k_i(x)\), where
\[
 k_i(x)=\max_{u\in\{a_i,v_i\}}
       \frac{K(|u-x|_1 e_1)}{G(u,x)^2},\qquad
 K(z)=\operatorname{Cov}(\mathcal E_0,\mathcal E_z).
\]
The point \(x\) stays outside a fixed lattice neighborhood of the sources. For example, for the term with \(u=a_i\), sum the bond response at \(x\) over the root star at \(a_i\). The thermal Gram triangle, the fixed-cost shift of the magnetic endpoint, and single-step comparability give a response of the \(a_i,v_i\) pair at least \(c[G(x,v_i)/G(x,a_i)]K(x-a_i)\). Diagonal MMS applied to the two energy stars bounds \(K(x-a_i)\) below by its axial value at the \(\ell^1\) distance. Apply the single-bond derivative bound (A2). For bounded pair separation the two-root completion gives the same comparison since the two magnetic legs are within a fixed factor. The opposite one-visit bound \(P_i(x\in\Gamma_i)\le C H_i(x)\) is the ordinary magnetic chain bound.

For \(N=|\Gamma_1\cap\Gamma_2\cap S|\), independence, the two-visit chain and its single internal bubble give the following branch-free inequality:
\[
 P(N>0)\ \ge\
 \frac{c\,[\sum_{x\in S}H_1(x)H_2(x)k_1(x)k_2(x)]^2}
 {|S|\,H_1^+(S)H_2^+(S)\,[1+B_{C(1+\ell)}]} .                     \tag{X4}
\]
Specifically the sum in the numerator bounds \(EN\) from below up to a constant, and the denominator bounds \(EN^2\) from above up to a constant. An upper bound for \(P(N>0)\) is \(C\sum_{x\in S}H_1(x)H_2(x)\). All four endpoints at distances comparable to \(n\) from one another and from \(S\) give \(H_i(x),H_i^+(S)=n^{-3/2+o(1)}\) and \(k_i(x)\ge n^{-o(1)}\) by [the critical axial energy estimate][AXIAL]; the bubble contributes at most \(n^{o(1)}\). This proves (X3) including its one-site limit. The switching identity of the previous section gives the cumulant exponent using \(P(J)\ge P(N>0)\) and \(\ell\asymp n\).

The same exponent in (X3) holds if the two native backbones must **traverse the very same bond**. At each site \(x\) in a cube shrunk by one lattice step prescribe the bond \(h_x=\{x,x+e_1\}\). Both one-bond lower probabilities in (A13) are \(n^{-3/2-o(1)}\). The second moment of the number of jointly traversed bonds is bounded by the same site-visit sum used in (X4). This proves the lower bound with unchanged exponent, and each common bond entails a common site. For one specified bond use independence directly. Thus the two-source pairing and orientations of the marked physical edges can be fixed before the currents are drawn.

More generally keep the red geometry of (X1), with each red source at distance comparable to \(n\) from \(S\). The blue endpoints can now be any two *fixed* sites separated by order \(m\) at distance comparable to \(m\) from \(S\), provided both stay at distance comparable to \(n\) from each red endpoint and \(|S|\asymp m^3\). The displacement of the target need not be axial. For bounded \(m\) take a fixed cube with the clearance required by the one-visit lower bound. Then \(H_1\asymp n^{-3+o(1)}/G(a,v)\) in the exponent sense and \(H_2=m^{-3/2+o(1)}\); (X4) gives precisely (X1). Equivalently
\[
 G(a,v)G(b,d) P^{av,bd}(M)=n^{-3+o(1)},\qquad
 -U_4(a,v,b,d)=n^{-3+o(1)}.                                        \tag{X5}
\]
This identifies a physical, spatially localized native meeting retaining the exponent of both crossed Wick products even when each original pair is much shorter than its distance from the other. A strictly positive fraction of the *uncrossed* Wick product on a macroscopic sequence is still required for the non-Gaussian conclusion.

[AXIAL]: https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/critical-energy-correlation.md
