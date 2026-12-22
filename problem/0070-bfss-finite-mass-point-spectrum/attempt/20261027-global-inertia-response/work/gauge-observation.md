# Gauge-averaged observation of the actual BFSS low spectral space

## Result and scope

The previous batch's two-variable elliptic lift can be averaged over the entire physical gauge orbit before Cauchy--Schwarz. The resulting observation bound retains the full bosonic displacement integral

\[
\mathcal J_y(q)=\int_{U(N)}e^{-q|y-gyg^\dagger|^2}\,dg.
\]

This is an estimate for the original low spectral projection and its actual form sources. No heat-trace majorant, auxiliary covariance, or fermion-dimension factor is substituted for that projection.

The previously established orbital Ward, full-inertia determinant and Haar bounds consequently become actual source-observation estimates. The Ward version is useful on arbitrary capped tuples, including reducible ones. A more precise treatment retains the variable slice radius in the elliptic lift and improves its moment denominator from \(D+8\) to \(D+2\beta+8\), where \(\beta\) is the paid orbital exponent.

One evaluated finite-rank consequence is the following. On every measurable

\[
S\subset\{3/2\le|y|\le2,\quad \sqrt N\,\tau(y)\le2\},
\qquad \frac{|S|}{|B_{9d}(2)|}\le e^{-\kappa d},
\]

the complete actual physical spectral window satisfies

\[
\|\mathbf1_S\Pi_{[0,1]}(L_N)\|^2
\le4e^{-(\kappa-197/16)d},\qquad N\ge3.
\tag{1}
\]

There is no least-inertia hypothesis in (1). The previous ambient estimate required the larger threshold \(103/8=206/16\).

On polynomially expanding radius windows and a whole irreducible class whose normalized inertia scales with radius squared, the exact finite-rank Weyl estimate reduces the leading ambient entropy cost from \((27/2)d\log R\) to \(12d\log R\). This pays the expected one gauge-orbit dimension in the actual source observation, not only in a heat comparison.

No covering or small volume is proved here for the entire remaining interacting region. The original finite-mass positive point-spectrum question remains unresolved.

## Convention and input

Set

\[
d=N^2-1,\qquad D=9d,\qquad h=d^{-1},
\qquad L_N=-h^2\Delta+V_N\ge0,
\quad V_N=2U_N+2\Phi_N,
\]
\[
U_N\ge0,\qquad \|\Phi_N(y)\|\le4\sqrt2|y|,
\qquad \Pi_E=\mathbf1_{[0,E]}(L_N).
\tag{2}
\]

These are the original native physical operator and bound, as fixed in the source
[actual bridge](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-actual-heat-source-bridge.md).
The two-variable lift and its beta moment calculation were proved in the previous attempt's [volume-observation note](https://github.com/TheorySwampland/research-atlas-cache/blob/0e191fbb6a7b186836e88be76dfe007ab6f5dd20/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-cap-free-source-geometry/work/volume-observation.md). Their gauge averaging is the new step here.

For \(y=(y_i)_{i=1}^9\), write

\[
\Lambda_y=\sum_i\operatorname{ad}_{y_i}^{*}\operatorname{ad}_{y_i},
\qquad L_y=\|\Lambda_y\|,
\qquad r=|y|,
\]
\[
D_y(g)=|y-gyg^\dagger|^2,\qquad
\mathcal J_y(q)=\int e^{-qD_y(g)}\,dg.
\tag{3}
\]

The integrand is central-phase invariant, so the \(U(N)\) and \(SU(N)\) integrals agree. Gauge equivariance of a physical vector implies invariance of its fermion-fiber norm, without any spatial-rotation-singlet assumption.

## Averaged local kernel

For a radius \(\rho>0\), define the nonnegative kernel

\[
K_{y,\rho}(x)=\int_{U(N)}
\mathbf1_{\{|x-gyg^\dagger|<\rho\}}\,dg.
\tag{4}
\]

Haar invariance and orthogonality of the gauge action give exactly

\[
\|K_{y,\rho}\|_{L^2(dx)}^2
=\int |B_D(y,\rho)\cap B_D(gyg^\dagger,\rho)|\,dg.
\tag{5}
\]

If the two ball centers are separated by \(\delta\), their intersection lies in the midpoint ball of radius \(\sqrt{\rho^2-\delta^2/4}\); this is the identity

\[
\frac{|x-a|^2+|x-b|^2}{2}
=|x-(a+b)/2|^2+\frac{|a-b|^2}{4}.
\]

Consequently

