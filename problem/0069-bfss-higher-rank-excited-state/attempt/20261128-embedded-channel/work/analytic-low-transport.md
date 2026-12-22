# Analytic high-fast form

Date: 2026-11-29. This note pays a parameter regularity input for
local analytic reduction of the actual regular-slice Hamiltonian.
The small-parameter-dependent fast operator is kept intact. In
particular its cubic and quartic terms are not expanded to an order
growing like the inverse small parameter.

The result is an analytic family of actual frozen form symbols,
its uniformly coercive high-fast inverse, and factorial bounds on
that inverse and its finite retained return. A bounded-covector
form-domain lemma then gives a fixed-order parametrix for the
actual slow high-block inverse in a prescribed phase weight.
This does not assert exponentially relative transport of the
actual eigenfield; data outside the selected phase patch remain
explicit.

## Actual coordinate and a strong form domain

Use the fixed-axis, density-conjugated spectral slice of the
pinned [exact slice formula][slice] and [occupation comparison][occupation].
Let the real slow base range over a compact regular set
\(K\subset\mathbb R^{18}\), with every projected root gap bounded
below. Put \(h=\epsilon\), \(t_e=0\), and retain the entire neutral
fast Hilbert space and all Cartan fermions. Fix a bound \(P\) on
real slow covectors and a bound \(B\) on their imaginary parts.
All statements are local near an arbitrary real base point in
\(K\); a finite cover makes the constants uniform on \(K\).

The exact physical kinetic form, before replacing slow derivatives
by covectors, is the sum of the squares of the tangential momenta
and of the off-diagonal momentum eliminated by Gauss equivariance.
The latter can be organized as a vector over off-diagonal color:
\[
 \Pi_h(b,\xi)
 =\mathsf K(b_e)^{-\mathsf T}
 \left\{\mathsf C(b_\perp)p_t
       +h\mathsf D(t)p_t+h\mathsf G(t)\xi+h\mathsf S\right\}.
 \tag{A.1}
\]
Here \(\mathsf K=\operatorname{ad}(b_e)|_{\mathfrak n}\),
\(\mathsf C\) is linear in the transverse Cartan base,
\(\mathsf D,\mathsf G\) are fixed linear functions of \(t\),
and \(\mathsf S\) is the fixed finite Clifford spin term.
The transpose is taken in a fixed real color basis and is continued
algebraically, without complex conjugation, at complex parameters.
Signs and the fixed orthogonal identification of the color dual
are exactly those of `fast:gauge-momentum`; their choice does not
affect the identities below. Equation (A.1) is its scaled form,
with \(hp_b\) replaced by \(\xi\). Density conjugation adds only
\(ih\,d\log j/2\) to the free Cartan momentum. It adds no extra
term to (A.1), because its slow derivatives there are transverse
to \(e\), whereas \(j\) depends only on \(b_e\).

Write the actual scaled commutator potential as the squares of
\[
 F_{ij,h}(b,t)=[b_i,t_j]+[t_i,b_j]+h[t_i,t_j].
 \tag{A.2}
\]
In particular \(F_{er,h}=[b_e,t_r]\) exactly. The fermion
multiplier is the actual finite matrix \(V_F(b)+hV_F(t)\), and
\[
 \|V_F(b)+hV_F(t)\|\le C_K(1+h|t|).
 \tag{A.3}
\]
No separate bound on all quadratic fast monomials is assumed.

Let \(q^{\rm fr}_{h;b,\xi}\) be the real frozen quadratic form
obtained from these positive kinetic and commutator squares and
the fermion multiplier. The free Cartan square includes the
stated density term. On the neutral Schwartz core, its graph
satisfies, uniformly for \(b\in K\), real \(|\xi|\le P\), and
\(0<h\le h_0\),
\[
 \begin{split}
 Z_{h;b,\xi}[v]^2:={}&\|v\|^2+\|p_tv\|^2+\|tv\|^2
       +\|\Pi_h(b,\xi)v\|^2
       +\sum_{i<j}\|F_{ij,h}(b,t)v\|^2,\\
 c Z_{h;b,\xi}[v]^2
 &\le q^{\rm fr}_{h;b,\xi}[v]+C\|v\|^2
       \le C' Z_{h;b,\xi}[v]^2 .
 \end{split}
 \tag{A.4}
\]
The lower bound follows from the axis squares
\(\sum_r\|[b_e,t_r]v\|^2\ge c\|tv\|^2\), followed by
absorption of (A.3); the remaining kinetic squares are already
positive. The upper bound uses only the displayed squares.
This graph can be stronger than the oscillator graph. In
particular (A.4) does not assert that the quartic fast potential
is bounded by one oscillator moment.

