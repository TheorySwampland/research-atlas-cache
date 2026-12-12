# Alternative comparison for an angular average

The regulated sine-law argument uses [a fixed bounded packet](mass-packet.md) and the finite zero count. The following optional estimate records the angular alternative. The separate proposal on a point mass at the end is conditional and has no role in that proof. References to equations (3)–(32) below are to [the null comparison](null-current.md).

## Angular lower bound in a general bundle

Let $d=N^2-1$ and work on an ordinary Euclidean flat torus with the real adjoint connection. For now assume smooth gauge data and invertibility of the chiral operator $2\bar D$. Write $G_A(z,w)$ for its inverse kernel in local unitary frames, normalized so its pole in a holomorphic frame is $I/(2\pi(z-w))$. Pull back to the universal cover and use a disk centered at $w$ with radius less than the distance to the closest distinct image of $w$. There is no need to fix the holonomies. Use compatible flat local spin frames. Then
$$
f(z)=\det\!\left(2\pi(z-w)G_A(z,w)\right)
$$
is holomorphic on the disk, including $f(w)=1$. Indeed, on a local complex gauge patch $\bar D U=0$ with $\det U=1$, the kernel $U(z)^{-1}G_A(z,w)U(w)$ is meromorphic with the stated pole. The determinant is unchanged on frame overlaps since the adjoint connection is traceless. Alternatively, differentiate the determinant by the cofactor formula, which works at its zeros too. Spin transition signs on the cover can be fixed consistently. No global scalar-kernel ansatz is used.

The arithmetic-geometric mean applied to singular values and subharmonicity of $|f|^{2/d}$ give
$$
\boxed{\displaystyle
\frac{1}{2\pi}\int_0^{2\pi}
\operatorname{tr}\big(G_A G_A^\dagger\big)(w+r e^{i\varphi},w)\,d\varphi
\ \ge\ \frac{d}{4\pi^2r^2}.}
\tag{1}
$$
Here the product is the matrix with kernel value $G_A(z,w)$ times its own Hermitian adjoint. In an orthonormal real basis the opposite chiral Green kernel is its entrywise conjugate. Wick contraction of $i\psi_{\bar z}^{\,t}\psi_z$ at two separated points gives the displayed trace. The sign comes from $i^2=-1$ and the single Grassmann interchange. A different common field normalization scales both sides by the same positive factor.

Multiply by the nonnegative ordinary massless Pfaffian before gauge averaging. At a zero one must use the unnormalized two-insertion cofactor. The inequality extends wherever that cofactor is continuous along invertible approximants. For a smooth ordinary bundle and a spin structure admitting the invertible free connection one can use analytic perturbation along the segment to the free connection. Kernel crossings are discrete on that segment by analytic Fredholm theory, and local separation of the kernel modes leaves a polynomial minor times a continuous nonzero-mode factor. A chiral real structure also gives the square-modulus interpretation of this minor. The denominator is the uninserted ordinary amplitude. A nonnegative integrated version on an annulus, with smooth radial weight and averaged center, is particularly suited to passing limits. To pass such a **lower** bound one needs convergence of the smeared unnormalized integrals and of the denominator. Pointwise convergence of nonnegative integrands followed by Fatou alone has the wrong direction.

For a $C^{-\epsilon}$ connection admitting the local $C^{1-\epsilon}$ determinant-one frames of [the earlier construction][old-cap], the same holomorphic determinant argument works as soon as the inverse is identified with the patchwise Cauchy parametrix plus a holomorphic remainder in these frames. This follows locally by applying the frame to the delta source or by testing smooth input sections first and using the local distributional kernel equation. It does not by itself identify the composite operator or its annealed continuum normalization. The old [local formula][old-frame] required scalar free kernels and excluded general monodromy. Equation (1) needs neither that restriction nor a sector Fourier projection. Only the positive ordinary trace is used.

### Logarithmic form for bounded packets

There is a stronger version useful when the physical comparison uses only bounded bilocal observables. Suppose a nonnegative smeared contraction $\mathcal P_A(z,w)$ obeys
$$
\mathcal P_A(z,w)\ge
\frac{\operatorname{tr}(G_A G_A^\dagger)(z,w)}
     {C_A(z) C_A(w)}
