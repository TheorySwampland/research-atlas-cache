# Actual spatial exclusion of the full-nine noncentral well family

## Result

The full-nine near-balanced negative comparison fibers constructed in the [preceding batch](https://github.com/TheorySwampland/research-atlas-cache/blob/2fd6668ae35eb3eb82d22bbbbabcd1818118060b/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-inertia-ward-regularity/work/surviving-nine-field.md) do not support an actual low-energy spatial packet in their complete fixed-width family neighborhood. The conclusion includes all their gauge and spatial rotations and an interval of both radial amplitudes.

Let $\mathcal F_N$ be the compact family defined below. It contains every center of the preceding construction at ranks divisible by four, and is defined at every rank $N\ge400$. Write

$$
d=N^2-1,\qquad D=9d,\qquad
\ell_N(y)=\operatorname{dist}_{\rm Eucl}(y,\mathcal F_N),
\qquad
\Omega_N(\epsilon)=\{\ell_N<\epsilon\}.
$$

For all $N\ge400$:

$$
\boxed{
L_{N,\Omega_N(10^{-3})}^{D}>140I,
\qquad
L_{N,\Omega_N(2\cdot10^{-3})}^{D}>60I.
}
\tag{1}
$$

These are actual Dirichlet inequalities for the original canonical kinetic and fermion operators. They hold before gauge restriction; the original physical restrictions only increase the lower bound.

The entire global native low spectral subspace satisfies

$$
\boxed{
\|\mathbf1_{\{\ell_N\le10^{-3}\}}\Pi_{[0,1]}(L_N)\|^2
\le4e^{-221d/40},
}
$$

$$
\boxed{
\|\mathbf1_{\{\ell_N\le2\cdot10^{-3}\}}\Pi_{[0,1]}(L_N)\|^2
\le4e^{-101d/40}.
}
\tag{2}
$$

There is no distance-to-boundary premise in (2). The whole $10^{-3}$ native operator-cap neighborhood of every preceding negative-well center lies in the first observed set. Thus the negative comparison expectation and the $O(\sqrt h)$ fiber balance residual established there do not supply an actual low spatial packet.

The wider domain in (1) supplies a margin around the entire original $10^{-3}$ neighborhood. In particular,

$$
\boxed{
\|\mathbf1_{\{\ell_N\le10^{-3}\}}\Pi_{[0,50]}(L_N)\|
\le
\min\left\{1,\,
e\exp\left[-\frac{\sqrt{10}}{1000e}\,d\right]\right\}.
}
\tag{3}
$$

An invariant scalar cutoff can delete the whole original neighborhood while preserving every bounded original $o(h)$ form source. The corresponding exact compact-response/current transfer is stated below. The original point-spectrum question remains unresolved on the complementary geometry.

## Native operator and accepted analytic inputs

Use the pinned original convention

$$
L_N=-h^2\Delta+2U_N+2\Phi_N\ge0,\qquad
h=d^{-1},\qquad
U_N\ge0,\qquad \|\Phi_N(y)\|\le4\sqrt2|y|.
\tag{4}
$$

The source unit remains read-only at commit
104716666422a5bb310d009b335baf713fea58a5. The accepted [actual heat/source bridge](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-actual-heat-source-bridge.md) gives the following two original-operator interfaces:

1. If $\Omega\subset B_D(R)$ is open and $|\Omega|/|B_D(R)|\le e^{-\kappa d}$, then
   $$
   L_{N,\Omega}^{D}\ge
   \left[\frac{81}{e^2R^2}e^{2\kappa/9}
        -8\sqrt2R\right]I.
   \tag{5}
   $$
2. If $L_\Omega^D\ge g>E$ and $\operatorname{dist}(K,\Omega^c)\ge\rho$, then
   $$
   \|\mathbf1_K\Pi_{[0,E]}(L_N)\|
   \le\min\{1,e\,e^{-\rho\sqrt{g-E}/(eh)}\}.
   \tag{6}
   $$

The published [full-volume observer, native calibration](https://github.com/TheorySwampland/research-atlas-cache/blob/0e191fbb6a7b186836e88be76dfe007ab6f5dd20/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-cap-free-source-geometry/work/volume-observation.md#a-concrete-native-calibration), at cache commit `0e191fbb6a7b186836e88be76dfe007ab6f5dd20`, gives, for arbitrary measurable $S\subset B_D(2)$,

$$
\frac{|S|}{|B_D(2)|}\le e^{-\kappa d}
\quad\Longrightarrow\quad
\|\mathbf1_S\Pi_{[0,1]}(L_N)\|^2
\le4e^{-(\kappa-103/8)d}.
\tag{7}
$$

The new part is the finite-rank geometric estimate for the full-nine family, using the actual dimension of its fixed-spectrum color orbit. The proof needs neither a Haar-good event, a Fock ansatz, an inertia gap nor a matrix cap. Those enter only to identify the preceding negative-well centers inside the observed family.

## The complete enlarged family

For $N\ge400$, set

$$
m=\lfloor N/4\rfloor,\qquad b=N-2m,
$$

and let $Z_N^0$ have eigenvalues

$$
-\sqrt{\frac N{2m}}\quad(m\text{ times}),\qquad
0\quad(b\text{ times}),\qquad
+\sqrt{\frac N{2m}}\quad(m\text{ times}).
\tag{8}
$$

Then

$$
\operatorname{tr}_N Z_N^0=0,\qquad
\|Z_N^0\|_{2,N}=1,\qquad
\|Z_N^0\|_{\rm op}^2=\frac N{2m}\le\frac{17}{8}.
\tag{9}
$$

Indeed $N=4m+j$ with $0\le j\le3$, and $m\ge100$, so
$N/(2m)=2+j/(2m)\le17/8$. At ranks divisible by four this is exactly the matrix with spectrum $-\sqrt2,0,+\sqrt2$ and proportions $1/4,1/2,1/4$ from the preceding well.

Choose arbitrary $U_1,\ldots,U_4,V\in U(N)$ and real amplitudes

$$
p,q\ge0,\qquad p^2+q^2\le(9/5)^2,\qquad q^2\le1/10.
\tag{10}
$$

Define

$$
X_{2j-1}=\frac p2\operatorname{Re}U_j,\qquad
X_{2j}=\frac p2\operatorname{Im}U_j,\qquad
X_9=qVZ_N^0V^*,
$$

$$
y_i=N^{-1/2}\bigl(X_i-\operatorname{tr}_N(X_i)I\bigr).
\tag{11}
$$

The ninth matrix already has zero trace. Let $\mathcal F_N$ be the image of all these parameters, saturated under $SO(9)$.

The family is compact and invariant under gauge conjugation and spatial rotation. The real/imaginary HS identity and scalar trace removal give

$$
|y|^2\le p^2+q^2\le(9/5)^2.
\tag{12}
$$

Thus both tubes used in (1) lie strictly inside the ordinary ball of radius two. The preceding full-nine well centers are the special case

$$
p^2=\frac{157}{50},\qquad q^2=\frac1{10},\qquad V=I,
\tag{13}
$$

with the four good Haar unitaries and their scalar trace removal. All poor choices of the unitaries are included in the theorem.

## An orbit net with the actual color dimension

The unitary orbit of $Z_N^0$ has real dimension

$$
q_N=N^2-(2m^2+b^2)=4Nm-6m^2\le\frac58N^2.
\tag{14}
$$

The final inequality follows on writing $m=N/4-\delta$:
$q_N=5N^2/8-N\delta-6\delta^2$.

We use normalized HS distance on Hermitian and unitary matrices,

$$
\|A\|_{2,N}=N^{-1/2}\|A\|_{\rm HS}.
$$

Every point of this orbit has a representative $e^{iH}Z_N^0e^{-iH}$ with $H$ Hermitian, off-block relative to the three eigenspaces of $Z_N^0$, and

$$
\|H\|_{2,N}\le\pi.
\tag{15}
$$

Here is the global argument, without a local coordinate chart. Give $U(N)$ its bi-invariant normalized HS metric, and let
$\mathcal H=U(m)\times U(b)\times U(m)$ be the stabilizer. For a target coset $V\mathcal H$, choose a point of that compact coset with minimum distance from the identity, and a minimizing group geodesic to it. Its length is at most $\pi$, since a principal Hermitian logarithm of $V$ has normalized HS norm at most $\pi$. First variation with the endpoint free in the coset makes the endpoint velocity perpendicular to its tangent space. A group geodesic has the form $e^{itH}$; left translation preserves both the metric and its velocity. The perpendicularity therefore says exactly that $H$ is orthogonal to the block-diagonal Lie algebra, namely off-block. This proves (15). The argument does not require uniqueness of the minimizing logarithm or absence of a cut locus.

The real vector space of such $H$ has dimension $q_N$. A normalized-HS $\delta$-net in its radius-$\pi$ ball has at most

$$
(1+2\pi/\delta)^{q_N}
\tag{16}
$$

points. The exponential is 1-Lipschitz for HS distance, by its Duhamel integral with unitary left and right factors. Consequently its orbit image approximates $VZ_N^0V^*$ with normalized HS error at most

$$
2\|Z_N^0\|_{\rm op}\delta.
\tag{17}
$$

This pays only the true orbit dimension. No injectivity radius, smooth global section, orbit Jacobian or stabilizer deletion is needed.

Each of the four arbitrary unitaries also has a normalized-HS $\delta$-net of size at most $(1+2\pi/\delta)^{N^2}$, by exponentiating the full Hermitian radius-$\pi$ ball. Combining them with (16), the total matrix-parameter net has cardinal at most

$$
(1+2\pi/\delta)^{4N^2+q_N}
\le(1+2\pi/\delta)^{(37/8)N^2}.
\tag{18}
$$

## Finite covering cost for the full family and its tube

For fixed $p,q$ and spatial rotation, approximate all four unitaries in normalized HS distance by $\delta$, and the orbit representative by (17). In the native tuple norm, the squared output error is at most

$$
p^2\delta^2+4q^2\|Z_N^0\|_{\rm op}^2\delta^2
\le
\left[\left(\frac95\right)^2+\frac{15}{2}\cdot\frac1{10}\right]\delta^2
=\frac{399}{100}\delta^2<4\delta^2.
\tag{19}
$$

Choose $\delta=\epsilon/2$, so this error is less than $\epsilon$.

The amplitude map is 1-Lipschitz in $(p,q)$ for fixed matrix parameters: the first eight normalized components have total squared norm at most one when $p=1$, the ninth has norm one when $q=1$, and the two groups occupy orthogonal spatial coordinates. The amplitude domain in (10) has radius at most $9/5$ in $\mathbb R^2$. A net of mesh $\epsilon/(2N)$ therefore has at most

$$
(1+36N/(5\epsilon))^2
$$

points and output error at most $\epsilon/(2N)$.

Cover $SO(9)$ in Frobenius distance by mesh $\epsilon/(4N)$. Since every such rotation has Frobenius norm three, the standard ambient packing bound gives at most

$$
(1+24N/\epsilon)^{81}
$$

points. Its output error is at most $(9/5)\epsilon/(4N)<\epsilon/(2N)$, by (12).

Combining the three independent nets shows that every point of $\mathcal F_N$ is within $(1+1/N)\epsilon$ of a retained center. Therefore the entire closed $\epsilon$-tube is covered by Euclidean balls of radius $(2+1/N)\epsilon$. Dividing their total volume by that of $B_D(2)$ gives

$$
\boxed{
\frac{|\{\ell_N\le\epsilon\}|}{|B_D(2)|}
\le
(1+4\pi/\epsilon)^{(37/8)N^2}
(1+24N/\epsilon)^{83}
\left[(1+1/(2N))\epsilon\right]^{9d}.
}
\tag{20}
$$

The argument permits overlap between every net ball. It is an ambient volume estimate with no quotient-volume replacement.

Equivalently the volume rate is at least

$$
\kappa_N(\epsilon)=
9\log(1/\epsilon)-\frac{37}{8}\log(1+4\pi/\epsilon)
$$

$$
\hspace{2em}
-\frac{(37/8)\log(1+4\pi/\epsilon)
       +83\log(1+24N/\epsilon)}{N^2-1}
-9\log(1+1/(2N)).
\tag{21}
$$

## Exact all-rank calibrations

The following elementary logarithm bounds suffice for the narrow tube:

$$
\log1000>\frac{69}{10},\qquad
\log(1+4000\pi)<\frac{236}{25},\qquad
\log9600001<17.
$$

At $N=400$, with $\log(1+1/(2N))<1/(2N)$, they give

$$
\kappa_N(10^{-3})
>
\frac{2357701529}{127999200}
>
\frac{92}{5}.
\tag{22}
$$

For the wider tube use

$$
\log500>\frac{621}{100},\qquad
\log(1+2000\pi)<\frac{35}{4},\qquad
\log4800001<16,
$$

which give

$$
\kappa_N(2\cdot10^{-3})
>
\frac{657124299}{42666400}
>
\frac{77}{5}.
\tag{23}
$$

These bounds hold for every $N\ge400$, rather than just the displayed rank. Indeed $1/(N^2-1)$ and $1/N$ decrease; for $c>0$ the derivative numerator of
$\log(1+cN)/(N^2-1)$ is bounded above by
$N[1-2\log(1+cN)]<0$ in this range.

All scalar logarithm and exponential bounds, including the finite corrections and strict gaps below, are checked in the accompanying exact Fraction certificate. The only classical numerical input is $\pi<22/7$.

Using $\sqrt2<17/12$, the finite exponential bounds give

$$
\frac{81}{4}e^{94/45}-\frac{68}{3}>140,\qquad
\frac{81}{4}e^{64/45}-\frac{68}{3}>60.
\tag{24}
$$

Equations (5), (22)--(24) prove (1). Equations (7), (22)--(23) prove (2), because

$$
\frac{92}{5}-\frac{103}{8}=\frac{221}{40},
\qquad
\frac{77}{5}-\frac{103}{8}=\frac{101}{40}.
$$

Finally the distance to a fixed closed set is 1-Lipschitz, so
$\{\ell_N\le10^{-3}\}$ has margin at least $10^{-3}$ inside
$\Omega_N(2\cdot10^{-3})$. Apply (6) with $g=60$ and $E=50$ to obtain (3).

## Deleting the complete negative-well neighborhood from an actual source

The native operator-cap norm dominates the native Euclidean norm:

$$
|\Delta|^2
=\operatorname{tr}_N\!\left(N\sum_i\Delta_i^2\right)
\le
\left\|N\sum_i\Delta_i^2\right\|_{\rm op}
=N\tau(\Delta)^2.
\tag{25}
$$

Hence every preceding perturbation satisfying
$\sqrt N\,\tau(\Delta)\le10^{-3}$ lies in the first set in (2). This includes the entire fixed-width neighborhood on which the preceding comparison fiber stays uniformly negative.

Let $T_N$ be an original source map with

$$
\|T_N\|\le A,\qquad
\|L_N^{1/2}T_N\|^2\le e_N=o(h).
$$

The wider observation in (2), followed by a spectral split at one, gives

$$
\|\mathbf1_{\{\ell_N\le2\cdot10^{-3}\}}T_N\|
\le2A e^{-101d/80}+\sqrt{e_N}.
\tag{26}
$$

Choose a fixed one-dimensional sine/cosine partition angle that is $\pi/2$ for $\ell_N\le10^{-3}$ and zero for $\ell_N\ge3\cdot10^{-3}/2$, and put $\chi_N=\cos\vartheta_N$. It is gauge and spatially invariant, with a rank-independent Lipschitz bound $O(10^3)$. It deletes the whole original neighborhood and is supported away from it.

Its scalar IMS and first-order squared-charge costs are

$$
h^2\|\nabla\vartheta_N\|_\infty^2=O(h^2)=o(h).
$$

Equation (26) makes its operator Gram loss $o(h)$ as well. Thus $\chi_NT_N$ retains the original bounded $o(h)$ form source and its charge errors. No coordinate-dependent Fock or color projection is inserted.

This is a native form-source statement. It does not by itself replace the entire stopped parent coefficient or assert commutation with any compact hard projection.

## Exact compact response and current consequence

The published [bounded-right-action observation lemma](https://github.com/TheorySwampland/research-atlas-cache/blob/4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-global-inertia-response/work/compact-response-current.md#a-dimension-free-observation-lemma-for-a-bounded-right-action), at cache commit `4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e`, applies to a bounded map $T$ into the original Hamiltonian graph satisfying $L_nT=v(y)T\mu$, where $v$ is a bounded scalar multiplication operator with $\|v\|_\infty\le b$, $\|\mu\|\le M$, and $2bM\le1$. It requires no commutation of $T^*T$ with $\mu$. Use its native calibration $R=2$, $s=3/4$, $\theta=1/2$, and $W=22\sqrt2$, whose observer cost is less than $103/8$. Substituting (23) gives

$$
\|\mathbf1_{\{\ell_n\le2\cdot10^{-3}\}}T\|^2
\le\frac83 e^{-101d_n/40}\|T\|^2,
\qquad n\ge400.
\tag{27}
$$

For the actual compact response, $v=\alpha_nV_n$ is scalar and $\|\mu\|\le1$; the source bounds give $2\|v\|_\infty\|\mu\|\le1$ for $n\ge400$. For the actual total-product low inclusion $\Pi_\Lambda$, take $v=I$ and the child right action of norm at most $\alpha_n\Lambda$, so require $2\alpha_n\Lambda\le1$. This holds in the stated parent mass-window application for all sufficiently large parent ranks. The ordinary range projection of the compact response inherits the same exponent after its two onset factors cancel, exactly as in the preceding compact-response theorem. Subtracting that range from the actual total-product low spectral inclusion retains the whole exponent, with all spectator spaces and without commuting the two projections.

Here is the local-gradient transfer with the same exponent. Put $\varepsilon=10^{-3}$ and choose an invariant Lipschitz buffer $\xi_n$ equal to one on $\ell_n\le3\varepsilon/2$, zero on $\ell_n\ge2\varepsilon$, and with $\|\nabla_y\xi_n\|_\infty\le C/\varepsilon$. On its support the original potential has lower bound $-16\sqrt2$. Testing $L_nT=vT\mu$ against $\xi_n^2Tf$, applying scalar IMS, and taking the supremum over unit parameter vectors gives

$$
h_n^2\|\nabla_y(\xi_nT)\|^2
\le
\left(16\sqrt2+bM+h_n^2\|\nabla_y\xi_n\|_\infty^2\right)
\|\mathbf1_{\{\ell_n\le2\varepsilon\}}T\|^2.
$$

The scalar multiplication premise on $v$ is retained here, so it commutes with $\xi_n$. In particular the right-action term is bounded by
$b\|\xi_nT\|\|\xi_nT\mu\|\le bM\|\xi_nT\|^2$; the localized operator norm controls both $T$ and $T\mu$, and does not require their localized Gram operator to commute with $\mu$. Equation (27) therefore retains the exponent $101/40$ for the local gradient. Passing from the compact response to its range cancels the same onset factors as for its mass. Apply the identical Caccioppoli argument to the actual total-product low spectral inclusion, then subtract the two controlled families. This gives, in the inherited notation $C_n=1-P_{n,\tau}$, $s_n=\sqrt{d_n}\,n^{-1/6}$,

$$
\|\mathbf1_{\{\ell_n\le3\varepsilon/2\}}C_n\Pi_\Lambda\|^2
+(s_nh_n)^2
\|\mathbf1_{\{\ell_n\le3\varepsilon/2\}}\nabla_XC_n\Pi_\Lambda\|^2
\le C_\varepsilon e^{-101d_n/40}.
$$

These are actual spatial vectors, with all spectator spaces retained. The preceding fiber ansatz and the weaker margin-based exponent in (3) are not used in this transfer.

Insert these observations in the pinned [family-current calculation](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-fiber-family-current.md), retaining its complete original forced multiplet and residual $r_N$. The original $n^{5/3}$ curvature and Ward weights remain valid; a rank-independent cutoff derivative is no larger than the former $O(\sqrt n)$ derivative. For children of rank $n\ge m\ge400$,

$$
\frac{|\text{original-neighborhood curvature current}|
      +|\text{its Lipschitz Ward flux}|}{q}
\le C_{A,B}
\left[
N^{3/2}m^{2/3}e^{-(101/40)(m^2-1)}
+N^{19/6}r_N^2
\right].
\tag{28}
$$

The curvature observation includes the whole original $10^{-3}$ family tube. The Ward mask equals one there and is supported inside the wider tube. All source connections, discarded-vector feedback, pattern weights and continuous labels remain the ones in the inherited source equation.

With the authorized source floor $r_N=O(N^{-13/4})$ and

$$
m_N=\max\{400,\lceil2\sqrt{\log N}\rceil\},
$$

the relative bound becomes

$$
O_{A,B}\!\left(N^{-43/5}(1+\log N)^{1/3}\right)
+O_{A,B}(N^{-10/3})=o(1).
\tag{29}
$$

This termwise scalar current deletion concerns the specified family neighborhood. Smaller children and the complementary good-inertia geometry remain. No whole-coefficient sharp product replacement is inferred.

## Meaning of the positive gap

The previous full-nine construction demonstrated that its listed intrinsic fiber data do not make the optimized gauge-comparison multiplication potential positive. The present theorem evaluates a different piece of the original dynamics: confinement of an arbitrary spatial vector to the complete family neighborhood has a large native kinetic cost. After paying the actual worst negative fermion field, the complete Dirichlet operator still has the gaps in (1).

This conclusion does not depend on smooth continuation of the chosen occupation, any lower proper-color cutoff, or a favorable orbit-kinetic estimate. It applies to every actual Fock-valued spatial section in the domain, and hence also to any such proposed continuation of the preceding near-balanced vector.

The excluded neighborhood has fixed width at every rank. Its entire orbit- and rotation-saturated parameter class was paid in (20), including the correct $5N^2/8$ upper orbit dimension and all amplitudes in (10). The result does not exclude the complementary configurations or complete the finite-mass positive point-spectrum problem.

