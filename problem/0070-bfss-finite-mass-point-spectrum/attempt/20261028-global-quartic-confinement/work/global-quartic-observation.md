# Global quartic observation on the complete low-energy spectral range

## Result

Let H be the original relative SU(N) BFSS Hamiltonian, or an ordinary canonical product of physical children and free relative centers with total rank budget at most N. All physical rotation types, fermion parities, and continuous spectral components are retained. Write

\[
 H=-\tfrac12\Delta+V+W\ge0,\quad
 r=|X|,\quad \rho=(1+r^2)^{1/2},\quad t=V/\rho,
\]
\[
 \kappa_N=4\sqrt{2N(N^2-1)},\qquad
 P_E=\mathbf1_{[0,E]}(H),\qquad C=\kappa_N+E+\tfrac1{32}.
 \tag{1}
\]

The radius includes every canonical bosonic coordinate, including free centers in a product. The fixed physical kinetic normalization is not changed. For C>0 define

\[
 I_C(t)=\begin{cases}
 0,&0\le t\le C,\\
 \displaystyle\int_C^t\sqrt{1-C/s}\,ds,&t>C.
 \end{cases}
 \tag{2}
\]

Then the following is an operator norm estimate on the entire spectral range:

\[
 \boxed{\quad
 \left\|\exp\!\left(\frac{I_C(V/\rho)}{2\sqrt2}\right)P_E\right\|^2
 \le e^{2/(3\sqrt2)}(1+2C^{2/3}).
 \quad}
 \tag{3}
\]

In particular, for every s>0,

\[
 \boxed{\quad
 \|\mathbf1_{\{V/\rho\ge C+s\}}P_E\|^2
 \le e^{2/(3\sqrt2)}(1+2C^{2/3})
 \exp\!\left[-\frac{\sqrt2}{3}\frac{s^{3/2}}{\sqrt{C+s}}\right].
 \quad}
 \tag{4}
\]

There is a simpler affine-phase estimate useful for weighted source tails:

\[
 \boxed{\quad
 \left\|\exp\!\left(\frac14(V/\rho-8C/3)_+\right)P_E\right\|^2\le2.
 \quad}
 \tag{5}
\]

No upper radius moment, eigenvector premise, spatial cutoff, matrix-norm cap, or finite-dimensional spectral subspace is assumed. No factor depending on the fermion dimension or the number of canonical labels occurs. The formulas hold for every finite E>=0 and every N>=2 in their stated realization.

At E=B/(2N), fixed B>0, a direct global consequence is

\[
 \boxed{\quad
 \forall\tau>1:\qquad
 \|\mathbf1_{\{V\ge\tau\kappa_N r\}}P_{B/(2N)}\|
 \le C_{B,\tau}e^{-c_\tau\sqrt{N(N^2-1)}}
 \quad(N\hbox{ sufficiently large}).
 \quad}
 \tag{6}
\]

This removes the inner and outer annulus restrictions from the pinned source's exponential upper-potential observation. It is not a radius-confinement theorem: the retained set contains the unbounded commuting valleys.

## Input and novelty boundary

The source is pinned to [bfss-matrix-model@104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). Its [core potential observation](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/core-potential-observation.md) already proves exponential suppression in each fixed natural-radius annulus, and proves the rank-independent force estimate used below. Its [full-window radial theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/low-window-radial-bound.md) controls inverse radius moments and V/r^2, but not the global exponential multiplier in (3).

The new step is a radial damping inside the exponential multiplier, followed by norm absorption on the complete spectral subspace. It controls V/r at large radius without assuming a moment of r. The argument below is independent of the recursive primitive constants, the improved threshold inverse, and the exact cubic endpoint of the preceding attempt.

## 1. Three global scalar identities

For the canonical quartic

\[
 V=\tfrac12\sum_{i<j}\|[X_i,X_j]\|_{\rm HS}^2,
\]

the source proves

\[
 V\ge0,\qquad |\nabla V|^2\le8r^2V,\qquad X\cdot\nabla V=4V.
 \tag{7}
\]

For a product, apply the individual force estimates and sum:

\[
 |\nabla V|^2=\sum_a|\nabla V_a|^2
 \le8\sum_a r_a^2V_a\le8r^2V.
\]

Free coordinates add zero to V and preserve its degree-four homogeneity. The Yukawa bound also has the same parent-rank coefficient:

\[
 \|W\|\le4\sqrt2\sum_a\sqrt{n_a(n_a^2-1)}\,r_a
 \le\kappa_N r.
 \tag{8}
\]

Here Cauchy--Schwarz and sum_a n_a(n_a^2-1)<=N(N^2-1) are used; rank-one factors contribute zero. This estimate retains the entire matrix-valued Yukawa term.

