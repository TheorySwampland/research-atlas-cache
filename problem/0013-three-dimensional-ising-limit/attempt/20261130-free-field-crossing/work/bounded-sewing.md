# Bounded sewing after restoring the Gaussian pairing

## Result and scope

The previous damping counterexample can be repaired on a precisely specified
domain. The compensating inverse metric is unbounded on the whole Hilbert
space, but its composition with sufficiently damped external states is
bounded. For the Gaussian pair map this condition has an exact threshold,
an exact singular-value spectrum below that threshold, and a uniform
positive bound on the discarded intermediate-state contribution.

The result also extends to the complete oscillator Hilbert space of the
ordinary conformal scalar on the unit two-sphere. At fixed damping beyond
the threshold, the two Gaussian sewing channels admit finite intermediate
bonds with exponentially small error in the energy cutoff. The logarithm
of the required bond dimension grows as the two-thirds power of the
logarithm of the inverse error.

The algebra here is the equal-time Gaussian Schrödinger representation.
It uses the actual free scalar cylinder Hamiltonian in the infinite-mode
extension. It does not replace the full spacetime-dependent local OPE or
prove a new constraint on the Ising CFT. Hypercontractivity and Gaussian
integral-operator diagonalization are established tools; the following
calculations specify their role in this attempt's sewing problem.

## Pair map and transformed metric

Let $H=L^2(\gamma)$, with $\gamma$ the standard real Gaussian measure, and
let $h_n=\operatorname{He}_n/\sqrt{n!}$. Write $N h_n=n h_n$ and
$\Gamma(r)=r^N$ for $0<r<1$. The Wick triple coefficients are
$C_{abk}=\mathbb E[h_a h_b h_k]$.

Define on polynomial tensor inputs

\[
B_r(h_a\otimes h_b)
=r^{a+b}\sum_{k\ge0}C_{abk}h_k,
\qquad B_r(f\otimes g)=(\Gamma(r)f)(\Gamma(r)g).
\tag{1}
\]

Each sum on a basis input is finite. The extension asked for is a bounded
**linear** map $H\widehat\otimes_2 H\to H$, not just a bilinear bound on
product inputs.

Put $t=r^2$. The previously defined all-leg-damped tensor, regarded as a
map from its first two legs to its third, obeys

\[
T_t=\Gamma(r) B_r.
\tag{2}
\]

Thus the properly sewn four-leg form is

\[
T_t^*\Gamma(t)^{-1}T_t=B_r^*B_r=:G_t.
\tag{3}
\]

Initially (3) is a statement on polynomial inputs. Once $B_r$ is bounded,
its right side supplies the bounded extension of the compensated form.
There is no claim that $\Gamma(t)^{-1}$ is bounded by itself. The precise
condition is control of the inverse on the image prepared by $T_t$.
More precisely, in the bounded regime
$\Gamma(t)^{-1/2}T_t=B_r$ is defined on every input of
$H\widehat\otimes_2H$; the unsplit expression
$\Gamma(t)^{-1}T_t$ need not be defined on every input. Equation (3)
denotes the positive form obtained by applying the half-inverse on each
side.

In the real Hermite basis,

\[
(G_t)_{ab,cd}
=t^{(a+b+c+d)/2}\mathbb E[h_a h_b h_c h_d].
\tag{4}
\]

This coefficient tensor is invariant under every permutation of its four
legs. For complex inputs the corresponding four-linear extension has
that symmetry; writing it as a Hermitian Gram form conjugates the first
pair, so the conjugations must follow the legs when changing channels.

## Exact boundedness threshold

The Mehler kernel of $\Gamma(r)$ relative to $\gamma$ is

\[
k_r(x,y)=\frac1{\sqrt{1-r^2}}
\exp\left(\frac{2rxy-r^2(x^2+y^2)}{2(1-r^2)}\right).
\]

The integral kernel of $B_r$ is $k_r(x,y)k_r(x,z)$. Semigroup composition
in the two independent input variables gives

