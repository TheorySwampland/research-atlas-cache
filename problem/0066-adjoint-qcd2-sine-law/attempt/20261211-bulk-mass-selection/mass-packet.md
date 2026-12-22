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
Use a nonnegative smooth time weight $p$, supported in $(-b/4,b/4)$ and one on $(-b/8,b/8)$.

**Thermal packet proposition.** Use the physical zero-mass form with periodic space and the ordinary trace, the matched one- and two-copy limits of [regulator](regulator.md), the extensive energy bounds of [arc](arc.md), and the local gauge result of [gauge](gauge.md). There is one fixed choice of $b,A,p$ as above such that for all sufficiently large integers $r$, with $c_0>0$ independent of $r$,
$$
 \liminf_{\ell\to\infty}\liminf_{T\to\infty}
 \frac1{r+1}\sum_{j=r}^{2r}
 \int p(t_1)p(t_2)\,C_{\ell,T}(jb,\,2b+t_2-t_1)\,dt_1dt_2
 \ \ge\ c_0 r^{-2}.
 \tag{2}
$$
The assertion is averaged in displacement and in a fixed window of positive Euclidean times. It makes no assertion for a single character, single unsmoothed point or arbitrary exterior conditioning. In particular it uses no stress gap. This permits first sending $T\to\infty$ to obtain the exact ground projector. All auxiliary current cutoffs go away at fixed $\ell,T$, before either of those limits.

## Positive canonical history

All identities below concern the ordinary canonical history. They need no normalization of a separately constructed geometric determinant.

* Use [the smooth finite window](gauge.md) with current coefficients $w_R(n)$, square coefficients $w_R(n)^2$ equal to one on $|n|\le R$ and zero on $|n|\ge2R$, and the correspondingly weighted common subtraction $C_R$. Denote the ordinary Hamiltonian by $H_{1,R}$, and the Hamiltonian with two independent identical fermion copies coupled to the **same** gauge field by $H_{2,R}$, with subtraction $2C_R$. These are intermediate continuum operators. The heat traces with fixed bounded insertions converge at fixed positive lengths as $R\to\infty$ by the current form tail and [trace bound](regulator.md). For the two-copy tail the diagonal current has level $2N$. The free energy dominates its Sugawara energy, or one can just bound the two annihilation columns separately.
* Let $\mathbb P$ be the normalized pure radial heat loop law, with independent current drivers and the residual torus Haar seam. The radial trace is $Z_{\rm rad}$. At each fixed $R$ let $K_R$ be the closed fermion history trace times $e^{TC_R}$. For any bounded packet insertions use the same history, with those insertions inside the fermion trace. The fixed-cutoff identities are
    $$
    \mathbb E K_R=Z_{1,R}/Z_{\rm rad},\qquad
    \mathbb E K_R^2=Z_{2,R}/Z_{\rm rad},\qquad
    Z_{q,R}=\operatorname{Tr}e^{-T H_{q,R}} .
    \tag{3}
    $$
    The corresponding expectation of the inserted history equals the inserted canonical trace divided by $Z_{\rm rad}$. The fixed-window proof below gives this version of the [earlier temporal argument][time]. The two-copy identity uses just one radial path and one residual Gauss integral, not a product of two projected traces. The white contraction of the two-copy infinitesimal generators is the square of the **sum** of their currents. The divergent central scalar is exactly doubled. One can first work with a common regular-wall killing domain and finitely many packet profiles. The time slices are rotor heat, covariant free fermion heat and real Gaussian current kicks. The wall exhaustion uses the scalar rotor and the spatial limit uses the centered current tail. At fixed $R$ bounded Wilson packets are bounded multiplication fields in the holonomy chart. The heat-product bound with bounded insertions permits their norm-converging sums.
* In temporal gauge on a proper prefix the history is continuous in time, smooth in space at fixed $R$, with a genuine smooth-loop transition at the time seam. Use smooth approximants in time first if needed. At fixed $R$ the enhanced time drivers give the same limit in this frame, including their coupled rotor, by [the curvature calculation](gauge.md) and the fixed-window time argument below. Normal ordering and frame scalar terms are identical in the inserted and uninserted traces.

### Verification at fixed spatial cutoff

