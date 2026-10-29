# The curvilinear branch has only isolated small-contraction defects

Date: 2026-10-29 UTC. Sixth continuation of the actual minimum-selector source-recovery attempt, continuing `687f9ff1b52bf10c48749fce1d25b07ec61ef74f`. Status: complete new deductions under the stated inputs, pending independent mathematical review. This file introduces no new example of a Calabi–Yau minimum selector.

## 1. Scope, notation, and dependency boundary

Let \(X\) be a smooth strict projective Calabi–Yau threefold over \(\mathbf C\), and let \(H\) be the actual integral nef-big minimum selector in the audited nonfibred smooth-flop sector. The inputs used here are:

1. The complete \(|H|\)-map is birational, \(r=h^0(X,H)\ge5\), and there is no fixed source prime.
2. The actual section-atomicity conclusion holds:
   \[
   h^0(X,H-D)\le1\qquad(0\ne D\text{ an effective integral divisor}).
   \tag{1.1}
   \]
3. The full section ring has its Cartier Calabi–Yau ample model
   \[
   f:X\longrightarrow T,\qquad H=f^*A,
   \tag{1.2}
   \]
   where \(T\) is normal Gorenstein canonical, \(K_T\sim0\), \(A\) is ample Cartier, and \(f\) is crepant. We do **not** assume that \(f\) is small.
4. The actual complete degree-one base ideal \(I=\mathfrak b_H\) has finite curvilinear support: at each base point, in actual regular local parameters,
   \[
   I_p=(x,y,z^{k_p}),\qquad k_p\ge1.
   \tag{1.3}
   \]

The preceding note `curvilinear-adjoint-equality.md` derives (1.3) from \(\delta_2=0\) using complete \(|2H|\)-freeness. In the present actual sector that freeness is inherited from the separately audited internal Du Val input, whose review status must be retained. The theorem below is independently conditional on (1.1)–(1.3); it does not use the Du Val assertion again and it does not iterate the \(V^{3/4}\) estimate.

Choose the explicit principalization \(p:Z\to X\) made of the \(k_p\) successive ordinary point blowups at each curvilinear base. Set
\[
P=p^*H=M+F,\qquad K_Z=2F,\qquad
V=H^3,\quad \Delta=V-M^3=\sum_p k_p.
\tag{1.4}
\]
The equalities in (1.4), including \(\eta=K_ZM^2=2\Delta\), were proved in that note. The equality \(K_Z=2F\) uses this chosen principalization; arbitrary subsequent blowups need not preserve equality.

Let \(Y\) be the normalization of the first complete \(H\)-image, with its ample Cartier polarization \(B\). Thus
\[
g:Z\longrightarrow Y,\qquad M=g^*B.
\tag{1.5}
\]
The first image \(Y\) is not being identified with the full Calabi–Yau ample model \(T\).

## 2. The ordinary base blowup is already canonical and Gorenstein

### Proposition 2.1: the base of \(A\) is in the smooth locus of \(T\)

Write \(J=\mathfrak b_A\). Then
\[
I=J\mathcal O_X,
\]
and \(f\) is an isomorphism on a neighborhood of the support of \(J\). Consequently \(J\) has the same finite curvilinear local ideals and lengths as \(I\).

