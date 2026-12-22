# A full-nine noncentral well with the actual balance residual

## Result and the dynamical boundary

There are deterministic native traceless Hermitian nine-tuples, at every sufficiently large rank divisible by four, and normalized vectors in the original full fermion space, with all the following properties:

$$
|y_N|\longrightarrow\frac95,\qquad
\sqrt N\,\tau(y_N)\longrightarrow\sqrt{\frac{167}{50}}<2,
\qquad
g_N(y_N)\ge\frac{157}{80},
$$

$$
G_N\longrightarrow
\operatorname{diag}\!\left(\frac{157}{400}I_8,\frac1{10}\right),
\qquad
F_N(y_N)\longrightarrow\frac1{10},
\qquad
J_N(y_N)\longrightarrow\frac{26269}{5000}>5,
\tag{1}
$$

where $G_N$ is the spatial Gram matrix, $F_N$ the matrix-radius defect, $J_N$ the Jordan defect from the preceding batch, and $g_N$ the complete normalized color inertia gap. No spatial direction degenerates, the matrix radius stays a fixed distance from a scalar, and all traceless color directions have a fixed positive inertia gap.

The full actual field has the quantitative balance residual

$$
\boxed{
\|(\Phi_N(y_N)+2U_N(y_N))\psi_N\|^2
\le\frac4{5d_N}+\frac{5024}{25d_N^2},
\qquad d_N=N^2-1.
}
\tag{2}
$$

The normalized color moment remains at most eight. Nevertheless the complete jointly optimized gauge-comparison multiplication potential satisfies

$$
\boxed{
\limsup_{N\to\infty}
\sup_{\substack{u\in\mathbb R\\0\le\theta\le1}}
\langle\psi_N,\mathcal M_{\theta,u}(y_N)\psi_N\rangle
\le
-\frac{9787717965396611}{5553779865930000}
<-\frac74.
}
\tag{3}
$$

The limit is taken along $4\mid N$. The same negative expectation persists, uniformly below $-5/3$, on a fixed native operator-cap neighborhood of width $10^{-3}$, while retaining fixed lower bounds for inertia, all Gram directions, matrix-radius defect, and Jordan defect. Estimate (2) is a center statement; no vanishing balance residual is asserted throughout that fixed neighborhood.

These are actual finite-Fock configurations and orbit-compatible fiber vectors. They do not define a low-energy spatial source. They show that adding the new Jordan restriction, noncentral matrix radius, full spatial Gram, and the presently proved balance-multiplier accuracy to the existing pointwise gauge comparison still does not make that comparison positive. Actual spatial kinetic energy and the variation of the fermion coefficients remain necessary information.

## Pinned inputs

All source-unit inputs are read-only at commit
104716666422a5bb310d009b335baf713fea58a5 of TheorySwampland/bfss-matrix-model.

The construction uses these accepted statements:

- [Irreducible balanced-fiber inertia](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-irreducible-fiber-inertia.md): the four-Haar-unitary eight-direction tuple, its complete expander gap, elementary moments, one-particle spacing bound, chiral occupation planes, color variance and actual orbit-section formula.
- [Joint gauge well limitation](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-joint-gauge-well-limitation.md): the actual comparison with color Casimir and field square, retaining their noncommutativity.
- [Joint multiplier constraint](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-packet-constraint.md) and [true-packet force improvement](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-force-packet.md): the actual mass-window balance constraint, with final norm rate $O(h^{5/12})$.
- [Optimized transverse determinant barrier](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/optimized-transverse-radius-barrier.md): the intrinsic harmonic-mean spatial Gram threshold.

The new steps are the ninth-direction construction, its finite Haar contractions, retargeted chiral occupation, exact field-variance control, noncentral and Jordan limits, and the fixed-neighborhood estimate. No new quantum-expander theorem or asymptotic freeness statement is imported.

## Normalization and the eight-direction input

Use

$$
d=N^2-1,\qquad h=d^{-1},\qquad
L_N=-h^2\Delta+2U_N+2\Phi_N\ge0,
$$

