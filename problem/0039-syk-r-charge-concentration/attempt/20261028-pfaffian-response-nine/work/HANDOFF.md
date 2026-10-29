# Handoff: first-interior and response-nine are closed

Date: 2026-10-28. Start with [ATTEMPT.md](../ATTEMPT.md) and
[RESULT.md](../output/RESULT.md). The complete second compound, the
first-wall kernel equality, and all-$N$ generic RC remain open.

## 1. Closed branches that should not be restarted

For every odd $q\ge9$, on a common nonempty actual-net open:

1. The whole scalar first-interior isotypic channel
   $V_{\operatorname{Sp}(E)}(2^{r-2})\otimes S_1$ is absent from the raw
   second-compound kernel. This covers all coefficient ranks and all
   projections from mixed sources.
2. The entire coefficient-rank-two stratum with $c(K)=9$ is absent.
3. Every genuine rank-two raw source has both
   $\dim S_1\mathcal S\ge4$ and $\dim S_2\mathcal S\ge4$.
4. All wholly decomposable auxiliary pencils remain excluded by the
   preceding attempt.

The new proof chain is:

- Individual positive-ideal quadratic-rank-three coefficients are
  either scalar, or exclusively positive-second-label with a unique
  singular annihilator $L$ and quadratic annihilator $L S_1$.
- A plane with fixed joint quadratic target of dimension three is
  exactly $v\otimes\Pi$ in one fixed scalar first-interior copy.
  The non-scalar alternative is excluded by degree $-3$ of the actual
  action kernel bundle versus the even degree of a map to the body
  conic.
- The complete first-interior operator has an actual spin-net
  determinant witness for all $h\ge4$. Its exceptional isotropic
  kernel for odd $h$ is removed by allowed anisotropy. Quadrupole
  arithmetic resonances are handled by an exact second-order
  coefficient, including every resonant $h$.
- Therefore a rank-two source cannot have joint quadratic shadow
  three. The actual response inclusion has twelve-dimensional domain,
  giving $c(K)\le8$.

See [first-interior-compound.md](first-interior-compound.md),
[quadratic-net-reduction.md](quadratic-net-reduction.md), and
[rank-nine-body.md](rank-nine-body.md).

This supersedes the previous handoff's first-interior and $c(K)=9$
stopping boundaries. The corresponding body planes themselves are
real; their removal uses the actual compound, not a stronger
body-growth assertion.

## 2. Precise remaining rank-two constraints

Retain the same actual definitions
$C_K:K\otimes S_2^*\to\Lambda^2U^*$ and $c(K)=\operatorname{rank}C_K$.
Every surviving rank-two raw source must satisfy

\[
\boxed{
w(A)\ge4\quad(A\ne0),\qquad
c(K)\le8,\qquad
c(K)\le3+\min_{0\ne A\in K}w(A).
}
\tag{2.1}
\]

Its body coefficient plane lies in
$S_1\Lambda^{q-3}Z$, has zero projection to the full first-interior
channel, and has both first and second shadows at least four.
Most importantly, it still satisfies the literal correlated inclusion

\[
D_a=\operatorname{im}m_{\mathcal S}^*\subset\ker C_K.
\tag{2.2}
\]

If $c(K)=8$, (2.2) now forces joint quadratic shadow exactly four.
That is a natural next body classification problem. Individual
rank-four coefficient bounds alone will not classify the common
target of a plane. The preceding fixed-target graph and bundle
arguments are possible tools, but their hypotheses must be proved
again for this new dimension.

For a pencil containing a four-response member, retain the stronger
$c(K)\le7$. The old genuine family with $8\le c(K)\le9$ still shows
that a universal auxiliary inequality $c(K)\ge10$ for nondecomposable
pencils is false. That family has no raw source; its small auxiliary
response is not an RC counterexample.

## 3. Larger tangent and secant families are now closed

For every odd $q\ge11$, let $K=\langle A_0,B\rangle$ with
$A_0\wedge B=0$. There is no rank-two raw source if either:

- $A_0=u\wedge v$, where $u=P(t)$ and $v$ is a nonzero Pfaffian
  tangent lift at $t$;
- $A_0=P(t_1)\wedge P(t_2)$ for distinct coefficient points and
  $\Omega(x)(P(t_1),P(t_2))\not\equiv0$.

The equation $A_0\wedge B=0$ allows the full family
$B=u\wedge a+v\wedge b$, without constraining $b$ to the tangent
three-plane. See [decomposable-member.md](decomposable-member.md).