**Proof.** Normality and proper birationality give \(f_*\mathcal O_X=\mathcal O_T\), so projection formula identifies the complete section spaces and their evaluation ideals. If \(t\) is a base point of \(A\), every point of \(f^{-1}(t)\) is a base point of \(H\). Finiteness of the latter base implies that this fiber is finite. A proper birational morphism to a normal target is an isomorphism near a finite fiber; see Stacks Project, Lemma 33.17.3, [Tag 0BFP](https://stacks.math.columbia.edu/tag/0BFP). The corresponding point of \(T\) is therefore smooth, and the asserted local ideals agree. \(\square\)

Form the ordinary blowup
\[
\beta:\mathcal X=\operatorname{Bl}_{J}T\longrightarrow T,
\qquad J\mathcal O_{\mathcal X}=\mathcal O_{\mathcal X}(-E),
\qquad L=\beta^*A-E.
\tag{2.1}
\]
The divisor \(E\) is Cartier and can be nonreduced. Over a point with length \(k_p\), its reduced support \(E_p\) is a projective plane, and its coefficient in \(E\) is \(k_p\).

### Proposition 2.2: explicit canonical geometry

The ordinary blowup \(\mathcal X\) is normal Gorenstein canonical, with
\[
K_{\mathcal X}=2E.
\tag{2.2}
\]
There is a crepant resolution
\[
q:Z\longrightarrow\mathcal X,\qquad q^*E=F,\quad q^*L=M.
\tag{2.3}
\]
In particular \(R^i q_*\mathcal O_Z=0\) for every \(i>0\).

**Proof.** At a base point use \(J=(x,y,z^k)\). The ordinary blowup has an \(x\)-chart
\[
y=xv,\qquad z^k=xw,
\]
so its local model is the hypersurface
\[
\{z^k=xw\}\subset\mathbf A^4_{x,v,z,w}.
\tag{2.4}
\]
The \(y\)-chart is identical in form. The \(z^k\)-chart has \(x=z^ku\), \(y=z^kv\), and is smooth. These descriptions also hold in an étale neighborhood, or after faithfully flat completion, for the regular local parameters in (1.3). The hypersurface in (2.4) is normal and Gorenstein: its singular locus for \(k>1\) has codimension two, and a hypersurface is Cohen–Macaulay. There is no normalization step missing here.

On the \(x\)-chart a canonical residue generator is
\[
\omega=\frac{dx\wedge dv\wedge dz}{x}.
\]
The source volume form pulls back as
\[
dx\wedge dy\wedge dz
=x\,dx\wedge dv\wedge dz=x^2\omega.
\]
Here the Cartier exceptional divisor is \((x=0)\), giving canonical divisor \(2E\). On the smooth \(z^k\)-chart the same calculation is
\[
dx\wedge dy\wedge dz=z^{2k}du\wedge dv\wedge dz,
\qquad E=(z^k=0).
\]
Away from the finite centers, \(\beta\) is an isomorphism and \(T\) is Gorenstein canonical. Hence the local computations glue to (2.2), using the chosen source volume form.

The universal property of the blowup gives \(q\). Since the chosen point principalization has \(K_Z=2F\) and \(q^*E=F\),
\[
K_Z=q^*K_{\mathcal X}.
\]
Thus \(q\) is a crepant resolution and \(\mathcal X\) is canonical. Canonical Gorenstein singularities are rational; a primary proof is Kollár, *Singularities of pairs*, Theorem 11.1.1 and Corollary 11.13, [arXiv:alg-geom/9601026](https://arxiv.org/pdf/alg-geom/9601026). This gives the asserted higher-direct-image vanishing. \(\square\)

The complete source sections generate \(L\), so there is a proper birational factorization
\[
Z\xrightarrow{q}\mathcal X\xrightarrow{b}Y,
\qquad g=bq,\qquad L=b^*B.
\tag{2.5}
\]

### Lemma 2.3: the exceptional planes are not contracted

For every base point,
\[
E_p\simeq\mathbf P^2,\qquad L|_{E_p}=\mathcal O_{\mathbf P^2}(1).
\tag{2.6}
\]
The map defined by the complete source system embeds \(E_p\) as a linear plane in \(\mathbf P^{r-1}\). In particular \(b\) contracts no curve contained in \(E\).

**Proof.** The three generators \(x,y,z^k\) form a regular sequence. The exceptional divisor is the projectivization of the normal bundle of the local complete-intersection center, and its reduced fiber is \(\operatorname{Proj}\operatorname{Sym}(J_p/\mathfrak m_pJ_p)=\mathbf P^2\). The tautological bundle \(\mathcal O(-E)\) restricts to \(\mathcal O_{\mathbf P^2}(1)\), whereas \(\beta^*A\) is trivial on the fiber.

Because \(J\) is the actual evaluation ideal, the global source sections span \(J_p/\mathfrak m_pJ_p\). Thus their restricted linear system is the complete \(\mathcal O_{\mathbf P^2}(1)\)-system, followed by a linear inclusion in \(\mathbf P^{r-1}\). This proves the assertion about the image. \(\square\)

Write \(\Pi_p=b(E_p)\subset Y\); its composite image in \(\mathbf P^{r-1}\) is the specified linear plane. The restriction \(b|_{E_p}\) is itself a closed immersion: its composite with the separated finite map from the normalized image to the raw image is a closed immersion.

## 3. Actual section atomicity makes the first-image morphism small

### Theorem 3.1

Under the hypotheses in Section 1,
\[
\boxed{b:\mathcal X\longrightarrow Y\text{ has no exceptional prime divisors}.}
\tag{3.1}
\]
Thus \(b\) is small. This assertion does not assume that the full ample-model morphism \(f:X\to T\) is small.

**Proof.** Let \(C\) be an irreducible curve contracted by \(b\). Lemma 2.3 says that \(C\) is not contained in \(E\). Since \(\beta\) is an isomorphism away from \(E\), \(\beta(C)\) is a curve. Amplitude of \(A\) and (2.1) give
\[
0=L\cdot C=(\beta^*A-E)\cdot C,
\qquad E\cdot C=\beta^*A\cdot C>0.
\tag{3.2}
\]
An effective Cartier divisor with positive intersection against a curve not contained in it meets that curve. It follows that
\[
b(C)\in b(E)=\bigcup_p\Pi_p.
\tag{3.3}
\]

Suppose an exceptional prime \(D\subset\mathcal X\) existed. It cannot be an \(E_p\), by Lemma 2.3. Hence \(\beta(D)\) is a prime divisor on \(T\), whose strict transform \(D_X\) on \(X\) is a nonzero prime divisor. Over a general point of \(b(D)\), the fiber in \(D\) has positive dimension and contains a curve. Equations (3.2)–(3.3), and closedness of the finite union of planes, imply
\[
b(D)\subset\bigcup_p\Pi_p.
\]
Irreducibility places \(b(D)\) in one \(\Pi_p\). Every hyperplane in \(\mathbf P^{r-1}\) containing the corresponding linear plane then gives an actual source section of \(H\) vanishing along \(D_X\). The space of these hyperplanes has dimension \(r-3\ge2\). Therefore
\[
h^0(X,H-D_X)\ge r-3\ge2,
\]
contrary to (1.1). No exceptional prime exists. \(\square\)

This proof uses actual minimum-selector information precisely in (1.1). A numerical ideal \((x,y,z^k)\) by itself does not supply that condition.

## 4. The remaining morphism is K-positive, and its bad image is finite

Let \(\Sigma\subset Y\) be the locus over which \(b\) is not an isomorphism.

### Corollary 4.1

The set \(\Sigma\) is finite, every nontrivial fiber has dimension one, and \(Y\) is Gorenstein canonical on \(Y\setminus\Sigma\). For every irreducible contracted curve,
\[
\boxed{K_{\mathcal X}\cdot C
=2E\cdot C=2A\cdot\beta_*C\in2\mathbf Z_{>0}.}
\tag{4.1}
\]

**Proof.** Proper birationality and normality of \(Y\) imply that the morphism is an isomorphism wherever its fiber is finite (Tag 0BFP). A two-dimensional fiber would contain an exceptional prime, and a one-dimensional family of positive-dimensional fibers would likewise produce an exceptional prime. Smallness therefore leaves only finitely many positive-dimensional fibers, all of dimension one. Their source lies in an exceptional locus of dimension at most one. Away from this finite image, \(b\) is an isomorphism with the canonical Gorenstein threefold \(\mathcal X\). Equation (4.1) is (2.2) combined with (3.2). Since \(\beta\) is generically an isomorphism on \(C\) and \(A\) is ample Cartier, the last degree is a positive even integer. \(\square\)

In fact \(K_{\mathcal X}\) is \(b\)-ample. The blowup of the complete evaluation ideal is the closure of the graph of the first rational map, so
\[
(\beta,b):\mathcal X\longrightarrow T\times Y
\]
is a closed immersion: its composite with \(T\times Y\to T\times\mathbf P^{r-1}\) is the graph-closure embedding. Thus \(\beta^*A\) is \(b\)-ample. Finally
\[
K_{\mathcal X}=2\beta^*A-2b^*B.
\tag{4.2}
\]
This is a \(K\)-positive small contraction. Bounds for \(K\)-negative extremal rays cannot be applied to it without an additional argument.

### Corollary 4.2: exact location of the non-Q-Gorenstein obstruction

\[
\boxed{\Sigma=\{y\in Y:K_Y\text{ is not Q-Cartier near }y\}.}
\tag{4.3}
\]
In particular \(Y\) is Q-Gorenstein if and only if \(b\) is an isomorphism.

**Proof.** Outside \(\Sigma\), \(Y\) is Gorenstein by Corollary 4.1. Suppose \(y\in\Sigma\) and \(K_Y\) were Q-Cartier on a neighborhood \(U\) of \(y\). Smallness, with compatible canonical divisors, gives
\[
K_{\mathcal X}|_{b^{-1}U}=b^*(K_Y|_U),
\]
because their difference would be an exceptional divisor. A curve in the nontrivial fiber over \(y\) would then have canonical degree zero, contradicting (4.1). \(\square\)

Neither conclusion says that \(H\) is free. Even if \(b\) is an isomorphism, the base blowup \(\beta\) can still be nontrivial at the level of these necessary conditions. No actual minimum-selector example of that situation is asserted.

## 5. The first-cohomology error is eventually a constant, not merely linear

Set
\[
\mathcal R=R^1g_*\mathcal O_Z,
\qquad \lambda=\operatorname{length}\mathcal R.
\tag{5.1}
\]

### Theorem 5.1

There are natural identifications
\[
\mathcal R\simeq R^1b_*\mathcal O_{\mathcal X},
\qquad \operatorname{Supp}\mathcal R\subset\Sigma,
\qquad R^ig_*\mathcal O_Z=0\quad(i\ge2).
\tag{5.2}
\]
Consequently
\[
\boxed{h^1(Z,nM)=\lambda\qquad(n\gg0).}
\tag{5.3}
\]
Neither the stabilization degree nor \(\lambda\) is shown here to be uniform in the CY source.

**Proof.** Proposition 2.2 gives \(Rq_*\mathcal O_Z=\mathcal O_{\mathcal X}\), so derived composition identifies the higher direct images for \(g\) and \(b\). The latter is an isomorphism away from \(\Sigma\), and all its fibers have dimension at most one; hence its higher direct images in degrees at least two vanish. This proves (5.2). Projection formula and Leray give, for sufficiently large \(n\),
\[
H^1(Z,g^*B^n)\simeq H^0(Y,\mathcal R\otimes B^n),
\]
since Serre vanishing kills the positive cohomology of \(B^n\) on \(Y\). A zero-dimensional sheaf has \(h^0\) equal to its length, unchanged under tensoring by a line bundle. This proves (5.3). \(\square\)

At degree zero, strict CY cohomology and the same Leray sequence give
\[
\boxed{h^1(Y,\mathcal O_Y)=0,\quad
h^2(Y,\mathcal O_Y)=\lambda,\quad
h^3(Y,\mathcal O_Y)=1,\quad
\chi(Y,\mathcal O_Y)=\lambda.}
\tag{5.4}
\]
Indeed the only two nonzero rows of Leray are \(\mathcal O_Y\) and the finite sheaf \(\mathcal R\). Since \(H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0\), the connecting map gives \(H^0(\mathcal R)\simeq H^2(Y,\mathcal O_Y)\), and \(H^3(Y,\mathcal O_Y)\simeq H^3(Z,\mathcal O_Z)\).

The previous note `graded-normalization-cohomology.md` proves \(H^2(Z,nM)=H^3(Z,nM)=0\) for every \(n\ge1\). Therefore the finite-degree Leray sequence is more precisely
\[
0\longrightarrow H^1(Y,nB)\longrightarrow H^1(Z,nM)
\longrightarrow H^0(Y,\mathcal R\otimes B^n)
\longrightarrow H^2(Y,nB)\longrightarrow0,
\tag{5.5}
\]
with \(H^3(Y,nB)=0\). In particular one must not replace \(h^1(Z,nM)\) by \(\lambda\) in low degrees without controlling the two outside groups in (5.5).

Combining (5.3) with the already established exact curvilinear formula yields
\[
\boxed{\epsilon_n=\Delta\binom{n+2}{3}-\lambda\qquad(n\gg0),}
\tag{5.6}
\]
whereas
\[
\delta_n=\Delta\binom n3
\]
holds in every positive degree. The error in the first formula is now eventually constant; the earlier general branch only gave \(h^1(Z,nM)=O(n)\) for a fixed model.

There is also an exact Hilbert-polynomial identity. Writing \(c=c_2(X)H\), for every integer \(n\),
\[
\boxed{\chi(Y,nB)=\frac V6n^3+\frac c{12}n
-\Delta\binom{n+2}{3}+\lambda.}
\tag{5.7}
\]
For positive \(n\), the corresponding identity on \(Z\) follows from the proven defect calculation and Riemann–Roch. Both sides are polynomials, so it holds for every integer. Derived projection formula adds the constant \(\lambda\) in passing from \(Z\) to \(Y\). The leading coefficient is \((V-\Delta)/6=M^3/6\), as required.

## 6. Vanishing of the constant is exactly a Cohen–Macaulay question

### Proposition 6.1

In this branch,
\[
\boxed{\lambda=0
\quad\Longleftrightarrow\quad Y\text{ has rational singularities}
\quad\Longleftrightarrow\quad Y\text{ is Cohen–Macaulay}.}
\tag{6.1}
\]

**Proof.** By (5.2), all higher direct images of \(\mathcal O_Z\) vanish exactly when \(\mathcal R=0\), equivalently when \(\lambda=0\). This is the rational-singularity criterion for the resolution \(g\).

For the second equivalence, first observe that
\[
g_*\omega_Z=\omega_Y.
\tag{6.2}
\]
Indeed crepant rational \(q\) gives \(q_*\omega_Z=\omega_{\mathcal X}\). On the complement of the finite set \(\Sigma\), the map \(b\) is an isomorphism. Its exceptional locus has codimension at least two in the normal Gorenstein \(\mathcal X\). Sections of the reflexive sheaf \(\omega_{\mathcal X}\) extend uniquely across that locus, just as sections of the reflexive canonical sheaf \(\omega_Y\) extend across \(\Sigma\). Taking sections on every open set gives \(b_*\omega_{\mathcal X}=\omega_Y\), proving (6.2).

Grauert–Riemenschneider vanishing supplies \(R^ig_*\omega_Z=0\) for \(i>0\). Kollár, *Singularities of pairs*, Corollary 11.9, states that under this vanishing a normal target has rational singularities exactly when it is Cohen–Macaulay and \(g_*\omega_Z=\omega_Y\). Applying (6.2) proves (6.1). \(\square\)

Equation (6.1) is a reduction, not a proof of the Cohen–Macaulay property. Nor does non-Q-Gorenstein mean nonrational: (4.3) identifies the entire non-isomorphism locus, while \(\operatorname{Supp}\mathcal R\) can be a proper subset. No equivalence between Q-Gorenstein and rational is being claimed.

## 7. What has been closed and what has not

The new use of actual minimality eliminates all exceptional **prime divisors** of the base blowup over the normalized first image. The only remaining first-image morphism defect consists of finitely many \(K\)-positive small fibers. Any such fiber lies over a non-Q-Gorenstein point. Its possible cohomological contribution is the finite invariant
\[
\lambda=h^2(Y,\mathcal O_Y),
\]
which is also the eventual value of \(h^1(Z,nM)\). This strictly sharpens the preceding one-dimensional-support / \(O(n)\) alternative.

The argument does not force \(\lambda=0\), does not eliminate a nonzero finite base length \(\Delta\), and does not construct an actual minimum-selector example or counterexample. In particular:

- Even \(\lambda=0\) would imply only eventual vanishing of \(H^1(Z,nM)\), and then \(\epsilon_n=\Delta\binom{n+2}{3}\) for large \(n\). It would not imply \(\Delta=0\).
- The known positive-degree identity remains \(\epsilon_2=4\Delta-h^1(Z,2M)\). Setting \(h^1(Z,2M)=0\), if justified separately, would give \(\epsilon_2=4\Delta\), not quadratic normalization equality.
- The blowup is not a CY source model: \(K_{\mathcal X}=2E\). Its generated divisor has \(L^3=V-\Delta\), but the canonical correction gives
  \[
  2L+K_{\mathcal X}=2\beta^*A,
  \]
  whose complete CY source volume is \(8V\). The smaller auxiliary cube supplies no smaller integral movable divisor in the original CY flop class.
- There is no lower bound for the old proper-quartic MMP threshold \(\tau\), no uniform upper bound for \(V\), and no new \(\theta<1\) integral source-volume construction.

Thus this is a closure of one kind of exceptional first-image geometry inside the conditional \(\delta_2=0\) branch. It does not prove global Hodge or birational boundedness, and it gives no deformation-finiteness conclusion for all smooth models.

## Primary references and inherited inputs

- Stacks Project, [Lemma 33.17.3, Tag 0BFP](https://stacks.math.columbia.edu/tag/0BFP): proper birational morphisms to a normal target are isomorphisms near a finite fiber. The statement and proof were read directly.
- J. Kollár, [*Singularities of pairs*, arXiv:alg-geom/9601026](https://arxiv.org/pdf/alg-geom/9601026), Theorem 11.1.1 / Corollary 11.13 for canonical Gorenstein implies rational, Corollary 11.9 for the canonical-sheaf / Cohen–Macaulay criterion, and the Grauert–Riemenschneider vanishing recalled in Definition 11.10. These statements and the relevant proof were read directly.
- The actual Cartier CY ample model, section atomicity, and first-map birationality remain the audited inputs of this attempt. The independent proof here does not upgrade their scope.
- `curvilinear-adjoint-equality.md`: local ideal classification, minimal point principalization, \(K_Z=2F\), \(\Delta=\sum k_p\), \(\eta=2\Delta\), and the conditional passage from \(\delta_2=0\) to the present branch.
- `graded-normalization-cohomology.md`: \(H^2(Z,nM)=H^3(Z,nM)=0\), the exact normalization-gap formula, and the preceding weaker support-dimension conclusion.

