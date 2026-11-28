# Endpoint energy kernel

Date: 2026-11-28. This note computes the actual fixed-energy source
space for the first-crest observation and records the restrictions
that its energy imposes on coherent scalar cancellation. The complete
orbit-dark source has only **63 even physical \(\operatorname{Spin}(5)\)
singlets per circulation**, before the remaining finite Weyl and
color-conjugation projection. Its largest single internal-energy
layer has dimension **12**. The reduction retains the entire fifth
Clifford flavor and both leading-charge flavors.

The energy restriction does something beyond counting dimensions:
after fixing a charge-occupation block it fixes the fifth-flavor
number. This supplies the actual number-operator eigencondition used
in the endpoint reflection argument. It does not say that an
arbitrary endpoint pair is attained by the forbidden trajectory.

## The complete energy decomposition

Let \(K=\operatorname{Spin}(5)\), and write its spinor as
\(W=\mathbb C^4\). The exact Fock source from
[the crest observation](crest-observation-kernel.md), (O.11)--(O.18), is
\[
 \mathcal D=\left[
  \mathcal I_{294}\widehat\otimes\Lambda W_5
  \widehat\otimes\Lambda W_q
  \widehat\otimes\Lambda W_0
 \right]^{K,\mathrm{even}}.
\tag{E.1}
\]
The subscripts label copies of the same four-dimensional \(K\)-module,
not different representations. The first exterior factor is the
entire fifth, non-charge flavor. The last two exterior factors form
the complete sixteen-generator leading-charge Clifford module.
Their frequencies are \(\omega\) and zero, respectively, where
\(\omega=\sqrt3\).

The active orbit generator is a flavor \(\mathfrak{so}(4)\) rotation
and annihilates \(\mathcal I_{294}\). The actual spectator formula
from [the orbit calculation](rotating-orbit-dark-kernel.md), (O.18),
therefore gives
\[
 G_0=\omega(N_q-2)+\frac\omega2(N_5-2),
 \qquad g=\frac\omega2 m,\quad m=2n_q+n_5-6.
\tag{E.2}
\]
The zero-frequency flavor is not omitted: all its occupations and
all its coherent \(K\)-multiplicities remain in (E.1).

The active determinant-isotypic decomposition is
\[
 \mathcal I_{294}=\bigoplus_{p=0}^4 I_p,
 \qquad I_p=S_{(4,p,p)}W,
 \qquad N_{\mathrm{active}}=4+2p.
\tag{E.3}
\]
Write \(R_{ab}\) for the \(K\)-type of orthogonal highest weight
\((a,b)\). Restriction of (E.3) gives
\[
\begin{array}{c|c}
 p& I_p|_K\\\hline
 0,4&R_{22}\\
 1,3&R_{22}\oplus R_{21}\\
 2&R_{22}\oplus R_{21}\oplus R_{20}.
\end{array}
\tag{E.4}
\]
An explicit branching check uses the corresponding
\(\operatorname{Spin}(6)\) weight \((2,2,2-p)\). The
\(\operatorname{Spin}(5)\) interlacing rule fixes the first coordinate
at two and lets the second run from \(|2-p|\) to two. This gives
dimensions \(35,70,84,70,35\), as required.

For each exterior flavor,
\[
 \Lambda^nW=\mathbf1,\mathbf4,\mathbf1\oplus\mathbf5,
                  \mathbf4,\mathbf1\quad(n=0,\ldots,4).
\tag{E.5}
\]
Every nontrivial type in (E.5) has highest-weight sum at most one:
\(\mathbf5=R_{10}\) and \(\mathbf4=R_{1/2,1/2}\). The three
spectator factors in (E.1) consequently have highest-weight sum at
most three. Thus none can pair with \(R_{22}\), whose sum is four.
All five active \(R_{22}\) copies are excluded by the connected
physical stabilizer, before any endpoint calculation. Only
\[
 I_1:R_{21},\qquad I_2:R_{21}\oplus R_{20},\qquad I_3:R_{21}
\tag{E.6}
\]
can contribute physical singlets.

## Exact dimension and energy layer

