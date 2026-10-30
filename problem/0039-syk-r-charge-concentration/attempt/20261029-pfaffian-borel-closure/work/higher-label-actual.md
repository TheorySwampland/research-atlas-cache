# The actual higher-label five-shadow theorem

Date: 2026-10-29. Status: proved using the independently reviewed
[full body dichotomy](higher-label-shadow.md). The theorem is an
exclusion inside the complete actual raw second-compound kernel. It
does not assert injection on an entire body block or on eta cohomology.

## 1. Statement with all body channels retained

Put \(q=2h+1\), \(r=h+1\), \(h\ge2\), and
\(Z=E_{2r}\otimes H_2\). The three invariant body forms act
through \(S=\mathbb C[x,y,z]\). For an actual alternating net
\(\Omega\) on a \(q\)-dimensional auxiliary space \(U\), write

\[
K_\Omega=\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{2r-2}Z
\longrightarrow
\Lambda^2U^*\otimes\Lambda^{2r+2}Z.
\tag{1.1}
\]

For a complete source \(a\), its body coefficient space and quadratic
shadow are

\[
\mathcal S(a)=\operatorname{im}
[(\Lambda^2U)^*\xrightarrow{a}\Lambda^{2r-2}Z],
\qquad \sigma_2(a)=\dim S_2\mathcal S(a).
\tag{1.2}
\]

**Theorem 1.1.** For every odd \(q\ge5\), there is a nonempty
Zariski open of actual nets such that

\[
\boxed{K_\Omega a=0,\quad \sigma_2(a)\le5
\quad\Longrightarrow\quad
\operatorname{pr}_{b\ge4}a=0.}
\tag{1.3}
\]

The projection includes every even second label \(b\ge4\), every
allowed depth, and every full symplectic multiplicity. Other-label
components of \(a\) are unrestricted. There is no assumption on
coefficient rank. At \(q=5\) these higher-label channels are absent;
the first nonvacuous case is \(q=7\).

The same explicit net is a witness for every allowed higher-label
block:

\[
U=\operatorname{Sym}^{2h}\mathbb C^2,
\qquad
\boxed{\Omega_*=xF-yH-zE},
\tag{1.4}
\]

where \(E=u\partial_v\), \(F=v\partial_u\), and
\(H=u\partial_u-v\partial_v\). All six quadratic coefficients
below are literal coefficients of this one matrix.

## 2. The full body input

Fix a physical channel \((a,b)\), write \(b=2c\ge4\) and
\(s=r-a-b\ge0\), and suppress only its fixed determinant twist.
Its entire multiplicity module is

\[
M=M_{s,2c}
=\operatorname{coker}\!\left[
S(-s-1)\otimes\operatorname{Sym}^{2s+2c+2}H
\longrightarrow S\otimes\operatorname{Sym}^{2c}H\right].
\tag{2.1}
\]

The critical source and target degrees are

\[
d=s+c-1,\qquad d+2=s+c+1.
\tag{2.2}
\]

The first relation is the complete Cartan orbit

\[
(x+2ty+t^2z)^{s+1}(e+tf)^{2c}
=\sum_{j=0}^{2s+2c+2}t^jR_j,
\tag{2.3}
\]

and the first syzygy occurs at degree \(s+2c+2\). Thus none of
the relations used at (2.2) is omitted or replaced by a scalar quotient.

Let \(B\) be the upper triangular body Borel, with
\(E_Bx=0\), \(E_By=x\), \(E_Bz=2y\), and \(E_Bf=e\).
The [body theorem](higher-label-shadow.md) proves the following exact
dichotomy:

\[
\begin{gathered}
0\ne\mathcal S\subset M_d,\quad
B\mathcal S=\mathcal S,\quad \dim S_2\mathcal S\le5
\\[2pt]
\Longrightarrow\quad
\boxed{\mathcal S\subset\operatorname{Ann}_xM_d
\quad\text{or}\quad
\mathcal S=\mathbb C\gamma,
\quad E_B\gamma=0,
\quad\operatorname{Ann}(\gamma)_2=\mathbb Cx^2.}
\tag{2.4}
\end{gathered}
\]

