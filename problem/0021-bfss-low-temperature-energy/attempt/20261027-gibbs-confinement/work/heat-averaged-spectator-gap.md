# Heat-averaged spectator separation

## Result and scope

A bounded irreducible spectator can be separated from every Hermitian corner tuple by a fixed finite family of scalar translations with a rectangular gap of order `n^(-2/9)`. The constant is independent of the spectator rank `q<=n`. A positive fraction of the translations work at every corner, so the localization derivative bound does not pay the number of branches.

The previous pinned [translated-expander theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/translated-expander-gap.md) gives a gap of order `q/n`. The new bound is stronger when `q=o(n^(7/9))`, which includes the screening range used in the companion. The two results need not be ordered for all rank pairs. No physical Gibbs distribution, BFSS path-integral positivity, or bound on the corner operator norm is assumed here.

The mechanism is finite-matrix Gaussian spectral averaging, together with a shifted adjoint-gap estimate and a Brownian-bridge identity for unitary matrix transport. This is a deterministic existence/localization theorem, not a stochastic simulation. Its application to the complete Hamiltonian is in [heat-improved screen recovery](heat-improved-screen-recovery.md).

## Convention

For `d` Hermitian matrices `A_i` of size `n` and `B_i` of size `q`, let
\[
L_{A,B}(v)Z=\bigl(A_iZ-ZB_i-v_iZ\bigr)_{i=1}^d,
\qquad K_{A,B}(v)=L_{A,B}(v)^*L_{A,B}(v),
\tag{1}
\]
acting on the complex Hilbert space `M_(n,q)` with Hilbert--Schmidt norm. The finite matrices `K` are not BFSS Hamiltonians. Put
\[
\sigma_{A,B}(v)=\sqrt{\lambda_{\min}K_{A,B}(v)}.
\]
This function is one-Lipschitz in `v`. For fixed `v`, it is also one-Lipschitz in the full Hilbert--Schmidt tuple metric on `A`, and invariant under corner conjugation.

For the application, `d=9`. Assume a spectator family with uniform constants `g_0>0`, `B_0<infinity` such that
\[
\sum_{i=1}^9\|[B_i,Z]\|_2^2\ge g_0\|Z\|_2^2
\quad(\operatorname{Tr}Z=0),\qquad
\sum_i\|B_i\|_{\rm op}^2\le B_0^2.
\tag{2}
\]
The first inequality is on complex matrices. The bounded expander family and the finitely many small-rank choices are the already recorded spectator input. At `q=1` the traceless space is zero and its gap condition is vacuous; take the scalar spectator to be zero.

## Gaussian averaging without commuting the matrices

For any Hermitian `D x D` matrices `T_1,...,T_d` and `s>0`,
\[
\boxed{\int_{\mathbb R^d}\operatorname{Tr}
 e^{-s\sum_i(T_i-v_iI)^2}\,dv
\le D(\pi/s)^{d/2}.}
\tag{3}
\]
A short proof uses Lieb's concavity theorem: for fixed Hermitian `H`,
`F_H(X)=Tr exp(H+log X)` is concave and homogeneous of degree one on positive matrices. Hence on a finite interval, homogeneous Jensen gives
\[
\int_{-R}^R F_H(X_v)\,dv\le F_H\left(\int_{-R}^RX_v\,dv\right).
\]
Set `X_v=exp[-s(T-vI)^2]`. Spectral calculus gives its integral over the whole line as `sqrt(pi/s) I`. Letting `R` increase proves
\[
\int_{\mathbb R}\operatorname{Tr}e^{H-s(T-vI)^2}\,dv
\le\sqrt{\pi/s}\operatorname{Tr}e^H.
\]
Integrate one variable at a time to obtain (3). Positivity permits Tonelli. All integrals are finite; a tuple-norm lower bound by `(|v|-C_T)^2` outside a fixed ball also proves this directly. Only monotonicity of the *trace* exponential is used in passing from a finite interval to the whole integral, not operator monotonicity of the exponential or a false multivariate Golden--Thompson inequality.

Applied naively to (1), (3) has dimension `nq`. The next two steps remove the factor `q` at the heat scale needed below.

## The adjoint gap remains positive under every real scalar shift

Under (2), define
\[
g_*:=\frac{g_0}{(2+8B_0/\sqrt{g_0})^2}>0.
\tag{4}
\]
Then, on the traceless matrices, for every `v in R^9`,
\[
\boxed{K_{B,B}(v)\big|_{\operatorname{Tr}=0}\succeq g_*I.}
\tag{5}
\]
This is a statement about the *whole sum* of shifted commutators, not about each commutator separately.