The complete one-flavor character, with parity, is
\[
 (3\mathbf1\oplus\mathbf5)_{\bar0}
     \oplus(2\mathbf4)_{\bar1}.
\tag{E.7}
\]
To obtain \(R_{20}\) or \(R_{21}\) in the even tensor product of
three such factors, only the following products can contribute:
\[
\begin{array}{c|cc}
 \text{spectator product}&[R_{20}]&[R_{21}]\\\hline
 \mathbf5\otimes\mathbf5\otimes\mathbf1&1&0\\
 \mathbf5^{\otimes3}&0&2\\
 \mathbf5\otimes\mathbf4\otimes\mathbf4&1&1.
\end{array}
\tag{E.8}
\]
For example
\(\mathbf4\otimes\mathbf4=\mathbf1\oplus\mathbf5\oplus\mathbf{10}\),
and \(\mathbf5\otimes\mathbf{10}=\mathbf5\oplus\mathbf{10}
\oplus R_{21}\). Also
\(\mathbf5^{\otimes3}=3\mathbf5\oplus\mathbf{10}
\oplus2R_{21}\oplus R_{30}\). These identities account for the
multiplicities in (E.8), including the distinction between the two
35-dimensional \(K\)-types.

There are nine choices for two vectors and a scalar, and twelve
choices for one vector and two spinors, with the multiplicities in
(E.7) included. Therefore the spectator multiplicities are
\[
 [R_{20}]=9+12=21,\qquad [R_{21}]=2+12=14.
\]
Combining with (E.6) proves
\[
 \boxed{\dim\mathcal D=21+3\cdot14=63.}
\tag{E.9}
\]
This is an exact character calculation, not a numerical rank test.

One can keep the charge occupation \(q=n_q\) and fifth occupation
\(e=n_5\) separate. The following table gives all nonzero blocks;
\(r_{20},r_{21}\) are spectator multiplicities after including the
complete zero-frequency flavor and imposing total even parity.
The source dimension is \(r_{20}+3r_{21}\).
\[
\begin{array}{c|cc|c|c}
 (q,e)&r_{20}&r_{21}&\dim\mathcal D_{q,e}&m=2q+e-6\\\hline
 (2,2)&5&2&11&0\\
 (2,1),(2,3)&2&2&8&-1,+1\\
 (1,2),(3,2)&2&2&8&-2,+2\\
 (1,1),(1,3),(3,1),(3,3)&1&1&4&-3,-1,+1,+3\\
 (0,2),(4,2)&1&0&1&-4,+4\\
 (2,0),(2,4)&1&0&1&-2,+2.
\end{array}
\tag{E.10}
\]
All other blocks vanish. Summing blocks of the same actual energy
gives
\[
\boxed{
\begin{array}{c|ccccc}
 |m|&0&1&2&3&4\\\hline
 \dim(\mathcal D\cap\ker(G_0-\omega m/2))&11&12&9&4&1.
\end{array}}
\tag{E.11}
\]
For nonzero \(|m|\), the listed dimension occurs separately at each
sign. Both circulation copies are retained. The subsequent actual
Weyl and color-conjugation projection may reduce these numbers;
it cannot enlarge them. No claim that every block in (E.11)
survives that finite projection is needed below.

## Why the same energy fixes the fifth number

Pull the actual crest residual frame back by the analytic transport
gauge. The complete Ward identity puts it in the fixed forty-generator
complement of the sixteen well charge generators; see
[forbidden transport](forbidden-transport.md), (F.31)--(F.32).
The pulled-back residual projector \(P_7(Z)\) is therefore a polynomial
in this complement's Clifford generators, tensored with the identity
on the full charge module. In particular it commutes with the
spectral projectors of \(N_q\).

For \(\psi\in\mathcal D\cap\ker(G_0-g)\), write
\(\psi=\sum_q\psi_q\). The equation
\(P_7(Z)\psi=0\) holds separately on every \(\psi_q\). Equation
(E.2) then forces the exact eigencondition
\[
 \boxed{N_5\psi_q=(m+6-2q)\psi_q.}
\tag{E.12}
\]
The projector \(P_7(Z)\) need not commute with \(N_5\); (E.12)
is a property of its source, obtained from the actual same-energy
equation. It would be invalid to assume (E.12) for an unrestricted
superposition of different internal energies.

