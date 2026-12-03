# Spectator amplification of a small crossed eigenvalue

## Result and scope

The small positive eigenvalue in the external \(h_0=3/2\) block can be
replicated exponentially many times inside the full three-dimensional
free scalar Fock space. The copies can be removed simultaneously at an
operator-norm error independent of their multiplicity, because the
spectator projectors remain orthogonal product projectors after the
external partial transpose.

For \(h=E=L\to\infty\), there is an explicit positive spectral deletion

\[
0\le \Delta_L\le G_{L,L}:=R_L^\dagger R_L
\]

with

\[
\log\operatorname{rank}\Delta_L
 =c_3\,7^{1/3}L^{2/3}+o(L^{2/3}),\qquad
c_3=3(\zeta(3)/2)^{1/3},                              \tag{1}
\]

and, for any fixed \(0<a<1\),

\[
\|\Gamma\Delta_L\|_{\rm op}=O(L^{-a}).                \tag{2}
\]

Here \(\Gamma\) transposes the external occupation index, and the
original exact identity is

\[
I=C_L^\dagger C_L-\Gamma G_{L,L}.
\]

Replacing \(G_{L,L}\) by \(G_{L,L}-\Delta_L\) preserves positivity and
reduces its exact rank by \(\operatorname{rank}\Delta_L\). The resulting
central approximation is \(I+\Gamma\Delta_L\).

The removed entropy coefficient is strictly smaller than the full
crossed-rank coefficient \(2c_3\): its ratio is \(7^{1/3}/2<1\). Thus
this construction removes exponentially many directions at vanishing
error, but does not lower the leading entropy of the remaining rank.
All statements concern the fixed, orthonormal Fock pairing. No
dimension-dependent change of metric is used.

The generic Frobenius sufficient criterion does not certify this
deletion: its squared cost is exponentially large. The improvement
comes from an exact block decomposition after \(\Gamma\), not from
discarding spectral weights.

## Charge block and its active spectrum

Use physical one-particle energies

\[
\omega_\ell=\ell+\tfrac12,\qquad g_\ell=2\ell+1.
\]

For each mode let the conserved charge be physical occupation minus
external occupation. Every term in \(Q=\sum_i b_i a_i\), hence in

\[
R_h=(e^Q-I)|_{U_h\otimes W_E},
\]

preserves all these charges. Both \(R_h\) and its Gram decompose by
the complete vector of modewise charges.

The active modes are the unique ground mode of energy \(1/2\) and the
three modes of energy \(3/2\). Fix active charges \(n\ge0\) in the
ground mode and zero in the three higher modes. On external active
energy \(h_0=3/2\), the entire input charge block consists of four
vectors: a ground cubic, and each of the three single-particle modes.
Their physical active energy is the common value

\[
k_n=\frac{n+3}{2}.
\]

Set \(g=3\), and let

\[
B_n=b_n^2=\binom{n+3}{3},\qquad
c_n=\frac32(n+3)(n+4).
\]

The full four-by-four Gram is

\[
\begin{pmatrix}
J_g&b_n\mathbf1_g\\
b_n\mathbf1_g^T&B_n+c_n
\end{pmatrix},                                       \tag{3}
\]

where \(J_g\) is the all-ones matrix. Its two high-mode difference
vectors are exact null vectors. On the normalized high-mode sum and
the ground-cubic column, its nonzero block is

\[
F_n=\begin{pmatrix}
g&\sqrt g\,b_n\\
\sqrt g\,b_n&B_n+c_n
\end{pmatrix}.
\]

Writing \(T_n=g+B_n+c_n\), the smaller eigenvalue is

\[
\lambda_n
=\frac{2gc_n}{T_n+\sqrt{T_n^2-4gc_n}}
=\frac{27}{n}+O(n^{-2}).                             \tag{4}
\]

In particular \(0<\lambda_n<g\). A normalized corresponding vector
has Schmidt form

\[
v_n=\frac{u_n}{\sqrt g}\sum_{i=1}^g
  |e_i\rangle\otimes|i;0^n\rangle
 +v_n'|e_{0^3}\rangle\otimes|0^{n+3}\rangle,
\]