The first alternative includes all dimensions and all individual
rank-three body coefficients. Such coefficients do exist; they have
not been excluded by a false body rank-five floor. The second
alternative has individual quadratic rank exactly five.

Two checks clarify why (2.4) applies to the full quotient. The
invariant quadratic \(\Delta=xz-y^2\) is an isomorphism
\(M_d\to M_{d+2}\). Modulo \(\Delta\), set
\(x=u^2,y=uv,z=v^2\). If \(A=2s+2\) and \(B_0=2c+A\),
the actual relation map becomes, up to a nonzero normalization,

\[
\begin{aligned}
\operatorname{Sym}^{2c}(u,v)\otimes
\operatorname{Sym}^{B_0}(e,f)
&\longrightarrow
\operatorname{Sym}^{B_0}(u,v)\otimes
\operatorname{Sym}^{2c}(e,f),\\
p\otimes f&\longmapsto p(u\partial_e+v\partial_f)^A f.
\end{aligned}
\tag{2.5}
\]

The transfer operators \(u\partial_e+v\partial_f\) and
\(e\partial_u+f\partial_v\), with Cartan operator the difference
of the two degrees, form an \(\mathfrak{sl}_2\). Formula (2.5)
is its raising power from weight \(-A\) to \(+A\) in a fixed
total-degree polynomial representation, hence an isomorphism. In the
basis \(\binom{B_0}{j}e^{B_0-j}f^j\), the raising power is
\(B_0!/(2c)!\) times the actual column \(R_j\) on the conic.
This checks the normalization as well as nonvanishing. The complete
source and target have equal dimensions, so the quotient computation
proves the claimed \(\Delta\)-isomorphism.

The other useful check is the middle-degree floor

\[
0\ne\delta\in M_{s+c}\quad\Longrightarrow\quad
\dim S_2\delta\ge3.
\tag{2.6}
\]

To see this, a projective Borel degeneration of any counterexample
would produce a highest \(\delta\). If \(x^2\delta\ne0\),
the four successive raising images of \(z^2\delta\) give five
distinct nonzero weights. If \(x^2\delta=0\) but
\(xy\delta\ne0\), three successive raising images give four.
In the remaining case \(x\delta\in\operatorname{Ann}_x\)
is killed by \(y\); the full free window below makes this
impossible unless \(x\delta=0\). The same free window then
gives three independent binary quadratic outputs of \(\delta\).
All relevant degrees end at \(s+c+2\le s+2c\).

Consequently, if a coefficient space of shadow at most five meets
\(\operatorname{Ann}_xM_d\) nontrivially, it is wholly contained
there. Indeed \(x\) on its quadratic target has a kernel of
dimension at least three, supplied by the null-annihilated vector.
If some \(x\beta\ne0\), its image has dimension at least three
by (2.6), contradicting the target bound five. This argument does
not require the coefficient space itself to be Borel-stable.

## 3. One actual constant-corank net and the whole null window

The invariant symmetric form on \(\operatorname{Sym}^{2h}\mathbb C^2\)
makes \(E,F,H\) skew-adjoint. Thus (1.4), after this fixed
identification \(U\simeq U^*\), is an actual alternating net.
The diagonal auxiliary and body \(\operatorname{SL}_2\) fixes
it. For example, the body raising action is \(-xH-2yE\),
which cancels the auxiliary commutator
\(x[E,F]-y[E,H]=xH+2yE\).

Every nonzero element of this coefficient net has corank exactly one.
A nonzero \(\mathfrak{sl}_2\) element is either conjugate to a
nonzero multiple of \(H\), whose even symmetric power has one
zero weight, or conjugate to a nonzero multiple of \(E\), whose
even symmetric power has one Jordan chain. In either case its rank
is \(2h\). This applies to every projective coefficient point
of the same fixed net.

For completeness, the inherited
[full null-annihilator theorem](../../20261028-pfaffian-four-shadow/work/quadratic-shadow-four.md)
identifies the complete module \(N=\operatorname{Ann}_xM\),
not a chosen submodule, as