## The remaining coherent scalar pair

Fix one block in (E.12) and put \(n=n_5\). The source components in
(E.6) have total forty-flavor numbers \(6+n,8+n,10+n\), respectively.
The endpoint CAR are the actual paired ones
\[
 b_A=\sum_{j=0}^4z_j^-a_{jA},\qquad
 b_A^+=\sum_{j=0}^4z_j^+a_{jA}^+,
 \qquad\sum_jz_j^+z_j^-=1.
\tag{E.13}
\]
The superscript plus is algebraic duality at the complex endpoint.
It is not complex conjugation. The total forty-flavor number is
unchanged by this dual change of Fock coordinates.

With the fixed scalar convention of (O.16) in the observation note,
\(P_7\psi=0\) means that residual occupation two vanishes and that
the vacuum and top coefficients agree in the same complementary
fiber. Let \(\psi_{p,k}\) denote the component with active index
\(p\) and residual occupation \(k\). Complementary total-number
sectors now give the exact restrictions
\[
\boxed{
\begin{aligned}
 &\psi_{p,2}=0 &&(p=1,2,3),\\
 &\psi_{2,0}=\psi_{2,4}=0,\\
 &\psi_{1,4}=0,\qquad\psi_{3,0}=0,\\
 &\psi_{1,0}=\psi_{3,4}.
\end{aligned}}
\tag{E.14}
\]
Thus the middle component separately satisfies the full positive-half
equation \(P_+(Z)\psi_2=0\). The only scalar cancellation still
allowed is the coherent pair \(p=1\) vacuum with \(p=3\) top.
Neither member may be dropped. This is precisely the cancellation
isolated by projecting two unused active flavors in the endpoint
reflection argument.

## A real algebraic exception to an energy-only argument

Energy and the connected physical stabilizer alone do not remove
every degenerate endpoint pair. For example, take
\[
 z^+=(e_0,0),\qquad z^-=(e_0,b),\qquad b\ne0,
\tag{E.15}
\]
in active-four plus external-one notation. The normalization in
(E.13) holds. On external vacuum \(n_5=0\),
\[
 N_b=\sum_A a_{0A}^+a_{0A}
       +b\sum_Aa_{0A}^+a_{5A}
\]
acts as the old active flavor number. Its second term annihilates
the entire vacuum subspace and never leaves it. Every vector of
\(\mathcal I_{294}\) has odd occupation in each old active flavor;
therefore \(\Gamma_Z=(-1)^{N_b}=-1\) on this subspace.

The \((q,e)=(2,0)\) block of (E.10) supplies a nonzero even
\(K\)-singlet of this kind at \(g=-\omega\): contract the active
\(R_{20}\) with the \(R_{20}\) in the two charge-vector factors
\(\mathbf5\otimes\mathbf5\). The dual construction with
\(z^+=(e_0,a)\), \(z^-=(e_0,0)\), \(a\ne0\), and external
top occupation \(n_5=4\) gives the corresponding example at
\(g=+\omega\).

These are examples on the exact connected-physical, fixed-energy
domain, before its additional finite symmetry filter. They are not
claims that the actual forbidden transport reaches (E.15), nor
that these vectors survive every enhanced Weyl condition. They do
show why the actual endpoint's nondegeneracy hypotheses cannot be
replaced merely by the energy count or by a nonzero coordinate in
one of the two paired vectors.

## From an endpoint injection to the whole normal polynomial

There is a useful consequence once an actual endpoint criterion has
been verified. It must be applied on one fixed \(g\)-layer from
(E.11), not silently to their 63-dimensional direct sum.

The [endpoint Fock theorem](endpoint-fock-kernel.md), (E.31), now
proves a simpler sufficient criterion. In the original flavor frame
write \(z^+=(x,a)\), \(z^-=(y,b)\). It gives injectivity on every
fixed \(g\)-layer whenever
\[
 t=ab\notin\{0,\tfrac12,1\}.
\]
Its used-three-flavor reflection proof uses the eigencondition
(E.12) and removes the coherent pair in (E.14), rather than dropping
it. These algebraic conditions still have to be verified for the
actual terminal pair.