The proof preserves the actual skew restrictions and uses a projected
coefficient-support lemma to force a marked $3\to5$ compression.
For odd $q\ge13$ the incidence count is positive. At $q=11$ the
zero-codimension strata are treated by irreducibility and genuine skew
witnesses whose projected quadratic minors define three reduced
noncollinear points. The entire positive body ideal has zero
annihilator for such a three-point ideal. Thus the sources lie in a
proper closed subset of each borderline incidence.

Do not infer that all pencils containing a decomposable member have
been closed. The condition $A_0\wedge B=0$ is essential to this
argument, and the Pfaffian tangent or specified secant position is
also essential.

### Focused remaining zero-pairing secant obstruction

For $u=P(t_1)$, $v=P(t_2)$ with identically zero scalar pairing, put
$H_u=\langle\Omega_i u\rangle$. At the second coefficient point,

\[
H_u\subset\operatorname{im}\Omega(t_2),\qquad
\dim\Omega(t_2)^{-1}(H_u)=3.
\tag{3.1}
\]

This three-space contains $\langle u,v\rangle$. In the nonzero-pairing
case the preimage is only that two-space, which ensures the crucial
projected coefficient $e$ is nonzero. In the zero-pairing case a
second-member vector $b$ in the extra direction of (3.1) can make
$e=0$. The present support lemma then does not apply.

This is a precise remaining family, not evidence that it contains a
raw source. One route is to study the true body relation of that
$e=0$ projected pencil. If $b$ lies outside (3.1), the support-lemma
reduction still works, but the marked secant incidence has to be
recounted with the zero-pairing condition retained.

Other unresolved auxiliary families include $A_0\wedge B\ne0$ even
when $A_0$ is a tangent or secant bivector, and pencils with no
decomposable member.

## 4. Exact body tools now available

For three independent quadrics with no common factor, the number of
linear syzygies determines the complete relevant alternatives:
noncollinear length three; length two with equality of saturated
ideals in degrees at least three; one reduced point with the same
tail equality; or an Artin complete intersection with Hilbert
function $(1,3,3,1)$. The complete actual module is level, so a
submodule ending below the true socle must vanish. This justifies
passing from the saturated tail to the actual low-degree
annihilator in the cases explicitly proved.

If $I_{\Gamma,2}$ for a noncollinear length-three scheme kills a
nonzero positive-ideal coefficient, then

\[
\beta=v\otimes L^{s-1}
\]

in one scalar depth $s\ge2$, with $L$ null. In coordinates
$Q=XZ-Y^2$ and inverse form $X^{s-1}Q$,

\[
I_{\Gamma,2}=\langle z^2,yz,2xz+s y^2\rangle.
\tag{4.1}
\]

Thus $\Gamma$ must be a curvilinear triple point supported on the
fixed body conic. Different depths give different ideals (4.1).
This may restrict an actual auxiliary projection far more strongly
than merely counting three quadrics. Three distinct reduced
noncollinear points kill no positive-ideal coefficient at all.

The prior
[binary compound gap](../../20261028-pfaffian-pencil-closure/work/binary-compound-gap.md)
and
[full two-form Koszul module](../../20261028-pfaffian-pencil-closure/work/two-form-koszul.md)
remain available. The former applies when an exact polynomial model
has been proved through the needed body degree. The latter has
nonzero middle homology; it cannot be replaced by a formally exact
cochain complex.

## 5. Eta, the full compound, and the first wall

The inherited $k=1$ injection already holds for odd $q\ge7$, body
degrees at most $q$. The full cubic target primitive and actual
rank-one raw-source exclusions hold for odd $q\ge9$. Their ranges
have not changed.

Full $\eta$ does not preserve the symplectic body-type decomposition.
When a compound image is an $\eta$-boundary, use the full
cubic-primitive theorem and inherited spectator reduction before
applying the new raw-kernel results. Do not call Theorem A a
blockwise $\eta$-cohomology decomposition.

Rank-two sources with the remaining auxiliary geometries and all
coefficient ranks at least three still require an actual
coefficient-span incidence estimate. Retain
$\dim(\mathcal S\wedge\Lambda^4W)$, the spectator, the exact
fourth/third shadow budget, all incoming images, and all same-net
relations. A smaller auxiliary parameter space alone is not the
actual Grassmann image of coefficient spans.

After the complete second compound is proved, advance the saved
[corrected-differential bridge](../../20261028-actual-pfaffian-eta-compound/work/transfer-and-filtration.md).
All required actual compounds being simultaneously injective is a
sufficient condition via scalar dilation. A single compound's
injection yields only its exact Schur residual, with low images and
primitive repairs retained. Neither the higher compound conditions
nor vanishing of that full corrected residual have been established
here. No larger-$N$ induction can yet use the first wall as a proved
premise.
