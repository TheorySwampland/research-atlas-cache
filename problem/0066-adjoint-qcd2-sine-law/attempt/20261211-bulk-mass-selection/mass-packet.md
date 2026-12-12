# A bounded mass packet with a long-range lower bound

The purpose is to use a fixed bounded operator throughout. There is no point mass operator in the spectral limit taken here. We use periodic spatial fermions, ordinary thermal trace (antiperiodic time), no center insertion, and both parities. The trace therefore includes **all** electric sectors with their physical weights. All statements below refer to $m=0$ and fixed $g>0,N$.

The continuum inputs needed here are the canonical finite-current history, trace convergence and local axial lift specified below. All changes of measure are on an ordinary positive history. There is no lower bound conditional on an arbitrary exterior.

## Packet and target estimate

Partition an interior rectangle of the Euclidean cylinder into squares of a fixed small side $b>0$ to be chosen. Use a smooth real spatial cutoff $\chi$ supported inside the middle half of a cell interval, equal to one on a smaller interval about its center. On the cell interval take a real Fourier basis $e_n$ (sines and cosines as well as the constant), and $w_n=(1+n^2)^{-s}$ for $1/2<s<3/4$, with the same weight for a sine and cosine of the same frequency. Put $f_n=\chi e_n$. At a fixed time define
$$
 A(x_0)=\sum_{n,\alpha} w_n\, i\psi_R^\alpha(f_n;x_0)\psi_L^\alpha(f_n;x_0)
 \tag{1}
$$
in the common spatial parallel frame to the center $x_0$, translating the profiles with the interval. All legs are real, and changing the orientation of the bilinear everywhere would not change the two-point function. The CAR bound and $\sum w_n<\infty$ give absolute norm convergence, uniformly in circumference. The common color sum gives a bounded gauge-invariant even operator.

Let $Z_1(\ell,T)=\operatorname{Tr}e^{-T H}$ on the ordinary circle of length $\ell$. Write
$$
 C_{\ell,T}(x,t)=Z_1^{-1}\operatorname{Tr}
      \big(e^{-(T-t)H} A(x)e^{-tH}A(0)\big), \quad 0<t<T .
$$
Use a nonnegative smooth time weight $p$, supported in $(-b/4,b/4)$ and one on $(-b/8,b/8)$. For all sufficiently large integers $r$ we will obtain, with $c_0>0$ independent of $r$,
$$
 \liminf_{\ell\to\infty}\liminf_{T\to\infty}
 \frac1{r+1}\sum_{j=r}^{2r}
 \int p(t_1)p(t_2)\,C_{\ell,T}(jb,\,2b+t_2-t_1)\,dt_1dt_2
 \ \ge\ c_0 r^{-2}.
 \tag{2}
$$
This permits first sending $T\to\infty$ to obtain the exact ground projector. All auxiliary current cutoffs go away at fixed $\ell,T$, before either of those limits.

## Positive canonical history

We spell out the precise use of the earlier construction; in particular the global normalization of a separately constructed geometric determinant is unnecessary.

