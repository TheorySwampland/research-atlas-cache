# A uniform bound for the isolated first-image cohomology defect

Date: 2026-10-30 UTC. Continuation of the actual minimum-selector attempt through `08e391ee27eafd8b429f3419099c33a79a4f1fee`. This note concerns only the conditional finite-curvilinear branch; it proves a new uniform bound for its isolated cohomology defect, not vanishing or source-volume descent.

## 1. Exact inherited hypotheses

Use the notation and full hypotheses of `curvilinear-small-image.md`. In particular, the actual complete base ideal of the integral nef-big selector is finite curvilinear, and the full CY ample model is
\[
f:X\longrightarrow T,\qquad H=f^*A.
\]
The ordinary base blowup and its moving system are
\[
\beta:\mathcal X=\operatorname{Bl}_{\mathfrak b_A}T\longrightarrow T,
\qquad L=\beta^*A-E,
\qquad K_{\mathcal X}=2E.
\tag{1.1}
\]
Here \(\mathcal X\) is normal Gorenstein canonical. Its complete first-image morphism
\[
b:\mathcal X\longrightarrow Y,
\qquad L=b^*B
\tag{1.2}
\]
is small by actual section atomicity. Let \(\Sigma\subset Y\) be its finite non-isomorphism locus. Let
\[
q:Z\longrightarrow\mathcal X,\qquad M=q^*L,
\qquad F=q^*E,
\qquad K_Z=2F
\tag{1.3}
\]
be the previously chosen crepant point principalization. Thus \(g=bq\), \(M=g^*B\), and
\[
d=M^3,\qquad \Delta=V-d=\sum_{p=1}^{s}k_p.
\tag{1.4}
\]
The scheme-theoretic exceptional components are disjoint effective Cartier divisors
\[
E=\sum_{p=1}^{s}E_p,
\qquad E_p=k_pP_p\text{ as Weil divisors},
\qquad P_p\simeq\mathbf P^2.
\tag{1.5}
\]
The complete first map embeds each \(P_p\) as a linear plane in \(\mathbf P^{r-1}\), and
\[
L|_{P_p}=\mathcal O_{\mathbf P^2}(1),
\qquad \mathcal O_{\mathcal X}(E_p)|_{P_p}
=\mathcal O_{\mathbf P^2}(-1).
\tag{1.6}
\]
The multiplicity \(k_p\) in (1.5) must be retained: the reduced plane need not be Cartier.

The earlier cohomology calculation gives
\[
0\le h^1(Z,nM)\le n^2\Delta\quad(n\ge1),
\tag{1.7}
\]
and, for the finite sheaf
\[
\mathcal R=R^1g_*\mathcal O_Z\simeq R^1b_*\mathcal O_{\mathcal X},
\qquad\lambda=\operatorname{length}\mathcal R,
\]
it gives
\[
h^1(Z,nM)=\lambda\quad(n\gg0),\qquad
\lambda=h^2(Y,\mathcal O_Y).
\tag{1.8}
\]
No uniform stabilization degree was previously obtained.

The passage from \(\delta_2=0\) to the raw curvilinear ideal retains the independently audited free-double / internal Du Val dependency. Once (1.1)–(1.8) are assumed, the arguments below require no new Du Val input and no use of the \(V^{3/4}\) estimate.

## 2. A nef surface divisor obtained from the actual exceptional planes

Choose a general smooth \(S\in|M|\) whose image hyperplane in \(Y\) avoids \(\Sigma\). We impose the finitely many additional generality conditions justified below. Set
\[
\ell=M|_S,\qquad J_p=q^*E_p|_S,
\qquad J=\sum_pJ_p=F|_S.
\tag{2.1}
\]
Then \(\ell\) is generated, nef and big, and adjunction gives
\[
K_S=\ell+2J.
\tag{2.2}
\]

### Lemma 2.1

For every base point \(p\),
\[
\boxed{k_p\ell-J_p\text{ is nef on }S.}
\tag{2.3}
\]
Consequently
\[
\boxed{D:=\Delta\ell-J\text{ is nef}.}
\tag{2.4}
\]

**Proof.** First control the finite normalization map to the raw projective image. Write
\[
\nu:Y\longrightarrow W\subset\mathbf P^{r-1},
\qquad\Lambda_p=\nu(b(P_p))\simeq\mathbf P^2.
\]
Every divisorial component of \(\nu^{-1}(\Lambda_p)\) has strict transform on \(\mathcal X\), since \(b\) is small. If that transform is not one of the exceptional planes \(P_j\), it has a nonzero source-prime trace on \(X\). The \(r-3\ge2\) hyperplanes containing \(\Lambda_p\) give linearly independent source sections vanishing on this prime, contrary to actual section atomicity. Thus every divisorial component of this inverse image is one of the \(b(P_j)\).