Suppose the actual first-crest map \(P_7(Z(q_*))\) is injective on
that layer at the matched isosceles endpoint. A positive smallest
singular value in this finite space, and analytic continuation of
the actual transport and projector, make it injective throughout
a sufficiently small full crest patch. This is openness of an
already established injection, not an appeal to genericity. Off the
isosceles plane use the full actual 56-generator transport and
projector; the paired five-vector representation is needed only
at the central point and is not assumed to persist off that plane.

The complete leading transport germ is
\[
 a(z)=f(z)\mathscr V(z)z_b^{n_b}
       \sum_{r+s=N}z_a^rz_s^s a_{rs},
 \qquad G_0a_{rs}=g\,a_{rs},
\tag{E.16}
\]
as proved in [forbidden transport](forbidden-transport.md), (F.21).
The scalar \(f\) is nonzero, and \(\mathscr V\) is invertible.
The actual synchronized trajectory in
[the forbidden path](forbidden-path.md) is mixed: both unstable
coordinates \(z_b,z_a\) are nonzero there. A zero breathing
coordinate would be the strong branch excluded by (P.23); a zero
anisotropy coordinate would stay on the equilateral branch.

The full shape endpoint map is locally nonsingular at this
trajectory, including the transverse angular direction. Reflection
about the isosceles plane makes \(z_b,z_a\) even and \(z_s\) odd
in that transverse direction. The odd derivative is nonzero by
the transverse Jacobi result (P.37c)--(P.37f). Since the crest is
even in that direction, the ratio \(z_s/z_a\) consequently varies
over an interval within the full crest patch.

If the same amplitude (E.16) had zero vector observation throughout
this patch, pointwise injection would force
\[
 \sum_{r+s=N}(z_s/z_a)^s a_{rs}=0
\]
on that interval. The vector-valued polynomial identity then makes
every coherent coefficient \(a_{rs}\) zero. This pays all fixed
finite normal degrees once the actual endpoint injection is paid;
evaluation on one isosceles ray alone would not do so.

## One injective crest point and the local analytic observation

It is not necessary to establish injection exactly at the minimizing
crest scale. Fix \(g\), let \(d=\dim\mathcal D_g\le12\), and use
analytic source and output trivializations for the actual leading
observation along the isosceles crest. Denote its finite matrix by
\[
 A_g(c):\mathcal D_g\longrightarrow\mathcal F,
 \qquad q_c=(c/\sqrt2,2c/\sqrt3).
\tag{E.17}
\]
The zero-dimensional source case is vacuous.

This matrix is analytic on the positive regular crest parameter
interval. Here is the actual continuation argument. The unique
triangle action from [the forbidden path](forbidden-path.md) has an
analytic unstable graph throughout the positive isosceles quadrant.
Each backward trajectory reaches a small well neighborhood. A fixed
small section \(S_T=\sigma\) is transverse, since
\(dS_T/ds=|\nabla S_T|^2>0\). Its local hitting time is analytic.
Transport the already constructed analytic well gauge through the
finite remaining flight time. Analytic dependence of the actual
matrix ODE on its coefficients and initial data gives an analytic
gauge near each endpoint. Uniqueness of the gradient trajectory and
of the matrix ODE makes these definitions agree on overlaps. The
explicit compressed triangle coefficient and residual projector are
analytic at every positive regular shape. This establishes the
needed continuation; an arbitrary endpoint matrix has not been
substituted for it.

Suppose \(A_g(c_1)\) is injective at one point in the same connected
regular crest interval as the minimizing scale \(c_*\). Select a
\(d\)-by-\(d\) minor \(f_g(c)\) nonzero at \(c_1\). It is an
analytic function that is not identically zero. Therefore either it
is nonzero at \(c_*\), or it has a finite-order zero there:
\[
 f_g(c)=(c-c_*)^{r_g}h_g(c),\qquad h_g(c_*)\ne0.
\tag{E.18}
\]
In particular every neighborhood of \(c_*\) contains actual
injective crest points. Boundedness of the matrix norm also gives
\(\sigma_{\min}(A_g(c))\ge C|c-c_*|^{r_g}\) along a sufficiently
small punctured interval. This is the identity theorem applied to a
minor known to be nonzero somewhere; it is not a generic-rank
assumption.

