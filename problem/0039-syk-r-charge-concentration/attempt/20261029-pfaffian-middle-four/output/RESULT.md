# Result: shadow four is closed, and four actual responses are classified

Date: 2026-10-29.

The new results are uniform in \(q\). For every odd \(q\ge9\), the
actual second-compound raw kernel has no nonzero source whose full
coefficient space has joint quadratic body shadow at most four,
at any coefficient rank. For every odd \(q\ge11\), the auxiliary
bivectors with exactly four actual responses are precisely the
Pfaffian secant and tangent bivectors, and their response space is
the full quadratic ideal of the corresponding length-two scheme.

The complete second compound on eta cohomology, the first-wall
kernel equality, and the all-\(q,N\) generic RC proposition remain
unproved.

## 1. Goal and the previous boundary

The priority target remains

\[
\ker\!\left(C\wedge:\Lambda^{q+1}V\to\Lambda^{2q+1}V\right)
=C\wedge V,\qquad
q\ge11\text{ odd},\quad \dim V=3q+3,
\]

for generic \(C\in\Lambda^qV\). The original all-odd-\(q\), all-\(N\)
generic charge-concentration statement is unchanged.

Write \(q=2h+1\), \(r=h+1\), \(Z=E_{2r}\otimes H_2\), and keep
the spectator \(W=Z\oplus\mathbb C\zeta\). The actual ternary
matrix is \(\Omega=x\Omega_1+y\Omega_2+z\Omega_3\), and
\(S=\mathbb C[x,y,z]\) acts through the fixed body forms. After
the inherited spectator reduction, the full raw source is

\[
X_\Omega=
\ker\!\left[
\Lambda^2\Omega:\Lambda^2U\otimes\Lambda^{2r-2}Z
\to\Lambda^2U^*\otimes\Lambda^{2r+2}Z
\right].
\tag{1.1}
\]

The preceding attempt had closed response-nine and response-eight
rank-two sources, giving \(c(K)\le7\). Its remaining joint-shadow-four
branch lay entirely in \(b=2\) and contained a rank-three coefficient
with an actual four-response complementary bivector. That branch
is now closed. The middle obstruction exposed there is also
classified, including its genuine exceptions.

## 2. Complete second-label-two plane theorem

For depth \(s\ge1\), the critical space of the full \(b=2\)
module is \(M^{(s)}_s=S_s\otimes\operatorname{Sym}^2H\).
Its first relation occurs at degree \(s+1\), with complete orbit

\[
(x+2ty+t^2z)^{s+1}(e+tf)^2.
\]

**Theorem A.** Every two-plane \(\Pi\) in the sum of these
critical spaces, with arbitrary depths and full symplectic
multiplicity spaces, satisfies

\[
\boxed{\dim(S_2\Pi)\ge5.}
\tag{2.1}
\]

This is a theorem about the actual body modules. It does not
assume an auxiliary net or a general placement of body relations.

The earlier nonreduced four-point criterion gives a unique actual
coefficient line over each of its two coprime annihilator orbits.
Reconstructing that coefficient line, rather than retaining only
the annihilator, gives equivariant morphisms with exact pullbacks

\[
\mathcal O_{\mathbb P^2}(s+1),\qquad
\mathcal O_{\mathbb P^1\times\mathbb P^1}(2s+1,1).
\tag{2.2}
\]

The first surface contains no coefficient projective line. On
the second, a line must keep its first root fixed, and is exactly
an actual translate of

\[
\alpha_s=x^s e^2,\qquad
\gamma_s=2s x^{s-1}y e^2+3x^s ef.
\tag{2.3}
\]

Every nonzero member except \(\alpha_s\) has individual quadratic
rank four, while \(\alpha_s\) has rank three. The full relation
calculation proves that their joint image has exactly five
independent vectors. No fourth-dimensional target results from
this rank drop. An all-rank-three plane has a common singular
annihilator and, by the full free window, joint image dimension
six.

The mixed-depth and multiplicity statement follows by projection:
a nonzero projection of a hypothetical plane with shadow at most
four cannot have source rank one, since its image and the kernel
coefficient would each contribute at least three independent
target directions. It would therefore give a forbidden plane in
one complete module.