\[
(B_rB_r^*)(x,y)=k_t(x,y)^2,\qquad t=r^2.
\tag{5}
\]

The unitary $Uf(x)=(2\pi)^{-1/4}e^{-x^2/4}f(x)$ takes $L^2(\gamma)$
to $L^2(dx)$. Under this unitary the kernel in (5) becomes

\[
L_t(x,y)=c_t\exp[-a_t(x^2+y^2)+b_txy],
\]

\[
c_t=\frac1{\sqrt{2\pi}(1-t^2)},\qquad
a_t=\frac{1+3t^2}{4(1-t^2)},\qquad
b_t=\frac{2t}{1-t^2}.
\tag{6}
\]

The coefficient along the diagonal is

\[
2a_t-b_t=\frac{1-3t}{2(1+t)}.
\]

For $0<t<1/3$ this is a compact Gaussian integral operator. At $t=1/3$
it is a Gaussian convolution operator:

\[
L_{1/3}(x,y)=\frac9{8\sqrt{2\pi}}
\exp[-3(x-y)^2/8].
\tag{7}
\]

Its operator norm is the integral of the convolution kernel,
$3\sqrt3/4$. For $t>1/3$, translating fixed nonnegative test functions
together toward large $x=y$ makes the quadratic form unbounded.

These kernel statements imply the bounded extension in (1): first
evaluate the adjoint on a dense space of compactly supported functions;
the bound on its squared norm is exactly the bound for (5), and take its
adjoint. On polynomials the resulting extension agrees with (1).
Consequently

\[
\boxed{B_r:H\widehat\otimes_2H\longrightarrow H
\text{ is bounded exactly when }r^2\le\frac13.}
\tag{8}
\]

At the endpoint it is bounded but not compact. The convolution in (7)
has a nonzero continuous Fourier multiplier on a set of positive
Lebesgue measure, hence is not compact.

This is stricter than the existence threshold $t<1/2$ of the original
three-leg Hilbert tensor $T_t$. There is a nonempty range
$1/3<t<1/2$ in which the damped three-point coefficient tensor has finite
Hilbert norm but its correctly compensated sewing is unbounded.

### Bilinear norm versus Hilbert tensor norm

Gaussian hypercontractivity gives
$\|\Gamma(r)f\|_4\le\|f\|_2$ for $r\le1/\sqrt3$; Hölder then gives

\[
\|B_r(f\otimes g)\|_2\le\|f\|_2\|g\|_2.
\tag{9}
\]

The constant one is attained by $f=g=1$. Necessity of this threshold
already follows from the normalized coherent test
$f_s(x)=e^{sx-s^2}$: its norm is one, while
$\|B_r(f_s\otimes f_s)\|_2=e^{(3r^2-1)s^2}$.

Nevertheless, at the endpoint the squared **linear Hilbert tensor**
operator norm is $3\sqrt3/4>1$. A bound on product inputs must not be
silently extended with the same constant to an arbitrary entangled
input in $H\widehat\otimes_2H$.