$$
with $C_A\ge1$ finite in each local box. Jensen's formula gives $\int \log|f(w+r e^{i\varphi})|\,d\varphi/(2\pi)\ge0$, including circles through isolated zeros by integrability of the logarithm. Take the geometric mean first in angle and then over a translation-invariant positive probability law of invertible histories. The same conclusion holds with a common translation average in place of invariance. The result is
$$
\frac1{2\pi}\int \mathbb E\,\mathcal P_A(w+r e^{i\varphi},w)\,d\varphi
\ge \frac{d}{4\pi^2 r^2}\exp(-2\mathbb E\log C_A(w)).
\tag{1a}
$$
Only one-box logarithmic moments are needed. In particular, removing a rare bad set of angles before using the holomorphic determinant is unnecessary. For a reference law $\mu$ on the box, the entropy inequality gives $\mathbb E_\nu\log C\le (D(\nu\|\mu)+\log\mathbb E_\mu C^p)/p$ for $p>0$. This sufficient criterion keeps the law of the exterior out of the deterministic estimate.

Here is one way to get the local comparison, stated for clarity about the regularity it requires. In two disjoint fixed-size spacetime boxes choose determinant-one complex holomorphic frames $U_z,U_w$ for the chiral connection. The kernel in these frames is separately holomorphic in the two insertions off coincidence, the right transformation being dual. For smooth data this follows from the left and right inverse equations. Equivalently the transpose Green kernel is the negative of the original kernel with its arguments interchanged in orthogonal frames. Reproducing the value at the center of each disk by integration against a smooth radial density of integral one gives an exact formula for $G_A(z,w)$ as a two-box average. In independent spatial parallel frames at each time the coefficient of the averaging functional at $z$ is the radial weight times the product of $U_z(z)$, the inverse local frame and the unitary spatial transport back from the spatial anchor, in that order. The dual expression holds at $w$.

Take $\mathcal P_A$ to be the integral in the two local times, with fixed weights bounded below on the reproducing supports, of the squared $H^{-s}_x\otimes H^{-s}_y$ norm of the spatially transported kernel in the two boxes. Use a fixed smooth interior cutoff equal to one on the reproducing supports. One may use a Fourier basis on slightly larger periodic spatial intervals and weights $(1+n^2)^{-s}$ for each squared coefficient. By the Hilbert space dual inequality applied in both spatial variables, followed by Cauchy–Schwarz in each time variable, the preceding pointwise inequality holds with $C_A$ bounded by a fixed constant times one plus the squared local $L^2_t H^s_x$ norm of each matrix coefficient of the reproducing functional, summed over colors. Fixed finite-dimensional norm conversions are harmless. The choice $s>1/2$ makes the spatial weights summable, so the corresponding weighted sums of separately smeared two-leg CAR packet operators are norm bounded. In a rough frame this step requires an actual $H^s_x$ bound on the **combined** frame relative to spatial parallel transport. For instance a uniform $C_x^\gamma$ bound for some $\gamma>s$ suffices by the fractional Sobolev integral. A distributional gauge potential alone does not imply this comparison. The positive time weights and packet contractions still require the appropriate canonical Wick matching in each box. If the comparison and uniform logarithmic moment hold, (1a) supplies a bounded-packet lower bound directly.

## A stress channel suffices for clustering