Full proof:
[four-shadow-pencils.md](../work/four-shadow-pencils.md).

## 3. The whole low-shadow actual raw source is excluded

**Theorem B.** For every odd \(q\ge9\), on one nonempty generic
actual-net open, every nonzero \(a\in X_\Omega\) satisfies

\[
\boxed{\dim(S_2\mathcal S_a)\ge5.}
\tag{3.1}
\]

Here \(\mathcal S_a\) is its complete coefficient space, of
arbitrary rank.

The proof first uses the preceding all-rank higher-label theorem
to remove every \(b\ge4\) projection under shadow at most four.
For each remaining body type and symplectic functional, a
nonzero projected raw source cannot have rank one, by the
inherited actual rank-one theorem. A projected source of rank at
least two contradicts the new \(b=2\) plane theorem or the
preceding scalar-plane theorem. Low scalar depths are already
removed by the complete bare and first-interior compound
injections. Thus every projection vanishes.

This changes the universal raw quadratic-shadow floor from four
to five, without asserting complete raw injection. In particular,
canonical and other higher-shadow sources have not been removed.

There is also a stronger coefficient-line consequence. Every
nonzero rank-two raw projection into a single \(b=2\) module has
general coefficient of individual quadratic rank at least five.
The only candidate line of generic rank four is (2.3). Its two
independent outputs \(z^2\alpha_s,z^2\gamma_s\) force

\[
(\Lambda^2\Omega_z)A=(\Lambda^2\Omega_z)B=0,
\]

so both auxiliary members belong to \(P(z)\wedge U\). Their
whole Grassmann pencil is already excluded by the actual
previous theorem.

Full integration:
[low-shadow-integration.md](../work/low-shadow-integration.md).

## 4. Four actual responses are exactly Pfaffian secants and tangents

For a nonzero bivector \(B\), let \(W_B\subset S_2\) be the
span of the scalar coordinates of \(\Lambda^2\Omega(x)B\),
and write \(w(B)=\dim W_B\).

**Theorem C.** For every odd \(q\ge11\), on one nonempty
actual-net open,

\[
\boxed{
w(B)=4
\iff [B]\text{ is a Pfaffian secant or tangent bivector}.}
\tag{4.1}
\]

For the corresponding length-two coefficient scheme \(\Gamma\),

\[
\boxed{W_B=I_{\Gamma,2}.}
\tag{4.2}
\]

This covers all auxiliary ranks. Decomposability is a conclusion,
not an assumption.

The two-dimensional quadratic relation pencil \(W_B^\perp\)
either contains a square, which immediately gives
\(B\in P(t)\wedge U\), or belongs to one of four exhaustive
normal forms. Those four include both Jordan degenerations and
the identically singular pencil. Literal polarization equations
for the same \(\Omega\) force the support of \(B\), of even
dimension \(k\), to have simultaneous image dimension at most
\(k+1\).

For \(2\le k\le q-3\), the complete unmarked flag incidence
excludes this. If \(l=q-k-1\) and \(j\) is the intersection
dimension of the support and image-annihilator, its bad-net
codimension is at least

\[
kl-k-l-\frac{j(j+1)}2\ge3
\qquad(q\ge11\text{ odd}).
\tag{4.3}
\]

At \(k=q-1\), the four normal forms produce a common radical
spanned respectively by three Pfaffian points, a point and a
first jet together with another point, a curvilinear triple,
or the full infinitesimal tangent scheme. The original
length-three separation theorem guarantees three independent
vectors in every case. The same response equations force
their simultaneous image into a four-space, contradicting the
established no-\(3\to4\) theorem.

Thus a square relation must occur. For the resulting
decomposable bivector, a direct two-column minor calculation
shows that a support line through just one transverse Pfaffian
point cannot have four responses. The remaining cases are
precisely the secant and tangent, with (4.2).

Full proof:
[actual-four-response.md](../work/actual-four-response.md).

## 5. The exact middle four-quadric obstruction

The middle classification is independent of Theorem C and
explains why a body-only shortcut would fail. For \(M=M_{a,2}\)
and \(n=s+1\), let \(W\subset S_2\) have dimension four and
put \(R=S/(W)\). The actual middle annihilator is exactly