Differentiate t=V/rho, using homogeneity. One obtains the exact identities

\[
 |\nabla t|^2
 =\frac{|\nabla V|^2}{\rho^2}
  -\frac{(8+7r^2)V^2}{\rho^6}
 \le8V,
 \tag{9}
\]
\[
 \nabla t\cdot\nabla\log(\rho^{-1/2})
 =-\frac{(4+3r^2)V}{2\rho^5}\le0,
 \qquad
 |\nabla\log(\rho^{-1/2})|^2
 =\frac{r^2}{4\rho^4}\le\frac1{16}.
 \tag{10}
\]

The negative cross term in (10) is useful: no factor two is lost between the exponential and damping derivatives. The variable t is globally smooth, including the origin and the full commuting locus.

## 2. Damped spectral absorption, with the operator order retained

Let f(t)>=0 be nondecreasing and locally Lipschitz, with bounded derivative. Use the bounded phase f_L=min(f,L), and define the scalar multiplier

\[
 A_L(X)=\rho^{-1/2}e^{f_L(t(X))}.
 \tag{11}
\]

For both phases used below, A_L and its full gradient are bounded for each L. Indeed, wherever f_L' is nonzero, t is bounded above at fixed L, and
rho^{-1}|nabla t|^2<=8t. Beyond that transition f_L is constant. Thus the original first-order charge product rule shows that A_L preserves the physical form domain. It is gauge invariant. No operator-domain claim for an unbounded exponential is made at this stage.

For u in Ran P_E, the scalar localization identity is

\[
 q_H[A_Lu]=\operatorname{Re}\langle A_L^2u,Hu\rangle
                +\tfrac12\|\nabla A_L\,u\|^2.
 \tag{12}
\]

The kinetic and scalar-potential terms on the left can be separated. The negative Yukawa contribution is integrable, since
|W|A_L^2<=kappa_N e^{2L}. Compact spatial exhaustion, (12), and Fatou first give the kinetic and positive-potential integrability, and then the separated identity. This avoids assigning an undamped kinetic or potential moment to u.

Equations (9)--(10) imply