\[
\boxed{
N_{s+t}=\bigoplus_{j=0}^s\mathbb C[y,z]_t v_j,
\qquad v_j=[R_j/x],\qquad0\le t\le2c.}
\tag{3.1}
\]

Division by \(x\) in (3.1) is polynomial division in the free
presentation before passage to the quotient. It does not invert a
body wedge operator. The columns \(R_0,\ldots,R_s\) are exactly
the columns vanishing modulo \(x\). The specialized remaining
Cartan matrix has no polynomial syzygy of coefficient degree at most
\(2c\), as the directional-derivative kernel is divisible by a
binary form to power \(2c+1\). The first full syzygy shift
\(s+2c+2\) then gives the generation and independence in (3.1).

Multiplication by \(y,z\) in (3.1) is literal polynomial
multiplication whenever both degrees lie in its window. In particular,
the source \(d=s+c-1\) and target \(d+2=s+c+1\) do.
Hence an arbitrary complete source
\(a\in\Lambda^2U\otimes N_d\) has a unique expansion

\[
a=\sum_{j=0}^s A_j(y,z)v_j,
\qquad A_j\in\Lambda^2U\otimes\mathbb C[y,z]_{c-1}.
\tag{3.2}
\]

All \(x\)-terms kill it, and the exact raw equation is equivalent
to the independent polynomial identities

\[
\bigl(\Lambda^2(-yH-zE)\bigr)A_j(y,z)=0
\qquad(0\le j\le s).
\tag{3.3}
\]

The [binary compound gap](../../20261028-pfaffian-pencil-closure/work/binary-compound-gap.md)
for a constant-corank-one pencil on dimension \(2h+1\) gives

\[
\ker\Lambda^2(-yH-zE)
\cong\mathcal O(1-h)^h\oplus\mathcal O(-h)^h
\quad\text{on }\mathbb P^1.
\tag{3.4}
\]

Here the kernel bundle is measured before twisting by the polynomial
degree of the source. For this particular pencil one can check its
kernel line directly: the vector
\(u^h(2yv-zu)^h\) spans the kernel of \(yH+zE\).
Its nonzero coefficients are a complete degree-\(h\) Veronese
system. Thus the kernel line is \(\mathcal O(-h)\), its
quotient splits as \(\mathcal O(1)^h\oplus\mathcal O^h\),
and wedging the line with the quotient gives (3.4).

The physical bound \(2c\le h+1\) implies

\[
c-1\le\frac{h-1}{2}<h-1.
\tag{3.5}
\]

Consequently (3.4) has no nonzero section after twisting by
\(c-1\), and every \(A_j\) in (3.3) is zero. We have proved
injection on the **entire** \(\Lambda^2U\otimes N_d\) for
the same fixed witness, with arbitrary coefficient rank.

## 4. The remaining highest line and the actual compound coefficients

Suppose now \(\gamma\in M_d\) is body-highest and
\(\operatorname{Ann}(\gamma)_2=\mathbb Cx^2\). Write
\(A=\Lambda^2U\). The complete coefficient table of (1.4) is

| Body monomial | Actual auxiliary operator on \(A\) |
| --- | --- |
| \(x^2\) | \(F_1F_2\) |
| \(xy\) | \(-(F_1H_2+H_1F_2)\) |
| \(xz\) | \(-(F_1E_2+E_1F_2)\) |
| \(y^2\) | \(H_1H_2\) |
| \(yz\) | \(H_1E_2+E_1H_2\) |
| \(z^2\) | \(E_1E_2\) |

The other five body outputs are independent. Therefore any actual
kernel tensor \(P\otimes\gamma\) satisfies, in particular,

\[
E_1E_2P=0,\qquad H_1H_2P=0.
\tag{4.1}
\]

The full restricted raw kernel is Borel-stable. If nonzero, it has
an auxiliary highest vector \(P\), since the body line is already
highest. This is the only situation in which (4.1) is used; no zero
common-kernel assertion for arbitrary auxiliary tensors is made.

Put \(n=2h\). The multiplicity-free decomposition of
\(\Lambda^2\operatorname{Sym}^{n}\mathbb C^2\) has highest
vectors

\[
w_k=(u_1v_2-v_1u_2)^k(u_1u_2)^{n-k},
\qquad k=1,3,\ldots,n-1.
\tag{4.2}
\]