\[
\begin{split}
\|K_{y,\rho}\|_2^2
&\le |B_D(\rho)|
\int\left(1-\frac{D_y(g)}{4\rho^2}\right)_+^{D/2}\,dg\\
&\le |B_D(\rho)|\,
\mathcal J_y\!\left(\frac{D}{8\rho^2}\right).
\end{split}
\tag{6}
\]

The lens integral in the first line is itself a valid, sometimes stronger, quantity. The second line uses \(1-x\le e^{-x}\), retaining a convenient Laplace transform. No orbit reach, stabilizer dimension, or local gauge coordinate is needed.

## Actual gauge-weighted observation theorem

Fix \(R,s>0\), \(E\ge0\), and put

\[
W=8\sqrt2(R+s),\qquad q_s=\frac{D}{8s^2},
\qquad c_D=\frac{2(D+2)}{D+4}.
\tag{7}
\]

For every measurable \(S\subset B_D(R)\),

\[
\boxed{
\|\mathbf1_S\Pi_E\|^2
\le
\frac{c_D^2}{|B_D(s)|}
\exp\!\left[\frac{2(W+E)s^2}{h^2(D+8)}\right]
\int_S\mathcal J_y(q_s)\,dy.
}
\tag{8}
\]

The trivial bound one remains available. In particular, if
\(|S|/|B_D(R)|\le e^{-\kappa d}\) and
\(\mathcal J_y(q_s)\le e^{-\eta d}\) throughout \(S\), then

\[
\|\mathbf1_S\Pi_E\|^2
\le4\exp\!\left[
-(\kappa+\eta)d+D\log(R/s)
+\frac{2(W+E)s^2d^2}{D+8}\right].
\tag{9}
\]

### Proof

For a unit vector \(u\in\operatorname{Ran}\Pi_E\), use the actual spectral lift

\[
U(x,t)=\cosh(t\sqrt{L_N}/h)u(x),
\quad
\|U(\cdot,t)\|_2\le\cosh(|t|\sqrt E/h).
\tag{10}
\]

It remains a physical vector for every \(t\), so \(\|U(gxg^\dagger,t)\|=\|U(x,t)\|\). The equation
\((\Delta_x+\partial_t^2)U=V_NU/h^2\) and vector Kato imply that
\[
e^{\sqrt W z/h}\|U(x,t)\|
\]
is subharmonic on the radius-\(s\) ball about \((y,0,0)\) whenever \(|y|\le R\). The same statement holds with center \(gyg^\dagger\), with the identical \(W\).

Average these mean-value inequalities over \(g\), before applying Cauchy--Schwarz in \(x\). For
\(\rho=\sqrt{s^2-t^2-z^2}\), the inner slice is bounded by

\[
\int K_{y,\rho}(x)\|U(x,t)\|\,dx
\le \sqrt{|B_D(\rho)|}\,
\mathcal J_y(D/(8\rho^2))^{1/2}
\cosh(|t|\sqrt E/h).
\tag{11}
\]

Since \(\rho\le s\), monotonicity gives
\(\mathcal J_y(D/(8\rho^2))\le\mathcal J_y(q_s)\). Pull its square root out of the remaining two-dimensional integral.

The normalized disk density proportional to
\((1-\tau^2-\zeta^2)^{D/4}\) obeys the exact moment bound

\[
\mathbb E e^{A\tau+B\zeta}
\le e^{(A^2+B^2)/(D+8)}.
\tag{12}
\]

Reflection in \(\tau\) permits \(\cosh(A\tau)\) in the same bound. Its elementary beta integral and \(|B_{D+2}(1)|=2\pi|B_D(1)|/(D+2)\) yield

\[
\|u(y)\|^2\le
\frac{c_D^2}{|B_D(s)|}
\exp\!\left[\frac{2(W+E)s^2}{h^2(D+8)}\right]
\mathcal J_y(q_s).
\tag{13}
\]

Integrate over \(S\) and take the supremum over the original whole spectral subspace. This proves (8). The norm of the actual fermion-valued vector was kept throughout; no trace over its exponentially large fiber occurs.

## The slice-dependent gain

It is sometimes advantageous not to pull out \(\mathcal J_y(q_s)\) in (11). Suppose, for the point \(y\) under consideration, numbers \(C_y\ge0\), \(\beta_y\ge0\) satisfy

\[
\mathcal J_y\!\left(\frac{q_s}{1-z}\right)
\le C_y(1-z)^{\beta_y}
\quad(0\le z<1).
\tag{14}
\]