\[
\operatorname{Ann}_{M_n}(W)
\simeq
\ker\!\left[
R_n^*\otimes\operatorname{Sym}^2H^*
\xrightarrow{\ \mu_n\otimes\mathrm{multiply}\ }
\operatorname{Sym}^{2n+2}H^*
\right],
\tag{5.1}
\]

where \(\mu_n\) is the actual Cartan multiplication of binary
quadratics.

For \(s\ge2\), this annihilator is nonzero exactly when
\(W=I_{\Gamma,2}\) for one double point \(\Gamma\). It has
dimension one or two, determined by the common factor of the
binary quadratic at the point and its tangent direction.

For \(s=1\), let \(K=W^\perp\), and project its two ternary
quadrics to harmonic binary quartics \(f_0,f_1\). If \(K\)
contains the invariant quadratic, the middle annihilator has
dimension three; this is the inherited trace obstruction.
Otherwise

\[
\dim\operatorname{Ann}_{M_2}(W)
=\max\{0,\deg\gcd(f_0,f_1)-1\}.
\tag{5.2}
\]

There are genuine base-point-free, nontrace examples. A further
exact seven-parameter tensor normal form shows that such
examples can persist even after imposing the actual special
shape \(\phi=L\beta\). Therefore neither base-point-freeness
nor the trace theorem alone closes the four-space argument.

Theorem C now proves that these base-point-free examples cannot
be actual \(W_B\) for a generic net in the user range. For actual
four responses, the remaining middle obstruction is:

| Actual scheme | \(b=2\), \(s\ge2\) | \(b=2\), \(s=1\) |
| --- | --- | --- |
| Two reduced points | Zero | One dimension exactly when their two binary quadratics share a linear factor |
| Tangent double point | Dimension one or two, with exact tangent-direction syzygy retained | The same formula |

For all positive second labels \(b\ge4\), the middle
annihilator of an actual length-two response ideal is zero.
The complete presentation proves this by restriction to the
finite scheme and surjectivity already in coefficient degree
one. Full symplectic factors multiply these dimensions and
are never omitted.

Full classification:
[middle-four-annihilator.md](../work/middle-four-annihilator.md).
Actual integration and the higher-label extension:
[low-shadow-integration.md](../work/low-shadow-integration.md).

## 6. The precise remaining boundary

For a rank-two source
\(a=A\otimes\alpha+B\otimes\beta\), the same-matrix inclusion
is still

\[
D_a=\operatorname{im}m_{\mathcal S}^*\subset\ker C_K.
\]

If \(c(K)=7\), Theorem B makes it an equality of
five-dimensional spaces:

\[
\boxed{\dim S_2\mathcal S=5,\qquad D_a=\ker C_K.}
\tag{6.1}
\]

It yields the exact complementary-rank identity

\[
\boxed{w(B)=1+\dim S_2\alpha.}
\tag{6.2}
\]

A rank-three coefficient therefore has a Pfaffian secant or
tangent complementary member by Theorem C. The prior theorem
excludes this branch when \(A\wedge B=0\). The new results do
not establish that extra wedge equation, and do not exclude
the complete five-shadow response-seven stratum.

The lower-response strata, arbitrary higher coefficient ranks,
and the actual coefficient-span incidence remain. Eta still
imposes exactly the full spectator-sensitive rank

\[
\dim(\mathcal S\wedge\Lambda^4Z)
+\dim(\mathcal S\wedge\Lambda^3Z).
\]

The body quadratic-shadow improvement is not a replacement
for this exterior rank or a bound on the entire incidence
image.

The accepted \(k=1\) injection, full cubic-primitive elimination,
and rank-one exclusion keep their original ranges. The
Gaussian complex retains its complete incoming image,
eta boundaries, primitive corrections, and higher terms.
The conditional all-compound dilation bridge remains valid,
but its full compound hypotheses are not proved here. Larger
\(N\) induction cannot yet use the first wall.

All major new proof interfaces received analytical cross-review.
No finite physical-parameter rank test or independent-compound
model is used. See [source-audit.md](../source-audit.md) and
[HANDOFF.md](../work/HANDOFF.md).