Here is a separate conditional statement in a local, translation-invariant ground representation. Suppose the conserved local momentum density $P(x)$ implements spatial translations, including the customary plateau identity for $P(f)=\int f(x)P(x)\,dx$ on local smooth tests. Suppose the vacuum vectors of the centered density have tempered translation spectral measure and no spectral support for $0\le H<\Delta$ for some $\Delta>0$. Assume unit propagation speed. Let $A(x)$ and $B(0)$ be fixed bounded, translation-smooth local observables a distance of order $R$ apart. Use a smooth plateau $f_R$ of width $O(R)$ equal to one on a neighborhood of $A(x)$ and zero on a neighborhood of $B(0)$, both with margins at least $cR$. For $h_R(t)=R^{-1}h(t/R)$, $\int h=1$, $\operatorname{supp}h\subset(-c/2,c/2)$, put
$$
Q_R=\int h_R(t)\,\tau_t P(f_R)\,dt .
$$
The commutator $i[Q_R,A(x)B(0)]$ is $(\partial_x A(x)) B(0)$ with a consistent generator sign. One can apply the plateau identity to the oppositely time-translated observables and translate back. The spectral theorem gives $\|Q_R\Omega\|=O_j(R^{-j})$ for every $j$, since $\widehat h(RE)$ decays rapidly uniformly on $E\ge\Delta$, the spatial multiplier is bounded by a fixed Schwartz profile times $O(R)$, and the measure is tempered. The same holds for the adjoint. Consequently
$$
\left|\partial_x\,\omega(A(x)B(0))\right|=O_j(R^{-j}).
\tag{2}
$$
Integration and the spatial mean theorem identify the large-distance constant as the product through the spatially invariant projection. The same proof works for unbounded fixed smeared observables when both product vectors on the two sides of the vacuum commutator have uniformly bounded norms, or polynomial growth. One can alternatively prove such scaling for a suitable fixed smearing directly. No gap for all observables is used.

In a Euclidean rotation-invariant reconstruction, a positive radial annular lower bound (1) for the ordinary mass two-point rules out a zero limiting constant if the corresponding separated smeared correlators obey (2). One way to handle smearing is to average over translations of both insertions by fixed nonnegative compact Euclidean test functions and use (1) on the annulus with slightly enlarged radii. This needs a uniform analogue of (2) for those Euclidean insertions, or an identification via pointwise radial spectral measures and a bound for the smeared observable. The equal-time bounded-operator estimate alone does not give that extension. To infer a neutral bulk response one must also match the ground state to the actual tangent class and the mass constant to the squared phase means in the original source normalization. A nonzero phase mean, physical ordering, and a positive invariant Haar average with zero centered mean then force a strictly negative neutral minimum. This does not compare the charged minima.

### A positive angular fraction suffices

In fact the proof of (1a) gives the logarithmic statement
$$
\frac1{2\pi}\int_0^{2\pi}
\log\mathbb E\,\mathcal P_A(w+r e^{i\varphi},w)\,d\varphi
\ge \log\!\frac d{4\pi^2 r^2} -2\mathbb E\log C_A(w).
\tag{2a}
$$
This follows by applying concavity of the logarithm in the history variable at each angle. For fixed $r$ the use of Fubini is justified whenever the angular integral of the normalized packet expectation is finite and the indicated one-box logarithmic moment is finite. Indeed the positive part of $\log\mathcal P_A$ is bounded by $\mathcal P_A$, and the samplewise angular lower bound controls the integral of the negative part by that of the positive part plus the integrable losses. To pass to a limit it suffices to have a uniform bound from above on the **averaged** packet for all angles, with convergence for almost every angle. Apply the upper Fatou inequality to its logarithm bounded from above, allowing the limit to vanish. Spatial or temporal box centers may overlap in one coordinate as long as the two spacetime boxes are disjoint. Smooth averaging over the two internal times is also permissible before taking this logarithm.

Suppose the limiting averaged packets are Euclidean continuations of two fixed bounded local observables, with a uniformly bounded average over time offsets of bounded size permitted. Assume their spatial-invariant pairings vanish for all real time shifts, as happens if the corresponding means vanish in every stationary spatial phase. Then the stress gap and the Ward identity imply their Euclidean pairing is smaller than any inverse power on an angular arc of **fixed positive measure**. To see this, take the real-time shifted observable $\tau_t B$ in (2). For $|t|\le |x|/2$ its localization interval and the other observable are still separated by a margin proportional to $|x|$ for large $|x|$. The one-plateau commutator argument gives a derivative estimate uniform in all these $t$, as it uses only the norm of the shifted observable. Integrate spatially to infinity keeping $t$ fixed. All larger separations obey the same condition. This gives
$$
|\langle A_x^*\Omega,e^{itH}B\Omega\rangle|
\le C_j(1+|x|)^{-j}\qquad(|t|\le |x|/2)
\tag{2b}
$$
for any $j$. A fixed smooth spatial convolution of the packets suffices for the Ward derivative if needed. A version without norm differentiability of $B$ follows by testing the commutator weakly on smooth vectors and passing bounded approximations with uniformly bounded norms and fixed supports. For the derivative in $A$ one can either use smooth profiles or interpret it distributionally and integrate against test functions.