Fix a real reference \((b_*,\xi_*)\) and let
\(\mathfrak Y_h\) be the completion of the neutral Schwartz core
in \(Z_{h;b_*,\xi_*}\). Its embedding in the fast Hilbert space
is continuous and dense. Its norm and possibly its description
as a weighted domain may depend on \(h\). Uniformity below
means constants independent of \(0<h\le h_0\), not identification
with the limiting harmonic-oscillator domain at \(h=0\).

## The exact parameter comparison

For a base increment \(s\) and covector increment \(\eta\),
(A.1) gives the exact algebraic identity
\[
 \begin{split}
 \Pi_h(b+s,\xi+\eta)
 ={}&\mathsf A_s\Pi_h(b,\xi)\\
 &+\mathsf K(b_e+s_e)^{-\mathsf T}
       \left\{\mathsf C(s_\perp)p_t
                         +h\mathsf G(t)\eta\right\},\\
 \mathsf A_s:={}&\mathsf K(b_e+s_e)^{-\mathsf T}
                                \mathsf K(b_e)^{\mathsf T} .
 \end{split}
 \tag{A.5}
\]
The formula is valid over the complexified parameters wherever
\(\mathsf K\) is invertible. In particular,
\[
 \|(\Pi_h(b+s,\xi+\eta)-\Pi_h(b,\xi))v\|
 \le C(|s|+|\eta|)Z_{h;b,\xi}[v]
 \tag{A.6}
\]
for bounded small increments. The only new covector factor is
\(ht\eta\), which is controlled by the exact axis squares.
An individual \(htp_t\) term has not been estimated separately:
its entire combination in \(\Pi_h\) is retained in (A.5).

Likewise,
\[
 F_{ij,h}(b+s,t)-F_{ij,h}(b,t)
                   =[s_i,t_j]+[t_i,s_j].
 \tag{A.7}
\]
Thus changing the base does not require a separate quartic
moment, nor does it destroy a cancellation between a linear and
a quadratic part of a commutator. Equations (A.5)--(A.7), and
the reverse comparison, prove that the closures of the real
forms near \((b_*,\xi_*)\) have exactly the common domain
\(\mathfrak Y_h\), with uniformly equivalent norms.

All coefficients in (A.5) are holomorphic for a fixed complex
base radius: the inverse color gaps are rational there, and
the compact real set has a positive distance from their poles.
The density term is holomorphic after choosing the continuation
of its positive real branch. The potential difference (A.7)
is polynomial. Holomorphic polarization therefore defines
\(a^{\rm fr}_h(b,\xi):\mathfrak Y_h\to\mathfrak Y_h^*\).
For example a square \(K(b,\xi)^*K(b,\xi)\) on real parameters
is continued as \(K(\bar b,\bar\xi)^*K(b,\xi)\).
On a smaller complex polydisc,
\[
 \boxed{
 \|\partial_b^\alpha\partial_\xi^\beta a^{\rm fr}_h\|
       _{\mathfrak Y_h\to\mathfrak Y_h^*}
 \le C_0 C_1^{|\alpha|+|\beta|}
                        (|\alpha|+|\beta|)! .
 }
 \tag{A.8}
\]
This is Cauchy's estimate in the common *strong* form norm.
The constants are independent of \(h\). Estimates using the
weaker oscillator graph alone would not justify this step.

## From frozen squares to the actual Weyl symbol

The factorized kinetic representation also identifies its exact
slow Weyl symbol. Each kinetic factor is at most affine in
\(\xi\). The Weyl product of two such factors consequently
terminates after order two: its order \(m\) uses a total of
\(m\) covector derivatives across the two factors, and there
are at most two available. The potentials are multiplication
operators. Hence the actual symbol can be written
\[
 a_h(b,\xi)=a^{\rm fr}_h(b,\xi)
                         +h a_{1,h}(b,\xi)+h^2a_{2,h}(b,\xi).
 \tag{A.9}
\]
This notation keeps all fast \(h\)-dependence in the factors;
it is not an expansion that omits the fast quartic term.
The density, spin and ordering corrections are all included.

Every first covector derivative of (A.1) is \(O(ht)\), and a
free Cartan covector derivative is bounded. Every base derivative
of a kinetic factor has the strong-graph bound established by
(A.5). Their pairings therefore make both corrections in (A.9)
bounded from \(\mathfrak Y_h\) to its dual. The second Weyl term
pairs mixed base/covector derivatives, which have the same or
better bounds. All their parameter derivatives satisfy (A.8)
with larger fixed constants. This proves
\[
 \|a_h-a_h^{\rm fr}\|_{\mathfrak Y_h\to\mathfrak Y_h^*}
       \le Ch,
 \qquad
 \|\partial_b^\alpha\partial_\xi^\beta a_h\|
       _{\mathfrak Y_h\to\mathfrak Y_h^*}
       \le C_0 C_1^{|\alpha|+|\beta|}
                          (|\alpha|+|\beta|)! .
 \tag{A.10}
\]
The first statement is relative to the full frozen graph, not a
claim that every correction is bounded on the fast Hilbert space.

## The moving finite projection