where \(u_n^2+(v_n')^2=1\), and

\[
\frac{v_n'}{u_n}
=-\frac{g-\lambda_n}{\sqrt g\,b_n}.                   \tag{5}
\]

The notation \(v_n'\) denotes a scalar coefficient, not another
state. All four physical Schmidt vectors have energy \(k_n\).

For a bipartite pure state with Schmidt coefficients \(s_i\), the
partial transpose of its projector has eigenvalues \(s_i^2\) and
\(\pm s_i s_j\), \(i<j\). Hence

\[
\|\Gamma(|v_n\rangle\langle v_n|)\|_{\rm op}
=\max\{u_n^2/g,(v_n')^2\}.
\]

For \(n\ge2\), \(B_n\ge9=g^2\), so (5) implies
\((v_n')^2\le u_n^2/g\). Therefore

\[
\epsilon_n:=\|\Gamma(\lambda_n|v_n\rangle\langle v_n|)\|_{\rm op}
=\frac{\lambda_n u_n^2}{3}
\le\frac{18}{n+1},\qquad
\epsilon_n=\frac9n+O(n^{-2}).                         \tag{6}
\]

For the displayed upper bound, the trial vector
\((b_n,-\sqrt g)\) in \(F_n\) gives

\[
\frac{\lambda_n}{g}
\le\frac{c_n}{B_n+g}
\le\frac{c_n}{B_n}
=\frac{9(n+4)}{(n+1)(n+2)}
\le\frac{18}{n+1}.
\]

## An invariant spectator copy inside an arbitrary large shell

Call all modes with energy at least \(5/2\) passive. Take passive
occupations \(\alpha,\beta\) satisfying

\[
e(\alpha)=h-h_0,\qquad e(\beta)\le E-k_n,\qquad
\alpha_i\beta_i=0\quad\text{for every passive mode }i. \tag{7}
\]

Fix passive charges \(\delta_i=\beta_i-\alpha_i\). Disjoint support
implies that \((\alpha,\beta)\) is the unique componentwise minimal
nonnegative occupation pair of this charge. Every other pair of that
charge has the form

\[
(\alpha+q,\beta+q),\qquad q_i\ge0.
\]

Any nonzero passive \(q\) costs at least \(5/2\) of external energy,
whereas only \(h_0=3/2\) remains after the minimal external passive
occupation. Thus \(q=0\) throughout the entire fixed-charge input
block, including all modes not occupied in (7). The active external
energy must equal \(h_0\), and the block is exactly (3).

This is stronger than a principal-compression calculation: the full
Gram has an invariant copy of (3). Consequently

\[
v_n\otimes|\alpha\rangle\otimes|\beta\rangle
\]

is a genuine \(\lambda_n\)-eigenvector. Different disjoint spectator
pairs give different modewise charge vectors, so their invariant
blocks are orthogonal.

Let \(S\) be any nonempty collection of pairs obeying (7), and define the
diagonal product-basis projector

\[
P_S=\sum_{(\alpha,\beta)\in S}
  |\alpha,\beta\rangle\langle\alpha,\beta|.
\]

With tensor factors regrouped into external and physical factors,

\[
\Delta_{n,S}
=\lambda_n|v_n\rangle\langle v_n|\otimes P_S
\le G_{h,E}.                                         \tag{8}
\]

Because \(P_S\) is diagonal in the product occupation basis,
\(\Gamma P_S=P_S\), even when \(S\) is not a Cartesian product.
It follows exactly that

\[
\boxed{
\|\Gamma\Delta_{n,S}\|_{\rm op}=\epsilon_n,\quad
\operatorname{rank}\Delta_{n,S}=|S|,\quad
\|\Delta_{n,S}\|_F^2=\lambda_n^2|S|.}                  \tag{9}
\]

The partial transpose can leave the original charge blocks, but (9)
does not assert otherwise: it preserves the separate spectator
product projectors. This is the relevant surviving block structure.

One can also remove several values of \(n\). For a fixed spectator
pair, the partial transposes associated with different \(n\) act on
different active physical-energy spaces \(k_n\). For different
spectator pairs, the diagonal product projectors are orthogonal.
Thus the norm of their simultaneous sum is the maximum of the
individual \(\epsilon_n\), not a sum and not a square sum. In
particular, deleting all admissible \(n\ge N\ge2\) costs at most
\(18/(N+1)\).

## Exact entropy of disjoint spectator pairs

Let \(N_\perp(H,K)\) count disjoint passive occupation pairs with
external energy exactly \(H\) and physical energy exactly \(K\).
Let \(N_\perp^{\le}(H,K)\) use a physical cutoff instead. All
energies lie on the half-integer lattice. At a single passive mode,
disjointness allows empty, external only, or physical only occupation,
so its generating factor is

\[
1+\frac{x^\omega}{1-x^\omega}
 +\frac{y^\omega}{1-y^\omega}
=\frac{1-(xy)^\omega}
 {(1-x^\omega)(1-y^\omega)}.
\]

Hence the exact generating function is

\[
Z_\perp(x,y)
=\prod_{\ell\ge2}
\left[\frac{1-(xy)^{\ell+1/2}}
 {(1-x^{\ell+1/2})(1-y^{\ell+1/2})}\right]^{2\ell+1}.
                                                               \tag{10}
\]

It is not the joint-harmonic generating function, whose numerator has
only one factor per energy shell. Equation (10) has one numerator
factor per individual mode.

Put \(x=e^{-\beta}\), \(y=e^{-\gamma}\), and \(A=2\zeta(3)\). For
\(\beta,\gamma\downarrow0\) with a fixed positive ratio,

\[
\log Z_\perp(\beta,\gamma)
=A\bigl[\beta^{-2}+\gamma^{-2}-(\beta+\gamma)^{-2}\bigr]
 +o(\beta^{-2}+\gamma^{-2}).                          \tag{11}
\]

This follows directly from the scalar one-copy partition function:
\(\log Z_0(t)\sim At^{-2}\). Its first two derivative asymptotics are

\[
-\partial_t\log Z_0(t)\sim2At^{-3},\qquad
\partial_t^2\log Z_0(t)\sim6At^{-4}.                 \tag{12}
\]

For completeness, these follow by a Riemann sum over
\(\omega=\ell+1/2\), with degeneracy \(2\omega\). The three limiting
integrals are

\[
\begin{aligned}
\int_0^\infty2z\log(1-e^{-z})^{-1}\,dz&=2\zeta(3),\\
\int_0^\infty\frac{2z^2}{e^z-1}\,dz&=4\zeta(3),\\
\int_0^\infty\frac{2z^3e^z}{(e^z-1)^2}\,dz&=12\zeta(3).
\end{aligned}
\]

Deleting finitely many modes changes none of these leading terms.
The same statements apply to the passive spectrum.

### Balanced exact-shell asymptotic

For any half-integer sequences \(H_L/L\to1\), \(K_L/L\to1\),

\[
\boxed{
\log N_\perp(H_L,K_L)
=\log N_\perp^{\le}(H_L,K_L)
=3(7A/4)^{1/3}L^{2/3}+o(L^{2/3}).}                   \tag{13}
\]

The equalities in (13) are asymptotic equalities, not literal equality
of the two counts. A proof for all sufficiently large lattice targets
is needed; the partition function alone is not enough.

For the upper bound, positivity of coefficients gives

\[
N_\perp^{\le}(H_L,K_L)
\le\exp\{t(H_L+K_L)\}\,Z_\perp(t,t).
\]

Choose \(t=(7A/(4L))^{1/3}\). By (11),

\[
\log Z_\perp(t,t)=\frac{7A}{4}t^{-2}+o(t^{-2}),
\]

and the bound is exactly the right side of (13) to leading order.

For the lower bound, reserve four distinct passive modes: one mode
of energy \(5/2\) and one of energy \(7/2\) for external padding, and
another mode of each of these energies for physical padding. Their
degeneracies, five and seven respectively, allow this choice. Omit
all four reserved modes from the canonical bulk ensemble, in both
copies. Finite removal does not affect (11)-(12).

Let \(\delta_L=o(L)\) satisfy

\[
\delta_L\gg L^{2/3},\qquad
\delta_L\gg |H_L-L|+|K_L-L|+1.
\]

For example, choose any suitable slowly enlarging scale between the
right side and \(L\). Set the common bulk canonical parameter \(t_L\)
so that each mean energy is \(\mu_L=L-2\delta_L\). Such a parameter
exists uniquely: at \(\beta=\gamma=t\), symmetry makes each mean
half of the mean total energy, and its derivative is minus half the
strictly positive total-energy variance. Equations (11)-(12) give

\[
t_L\sim(7A/(4L))^{1/3},\qquad
\operatorname{Var}(H)=\operatorname{Var}(K)=O(L^{4/3}).
\]

Chebyshev's inequality implies that the window

\[
|H-\mu_L|\le\delta_L,\qquad |K-\mu_L|\le\delta_L
\]

has probability \(1-o(1)\). It contains at most \(O(L^2)\) pairs of
half-integer energies. By pigeonhole, one exact double shell
\((a_L,b_L)\) in that window has canonical probability at least an
inverse polynomial in \(L\). If \(N_{\rm bulk}(a_L,b_L)\) denotes its
number of disjoint occupation pairs, then

\[
\begin{aligned}
\log N_{\rm bulk}(a_L,b_L)
&=\log Z_{\rm bulk}(t_L,t_L)
  +t_L(a_L+b_L)+\log\mathbb P(H=a_L,K=b_L)\\
&\ge3(7A/4)^{1/3}L^{2/3}+o(L^{2/3}).
\end{aligned}
\]

Both gaps \(H_L-a_L\), \(K_L-b_L\) tend to infinity and are \(o(L)\).
In integer energy units, every integer at least 24 is a nonnegative
combination of 5 and 7. Fill the first gap using only the two reserved
external modes and the second using only the two reserved physical
modes. The two padding sets are disjoint. Thus the final pair remains
modewise disjoint and has the desired exact energies \(H_L,K_L\).
Removing the reserved-mode occupations recovers the original bulk
pair, so this is an injection. It proves the lower bound for every
sufficiently large half-integer target, and therefore (13).

Because \(A=2\zeta(3)\), the coefficient in (13) is

\[
3(7A/4)^{1/3}=c_3\,7^{1/3}.
\]

## Vanishing-error exponential deletion at comparable energies

Take \(h=E=L\) and any integer sequence \(n_L\to\infty\) with
\(n_L=o(L)\), for example \(n_L=\lfloor L^a\rfloor\), \(0<a<1\).
Use all disjoint passive pairs of exact energies

\[
H_L=L-\tfrac32,\qquad
K_L=L-\tfrac{n_L+3}{2}.
\]

The entire active-plus-passive physical state has energy exactly

\[
K_L+k_{n_L}=L,
\]

so it belongs to the cutoff \(W_L\). The two spectator energies are
asymptotic to \(L\), and (13) gives (1). Equation (9) gives

\[
\|\Gamma\Delta_L\|_{\rm op}
=\epsilon_{n_L}=\frac9{n_L}+O(n_L^{-2})\to0.
\]

The exact crossed rank has logarithm
\(2c_3L^{2/3}+o(L^{2/3})\). Since \(7^{1/3}<2\), subtracting the
rank in (1) leaves that leading logarithm unchanged. The result is a
constructive positive statement about a large set of removable
directions, not a subexponential-rank factorization.

## Why the Frobenius sufficient budget misses the construction

The small eigenvalue also has a useful uniform lower bound. For
\(g=3\),

\[
\frac{T_n}{c_n}
=\frac{n+8}{9}
 +\frac{2(n+6)}{3(n+3)(n+4)}
\le\frac{n+11}{9}.
\]

Together with \(\lambda_n\ge gc_n/T_n\), this yields

\[
\lambda_n\ge\frac{27}{n+11}.                         \tag{14}
\]

Every admissible copy below physical energy \(E\) has
\(n\le\lfloor2E\rfloor-3\). Thus any deletion of \(J\) such
eigendirections satisfying the sufficient condition
\(\sum\lambda_j^2\le\eta^2\) must obey

\[
J\le\frac{\eta^2(\lfloor2E\rfloor+8)^2}{729}.         \tag{15}
\]

For the exponentially many copies above,

\[
\|\Delta_L\|_F^2
=\lambda_{n_L}^2\operatorname{rank}\Delta_L
=\exp\{c_3\,7^{1/3}L^{2/3}+o(L^{2/3})\},
\]

while \(\|\Gamma\Delta_L\|_{\rm op}\to0\). This large gap is fully
compatible with \(\|\Gamma\Delta\|_{\rm op}\le\|\Delta\|_F\): the
Frobenius estimate is simply very loose on this explicit direct sum.

## Verification and relation to the rank bound

The [verifier](../script/verify_spectator_compression.py) checks the
active Gram and its characteristic polynomial, full fixed-charge block
exhaustion with passive occupation, product-projector invariance after
partial transpose, and the symbolic rational estimates used above.
It also checks the finite disjoint-pair generating function and the
5/7 padding representation. Its 70 exact checks are recorded in
[spectator-compression-verification.json](../output/spectator-compression-verification.json).

The asymptotic coefficient is justified by the canonical-concentration
proof above; finite numerical counts are not used as its proof.
The complementary theorem in
[energy-shell-rank.md](energy-shell-rank.md) shows that every crossed
approximant with bounded central operator error and the original
creation term fixed retains the full leading entropy. It applies to
arbitrary matrices, not only this positive spectral deletion.
