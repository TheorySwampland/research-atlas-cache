# Intrinsic matrix-radius exclusion for nine arbitrary matrices

## Statement and scope

Write $d=N^2-1$, $D=9d$, and let the native configuration $y=(y_1,\ldots,y_9)$ consist of traceless Hermitian matrices, with

$$
 |y|^2=\sum_i\operatorname{Tr}(y_i^2),\qquad
 \|B\|_{2,N}=(N^{-1}\operatorname{Tr}(B^*B))^{1/2}.
$$
Define the intrinsic matrix-radius defect

$$
 Q_N(y)=N\sum_{i=1}^9y_i^2-|y|^2I,\qquad
 F_N(y)=\|Q_N(y)\|_{2,N}.
 \tag{1}
$$
This is gauge invariant and invariant under spatial $O(9)$. It imposes no chosen generators, word degree, matrix cap, block profile, Gram rank, or fermion occupation.

For $R>0$ and $0<\delta\le1$, put

$$
 \mathcal C_N(R,\delta)
 =\{y:|y|\le R,\ F_N(y)\le\delta R^2\}.
 \tag{2}
$$
The new geometric estimate, proved below from a Gaussian Fourier calculation, is

$$
 \boxed{\quad
 \frac{|\mathcal C_N(R,\delta)|}{|B_D(R)|}
 \le \min\left\{1,\frac{24N^2}{\delta}(37\delta)^{N^2}\right\},
 \qquad N\ge36.
 \quad}
 \tag{3}
$$
The bound holds for the complete intrinsic relation class. In particular it is not a covering estimate for a fixed polynomial parametrization.

Choose

$$
 \delta_0=2^{-26}.
 \tag{4}
$$
For every $N\ge400$, the right side in (3) is strictly smaller than $e^{-14d}$. The actual native canonical spectral projection therefore obeys

$$
 \boxed{\quad
 \|\mathbf1_{\mathcal C_N(2,\delta_0)}
       \mathbf1_{[0,1]}(L_N)\|^2
 \le4e^{-9d/8}.
 \quad}
 \tag{5}
$$
This uses the actual operator, the whole spectral projection, all fermion components, every spin sector and both parities. The theorem also applies to the smaller homogeneous relation class

$$
 0<|y|\le2,\qquad F_N(y)\le\delta_0|y|^2.
 \tag{6}
$$
Exact scalar matrix radius is a special case of (6). There are full-nine, irreducible exact centers at every sufficiently large even rank, as recorded below. The original point-spectrum question remains unresolved: these estimates give a new necessary restriction on a surviving source, not a proof that the complement has no source.

## Native input and provenance

The canonical native operator is

$$
 L_N=-d^{-2}\Delta+2U_N+2\Phi_N\ge0,\quad
 U_N\ge0,\quad
 \|\Phi_N(y)\|\le4\sqrt2|y|.
 \tag{7}
$$
The normalization is the accepted own-unit input in [the actual heat/source bridge](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-actual-heat-source-bridge.md). Every source-repository reference here is pinned to that same commit and remains read-only.