Use the complete occupation projection
\(P_M(b)=\mathbf1_{[0,M]}(\mathcal N(b))\). Fix \(M\) in this
note. Its finite oscillator kernel has a holomorphic continuation
near every regular real base point. This can be constructed
root by root from the Gaussian, its finite Hermite polynomials,
and the finite Clifford spectral projections. The positive
frequencies and all axis denominators stay away from zero on a
sufficiently small complex base neighborhood. Equivalently one
can use a finite contour for the total number operator; its
integer levels, rather than individual unequal root energies,
define this projection.

The continuation is an idempotent, not an orthogonal projection
at complex base points. It obeys
\(P_M(\bar b)^*=P_M(b)\). The finite-rank kernel and all its
base derivatives map the fast Hilbert space to
\(\mathfrak Y_h\), uniformly in \(h\), with factorial bounds
for the fixed \(M\). The powers of \(h\) in the additional
strong-graph terms are bounded by one; each such term is applied
only to a finite-dimensional family of Schwartz functions.

There is consequently a local holomorphic trivialization
\(U_M(b)\), unitary for real \(b\), with
\[
 U_M(b)P_*U_M(b)^{-1}=P_M(b),\qquad
 P_*:=P_M(b_*),\qquad U_M-I\text{ of finite rank}.
 \tag{A.11}
\]
For example use the usual intertwiner
\(P_M P_*+(1-P_M)(1-P_*)\), followed by its analytic Gram
normalization, on a neighborhood where the two projections
differ by norm less than one. This formula proves directly
that \(U_M,U_M^{-1}\) preserve \(\mathfrak Y_h\), with all
required uniform analytic bounds. It does not require a global
trivialization of the physical bundle.

