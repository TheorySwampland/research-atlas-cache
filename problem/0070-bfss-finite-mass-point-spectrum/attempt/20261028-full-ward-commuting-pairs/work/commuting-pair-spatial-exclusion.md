# Cap-free spatial exclusion for arbitrary commuting pairs

## Result and geometric scope

The preceding nine-field theorem covered four unitary real/imaginary pairs and a ninth matrix with one fixed three-point spectrum. Here all joint eigenvalues of the paired fields vary freely, the remaining fields are arbitrary traceless Hermitian matrices, and only the total native Euclidean radius is bounded. The result includes a much larger endpoint with just **one commuting pair and seven unrestricted fields**.

Let $n\ge400$, $d=n^2-1$, $D=9d$, and $R=9/5$. For $1\le k\le4$, define

$$
\mathcal F_{n,k}
=SO(9)\cdot
\left\{y\in\mathfrak h_0(n)^9:
|y|\le R,\quad [y_{2j-1},y_{2j}]=0\ (1\le j\le k)\right\},
$$
$$
\ell_{n,k}(y)=\operatorname{dist}_{\rm Eucl}(y,\mathcal F_{n,k}),
\qquad
\Omega_{n,k}(\epsilon)=\{\ell_{n,k}<\epsilon\}.
\tag{1}
$$

These are compact gauge- and spatially invariant central sets, with
$\mathcal F_{n,4}\subset\mathcal F_{n,3}\subset\mathcal F_{n,2}\subset\mathcal F_{n,1}$.
The norm and distance are the original native Hilbert--Schmidt ones. No operator cap, balance assumption, inertia gap, fixed spectrum, or fixed relative amplitude is imposed.

The following evaluated bounds hold at every integer $n\ge400$:

| Commuting pairs $k$ | Tube width $\epsilon$ | Volume rate $\kappa$ | Actual Dirichlet gap | Whole $[0,1]$ squared-observation exponent $c$ |
|---:|---:|---:|---:|---:|
| $4$ | $1/2000$ | $>111/8$ | $>35$ | $1$ |
| $4$ | $1/4000$ | $>33/2$ | $>80$ | $29/8$ |
| $1$ | $2^{-48}$ | $>143/8$ | $>120$ | $5$ |
| $1$ | $2^{-49}$ | $>37/2$ | $>140$ | $45/8$ |

Precisely, each row means

$$
\frac{|\{\ell_{n,k}\le\epsilon\}|}{|B_D(2)|}
\le e^{-\kappa d},\qquad
L_{n,\Omega_{n,k}(\epsilon)}^D>\mathrm{gap}\cdot I,
$$
$$
\boxed{
\|\mathbf1_{\{\ell_{n,k}\le\epsilon\}}\Pi_{[0,1]}(L_n)\|^2
\le4e^{-c d}.
}
\tag{2}
$$

The Dirichlet lower bounds apply to every original Fock-valued spatial vector supported in the indicated open tube. The global observer in (2) has no distance-to-boundary condition and includes the entire physical low spectral space, with arbitrary multiplicity and continuous spectral part. The exact compact response and the original stopped hard current inherit the outer exponents $c_4=1$ and $c_1=5$, as proved below.

The complete four-pair class contains explicit full-nine, irreducible configurations at distance greater than $1/6$ from the preceding central family, with original bosonic potential $U_n=(n+1)/(2n)$. Thus this is a spatial exclusion of a genuinely new open region; the new centers are not merely infinitesimal deformations already inside the preceding $10^{-3}$ tube.

## Pinned original and cache inputs

The source unit remains read-only at commit [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). Its [native normalization](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-irreducible-fiber-inertia.md) is

$$
L_n=-h^2\Delta+2U_n+2\Phi_n\ge0,
\qquad h=d^{-1},\qquad
U_n(y)=\frac d{2n}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,
$$
$$
\|\Phi_n(y)\|\le4\sqrt2|y|.
\tag{3}
$$

The original [actual heat/source bridge](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-actual-heat-source-bridge.md) gives, for an open $\Omega\subset B_D(2)$ with volume fraction at most $e^{-\kappa d}$,