The same proof, with the disk weight exponent increased by \(\beta_y/2\), gives the refined pointwise estimate

\[
\boxed{
\|u(y)\|^2\le
\frac1{|B_D(s)|}
\left[\frac{2(D+2)}{D+2\beta_y+4}\right]^2 C_y
\exp\!\left[
\frac{2(W+E)s^2}{h^2(D+2\beta_y+8)}
\right].
}
\tag{15}
\]

Indeed the new disk weight is
\((1-\tau^2-\zeta^2)^{(D+2\beta_y)/4}\).
Its normalizing integral is \(4\pi/(D+2\beta_y+4)\), and its exponential moment denominator is \(D+2\beta_y+8\). This calculation is valid for real \(\beta_y\ge0\); it does not require an integer geometric dimension.

Thus paid orbital concentration also improves the lift's potential/energy cost, beyond the multiplicative loss in (13).

## Evaluation without a least-inertia assumption

The pinned source
[orbital Ward theorem, equation (9)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-orbit-ward-character.md)
proves for every tuple

\[
\mathcal J_y(q)\le
\left(1+\frac{2qL_y}{N}\right)^{-Nr^2/L_y}.
\tag{16}
\]

The zero tuple has value one and is handled separately. The proof is an exact group Ward identity with
\(\Delta D_y=2N(2r^2-D_y)\) and
\(|\nabla D_y|^2\le4L_yD_y\).
It contains neither a positive minimum-inertia assumption nor a fermion trace.

Set
\[
A_y=\frac{DL_y}{4Ns^2},\qquad b_y=\frac{Nr^2}{L_y}.
\]
Then (16) implies the useful instance of (14)

\[
C_y=(1+A_y)^{-b_y},\qquad
\beta_y=\frac{b_yA_y}{1+A_y}.
\tag{17}
\]

To verify it, for \(A>0\) and \(0\le z<1\),
\[
\log\frac{1+A/(1-z)}{1+A}
\ge-\frac{A}{1+A}\log(1-z).
\tag{18}
\]
Both sides vanish at zero; differentiation proves the inequality. Raising to the power \(-b\) gives (14). Hence (15), (17) give a concrete actual source bound retaining the original largest inertia and the original radius.

If \(\sqrt N\,\tau(y)\le M\), then \(L_y\le4M^2/N\), as proved by the source commutator estimate. The monotonicity of the Ward formula gives

\[
\mathcal J_y(q)\le
\left(1+\frac{8qM^2}{N^2}\right)^{-N^2r^2/(4M^2)}.
\tag{19}
\]

Equations (17)--(18) remain valid with
\[
A_y=\frac{DM^2}{N^2s^2},\qquad
b_y=\frac{N^2r^2}{4M^2}.
\tag{20}
\]
These formulas apply on the complete capped region, even with an extensive commutant.

### A finite-rank broad-region calibration

Take \(R=M=2\), \(s=3/4\), \(E=1\), and \(r\ge3/2\). Then \(q_s=2d\), and (19) becomes

\[
\mathcal J_y(2d)
\le (1+64d/N^2)^{-N^2r^2/16}.
\tag{21}
\]

For \(N\ge3\),
\(1+64d/N^2\ge521/9>e^4\). Therefore

\[
\mathcal J_y(2d)\le e^{-N^2r^2/4}
\le e^{-9d/16}.
\tag{22}
\]

The elementary certificate \(e^4<521/9\) follows, for example, from a rational Taylor upper bound. The previous native observation calibration gives its remaining cost strictly below \(103d/8\). Insert (22) into (9) to obtain (1).

This demonstrates an actual source gain on a whole annular capped geometry. It does not select a polynomial parametrization or assume that the unknown state is represented by one. Formula (15), with (20), gives a further valid improvement beyond the conservative bound (1).

## Complete inertia and irreducible evaluation

The new observer also accepts the source
[full-inertia determinant](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-full-inertia-determinant.md).
With \(T_y=q_s\Lambda_y/N\), it gives

\[
\mathcal J_y(q_s)\le
\min\left\{1,\ C_N(96)
\frac{\det(I+T_y/288)^{1/2}}{\det(I+T_y/3)}\right\},
\tag{23}
\]

\[
C_N(96)=
2e^{N^2}96^{N^2/2}
2^{N(N-1)/2}\pi^{-N/2}N^{-N^2/2}
\prod_{j=1}^N\Gamma(j).
\tag{24}
\]