\[
 \tfrac12\|\nabla(A_Lu)\|^2+
 \int [t-\kappa_N-\tfrac1{32}-4t(f_L')^2]
             e^{2f_L(t)}|u|^2
 \le\operatorname{Re}\langle A_L^2u,Hu\rangle.
 \tag{13}
\]

The retained kinetic term is nonnegative. The factor 1/32 is the physical kinetic coefficient one half times the damping bound in (10).

The spectral term needs particular care. On Ran P_E set

\[
 K=H|_{\operatorname{Ran}P_E},\quad
 X_L=P_EA_L^2P_E,\quad Z_L=P_Ee^{2f_L(t)}P_E.
 \tag{14}
\]

These are bounded operators; 0<=X_L<=Z_L and ||K||<=E. The right side of (13) is the quadratic form of Re(X_L K), and

\[
 \|\operatorname{Re}(X_LK)\|\le E\|X_L\|\le E\|Z_L\|.
 \tag{15}
\]

There is no assertion Re(X_LK)<=E X_L, which is generally false. In an inequality g Z_L<=Re(X_LK)+b I with g>E, take an approximate maximizing sequence for the positive bounded Z_L to get

\[
 (g-E)\|Z_L\|\le b.
 \tag{16}
\]

This is the dimension-free passage from a scalar localization identity to a statement about the entire low spectral subspace. It does not diagonalize that subspace into eigenvectors.

## 3. A phase starting at the Yukawa-energy turning level

Fix 0<eta<1 and put

\[
 f(t)=\frac{\sqrt\eta}{2}I_C(t),\qquad
 4t(f')^2=\eta(t-C)_+.
 \tag{17}
\]

Truncation only decreases the derivative term. The scalar coefficient in (13) is therefore at least

\[
 g(t)=t-(C-E)-\eta(t-C)_+
 =\begin{cases}E+t-C,&t\le C,\\
 E+(1-\eta)(t-C),&t>C.
 \end{cases}
 \tag{18}
\]

Choose an arbitrary b>0 and set g_b=E+(1-eta)b. On t>=C+b this is at least g_b. Everywhere it is at least -(C-E). Since f_L(t)<=f(C+b) on t<C+b,

\[
 g(t)e^{2f_L(t)}
 \ge g_b e^{2f_L(t)}
  -[C+(1-\eta)b]e^{2f(C+b)}.
 \tag{19}
\]

Combine (13)--(16) to obtain, uniformly in L,

\[
 \boxed{\quad
 \|e^{f_L(t)}P_E\|^2
 \le\left(1+\frac{C}{(1-\eta)b}\right)e^{2f(C+b)}.
 \quad}
 \tag{20}
\]

Monotone convergence of the squared multiplication norms proves that the unbounded multiplier e^f is defined on every vector of Ran P_E and satisfies the same operator bound.

For eta=1/2 and b=C^{1/3},

\[
 I_C(C+b)=\int_0^b\sqrt{u/(C+u)}\,du
 \le\frac{2b^{3/2}}{3\sqrt C}=\frac23.
\]

This proves (3). Also

\[
 I_C(C+s)\ge\frac{2s^{3/2}}{3\sqrt{C+s}},
 \tag{21}
\]

which proves (4). An elementary closed expression, not needed for the proof, is

\[
 I_C(t)=\sqrt{t(t-C)}
 -C\log\!\frac{\sqrt t+\sqrt{t-C}}{\sqrt C},\quad t>C.
 \tag{22}
\]

The estimate resolves an upper turning layer on the scale C^{1/3}, with an explicit polynomial prefactor. Formula (4), rather than an unsupported sharpness claim, specifies its precise content.

The same calculation retains weighted kinetic and potential information. If K_f denotes the right side of (20), then (13), 4t(f_L')^2<=eta t, and (15) give

\[
 \|\nabla(\rho^{-1/2}e^f P_E)\|^2\le2CK_f,
 \qquad
 \|t^{1/2}e^fP_E\|^2\le CK_f/(1-\eta).
 \tag{23}
\]

For the gradient statement, take the bounded phases first, use their uniform gradient norm, and pass by weak compactness and distributional convergence. No moment at spatial infinity is inserted.

## 4. The affine phase and a constant prefactor

Set T=8C/3 and f(t)=(t-T)_+/4. Then the coefficient in (13) is bounded below by
(3/4)t-(C-E). On t>=T it is at least C+E; on t<T the exponential is one. Thus, pointwise,

\[
 [(3/4)t-(C-E)]e^{2f_L(t)}
 \ge(C+E)e^{2f_L(t)}-2C.
\]

Norm absorption (16) gives ||Z_L||<=2, proving (5) after L tends to infinity. In particular,

\[
 \|\mathbf1_{\{t\ge T+s\}}P_E\|^2\le2e^{-s/2},\qquad s\ge0.
 \tag{24}
\]

More generally any nonnegative multiplier a(t) satisfies

\[
 \|a(t)P_E\|\le\sqrt2\sup_{x\ge0}
          a(x)e^{-(x-T)_+/4}
 \tag{25}
\]

whenever the displayed supremum is finite. This is the form used in the fast-tail and graph applications; it has no intrinsic fixed-rank calibration constant.

## 5. Remove the natural-radius annulus completely

For the original parent operator, V<=r^4/2. Hence on {r>0, V>=tau kappa_N r},

\[
 r\ge(2\tau\kappa_N)^{1/3},\qquad
 \frac V\rho\ge
 \frac{\tau\kappa_N}{\sqrt{1+(2\tau\kappa_N)^{-2/3}}}.
 \tag{26}
\]

At E=B/(2N), C/kappa_N tends to one. For each fixed tau>1, the right side of (26) exceeds C by a fixed positive multiple of kappa_N for sufficiently large N. Formula (4) then has an exponent bounded below by a positive multiple of kappa_N. Its polynomial prefactor is absorbed in a slightly smaller exponential. The point r=0 is a null set. This proves (6) over the entire configuration space.

In native coordinates X=s_N y, s_N^2=(N^2-1)N^{-1/3}, and with the earlier normalized quartic U_N, the observed scalar is exactly

\[
 \frac{V}{\rho\sqrt{N(N^2-1)}}
 =\frac{U_N(y)}{\sqrt{|y|^2+s_N^{-2}}}.
 \tag{27}
\]

Thus the upper limiting cancellation threshold is 4sqrt(2) in this variable. No coordinate change is made to the physical operator defining the problem.

## Scope

The new result is global confinement in a scalar quartic-to-radius variable, not global confinement of position. Both scattering packets and any point eigenvector in the same low window obey it. It cannot alone decide their spectral type.

It does provide exponentially small bad-fast-region observations with every fixed positive radius weight, and improves the damped graph budget on a true spectral window; see the companion notes. Those consequences do not justify moving a sharp energy projection through a geometric gate, and do not assign spectral support to an arbitrary forced descendant.

The proofs here use the original operator, its scalar localization identity, and the explicitly derived force/homogeneity inequalities. The argument is a new research derivation, not an independently audited theorem. No numerical example, rank scan, or executable algebra certificate was used.