Each weight space of auxiliary highest vectors is one-dimensional.
Direct differentiation gives \(E_1E_2w_1=0\), and, for \(k\ge3\),

\[
E_1E_2w_k
=-k(k-1)(u_1v_2-v_1u_2)^{k-2}
(u_1u_2)^{n-k+2}.
\tag{4.3}
\]

Thus (4.1) first forces \(k=1\). On that vector,

\[
\boxed{H_1H_2w_1=n(n-2)w_1=4h(h-1)w_1\ne0.}
\tag{4.4}
\]

This contradiction excludes the second alternative of (2.4).

## 5. Projective incidence includes every coefficient-rank drop

For one complete block define

\[
\Phi_a:S_2\otimes A^*\longrightarrow M_{d+2},
\qquad Q\otimes\lambda\longmapsto
Q(\lambda\otimes1)a.
\tag{5.1}
\]

Its rank is exactly \(\dim S_2\mathcal S(a)\). Its matrix
entries are linear in the full tensor \(a\). Thus

\[
\mathcal X_*=\{[a]\in\mathbb P(A\otimes M_d):
K_{\Omega_*}a=0,\quad\operatorname{rank}\Phi_a\le5\}
\tag{5.2}
\]

is a closed projective diagonal-Borel-stable locus, including all
coefficient-rank degenerations. If nonempty it has a Borel-fixed
point. Equivalently, take the highest nonzero coefficient of the
unipotent orbit polynomial, then a torus-weight limit; closedness
keeps both limits in (5.2).

For a fixed tensor line \([a]\), its full coefficient space is
body-Borel-stable: the invertible auxiliary action merely changes
the auxiliary functionals whose contractions define that space.
Apply (2.4). The null-annihilator alternative is excluded by §3,
and the highest-line alternative by §4. Hence

\[
\boxed{\mathcal X_*=\varnothing.}
\tag{5.3}
\]

To vary the matrix, impose the same two conditions in the product
of the affine space of framed actual ternary nets with the projective
source. The zero equation is polynomial in the actual matrix entries
and the source; the shadow condition is determinantal. Projection
from the projective source is proper, so the bad-net image is closed.
By (5.3), its complement is nonempty and contains \(\Omega_*\).
There are finitely many physical higher-label blocks for fixed
\(h\). Their opens have a common intersection containing this
same witness.

## 6. Projection from an arbitrary complete raw source

The actual body decomposition is

\[
\Lambda^{2r-2}Z
=\bigoplus_{\substack{a+b\le r\\b\text{ even}}}
V_{\operatorname{Sp}(E)}(2^a,1^b)\otimes M_{s,b}[d],
\tag{6.1}
\]

with the full corresponding target decomposition. The three body
forms, and hence every actual compound coefficient, commute with
the symplectic factor. Project \(a\) to one \(b\ge4\) block
and apply an arbitrary linear functional to its entire symplectic
factor. This produces a tensor \(a'\in A\otimes M_d\) still
satisfying the actual raw equation for the same \(\Omega\).
Furthermore

\[
S_2\mathcal S(a')\text{ is a linear image of }
S_2\mathcal S(a),\qquad \sigma_2(a')\le5.
\tag{6.2}
\]

On the simultaneous open from §5, every such \(a'\) is zero.
All functionals separate the symplectic factor, so the entire block
projection vanishes. Repeating over all higher labels proves (1.3).
This argument retains mixtures of body labels and does not require
the projected coefficient spaces to have fixed dimension.

## 7. Scope

The conclusion concerns the ordinary actual second compound on the
non-spectator raw body in (1.1). It supplies the higher-label part of
the five-shadow exclusion and may be intersected with independently
proved opens for the scalar and \(b=2\) channels. The special
witness here need not witness those other opens.

No full-block injectivity is claimed. Sources of quadratic shadow at
least six remain outside this argument. The eta coefficient-span
evaluation, full incoming image, primitive corrections, spectator
term, higher corrected differential and eventual first-wall kernel
equality remain separate obligations. A raw body-channel projection
has not been passed through eta cohomology.
