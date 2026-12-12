# Removal of the switching

We use the scheme of [scheme.md](scheme.md). All references to estimates below concern individual coefficients and fixed particle counts. The symbols \(t=R^{-1}\), \(g_R(x)=g(x/R)\) are used, with \(R\to\infty\). We use the [uniform-domain realization](domain.md), the [packet estimates](position.md) and the [timelike comparison](timelike.md). They are part of the argument. None of the existence, profile or BRST conclusions is taken as a premise.

Write \(D_\pm(g_R)=S_{\rm out/in}^{\rm as}(\eta,g_R)\), \(U(g_R)=R(\eta,g_R)\) for the sector operator, and
\[
 M_0(g_R)=D_+(g_R)S^T(g_R)D_-(g_R),\qquad
 M(g_R)=U(g_R)M_0(g_R)U(g_R)^{-1}.
\]
The symbol \(R\) without arguments denotes only the length. All the kernels preserve electric charge, so contributions between distinct charges vanish. We can fix the charge sector in each pairing. In a sector the reference measure is an ordinary compact signed measure of finite total variation. In particular its photon field has a scalar commutator with any photon field. The finite-cutoff packet identities at each fixed order suffice without taking an inverse of a limiting series.

## Switch variation

For a bounded family of real Schwartz \(g,h\), \(g(0)=1,\ h(0)=0\), put \(h_R(x)=h(x/R)\). We will prove, for every fixed pair of packets,
\[
 \left|(\Psi\mid [e^n]\delta_{h_R} M(g_R)\Psi')\right|
       \ \le\ C R^{-\gamma},\qquad \gamma>0.                         \tag{V1}
\]
The constant is uniform for the indicated family. The exponent and the required seminorms can depend on \(n\) and the particle counts. Differentiation means extracting the coefficient linear in a switch variation, including its occurrence in the modifiers. The derivative of \(M\) is
\[
 \delta M=U\{\delta M_0+[U^{-1}\delta U,M_0]\}U^{-1},
 \qquad [U^{-1}\delta U,M_0]=-ie[A_c(h_R),M_0],                     \tag{V2}
\]
where \(A_c(a)\) is the prescribed incoming sector current coupled to the photon at switch \(a\). The scalar of degree two in \(U^{-1}\delta U\) is a function of charge and commutes with \(M_0\). This step cannot be replaced by discarding the whole sector variation.

All unvaried modifiers may be applied to the outer packets. By [position (P1)](position.md#bounds-to-prove) the result has the indicated Euler and angular bounds with at most logarithmic losses, with massive inverse-gap factors absorbed by (D3). At a timelike mark it suffices to use the variation of \(M_0\) as established in (T4)–(T6), retaining \(U,U^{-1}\) on these packets. We give the remaining details of the decomposition and then prove cancellation of the second term of (V2).

### Small-radius and exterior parts

First truncate all switches smoothly at \(|x|\lesssim R A\) for a small power \(A=R^a\). Use a cutoff equal to one up to \(R A/2\). The original fixed-order finite-product estimates allow arbitrary rapid errors by Schwartz decay, since the tails and their needed derivatives are \(O(A^{-N})\) in each prescribed scaled seminorm. This step may be taken separately at each \(R\), after variation of the original series. No derivative of a moving truncation is required. Similarly use the massive packet and energy truncations of the position proof. They can be made after the fixed cutoff modifiers have acted on the packets. Massive momenta are unchanged by the modifiers. All estimates at this step require only finitely many polynomial losses.

Choose a small \(c>0\). Write \(h_R\) as a part supported at \(|x|\le 2R^{1-c}\) and its complement by a smooth radial cutoff. The first part is \(R^{-c}h_{0,R}(x/L)\), \(L=R^{1-c}\), with \(h_{0,R}\) bounded in the compact smooth tests. This follows by Taylor's formula at zero. Its microscopic insertion costs \(R^{-c}\) times (P7) with arbitrarily small losses. Indeed on any cell meeting it the derivative scale \(1/L\) is bounded by a constant times the inverse of the cell radius, and in the core the crude estimates suffice. Its contribution to every differentiated modifier also gains \(R^{-c}\) up to logarithms. For the linear fields this follows by using (D4) with scale \(1/L\) in the first bound, since \((r+1/L)^{-1}\le w_R(r)\). No normalization of the varied switching function is used for that bound.

For the mixed quadratic term the two switches can have different scales \(L\) and \(R\). In (D2) put \(h_1=L'/L,\ h_2=L'/R\) at proper-time scale \(L'\). The root proof of (D2) bounds the two switches and their differentiated products uniformly with the same massive polynomial losses. Each argument is evaluated at a vector of length at least an inverse polynomial at a root. For \(L'\ge R\) the root contribution gains arbitrary decay in \(L'/R\). In the complementary tail \(h_j\le L'=1/d\), so the same fixed-cone estimate gives \(O_*(d^j)\) for arbitrary \(j\). Integration in \(dL'/L'\) therefore costs at most \(O_*(1+\log R)\) before the factor \(R^{-c}\). The same estimate holds for differentiated products by the proof of (D1). Weyl products cost at most finite powers of logarithms from integrating two (P1) weights. These estimates apply to the small-radius part of both terms in (V2).

For the complementary mark split the position support by smooth depth cutoffs, into the two timelike regions and the exterior in [position.md](position.md#choice-of-scales). Choose the transition between depth fractions \(\tau/2\) and \(\tau\), \(\tau\) a small fixed multiple of \(A^{-10}\). The sign of \(x^0\) on the timelike supports specifies the side. Smoothness on the axis can be obtained with cutoffs of \((x^0)^2/|x|^2\), followed by a sign split away from \(x^0=0\). Their derivatives in rescaled coordinates cost only fixed powers of \(A\) per derivative on each annulus. On the exterior part, the varied microscopic contribution to (V2) is small by the exterior estimate because the variation sums **all** \(n\) placements of \(h_R\) in the microscopic coefficient of order \(n\), so the position test is symmetric. The exterior mark on a modifier is rapidly small by the massive velocity margin. In fact on the retained momenta and on the compact sector support, if \(x=z+\tau' v\) with either half-line sign at this exterior point then \(|z|\gtrsim_m A^{-2}|x|\). The fixed-cutoff estimates on the profile tails apply also to the mixed Coulomb term. The same argument excludes the sector mark there. The two timelike parts of \(\delta M_0\) are controlled by (T4)–(T6). We have proved the required smallness of the first term of (V2).

### Sector commutator

It remains to treat \(C=A_c(h)\) for a remote incoming timelike mark \(h\) from this decomposition. A future mark is rapidly small. Since the reference velocities have compact support, the pulse \(C\) has shell coefficients bounded by \(R\) times a rapidly decreasing function of \(Rr\), with the \(R^{O(c+a)}\) losses of the scaled test family. This follows from the timelike shell calculation in [the comparison with the given profile](timelike.md#returning-to-the-given-half-line-profile). At fixed charge put
\[
 b_\mu(x)=[C,A_\mu(x)].
\]
This is a smooth scalar function, with
\[
 |\partial_x^j b_\mu(x)|\le C_j R^{-1-j+C_j'(c+a)}.               \tag{V3}
\]
Here \(C'_j\) can be taken to grow at most linearly in \(j+1\) by using just the \(j\)-th shell moment and a fixed number of extra integrable powers. Indeed the measure has degree two and each derivative inserts one momentum. No spacetime decay of \(b_\mu\) is required in (V3). Charge conservation and A.5 give
\[
 [C,S^T(g_R)]=
 ie\sum_{l\ge0}\frac{(ie)^l}{l!}\int d^4x\prod_{j=1}^l d^4x_j\
 g_R(x)b_\mu(x)\prod_{j=1}^l g_R(x_j)\,
 T(J^\mu(x),\mathcal L(x_1),\ldots,\mathcal L(x_l)).
 \tag{V4}
\]
In commuting through the complementary normal product, each untouched free photon removed from a vertex leaves the current at that vertex. The factor \(b\) is the actual commutator, including its complex scalar and index sign.

Choose \(c_1>0\) small and \(c\) much smaller. Divide \(g_R b\) at \(|x|\asymp R^{1-c_1}\), and on the outside make the same depth partition as above. By the soft-mark estimate of [position.md](position.md#a-soft-external-mark) the small-radius and nontimelike contributions to (V4) vanish by a positive power. In this application use the wave representation at the start of that proof, with \(f(Y)=R g_R(RY)b(RY)\) and the indicated cutoffs. The small-radius cutoff varies only on a transition annulus of comparable scale. Its scaled derivatives on the cells meeting its transition are bounded. The additional seminorm losses from (V3) can be made smaller than the gain by taking \(a,c\) sufficiently small. The angular cutoff at depth \(\tau\) costs only fixed powers of \(A\). Equivalently keep the two shell waves of \(C\) in the initial commutator until the same estimate is used.

Let \(b_{s,\mu}^g(x)=\chi_s(x)g_R(x)b_\mu(x)\) be the two remaining marks, with \(\chi_s\) the outer timelike partition functions at this second radius. Denote by \(I_s\) the massive multiplier
\[
              I_s=\int d^4x\,g_R(x) J_s^\mu(\eta;x)b_\mu(x).
 \tag{V5}
\]
We claim that (V4), inside the given pairings, is
\[
                 ie I_+ S^T(g_R)+ie S^T(g_R) I_-+
                       O(R^{-\gamma_1}).                        \tag{V6}
\]

To verify this, use (T4) with a source insertion \(J^\mu b_{s,\mu}^g\) in place of \(\mathcal L h\). A.4 gives the same relative product with the distinguished slot and the other slots still \(\mathcal L\), by taking the coefficient linear in the new source. The construction permits a complex mark by linearity. In (T2) that slot is an unpaired current with smooth coefficient of size \(R^{-1}\) in rescaled tests, allowing \(R^{O(c_1+c+a)}\) losses. More explicitly the marked charged component has one extra factor \(R\) in (L2), paid by this coefficient. Its leading (L4) has one extra \(iqw_i^\mu\) integrated along the chosen ray, with no pairing involving this current. A component of purely neutral type still gains its two powers relative to the same one-cost-per-port count. Conservation at each cell in the proof of (T2) is unchanged, since the rescaled source is just a smooth test. Summing placements and the labelled exponential factors thus multiplies \(G(f)\) by
\[
               ie \sum_i q_i\int du\,w_i^\mu b_{s,\mu}^g(w_i u).
\]
This multiplier commutes with \(G(f)\). The inverse in the relative product cancels \(G(f)\), giving the multiplier on the left in the future and on the right in the past. This derivation does not require an external constant classical field limit.

Replacing the last integral by the smeared half-line expression with \(b_{s}^g\) costs \(O(R^{-1+C(c_1+c+a)})\) by translation of the test, Taylor's formula with its first derivatives, and the rapidly decreasing profile. The wrong half is negligible. The part of (V5) omitted by the timelike cutoff is negligible by the same margin argument, and the part at coordinate time \(O(R^{1-c_1})\) is \(O(R^{-c_1+C(c+a)})\) by (V3) and the length of the line there. More precisely, when a fixed number of massive derivatives is needed, move them to the test along \(w_i u+z\), pairing each time factor with a bounded derivative at its scale, including the short radial transition. On the uncut small region use (V3) at scale \(R\). The exterior transitions are again off the retained rays and hence negligible on the translated profile except for large \(|z|\). These estimates are in multiplier seminorms on the retained packets, so the general bound applies. This proves (V6).

Finally \( [C,D_s(g_R)]=-ie\,I_s D_s(g_R)\), since the Coulomb scalar and massive densities commute with \(C\) and the first commutator with the photon exponent is a multiplier. Thus (V6) cancels **both** modifier commutators in \([C,M_0(g_R)]\). Sector atoms coinciding with physical velocities impose no lower separation in this calculation. Only the physical Wick-ordered Coulomb factors needed such control. This proves the second part of (V2).

### Order of the estimates

For (V1) one can fix the exponents in this order. The line exponent in (L3), the finite neutral norm exponents, and the other counts are fixed by the order alone. For the comparison at a timelike mark take a receiving loss \(\kappa<\min(1,\min_{1\le j\le n}\alpha_j)/8\) in the general bound for \(n\ge1\), so the required packet seminorms are fixed. The case \(n=0\) is constant. Use separate receiving and generating localizations with the support margin at the end of [the comparison proof](timelike.md#quantitative-passage-through-products). Take the shape exponents of (T2) small enough for those finite seminorms, and choose \(c_1\) sufficiently small for that comparison. Take the auxiliary losses in the soft-mark estimate small compared with \(c_1\). In (V3) take \(c\) small enough for those estimates, the timelike comparison with switch \(h\), and the exterior estimate. For the small-radius part of \(h_R\) use the general estimate separately with loss below \(c/2\). This latter estimate does not need to be used on a packet manufactured by (T2). Similarly, after replacing the smooth multiplier by (V5) the short omitted length estimate uses just the general bound on fixed packets with modifiers. Its massive derivatives on the retained velocities cost \(R^{C_j(c+a)}\) times the length gain, so include those finite required orders in the choice of \(c\). Take \(a\) sufficiently small for every use, with all momentum and support cutoffs removable by the rapid tails. In the proof with a very soft classical source, derivatives beyond those used for the main estimates may be needed for rapid terms. Their additional per-derivative exponents are bounded by a fixed multiple of \(c+a\) in (V3), and the rescaled depth and radius derivatives in the cells have the bounds in the position proof. Their per-derivative losses can be made small with the same choice of main exponents for every repetition. This gives a single positive minimum power for the finite sum in (V1). None of these analytical cutoffs or choices is a parameter of the scheme.

## Limit and switching independence

For fixed \(g\), applying \(R\,d/dR\) to \(M(g_R)\) gives \(\delta_{h_R}M(g_R)\) with \(h(y)=-y\cdot\partial g(y)\), using the ordinary Euler vector field. The derivative exists by the finite-cutoff testing argument. This \(h\) vanishes at zero. Integrating (V1) with \(dR/R\) proves a Cauchy estimate \(C R^{-\gamma}/\gamma\) from radius \(R\) to any larger radius. For two switches join them by the straight segment in their real affine Schwartz space. The derivative on the segment uses the difference of the two switches as \(h\), again zero at zero. The estimates are uniform on this bounded segment, so the difference tends to zero. Together with the finite-cutoff result this gives (1). The forms are sesquilinear by taking limits at fixed arguments.

## Profile covariance

Use the actual finite-cutoff bracket identity from the statement. Apply the left bracket by the Krein adjoint to the first packet, and the right bracket to the second. Both then have the profile order \((\eta,\eta')\) in the notation of (2). The estimates [domain (D1), (D4), (D5)](domain.md#quantitative-convergence-of-the-relative-modifier) identify the fixed limit packet as the corresponding coefficient of \(V_s(\eta,\eta')\). In this application one can sharpen the error estimate in the particular norms used here. The photon difference in (D4) has \(\zeta=1\), so its error is bounded in all the required massive, angular and Euler derivatives by
\[
                  C\langle P\rangle^M \langle r\rangle^{-N}
                              \, t\, w_R(r).
\]
In a creation term this is \(t\) times the permitted weight. In an annihilation term use \(d\mu_0\) against two weights with rapid decay, costing at most a logarithm. The scalar errors are \(O(t(1+\log R))\) in massive multiplier estimates, with the inverse separations absorbed by (D3). The error retains the massive zero neighborhood. The other relative factors and the unvaried cutoff modifiers preserve the packet bounds up to finite powers of logarithms by the same reasoning. Telescoping any fixed coefficient therefore gives an error \(O(t(1+\log R)^M)\) times (P1) in the needed seminorms. Tails away from the truncated region are treated with their arbitrary moments. The general bound in [position.md](position.md) with loss less than 1, applied to the unmodified middle \(S^T\), shows that these moving errors tend to zero inside the complete pairing. The remaining arguments are the fixed vectors in (0). Taking the limit by (1) proves exactly
\[
 B^{[n]}_{\eta'}(\Psi,\Psi')=
 \sum_{i+j+l=n}
 B^{[j]}_\eta\!\left([e^i]V_{\rm out}(\eta,\eta')\Psi,\,
                     [e^l]V_{\rm in}(\eta,\eta')\Psi'\right).
\]
No continuity or evaluation of a limiting form at a moving or enlarged-domain argument has been assumed.

## BRST compatibility

For the switching remainder we check the signs in the actual conventions. See also the earlier QED unit `qed-modified-scattering-adiabatic-limit-2/work/brst.md` for this algebraic reduction. Put \(Q_B=Q_{\rm BRST}\). The CCR give \([Q_B,A_\mu]=i\partial_\mu c\), and the even massive operators commute with \(Q_B\). Commuting through A.5 and then using A.10 on the neutral interaction entries gives
\[
 [Q_B,S^T(g_R)]= e\sum_{l\ge0}\frac{(ie)^l}{l!}
 \int d^4x\prod_j d^4x_j\,(\partial_\mu g_R)(x)c(x)
      \prod_jg_R(x_j)\,
 T(J^\mu(x),\mathcal L(x_1),\ldots,\mathcal L(x_l)).
 \tag{V7}
\]
Indeed the derivative on the ghost is integrated by parts, and the current divergence in the remaining product is zero. There is no contraction of the ghost with an interaction. The identity holds as matrix elements of the given finite Wick formulas by the same Schwartz testing as in (0)–(1).

Write \(L=U D_+\), \(P=D_- U^{-1}\), both at \(g_R\). In their linear exponents the combined currents are
\[
               K_+=J_{\rm out}+\underline J,\qquad
               K_-=J_{\rm in}-\underline J.
\]
They have zero divergence. The two ordinary half-line divergences are \(Q\eta\) and \(-Q\eta\), and the sector one is \(-Q\eta\) by the total masses of the measures. Thus the compact endpoint terms cancel **before** taking any limit. The BRST commutator of a linear exponent uses a ghost and massive densities, and commutes with the remaining dressing exponents. It follows that
\[
  [Q_B,L]=-e L\int d^4x\,(\partial_\mu g_R)K_+^\mu c,\qquad
  [Q_B,P]=-e\left(\int d^4x\,(\partial_\mu g_R)K_-^\mu c\right)P .
\]
In (V7) the active ghost wave in the finite pairing has precisely the regularity used in (P1), with no infrared pole needed. It is a marked photon-type shell wave on the exposed current, with a constant polarization factor after fixing \(\mu\) and the ghost index. The other ghost ends are spectators. The general bound applies because it permits a specified external photon attachment, and the switch in this slot is \(t(\partial_\mu g)(x/R)\). The result is \(O(tR^\kappa)\) for every \(\kappa>0\) including the surrounding modifier products. For the two half-line expressions remove the same \(t\), then apply the first bound of (D4) with the Schwartz switch \(\partial_\mu g\) (no normalization at zero needed). Its kernel satisfies (P1) with the required massive bounds. Acting on a ghost packet by creation or annihilation gives the same permitted weights up to logarithms, including arbitrary compact signed sector measures. The general estimate therefore gives \(O(tR^\kappa)\) also for these terms. Taking \(\kappa<1\) proves vanishing of the full BRST remainder.

Finally \(Q_B\) preserves the two stipulated domains and is Krein self-adjoint on their packet pairings. Both arguments of the identity
\[
 B^{[n]}_{\eta}(Q_B\Psi,\Psi')
        =B^{[n]}_{\eta}(\Psi,Q_B\Psi')
\]
are obtained by (1) on fixed packets. This proves the commutation statement as a form. A closed vector then pairs to zero with every exact vector on either side. Restricting to ghost number zero gives descent to the stated quotient, as required in (3).

This proves the [main assertion](proof.md#main-assertion) for the single scheme chosen before any external data. \(\square\)