To prove it, take a traceless `Z` of Hilbert--Schmidt norm one and set
`e=sum_i ||[B_i,Z]-v_iZ||_2^2`. The Hermitian block matrix with off-diagonal block `Z`, and the one-Lipschitz scalar function `abs`, give
\[
\sum_i\|[B_i,|Z|]\|_2^2\le2e.
\tag{6}
\]
Indeed, the commutator norm of a Lipschitz functional calculus is bounded in Hilbert--Schmidt norm by checking divided differences in an eigenbasis of that block matrix; its comparison block is `diag(B_i,B_i+v_iI)`. The scalar shifts disappear from the commutator with `|Z|`.

Let `Z=U|Z|`, extending the polar factor to a unitary matrix. From (2), (6), and `Tr |Z|^2=1`,
\[
\left\|Z-U/\sqrt q\right\|_2^2
=2\left(1-\frac{\operatorname{Tr}|Z|}{\sqrt q}\right)
\le4e/g_0.
\tag{7}
\]
The inequality follows by putting `w=1-(Tr|Z|)^2/q`: the expander bounds `w<=2e/g_0`, and `2(1-sqrt(1-w))<=2w`.

The trace-ideal product inequality then implies
\[
\|Z^*Z-I/q\|_1\le4\sqrt{e/g_0},\qquad
\|ZZ^*-I/q\|_1\le4\sqrt{e/g_0}.
\tag{8}
\]
Write `mu_i=Tr Z^*[B_i,Z]=Tr B_i(ZZ^*-Z^*Z)`. These numbers are real, and
\[
|\mu|\le8B_0\sqrt{e/g_0},\qquad
|v-\mu|\le\sqrt e.
\]
Consequently
\[
\left(\sum_i\|[B_i,Z]\|_2^2\right)^{1/2}
\le\sqrt e+|v|
\le(2+8B_0/\sqrt{g_0})\sqrt e.
\]
The left side is at least `sqrt(g_0)` because `Tr Z=0`. This proves (5). The proof allows singular `Z` and uses no assumption that the polar factor is close to the identity.

## Bridge averaging and the spectator dimension

For general `d` define the integrated trace
\[
I_{A,B}(s)=\int_{\mathbb R^d}\operatorname{Tr}e^{-sK_{A,B}(v)}\,dv.
\]
Let `W` be Brownian motion with covariance `2t I_d`. On the same path solve the unitary Stratonovich equations
\[
dU_A=i\sum_i A_iU_A\circ dW_i,\qquad
dU_B=i\sum_i B_iU_B\circ dW_i,
\qquad U_A(0)=I_n,\qquad U_B(0)=I_q.
\]
If `E_(0,0)^s` denotes the Brownian bridge of duration `s` from zero to zero, then
\[
\boxed{I_{A,B}(s)=(\pi/s)^{d/2}
\mathbb E_{0,0}^{s}\bigl[\operatorname{Tr}U_A(s)
\overline{\operatorname{Tr}U_B(s)}\bigr].}
\tag{9}
\]
Here is the normalization and justification. The representation on `M_(n,q)` is `Z -> U_AZU_B^*`; its generators are the Hermitian maps `T_i Z=A_iZ-ZB_i`. Ito conversion gives
\[
\mathbb E\left[e^{-iv\cdot W_s}(U_A\otimes\overline{U_B})\right]
=e^{-s\sum_i(T_i-v_iI)^2}.
\]
Fourier integration at endpoint zero yields (9), since
`(2pi)^d(4pi s)^(-d/2)=(pi/s)^(d/2)`. One can insert `exp(-epsilon |v|^2)` first; the resulting Gaussian approximate identity acts on the continuous matrix-valued transition density. Letting `epsilon` decrease to zero gives (9). All connection matrices are finite and constant, so the unitary stochastic equations and their smooth uniformly elliptic transition kernels have no singular-coefficient issue. This is also the constant-connection case of the vector-bundle Feynman--Kac formula.

For `A=B`, the character in (9) is `|Tr U_B|^2`. The scalar matrix line is invariant and contributes exactly `(pi/s)^(d/2)` to `I_(B,B)`. On the traceless space, (5) and (3) at time `s/2` give
\[
\mathbb E_{0,0}^{s}|\operatorname{Tr}U_B(s)|^2
\le1+2^{d/2}(q^2-1)e^{-g_*s/2}.
\tag{10}
\]
For arbitrary `A`, `|Tr U_A|<=n`. Cauchy--Schwarz in the bridge measure proves
\[
\boxed{I_{A,B}(s)\le n(\pi/s)^{d/2}
\left[1+2^{d/2}(q^2-1)e^{-g_*s/2}\right]^{1/2}.}
\tag{11}
\]
The expectation in (9) is not presumed pointwise positive; absolute values and Cauchy--Schwarz suffice. At `q=1` the bracket in (11) is exactly one. No claim of positivity for a twisted *BFSS thermal trace* or a fermionic path-integral integrand has entered any step.

## A fixed grid with a majority of usable translations

