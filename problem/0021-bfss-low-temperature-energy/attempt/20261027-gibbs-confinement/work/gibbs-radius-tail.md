# Actual Gibbs radius tail

## Status and input

This note proves a new deduction for the original scalar-regulated BFSS Hamiltonian: the **ordinary measured configuration radius in its actual singlet Gibbs state** is exponentially tight at speed \(N^2\), with a confinement radius proportional to the inverse mass and constants uniform under mass removal after rank. The proof uses a scalar weighted eigenfunction identity and the already recorded extensive heat bound. It does not replace the interacting state by a frozen, angular, or auxiliary BMV law.

The Hamiltonian, scalar regulator, singlet projection, coupling \(g_N^2N=1\), and energy zero are those of [the cache problem](../../../problem.md). The analytic input is the research record [extensive global heat](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/extensive-global-heat.md), at source commit `104716666422a5bb310d009b335baf713fea58a5`. That input is adopted with its stated hypotheses and research-record evidence status; this note is not a separate certification of its long heat-cover argument. The weighted eigenfunction estimate below is independent of that heat-cover argument. The planar consequences use its extensive bound explicitly.

The older unit already proves a fixed-mass actual Gibbs Gaussian tail and a hard-wall core reduction in [radial core reduction](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/radial-core-reduction.md). Its displayed constants behave as \(C_0(\beta,m)=O_I(m^{-2}+\log(1/m))\) and \(q_{\beta,m}\asymp_I m^2\) as \(m\downarrow0\). Thus the sufficient radius furnished by that estimate grows as \(\sqrt N/m^2\), and the note explicitly does not obtain a mass-uniform core. The new contribution here is the sharper radius \(\sqrt N/m\), with mass-independent exponential constants after rank, an actual exponential moment, and the diagonal confinement estimate below. The old fixed-mass confinement claim is not being asserted as new.

The newer source [global angular heat](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/global-angular-heat.md) obtains this inverse-mass scale for variational near-maximizers and explicitly distinguishes it from an actual Gibbs spatial probability estimate. The argument below transfers that scale to the actual measured law. The source [radius moment transfer](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/radius-moment-gibbs-transfer.md) controls polynomial moments by a radial contact identity; the present estimate supplies an actual exponential moment.

No fixed-mass full-sequence planar pressure or energy limit is proved. No scalar-mass-removal energy limit or low-temperature coefficient is evaluated.

## Convention

On the physical singlet Hilbert space, write

\[
H=H_{N,m}=H_{N,0}+m^2W,
\qquad W=\frac N2|X|^2,
\qquad H_{N,0}\succeq0,
\qquad m>0.
\tag{1}
\]

Here \(|X|^2=\sum_I\operatorname{Tr}X_I^2\), and the Cartesian kinetic coefficient is \(1/(2N)\). The complete fermionic multiplication term is retained. Put

\[
Z(\beta)=\operatorname{Tr}_{\rm phys}e^{-\beta H},
\qquad \rho_\beta=Z(\beta)^{-1}e^{-\beta H},
\qquad y=\frac{|X|}{\sqrt{2N}},
\qquad U=\frac{m^2W}{N^2}=m^2y^2.
\tag{2}
\]

Expectations of nonnegative functions of \(W\) are ordinary spectral-measure expectations in \(\rho_\beta\), interpreted by monotone truncation when necessary. In particular, \(U\) here is the measured multiplication observable; it is not the auxiliary scalar variable in a BMV representation.

At positive mass the physical operator has compact resolvent and finite heat trace. Its eigenvalues are strictly positive: if \(H\psi=0\), then (1) forces \(\langle\psi,W\psi\rangle=0\), and an \(L^2\) vector supported on \(X=0\) is zero. This observation is only used to divide by an individual eigenvalue in the proof.

## Weighted eigenfunction theorem

**Theorem 1.** Let \(\psi\) be a normalized physical eigenvector of \(H\) with energy \(E>0\). For every \(0<\theta<1\),