A primary source for the Gaussian Hölder/hypercontractive inequality is
Chen–Dafnis–Paouris, *Improved Hölder and reverse Hölder inequalities for
correlated Gaussian random vectors*, [arXiv:1306.2410](https://arxiv.org/pdf/1306.2410),
Theorem 1 and section 3. The linear Hilbert norm in (8) is established
here directly from the kernel, rather than inferred from that inequality.

## Exact singular value and compression

For $0<t<1/3$, put

\[
d_t=\sqrt{a_t^2-b_t^2/4}
=\frac{\sqrt{1-9t^2}}{4\sqrt{1-t^2}},\qquad
\Delta_t=\sqrt{(1-t^2)(1-9t^2)}.
\]

The ground Gaussian $e^{-d_tx^2}$ is an eigenfunction of (6), with
eigenvalue $c_t\sqrt{\pi/(a_t+d_t)}$. Mehler expansion in the oscillator
basis with that width gives the complete eigenvalue list

\[
\lambda_n(t)=\lambda_0(t)\eta(t)^n,\quad n\ge0,
\]

\[
\boxed{
\lambda_0(t)=
\frac{\sqrt2}{\sqrt{1-t^2}\sqrt{1+3t^2+\Delta_t}},\qquad
\eta(t)=\frac{4t}{1+3t^2+\Delta_t}.}
\tag{10}
\]

These are the squared singular values of $B_r$, and the nonzero
eigenvalues of $G_t=B_r^*B_r$. In particular,

\[
\|B_r\|^2=\lambda_0(t),\qquad
\|B_r\|_{\rm HS}^2=\frac{\lambda_0(t)}{1-\eta(t)}
=\frac1{(1-t)\sqrt{(1+t)(1-3t)}}.
\tag{11}
\]

Projection onto the first $R$ eigenfunctions of $B_rB_r^*$ gives the
optimal rank-$R$ intermediate compression in operator norm. Its error
in $G_t$ is exactly $\lambda_0\eta^R$ in operator norm and
$\lambda_0\eta^R/\sqrt{1-\eta^2}$ in Hilbert–Schmidt norm. These optimal
intermediate vectors are squeezed Hermite functions; they are not
eigenvectors of the original number operator $N$. An energy cutoff
therefore needs the separate estimate below.

## Uniform number-cutoff tail

For $z\ge0$, the generating function of output-number weights is

\[
M_t(z):=\operatorname{Tr}(z^N B_rB_r^*)
=\sum_{a,b,k\ge0}t^{a+b}z^kC_{abk}^2
=\frac1{\sqrt{(1-t^2)((1-2tz)^2-t^2)}}.
\tag{12}
\]

The formula is finite precisely for
$0\le z<(1-t)/(2t)$. One derivation is the three-oscillator squeezed
vector with off-diagonal matrix entries $t,\sqrt{tz},\sqrt{tz}$.
Its two determinant factors are
$(1+t)(1-t-2tz)$ and $(1-t)(1+t-2tz)$; both are positive in the stated
domain. Equivalently, the nonnegative coefficient sum can be evaluated
by the Mehler kernels.

Let $P_L=\mathbf1_{N\le L}$, $G_{t,L}=B_r^*P_LB_r$, and
$R_L=G_t-G_{t,L}=B_r^*(1-P_L)B_r$. For any
$1<z<(1-t)/(2t)$,

\[
\boxed{R_L\succeq0,\qquad
\operatorname{Tr}R_L\le z^{-L-1}M_t(z).}
\tag{13}
\]

This bound is uniform over the entire external Hilbert tensor-product
space. Both the operator norm and the Hilbert–Schmidt norm of $R_L$ are
bounded by its trace. If $\mathcal C$ denotes a crossing permutation of
the four coefficient legs, it is unitary in the four-leg Hilbert norm,
so

\[
\|G_{t,L}-\mathcal C G_{t,L}\|_{\rm HS}
\le2z^{-L-1}M_t(z).
\tag{14}
\]

No assertion that reshuffling is an operator-norm isometry is needed.
The operator norm of the reshuffled residual is also bounded by the
right side, by its Hilbert–Schmidt norm.

For the simple exact choice $t=1/4$, $z=4/3$,
$M_t(z)=48/\sqrt{105}<24/5$, yielding

\[
\operatorname{Tr}R_L<\frac{24}{5}\left(\frac34\right)^{L+1}.
\tag{15}
\]

This differs from projecting every external leg onto the same finite
space, which preserves coefficient crossing exactly. Internal truncation
instead keeps a finite factorization through a prescribed energy space
and requires the explicit residual (14).

## Complete free scalar oscillator space

On the unit $S^2$, the conformal scalar's real oscillator modes have
frequencies $\omega_\ell=\ell+1/2$, each with multiplicity $g_\ell=2\ell+1$.
In its vacuum Schrödinger representation,

\[
\mathcal H=L^2\left(\bigotimes_{\ell,m}\gamma\right),\qquad
D=\sum_{\ell,m}\omega_\ell N_{\ell m},
\]

with the vacuum energy subtracted. Define on finite cylinder-polynomial
inputs

\[
\mathcal B_\tau(f\otimes g)=(e^{-\tau D}f)(e^{-\tau D}g).
\tag{16}
\]

In each mode this is $B_{r_\ell}$ with
$r_\ell=e^{-\tau\omega_\ell}$ and $t_\ell=e^{-2\tau\omega_\ell}$.
The finite-mode maps are compatible under adjoining a vacuum variable:
$B_{r_\ell}(1\otimes1)=1$. Hence they define an operator on a dense
algebraic domain, whose norm is the supremum of the finite-mode norms.

The zero mode requires $t_0=e^{-\tau}\le1/3$. Conversely, for
$\tau\ge\log3$ every mode is bounded. Since

\[
\lambda_0(t)=1+t^2+O(t^4),\qquad
\sum_{\ell\ge0}(2\ell+1)t_\ell^2<\infty,
\]

the norm product converges. Thus

\[
\boxed{\mathcal B_\tau:\mathcal H\widehat\otimes_2\mathcal H\to\mathcal H
\text{ is bounded iff }\tau\ge\log3,\qquad
\|\mathcal B_\tau\|^2
=\prod_{\ell\ge0}\lambda_0(t_\ell)^{2\ell+1}.}
\tag{17}
\]

Necessity follows by restricting external inputs to the zero mode.
For $\tau>\log3$, the Hilbert–Schmidt norm product also converges, because
$\log[\lambda_0(t)/(1-\eta(t))]=2t+O(t^2)$ and
$\sum g_\ell t_\ell<\infty$. The full map is therefore Hilbert–Schmidt.
At $\tau=\log3$ it is bounded but not compact: restrict the inputs to the
zero mode and vacuum in every other mode, then project the output to
the other-mode vacuum, recovering the noncompact one-mode map.

The bilinear estimate (9) remains dimension independent, including at
the endpoint; the norm in (17) is the stronger linear tensor-product
norm and generally exceeds one.

## Physical-energy tail and finite bond

For $\tau>\log3$, choose

\[
0<\beta<2\log\frac{e^\tau-1}{2}.
\tag{18}
\]

Define the positive weighted trace by

\[
\mathcal M_{\tau,\beta}
:=\|e^{\beta D/2}\mathcal B_\tau\|_{\rm HS}^2
=\prod_{\ell\ge0}
M_{t_\ell}(e^{\beta\omega_\ell})^{2\ell+1}.
\tag{19}
\]

For each mode the determinant condition is

\[
2e^{-(2\tau-\beta)\omega_\ell}+e^{-2\tau\omega_\ell}<1.
\]

Condition (18) is exactly this inequality at $\omega_0=1/2$.
It also implies $\beta<2\tau$, so its left side decreases with
$\omega_\ell$; all higher modes satisfy it. Expanding the logarithm
for high modes bounds it by a constant times
$e^{-(2\tau-\beta)\omega_\ell}+e^{-4\tau\omega_\ell}$.
The degeneracy grows only linearly, proving convergence of (19).
Finite-mode sums, followed by monotone convergence of the nonnegative
coefficient sum, justify the weighted trace identity.

Let $\Pi_L=\mathbf1_{D\le L}$, and set

\[
\mathcal G_\tau=\mathcal B_\tau^*\mathcal B_\tau,
\quad \mathcal G_{\tau,L}=\mathcal B_\tau^*\Pi_L\mathcal B_\tau,
\quad \mathcal R_L=\mathcal B_\tau^*(1-\Pi_L)\mathcal B_\tau.
\]

Then

\[
\boxed{\mathcal R_L\succeq0,\qquad
\operatorname{Tr}\mathcal R_L
\le e^{-\beta L}\mathcal M_{\tau,\beta}.}
\tag{20}
\]

This bounds the operator and Hilbert–Schmidt errors, and the norm of the
crossing residual of $\mathcal G_{\tau,L}$ is at most twice the right
side. The factorization uses at most $D_{3d}(L)$ intermediate states.
The already derived cumulative free-state asymptotic is

\[
\log D_{3d}(L)\sim
3\left(\frac{\zeta(3)}2\right)^{1/3}L^{2/3}.
\]

To make the crossed-tensor residual at most $\varepsilon$, it suffices
to take $L=\beta^{-1}\log(2\mathcal M_{\tau,\beta}/\varepsilon)$.
Consequently an achieved finite bond dimension $R_\varepsilon$ satisfies

\[
\log R_\varepsilon
\le\left[3\left(\frac{\zeta(3)}2\right)^{1/3}+o(1)\right]
\beta^{-2/3}\left[\log\frac{2\mathcal M_{\tau,\beta}}\varepsilon\right]^{2/3}.
\tag{21}
\]

This is an upper bound for an explicit energy-cutoff factorization,
not an assertion of optimal tensor rank. It is also a norm-controlled
Gaussian sewing statement, not the source paper's algebraic
two-wire decomposition.

### An entirely explicit constant

Choose $\tau=\log4$ and $\beta=2\log(4/3)$. Then
$t_\ell=4^{-(2\ell+1)}$ and
$u_\ell:=t_\ell e^{\beta\omega_\ell}=3^{-(2\ell+1)}$.
The zero-mode factor is $48/\sqrt{105}<24/5$.

For $\ell\ge1$, $t_\ell\le1/64$ and
$2u_\ell+t_\ell\le2/27+1/64=155/1728$. Applying
$-\log(1-x)\le x/(1-r)$ for $0\le x\le r<1$ to the determinant factors
in (12) gives

\[
\log M_{t_\ell}(e^{\beta\omega_\ell})
\le\frac{t_\ell^2}{2(1-1/4096)}
+\frac{2u_\ell}{1-155/1728}.
\]

The exact geometric sums are

\[
\sum_{\ell\ge1}(2\ell+1)t_\ell^2=\frac{767}{1040400},\qquad
\sum_{\ell\ge1}(2\ell+1)u_\ell=\frac{13}{96}.
\]

The resulting logarithmic tail bound equals
$738297292/2478427875<3/10$. Since $e^x\le(1-x)^{-1}$ for
$0\le x<1$,

\[
\mathcal M_{\log4,\,2\log(4/3)}
<\frac{24}{5}e^{3/10}<\frac{48}{7}<7.
\]

Therefore the full three-dimensional Gaussian oscillator space obeys
the concrete, uniform estimate

\[
\boxed{\operatorname{Tr}\mathcal R_L
<7\left(\frac34\right)^{2L},\qquad
\|\mathcal G_{\tau,L}-\mathcal C\mathcal G_{\tau,L}\|_{\rm HS}
<14\left(\frac34\right)^{2L}.}
\tag{22}
\]

All constants in this bound have been reduced to explicit determinant
identities, geometric sums and rational inequalities. No numerical
critical-scaling assumption enters.

## Transfer criterion

A sufficient analytic input for an interacting analogue is control of
the compensated preparation map on its actual domain, together with a
weighted trace for finite intermediate-state approximation. The inverse
metric need not be bounded on the entire state space. A bound on each
individual vertex alone is insufficient.

The Gaussian calculation establishes this distinction sharply and gives
a complete energy-cutoff bound. The [radial preparation note](radial-tail-completion.md)
then embeds the actual free scalar's mixed local pair states into this
bounded map, at a stated small-radius geometry. The oscillator algebra
by itself is not identified with the complete local spacetime OPE.

The exact determinant, threshold, spectrum and trace-constant checks are
reproduced by [verify_sewing.py](../script/verify_sewing.py), with output in
[sewing-verification.json](../output/sewing-verification.json).