$$
U_N(y)=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,
\qquad
\Phi_N(y)=\mathcal Q\!\left(
\frac1{\sqrt{Nd}}\sum_i\gamma_i\otimes\operatorname{ad}_{y_i}
\right).
\tag{4}
$$

All original Majorana modes and both parities are retained. Put

$$
r=\frac95,\qquad c=\frac r2.
$$

For four independent Haar matrices $U_1,\ldots,U_4\in U(N)$, define

$$
X_{2j-1}=c\,\operatorname{Re}U_j,\qquad
X_{2j}=c\,\operatorname{Im}U_j,\qquad
x_i=X_i-\operatorname{tr}_N(X_i)I,
$$

$$
v_i=x_i/\sqrt N\quad(1\le i\le8),\qquad v_9=0.
\tag{5}
$$

The accepted source construction supplies, jointly with probability tending to one,

$$
|v|^2\longrightarrow r^2,\qquad
\sqrt N\,\tau(v)\longrightarrow r,
\qquad
N\Lambda_v|_{I^\perp}\ge g_0I,\quad g_0=\frac{81}{40},
$$

$$
\operatorname{tr}_N(x_ix_j)\longrightarrow\frac{r^2}{8}\delta_{ij},
\qquad
U_N(v)\longrightarrow U_0=\frac{3r^4}{8}=\frac{19683}{5000},
$$

$$
\liminf G_N^{\rm F}(v)\ge\frac{8r}{\sqrt3},
\qquad
G_N^{\rm F}(v):=-\min\sigma\Phi_N(v).
\tag{6}
$$

The ground-field lower bound in (6) follows from the second and fourth one-particle moments in that source. Every canonical single-mode occupation increment is at most $8r/d$.

Because only the first eight gamma directions occur, the one-particle field anticommutes with

$$
\Gamma=\gamma_9\otimes I_d.
$$

All its canonical occupation planes, including zero-mode planes, can be chosen so that every pure occupation covariance $K$ satisfies

$$
K^2=I,\qquad \Gamma K\Gamma=-K.
\tag{7}
$$

The original color generators commute with $\Gamma$. Hence each such occupation has zero color mean and

$$
\frac{\langle C_G\rangle}{Nd}\le8.
\tag{8}
$$

No particular original balanced occupation is fixed in advance; it will be chosen for the new potential below.

## A fixed ninth direction

Restrict to $N$ divisible by four. Fix the deterministic diagonal Hermitian matrix $Z_N$ with eigenvalues

$$
-\sqrt2\quad(N/4\text{ times}),\qquad
0\quad(N/2\text{ times}),\qquad
+\sqrt2\quad(N/4\text{ times}).
$$

It satisfies exactly

$$
\operatorname{tr}_N Z_N=0,\quad
\operatorname{tr}_N Z_N^2=1,\quad
\operatorname{tr}_N Z_N^4=2,\quad
\|Z_N\|_{\rm op}=\sqrt2,\quad
\|Z_N^2-I\|_{2,N}=1.
\tag{9}
$$

Set

$$
t=\frac1{10},\qquad
a^2=1-\frac t{r^2}=\frac{157}{162},
$$

$$
y_i=a\,v_i\quad(1\le i\le8),\qquad
y_9=\sqrt{\frac tN}\,Z_N.
\tag{10}
$$

The ninth direction does not require another random unitary. Its nonconstant square is essential to the noncentral matrix radius.

### Finite Haar contractions and the new geometry

For any fixed traceless Hermitian $Z$ with $\operatorname{tr}_N Z^2=1$, the exact one- and two-copy Haar contractions give

$$
\mathbb E|\operatorname{tr}_N(UZ)|^2=\frac1{N^2},
$$

$$
\mathbb E\operatorname{tr}_N(UZU^*Z)=0,\qquad
\mathbb E|\operatorname{tr}_N(UZU^*Z)|^2=\frac1{N^2-1}.
\tag{11}
$$

For the second variance, the traceless adjoint representation has dimension $N^2-1$ and the coefficient is the normalized HS inner product of $UZU^*$ and $Z$. Orthogonality of its matrix coefficients gives the stated value; equivalently it follows from the same two-copy contraction used in the source construction.