The scalar function $F_x(z)=\langle A_x^*\Omega,e^{izH}B\Omega\rangle$ is analytic and bounded by $\|A\|\,\|B\|$ in the upper half-plane. The harmonic measure at $i\tau$ of $[-|x|/2,|x|/2]$ is
$$
\omega_\tau=\frac2\pi \arctan\!\frac{|x|}{2\tau}.
$$
By the two-constants theorem, or the Poisson bound for the subharmonic logarithm regularized at zeros,
$$
|F_x(i\tau)|\le
[ C_j(1+|x|)^{-j} ]^{\omega_\tau}
(\|A\|\,\|B\|)^{1-\omega_\tau}.
\tag{2c}
$$
Thus on any fixed arc with $|x|\ge c r$ and $\tau\le c'|x|$ there is arbitrary power decay, uniformly also after bounded time offsets. One can choose an arc bounded away from both coordinate axes and of positive Euclidean time. Elsewhere a constant upper bound suffices. For an arc of angular fraction $\eta>0$, the left side of (2a) is then at most $-\eta j'\log r+O_{j'}(1)$ for every $j'$. Choosing $j'>2/\eta$ contradicts (2a). This does not require rotational covariance of the bounded spatially dressed packets. The real-time cone estimate, ordinary positive Euclidean two-insertion identification and uniform logarithmic moment do remain necessary in this version. It is an alternative to the point-field identification used below.

## A possible removal of the local mass regulator

A useful extra estimate under the same packet hypotheses concerns spacetime-smoothed mass insertions. It avoids assuming that a point mass operator has a bounded vacuum norm at a fixed time. Let $f$ be a fixed compact smooth spatial test, $\chi$ a real even compact smooth profile with integral one, and define
$$
B_\delta(f)=i\sum_a\int dx\,dr\, f(x)\chi_\delta(r)
\psi_R^a(x+r)\psi_L^a(x-r),\qquad
\chi_\delta(r)=\delta^{-1}\chi(r/\delta).
\tag{33}
$$
All legs are parallel-transported to one frame, equivalently using the adjoint link between the two endpoints. Time smoothing with a compact smooth $h$ is denoted by $B_\delta(h,f)=\int h(t)\tau_t B_\delta(f)\,dt$. At fixed $\delta$ these are bounded by the trace norm of the two-leg kernel through the CAR. Their norms and any fixed number of spatial derivatives grow at most polynomially in $\delta^{-1}$. This follows for example by expanding the kernel smoothly on a fixed box in both variables, summing the absolutely convergent Fourier coefficients after integration by parts. The same estimates extend the packet identities by approximation at fixed $\delta$.

Let $b_\delta(r)$ be the compact primitive of $\chi_{\delta/2}-\chi_\delta$. It has the form $b(r/\delta)$ for one smooth compact $b$, hence height $O(1)$, support $O(\delta)$ and $L^2$ norm $O(\sqrt\delta)$. Call the bilinear formed with $b_\delta$ instead of $\chi_\delta$ by the name $A_\delta(f)$. The free time derivation on its right and left legs is, up to orientation, $\partial_r$ on their product. Thus
$$
B_{\delta/2}(f)-B_\delta(f)
=\pm\left(i[H,A_\delta(f)]-i[H_E,A_\delta(f)]\right)
\tag{34}
$$
on the vacuum under the transported commutator hypothesis. This identity uses the two opposite characteristic speeds. Assume in addition the following fixed-workspace number bound. On the proper interval supporting these packets, the two anchored CAR legs are represented by a density with finite first free occupation moment in a product-chirality reference Fock space. The reference opposite-chirality contraction can be taken zero, for instance with the NS product reference. A bounded smooth cross contraction is harmless. The older [local normality][old-normal] and [packet workspace][old-refresh] support this type of estimate, but it should be verified for the precise reference chosen.

The Hilbert–Schmidt bound on the kernel in the first term of (34) gives
$$
\|A_\delta(f)\Omega\|\le C_f\sqrt\delta .
\tag{35}
$$
To verify the number estimate explicitly, decompose a quadratic CAR form into pair creation, annihilation and number-preserving parts. On particle number $n$ a pair annihilator with Hilbert–Schmidt kernel $a$ has norm at most $\sqrt n\|a\|_2$. Indeed write it as a sum of the row annihilators of $a$ times the individual annihilators and apply Cauchy–Schwarz to their norms. The identity $\sum_i\|c_i\Psi_n\|^2=n\|\Psi_n\|^2$ gives the bound. The same argument with bounded row creators gives the number-preserving estimate. The adjoint gives the pair-creation bound with $\sqrt{n+2}$. These bounds persist under projections onto the one-particle frequency subspaces. The possible scalar contraction just mentioned is $O_f(\delta)$.

For the electric term divide the endpoint center $x$ into $O_f(\delta^{-1})$ smooth cells of length $O(\delta)$ by a partition of unity with fixed rescaled profile bounds. Both endpoints of each cell lie in a common interval of length $O(\delta)$. The kernel of its $A_\delta$ becomes $\delta$ times a uniformly smooth compact two-leg kernel upon the coordinate and two fermion scalings. Thus (23), with the same electric commutator for mixed legs and with $\lambda=\delta$, bounds the electric commutator of that cell applied to the vacuum by $C_f g^2\delta^2\sqrt{1+|\log(g\delta)|}$. One factor of $\delta$ is the scaled kernel and one is the integration of the electric commutator. Uniformity follows by expanding the rescaled smooth kernels with rapid coefficient decay in a fixed box, using the current series bounds and the electric mean at that scale. The profile and the common anchor can be translated cell by cell. All insertions are invariant. Summing and moving the other time derivative to $h$ gives
$$
\|(B_{\delta/2}(h,f)-B_\delta(h,f))\Omega\|
\le C_{h,f}\big(\sqrt\delta+g^2\delta\sqrt{1+|\log(g\delta)|}\big).
\tag{36}
$$
The same holds for the adjoints. In particular the dyadic vacuum vectors converge with $O_{g,h,f}(\sqrt\delta)$ error. This estimate is local and uses no spectral gap. It does not identify the limit with the annealed two-insertion cofactor solely by commuting the Hamiltonian.

Under the stress gap, apply (2) to the bounded packets at spatial separation $R$ and integrate out to infinity at fixed $\delta$. The constants are at most polynomial in $\delta^{-1}$ by the product norm bound. For the original comparison at separation $R$, take $\delta$ dyadic of order $R^{-a}$ with $a>4$. Equation (36) controls both the two-point and the projected constant by Cauchy–Schwarz uniformly in $R$. Taking the decay order in (2) sufficiently high therefore gives $o(R^{-2})$ convergence to the constant for the limiting smeared mass vectors. If their two-point is the Wightman continuation of the ordinary Lorentz-scalar mass correlator, the latter away from coincidence has the positive Euclidean radial representation $v+\int K_0(\sqrt{s}\,r)\,d\mu(s)$ with conventional positive factors absorbed. A possible massless nonvacuum scalar spectral piece must be treated consistently with existence of this representation on arbitrary compact tests in two dimensions. On the spacelike region the same radial function is evaluated at the spacelike distance. For nonnegative compact real $h,f$ with integrals one, monotonicity gives a lower bound for the smeared two-point at large $R$ by the Euclidean radial function at $R+C_{h,f}$. In particular (1) and a zero projected constant contradict the $o(R^{-2})$ bound. This last step needs the Wightman identification just specified and the exact nonzero source normalization. The required ground-phase disintegration and center calibration remain separate.

[old-null]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/null-spectral-bridge.md
[old-cap]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/rough-holomorphic-cap.md
[old-frame]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/noncompact-insertion.md
[old-local]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/tangent-local-core.md
[old-normal]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/local-normal-tangent.md
[old-refresh]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/primary-refresh-energy.md