Every determinant is on the complete matrix space, so commutant zero modes contribute exactly one. The substantial constant (24) must be retained. Its logarithm divided by \(N^2\) tends to \(1/4+\tfrac12\log192\). Equation (23) is useful when sufficiently many actual inertia eigenvalues are large; it is not automatically stronger than the Ward estimate.

For an irreducible tuple with \(\Lambda_y\ge\lambda_y I\) on the traceless matrix space, the global chord identity gives

\[
D_y(g)\ge\frac{\lambda_y}{N}
(N^2-|\operatorname{Tr}g|^2),
\]
\[
\mathcal J_y(q_s)\le J_N(\gamma_y),
\qquad \gamma_y=\frac{q_s\lambda_y}{N}.
\tag{25}
\]

The pinned source
[displacement theorem, equations (10)--(11)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-orbit-displacement-phase.md)
proves the finite-rank bound

\[
J_N(\gamma)\le
\min\left\{1,\
\inf_{\substack{0\le b\le\gamma\\b<1}}
\frac{e^{-bN^2}}{1-b},\
\frac{M(\gamma)^{p_N}}{N!}\right\},
\quad p_N=\frac{N(N-1)}2,
\tag{26}
\]

\[
M(\gamma)=
\begin{cases}
4e^{-4\gamma},&0\le\gamma\le1/4,\\
(e\gamma)^{-1},&\gamma\ge1/4.
\end{cases}
\]

The Weyl part of (26) follows by writing the eigenangle density as
\(\prod_{i<j}x_{ij}\), where \(x_{ij}=|e^{i\theta_i}-e^{i\theta_j}|^2\), and using
\(\sum_{i<j}x_{ij}=N^2-|\operatorname{Tr}g|^2\).
Thus every factor \(x_{ij}e^{-\gamma x_{ij}}\) is at most \(M(\gamma)\), leaving the exact \(N!\) normalization.

For fixed \(\gamma\), the same source proves
\[
-N^{-2}\log J_N(\gamma)\longrightarrow
\mathscr I(\gamma)=
\begin{cases}
\gamma,&0\le\gamma\le1,\\
\gamma-\frac{s_\gamma}{2}
+\frac12\log s_\gamma+\frac12,&\gamma>1,
\end{cases}
\quad s_\gamma=\gamma+\sqrt{\gamma(\gamma-1)}.
\tag{27}
\]
This convergence is uniform on compact coefficient intervals. The finite-rank formula (26), rather than this compact-uniform statement, should be used for coefficients growing with rank.

As one simple additional calibration, at \(R=2,s=3/4,E=1\), an irreducible region with \(N\Lambda_y\ge I\) has \(\gamma_y\ge2d/N^2\). Choosing \(b=d/N^2\) in (26) gives
\[
\mathcal J_y(2d)\le N^2e^{-d}.
\tag{28}
\]
Hence its actual observation cost is at most \(95d/8+2\log N\), rather than \(103d/8\), before spending spatial volume.

### The stronger Weyl slice estimate

If the pointwise coefficient \(\gamma_y=D\lambda_y/(8Ns^2)\) is at least \(1/4\), (26) applies throughout the disk in (11):

\[
\mathcal J_y(q_s/(1-z))
\le \frac{(e\gamma_y)^{-p_N}}{N!}(1-z)^{p_N}.
\tag{29}
\]

Thus (15) gives the explicit actual pointwise bound

\[
\boxed{
\|u(y)\|^2\le
\frac{1}{|B_D(s)|\,N!}
\left[\frac{2(D+2)}{D+2p_N+4}\right]^2
(e\gamma_y)^{-p_N}
\exp\!\left[
\frac{2(W+E)s^2d^2}{D+2p_N+8}
\right].
}
\tag{30}
\]

The extra \(2p_N=N(N-1)\) in the denominator is paid by the Haar lens concentration. It was not postulated as a quotient dimension.

## Polynomial radius and the leading entropy cost

Let \(R_N\ge1\) and take \(s_N=R_N^{-1/2}\), \(0\le E\le1\). Suppose a measurable region \(S_N\subset B_D(R_N)\) has volume fraction at most \(e^{-\kappa_Nd}\), is irreducible, and satisfies the explicit geometric condition

\[
N\Lambda_y\ge g_*R_N^2 I
\quad\text{on the full traceless matrix space},\qquad y\in S_N,
\tag{31}
\]

for some fixed \(g_*>0\). This condition is not inferred from radius or a stiff compression.

For \(N\ge3\), its coefficient obeys
\[
\gamma_y\ge\frac{9g_*d}{8N^2}R_N^3\ge g_*R_N^3.
\tag{32}
\]
Assume \(g_*R_N^3\ge1/4\). Equation (30), integrated over \(S_N\), gives the exact finite-rank estimate