The [actual volume observer](https://github.com/TheorySwampland/research-atlas-cache/blob/0e191fbb6a7b186836e88be76dfe007ab6f5dd20/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-cap-free-source-geometry/work/volume-observation.md) proved in the earlier research-atlas-cache attempt gives, for any measurable $S\subset B_D(2)$ with $|S|/|B_D(2)|\le e^{-\kappa d}$,

$$
 \|\mathbf1_S\mathbf1_{[0,1]}(L_N)\|^2
 \le4e^{-(\kappa-103/8)d}.
 \tag{8}
$$
The only analytic operator input for (5) is (8). In particular no Gaussian approximation to a spectral vector is made: the Gaussian below is solely an exact device for computing ordinary configuration volume.

## A uniform small-ball bound for nine traceless Gaussian squares

Let $A_1,\ldots,A_9$ be independent centered Gaussian matrices on the real Hilbert space of traceless Hermitian matrices. In any real Hilbert--Schmidt orthonormal basis, their coordinates have variance $1/N$. Thus their joint density is proportional to

$$
 \exp\left[-\frac N2\sum_i\operatorname{Tr}(A_i^2)\right].
 \tag{9}
$$
Set $S=\sum_i A_i^2$, a random element of the full $N^2$-dimensional real space of Hermitian matrices. We prove the uniform bound

$$
 \boxed{\qquad
 \sup_{B=B^*}
 \mathbb P\{\|S-B\|_{2,N}\le\epsilon\}
 \le \min\{1,(4\epsilon)^{N^2}\},
 \qquad N\ge36.
 \qquad}
 \tag{10}
$$
There is no positivity, scalar, or norm assumption on the target $B$.

### A logarithmic sum inequality

For arbitrary real $x_1,\ldots,x_N$,

$$
 \sum_{i,j}\log(1+(x_i+x_j)^2)
 \ge\frac N2\sum_i\log(1+4x_i^2).
 \tag{11}
$$
Here is a proof retaining the diagonal terms. Let $X$ have the empirical law $N^{-1}\sum_i\delta_{x_i}$, and let $X'$ be an independent copy. Use

$$
 \log(1+a^2)=2\int_0^\infty
       e^{-t}\frac{1-\cos(at)}t\,dt.
 \tag{12}
$$
Writing $C=\mathbb E\cos(tX)$ and $S_1=\mathbb E\sin(tX)$, the integrand for

$$
 \mathbb E\log(1+(X+X')^2)
 -\tfrac12\mathbb E\log(1+4X^2)
$$
is, apart from the nonnegative factor $2e^{-t}/t$,

$$
 \tfrac12-C^2+S_1^2+\tfrac12\mathbb E\cos(2tX)
 =\operatorname{Var}(\cos(tX))+S_1^2\ge0.
 \tag{13}
$$
The integral is convergent at zero and infinity for this finite empirical law. This proves (11). Equal numbers of $x_i=a$ and $x_i=-a$ give equality, so its coefficient $N/2$ cannot be increased in general.

### Tracefree compression costs at most two extremal eigenvalues

For Hermitian $K$, let

$$
 \mathscr L_K(A)=\tfrac12(KA+AK)
$$
on the full real Hermitian space, and let $\mathscr L_K^0$ denote its orthogonal compression to traceless matrices. For any self-adjoint operator $T$, its codimension-one compression $T_0$, and $a\ge0$, eigenvalue interlacing gives

$$
 \det(I+aT^2)
 \le(1+a\|T\|^2)^2\det(I+aT_0^2).
 \tag{14}
$$
For completeness, order the eigenvalues decreasingly. All positive eigenvalues of $T$, except possibly the largest, are bounded above by distinct positive eigenvalues of the compression. All negative eigenvalues, except possibly the most negative, have their absolute values bounded above by distinct negative compressed eigenvalues. These two lists are disjoint. Their factors $1+a\lambda^2$ are therefore dominated by compressed factors; any unused compressed factor is at least one. Bounding each of the two omitted factors by $1+a\|T\|^2$ proves (14). The argument also covers a missing positive or negative list.

One has $\|\mathscr L_K\|=\|K\|_{\mathrm{op}}$. Gaussian integration on the traceless space gives the characteristic function

$$
 \phi(K)=\mathbb E e^{i\operatorname{Tr}(KS)}
 =\det\nolimits_0(I-2i\mathscr L_K^0/N)^{-9/2},
$$
where the determinant power is the Gaussian branch continued from $K=0$, equivalently the product of the scalar Gaussian factors over the real eigenvalues. The absolute value used below is branch independent, and

$$
 |\phi(K)|=\det\nolimits_0
       (I+4(\mathscr L_K^0)^2/N^2)^{-9/4}.
 \tag{15}
$$
If $\lambda_1,\ldots,\lambda_N$ are the eigenvalues of $K$, then

$$
 \det\nolimits_{\mathrm{Herm}}
 (I+4\mathscr L_K^2/N^2)
 =\prod_{i,j}\left(1+\frac{(\lambda_i+\lambda_j)^2}{N^2}\right).
 \tag{16}
$$
Indeed the diagonal real directions have eigenvalues $\lambda_i$, and each off-diagonal pair has the real multiplicity two and eigenvalue $(\lambda_i+\lambda_j)/2$.

Combining (11), (14), (15) and

$$
 1+4\|K\|_{\mathrm{op}}^2/N^2
 \le\det\nolimits_N(I+4K^2/N^2)
$$
gives

$$
 |\phi(K)|
 \le\det\nolimits_N(I+4K^2/N^2)^{-\alpha_N},
 \qquad
 \alpha_N=\frac{9N}{8}-\frac92.
 \tag{17}
$$
For $N\ge36$, $\alpha_N\ge N$. This is the point where nine components supply enough integrability after retaining the original traceless constraint.

### Fourier inversion and its constants

Put $m=N^2$ and $p=N(N-1)/2$. Lebesgue measure throughout is the measure in real Hilbert--Schmidt orthonormal coordinates. The Hermitian Weyl integration normalization is

$$
 \int_{\mathrm{Herm}_N}f(K)\,dK
 =\frac{(2\pi)^p}{\prod_{j=1}^N j!}
   \int_{\mathbb R^N}f(\operatorname{diag}x)
      \prod_{i<j}(x_i-x_j)^2\,dx
 \tag{18}
$$
for conjugation-invariant integrable $f$. Its constant follows by applying the formula to $e^{-\operatorname{Tr}K^2/2}$: the left side is $(2\pi)^{m/2}$; the eigenvalue integral is $(2\pi)^{N/2}\prod_{j=1}^N j!$, obtained by the monic Hermite-polynomial Gram determinant. This fixes all real-coordinate and off-diagonal factors.

The elementary bound

$$
 (x-y)^2\le2(1+x^2)(1+y^2)
$$
and $\alpha_N\ge N$ imply

$$
 \begin{split}
 \int_{\mathrm{Herm}_N}\det(I+K^2)^{-\alpha_N}\,dK
 &\le
 \frac{(2\pi)^p2^p}{\prod_{j=1}^N j!}
 \prod_{i=1}^N
 \int_{\mathbb R}(1+x_i^2)^{-(\alpha_N-N+1)}dx_i\\
 &\le
 \frac{(4\pi)^p\pi^N}{\prod_{j=1}^N j!}.
 \end{split}
 \tag{19}
$$
Thus $\phi$ is in $L^1$, and Fourier inversion gives a bounded continuous density $f_S$ on the full Hermitian space. Equations (17)--(19), with $K=(N/2)X$, give

$$
 \|f_S\|_\infty
 \le\frac1{(2\pi)^m}\left(\frac N2\right)^m
       \frac{(4\pi)^p\pi^N}{\prod_{j=1}^N j!}
 =\frac{N^m}{2^{m+N}\pi^p\prod_{j=1}^N j!}.
 \tag{20}
$$
The elementary factorial bound

$$
 \prod_{j=1}^N j!\ge N^{m/2}e^{-m}
 \tag{21}
$$
follows by summing $\log j!\ge j\log j-j$, using

$$
 \sum_{j=1}^N j\log j
 \ge\int_1^N x\log x\,dx
 =\tfrac12N^2\log N-\tfrac14N^2+\tfrac14.
$$
The resulting lower bound exceeds $\tfrac12N^2\log N-N^2$ by $(N-1)^2/4$.

An $m$-dimensional Euclidean ball of radius $r$ satisfies

$$
 |B_m(r)|\le
 \left(\sqrt{\frac{2\pi e}{m}}\,r\right)^m.
 \tag{22}
$$
This follows directly by integrating the Gaussian
$\exp[-m|x|^2/(2r^2)]$, which is at least $e^{-m/2}$ on that ball; no asymptotic Stirling formula is required.

The event in (10) is an HS ball of radius $\sqrt N\,\epsilon$. Multiplying (20)--(22) gives

$$
 \mathbb P\{\|S-B\|_{2,N}\le\epsilon\}
 \le
 \left(\frac{e^{3/2}}{\sqrt2}\epsilon\right)^m
 \left(\frac{\sqrt\pi}{2}\right)^N
 \le(4\epsilon)^m.
 \tag{23}
$$
The final inequality uses $\pi<4$ and $e<3$, so $e^3/2<27/2<16$. This proves the claimed uniform bound.

## Transfer from Gaussian probability to native volume

Fix $R>0$, and choose

$$
 \sigma^2=\frac{N^2R^2}{D}.
 \tag{24}
$$
Let $y_i=(\sigma/\sqrt N)A_i$, with the traceless Gaussian matrices from (9). Each of the $D$ real native coordinates has variance $\sigma^2/N^2=R^2/D$. Its density is

$$
 p_R(y)=\left(\frac D{2\pi R^2}\right)^{D/2}
             e^{-D|y|^2/(2R^2)}.
 \tag{25}
$$
The minimum on $B_D(R)$ occurs at its boundary. For every measurable $\Omega\subset B_D(R)$,

$$
 \frac{|\Omega|}{|B_D(R)|}
 \le V_D\,\mathbb P_R(\Omega),\qquad
 V_D=\Gamma(D/2+1)e^{D/2}(2/D)^{D/2}.
 \tag{26}
$$
A convenient completely elementary bound is

$$
 V_D\le4\sqrt D\le12N\qquad(D\ge8).
 \tag{27}
$$
To check it, set $x=D/2\ge4$ and substitute $t=x(1+u)$ in the gamma integral. Then

$$
 V_D=x\int_{-1}^{\infty}
       \exp[x(\log(1+u)-u)]\,du.
$$
On $(-1,0)$, $\log(1+u)-u\le-u^2/2$; on $(0,1)$ it is at most $-u^2/4$; and on $(1,\infty)$ it is at most $-u/4$. The latter two inequalities follow from

$$
 u-\log(1+u)=\int_0^u\frac{v}{1+v}\,dv
 \ge\frac{u^2}{2(1+u)}.
$$
Consequently

$$
 V_D\le(1+2^{-1/2})\sqrt{\pi x}+4e^{-x/4}
 <5\sqrt x<4\sqrt D.
$$
For the middle strict bound use $\sqrt\pi<2$, $2^{-1/2}<3/4$, and $4e^{-x/4}\le2\le\sqrt x$. This proves (27).

It remains to cover only one scalar target parameter. On $\mathcal C_N(R,\delta)$, the scalar $c=|y|^2$ belongs to $[0,R^2]$. Choose $\lceil N/\delta\rceil+1$ equally spaced nodes including both endpoints. Their mesh is at most $\delta R^2/N$, their number is at most

$$
 N/\delta+2\le2N/\delta
$$
and the nearest target is within $\delta R^2/(2N)$. Hence every point of the relation class belongs to one of the events

$$
 \left\|N\sum_i y_i^2-c_jI\right\|_{2,N}
 \le(1+1/(2N))\delta R^2.
 \tag{28}
$$
Since $N\sum_i y_i^2=\sigma^2S$, (10), (24) and $D=9(N^2-1)$ bound the probability of each event by

$$
 \left[
 36(1-N^{-2})(1+1/(2N))\delta
 \right]^{N^2}
 \le(37\delta)^{N^2}
 \quad(N\ge36).
 \tag{29}
$$
The union bound and (27) prove (3). No relationship between the Gaussian law and a physical state has been assumed.

## Fixed-width calibration and actual observation

At $\delta_0=2^{-26}$, define

$$
 a=26\log2-\log37.
$$
The logarithm of the nontrivial bound in (3) is

$$
 \log24+2\log N+26\log2-aN^2.
 \tag{30}
$$
The elementary strict bounds

$$
 \log2>69/100,\qquad
 \log37<181/50,\qquad
 \log2<7/10,\qquad \log24<4
$$
give $a>358/25=14.32$. Also $2\log N\le N/10$ for $N\ge400$: it holds at 400 and the derivative of $N/10-2\log N$ is positive there and thereafter. Thus the positive terms in (30) are less than $N/10+111/5$. For $N\ge400$,

$$
 \frac8{25}N^2+14>N/10+111/5.
$$
Therefore (30) is strictly smaller than $-14(N^2-1)$. This is a finite all-rank estimate, not only an asymptotic entropy rate.

The scalar logarithm bounds are certified by the accompanying pure-standard-library Fraction calculation. They are deliberately loose. For example $e^{69/100}<2<e^{7/10}$, $e^{181/50}>37$, and $e^4>24$; all have substantial rational margins. The certificate also checks the all-$N\ge400$ polynomial remainder and the current powers below. It verifies constants, not the analytic Fourier proof or any numerical BFSS spectrum.

Applying (8) with $\kappa=14$ yields (5), because

$$
 14-\frac{103}{8}=\frac98.
 \tag{31}
$$
For a bounded original form source $T_N$ with

$$
 \|T_N\|\le A,\qquad
 \|L_N^{1/2}T_N\|^2\le e_N,
$$
splitting at energy one gives the actual source estimate

$$
 \|\mathbf1_{\mathcal C_N(2,\delta_0)}T_N\|
 \le2A e^{-9d/16}+\sqrt{e_N}.
 \tag{32}
$$
In particular its squared occupation is $o(h)$ for every original $e_N=o(h)$ source, where $h=d^{-1}$.

## Scalar source deletion has $o(h)$ derivative cost

The new invariant is locally Lipschitz with a rank-explicit bound. Writing $P_0$ for scalar trace removal, one has

$$
 Q_N(y)=P_0\!\left(N\sum_i y_i^2\right).
$$
Orthogonal contraction in normalized HS norm and Cauchy--Schwarz give

$$
 |DF_N(y)[z]|
 \le\sqrt N\left\|\sum_i(y_iz_i+z_iy_i)\right\|_{\mathrm{HS}}
 \le2\sqrt N\,|y|\,|z|.
 \tag{33}
$$
Thus its Lipschitz constant on $B_D(2)$ is at most $4\sqrt N$.

Choose a scalar partition angle that is $\pi/2$ on

$$
 K_N=\{|y|\le9/5,\ F_N(y)\le2\delta_0\},
$$
vanishes outside $\{|y|<2,\ F_N(y)<4\delta_0\}$, and has

$$
 |\nabla\theta_N|^2\le C(1+N/\delta_0^2).
 \tag{34}
$$
Such an angle is obtained from fixed one-dimensional radial and defect cutoffs; Lipschitz approximation suffices in the form domain. Set $\chi_N=\cos\theta_N$. Then $\chi_N=0$ on $K_N$, equals one outside the relation neighborhood, and the IMS cost satisfies

$$
 h^2\|\nabla\theta_N\|_\infty^2
 =O(N^{-3})=o(h).
 \tag{35}
$$
Consequently scalar multiplication by $\chi_N$ preserves every bounded $o(h)$ form source. Equations (5) and (32) give $o(h)$ Gram loss; (35) gives $o(h)$ form and first-order squared charge errors under the accepted canonical scalar-cutoff identities. No moving color or Fock projection is inserted.

This deletion statement is localized inside radius two. It does not claim an all-radius exclusion at the same fixed defect tolerance.

## Compact response and original current

The previously proved [exact compact-response observer](https://github.com/TheorySwampland/research-atlas-cache/blob/4c9d9b114b5b9b0e1a0c31cb1be6e3eaf044802e/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261027-global-inertia-response/work/compact-response-current.md) applies to a Hilbert-space-valued map satisfying

$$
 L_nT=vT\mu,\qquad \|v\|\le b,\quad\|\mu\|\le M,
$$
without a commutation assumption on $T^*T$ and $\mu$. With the same radius-two volume estimate and $2bM\le1$, it gives

$$
 \|\mathbf1_{\mathcal C_n(2,\delta_0)}T\|^2
 \le\frac83e^{-9d_n/8}\|T\|^2,\qquad n\ge400.
 \tag{36}
$$
This is a direct substitution of $\kappa=14$ in the earlier exact-response theorem. The Gaussian law has no role in $T$; it was used only to establish (3).

For the original compact response from the pinned [hard-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-hard-current-energy.md), the already established hypotheses are

$$
 H_nT_n=V_nT_n\mu_n,\quad
 \|\mu_n\|\le1,\quad\|V_n\|\le\beta,\quad
 \beta=\frac{81}{32}+\frac{\pi^2}{8},
$$
$$
 \|T_n\|\le C R_n,\qquad
 \|T_nf\|\ge\frac{R_n}{2\sqrt\beta}\|f\|,
 \qquad
 L_n=\alpha_nH_n,\quad
 \alpha_n=\frac2{d_nn^{1/3}}.
 \tag{37}
$$
The condition $2\alpha_n\beta<1$ holds for $n\ge4$. Passing from $T_n$ to the ordinary projection $P_{n,\tau}$ on its range cancels the two onset factors $R_n$. Subtracting it from a genuine total-product spectral inclusion $\Pi_\Lambda$, with $2\alpha_n\Lambda\le1$, gives

$$
 \|\mathbf1_{\mathcal C_n(2,\delta_0)}
       (1-P_{n,\tau})\Pi_\Lambda\|^2
 \le C e^{-9d_n/8},\qquad 0\le\tau\le\tfrac12.
 \tag{38}
$$
There is no commutation of $P_{n,\tau}$ with $\Pi_\Lambda$. The whole zero kernel and all spectator spaces are retained.

For derivatives, choose $\xi_n$ supported in $\mathcal C_n(2,\delta_0)$, equal to one on $\{|y|\le19/10,F_n(y)\le3\delta_0\}$, and with $\|\nabla_y\xi_n\|\le C_{\delta_0}\sqrt n$. Scalar Caccioppoli retains the exponent in (38), since $h_n^2n=O(n^{-3})$ and the potential floor on its support is $-16\sqrt2$. Thus, in the original component coordinates $X=s_ny$,

$$
 \begin{split}
 &\|\mathbf1_{\{|y|\le19/10,F_n\le3\delta_0\}}
       (1-P_{n,\tau})\Pi_\Lambda\|^2\\
 &\quad+(s_nh_n)^2
 \|\mathbf1_{\{|y|\le19/10,F_n\le3\delta_0\}}
       \nabla_X(1-P_{n,\tau})\Pi_\Lambda\|^2
 \le C_{\delta_0}e^{-9d_n/8}.
 \end{split}
 \tag{39}
$$
For curvature, use the whole measurable class $\mathcal C_n(2,\delta_0)$. For Ward flux, choose a scalar $\chi_n$ equal to one on $K_n$, supported in $\{|y|<19/10,F_n<3\delta_0\}$, with gradient $O_{\delta_0}(\sqrt n)$. This has the same rank derivative cost as the pinned [family-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-fiber-family-current.md).

Retain that theorem's entire original forced multiplet

$$
 T_\alpha\eta=q\eta\Gamma_\alpha+e_\alpha,\qquad
 \|\eta\|\le1,\quad\|e_\alpha\|\le r_N,\quad
 q^2\in[A/(2N),B/(2N)].
 \tag{40}
$$
Its original total-energy split and both low/high mixed orientations remain unchanged. Inserting (38)--(39), summing children $n_j\ge m\ge400$, and using rank conservation gives

$$
 \boxed{
 \frac{|\text{intrinsic-relation curvature current}|
       +|\text{inner-relation Ward flux}|}{q}
 \le C_{A,B,\delta_0}
 \left[
  N^{3/2}m^{2/3}e^{-(9/8)(m^2-1)}
  +N^{19/6}r_N^2
 \right].
 }
 \tag{41}
$$
The curvature term covers the whole relation class; the Ward term is the flux of the just-defined smooth $\chi_n$. No derivative bound is imposed on an unrelated previously retained weight. The original connection terms and discarded-vector feedback are all in the residual of (40).

At the already authorized source floor $r_N=O(N^{-13/4})$, choose

$$
 m_N=\max\{400,\lceil2\sqrt{\log N}\rceil\}.
$$
Since $m_N^2\ge4\log N$, (41) becomes

$$
 \boxed{
 \frac{|\text{intrinsic-relation curvature current}|
       +|\text{inner-relation Ward flux}|}{q}
 =O\!\left(N^{-3}(1+\log N)^{1/3}\right)
    +O(N^{-10/3}).
 }
 \tag{42}
$$
The exact rank powers are $3/2-(9/8)\cdot4=-3$ and $19/6-2(13/4)=-10/3$. This removes the new intrinsic relation class from the large-child current at $o(q)$ cost. All smaller children and the complementary matrix geometry remain.

## Regular full-nine irreducible exact centers

At every even $N=2m\ge4$, let $J_1=\operatorname{diag}(I_m,-I_m)$, let $T$ be diagonal with distinct entries in $(0,\pi)$, and set

$$
 J_2=
 \begin{pmatrix}\cos T&\sin T\\ \sin T&-\cos T\end{pmatrix},
 \qquad
 J_3=
 \begin{pmatrix}0&U\\U^*&0\end{pmatrix},
 \tag{43}
$$
where $U$ is a unitary with every entry nonzero, for example the discrete Fourier matrix. These are traceless Hermitian involutions. A matrix commuting with $J_1$ is block diagonal. Commutation with $J_2$, whose $\cos T$ has simple spectrum and whose $\sin T$ is invertible, forces the form $\operatorname{diag}(D,D)$ with $D$ diagonal. Commutation with $J_3$ gives $DU=UD$; all entries of $U$ are nonzero, so $D$ is scalar. The common commutant of the three involutions is therefore scalar.

The conjugacy orbit of $J_1$ spans the real space of traceless Hermitian matrices. Indeed its span is a nonzero adjoint-invariant real subspace; differentiating invariance gives an ideal in the simple real Lie algebra $\mathfrak{su}(N)$, after multiplying by $i$. It must be the entire space. Since $d\ge15$, six further conjugates $J_4,\ldots,J_9$ can be chosen successively outside the preceding span (and $J_1,J_2,J_3$ may first be chosen independent).

The tuple

$$
 y_i=\frac r{3\sqrt N}J_i,\qquad 1\le i\le9,
 \tag{44}
$$
has

$$
 |y|=r,\qquad
 N\sum_i y_i^2=r^2I,\qquad
 \operatorname{rank}(\operatorname{Tr}y_iy_j)_{i,j=1}^9=9,
$$
and scalar common commutant. Taking $r=9/5$ places it in the actual excluded core. This establishes exact irreducible full-nine centers. It does not assert a rank-uniform lower inertia gap or a uniform lower Gram eigenvalue for this explicit construction.

For $N$ divisible by four, the centers can additionally be made regular points of the exact matrix relation. Split the color space into four equal blocks and let $D_1,D_2,D_3$ be the three diagonal balanced involutions whose block sign triples are

$$
 (+,+,+),\quad(+,-,-),\quad(-,+,-),\quad(-,-,+).
 \tag{45}
$$
Thus $D_1=\operatorname{diag}(I_{N/2},-I_{N/2})$. Add the two off-diagonal involutions from (43), using this $D_1$ for the half-space split. These first five matrices are linearly independent: the first three are independent diagonal sign patterns; the next has invertible diagonal off-diagonal block $\sin T$; and the final matrix has a dense off-diagonal block $U$, which cannot be a scalar multiple of $\sin T$. Add four further conjugates of $D_1$, each outside the previous span. The resulting nine involutions are linearly independent and have scalar common commutant by the same three-matrix commutant argument.

It remains to check regularity, which already follows from $D_1,D_2,D_3$. For the map $Q(X)=(\sum_iX_i^2)_0$, a traceless Hermitian matrix $K$ is in the kernel of the adjoint differential exactly when

$$
 (X_iK+KX_i)_0=0\quad\text{for every }i.
 \tag{46}
$$
Apply this to the first three diagonal sign matrices. Any two distinct block sign triples in (45) share a sign in at least one coordinate. The corresponding anticommutator therefore forces the entire off-diagonal block of $K$ to vanish. In a diagonal block, the anticommutator equations force $K$ to be scalar, say $k_a I$. Trace removal says that $k_a$ times the $a$-th sign triple is one common vector, independent of $a$. The four sign triples are not parallel, so that vector is zero and every $k_a=0$. Thus $K=0$.

The differential is consequently surjective onto the $d$-dimensional traceless Hermitian space. At the scaled tuple (44), the implicit-function theorem yields a local exact-relation manifold of dimension $9d-d=8d$. Its fixed-radius section has dimension $8d-1$: radial scaling is a tangent direction of the relation and changes the radius. Full spatial rank and scalar common commutant persist in an open part of this regular stratum at each fixed $N$.

This demonstrates a regular full-nine irreducible relation class of leading dimension $8N^2$, compared with the earlier specific four-unitary polynomial image's dimension bound $4N^2+83$. No rank-uniform inertia gap, Gram lower bound, or negative fermion-fiber conclusion is asserted for these centers.

## Remaining boundary

The theorem deletes an entire nonlinear matrix-relation neighborhood from the actual bounded core. Its proof uses all nine unconstrained matrix variables, and has entropy exponent $N^2$ coming from an intrinsic matrix constraint. It supplies a volume and actual-current estimate without a generator or word-length premise. The regular-stratum comparison above concerns the exact four-unitary image; no assertion that every new relation center lies outside every previously excluded neighborhood is required.

Nothing here proves that the complement $F_N(y)>\delta_0|y|^2$ lacks a low-energy source. No positive atom, heat-trace closure, source capture, or global compactness follows just from the new restriction. Those remain properties of the original canonical dynamics.