* Cut the nonconstant Coulomb directions at symmetric spatial labels $|n|\le R$, retaining the soft root directions, and use one common high-frequency subtraction $C_R$. Denote the ordinary Hamiltonian by $H_{1,R}$, and the Hamiltonian with two independent identical fermion copies coupled to the **same** gauge field by $H_{2,R}$, with subtraction $2C_R$. These are intermediate continuum operators. The heat traces with fixed bounded insertions converge at fixed positive lengths as $R\to\infty$ by the current form tail and [trace bound][trace]. For the two-copy tail the diagonal current has level $2N$; the free energy dominates its Sugawara energy, or one can just bound the two annihilation columns separately.
* Let $\mathbb P$ be the normalized pure radial heat loop law, with independent current drivers and the residual torus Haar seam. The radial trace is $Z_{\rm rad}$. At each fixed $R$ let $K_R$ be the closed fermion history trace times $e^{TC_R}$. For any bounded packet insertions use the same history, with those insertions inside the fermion trace. The fixed-cutoff identities are
    $$
    \mathbb E K_R=Z_{1,R}/Z_{\rm rad},\qquad
    \mathbb E K_R^2=Z_{2,R}/Z_{\rm rad},\qquad
    Z_{q,R}=\operatorname{Tr}e^{-T H_{q,R}} .
    \tag{3}
    $$
    The corresponding expectation of the inserted history equals the inserted canonical trace divided by $Z_{\rm rad}$. These are the ordinary components of [canonical history][hist] (10), (14)–(19), with the bounded-insertion version of [the fixed-current temporal limit][time]. The two-copy identity uses just one radial path and one residual Gauss integral, not a product of two projected traces. The white contraction of the two-copy infinitesimal generators is the square of the **sum** of their currents. The divergent central scalar is exactly doubled. One can first work with a common regular-wall killing domain and finitely many packet profiles. The time slices are rotor heat, covariant free fermion heat and real Gaussian current kicks. The wall exhaustion and subsequent spatial limit are those of the cited estimates. At fixed $R$ bounded Wilson packets are bounded multiplication fields in the holonomy chart. The heat-product bound with bounded insertions permits their norm-converging sums.
* In temporal gauge on a proper prefix the history is continuous in time, smooth in space at fixed $R$, with a genuine smooth-loop transition at the time seam. Use smooth approximants in time first if needed. At fixed $R$ the enhanced time drivers give the same limit in this frame, including their coupled rotor, by [the curvature construction][curvature] and the fixed-cutoff time limit. Normal ordering and frame scalar terms are identical in the inserted and uninserted traces.

For clarity, positivity and the inverse-kernel interpretation at this step can be seen without assigning the Pfaffian any new phase. At zero mass the free evolution and all vector loop operators on the two hands are conjugate, with the common real vacuum scalar. In the [Ramond current factorization][ramond] the multiplicity is a Clifford space of dimension $2^{N-1}$ and the vector controls are current only. The ordinary history trace is therefore a positive scalar times the squared modulus of a chiral trace. For two insertions of (1) the factor $i^2$ cancels the sign of moving the second right leg past the first left leg. The trace of the Clifford product with the two right generators first and the two left generators last gives $\delta_{ij}\delta_{kl}/4$ in normalized trace, using the normalization $\{\gamma_i,\gamma_j\}=\delta_{ij}$. The remaining current traces are conjugate, with the same real spatial transports on the two hands. Consequently the two-packet history is a sum of nonnegative squared moduli **including at zeros** of $K_R$.

On histories with $K_R>0$, divide by $K_R$. The normalized two-right-leg trace is the chiral inverse kernel $G_A$ in the parallel frames. Indeed the imaginary-time equation between insertions is the first-order covariant chiral equation by the commutator of the quadratic generator with a CAR field. The jump at coincidence is the identity by the anticommutator. Moving through the ordinary trace gives the minus sign in the temporal spin transition. Thus the kernel is a right inverse of the chiral operator. On the torus this elliptic operator has index zero, so it is the inverse. These statements hold distributionally by first testing smooth packets and using the heat on either side; equivalently the chiral trace satisfies the CAR time-ordering identity of [the Clifford sewing][cliff]. One can use the coordinate $z=t+i x$ or its conjugate so that the kinetic operator is $2\bar D$, with pole $1/(2\pi(z-w))$. At fixed $R$ a continuous temporal-gauge coefficient suffices for local complex frames and this equation. Approximation by smooth gauge data gives the same Wilson and kernel identities on the invertible set.