\[
\boxed{
\left\|e^{\theta Nm|X|^2/2}\psi\right\|^2
\le 2\exp\!\left(\frac{4\theta}{(1-\theta^2)m}E\right).
}
\tag{3}
\]

This estimate uses positivity of the complete physical massless operator. It requires no pointwise positivity of its matrix-valued potential.

**Proof.** For \(L>0\), define the gauge-invariant bounded Lipschitz weight

\[
\phi_L(X)=\min\left\{\frac{\theta Nm}{2}|X|^2,L\right\}.
\tag{4}
\]

For each fixed \(L\), both \(e^{\phi_L}\) and its first derivatives are bounded. Multiplication therefore preserves the physical form domain. This can be verified directly from the product rule for the original first-order supercharges; the multiplication is gauge invariant, so it also preserves the singlet constraint. The mass term splits in the same form domain. Smooth approximations to (4) yield the same identity if one prefers smooth multipliers.

The scalar weighted IMS identity and the weak eigenvalue equation give

\[
q_H[e^{\phi_L}\psi]
=E\|e^{\phi_L}\psi\|^2
+\frac1{2N}\int |\nabla\phi_L|^2e^{2\phi_L}|\psi|^2\,dX.
\tag{5}
\]

All potential terms commute with the scalar weight, including the complete fermion matrix. Equation (5) can equivalently be obtained by comparing \(q_H[e^{\phi_L}\psi]\) with \(\operatorname{Re}q_H(\psi,e^{2\phi_L}\psi)\). Since \(H_{N,0}\succeq0\) and

\[
\frac1{2N}|\nabla\phi_L|^2
\le \frac{\theta^2Nm^2}{2}|X|^2
=\theta^2m^2W,
\]

we obtain

\[
\int\bigl[(1-\theta^2)m^2W-E\bigr]
e^{2\phi_L}|\psi|^2\,dX\le0.
\tag{6}
\]

Set

\[
R_E^2=\frac{4E}{(1-\theta^2)Nm^2},
\qquad \delta(\theta,m)=\frac{4\theta}{(1-\theta^2)m}.
\tag{7}
\]

On \(\{|X|\ge R_E\}\), the bracket in (6) is at least \(E\). On the complementary ball it is at least \(-E\). Hence

\[
\int_{|X|\ge R_E}e^{2\phi_L}|\psi|^2
\le\int_{|X|<R_E}e^{2\phi_L}|\psi|^2
\le e^{\theta NmR_E^2}
=e^{\delta(\theta,m)E}.
\tag{8}
\]

The same final bound applies to the inner integral. Summing the two regions gives the right side of (3), uniformly in \(L\). Monotone convergence as \(L\to\infty\) proves (3). In particular, the exponential integrability was established by the truncated argument, not assumed in applying (5). \(\square\)

## Exact thermal moment comparison

**Corollary 2.** If \(\delta(\theta,m)<\beta\), then

\[
\boxed{
\left\langle e^{\theta Nm|X|^2}\right\rangle_{\beta,m}
\le 2\frac{Z_{N,m}(\beta-\delta(\theta,m))}{Z_{N,m}(\beta)}.
}
\tag{9}
\]

Indeed, expand the nonnegative expectation in a physical energy eigenbasis, apply (3) separately to every eigenvector, and sum. Tonelli's theorem applies to the nonnegative summands. This is an inequality for a heat trace with a spatial insertion, rather than an invalid operator-monotonicity claim for exponentials.

For \(0<m\le1\), there is a useful mass-independent source coefficient. Define

\[
a_\beta=\min\{1,3\beta/16\},
\qquad \theta=\frac{a_\beta m}{2}.
\tag{10}
\]

Then \(0<\theta\le1/2\), and

\[
\delta(\theta,m)
=\frac{2a_\beta}{1-a_\beta^2m^2/4}
\le\frac83a_\beta\le\frac\beta2.
\tag{11}
\]