The remaining irreducible components of \(\nu^{-1}(\Lambda_p)\) have dimension at most one. There are finitely many for every \(p\), and finitely many \(p\). Choose the hyperplane defining \(S\) not to contain any of these fixed curves. This is possible because the polarization \(B\) is generated and its projective map is finite. Consequently any curve on \(S\) whose image under \(q\) is a curve and whose raw projective image lies in \(\Lambda_p\) has its \(q\)-image contained in one of the exceptional planes. Curves contracted by \(q\) are treated separately below. This argument allows different \(P_j\) to have the same raw plane; their images under \(\nu\) are not being assumed distinct.

Now let \(C\subset S\) be an irreducible curve. If \(q(C)\) is a point, both \(\ell\cdot C\) and \(J_p\cdot C\) are zero. If \(q(C)\subset P_p\), formulas (1.6) give
\[
(k_pL-E_p)\cdot q_*C
=(k_p+1)\deg_{\mathcal O_{\mathbf P^2}(1)}q_*C>0.
\tag{2.5}
\]
If \(q(C)\subset P_j\) with \(j\ne p\), disjointness of the exceptional components gives \(E_p\cdot q_*C=0\), while \(L\cdot q_*C>0\).

It remains to consider a curve \(q(C)\) outside all the exceptional planes. By the first paragraph and the chosen generality of \(S\), its raw projective image is not contained in \(\Lambda_p\). Choose a hyperplane containing \(\Lambda_p\) but not that curve image. Its pullback is an effective Cartier divisor \(G\in|L|\), not containing \(q(C)\), and its Weil coefficient along \(P_p\) is at least one. Since \(E_p=k_pP_p\),
\[
k_pG-E_p\ge0
\]
is an effective Cartier divisor which does not contain \(q(C)\). Its intersection against that curve is nonnegative. Pulling back to \(S\) proves (2.3); summing proves (2.4). \(\square\)

**Normalization audit.** Smallness concerns the normalized target \(Y\), while hyperplanes see the raw image \(W\). One cannot simply assert that the set-theoretic inverse image of a raw plane is its marked exceptional plane: additional curves, or other marked planes, may occur. The proof first excludes additional **divisorial** components using actual atomicity, then makes a general surface avoid containing the finitely many remaining curve components. That is the precise reason that the hyperplane separation needed for nefness is valid.

## 3. A uniform cubic bound for lambda

The exceptional intersection numbers follow directly from (1.6) and the multiplicities:
\[
E L^2=\Delta,\qquad E^2L=-\Delta.
\]
Consequently
\[
\ell^2=d,\qquad \ell J=\Delta,\qquad J^2=-\Delta,
\]
and
\[
\boxed{D^2=\Delta^2(d-2)-\Delta.}
\tag{3.1}
\]
If \(d\ge4\) and \(\Delta\ge1\), this square is positive, so the nef divisor \(D\) is big.

### Theorem 3.1

Under the inherited actual curvilinear-small-image hypotheses, if \(d\ge4\), then
\[
H^1(S,n\ell)=0\qquad(n\ge2\Delta+1),
\tag{3.2}
\]
and
\[
\boxed{\lambda\le4\Delta^3.}
\tag{3.3}
\]
Without the positive-square condition, the same argument gives the slightly weaker bound
\[
\lambda\le(2\Delta+1)^2\Delta.
\tag{3.4}
\]