\[
\begin{split}
\|\mathbf1_{S_N}\Pi_E\|^2
\le\frac4{N!}\exp\Bigg\{d\Bigg[
&-\kappa_N+
\left(12+\frac3{2(N+1)}\right)\log R_N\\
&+\frac{2d}{D+2p_N+8}(16\sqrt2+1)\\
&-\frac{N}{2(N+1)}(1+\log g_*)
\Bigg]\Bigg\}.
\end{split}
\tag{33}
\]

To see the leading coefficient, the ambient ball ratio contributes
\(D\log(R_N/s_N)=(27/2)d\log R_N\). The Weyl factor contributes
\(-3p_N\log R_N\), and
\[
\frac{3p_N}{d}=\frac{3N}{2(N+1)}.
\]
The potential/energy term in (30) is bounded using
\[
(W+E)s_N^2
\le 8\sqrt2(1+R_N^{-3/2})+R_N^{-1}
\le16\sqrt2+1.
\]
Every finite-rank correction is displayed in (33).

In particular, for \(R_N=N^a\) with fixed \(a>0\), any
\[
\kappa_N\ge(12a+\eta)\log N
\quad(\eta>0)
\tag{34}
\]
gives superexponentially small occupation in \(d\), namely a bound of the form
\(\exp[-(\eta+o(1))d\log N]\). The earlier ambient observer required
\((27a/2+\eta)\log N\) instead. This reduction applies to the whole geometry (31), regardless of its parametrization, and uses the finite Weyl inequality without a rank-dependent asymptotic interchange.

## Actual form source

Let \(T\) be an original form-source map with \(\|T\|\le A_0\) and \(q[Tu]\le e_N\|u\|^2\). If any of (8), (15), (23), (30), or (33) bounds the relevant actual observation norm by \(\alpha_N\), spectral splitting gives

\[
\|\mathbf1_ST\|
\le A_0\alpha_N+\sqrt{e_N/E}\qquad(E>0).
\tag{35}
\]

This retains the full source and all spectators. It gives its actual lost Gram on \(S\). If an invariant scalar cutoff is supported or transitions in \(S\), its derivative cost is paid by (35) after supplying the actual gradient bound. No differentiated nearest-orbit projection or moving Fock projection is inserted.

The theorem does not by itself count physical low levels or compare heat traces: it is an operator-norm observation theorem. Those conclusions require their separate source/count or local-gap hypotheses.

## Exact limitation

The new weight does not automatically cover the remaining interacting region. A radius bound alone cannot even force an extensive orbital gain. The source Ward note gives an exact example:
\[
y_1=a(P-I/N),\quad \operatorname{rank}P=1,\quad
a^2=\frac{Nr^2}{N-1},\qquad y_i=0\ (i>1).
\]
Then
\[
D_y(g)=2a^2(1-|g_{11}|^2),
\]
\[
\mathcal J_y(q)=
\Gamma(N)(2qa^2)^{-(N-1)}
\left[1-e^{-2qa^2}\sum_{j=0}^{N-2}\frac{(2qa^2)^j}{j!}\right].
\tag{36}
\]
For \(q\asymp N^2\) and fixed \(r>0\), its logarithm is
\(-N\log N+O(N)\), so there is no order-\(N^2\) suppression. This is a concrete obstruction to a radius-only use of the new orbital mechanism.

A native cap and a radius lower bound do restore the extensive Ward gain (19), but their quantitative gain is still only a finite subtraction from the ambient observation cost. Neither the cap nor (31) establishes the small volume required in (9) or (33). Moreover a macroscopic stiff compression need not satisfy the full-space gap (31); in that situation only the actual full-spectrum determinant (23), the Ward bound, or a separately paid commutant analysis may be used.

The new theorem makes complete orbital geometry available to the actual source route. It does not turn that geometry into a covering theorem or eliminate the outer radial region.

## Provenance

All historical inputs are pinned to source commit 104716666422a5bb310d009b335baf713fea58a5. The source Ward, determinant, displacement, and invariant-moment notes were read. Their operator hypotheses and finite-rank constants are retained explicitly. No new external result is imported.

The new analytic steps are (5)--(15), including gauge averaging before Cauchy--Schwarz and the slice-dependent moment denominator; the finite-rank actual-source applications (21)--(22), (28)--(30); and the polynomial-radius entropy transfer (33).

This note is published only in the current attempt. No original source unit, previous published attempt, unrelated problem, or forum was modified.