Since \(H\succeq0\), its heat trace decreases with inverse temperature. Equations (9)–(11) therefore give the exact finite-rank estimate

\[
\boxed{
\left\langle e^{a_\beta m^2W}\right\rangle_{\beta,m}
\le 2\frac{Z_{N,m}(\beta/2)}{Z_{N,m}(\beta)},
\qquad 0<m\le1.
}
\tag{12}
\]

No commutation of \(H\) with \(W\) was used. In particular, (12) is not obtained by identifying \(\operatorname{Tr}(e^{-\beta H}e^{a_\beta m^2W})\) with \(\operatorname{Tr}e^{-\beta H+a_\beta m^2W}\).

## Extensive radius tail

Fix an inverse-temperature interval \(I=[b,B]\subset(0,\infty)\), and put

\[
a_I=\min\{1,3b/16\},
\qquad q_N=9(N-1).
\tag{13}
\]

The cited extensive heat theorem and invariant Gaussian trial give, uniformly for \(\beta\in I\) and \(0<m\le1\),

\[
Z_{N,m}(\beta/2)
\le e^{C_{b/2}N^2}m^{-q_N},
\qquad
Z_{N,m}(\beta)\ge e^{-(27/2)\beta N^2}.
\tag{14}
\]

Consequently, with \(K_I=C_{b/2}+27B/2\), increased to a nonnegative constant if needed,

\[
\boxed{
\sup_{\beta\in I}
\left\langle e^{a_I N^2U}\right\rangle_{\beta,m}
\le2\exp(K_IN^2)m^{-q_N}.
}
\tag{15}
\]

Markov's inequality now yields

\[
\boxed{
\sup_{\beta\in I}
\mathbb P_{N,\beta,m}(U\ge R)
\le2\exp\!\left[N^2(K_I-a_IR)+q_N\log(1/m)\right].
}
\tag{16}
\]

Equivalently, the actual radius obeys

\[
\boxed{
\sup_{\beta\in I}
\mathbb P_{N,\beta,m}\left(
\frac{m|X|}{\sqrt{2N}}\ge R\right)
\le2\exp\!\left[N^2(K_I-a_IR^2)+q_N\log(1/m)\right].
}
\tag{17}
\]

The probability refers to measuring the original Cartesian radius in the full interacting Gibbs state. All fermions, all nine matrices, and the original physical projection remain present.

For every fixed positive mass, \(q_N\log(1/m)/N^2\to0\). Thus

\[
\boxed{
\sup_{0<m\le1}\limsup_{N\to\infty}
\frac1{N^2}\log\left[
\sup_{\beta\in I}\mathbb P_{N,\beta,m}(U\ge R)
\right]
\le K_I-a_IR.
}
\tag{18}
\]

The mass supremum in (18) is **outside** the rank limsup. In particular, \(U\) is exponentially tight at speed \(N^2\) in the ordered sense of (18). At each fixed mass, every weak subsequential limit of its actual measured law is supported on \([0,K_I/a_I]\); this support bound is only as sharp as the extensive pressure bracket used in (14).

There is also a quantitative diagonal consequence, separate from the problem's prescribed order. If \(m_N\in(0,1]\) and

\[
\limsup_{N\to\infty}\frac{\log(1/m_N)}N\le L<\infty,
\]

then the right side of (18) for that diagonal sequence is at most \(K_I+9L-a_IR\). In particular, \(\log(1/m_N)=o(N)\) preserves the same confinement exponent. This statement concerns confinement alone and does not identify diagonal energy limits with the requested ordered limits.

## Polynomial source tail

The exponential moment controls genuinely measured radius moments. For any fixed \(p>0\), \(0<\varepsilon<1\), and \(R\ge0\),

\[
u^p\mathbf1_{\{u\ge R\}}
\le
\left(\frac{p}{e\varepsilon a_IN^2}\right)^p
e^{-(1-\varepsilon)a_IN^2R}e^{a_IN^2u}.
\]

Combining with (15) gives