**Proof.** For \(n\ge2\Delta+1\),
\[
n\ell-K_S=(n-1-2\Delta)\ell+2D
\]
is nef and big when (3.1) is positive. Kawamata–Viehweg vanishing on the smooth surface gives (3.2). A primary statement sufficient for this use is Kollár, *Singularities of pairs*, Theorem 2.17.1, [arXiv:alg-geom/9601026](https://arxiv.org/pdf/alg-geom/9601026); the hypotheses and statement were checked directly in this run.

The divisor sequence
\[
0\longrightarrow\mathcal O_Z((n-1)M)
\longrightarrow\mathcal O_Z(nM)
\longrightarrow\mathcal O_S(n\ell)\longrightarrow0
\]
makes
\[
H^1(Z,(n-1)M)\longrightarrow H^1(Z,nM)
\]
surjective for every \(n\ge2\Delta+1\). Thus the dimensions are nonincreasing from degree \(2\Delta\) onward. Their eventual value is \(\lambda\), by (1.8), so (1.7) gives
\[
\lambda\le h^1(Z,2\Delta M)\le(2\Delta)^2\Delta=4\Delta^3.
\]
If (3.1) is not known positive, take \(n\ge2\Delta+2\); the extra copy of the nef-big \(\ell\) makes \(n\ell-K_S\) big, giving (3.4) in exactly the same way. \(\square\)

The actual large-volume sector has \(d\ge4\), so (3.3) applies. If \(\Delta=0\), the first system is free and \(\lambda=0\); the displayed bound remains true. The bound is uniform in the CY source for fixed total curvilinear length.

## 4. The direct GR sequence and why it does not itself kill lambda

The restriction of \(b\) to every finite thickening of \(E\) is finite: its reduced support is a finite union of embedded planes, so all fibers of that restriction are zero-dimensional. Set
\[
\mathcal Q=\mathcal O_{2E}(2E).
\]
The exact sequence
\[
0\longrightarrow\mathcal O_{\mathcal X}
\longrightarrow\omega_{\mathcal X}
\longrightarrow\mathcal Q\longrightarrow0
\]
and Grauert–Riemenschneider vanishing give
\[
\boxed{0\longrightarrow\mathcal O_Y
\longrightarrow\omega_Y
\longrightarrow b_*\mathcal Q
\longrightarrow\mathcal R\longrightarrow0.}
\tag{4.1}
\]
The two layers of \(\mathcal Q\) are
\[
\mathcal O_E(E),\qquad\mathcal O_E(2E).
\]
Locally at each center, \(E\) is \(\mathbf P^2\) over the Artin base of length \(k_p\), and these layers are \(\mathcal O(-1)\) and \(\mathcal O(-2)\). Therefore \(H^i(2E,\mathcal Q)=0\) for every \(i\). This global acyclicity is compatible with \(\mathcal R\ne0\): breaking (4.1) into two short exact sequences precisely recovers the possible group \(H^2(Y,\mathcal O_Y)\) of dimension \(\lambda\).

After twisting by \(nL\), the two layers are \(\mathcal O_E(n-1)\) and \(\mathcal O_E(n-2)\). For every \(n\ge1\), their projective-plane cohomology gives
\[
h^0(2E,\mathcal Q(nL))
=\Delta\left\{\binom{n+1}{2}+\binom n2\right\}
=n^2\Delta,
\qquad H^i(2E,\mathcal Q(nL))=0\quad(i>0).
\tag{4.2}
\]
Global vanishing for \(K_{\mathcal X}+nL\), together with the original divisor sequence on \(\mathcal X\), makes \(H^1(\mathcal X,nL)\) a quotient of the space in (4.2). Crepant rational pullback identifies this group with \(H^1(Z,nM)\). Thus (4.2) is also a direct exceptional-plane verification of the bound (1.7), independent of the earlier Riemann–Roch derivation.

The same issue prevents inferring surjectivity on global sections from the sheaf surjection \(b_*\mathcal Q\to\mathcal R\). Any argument which would make that inference would have silently discarded a coherent cohomology obstruction. The half-canonical identity \(\omega_{\mathcal X}=\mathcal O_{\mathcal X}(E)^{\otimes2}\) alone has not supplied a vanishing theorem for \(R^1b_*\mathcal O_{\mathcal X}(E)\).

## 5. A sharper bound using the largest local thickness

Assume the base is nonempty and put \(k_*=\max_p k_p\). Retain the finite normalization \(\nu:Y\to W\subset\mathbf P^{r-1}\), and let \(\Lambda\) be the common projective linear span of all the marked raw planes \(\Lambda_p\). Write
\[
c_\Lambda=h^0(\mathbf P^{r-1},\mathcal I_\Lambda(1))
=\operatorname{codim}_{\mathbf P^{r-1}}\Lambda.
\]
For this section impose the actual condition
\[
c_\Lambda\ge2.
\tag{5.1}
\]
Since there are \(s\) planes, \(c_\Lambda\ge r-3s\); the planes need not have distinct raw images.

### The common-span nef lemma

On a suitable general smooth \(S\in|M|\), in the notation of (2.1),
\[
\boxed{D_*=k_*\ell-J\text{ is nef}.}
\tag{5.2}
\]

Here is the full separation argument. The nondegenerate raw threefold \(W\) cannot be contained in the proper linear space \(\Lambda\). Thus \(\nu^{-1}(\Lambda)\) is a proper closed subset with finitely many irreducible components of dimension at most two. Every divisorial component has a strict transform on \(\mathcal X\), because \(b\) is small. Unless that transform is one of the marked planes \(P_p\), it has a nonzero source-prime trace. All \(c_\Lambda\ge2\) independent hyperplanes containing \(\Lambda\) would give sections of \(H\) vanishing on that prime, violating atomicity. Hence all divisorial components are marked plane images.

The remaining components have dimension at most one. Choose \(S\) smooth, with its image hyperplane avoiding \(\Sigma\) and containing none of the finitely many remaining curve components. A curve \(C\subset S\) with \(q(C)\) a curve outside the marked planes then has raw projective image not contained in \(\Lambda\). Indeed, on this surface \(b\) is an isomorphism, so containment in a marked plane image would force \(q(C)\) into its marked plane; the only other possibility would be one of the fixed curve components just excluded. No inverse-image purity assumption is being used.

Choose a hyperplane containing \(\Lambda\) but not the raw image of this \(q(C)\). Its pullback \(G\in|L|\) does not contain that curve and has Weil coefficient at least one along every \(P_p\). The divisor
\[
k_*G-E\ge0
\tag{5.3}
\]
is therefore effective: its coefficient along \(P_p\) is at least \(k_*-k_p\ge0\). It is Cartier, because \(G\) and the entire nonreduced \(E\) are Cartier. Its intersection with \(q(C)\) is nonnegative.

The other curves cause no problem. If \(q(C)\) is a point, both \(\ell C\) and \(JC\) are zero. If \(q(C)\subset P_p\), disjointness of the exceptional components gives
\[
(k_*L-E)|_{P_p}=\mathcal O_{\mathbf P^2}(k_*+1),
\]
and the intersection is positive. This proves (5.2). The argument never replaces the nonreduced Cartier divisor \(E\) by a reduced plane.

### Cohomology bound and its uniform range

The same exact intersections used in §3 give
\[
D_*^2=k_*^2d-(2k_*+1)\Delta.
\tag{5.4}
\]
Assume this square is positive. Then \(D_*\) is nef and big, and
\[
n\ell-K_S=(n-1-2k_*)\ell+2D_*
\]
is nef and big for every \(n\ge2k_*+1\). Vanishing and the restriction sequence give monotonicity of \(h^1(Z,nM)\) from degree \(2k_*\). Consequently
\[
\boxed{\lambda\le h^1(Z,2k_*M)\le4k_*^2\Delta.}
\tag{5.5}
\]
If only (5.1) is known, an extra copy of \(\ell\) gives the weaker variant
\[
\lambda\le(2k_*+1)^2\Delta.
\tag{5.6}
\]

Both (5.1) and positive square hold in the actual \(m\ge468\) residual. Using the original-source defect bound once, \(s\le\Delta\), and its integrality gives
\[
c_\Lambda\ge r-3s\ge r-3\Delta
\ge\frac{m^3(m-468)}6+3\ge3.
\tag{5.7}
\]
Also
\[
d-3\Delta=V-4\Delta\ge m^3(m-104)+4>0.
\tag{5.8}
\]
Since \(2/k_*+1/k_*^2\le3\), (5.8) makes (5.4) positive. Alternatively, for integral \(d\ge3\Delta+1\),
\[
D_*^2=(3k_*+1)(k_*-1)\Delta+k_*^2
 k_*^2(d-3\Delta-1)\ge1.
\]

The sharper theorem needs only the actual span condition and positive square, so it can apply below the convenient uniform threshold. For reduced finite base, \(k_*=1\), the conclusion is \(\lambda\le4\Delta\); bounded individual thickness likewise makes the bound linear in total length. For one thick point, \(k_*=\Delta\), it recovers \(4\Delta^3\). Neither version gives a uniform stabilization degree.

## 6. Scope and remaining work

The new theorem bounds the isolated cohomology defect in terms of the actual base: \(\lambda\le4\Delta^3\) in the large-volume sector, strengthened to \(\lambda\le4k_*^2\Delta\) under §5's precise conditions. Its proof uses actual atomicity first in the inherited smallness theorem and then to exclude unmarked divisorial components over the raw plane or common span. This is not an assertion about an arbitrary small contraction. The proof gives monotonicity from degree \(2\Delta\), or \(2k_*\) in the refinement; it does not provide a uniform degree at which the sequence has already reached \(\lambda\). The exact GR sequence (4.1) records the remaining local obstruction, but does not force it to vanish.

Neither argument eliminates \(\Delta>0\), bounds \(V\), estimates the old quartic MMP threshold, or produces an actual integral movable source divisor of sublinear complete volume. No abstract small-contraction example is asserted to satisfy the actual selector or its minimum-volume hypothesis.