Equation (11) and (6) show

$$
G_{ij}(y)=\operatorname{Tr}(y_iy_j)
\longrightarrow
\operatorname{diag}\!\left(
\frac{r^2-t}{8}I_8,t\right)
=
\operatorname{diag}\!\left(
\frac{157}{400}I_8,\frac1{10}\right).
\tag{12}
$$

All added adjoint squares are positive, so on the accepted expander event the complete inertia satisfies the exact lower bound

$$
N\Lambda_y\ge a^2N\Lambda_v
\ge a^2g_0I=\frac{157}{80}I
\quad\text{on }I^\perp.
\tag{13}
$$

The common commutant is consequently scalar.

Before scalar trace removal the first eight matrix squares sum to $a^2r^2I=(r^2-t)I$. Trace removal changes this sum by an operator-norm error tending to zero, because there are only eight bounded $X_i$ and each normalized scalar trace tends to zero. Thus

$$
N\sum_i y_i^2
=(r^2-t)I+tZ_N^2+o_{\rm op}(1).
\tag{14}
$$

It follows that

$$
|y|^2\longrightarrow r^2,\qquad
\sqrt N\,\tau(y)\longrightarrow\sqrt{r^2+t}
=\sqrt{\frac{167}{50}},
$$

$$
F_N(y)=\left\|N\sum_i y_i^2-|y|^2I\right\|_{2,N}
\longrightarrow t=\frac1{10}.
\tag{15}
$$

The norm in the final limit is exact for the leading term $t(Z_N^2-I)$.

### The actual quartic potential

Scalar trace removal changes no commutator. For each unitary,

$$
\|[\operatorname{Re}U,Z]\|_{2,N}^2+
\|[\operatorname{Im}U,Z]\|_{2,N}^2
=\|[U,Z]\|_{2,N}^2
=2-2\operatorname{Re}\operatorname{tr}_N(UZU^*Z).
$$

Consequently

$$
\sum_{i=1}^8\|[x_i,Z_N]\|_{2,N}^2
\longrightarrow8c^2=2r^2.
$$

The exact potential decomposition is

$$
U_N(y)=a^4U_N(v)+
\frac d{2N^2}a^2t
\sum_{i=1}^8\|[x_i,Z_N]\|_{2,N}^2.
$$

Hence

$$
\boxed{
U_N(y)\longrightarrow
U_*=\frac38(r^2-t)^2+t(r^2-t)
=\frac{80227}{20000}.
}
\tag{16}
$$

These finitely many convergence events can be intersected with the source expander and field-moment events. A diagonal choice produces one deterministic tuple at each sufficiently large $N$ divisible by four satisfying all asserted limits and the exact inertia bound (13).

## Retargeting the actual chiral occupation

The full new field decomposes as

$$
\Phi_N(y)=a\Phi_N(v)+\Phi_{9,N},
\qquad
\Phi_{9,N}=\mathcal Q(J_{9,N}),
$$

$$
J_{9,N}=\frac{\sqrt t}{N\sqrt d}
\,\gamma_9\otimes\operatorname{ad}_{Z_N}.
\tag{17}
$$

The available negative spectrum of the first term reaches farther than the new target $-2U_N(y)$. Indeed

$$
\left(\frac{8a r}{\sqrt3}\right)^2-(2U_*)^2
=\frac{5024}{75}
-\left(\frac{80227}{10000}\right)^2
=\frac{786885413}{300000000}>0.
\tag{18}
$$

Thus, at every sufficiently large selected rank, start at the ground occupation of $\Phi_N(v)$ and flip canonical modes until $a\mu_N$ first crosses $-2U_N(y)$. The resulting genuine occupation eigenvector $\psi_N$ obeys (7)--(8) and

$$
\Phi_N(v)\psi_N=\mu_N\psi_N,\qquad
0\le\delta_N:=a\mu_N+2U_N(y)
\le\frac{8ar}{d}.
\tag{19}
$$

This argument uses all original modes and their finite spacing. It is not a continuum occupation relaxation.

The added one-particle field commutes with $\Gamma$, whereas $K_N$ anticommutes with it. Their trace pairing vanishes, giving