One can connect the closed traces in (3) to a single common radial bridge directly. On a compact regular killing domain use a time mesh with scalar killed rotor kernel $p_\delta(h,h')$, a frozen free heat $e^{-\delta F(h)}$ and successive real independent kicks $\exp(i\Delta W_j Q_j(h))$ for each of the finitely many coordinate currents. Include all soft directions. Use the paired real quadratic form on the full fiber before the final residual projection. Each coordinate average is $e^{-\delta Q_j(h)^2/2}$, or the same function of the sum for two copies. The closed-form product formula thus identifies the averaged strong limit as the desired heat. For clarity this product formula for any finite number of nonnegative self-adjoint factors $A_j$ follows from a resolvent estimate. Shift the free lower bound first. Put $U_j=e^{-sA_j}$, $F=U_k\cdots U_1$, $u_s=(1+(1-F)/s)^{-1}v$ and $u_{s,j}=U_j u_{s,j-1}$ starting at $u_s$. Then
$$
 2\operatorname{Re}\langle u_s,(1-F)u_s\rangle
  =\|u_s-Fu_s\|^2+
           \sum_j\|(1-U_j^2)^{1/2}u_{s,j-1}\|^2 .
$$
Thus the intermediate vectors have the same weak limits, since each step difference is $O(\sqrt s)$. Each column $(1-U_j^2)^{1/2}u_{s,j-1}/\sqrt{2s}$ is bounded and has weak limit $A_j^{1/2}u$ on a weakly convergent subsequence by testing bounded spectral windows. The same holds with $(1-U_j)^{1/2}/\sqrt{s}$. Test $(1-F)u_s=\sum(1-U_j)u_{s,j-1}$ on the common form domain, distributing the last square roots to both sides. This yields the form-sum resolvent equation. The norm identity and lower semicontinuity imply strong convergence of $u_s$ to that resolvent vector. The contraction semigroup approximation theorem gives convergence for the exponentials of $(F-1)/s$. At $s=t/n$ their difference from the $n$th powers on a common form vector $w$ is at most $\sqrt n\|(1-F)w\|=o(1)$ by Poisson summation of the exponential series and spectral domination for each factor. Density gives the assertion.

The sum of the vector squares is residual invariant even if individual ordered kicks are not. All scalar restorations remain outside this calculation.

For a segment of positive length $t$ composition gives $p_t(h,h')$ times conditional expectation under the scalar bridge and the independent kicks. At fixed continuous bridge the current profiles are deterministic, continuous in time with every spatial derivative bounded on the killing domain. The ordered left-endpoint increments converge to the loop flow with the Stratonovich correction in the group coordinate. To see this in matrix coordinates, Taylor expand each kick to second order. Replacing squared increments by $\delta$ and dropping unequal-coordinate products costs a martingale of total second moment $O(\delta)$ in each fixed spatial Sobolev norm, using the product rule and bounded finite moments of derivatives by the linear differentiated recursions. Third-order remainders cost $O(\sqrt\delta)$ in $L^1$. Stability of the resulting Itô scheme follows by the isometry and Gronwall, with an additional error tending to zero by time continuity of the profiles. The same estimates induct on spatial derivatives. The frozen bridge coefficients require no differentiability in time. This proves convergence in probability uniformly in time in each fixed spatial smooth norm. Jointly with a random radial path this is precisely the Itô flow driven by independent coordinate noises with their Lie-group correction. Mixed radial and current brackets vanish.

Rotate all kicks to the end. The conjugated free forms then converge uniformly in time relative to the free form shifted positive. Indeed the difference is a smooth current and a scalar controlled by the spatial loop norm and the bridge coefficients. On each subsequence with pathwise convergence the forward and backward energy estimates, or integration of the form difference between forward and backward contractions, give operator-norm convergence of the heat products. In detail on each convergent realization the transformed forms have a common lower bound $cD_0-C$ and differences bounded in polarized form norm by $\epsilon_{MN}\to0$ relative to $D_0=1+L_{0,R}+L_{0,L}$. For the frozen evolutions $U_N$ the bound $\int_0^t\|D_0^{1/2}U_N(r,0)y\|^2 dr\le C_t\|y\|^2$ follows by differentiating the squared norm on the steps, also backwards for the adjoint. Differentiate the matrix element between $U_M(t,r)^*x$ and $U_N(r,0)y$ on the common refinement. Cauchy–Schwarz gives an operator-norm difference at most $C_t\epsilon_{MN}$. The constants in this deterministic step may depend on the fixed path. The endpoint loop acts strongly with strongly convergent adjoint. For domination and trace-ideal convergence use the product bound on exterior powers. The first $n$ singular values have product bounded by $\exp(Ctn-ct\sum_{j\le n}\lambda_j)$ with $\lambda_j$ the ordered free grades, by the uniform lower bound $F(h)\ge c L_0-C$ and invariance under the kicks. Hence the $n$-th singular value is at most $\exp(Ct-ct\lambda_{\lceil n/2\rceil}/2)$, summable for each fixed $t>0$. This also justifies passage through the strong endpoint factor by finite-rank approximation. Thus segment kernels converge in Hilbert–Schmidt norm in the two rotor variables and fiber indices by domination by $C_t p_t$. Two positive segments suffice for taking the trace with bounded endpoint insertions. Gluing the conditional bridges gives exactly the scalar heat loop and **one** residual Haar integration. The bound also handles arbitrary finitely many separated insertions by splitting into segments. Exhaust the regular domains by the wall estimate in [the temporal limit][time], or dominate the omitted paths by this same uniform heat bound times the scalar loop exit probability. The killed forms converge by the interior core in [regulator](regulator.md), with a common Dirichlet and occupation heat tail. On paths the probability of reaching the removed wall layers tends to zero by the two half-prefix estimates in [gauge](gauge.md) with cyclicity, also at fixed positive lengths using a size-dependent kernel bound. This proves the fixed-cutoff assertions for (3) before convergence in $R$.

### Positivity and the chiral inverse

Use (9) of [regulator](regulator.md). At fixed history, every massless free heat step and real vector rotation acts by
$$
 Z\longmapsto V Z V^*
$$
with an even one-hand operator $V$, including the real vacuum scalar split equally. This follows by exponentiating the two free energies and the vector current difference. The residual Cartan seam has the same property. For the continuous history choose any one-hand lift of the final smooth loop, locally in the loop variable, after rotating all intermediate steps into the free heat. Its phase cancels between the hands. There is no need for separate convergence of any sequence of unpaired random chiral phases. These are genuine paired implementations and the scalar $e^{TC_R}$ is common. Positive heat length gives trace-class chiral products by the same exterior-power bound. On a type-I summand of the hand the superoperator trace is $|\operatorname{Tr}V|^2$, by matrix units. For odd $d$ sum the two contributions. They agree because the grading exchanges the summands, and the product is even. Hence $K_R\ge0$ on every history.

For real legs $A_1,A_2$ the mass insertion acts as $Z\mapsto-A_i\alpha(Z)A_i$. Two such insertions interspersed with the even heat and rotation steps give the same congruence with
$$
 V_{\rm ins}=V_3 A_2 V_2 A_1 V_1
$$
in place of $V$. Both signs cancel, including the grading on the two sides of the inner $A_1$. Thus the corresponding trace is a squared modulus, also at zeros of $K_R$. Summing the positive test weights gives the positivity for (1). This argument does not assume a choice of the phase of a chiral determinant or a decomposition into primary conformal channels.

When $K_R>0$ the ratio of inserted and uninserted one-hand traces is the chiral Green form on these two legs. To verify this, rotate all kicks into the terminal transition and use (1) of [gauge](gauge.md). Move the insertions with the same spatial gauge action. First approximate this continuous temporal-gauge spatial connection in time by piecewise constant smooth spatial coefficients. For each such history use the ordinary one-hand trace with two field insertions and antisymmetric time ordering, divided by the uninserted trace. If $d$ is odd use the sum of the two chiral summand traces for this calculation, so cyclicity also holds when moving an odd operator. The even products with zero or two insertions give the same ratio in both summands. For a smooth test leg inside a constant time segment, differentiation under the trace gives the one-particle covariant chiral operator by the quadratic CAR commutator. One may differentiate away from the segment ends and coincidence first, where positive heat regularizes on both sides of the varied insertion. The kernel is continuous across the interior mesh cuts in the test-packet sense, and its jump at coincidence is the identity by the anticommutator. Cyclicity gives the minus sign in the temporal spin transition, including the actual final color rotation. Thus the distributional equation has exactly the delta source.

The trace bound before division is $C_{\ell,T}\|f\|_2\|h\|_2$ uniformly in the placement of the two smeared insertions, by heat Hölder with exponents using the fraction of the total length of each free heat segment and unitarity of the rotations. The real scalar conventions are fixed at this cutoff. The continuous history satisfies the same identity by convergence of the segment products on positive intervals and dominated convergence of the weak equation. The denominator converges to a nonzero number on the history in question. Thus the kernel is bounded as a spacetime $L^2$ operator, with a history-dependent bound. Transposition gives $G_A(z,w)=-G_A(w,z)^t$, yielding the second inverse equation for the orthogonal connection. Equivalently use the index-zero torus chiral operator. For $H_R=-(i/2)\int\psi^t D_x\psi$ one has $[H_R,\psi]=iD_x\psi$. Thus $(\partial_t-iD_x)G=\delta$, and with $z=t-i x$ the operator is $2\bar D$ with pole $1/(2\pi(z-w))$. The boundary condition is $G(0,w)=-\operatorname{Ad}(r q_R(T)^{-1})G(T,w)$ for the actual residual rotation $r$. Local frames and smooth approximations in this original gauge are valid at fixed $R$. The trace-ratio identification uses the conjugated insertions with their original Wilson transport, so the inverse is evaluated in the two real parallel frames.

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
Indeed Jensen under $\nu_R$ and (3) give the upper bound $\log(Z_{2,R}Z_{\rm rad}/Z_{1,R}^2)$. After the $R$ limit and then division by $T$ and the $T$ limit this is bounded by $2E_1(\ell)-E_2(\ell)$, since the radial generator has bottom zero. The one-copy upper bound follows from (18) and the independent-copy trial in [arc](arc.md). The same fixed-workspace lower bound (17) there gives $E_2\ge-C\ell$ for the two-copy current with doubled subtraction. One may alternatively use (2) of [response](response.md) with the summed occupation columns, retaining all low positive electric squares and taking the high split large enough to absorb a small fraction of the free grade. Thus (5) uses no estimate on an inserted determinant divided by a small uninserted determinant.

In a prefix of length $T/2$ tile a rectangle with disjoint squares of side $b$ in the parallel coordinates, leaving the gauge seam out of the squares. For definiteness use a fixed fraction of the spatial circumference away from a cut. The number $n$ of boxes obeys $n\ge c\,\ell T/b^2$ for the large lengths here. At the bottom of each time row reset the spatial connection to zero on each interval of that row by the actual spatial transport, independent of subsequent times. Use temporal gauge in the box. Call a box good if its canonical enhanced axial connection, rescaled to unit coordinates, lies inside a small fixed ball of the axial rough-additive norm in [Chevyrev–Klose–Mohamed][ckm], with some $11/24<\alpha<1/2$. Use a ball strictly inside the small-data hypothesis of their Theorem 6.1.

Under the *unconditioned* radial process the limiting enhanced connections on any fixed finite grid of such boxes are independent copies of the axial lift with white curvature of strength $gb$ on a unit box. The proof for the same cutoff, the same radial diffusion and the actual bottom transitions is in [gauge](gauge.md). Independence is asserted only after taking $R\to\infty$ at fixed $\ell,T$. In particular it is never assumed conditional on a future gauge frame.

By scaling of white curvature and of the two lift levels the limiting probability $p_b$ of missing a strictly smaller good ball tends to zero as $b\downarrow0$. For $\varepsilon=1/100$ the probability of at least $\varepsilon n$ bad boxes is at most $2^n p_b^{\varepsilon n}$ in the upper limit, by the closed complement test and independence. On the ordinary rotor loop the law of this prefix is bounded by a constant times the unconditioned one by [the rotor prefix estimate](gauge.md). The bound is uniform for large $g^2\ell T$ by heat-kernel convergence to Haar. Thus the upper limit of the bad-event probability under $\mathbb P$ is at most $C e^{-c_b n}$, with $c_b$ arbitrarily large for small $b$. For any event $D$,
$$
 \nu_R(D)\log(1/\mathbb P(D))\le D(\nu_R\Vert\mathbb P)+\log2 .
$$
Choose a single $b$ sufficiently small, then $\ell$ large, $T$ sufficiently large for that $\ell$, and finally $R$ sufficiently large at those fixed sizes. By (5), with $\nu_R$ probability at least $1/2$, **at least $99\%$ of the boxes are good**. This gives a high fraction of boxes for the ordinary fermion-weighted history. It makes no assertion about a fixed exterior, large Wilson loops, or pointwise domination between twisted sectors.

## From a point to a bounded packet

Choose $3/4<\beta<6\alpha-2$, decreasing the original ball radius as needed. On a good box [Chevyrev–Klose–Mohamed, Theorem 6.1 (i)–(iii)][ckm] gives an interior unitary gauge with bounded $\Omega^1_\beta$ norm. This norm includes the bound $|\int_\gamma B|\le C|\gamma|^\beta$ on short line segments, their equation (18). Two specific consequences suffice.

* In the protected interior $B$ is bounded in $C^{\beta-1}$ as a distribution. Indeed on each horizontal or vertical line the corresponding component has a primitive of Hölder exponent $\beta$ uniformly. Integrating by parts on each such line against a rescaled unit test of radius $l$ bounds its value by $C l^{\beta-1}$, after subtracting a constant primitive. This also follows by smooth approximation.
* The horizontal parallel transport in this unitary gauge has bounded $C_x^\beta$ norm, uniformly on the protected region, by the one-dimensional Young equation for the bounded primitive, since $\beta>1/2$. For smooth approximants this is the actual transport. The continuous rough gauge transformation identifies it with the original parallel frame up to endpoint rotations. The combined frame, not the gauge transformation alone, is what is used here.

On a smaller fixed disk the equation $\bar\partial U=-B_{\bar z}U$ has an invertible frame with uniformly bounded $C^\beta$ norm and inverse. In unit coordinates rescaling to radius $l$ gives a $C^{\beta-1}$ bound of order $l^\beta$ for the rescaled coefficient. Multiplication by a $C^\beta$ function is bounded in this space because $2\beta>1$. In the unit disk multiply the rescaled coefficient by a smooth cutoff equal to one on the middle disk and apply the Cauchy transform. Its local $C^{\beta-1}\to C^\beta$ bound follows by the dyadic annulus estimate (the inverse symbol on frequency $2^j$ has integrable rescaled kernel of size $C2^{-j}$), with bounded low-frequency kernel after localization. The negative Hölder norm here can equivalently be tested by smooth unit bumps rescaled to each small radius. Thus the map $U\mapsto 1-\bar\partial^{-1}(\chi B_{\bar z} U)$ contracts near the identity for a uniformly small radius, giving the frame with bounded inverse. Normalize the determinant by the holomorphic root, since the connection is traceless. The radius and constants may depend on $b$ and $g$, not on $\ell,T,R$ or the particular pair of good boxes.

Choose two good boxes with disjoint time projections and respective centers $z_0,w_0$. On the two smaller disks the kernel $U_z(z)^{-1}G_A(z,w)U_w(w)$ is holomorphic in both variables. This follows from the two inverse equations, also using skew transposition in orthogonal frames. Reproduce its central value by integrating against fixed smooth radial unit-mass weights separately on the two disks. Transform locally to the horizontal parallel frames of (4). The coefficient at each endpoint is a product of bounded center matrices, one inverse holomorphic frame or its dual, horizontal transport, and the smooth weight. Its $L^2_t H^s_x$ norm is bounded uniformly by the two Hölder estimates and $\beta>s$. Choose the disks so $\chi=p=1$ throughout their supports. Cauchy–Schwarz in the two time variables and Fourier duality in each space variable prove
$$
 \int p(t_1)p(t_2)\,(\text{expression (4) at the shifted times})\,dt_1dt_2
       \ \ge\ c_b'\|G_A(z_0,w_0)\|_{\rm HS}^2.
 \tag{6}
$$
For rigor in this change of frame, at fixed $R$ and $K_R>0$ first approximate the original connection in local temporal charts by time-smooth ones respecting the actual seam transition. Extend in time using the actual affine transition of (1) of [gauge](gauge.md). Unit-mass convolution in time commutes with that time-independent affine change and keeps the seam exact. The convergence on compact charts is in $C_t^\delta C_x^k$ for every fixed $k$ and any $\alpha<\delta<1/2$, by finite-driver regularity. Perform the bottom transport reset on the approximants. Their ordinary line integrals and areas converge in the axial norm of exponent $\alpha$, so the good-box estimates apply with the reserved radius margin. Indeed for a coefficient difference of time Hölder exponent $\delta$ the line-increment difference is bounded by its norm times $|I|^{1-\delta}\operatorname{Area}^\delta$ by Hölder on the horizontal projection $I$, and the area difference gains a further factor $|I|$ with the uniform coefficient bounds. Prove (6) there first. In the original unitary frames the elliptic inverses converge in operator norm by the bounded perturbation resolvent identity. Interior holomorphic frames for these original continuous coefficients and reproduction away from the diagonal also give convergence at the center pairs. Equivalently use the two local inverse equations and interior elliptic estimates. The time-separated packet integrals converge by the same local bounds, since at fixed $R$ and positive separation the compact set is away from the diagonal. This avoids taking a product with a negative-regularity connection in the Green identity. This is an inequality of ordinary conditional kernels. The test operator on the left has not been allowed to depend on the gauge field apart from its prescribed Wilson transport. The use of both spatial coordinates in the norm avoids a rank-one test adapted to a background.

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

Take displacement $(jb,2b)$ in spatial and time coordinates, $r\le j\le2r$, with $\ell>100rb$ and $r$ large depending on $d$. For each initial cell at most $d(2\delta r+2)$ sample points are within $\delta rb$ of any zero, for a fixed $\delta=1/(100d)$. Outside this exceptional set each near ratio in (7) is at least a positive rank-dependent constant by $|w-\xi_i|\le|z-\xi_i|+|z-w|$. Thus on at least $90\%$ of the displacements from **each** initial center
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

## A finite polar test of the invariant projection

Suppose $\beta_0=0$. We show directly that the spatially invariant projection of $A(0)\Omega$ vanishes. This proof uses only finite-circle polar comparison, the physical-band tangent estimate and the aligned blocks. In particular it does not require the charged joining or a decomposition of infinite-volume phases.

Write $Z=U P$ for a homogeneous finite-circle amplitude and $D=|Z^*|$. Use the trace-class filters $\eta_Q(p)=Q^2/(p^2+Q^2)$ increasing to one, with $\sqrt{\eta_Q}$ on each leg. The [finite polar identity](response.md) (12)–(13) makes both moduli neutral. In a sequence of states with energy excess $o(\ell)$ their mean excesses are $o(\ell)$ as well. Statements for mixed states use decomposition into charges and parities first, which preserves all tests here, followed by the linear inequalities averaged over a pure decomposition. For a single real Wilson packet $f$ in (1) the reflected diagonal of $Z$ is bounded in modulus by
$$
 \tfrac12\big(\Gamma_f(P)+\Gamma_f(D)\big),\qquad
 \Gamma_f(X)=\sum_a\|X^{1/2}\psi(f_a) X^{1/2}\|_2^2
$$
with the common mass normalization. This is Hilbert–Schmidt Cauchy–Schwarz in the polar identity, also for an odd amplitude since its grading contributes only a sign. Here $f_a$ includes transport of the color basis and the expression includes integration over the holonomy. The positive band sum $\Gamma_Q(X)$ divided by length tends to zero for either modulus, at each fixed $Q$. Indeed the negative of this quantity is the filtered neutral response. The uniform tail in [the tangent estimate](response.md) (9)–(10) bounds its limsup in absolute value at a large band by an error tending to zero with that band, since $\beta_0=0$ and the diagonal is positive. Monotonicity gives the conclusion at every smaller band. Equivalently apply this argument to any subsequence realizing a nonzero limsup. The same proof applies to the averaged ensembles.

Let $f_{x,a}$ be the packet translated to $x$. At each holonomy
$$
 \int_0^\ell\sum_a |f_{x,a}\rangle\langle f_{x,a}|\,dx
       \le\|f\|_1^2\,1
$$
by the unitary spatial transports and Young's inequality for the periodized absolute value. Apply the square root of the band filter on both sides. The resulting integrated Gram functional is bounded by $\|f\|_1^2\Gamma_Q(X)$ by positivity. Removing the filter on each leg costs $O_f(Q^{-1})$ uniformly in $\ell$ by $\|(1-\sqrt{\eta_Q})f_{x,a}\|_2\le C\|f'\|_2/Q$ for the covariant derivative of the transported packet and the CAR norm. Thus the expectation of a full spatial average of (1) in any such sequence tends to zero, taking finite sums first and then using the absolute norm tail. This includes any fixed real-time average with a smooth compact filter of integral one, since time evolution preserves the excess. The assertion holds without first imposing a translation symmetry on the state.

For a fixed real-time smoothing $A^u$ let $C_R=R^{-1}\int_0^R A^u(x)\,dx$ on a circle of length $R$. Both $C_R$ and $[H_R,C_R]$ are bounded uniformly in $R$ by the filter and its derivative. Use the [aligned block](arc.md) density $\sigma_R$ of energy at most $e_*R+C$ representing $\omega$ on an interval of length $R-O(1)$. Put $D_\pm=1\pm\epsilon C_R$ with $\epsilon$ fixed so that $D_\pm\ge1/2$. The normalized $D_\pm\sigma_R D_\pm$ have $o(R)$ excess. Indeed for $G_R=1+H_R-E_R$ the commutator with $G_R^{1/2}$ is uniformly bounded by integration of $t^{1/2}(G_R+t)^{-1}[G_R,D_\pm](G_R+t)^{-1}$ over $t>0$, divided by $\pi$. Apply the preceding mean assertion to these two states and undo their bounded normalizations. Subtraction gives
$$
 4\epsilon\operatorname{Tr}\sigma_R C_R^2\longrightarrow0 .
$$
In the interior the complete two-point expectations are those of $\omega$ by propagation. The two edge strips cost $O(1/R)$ in the averaged square. The spatial mean theorem therefore gives $\|1_{\mathsf P=0} A^u\Omega\|^2=0$. Approximate a time delta by the smoothings and use strong continuity. This proves $1_{\mathsf P=0}A\Omega=0$.

## Application of the stress gap

Assume now the stress gap derived from [the null comparison](null-current.md) and [vacuum](vacuum.md). For precision, the stress gap implies uniform rapid decay of the bounded packet correlation at the displayed **fixed** positive Euclidean times. For local bounded smooth finite packet sums use a momentum plateau as in [the translation Ward argument](null-current.md) (2), subtracting a distant translated copy to give zero mean. Smooth in real time on a scale proportional to the spatial distance $x$ with a compactly supported filter of integral one. For all real time differences $|u|\le x/4$ the plateau margins can still be chosen proportional to $x$, by exact propagation. Differentiate only the scalar $\langle\Omega,e^{is\tau_t P(f)} B e^{-is\tau_t P(f)}\Omega\rangle$ at $s=0$ with $B=A(x)\tau_u(A(0))$. The plateau action implements the spatial derivative up to orientation on the first factor and fixes the second. Only $\Omega$ needs to be in the zero-mean generator domain. The time filter on this derivative now acts on the vector $\tau_t(P(f))\Omega$. Its vacuum bound is $O_n(x^{-n})$ for every $n$ by the stress gap and (7) of [vacuum](vacuum.md). The constants involve just the **operator norms** of the two packets. Integrate this derivative at fixed $u$ out to spatial infinity. The spatial mean theorem fixes the constant to zero, also with the time shift. The result is uniform on that cone, and extends by norm convergence to (1). Finally choose a smooth function on the real energy line equal to $e^{-tE}$ for $E\ge0$ and cut off below $-1$. Its Schwartz bounds are uniform over the indicated compact positive time interval. Fourier inversion expresses the Euclidean correlation by a rapidly decaying convolution of the real-time correlations. For $|u|>x/4$ use only the operator norm. The result is $O_n(x^{-n})$ for every $n$, contradicting (2). Therefore
$$
 \boxed{\beta_0<0}
$$
given the preceding regulator, history, tangent and stress lemmas. In particular, a nonzero response here has not been inferred from a finite-volume mass derivative, an assumed gapped infrared theory or an exchange of the mass and volume limits.

[ckm]: https://arxiv.org/html/2607.22236v1#S6
[time]: https://github.com/TheorySwampland/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/fixed-current-time-limit.md