In particular, after normalizing by $\mathbb E K_R$ the correlation is bounded **below** by the expectation under $d\nu_R=K_R d\mathbb P/\mathbb E K_R$ of
$$
 \sum_{n,m,\alpha,\beta}w_nw_m
 \left|\int f_n(x)f_m(y)\,G_A^{\parallel,\alpha\beta}(t,x;t',y)\,dxdy\right|^2 .
 \tag{4}
$$
The coordinates in each profile are relative to its own center. The two parallel frames are independent and the superscripts label their color bases. A fixed common spin normalization would only change a positive constant. Possible contributions supported on $K_R=0$ were discarded in the favorable direction. Formula (4) is an $H^{-s}\otimes H^{-s}$ norm squared of the spatially cut-off kernel. Neither the cylindrical spin sign nor a topological sector projection has been changed.

## How many boxes are regular

For some finite constant $C_*$, independent of $\ell,T$ in the iterated large-size regime,
$$
 \limsup_{\ell\to\infty}\limsup_{T\to\infty}
 \limsup_{R\to\infty}\frac{D(\nu_R\Vert\mathbb P)}{\ell T}
 \le C_*.
 \tag{5}
$$
Indeed Jensen under $\nu_R$ and (3) give the upper bound $\log(Z_{2,R}Z_{\rm rad}/Z_{1,R}^2)$. After the $R$ limit and then division by $T$ and the $T$ limit this is bounded by $2E_1(\ell)-E_2(\ell)$, since the radial generator has bottom zero. The one-copy upper bound is the earlier extensive trial estimate. To see $E_2\ge-C\ell$, retain the rotor and all positive electric squares up to angular index $B g\ell$ for large fixed $B$. For $K$ the total free grade, the [hard-tail estimate][bundle] (11)–(15) gives a high-frequency form error bounded by
$$
 C_N g^2\ell \left((B g\ell)^{-2}\langle K\rangle+
             (B g\ell)^{-1}\sqrt{\langle K\rangle}+1\right)
$$
on normalized states. The occupied columns are controlled by the sum of the two free grades. The vacuum high-frequency scalar after the physical subtraction differs by $O_{N,B}(g^2\ell)$ by the harmonic sum. This absorbs into a fixed fraction of $2\pi K/\ell$ plus an extensive constant. The shifted zero-mode currents are absorbed by the same Sugawara bound. Thus (5) uses no estimate on an inserted determinant divided by a small uninserted determinant.

In a prefix of length $T/2$ tile a rectangle with disjoint squares of side $b$ in the parallel coordinates, leaving the gauge seam out of the squares. For definiteness use a fixed fraction of the spatial circumference away from a cut. The number $n$ of boxes obeys $n\ge c\,\ell T/b^2$ for the large lengths here. At the bottom of each time row reset the spatial connection to zero on each interval of that row by the actual spatial transport, independent of subsequent times. Use temporal gauge in the box. Call a box good if its canonical enhanced axial connection, rescaled to unit coordinates, lies inside a small fixed ball of the axial rough-additive norm in [Chevyrev–Klose–Mohamed][ckm], with some $11/24<\alpha<1/2$. Use a ball strictly inside the small-data hypothesis of their Theorem 6.1.

Under the *unconditioned* radial process the limiting enhanced connections on any fixed finite grid of such boxes are independent copies of the axial lift with white curvature of strength $gb$ on a unit box. Here is the use of the cutoff limit. In the notation of [the axial lift][lift] (1)–(2), the temporal-gauge curvature is $g O_R P_R dW+b_R dt$ including the constant Cartan direction, with predictable orthogonal $O_R$ and $b_R=O(1/R)$. The contraction canceling the rotor drift is [the curvature computation][curvature] (6)–(14). On a box the reset multiplies the curvature by an orthogonal field fixed at the bottom time. It is predictable. The spatial primitives along that bottom edge converge with their rough lifts, hence their parallel transports converge and have tight $C^\gamma_x$ norms for any fixed $\gamma<\alpha$. This follows on the fixed global prefix from [the axial lift][lift] (17) and continuity of the rough differential equation for transport. In the first-level and area proof there, (6)–(16), replace $O_R$ by the product with this rotation. The same contraction estimate uses the new spatial Hölder norm and orthogonality. The fractional multiplication estimate uses any smaller positive exponent. One may stop at a bound on the new profile and then remove that bound by tightness. Spatial intervals can first be slightly enlarged for the reset and the coefficients extended with a smooth taper of the path parameter beyond each protected test area. Thus the enhanced convergence holds simultaneously on the fixed boxes. In the limit the rotated martingale integrals have deterministic white brackets, also jointly since the rectangles are disjoint. They are Gaussian white noises by the continuous martingale characterization. The second level is the canonical axial area of those same noises, with vanishing antisymmetric correction. This proves the stated independence only in the limit, and uses no conditioning on a future frame. All this takes $R\to\infty$ at **fixed** $\ell,T$.

By scaling of white curvature and of the two lift levels the limiting probability $p_b$ of missing a strictly smaller good ball tends to zero as $b\downarrow0$. For $\varepsilon=1/100$ the probability of at least $\varepsilon n$ bad boxes is at most $2^n p_b^{\varepsilon n}$ in the upper limit, by the closed complement test and independence. On the ordinary rotor loop the law of this prefix is bounded by a constant times the unconditioned one by [rotor comparison][rotor]. The bound is uniform for large $g^2\ell T$ by heat-kernel convergence to Haar. Thus the upper limit of the bad-event probability under $\mathbb P$ is at most $C e^{-c_b n}$, with $c_b$ arbitrarily large for small $b$. For any event $D$,
$$
 \nu_R(D)\log(1/\mathbb P(D))\le D(\nu_R\Vert\mathbb P)+\log2 .
$$
Choose a single $b$ sufficiently small, then $\ell$ large, $T$ sufficiently large for that $\ell$, and finally $R$ sufficiently large at those fixed sizes. By (5), with $\nu_R$ probability at least $1/2$, **at least $99\%$ of the boxes are good**. This gives a high fraction of boxes for the ordinary fermion-weighted history. It makes no assertion about a fixed exterior, large Wilson loops, or pointwise domination between twisted sectors.

## From a point to a bounded packet

Choose $3/4<\beta<6\alpha-2$, decreasing the original ball radius as needed. On a good box [Chevyrev–Klose–Mohamed, Theorem 6.1 (i)–(iii)][ckm] gives an interior unitary gauge with bounded $\Omega^1_\beta$ norm. This norm includes the bound $|\int_\gamma B|\le C|\gamma|^\beta$ on short line segments, their equation (18). Two specific consequences suffice.

* In the protected interior $B$ is bounded in $C^{\beta-1}$ as a distribution. Indeed on each horizontal or vertical line the corresponding component has a primitive of Hölder exponent $\beta$ uniformly. Integrating by parts on each such line against a rescaled unit test of radius $l$ bounds its value by $C l^{\beta-1}$, after subtracting a constant primitive. This also follows by smooth approximation.
* The horizontal parallel transport in this unitary gauge has bounded $C_x^\beta$ norm, uniformly on the protected region, by the one-dimensional Young equation for the bounded primitive, since $\beta>1/2$. For smooth approximants this is the actual transport. The continuous rough gauge transformation identifies it with the original parallel frame up to endpoint rotations. The combined frame, not the gauge transformation alone, is what is used here.

On a smaller fixed disk the equation $\bar\partial U=-B_{\bar z}U$ has an invertible frame with uniformly bounded $C^\beta$ norm and inverse, by the local construction of [holomorphic frames][frame]. In unit coordinates rescaling to radius $l$ gives a $C^{\beta-1}$ bound of order $l^\beta$ for the rescaled coefficient. Multiplication by a $C^\beta$ function is bounded in this space because $2\beta>1$. A localized Cauchy transform and contraction near the identity give the claimed frame. Normalize the determinant by the holomorphic root, since the connection is traceless. The radius and constants may depend on $b$ and $g$, not on $\ell,T,R$ or the particular pair of good boxes.

For good boxes with respective centers $z_0,w_0$ and disjoint time projections, $U_z(z)^{-1}G_A(z,w)U_w(w)$ is holomorphic in both variables in those disks. This follows from the two inverse equations, also using skew transposition in orthogonal frames. Reproduce its central value by integrating against fixed smooth radial unit-mass weights separately on the two disks. Transform locally to the horizontal parallel frames of (4). The coefficient at each endpoint is a product of bounded center matrices, one inverse holomorphic frame or its dual, horizontal transport, and the smooth weight. Its $L^2_t H^s_x$ norm is bounded uniformly by the two Hölder estimates and $\beta>s$. Choose the disks so $\chi=p=1$ throughout their supports. Cauchy–Schwarz in the two time variables and Fourier duality in each space variable prove
$$
 \int p(t_1)p(t_2)\,(\text{expression (4) at the shifted times})\,dt_1dt_2
       \ \ge\ c_b'\|G_A(z_0,w_0)\|_{\rm HS}^2.
 \tag{6}
$$
This is an inequality of ordinary conditional kernels. The test operator on the left has not been allowed to depend on the gauge field apart from its prescribed Wilson transport. The use of both spatial coordinates in the norm avoids a rank-one test adapted to a background.

## A finite zero count on the torus

We give a quantitative alternative to the angular Jensen method of [the null-current note](null-current.md). For each fixed $w$, set $D(z)=\det G_A(z,w)$ in flat spin frames on the cover. Local determinant-one gauges and the inverse equation make $D$ meromorphic with the sole pole modulo periods at $w$, of exact order $d$ and leading coefficient $(2\pi)^{-d}$. It has unit-modulus constant multipliers from spin (the gauge determinant is one). Hence there are exactly $d$ zeros $\xi_i$ counted with multiplicity by the argument principle, and $\log|D|$ is periodic. This remains valid for the fixed-$R$ temporal gauge, which has continuous coefficients in local charts, by the same local frame argument.

Let $\ell\le T$ and $|z-w|\le\ell/20$. With any choice of the nearest images of the zeros,
$$
 |D(z)|\ \ge\ c_d |z-w|^{-d}
       \prod_{|\xi_i-w|<\ell/5}\frac{|z-\xi_i|}{|w-\xi_i|}.
 \tag{7}
$$
To check uniformity in the aspect ratio, let $G_0$ be the scalar torus Green function with singularity $\log|z|$ and Laplacian $2\pi(\delta_0-1/(\ell T))$. Then $\log|D|$ equals $\sum_i G_0(z-\xi_i)-dG_0(z-w)$ plus a constant fixed by the pole. In coordinates with the short period real, one can take, up to an additive constant,
$$
 G_0(z)=\log|2\sin(\pi z/\ell)|-\pi(\operatorname{Im}z)^2/(\ell T)
  +\sum_{n\ge1}\log\left|
   (1-e^{-2\pi nT/\ell+2\pi i z/\ell})(1-e^{-2\pi nT/\ell-2\pi i z/\ell})
                      \right|.
$$
The expression has the specified Laplacian and periodicity by the product shift. For $|\operatorname{Im}z|\le T/2$ the derivatives of the product terms are bounded by $C/\ell$ by the geometric series. So is the quadratic derivative. The sine term has derivative bounded by $C/\ell$ away from the nearest zero by a fixed fraction of $\ell$, and after subtracting $\log|z|$ within distance $\ell/3$. Integrate along the short segment from $w$ to $z$, subtracting the near singularities, and use the leading coefficient to get (7). Rotation of the two Euclidean axes in this scalar calculation only changes the constant phase of the pole.

Take displacement $(jb,2b)$ in spatial and time coordinates, $r\le j\le2r$, with $\ell>100rb$ and $r$ large depending on $d$. For each initial cell at most $d(2\delta r+2)$ sample points are within $\delta rb$ of any zero, for a fixed $\delta=1/(100d)$. Outside this exceptional set each near ratio in (7) is at least a positive rank-dependent constant: use $|w-\xi_i|\le|z-\xi_i|+|z-w|$. Thus on at least $90\%$ of the displacements from **each** initial center
$$
 \|G_A(z,w)\|_{\rm HS}^2\ge d|D(z)|^{2/d}\ge c_{d,b} r^{-2}.
 \tag{8}
$$
There is no assumption of trivial holomorphic monodromy or of a scalar reference propagator. The zeros are allowed to vary with the initial center.

For fixed $r$ and large $\ell,T$ use all initial cells whose entire list of translates stays in the rectangle. This discards a vanishing fraction in the ordered limits. If at least $99\%$ of boxes are good, at most $2n(r+1)/100$ pairs are lost to a bad endpoint, since for each fixed displacement the target map is injective. The zero test loses at most another $10\%$. Hence a fixed positive fraction obey both (6) and (8). Average over all cells and displacements, then over $\nu_R$. By (3)–(6) this gives a uniform lower bound on the **averaged normalized canonical traces**. At fixed sizes all insertions are bounded, so the spatial current limit passes by trace convergence. Ordinary translation invariance in space and cyclicity in time remove the initial-cell average. This proves (2). In this argument all frame probability estimates were made before removing the spatial cutoff. No Fatou inequality was applied in the wrong direction to a singular cofactor.

## Consequence for the mass response

At fixed $\ell$, $T\to\infty$ gives the normalized full ground projector and the semigroup shifted by its energy. Along the sequence in [vacuum](vacuum.md), the two-point function tends to
$$
 \langle A(jb)\Omega,e^{-t\mathsf H} A(0)\Omega\rangle,\qquad
 3b/2<t<5b/2 .
$$
For example the real-time matrix coefficients converge by local propagation and the aligned block limit. The positive-energy spectral theorem then gives convergence for $e^{-tE}$ on $E\ge0$ by bounded Fourier approximation or polarization of the spectral measures. The norm bounds permit both time integrations. Thus (2) holds in the very vacuum used for the stress computation.

Assume now the stress gap derived from the inputs of [the null comparison](null-current.md) and [vacuum](vacuum.md). If $\beta_0=0$, every neutral tangent lift detects every compact single fermion in the sense $p\psi(f)p=0$ by [the canonical witness][canon] (10)–(14). The charged polar comparison with the two neutral moduli then makes every paired packet mean zero in every sector and every tangent phase by (2) of [the charged bound](charged-bound.md). This statement holds also at $N=2$. In particular $A(0)\Omega$ has zero spatially invariant projection by the spatial mean theorem and [the physical phase selection theorem][phase]. Its norm limit from packet sums uses $\sum w_n<\infty$.

For precision, the stress gap implies uniform rapid decay of the bounded packet correlation at the displayed **fixed** positive Euclidean times. For local bounded smooth finite packet sums use a momentum plateau as in [the translation Ward argument](null-current.md) (2), subtracting a distant translated copy to give zero mean. Smooth in real time on a scale proportional to the spatial distance $x$ with a compactly supported filter of integral one. For all real time differences $|u|\le x/4$ the plateau margins can still be chosen proportional to $x$, by exact propagation. The commutator implements the derivative in $x$ on one operator and zero on the other. Its vacuum bound is $O_n(x^{-n})$ for every $n$ by the stress gap and (7) of [vacuum](vacuum.md). The constants involve just the **operator norms** of the two packets. Integrate this derivative at fixed $u$ out to spatial infinity. The spatial mean theorem fixes the constant to zero, also with the time shift. The result is uniform on that cone, and extends by norm convergence to (1). Finally choose a smooth function on the real energy line equal to $e^{-tE}$ for $E\ge0$ and cut off below $-1$. Its Schwartz bounds are uniform over the indicated compact positive time interval. Fourier inversion expresses the Euclidean correlation by a rapidly decaying convolution of the real-time correlations. For $|u|>x/4$ use only the operator norm. The result is $O_n(x^{-n})$ for every $n$, contradicting (2). Therefore
$$
 \boxed{\beta_0<0}
$$
subject to the indicated continuum, history, tangent and stress inputs. In particular, a nonzero response here has not been inferred from a finite-volume mass derivative, an assumed gapped infrared theory or an exchange of the mass and volume limits.

[ckm]: https://arxiv.org/html/2607.22236v1#S6
[trace]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/renormalized-trace-tail.md
[hist]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/canonical-primitive-cofactor.md
[time]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/fixed-current-time-limit.md
[curvature]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/current-driven-curvature.md
[cliff]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/primitive-mass-pfaffian-sewing.md
[ramond]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/ramond-current-factor.md
[bundle]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/source-bundle.md
[lift]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/current-axial-rough-lift.md
[rotor]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/rotor-loop-comparison.md
[canon]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/canonical-primary-realization.md
[phase]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/tangent-ground.md