$$
\langle\psi_N,\Phi_{9,N}\psi_N\rangle=0.
\tag{20}
$$

For a pure quasifree covariance the exact quadratic-fermion variance identity is

$$
\operatorname{Var}_{\psi_N}\mathcal Q(A)
=\frac1{16}\|[A,K_N]\|_{\rm HS}^2
\le\frac14\operatorname{Tr}(A^2).
\tag{21}
$$

Here the original convention is $\mathcal Q(A)=\frac14\sum_{r,s}c_rA_{rs}c_s$. Wick contraction gives $\operatorname{Var}\mathcal Q(A)=\frac18\operatorname{Tr}(A^2-AK_NAK_N)$, while $K_N^2=I$ gives $\|[A,K_N]\|_{\rm HS}^2=2\operatorname{Tr}(A^2-AK_NAK_N)$. This verifies the coefficient without changing the Majorana normalization.

The adjoint Casimir and (9) give

$$
\operatorname{Tr}(J_{9,N}^2)=\frac{32t}{d},
\qquad
\|\Phi_{9,N}\psi_N\|^2\le\frac{8t}{d}.
\tag{22}
$$

Although $\psi_N$ is generally not an eigenvector of the new field, (19)--(22) imply the exact residual estimate

$$
\begin{aligned}
\|(\Phi_N(y)+2U_N(y))\psi_N\|^2
&=\delta_N^2+\|\Phi_{9,N}\psi_N\|^2\\
&\le\frac{64a^2r^2}{d^2}+\frac{8t}{d}
=\frac{5024}{25d^2}+\frac4{5d}.
\end{aligned}
\tag{23}
$$

The cross term vanishes by (20). Also, writing $m_N=\langle\Phi_N(y)\rangle$,

$$
m_N=-2U_N(y)+O(h),\qquad
\langle\Phi_N(y)^2\rangle=m_N^2+O(h),
\qquad
\frac{\langle C_G\rangle}{Nd}\le8.
\tag{24}
$$

These are all moments in one actual full-Fock vector; no commutation of $C_G$ and $\Phi_N(y)$ is assumed.

## Negative optimized comparison with the new geometry

Retain the original joint comparison notation

$$
\mathfrak a_y=\frac dN\|\Lambda_y\|,\qquad
\gamma_N=\frac{(9-2h)^2}{4},
$$

$$
\mathcal D_y
=240I-\frac{9C_G}{Nd}-\frac{\Phi_N(y)^2}{|y|^2}\succeq0,
$$

$$
\mathcal M_{\theta,u}(y)
=2U_N+2\Phi_N+
\theta\left[
\frac{\gamma_N}{|y|^2}I+
2u\Phi_N-u^2\mathfrak a_y^2\mathcal D_y
\right].
\tag{25}
$$

The parameter $\theta=1$ is included only in the pointwise optimization; this enlarges the admissible optimization compared with the original operator comparison. The color trace identity gives $\mathfrak a_y\ge2|y|^2$.

In the vector $\psi_N$, (24) gives

$$
\liminf\langle\mathcal D_y\rangle
\ge D_*:=168-\frac{4U_*^2}{r^2}
=\frac{47995628471}{324000000}>0.
\tag{26}
$$

Completing the scalar $u$ square and taking the favorable endpoint in $\theta$ yields

$$
\begin{aligned}
\limsup_N\sup_{\theta,u}
\langle\mathcal M_{\theta,u}(y_N)\rangle
&\le-2U_*+\frac{81}{4r^2}
+\frac{U_*^2}{r^4D_*}\\
&=-\frac{9787717965396611}{5553779865930000}
<-\frac74.
\end{aligned}
\tag{27}
$$

The exact margin below $-7/4$ is

$$
\frac{68603200019111}{5553779865930000}>0.
$$

If the unused kinetic fraction in the original comparison is additionally replaced by its scalar Hardy lower bound, the combined Hardy contribution is still $\gamma_N/|y|^2$ and the optimized extra gain is at most the one above. Thus this scalar use of the remaining kinetic fraction does not change the obstruction.