For the scalar sufficient criterion above, it is enough to prove
that the actual analytic function \(t(c)\) is not identically one
of \(0,1/2,1\) on that connected interval. If it were to take only
these three values everywhere, continuity would make it constant.
A proof of one nonexceptional point consequently suffices. The
local mixed-well expansion alone does not provide a point on this
distant crest and is not used as one.

The open-patch argument following (E.16) now works in every
neighborhood of the minimizing point: choose an injective point
sufficiently close to it and use the full actual map in a small
two-dimensional crest patch. The ratios \(z_s/z_a\) vary there,
while \(z_a,z_b\ne0\). Thus the observation of the whole fixed
normal polynomial has trivial analytic-germ kernel at the minimizing
crest point, even if its value at that single point has a kernel.

## Finite jet and a precise weighted norm bound

This germ statement has a quantitative consequence with only a
finite power loss. Let \(V\) be the finite coefficient space of
one fixed \((g,n_b,N)\) layer, with all allowed \(a_{rs}\) and
their coherence retained. In local real crest coordinates
\(y\in\mathbb R^2\), centered at the minimum, write its actual
leading observation as the analytic operator
\[
 \Phi(y):V\longrightarrow\mathcal F.
\]
If the hypothesis of (E.18) holds, the preceding argument gives
\(\bigcap_{y\text{ near }0}\ker\Phi(y)=\{0\}\). In finite
dimension, there is consequently a finite integer \(L\) for which
\[
 J_L:v\longmapsto
       \bigl(\partial^\alpha\Phi(0)v\bigr)_{|\alpha|\le L}
 \quad\text{is injective}.
\tag{E.19}
\]
Indeed the kernels of these finite jet maps are decreasing
finite-dimensional subspaces. If none became zero, they would
eventually stabilize at a nonzero subspace, contradicting
analyticity and the trivial germ kernel.

Let \(S(y)\) be the actual one-switch action sum on this crest
patch. The constructed connector has
\(S(0)=S_*\), \(\nabla S(0)=0\), and positive definite Hessian.
For sufficiently small \(\epsilon>0\), (E.19) implies
\[
 \boxed{
 \int_{|y|<r} e^{-2S(y)/\epsilon}
       \|\Phi(y)v\|^2\,dy
 \ \ge\ C\epsilon^{L+1}e^{-2S_*/\epsilon}\|v\|^2.
 }
\tag{E.20}
\]
The constants and \(L\) may depend on this fixed finite layer.
They are not claimed uniform over arbitrarily high normal levels.

Here is a direct proof of the power in (E.20). Put
\(y=\sqrt\epsilon\,z\), \(|z|\le1\), and Taylor expand to
degree \(L\). On the finite space of vector-valued polynomials,
the \(L^2\) norm on the unit ball is equivalent to the coefficient
norm. Therefore
\[
 \int_{|z|\le1}
 \left\|\sum_{|\alpha|\le L}
  \epsilon^{|\alpha|/2}\frac{z^\alpha}{\alpha!}
                \partial^\alpha\Phi(0)v\right\|^2dz
 \ge c\epsilon^L\|J_Lv\|^2
 \ge c'\epsilon^L\|v\|^2.
\tag{E.21}
\]
The operator-valued Taylor remainder is uniformly
\(O(\epsilon^{(L+1)/2})\) on this ball, and is absorbed for small
\(\epsilon\). The stationary action satisfies
\(S(\sqrt\epsilon z)\le S_*+C_0\epsilon\); its weight is thus
bounded below by a fixed positive multiple of
\(e^{-2S_*/\epsilon}\). Finally the two-dimensional crest measure
contributes \(\epsilon\). These facts give (E.20).

Equation (E.20) is a positive local weighted observation Gram.
It is not a substitute for a coherent Laplace amplitude or for the
actual outgoing norm. For example an odd amplitude can have a zero
single Laplace integral while its weighted squared norm is positive.
Identifying the scattering observation with a locally elliptic
Fourier integral operator, controlling all its incoming coherent
pieces, and constructing the same quantum candidate with relative
error at the tunneling scale remain necessary. Neither (E.18) nor
(E.20) performs those steps. No exact radiation or positive
point-spectrum conclusion is asserted here.