\[
\boxed{
\sup_{\beta\in I}
\left\langle U^p\mathbf1_{\{U\ge R\}}\right\rangle
\le
2\left(\frac{p}{e\varepsilon a_IN^2}\right)^p
\exp\!\left[
N^2\{K_I-(1-\varepsilon)a_IR\}
+q_N\log(1/m)\right].
}
\tag{19}
\]

After rank first, followed by \(\varepsilon\downarrow0\), the logarithmic tail rate is bounded by \(K_I-a_IR\), the same rate as for probability. In particular,

\[
\sup_{0<m\le1}\limsup_{N\to\infty}
\sup_{\beta\in I}\langle U^p\rangle
\le\left(\frac{K_I}{a_I}\right)^p.
\tag{20}
\]

To see (20), split the moment at any \(R>K_I/a_I\), choose \(\varepsilon\) small enough that the exponent in (19) is strictly negative, and take rank to infinity at each fixed mass. The inner contribution is at most \(R^p\). Then decrease \(R\) to \(K_I/a_I\). Thus scaled polynomial radius moments are uniformly integrable in the stated ordered sense. This does not imply a mass-independent bound for the unscaled radius \(y\), whose natural estimate retains its powers of \(m^{-1}\).

## Energy-weighted source tail

A small reserve in the inverse-temperature loss gives a useful mixed estimate without commuting the two observables. Put

\[
\widetilde a_I=\min\{1,3b/32\},
\qquad h=H/N^2.
\tag{21}
\]

The choice \(\theta=\widetilde a_Im/2\) now gives \(\delta\le b/4\le\beta/4\). For every fixed \(k>0\), summing (3) with the extra energy weight and reserving another \(\beta/4\) proves

\[
\begin{aligned}
\operatorname{Tr}\left(\rho_\beta h^k
e^{\widetilde a_Im^2W}\right)
&\le\frac2{N^{2k}Z(\beta)}
\sum_jE_j^k e^{-(\beta-\delta)E_j}\\
&\le2\left(\frac{4k}{ebN^2}\right)^k
\frac{Z(\beta/2)}{Z(\beta)}.
\end{aligned}
\tag{22}
\]

The trace in (22) is defined by its nonnegative energy-basis expansion, or equivalently by positive quadratic-form trace approximation. It is real and nonnegative although \(h\) and \(W\) do not commute. The elementary bound used is \(x^ke^{-bx/4}\le(4k/(eb))^k\).

Equations (19) and (22), with \(a_I\) replaced by \(\widetilde a_I\), control

\[
\operatorname{Tr}\left(
\rho_\beta h^kU^p\mathbf1_{\{U\ge R\}}\right)
\]

by the same exponential radius rate, multiplied by the explicit polynomial prefactors in (19) and (22). For \(k=0\) or \(p=0\), omit the corresponding prefactor. In particular, ordinary energy covariances with such exterior radius observables have exponentially small tails beyond a sufficiently large fixed scaled-radius cutoff, at every fixed positive mass. This conclusion does not require a general operator inequality such as \(W^2\preceq H^2/m^4\).

## Research consequence and boundary

The source's inverse-mass variational confinement is now accompanied by an actual full-Gibbs spatial estimate. At fixed positive mass, a sufficiently large ball \(|X|\lesssim\sqrt N/m\) captures the radius law, all its fixed polynomial moments, and the indicated energy-weighted moments with exponentially small rank error. This is a concrete input for a compact-radius thermodynamic construction and for controlling exterior observable contributions.

The estimate does not compare two different ranks or select a unique angular or matrix law inside that ball. It therefore leaves the fixed-mass full-sequence planar pressure problem intact. It also does not justify integrating (19) uniformly all the way to \(m=0\) at finite rank: the explicit factor \(m^{-9(N-1)}\) remains, and changing the order of mass integration and rank limit would require additional control. Nothing here determines the low-energy density of states, removes all possible thermal corners, or identifies the coefficient of \(t^{14/5}\).