## Intrinsic restrictions explicitly checked

The harmonic-mean spatial Gram product tends to

$$
F_{\det}(y_N)
=\frac{|y_N|}{\operatorname{Tr}(G_N^{-1})}
\longrightarrow
\frac{9/5}{8/(157/400)+10}
=\frac{157}{2650}
>\frac1{32\sqrt2}.
\tag{28}
$$

This lies strictly above the source determinant exclusion threshold. In particular the ninth direction does not merely replace the original rank-eight tuple by another spatially deficient center.

The exact [Jordan/potential identity from the preceding batch](https://github.com/TheorySwampland/research-atlas-cache/blob/a97d7ba6c9c3a52ad52126d174d7d0ce8802e27d/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-adaptive-inertia-endpoint/work/jordan-defect.md) gives

$$
\begin{aligned}
J_N(y_N)
&=|y_N|^4+F_N(y_N)^2-\operatorname{Tr}(G_N^2)
-\frac{N^2}{d}U_N(y_N)\\
&\longrightarrow
r^4+t^2-\left(\frac{(r^2-t)^2}{8}+t^2\right)-U_*\\
&=\frac{r^4+t^2}{2}
=\frac{26269}{5000}>5.
\end{aligned}
\tag{29}
$$

The full gap (13) also gives, for every nontrivial block profile with
$q=N^2-\sum_jn_j^2$,

$$
\frac{N e_{\boldsymbol n}(y_N)}{\sqrt q}
\ge\sqrt{\frac{157}{160}}>\frac{49}{50}.
\tag{30}
$$

This is the same full-inertia pinching argument as in the source, with the new exact gap substituted.

Finally, in the source radial notation $\Phi=x f$ and $U=x^4V$, the actual balance multiplier is $f+2x^3V=(\Phi+2U)/x$. Since $|y_N|\to9/5$, (23) gives its norm $O(h^{1/2})$ on the constructed fiber. This is smaller than the proved $O(h^{5/12})$ mass-window packet allowance. The statement checks the multiplier condition only; it does not assert the angular or spatial charge conditions of an actual packet.

## A fixed neighborhood of negative comparison fibers

Keep $\psi_N$ fixed, and put $z=y_N+\Delta$ with

$$
\sqrt N\,\tau(\Delta)\le\epsilon,\qquad
\epsilon=\frac1{1000}.
\tag{31}
$$

Then $|\Delta|\le\epsilon$. The original full-inertia perturbation estimate gives

$$
g_N(z)\ge
\left(\sqrt{157/80}-2\epsilon\right)^2
>\frac{39}{20}.
\tag{32}
$$

The last inequality uses $\sqrt{157/80}<3/2$ and
$157/80-6\epsilon>39/20$. For all sufficiently large selected ranks the whole neighborhood is inside radius and native cap two.

For the other invariants, let

$$
b_\epsilon=4\epsilon+\epsilon^2.
$$

Row Cauchy--Schwarz and contraction of scalar trace removal give

$$
|F_N(z)-F_N(y_N)|\le b_\epsilon,
$$

$$
\left|\sqrt{J_N(z)}-\sqrt{J_N(y_N)}\right|
\le b_\epsilon,
$$

$$
\|G_N(z)-G_N(y_N)\|_{\rm op}
\le2r\epsilon+\epsilon^2+o(1).
\tag{33}
$$

For the Jordan estimate, view the symmetric products
$\{Y_i,Y_j\}/2$ as a matrix-valued $9$-by-$9$ array. Each of the four mixed product arrays has normalized HS array norm at most $M\epsilon$, where $M=\sqrt N\,\tau(y_N)<2$ eventually; the prefactor $1/2$ gives total mixed norm at most $2M\epsilon$. The pure perturbation array has norm at most $\epsilon^2$. Applying trace removal in every entry is an orthogonal contraction. The matrix-radius estimate is the same row calculation before taking the scalar-free sum.

Using (12), (15) and (29), equations (33) imply uniformly on the neighborhood, at all sufficiently large selected ranks,

$$
F_N(z)>\frac9{100},\qquad J_N(z)>5,
$$

$$
\lambda_{\min}(G_N(z))>\frac9{100},
\qquad
\text{the eight larger Gram eigenvalues exceed }\frac{19}{50}.
\tag{34}
$$

For example $\sqrt{J_*}>9/4$ and $(9/4-b_\epsilon)^2>5$. Also $|z|>179/100$, so the lower Gram bounds give

$$
F_{\det}(z)>
\frac{179/100}{100/9+400/19}
=\frac{30609}{550000}>\frac1{32}.
\tag{35}
$$

Thus the spatial determinant threshold is uniformly passed as well.

For the negative comparison, use the original cap perturbation inequalities

$$
|\sqrt{U_N(z)}-\sqrt{U_N(y_N)}|\le b_\epsilon,
\qquad
\|\Phi_N(z)-\Phi_N(y_N)\|\le4\sqrt2\epsilon<6\epsilon.
$$

The fixed vector still has normalized color moment at most eight. The full-field estimate $\Phi_N(z)^2\le32|z|^2I$ gives
$\langle\mathcal D_z\rangle\ge136$, and
$\mathfrak a_z\ge2|z|^2$ remains exact. Since
$U_*>4$, $\sqrt{U_*}<21/10$, and $2U_*<81/10$, completing the scalar square gives the conservative rational upper bound

$$
\begin{aligned}
&\limsup_N
\sup_{\substack{\sqrt N\tau(\Delta)\le\epsilon\\
u\in\mathbb R,\ 0\le\theta\le1}}
\langle\psi_N,\mathcal M_{\theta,u}(y_N+\Delta)\psi_N\rangle\\
&\quad\le
-8+\frac{42}{5}b_\epsilon+2b_\epsilon^2+12\epsilon
+\frac{81}{4(r-\epsilon)^2}
+\frac{(81/10+6\epsilon)^2}{544(r-\epsilon)^4}\\
&\quad=
-\frac{3063187471168461443291967}
{1816968922016500000000000}
<-\frac53.
\end{aligned}
\tag{36}
$$

The strict inequality leaves a fixed margin. The strict-cap version is a full-dimensional open set at each rank. No lower estimate for its physical heat or source mass follows from openness.

The balance residual (23) is not uniform on this fixed neighborhood. The elementary perturbation bound only gives

$$
\|(\Phi_N(z)+2U_N(z))\psi_N\|
\le O(\sqrt h)+O(\epsilon)
$$

there, and the $O(\epsilon)$ term does not vanish with rank. The center and neighborhood assertions are kept separate.

## Actual orbit compatibility and what is still missing

The full gap makes the stabilizer in $SU(N)$ its finite center. The original Fock representation has trivial central action, as in the source construction. Hence

$$
\psi_N(gy_Ng^*)=\mathcal U_g\psi_N
$$

defines a genuine smooth covariant section on the gauge orbit. All modes and spectator fermions are retained. Its mandatory vertical kinetic debit has the accepted bound

$$
\mathcal E_{\rm orb}(\psi_N;y_N)
\le\frac{8N^2}{(157/80)d},
\qquad
\limsup_N\mathcal E_{\rm orb}\le\frac{640}{157}.
\tag{37}
$$

This is an upper bound for one retained kinetic contribution, not a small total Rayleigh quotient. A spatial amplitude must still be localized transverse to the orbit, and a covariant extension must retain the derivatives of its fermion vector. The previous horizontal metric theorem requires a differentiable exact eigenoccupation of the new field; the approximate eigenvector in (23) does not automatically meet that premise.

The construction does not claim survival of every earlier parametrized-family tube exclusion. Its purpose is narrower and dynamical: the explicitly listed intrinsic matrix restrictions and the existing balance-multiplier accuracy are jointly compatible with a strictly negative actual gauge-comparison fiber. They cannot alone certify a positive comparison on the remaining core.

A successful further restriction must use information not captured by these fiber data, such as controlled spatial derivatives, the complete outgoing angular charge columns, or actual source/current occupation. No positive spectral atom, low-energy spatial state, heat closure, or source capture is proved here. The original finite-mass point-spectrum question remains unresolved.