Conjugating the actual differential operator by this
multiplication operator gives the exact transformed symbol
\(\widetilde a_h=U_M^{-1}\#a_h\#U_M\). Because the actual
operator has slow differential order two, only finitely many
covector derivatives occur. The new connection terms have
strong-form norm \(O_M(h)\); their coefficients satisfy the
same factorial bounds. The high block now acts on the fixed
space \(Q_*\mathfrak Y_h\), \(Q_*=1-P_*\).

## Uniform inverse at complex covectors

First keep \(b\) real and write \(\xi=\xi_0+i\eta\), with
\(|\xi_0|\le P\), \(|\eta|\le B+1\). In the positive squares,
the real part of this continuation subtracts only the squares
of the covector shifts. The free term costs \(C|\eta|^2\|v\|^2\),
and (A.1) costs \(Ch^2|\eta|^2\|tv\|^2\). Thus
\[
 \operatorname{Re}a^{\rm fr}_h(b,\xi_0+i\eta)[v,v]
 \ge q^{\rm fr}_{h;b,\xi_0}[v]
       -C(B+1)^2\bigl(\|v\|^2+h^2\|tv\|^2\bigr).
 \tag{A.12}
\]
Bounded density contributions are already included in the
frozen square or in (A.9). The finite fermion term does not
depend on \(\xi\).

On \(1-P_M(b)\), the oscillator part has
\(\mathcal N\ge M+1\). Choose
\[
 M\ge C_2\bigl(1+\Lambda+(B+1)^2\bigr),
 \qquad h^2(B+1)^2\le c_2,
 \tag{A.13}
\]
and then reduce \(h_0\) to absorb the \(O_M(h)\) corrections
in (A.9),(A.11). Equations (A.4),(A.12) give
\[
 \operatorname{Re}
  \langle v,Q_*(\widetilde a_h(b,\xi)-z)Q_*v\rangle
       \ge c\|v\|_{\mathfrak Y_h}^2,
 \qquad 0\le z\le\Lambda.
 \tag{A.14}
\]
One can reserve a fixed fraction of (A.4) to retain its full
strong norm while using the remaining oscillator part to pay
the energy and covector-shift constants.
A sufficiently small complex displacement of \(b\) preserves
(A.14), by (A.8)--(A.11). Its allowed radius may depend on the
fixed \(M,P,B,K\), but not on \(h\).

The coercive form theorem supplies the actual frozen inverse
\[
 r_{0,h}(b,\xi,z)
   :=[Q_*(\widetilde a_h(b,\xi)-z)Q_*]^{-1}
       :Q_*\mathfrak Y_h^*\longrightarrow Q_*\mathfrak Y_h.
 \tag{A.15}
\]
It is holomorphic by the resolvent identity in these two fixed
Banach spaces. Cauchy's inequality yields
\[
 \boxed{
 \|\partial_b^\alpha\partial_\xi^\beta r_{0,h}\|
       _{\mathfrak Y_h^*\to\mathfrak Y_h}
 \le C_3 C_4^{|\alpha|+|\beta|}
                     (|\alpha|+|\beta|)! .
 }
 \tag{A.16}
\]
All fast modes, the cubic and quartic fast interaction, and
all Clifford variables remain inside this inverse. No factorial
bound on a formal fast-occupation recursion was used.

For the finite retained space put
\[
 b_h=Q_*\widetilde a_hP_*,\qquad
 c_h=P_*\widetilde a_hQ_*,\qquad
 \Sigma_h=c_h r_{0,h}b_h.
 \tag{A.17}
\]
At \(h=0\) the fast Hamiltonian and scalar slow kinetic term
preserve \(P_M\). At fixed \(M\), all remaining matrix elements
on a retained input are \(O_M(h)\) in the strong form pairing.
More precisely, the actual symbol minus its block-diagonal leading
part sends a fixed finite retained ket to the fast Hilbert space
with norm at most C_M h. The finitely many fast polynomial terms
and the finite-rank connection terms all have this bound on that
ket. The continuous embedding of the fast Hilbert space into
the strong form dual gives the needed off-diagonal form bound;
the reverse block follows by real self-adjointness and holomorphic
reflection. No such polynomial bound is applied to an arbitrary
high-fast vector. Consequently
\[
 \boxed{
 \|\partial_b^\alpha\partial_\xi^\beta\Sigma_h\|
       _{P_*\mathcal H_f\to P_*\mathcal H_f}
 \le C_M h^2 C_M^{|\alpha|+|\beta|}
                          (|\alpha|+|\beta|)! .
 }
 \tag{A.18}
\]
The two off-diagonal factors are continued holomorphically;
there is no claim that they are adjoints at the same complex
covector. All coherent virtual returns occur in (A.17).

## Bounded covectors and the physical form domain

There is an important domain distinction before quantization.
The full slow form need not control the frozen strong fast norm
without a slow momentum localization. Indeed its Gauss momentum
contains the combination \(htp_t+ht(hD_b)\); separating its two
terms on an arbitrary field would lose their possible cancellation.

Here is a direct localization estimate that avoids that step.
Let \(A_h\) be a scalar properly supported semiclassical operator
with smooth compact slow phase support in the current chart.
Use buffers in the slow base. Then
\[
 \boxed{
 A_h:\mathcal Y_h\longrightarrow L^2_b\mathfrak Y_h,
 \qquad
 A_h^*:L^2_b\mathfrak Y_h\longrightarrow\mathcal Y_h
 \quad\hbox{are uniformly bounded}.
 }
 \tag{A.19}
\]
Here \(\mathcal Y_h\) is the actual full slow-and-fast form
domain on the regular Dirichlet domain, with its positive
high-block norm when restricted to \(Q\). Finite-rank projection
trivializations preserve the estimates. For a bounded-gradient
phase, apply the same argument directly to the already conjugated
charge/form graph, with its bounded charge shift. The cutoffs act
on the weighted unknown. This does not assert that conjugating
an arbitrary smooth phase cutoff by an exponential weight is
uniformly bounded.

To prove (A.19), first work in the raw exact slice. Multiply the
Gauss momentum by its invertible color denominator and write
\[
 \overline\Pi_h
   :=\mathsf K(b_e)^{\mathsf T}\Pi_h(b,hD_b)
     =\mathsf C(b_\perp)p_t+\mathsf N_h(t,p_t)
                              +h\mathsf G(t)hD_b,
 \quad \mathsf N_h=h\mathsf D(t)p_t+h\mathsf S.
 \tag{A.20}
\]
The whole \(\mathsf N_h\) commutes with a scalar slow operator.
Consequently
\[
 \begin{split}
 \overline\Pi_{h,*} A_hv
 ={}&A_h\overline\Pi_h v
  +\bigl(\mathsf C(b_{*,\perp})A_h
                     -A_h\mathsf C(b_\perp)\bigr)p_tv\\
 &-h\mathsf G(t)(A_hhD_b)v
                       +h\mathsf G(t)\xi_*A_hv .
 \end{split}
 \tag{A.21}
\]
The numerator with a star is the frozen one defining
\(\mathfrak Y_h\). In the second term, split off the bounded
base difference and \([\mathsf C,A_h]\); the latter is
\(O(h)\), since \(\mathsf C\) is linear in the base. Both
terms use only the actual \(p_t\) graph. In the third term,
\(t\) commutes with \(A_hhD_b\), and this slow operator is
uniformly bounded because its covectors are bounded. It therefore
uses only \(\|tv\|\), not \(\|t hD_bv\|\).
The first term is controlled by the actual Gauss square; all
color matrices on the buffered base are bounded.

For the potential graph, the entire \(h[t_i,t_j]\) commutes
with \(A_h\), and the base difference and commutator are
linear in \(t\), by (A.7). The same reasoning controls
\(F_{ij,h}(b_*,t)A_hv\). The other frozen graph terms are
immediate. This proves the first assertion in (A.19). Reverse
the calculation: \(hD_bA_h^*\) is bounded and its \(t\) factor
acts on the input. This proves the second assertion. Spatial
cutoffs add only \(h^2t\,d\chi\) to the Gauss momentum and
bounded free derivative terms. Finite-rank changes of the fast
frame add uniformly controlled finite Schwartz kernels.
The same proof works for a sufficiently negative-order scalar
slow Fourier multiplier with \(\xi A(\xi)\) bounded; its kernel
and first moment replace the compact-covector bounds.

These statements also give the dual maps. In particular a
microlocalized strong-fast dual source is an actual physical
form-dual source. The inclusion without localization is not
asserted.

## An actual finite-order inverse in a fixed phase weight

Fix a smooth real phase \(S\) on the slow Dirichlet domain,
with bounded gradient. Assume the larger complete cutoff \(M\)
has been chosen so that the weighted high inverse in
[full fast remainder][remainder], (R.10)--(R.12), is coercive.
The phase may be one of the already constructed forbidden
actions on a compact regular patch, with a smooth bounded-gradient
extension outside that patch. Let
\[
 \mathcal A_{h,S}
  =Q_* U_M^{-1}e^{S/h}(\mathscr H_h-z)e^{-S/h}U_MQ_*.
 \tag{A.22}
\]
It has the actual slow Dirichlet realization. Its exact inverse
\(\mathcal R_{h,S}:\mathcal Y_h^*\to\mathcal Y_h\) is
uniformly bounded by the cited coercivity and the bounded
trivialization. There is no outgoing condition in this local
inverse.

The left symbol \(a_{h,S}^{\ell}(b,\xi)\) of (A.22) is
quadratic in \(\xi\). On a bounded real covector patch it is
the Weyl symbol of the previous sections, with the phase shift
\(\xi+i\,dS\), and the finite ordering corrections. The
coercivity of its frozen high block persists for small \(h\).
Every prescribed finite number of its derivatives has the
uniform strong-form bounds already proved. If \(S\) is analytic
there, these are factorial bounds; the fixed-order construction
below only requires those finitely many derivatives.

Put \(r_{0,h}=(a_{h,S}^{\ell})^{-1}\). Define recursively,
for \(n\ge1\),
\[
 r_{n,h}=-r_{0,h}
   \sum_{1\le|\alpha|\le\min(2,n)}
     \frac{1}{i^{|\alpha|}\alpha!}
       (\partial_\xi^\alpha a_{h,S}^{\ell})
       (\partial_b^\alpha r_{n-|\alpha|,h}).
 \tag{A.23}
\]
The order of the operator-valued factors is part of the formula.
It composes maps \(\mathfrak Y_h\to\mathfrak Y_h^*\) and
\(\mathfrak Y_h^*\to\mathfrak Y_h\) in that order.
For each fixed \(N\), the symbol
\(r_h^{[N]}=\sum_{n=0}^N h^n r_{n,h}\) and every prescribed
finite derivative have uniform bounds, with constants depending
on \(N\). Their ranges are in the entire strong fast domain.

The reason this recursion suffices is the exact left-composition
identity for a differential operator of slow order two:
\[
 a_{h,S}^{\ell}\#_\ell r
   =\sum_{|\alpha|\le2}
       \frac{h^{|\alpha|}}{i^{|\alpha|}\alpha!}
       (\partial_\xi^\alpha a_{h,S}^{\ell})
       (\partial_b^\alpha r).
 \tag{A.24}
\]
It leaves no infinite composition remainder. Thus (A.23) gives
\(a_{h,S}^{\ell}\#_\ell r_h^{[N]}=I+O_N(h^{N+1})\)
on a buffered phase patch, in the strong-dual operator norm.

Here is a precise localized operator version. Let \(V_h\) be
a scalar smooth slow phase cutoff whose support is in that
patch. Choose a larger phase cutoff \(\rho\), equal to one
on a neighborhood of that support, with base support away from
the actual Dirichlet boundary. Set
\[
 T_{N,h}=\operatorname{Op}_h^{\ell}(\rho r_h^{[N]})V_h.
 \tag{A.25}
\]
Then
\[
 \boxed{
 \|\mathcal R_{h,S}V_h-T_{N,h}\|_{
       L^2_b\mathfrak Y_h^*\to\mathcal Y_h}
                         \le C_Nh^{N+1}. }
 \tag{A.26}
\]
All operators act on the fixed high space \(Q_*\). The cutoff
is not deleted from this statement.

For clarity, the operator estimates needed here can be obtained
without an all-order analytic calculus. On the fixed Hilbert
spaces \(\mathfrak Y_h,\mathfrak Y_h^*\), identify their norms
with a reference Hilbert norm by their Riesz isometries. These
isometries are independent of \(b,\xi\); the usual finite
Taylor and integration-by-parts estimates for slow quantization
therefore apply to bounded operator-valued symbols with exactly
the displayed uniform seminorms. They give bounds between
\(L^2_b\mathfrak Y_h^*\) and \(L^2_b\mathfrak Y_h\).

Equation (A.19) turns compact-covector solution outputs into
actual form vectors, and compact-covector residual outputs into
actual form-dual sources. One may verify the latter by writing
the residual in right quantization and factoring a scalar
negative-order Fourier multiplier on its output. Keep an outer
base cutoff equal to one on the actual compact output support,
so the factored map is \(\chi_{\rm out}m(hD_b)\), with
\(\chi_{\rm out}\) supported inside the buffered chart.
Its adjoint first localizes an actual form test into
\(L^2_b\mathfrak Y_h\), as in (A.19). The conversion from left
to right quantization has rapidly decreasing covector tails and
uses only finitely many more derivatives. It is thus bounded in
the same spaces. The same factorization applies to the solution
output, with the reverse map in (A.19).

Apply (A.24) to (A.25). Where derivatives hit \(\rho\), their
phase support is disjoint from that of \(V_h\). Repeated
integration by parts in the ordinary slow oscillatory kernel
makes those terms \(O(h^L)\) for every prescribed fixed \(L\),
in the same form/dual spaces. Each integration costs only one
of the fixed finite symbol seminorms. On the common support,
(A.23) leaves \(O_N(h^{N+1})\). Consequently
\[
 \|\mathcal A_{h,S}T_{N,h}-V_h\|_{
       L^2_b\mathfrak Y_h^*\to\mathcal Y_h^*}
                          \le C_Nh^{N+1}.
 \tag{A.27}
\]
The base support of \(T_{N,h}\) gives the actual zero trace;
(A.19) gives its actual form domain. Multiplication by the
bounded actual inverse of (A.22) proves (A.26). Thus the
comparison is with the actual high Dirichlet inverse, not
only with a formal symbol inverse.

## The exact data outside the selected phase patch

For the same actual eigenfield, let \(u,v\) be its weighted
retained and high coefficients after a supported slow cutoff,
and let \(r_P,r_Q\) be its two literal weighted collar sources.
With the actual cross blocks \(\mathcal B_S,\mathcal C_S\),
[full fast remainder][remainder], (R.24a), gives
\[
 v=\mathcal R_{h,S}(r_Q-\mathcal B_Su),\qquad
 \mathcal F_Su=r_P-\mathcal C_S\mathcal R_{h,S}r_Q.
 \tag{A.28}
\]
To apply (A.26), use two buffered phase cutoffs. The inner one
maps the actual form-dual source to
\(L^2_b\mathfrak Y_h^*\) by the dual of (A.19), and the outer
one is the \(V_h\) in (A.26). Apply the parametrix only to that
microlocalized source. The complementary source remains the
exact term \(\mathcal R_{h,S}(1-V_h\widetilde V_h)
(r_Q-\mathcal B_Su)\). This includes momentum data outside the
chosen patch and is not declared small. Spatially separated
high-fast collar sources have the separate proved estimate
(R.29)--(R.35); it does not suppress arbitrary momentum-complement
data.

For a retained input and test already supported by the buffered
phase cutoffs, (A.26), the actual cross blocks and finite slow
symbol composition give an actual finite-order Schur expansion
in this same \(e^{S/h}\) weight. Its error is bounded by
\(C_Nh^{N+1}\) times the corresponding localized weighted input
and test norms (and can be improved by the two cross-block
factors). All finite low occupations remain in the retained
matrix. Subsequent finite-dimensional changes of low-band frame
must be composed to the same order; neither their crossing
complement nor their coherent returns have been discarded.

This establishes a fixed-order weighted operator interface for
the previously calculated normal-form coefficients. It still
does not bound the weighted retained norm of the actual candidate
in terms of its core, select the physical Cauchy direction, or
identify its open-channel amplitude.

## The actual third canonical crossing block

There is a more specific consequence at the first regular crest.
Use the complete cluster
\(P_C=P_T+P_4\), and the energy-independent Hermitian canonical
normal-form convention of [the crest calculation][crest],
(C.18)--(C.33). In particular the dressing is off-cluster at its
first orders and all internal subprincipal matrices, folded terms
and Weyl corrections in (C.32) are retained. The result below is
not obtained by equating an energy-dependent Feshbach coefficient
with that canonical coefficient.

On a sufficiently small compact regular crest patch the cluster
has a uniform fast gap from its complement. The actual finite-order
column construction gives differential columns and a complete
cluster operator satisfying, through order three,
\[
 \begin{split}
 J_h^{[3]*}J_h^{[3]}&=I+O(h^4),\\
 \mathscr H_h J_h^{[3]}-J_h^{[3]}K_h^{[3]}&=O(h^4),\\
 K_h^{[3]}&=K_0+hK_1+h^2K_2+h^3K_3.
 \end{split}
 \tag{A.29}
\]
Here and below these are uniform operator statements after
buffered compact phase input and test cutoffs. Their realization
uses finite Hermite jets and finite-order slow differential
operators, not a smooth-cutoff conjugation by an exponential
weight. The coefficient \(K_3\) is the complete (C.32) coefficient.

A convenient sufficient occupation cutoff for the whole column
is \(M\ge13\). Indeed a source occupation is at most four;
a word of total formal order \(n\) increases fast occupation by
at most \(3n\). Each raw order \(j\ge1\) factor has degree at
most \(j+2\le3j\), an order-one frame derivative adds at most
two, and the fast denominators preserve occupation labels.
Composition and finite Gram normalization obey the same budget.
Thus through order three the column has occupation at most
\(4+3\cdot3=13\). This is only a sufficient cutoff for the
*column*. For the selected third endpoint coefficient itself,
the sharper support argument following (C.33) still uses only
complete neutral occupations at most seven.

The same finite-jet argument applies to every preassigned fixed
order \(N\): a sufficient whole-column cutoff is
\(M\ge4+3N\), enlarged for the fixed phase coercivity.
All constants may depend on \(N\). This does not permit
\(N\sim h^{-1}\), nor control the actual field relative to
its core.

Increase the fixed \(M\) further if required by the phase-weight
coercivity. Then \(J_h^{[3]}\) takes values exactly in \(P_M\)
in the instantaneous fixed-axis frame. Conjugate its differential
realization directly by the same phase, and define the column and row
\[
 J_{h,S}=e^{S/h}J_h^{[3]}e^{-S/h},\qquad
 \check J_{h,S}=e^{S/h}J_h^{[3]*}e^{-S/h}.
 \tag{A.30}
\]
Their differential coefficients are bounded at compact weighted
covectors. The row \(\check J_{h,S}\) is not the Hilbert adjoint
of \(J_{h,S}\); its adjoint uses the opposite weight.
Insert the smooth phase cutoffs only after forming (A.30).

Let \(\mathcal F_{M,S}(z)\) be the actual complete retained
Schur operator (R.18), in this same fixed phase and slow
Dirichlet domain. Then for any fixed buffered input and test
phase cutoffs \(V_1,V_0\) on the cluster,
\[
 \boxed{
 \left\|V_0\left[
 \check J_{h,S}\mathcal F_{M,S}(z)J_{h,S}
       -(K_{h,S}^{[3]}-z)\right]V_1\right\|_{L^2\to L^2}
                         \le C h^4 . }
 \tag{A.31}
\]
This is an actual weighted Schur statement, including the
infinite high-fast return.

Here is a direct proof that also explains the energy-dependent
normalization. Let \(E_{4,S}\) be the weighted intertwining
residual in (A.29). It has norm \(O(h^4)\) on the specified
inputs, in the actual form dual, because all its fast factors
act on finite Hermite jets. Since \(Q_MJ_{h,S}=0\),
\[
 \mathcal B_SJ_{h,S}=Q_ME_{4,S},\qquad
 \mathcal F_{M,S}(z)J_{h,S}
 =J_{h,S}(K_{h,S}^{[3]}-z)
       +P_ME_{4,S}
       -\mathcal C_S\mathcal R_{h,S}Q_ME_{4,S}.
 \tag{A.32}
\]
The weighted actual high inverse is uniformly bounded, and its
return paired with a compact-phase retained test has the
proved off-diagonal form bound. Thus the last two terms in
(A.32) are \(O(h^4)\) in the tested norm. Multiplying by
\(\check J_{h,S}\), and retaining
\(\check J_{h,S}J_{h,S}=I+O(h^4)\), proves (A.31).
In particular the factor multiplying \(-z\) is part of this
calculation. Dropping this Gram term would confuse the two
second-order formulas distinguished after (C.28).

The canonical first and second endpoint blocks vanish
identically on this regular patch by (C.26)--(C.28).
Consequently (A.31) gives
\[
 \boxed{
 V_0P_4\check J_{h,S}\mathcal F_{M,S}(z)J_{h,S}P_TV_1
   =h^3V_0\operatorname{Op}_h\!\left(
       (K_3)_{4T}(b,\xi+i\,dS)\right)V_1
       +O_{L^2\to L^2}(h^4). }
 \tag{A.33}
\]
Any fixed conventional slow quantization may be used on the
right, since its first difference is multiplied by \(h^3\).
All circulation, Clifford and Cartan factors remain in
\((K_3)_{4T}\). No scalar entry or chosen polarization has
replaced that complete matrix. The coefficient is independent
of increasing \(M\) beyond the stated requirements, because
its exact endpoint support lies below occupation eight.

This is a relative-in-power statement in one specified phase
weight. It is stronger than a generic \(O(h^2)\) Schur norm
bound, which would conceal the third coefficient. It is not a
relative bound on the outgoing amplitude of the actual field:
that still requires control of its weighted retained coefficient
and of the complementary data in (A.28).

## Finite-column coordinate comparison in the same weight

The preceding result is first proved in the exact fixed-axis
slice. Its endpoints can be transported to the intrinsic
normal-column convention without assuming a weighted unitary
comparison on the whole high-fast space.

On a buffered compact regular base, the actual coordinate map
used in [compact core concentration][compact], (C.10)--(C.11),
has
\[
 b_\perp=b_e+O(h^2|t|^2),\qquad
 t_\perp=A(b_e)t+O(h|t|^2).
 \tag{A.34}
\]
The leading density and Clifford transformation are included
in the rootwise unitary \(U_0\); it preserves every root
occupation. For a fixed finite Hermite jet and any fixed finite
number of slow semiclassical derivatives, the exact coordinate
pullback admits a finite-order expansion in the same weighted
graph. To see the additional weight estimate explicitly,
\[
 \exp\!\left(\frac{S(b_\perp)-S(b_e)}h\right)
                  =\exp\bigl(O(h|t|^2)\bigr).
 \tag{A.35}
\]
This is uniformly absorbed by the Gaussian of that finite jet.
A finite Taylor remainder costs powers of \(h\) times only
fixed polynomial fast moments. Base translation derivatives
have the factor \(h^2t^2D_b=h t^2(hD_b)\), so they retain the
claimed order on compact weighted covectors. The nonlinear
fast-coordinate change has Gaussian comparison uniform on a
sufficiently small fixed physical tube \(h|t|<c\): its relative
change is \(O(h|t|)\), which is absorbed by reducing \(c\).
Its Taylor remainders are handled by the same Gaussian moments.

Place the tube cutoff inside that fixed physical tube. Its
finite-jet tail and every fixed derivative are
\(O(e^{-c_1/h^2})\); any fixed bounded slow phase weight costs
at most \(e^{C/h}\), so the tail is smaller than every fixed
power in the weighted graph. The actual density, Clifford and
frame factors have uniform finite Taylor bounds on the buffered
tube. Thus the *complete transported finite columns*, with all
induced coefficient corrections retained, satisfy (A.29)--(A.33)
in the intrinsic convention to the same order. The intrinsic
coefficient here is the canonical coefficient obtained by
transporting this complete column and its Gram row together;
it is not a bare coefficient in an independently chosen
intrinsic gauge. The Schur sandwich is the transported endpoint
sandwich of the fixed-axis actual inverse.

This argument concerns the finite columns and their tested
Schur endpoints only. It neither extends a normal tube through
arbitrarily large fast coordinates nor changes the exact
fixed-axis high inverse into a globally weighted normal-tube
inverse. An arbitrary unknown fast vector is never Taylor
expanded in (A.34).

## What this pays and what remains

The new input is the strong common-domain and uniform analytic
parameter estimate (A.8),(A.10),(A.16),(A.18) for the actual
full fast operator, with its small-parameter dependence retained.
The elementary momentum relation (A.5) is what prevents the
uncontrolled separate \(htp_t\) or quartic-fast norm from entering.
The estimate concerns fixed complete \(M\); no limit in which
\(M\) grows with \(h^{-1}\) is claimed.

The inverse in (A.15) is a frozen symbol inverse. Its relation
to the actual weighted slow Dirichlet inverse is now the precise
fixed-order statement (A.26), with the form-domain and cutoff
qualifications proved above. In particular (A.17) alone is not
the full slow Schur symbol: the left-composition corrections in
(A.23)--(A.24), or their Weyl equivalents, must be retained.
No optimal truncation or exponential estimate is inferred from
the finite-order constants C_N. The full quantitative analytic
composition bound remains a further task.

Even after such a local analytic parametrix is established,
an \(O(e^{-c/h})\) absolute error with unspecified \(c>0\)
would not establish accuracy relative to a prescribed tunneling
action. The local construction must be performed in the same
phase weight, or its constant must be compared with that action,
and the same actual field's retained boundary data must be controlled.
Neither the low-band incoming field nor an open-channel amplitude
is supplied by the high-fast symbol inverse.

For comparison, [Martinez--Sordoni 2002][ms2002], Theorem 1.5,
proves an exponential adiabatic reduction under a bounded analytic
interaction and a spectral gap. The BFSS polynomial fast
interaction is not bounded, so that theorem is not applied here.
Their [2015 reduction][ms2015], Lemma 4.3 and Proposition 5.1,
separates a weighted complementary inverse from its action on
an already specified WKB field. That separation remains necessary
here; the common-domain input above is proved directly from the
BFSS slice rather than asserted from the molecular theorem.

[slice]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/input/openai/threshold-bound-state/sections/04-fast-analysis.tex
[occupation]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/high-energy-occupation-comparison.md
[remainder]: full-fast-remainder.md
[crest]: rotating-well-escape-crest.md
[compact]: compact-core-concentration.md
[ms2002]: https://www.numdam.org/item/10.1016/S1631-073X(02)02212-4.pdf
[ms2015]: https://arxiv.org/pdf/1506.07599
