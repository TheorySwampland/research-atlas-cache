# Handoff: full four-shadow closure and the actual four-response locus

Date: 2026-10-29. Read [RESULT.md](../output/RESULT.md) and
[low-shadow-integration.md](low-shadow-integration.md).
The first-wall equality and full generic RC are still open.

## 1. Do not restart the old four-shadow residual

For every odd \(q\ge9\), every nonzero actual raw second-compound
source, of any coefficient rank, now satisfies

\[
\boxed{\dim S_2\mathcal S\ge5.}
\tag{1.1}
\]

This is stronger than the preceding rank-two response-eight
closure. It removes the entire old four-shadow branch; it
does not imply that the remaining raw kernel is zero.

The new full \(b=2\) plane theorem has no net hypothesis:
every coefficient two-plane in all depths \(s\ge1\), with
arbitrary full symplectic multiplicities, has quadratic
shadow at least five. The proof in
[four-shadow-pencils.md](four-shadow-pencils.md) reconstructs
actual coefficients over the two previously classified
four-point orbits.

The coefficient compactifications have exact line bundles

\[
\mathcal O_{\mathbb P^2}(s+1),\qquad
\mathcal O_{\mathbb P^1\times\mathbb P^1}(2s+1,1).
\]

The only generic-rank-four coefficient lines are the fixed-first-root
fibers of the second surface:

\[
\alpha_s=x^s e^2,\qquad
\gamma_s=2s x^{s-1}y e^2+3x^s ef.
\tag{1.2}
\]

Their joint quadratic shadow is **exactly five**. Complete
Cartan relations prove the fifth output is independent,
including at \(s=1\). All-rank-three planes instead have a
common null form and shadow six.

For an actual raw source on (1.2), the independent outputs
\(z^2\alpha_s,z^2\gamma_s\) force both auxiliary members into
\(P(z)\wedge U\). The saved whole Grassmann-pencil theorem
excludes it. Thus any nonzero rank-two raw projection onto
one \(b=2\) depth and symplectic functional has a general
coefficient of individual quadratic rank at least five,
without a joint-shadow hypothesis.

To pass from the body plane theorem to the all-rank statement
(1.1), use actual projected raw sources: rank-one projections
are already excluded; larger projections contain a plane.
The higher-label and low scalar projections are removed by
the preceding full theorems. Do not discard multiplicities
or project a full eta-boundary equation directly to body types.

## 2. The actual four-response auxiliary problem is fully classified

For every odd \(q\ge11\), on a single nonempty generic-net open,

\[
\boxed{
w(B)=4
\iff B\text{ is a Pfaffian secant or tangent bivector},\qquad
W_B=I_{\Gamma,2},\quad\operatorname{length}\Gamma=2.}
\tag{2.1}
\]

The proof is [actual-four-response.md](actual-four-response.md).
It does not assume \(B\) decomposable. Its new even-support
expansion theorem excludes \(k\to k+1\) for every even
\(2\le k\le q-3\), by a full flag count with codimension
at least three. At maximal rank, the four complete
relation-pencil normal forms force actual \(3\to4\)
compressions using Pfaffian point/jet spans.

All four length-three scheme types are required. The
original length-three separation theorem, equation (8) of
spin-net-higher-separation.md at reference commit
41e72e3ce8b1713e56ea117ba3e3da4ea839ecea, supplies them for
odd \(q\ge9\).

A final literal minor calculation excludes a single
transverse Pfaffian intersection. It proves the full ideal
identity in (2.1), including the tangent double-point ideal.
No square-free relation-pencil case remains.

The set of auxiliary four-response members is therefore
parametrized by length-two coefficient schemes. This alone
does not bound body coefficient fibers or the actual
eta coefficient-span image.

## 3. The exact response-seven starting point

For a rank-two source
\[
a=A\otimes\alpha+B\otimes\beta,\qquad
K=\langle A,B\rangle,\qquad\mathcal S=\langle\alpha,\beta\rangle,
\]
retain the exact correlated map
\[
D_a=\operatorname{im}m_{\mathcal S}^*\subset\ker C_K.
\]

Every source still has \(c(K)\le7\). The new floor gives

\[
\boxed{
c(K)=7\Longrightarrow
\dim S_2\mathcal S=5,\quad D_a=\ker C_K,\quad
w(B)=1+\dim S_2\alpha.}
\tag{3.1}
\]

The last identity uses the complementary actual member in
the same source basis. It holds after any source basis
change; it is not an independent pairing of body and
auxiliary ranks.

Hence a quadratic-rank-three coefficient has a four-response
complementary member, now classified by (2.1). The preceding
tangent/secant raw-source exclusion applies **if**
\(A\wedge B=0\). Neither the response bound nor (2.1) has
proved that wedge condition in general. The branch
\(A\wedge B\ne0\) remains.