$$
L_{n,\Omega}^D\ge
\left[\frac{81}{4}e^{2\kappa/9-2}-16\sqrt2\right]I.
\tag{4}
$$

The published [full-volume observer](https://github.com/TheorySwampland/research-atlas-cache/blob/0e191fbb6a7b186836e88be76dfe007ab6f5dd20/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-cap-free-source-geometry/work/volume-observation.md#a-concrete-native-calibration) gives for arbitrary measurable $S\subset B_D(2)$,

$$
\frac{|S|}{|B_D(2)|}\le e^{-\kappa d}
\quad\Longrightarrow\quad
\|\mathbf1_S\Pi_{[0,1]}(L_n)\|^2
\le4e^{-(\kappa-103/8)d}.
\tag{5}
$$

The exact bounded-right-action version is pinned to [the compact-response theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-global-inertia-response/work/compact-response-current.md#a-dimension-free-observation-lemma-for-a-bounded-right-action). If $T$ is a bounded map into the original Hamiltonian graph and

$$
L_nT=v(y)T\mu,\qquad
\|v\|_\infty\le b,\quad\|\mu\|\le M,\quad2bM\le1,
$$

where $v(y)$ is a bounded scalar multiplication operator, then the same volume premise yields

$$
\|\mathbf1_ST\|^2
\le\frac83e^{-(\kappa-103/8)d}\|T\|^2.
\tag{6}
$$

No localized or global Gram operator is required to commute with $\mu$. The native calibration in that theorem is $R=2$, slice radius $3/4$, orbit-lift parameter $1/2$, and local negative-potential bound $22\sqrt2$.

The immediately preceding family is [nine-field spatial exclusion](https://github.com/TheorySwampland/research-atlas-cache/blob/6875c8ac9e4de5343936e4f452acbb5583e2fe98/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-joint-inertia-source/work/nine-field-spatial-exclusion.md). We denote its central set by $\mathcal F_n^{\rm old}$ only when comparing coverage below.

## A rank-uniform operator-norm net for the diagonalizing unitaries

Every $U\in U(n)$ has a principal Hermitian logarithm $H$ with

$$
U=e^{iH},\qquad \|H\|_{\rm op}\le\pi.
$$

The real vector space of Hermitian matrices has dimension $n^2$. In its operator norm, the radius-$\pi$ ball has a $\delta$-net of cardinality at most

$$
(1+2\pi/\delta)^{n^2}.
\tag{7}
$$

To see this with a rank-independent constant, take a maximal $\delta$-separated set in that norm ball. The radius-$\delta/2$ balls around the centers are disjoint and lie in the radius-$\pi+\delta/2$ ball. Ordinary Lebesgue volume scaling in the $n^2$-dimensional real normed space proves (7). The centers can be chosen inside the original ball.

The integral formula for the difference of two matrix exponentials gives

$$
\|e^{iH}-e^{iK}\|_{\rm op}\le\|H-K\|_{\rm op}.
$$

Thus (7) is also an operator-norm net for $U(n)$. For every Hermitian $D$, without an operator bound on $D$,

$$
\|UDU^*-VDV^*\|_{\rm HS}
\le2\|U-V\|_{\rm op}\|D\|_{\rm HS}.
\tag{8}
$$

This is the reason arbitrary spectra can be included at fixed width. The matrix radius bounds the Hilbert--Schmidt factors in (8); no upper bound on their largest eigenvalue is used.

## Covering the complete commuting-pair family

Each commuting Hermitian pair is simultaneously diagonalizable. Before spatial saturation, every member of $\mathcal F_{n,k}$ therefore has the form

$$
y_{2j-1}=U_jD_{2j-1}U_j^*,\qquad
y_{2j}=U_jD_{2j}U_j^*,\quad1\le j\le k,
$$

with real diagonal traceless $D_i$, followed by $9-2k$ arbitrary traceless Hermitian matrices. Collect the diagonal spectra and the remaining matrices in one real parameter vector $p$. Its dimension is

$$
p_{n,k}=2k(n-1)+(9-2k)d
=(9-2k)n^2+2kn-9.
\tag{9}
$$

Conjugation preserves the native norm, so the parameter set is exactly the radius-$R$ Euclidean ball in this space. All its net centers can stay in this ball; consequently every reconstructed net center also has radius at most $R$.

Set

$$
a_k=\frac{k}{9-k},\qquad
b_k=\frac{9-2k}{9-k},\qquad a_k+b_k=1.
\tag{10}
$$

Cover each diagonalizing unitary in operator norm with mesh
$\delta=a_k\epsilon/(2R)$, and cover the spectral parameter ball with Euclidean mesh $b_k\epsilon$. Equation (8), summed over the $k$ pairs, gives

$$
\left(\sum_{j=1}^{k}\sum_{i=2j-1}^{2j}
\|U_jD_iU_j^*-V_jD_iV_j^*\|_{\rm HS}^2\right)^{1/2}
\le2\delta\left(\sum_{i=1}^{2k}\|D_i\|_{\rm HS}^2\right)^{1/2}
\le a_k\epsilon.
$$

The parameter approximation costs at most $b_k\epsilon$. Thus the unsaturated family has an $\epsilon$-net of cardinality at most

$$
A_k(\epsilon)^{kn^2}B_k(\epsilon)^{p_{n,k}},
$$
$$
A_k(\epsilon)=1+\frac{4\pi R}{a_k\epsilon},
\qquad
B_k(\epsilon)=1+\frac{2R}{b_k\epsilon}.
\tag{11}
$$

Cover $SO(9)$ in its ambient Frobenius norm with mesh $\epsilon/(Rn)$. It lies on the radius-three sphere in $\mathbb R^{81}$, so a net centered in the group has cardinality at most

$$
(1+6Rn/\epsilon)^{81}\le(1+12n/\epsilon)^{81}.
$$

Rotation of a radius-$R$ tuple then costs at most $\epsilon/n$. Consequently the fully saturated family has a net of error at most $(1+1/n)\epsilon$ and cardinality bounded by the preceding factors. Every point of the closed $\epsilon$-tube lies in a Euclidean ball of radius $(2+1/n)\epsilon$ around one of these centers. Therefore

$$
\boxed{
\frac{|\{\ell_{n,k}\le\epsilon\}|}{|B_D(2)|}
\le
A_k(\epsilon)^{kn^2}
B_k(\epsilon)^{p_{n,k}}
(1+12n/\epsilon)^{81}
\left[\epsilon\left(1+\frac1{2n}\right)\right]^{9d}.
}
\tag{12}
$$

This is a full ambient Euclidean-volume estimate. It does not substitute quotient volume or multiply by a fermion dimension. Arbitrary overlaps of the covering balls cause no problem.

Equivalently the volume exponent is at least

$$
\begin{aligned}
\kappa_{n,k}(\epsilon)
={}&9\log(1/\epsilon)-k\log A_k-(9-2k)\log B_k\\
&-\frac{k\log A_k}{d}
-\frac{2k\log B_k}{n+1}
-\frac{81\log(1+12n/\epsilon)}d
-9\log\left(1+\frac1{2n}\right).
\end{aligned}
\tag{13}
$$

For the four-pair and one-pair endpoints,

$$
A_4=1+\frac{9\pi}{\epsilon},\quad
B_4=1+\frac{18}{\epsilon};
\qquad
A_1=1+\frac{288\pi}{5\epsilon},\quad
B_1=1+\frac{144}{35\epsilon}.
\tag{14}
$$

The leading entropy dimensions are respectively $5n^2$ and $8n^2$. The $O(n)$ spectral parameters in (9) are included explicitly, not discarded as asymptotic terms.

## Exact finite-rank calibration

Every finite correction in (13) decreases with $n\ge400$. For the only nontrivial term, with $c=12/\epsilon$,

$$
\frac{d}{dn}\frac{\log(1+cn)}{n^2-1}<0,
$$

because its numerator is less than
$n[1-2\log(1+cn)]<0$. We may therefore bound all finite corrections at $n=400$ and use
$\log(1+1/(2n))<1/(2n)$.

The following rational logarithm bounds suffice. The symbols $L,A,B,C$ in the table mean a lower bound on $\log(1/\epsilon)$ and upper bounds on $\log A_k$, $\log B_k$, and $\log(1+4800/\epsilon)$, respectively.

| Case | $L$ | $A$ | $B$ | $C$ | Resulting all-rank lower bound for $\kappa_{n,k}$ |
|---|---:|---:|---:|---:|---:|
| $k=4$, $\epsilon=1/2000$ | $38/5$ | $1368/125$ | $2623/250$ | $17$ | $423694217/30476000>111/8$ |
| $k=4$, $\epsilon=1/4000$ | $829/100$ | $291/25$ | $1119/100$ | $17$ | $708970963/42666400>33/2$ |
| $k=1$, $\epsilon=2^{-48}$ | $48(693/1000)$ | $3847/100$ | $17343/500$ | $42$ | $11454808037/639996000>143/8$ |
| $k=1$, $\epsilon=2^{-49}$ | $49(693/1000)$ | $39163/1000$ | $1769/50$ | $43$ | $625858067/33684000>37/2$ |

The accompanying standard-library Fraction certificate proves all these logarithm bounds using finite Taylor lower bounds for $e^x$ and a geometric bound on the positive Taylor tail. It uses only the classical numerical input $\pi<22/7$, and also verifies the stated all-rank margins. No floating-point eigenvalue is involved.

All tubes lie in $B_D(2)$ because $R+\epsilon<2$. Applying (4), and using $\sqrt2<17/12$, it suffices to check

$$
\frac{81}{4}e^{13/12}-\frac{68}{3}>35,
\qquad
\frac{81}{4}e^{5/3}-\frac{68}{3}>80,
$$
$$
\frac{81}{4}e^{71/36}-\frac{68}{3}>120,
\qquad
\frac{81}{4}e^{19/9}-\frac{68}{3}>140.
\tag{15}
$$

These are also certified by positive Taylor sums. Equation (5) gives all four observation exponents in (2). Thus the numerical table describes actual original-operator gaps and observation norms, rather than unevaluated entropy criteria.

## New configurations outside the preceding exclusion

Every preceding center is in $\mathcal F_{n,4}$: real and imaginary parts of a unitary commute, scalar trace removal preserves commutation, and its ninth matrix is now unrestricted. The new family also permits arbitrary paired eigenvalue clouds, unequal amplitudes, and arbitrary ninth spectra.

There is an explicit rank-uniform separation from the old family. Choose eight Hilbert--Schmidt orthonormal real traceless diagonal matrices $D_1,\ldots,D_8$, with $D_1$ having simple spectrum, and put

$$
H=\frac{\mathbf1\mathbf1^*-I}{\sqrt{n(n-1)}},
\qquad
y_i=\frac{D_i}{2}\ (1\le i\le8),\qquad
y_9=\frac H2.
\tag{16}
$$

Here $\mathbf1$ is the column vector with all entries one. The diagonal tracefree space has dimension $n-1\ge8$, so the choice is possible. One may first take $D_1$ proportional to $\operatorname{diag}(j-(n+1)/2)$ and then complete an orthonormal eight-frame.

The tuple belongs to the interior radius range of $\mathcal F_{n,4}$ and has

$$
|y|=\frac32,
\qquad
G(y)_{ij}=\operatorname{Tr}(y_i y_j)=\frac14\delta_{ij}.
\tag{17}
$$

It is irreducible: a matrix commuting with simple-spectrum $D_1$ is diagonal, and commuting also with $H$, whose off-diagonal entries are all nonzero, forces all its diagonal entries equal.

For every old center $z\in\mathcal F_n^{\rm old}$, the ninth pre-rotation component has squared norm $q^2\le1/10$. Hence
$\lambda_{\min}G(z)\le1/10$, also after spatial rotation. Regard a tuple as a linear map from $\mathbb R^9$ into $\mathfrak h_0(n)$. Its least singular value is $\sqrt{\lambda_{\min}G}$, and singular-value perturbation is bounded by the tuple's Euclidean distance. Therefore

$$
\boxed{
\operatorname{dist}(y,\mathcal F_n^{\rm old})
\ge\frac12-\frac1{\sqrt{10}}>\frac16.
}
\tag{18}
$$

In particular the open Euclidean $1/2000$ ball about (16) lies in the new outer four-pair tube and is disjoint from the old closed $1/1000$ tube. This is an ambient open region newly covered by (2).

The original bosonic cost is bounded at these centers. Since $H$ has constant off-diagonal entries and each $D_i$ is normalized and traceless,

$$
\|[D_i,H]\|_{\rm HS}^2=\frac2{n-1},
\qquad
\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2=\frac1{n-1}.
$$

Using the exact normalization (3),

$$
\boxed{U_n(y)=\frac{n+1}{2n}.}
\tag{19}
$$

This is a bounded original quartic cost; it does not claim that a chosen fermion fiber or actual spatial state has low total energy.

### A near-balanced inherited fiber beyond the old family and deep-potential threshold

The elementary example (16) establishes geometric separation only; its small quartic cost also places it within the earlier deep-potential barrier. A second example uses precisely the already accepted Haar and chiral-occupation inputs from [the preceding nine-field fiber construction](https://github.com/TheorySwampland/research-atlas-cache/blob/2fd6668ae35eb3eb82d22bbbbabcd1818118060b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-inertia-ward-regularity/work/surviving-nine-field.md), with a changed ninth amplitude. Restrict here to sufficiently large ranks divisible by four, and set

$$
r=\frac95,\qquad t=\frac3{20},\qquad
p^2=r^2-t=\frac{309}{100}.
$$

Take the same four-unitary eight-field construction at amplitude $p$, and append $y_9=\sqrt{t/n}\,Z_n$, where $Z_n$ has eigenvalues $-\sqrt2,0,+\sqrt2$ in proportions $1/4,1/2,1/4$. Scalar trace removal decreases the radius, so every resulting tuple belongs to $\mathcal F_{n,4}$ and has $|y|\le r$ exactly. The finite Haar contractions already proved in that source give a deterministic good sequence with

$$
G(y)\longrightarrow
\operatorname{diag}\!\left(\frac{309}{800}I_8,\frac3{20}\right),
\qquad
g_n(y)\ge\frac{309}{160},
$$
$$
U_n(y)\longrightarrow
U_*:=\frac38p^4+tp^2=\frac{323523}{80000},
\qquad
|y|^2U_n(y)\longrightarrow
\frac{26205363}{2000000}>\frac{81}{8}.
\tag{19a}
$$

Here $g_n$ is the complete normalized inertia gap. Its bound follows by scaling the accepted eight-field gap $81/40$ and adding the positive ninth adjoint square. The final inequality places these centers outside the fixed thresholds below $81/8$ in the source's [deep-potential support barrier](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-constraint-propagation.md#complete-charge-barrier).

The actual eight-field fermion ground magnitude has lower limit at least $8p/\sqrt3$, and

$$
(2U_*)^2<\frac{64p^2}{3}.
$$

At every sufficiently large selected rank, retarget an actual canonical chiral occupation against the actual value $-2U_n(y)$, using its original spacing bound $8p/d$. The ninth field has zero mean in this occupation and variance at most $8t/d$, by the same exact Clifford covariance calculation in the cited construction. Consequently there is a genuine original Fock vector $\psi_n$ with

$$
\boxed{
\|\bigl(\Phi_n(y)+2U_n(y)\bigr)\psi_n\|^2
\le\frac6{5d}+\frac{4944}{25d^2}.
}
\tag{19b}
$$

No asymptotic error is added to (19b): the finite-rank occupation is selected against the actual quartic value. These fibers have full spatial rank and positive full inertia. Moreover

$$
\liminf_{n\to\infty}
\operatorname{dist}(y,\mathcal F_n^{\rm old})
\ge\sqrt{\frac3{20}}-\sqrt{\frac1{10}}>\frac7{100}.
\tag{19c}
$$

This is a near-balanced fiber example beyond the old family and the displayed deep-potential threshold. No claim is made here about a newly optimized joint-comparison potential or survival of every earlier exclusion. The new spatial theorem, whose proof is unconditional for all parameters, applies to these centers and their stated neighborhoods as well.

The enlargement also holds at the level of regular dimension. A commuting traceless Hermitian pair whose first component has simple spectrum has local real dimension
$n^2+n-2$: its first component varies in an open subset of $\mathfrak h_0(n)$, and its commuting second component has $n-1$ independent eigenvalues. Thus the fixed-coordinate family has a regular stratum of dimension

$$
M_{n,k}=(9-k)n^2+kn-9.
\tag{20}
$$

For $k=4$ this is $5n^2+4n-9$, exceeding the old saturated family's dimension bound $(37/8)n^2+38$. For $k=1$ it is $8n^2+n-9$, exceeding even the new saturated four-pair bound $5n^2+4n-9+36$. The upper bounds for whole commuting-pair classes follow by parameterizing with $U(n)/U(1)^n$ and the diagonal spectra, including degenerate spectra. Compactness then gives relative open portions of the larger regular strata outside the smaller central sets. This dimension statement is separate from the stronger explicit distance-to-old-tube assertion (18).

## Actual source deletion and exact compact response

Write

$$
\epsilon_4=1/2000,\qquad\epsilon_1=2^{-48},
\qquad c_4=1,\quad c_1=5.
\tag{21}
$$

Let $T_n$ be any bounded original form-source map with
$\|T_n\|\le A$ and $\|L_n^{1/2}T_n\|^2\le e_n=o(h_n)$. Splitting its source at native spectral energy one and using the outer observation gives

$$
\|\mathbf1_{\{\ell_{n,k}\le\epsilon_k\}}T_n\|
\le2A e^{-c_kd_n/2}+\sqrt{e_n}.
\tag{22}
$$

Choose an invariant Lipschitz sine/cosine partition angle that deletes
$\ell_{n,k}\le\epsilon_k/2$ and is zero for $\ell_{n,k}\ge3\epsilon_k/4$. Its native derivative is bounded by $C/\epsilon_k$, independent of rank. Its additional squared-charge and scalar IMS costs are $O(\epsilon_k^{-2}h_n^2)=o(h_n)$, while (22) makes the source operator-Gram loss $o(h_n)$. This retains the original bounded form-source scale; it does not replace an entire parent coefficient by a sharp geometric projection.

For the actual bounded-right-action response in (6), the outer tube instead gives the exact exponential estimate

$$
\boxed{
\|\mathbf1_{\{\ell_{n,k}\le\epsilon_k\}}T\|^2
\le\frac83e^{-c_kd_n}\|T\|^2.
}
\tag{23}
$$

The actual compact soft response satisfies the exact equation required by (6), with $v=\alpha_nV_n$ a bounded scalar multiplier, $\|V_n\|_\infty\le\beta=81/32+\pi^2/8$, and $\|\mu\|\le1$. The pinned compact-response theorem supplies these bounds. For $n\ge400$, $2\alpha_n\beta\le4\beta/d_n<1$, so the hypothesis in (6) is explicit. In that theorem the response's upper norm and lower range norm contain the same intrinsic exterior onset $R_n$. These cancel when passing from the response map to its ordinary range projection $P_{n,\tau}$, giving

$$
\|\mathbf1_{\{\ell_{n,k}\le\epsilon_k\}}P_{n,\tau}\|^2
\le C e^{-c_kd_n},\qquad0\le\tau\le\tfrac12.
\tag{24}
$$

The constant is independent of the onset, the compact cluster's dimension, and $\tau$; the full zero endpoint is retained. Apply (6) also to the actual total-product low spectral inclusion on the inherited window $2\alpha_n\Lambda\le1$, where $\alpha_n=2/(d_n n^{1/3})$ and the child Hamiltonian is a bounded right action. Subtracting the two controlled families gives the same exponent for
$C_n\Pi_\Lambda$, $C_n=1-P_{n,\tau}$, without commuting $C_n$ and $\Pi_\Lambda$.

For the gradient, take an invariant Lipschitz buffer $\xi_n$ equal to one on $\ell_{n,k}\le3\epsilon_k/4$ and zero for $\ell_{n,k}\ge\epsilon_k$. Scalar IMS, the actual potential bound $-16\sqrt2$ on $B_D(2)$, and $L_nT=vT\mu$ give

$$
h_n^2\|\nabla_y(\xi_nT)\|^2
\le
\left(16\sqrt2+bM+h_n^2\|\nabla\xi_n\|_\infty^2\right)
\|\mathbf1_{\{\ell_{n,k}\le\epsilon_k\}}T\|^2.
$$

The scalar multiplier $v(y)$ commutes with $\xi_n$. The right-action term therefore uses
$b\|\xi_nT\|\|\xi_nT\mu\|\le bM\|\xi_nT\|^2$; no Gram commutation is inserted. Passing to the compact range and subtracting from the total-product low family now yields

$$
\boxed{
\|\mathbf1_{\{\ell_{n,k}\le3\epsilon_k/4\}}C_n\Pi_\Lambda\|^2
+(s_nh_n)^2
\|\mathbf1_{\{\ell_{n,k}\le3\epsilon_k/4\}}\nabla_XC_n\Pi_\Lambda\|^2
\le C_{\epsilon_k}e^{-c_kd_n},
}
\tag{25}
$$

where $s_n=\sqrt{d_n}\,n^{-1/6}$. The constants may depend on the displayed fixed width; they are independent of rank and all spectator multiplicities.

## The original stopped current on the enlarged families

Insert (24)--(25) into the pinned [family-current calculation](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-fiber-family-current.md), retaining the entire original forced multiplet, its residual $r_N$, all source weights, pattern measures, and continuous labels. The inherited $n^{5/3}$ curvature and Ward weight remains valid. The cutoff derivative here is rank independent, so it is no larger in rank order than the original $O(\sqrt n)$ derivative.

For child ranks $n\ge m\ge400$, the curvature current in the inner tube and its associated scalar Ward flux obey

$$
\boxed{
\frac{|\text{inner-family curvature current}|
      +|\text{its Lipschitz Ward flux}|}{q}
\le C_{A,B,\epsilon_k}
\left[
N^{3/2}m^{2/3}e^{-c_k(m^2-1)}
+N^{19/6}r_N^2
\right].
}
\tag{26}
$$

The Ward mask is one on $\ell_{n,k}\le\epsilon_k/2$ and is supported inside the $3\epsilon_k/4$ buffer. This is the inherited child-current identity, with unchanged source connections and discarded-vector feedback. It does not assert a new full coupled-coordinate Ward theorem.

For the authorized complete source floor $r_N=O(N^{-13/4})$, choose

$$
m_N=\max\{400,\lceil2\sqrt{\log N}\rceil\}.
$$

Then the right side of (26) is, respectively,

$$
\begin{cases}
O_{A,B,\epsilon_4}\!\left(N^{-5/2}(1+\log N)^{1/3}\right)
+O_{A,B,\epsilon_4}(N^{-10/3}),&k=4,\\[2mm]
O_{A,B,\epsilon_1}\!\left(N^{-37/2}(1+\log N)^{1/3}\right)
+O_{A,B,\epsilon_1}(N^{-10/3}),&k=1.
\end{cases}
\tag{27}
$$

The exponents and the finite-rank calibration are recorded in the exact certificate. The exponentially narrow-looking numerical value $2^{-48}$ is a fixed width, so its derivative cost is a fixed constant; it is not allowed to vary with parent or child rank in this inference.

## What remains outside the theorem

The one-pair class contains every bounded-radius tuple that admits a commuting orthogonal spatial pair after rotation, with seven remaining fields entirely free. The companion [algebraic-commutator observation](algebraic-commutator-observation.md) turns proximity to this class into a condition on actual commutator and spatial-Gram defects; that conversion is independent of the cover proved here.

This note does not claim that all low-potential or all good-inertia configurations satisfy such a defect condition. Configurations outside the specified fixed tubes, configurations beyond the radius range, and child ranks below the displayed onset remain. The exclusion applies to actual spatial sources and the original signed current, but supplies no sign or coercivity theorem for the surviving complementary current. The finite-mass positive point-spectrum question is still open.