Return to `d=9`. Choose a positive constant
\[
r_0\le\min\{1/4,\sqrt{g_0}/4,1/(4\sqrt{2\pi\mathrm e})\},
\qquad r_n=r_0 n^{-1/9}.
\tag{12}
\]
For all sufficiently large `n`, uniformly over `1<=q<=n`, the bracket in (11) at `s=1/(2r_n^2)` is at most two. This follows, for example, from
\[
2^{9/2}n^2\exp[-g_* n^{2/9}/(4r_0^2)]\le1.
\]
Thus the set of translations with `sigma_(A,B)(v)<=3r_n` has Lebesgue measure at most
\[
 e^{9/2}I_{A,B}(1/(2r_n^2))
\le2n(2\pi\mathrm e)^{9/2}r_n^9
\le2/4^9.
\tag{13}
\]
This estimate is uniform in every Hermitian `A`, with no bound on its size.

Partition `[-1,1]^9` into `s_n^9` equal cubes, where `s_n=ceil(3/r_n)`, and use their centers `b_j`. Every point of a cell is at distance at most `3/s_n<=r_n` from its center. If the center has `sigma<=2r_n`, the entire cell is in the bad set in (13). Since that bound is less than one quarter of the cube volume, at least three quarters of the centers obey `sigma>2r_n`. In particular
\[
\boxed{J_n=s_n^9=O(n),\quad |b_j|\le3,\quad
\#\{j:K_{A,B}(b_j)\succ4r_n^2I\}\ge3J_n/4.}
\tag{14}
\]
The family is independent of `A`. Scaling both `B` and the shifts by `Lambda>0`, and applying (14) to `A/Lambda`, gives the same statement with gap `4 Lambda^2 r_n^2`.

## Localization with no branch-number factor

Let `sigma_j(A)` be the least singular value for the scaled family. Set
\[
u_j(A)=\min\{(\sigma_j(A)-\Lambda r_n)_+,\Lambda r_n\},
\qquad \chi_j=u_j/(\sum_k u_k^2)^{1/2}.
\tag{15}
\]
The majority statement gives `sum u_j^2 >= 3J_n Lambda^2 r_n^2/4`. Consequently
\[
\boxed{\sum_j\chi_j^2=1,\quad
\chi_j\ne0\Longrightarrow K_{A,\Lambda B}(\Lambda b_j)
\succ\Lambda^2r_n^2I,\quad
\sum_j|\nabla\chi_j|^2\le\frac4{3\Lambda^2r_n^2}.}
\tag{16}
\]
The last bound follows by differentiating a normalized vector, using that each `u_j` is one-Lipschitz. It is an almost-everywhere weak derivative bound. Unlike a partition guaranteed to have only one good member, it does not contain `J_n`.

For kinetic coefficient `1/(2M)`, the IMS allowance is at most
\[
W_{\rm IMS}\le\frac2{3M\Lambda^2r_n^2}.
\tag{17}
\]
These cutoffs are gauge invariant, commute with every corner Casimir spectral projection and scalar position multiplier, and preserve a pre-existing finite radial support. Their branch entropy loss is at most `log J_n=O(log n)`. The standard zero-extension/Dirichlet approximation on each positive-gap region is the same as in the pinned localization construction.

For traceless corner and spectator tuples, the physical block center is
\[
\operatorname{diag}\left(A_i-\frac qM\Lambda b_{j,i}I_n,
\Lambda B_i+\frac nM\Lambda b_{j,i}I_q\right),\qquad M=n+q.
\tag{18}
\]
Its rectangular gap is exactly the one in (16). Its relative-center mass cost is `m^2 n q Lambda^2 |b_j|^2/2`, and the spectator norm is `O(Lambda)`. Thus using nine bounded translation directions changes no rank order in the complete multiplication estimate.

## Source and evidence boundary

Lieb's trace concavity is used as an established theorem: E. H. Lieb, *Convex trace functions and the Wigner--Yanase--Dyson conjecture*, Advances in Mathematics 11 (1973), 267--288, DOI [10.1016/0001-8708(73)90011-X](https://doi.org/10.1016/0001-8708(73)90011-X), Theorem 6. The original [Strasbourg manuscript](https://www.numdam.org/item/RCP25_1973__19__A4_0.pdf), printed p. III-22, was checked for that statement. For general covariant Feynman--Kac background, see B. Güneysu, *The Feynman--Kac formula for Schrödinger operators on vector bundles over complete manifolds*, Journal of Geometry and Physics (2010), [publisher record](https://www.sciencedirect.com/science/article/pii/S0393044010001658). The constant-matrix identity actually needed is derived in (9).

The bounded spectator family is inherited from the pinned source. Equations (3)--(17) give the new spectral-averaging, shifted-gap, bridge, majority-grid and localization argument. No claim of global priority for these general tools is made. No numerical example, Monte Carlo sample, parameter scan, independent audit, or formal verification was performed. This note alone neither constructs a physical rank map nor proves any BFSS thermodynamic limit.