If the source has a nonzero \(b=2\) projection, the
projection statement in Section 1 implies its general
coefficient has rank five. Thus the general full coefficient
has rank five and the general auxiliary member has six
responses. Other body types can occur in a five-shadow
source; their deletion under the old four-shadow hypothesis
does not transfer to this new stratum.

For \(c(K)\le6\), \(\ker C_K\) is larger, and only the original
inclusion is known. Do not use equality or the exact rank
identity (3.1) there.

## 4. Reusable middle-four classification

The entire middle obstruction on \(b=2\) is
[middle-four-annihilator.md](middle-four-annihilator.md).
For arbitrary \(W\subset S_2\) of dimension four:

- At depth \(s\ge2\), its middle annihilator is nonzero
  exactly when \(W\) is the quadratic ideal of a double point.
- At \(s=1\), after removing the invariant trace branch,
  the two harmonic quartics must have common divisor
  degree two or three; the annihilator dimension is that
  degree minus one.
- Genuine base-point-free nontrace examples exist, even
  when the middle source is \(L\beta\). They disprove a
  body-only four-space vanishing assertion. They are now
  excluded as actual \(W_B\) by (2.1), not by pretending
  the body examples vanish.
- At \(s=1\), a nonzero actual middle source \(L\beta\)
  killed by \(W_B\) necessarily has \(L^2\in W_B\).
  The proof retains the exact seven-parameter tensor and
  its nonzero cubic minor.

For an actual \(W_B=I_{\Gamma,2}\), this becomes:

1. A reduced secant gives zero \(b=2\) middle annihilator
   at \(s\ge2\); at \(s=1\) it gives a one-dimensional
   exception exactly when its two binary quadratics share
   a linear factor.
2. A tangent double point \(p_0+\epsilon p_1\) gives the
   exact syzygy
   \[
   p_0g_0+p_1g_1=0,\qquad
   \dim=1+\deg\gcd(p_0,p_1)\in\{1,2\}
   \]
   in every depth \(s\ge1\).
3. Every positive label \(b\ge4\) has zero middle annihilator
   for a length-two response ideal. The proof is Proposition
   6.1 of [the integration note](low-shadow-integration.md);
   coefficient degree one has a surjective evaluation map,
   which is sufficient. It is not identified with a
   two-dimensional section space as an equality.

These are exact actual-module statements. Restore the full
symplectic factor when using their dimensions.

## 5. Suggested next research

The focused remaining target is the five-shadow
response-seven stratum with the exact equality (3.1).
Possible entry points are:

- Use the classified secant/tangent complementary member
  when a rank-three coefficient occurs, retaining
  \(A\wedge B\ne0\) rather than silently reducing to the
  already closed wedge branch.
- Classify the actual coefficient planes with a fixed
  five-dimensional quadratic target, including general
  individual rank five. The rank-at-most-four \(b=2\)
  coefficient lines are now completely handled.
- Retain the actual middle tangent syzygy and the exceptional
  depth-one reduced-secant case. They are genuine obstructions,
  with a definite geometric interface.
- For lower responses and higher coefficient ranks, combine
  the new all-rank floor with the literal coefficient-span
  incidence. An auxiliary parameter count is insufficient.

These are directions, not asserted further theorems. No
uniform closure of all five-shadow planes or of the full
coefficient-rank-two source has been obtained.

## 6. Original eta and corrected-differential obligations

The inherited actual \(k=1\) injection has range odd \(q\ge7\),
body degrees at most \(q\). Full cubic target primitive
elimination and rank-one source exclusion have range odd
\(q\ge9\). The common-annihilator theorem covers all required
compounds \(1\le k\le h\), with spectator and arbitrary
coefficient ranks, only on that specified source subspace.

The eta evaluation rank remains the complete
\[
\dim(\mathcal S\wedge\Lambda^4Z)
+\dim(\mathcal S\wedge\Lambda^3Z).
\]
The full actual span-image strata still require dimension
bounds. Full eta does not preserve the body decomposition.

The saved
[transfer-and-filtration bridge](../../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md)
retains incoming image, eta boundaries, all primitive repairs,
the actual lower-compound target image, and the higher
corrected differential. Simultaneous complete compound
injections imply the first wall by scalar dilation; this
continuation has not supplied them. Completing only the
second compound would still leave the exact higher Schur
residual.

Do not use first-wall vanishing as an induction premise for
larger \(N\). No finite physical-parameter rank test, auxiliary
rectangle, special-family failure, or single partial compound
theorem establishes generic RC.
