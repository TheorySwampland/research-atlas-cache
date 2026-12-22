# Whole source fibers and a Cohen–Macaulay half-canonical sheaf

Date: 2026-10-30 UTC (2026-10-29 America/Los_Angeles). Tenth continuation, based on own published commit 0a0d7f1ac5a367f9f1e647d6b3961bd53126953d. These are new deductions within the retained finite-curvilinear actual-selector branch, with the internal inputs and their pending-review status unchanged. No construction of a nonempty actual minimum-selector example is claimed.

The main strengthening is the relative vanishing
\[
R^1b_*\mathcal O_{\mathcal X}(E)=0.
\]
It follows from an identification of the **whole scheme fiber** with a source subscheme and historical section-atomic Serre vanishing. An independent proof comes from an all-order jet-surjectivity statement. The resulting half-canonical sheaf on the first normal image is arithmetically Cohen–Macaulay even when the first image itself need not be Cohen–Macaulay.

## 1. Retained hypotheses and notation

Let \(X\) be a smooth strict projective CY threefold over \(\mathbf C\), and let \(H\) be the actual integral nef-big minimum selector in the current nonfibred smooth-flop residual. The actual section-atomic property is
\[
h^0(X,H-D)\le1\qquad(D>0\text{ effective}).
\tag{1.1}
\]
Write
\[
R_n=H^0(X,nH),\quad V=H^3,\quad c=c_2(X)H,\quad
r=h^0(X,H)=\frac V6+\frac c{12}.
\]
Retain the birational complete first map, finite curvilinear base
\[
I=\mathfrak b_{|H|},\qquad B_0=V(I),\qquad
I_p=(x,y,z^{k_p}),\qquad
\Delta=\ell(B_0)=\sum_p k_p>0.
\tag{1.2}
\]
The curvilinear classification and the input that places the residual in it retain their previously stated logical status.

The full Cartier ample model is \(f:X\to T\), \(H=f^*A\). In the present high-volume residual \(f\) is small. Since the source base is finite, \(f\) is an isomorphism near its support. Keep the two ordinary blowups
\[
\beta_X:\mathcal X_X=\operatorname{Bl}_{I}X\to X,\qquad
\beta_T:\mathcal X_T=\operatorname{Bl}_{\mathfrak b_A}T\to T.
\]
Both are normal canonical Gorenstein in this branch. They are related by a small crepant morphism \(\psi:\mathcal X_X\to\mathcal X_T\), equal to \(f\) away from the base and an isomorphism near the exceptional planes.

Let \(Y\) be the normalized first image, with finite map
\(\nu:Y\to\mathbf P^{r-1}\), and let \(B=\nu^*\mathcal O(1)\). The actual atomicity theorem from the preceding notes makes
\[
b_X:\mathcal X_X\to Y,\qquad b_T:\mathcal X_T\to Y,\qquad
b_X=b_T\psi
\tag{1.3}
\]
small birational morphisms. Thus their fibers have dimension at most one, and their positive-dimensional fibers have finite image.
On either ordinary blowup use
\[
P=\beta^*H\ \text{or }\beta^*A,\qquad
E=\text{Cartier exceptional divisor},\qquad
L=P-E=b^*B,\qquad K_{\mathcal X}=2E.
\tag{1.4}
\]
The notation \(b,\mathcal X,E\) without a subscript is valid for either choice where stated.

On the historical point principalization \(p:Z\to X\),
\[
P=p^*H=M+F,\qquad K_Z=2F,\qquad M=g^*B,\qquad d=M^3=V-\Delta.
\tag{1.5}
\]
The map \(q:Z\to\mathcal X_X\) is crepant with \(q^*E_X=F\), \(q^*L_X=M\), and \(Rq_*\mathcal O_Z=\mathcal O_{\mathcal X_X}\). All corresponding pullback line bundles obey the projection formula.

Every reduced exceptional plane is embedded by \(b\) as a linear plane \(\Pi_p\subset Y\). Hence no contracted curve is contained in \(E\). For \(b_T\), every contracted curve has positive \(E\)-degree, since \(A\) is ample; \(b_X\) can additionally contract pre-existing \(H\)-null curves of \(f\).

The new results below do not assume that \(Y\) is \(\mathbf Q\)-Gorenstein or Cohen–Macaulay.

## 2. The whole ordinary-graph fiber is an actual source subscheme

### Proposition 2.1

The morphism
\[
(\beta_X,b_X):\mathcal X_X\longrightarrow X\times Y
\]
is a closed immersion. In particular, for every closed point \(y\in Y\), the **whole scheme fiber**
\[
F_y=b_X^{-1}(y)
\]
maps by \(\beta_X\) as a closed immersion into \(X\). Let \(D_y\subset X\) be this exact scheme image. Then
\[
F_y\simeq D_y,\qquad
\operatorname{rank}\{R_1\to H^0(D_y,H|_{D_y})\}\le1.
\tag{2.1}
\]
Embedded points and generic nilpotents are retained.

**Proof.** The ordinary graph construction gives a closed immersion
\[
(\beta_X,\nu b_X):\mathcal X_X\hookrightarrow X\times\mathbf P^{r-1}.
\]
The morphism \(X\times Y\to X\times\mathbf P^{r-1}\) is separated. If a composite \(U\to W\to S\) is a closed immersion and \(W\to S\) is separated, then \(U\to W\) is a closed immersion: it factors through the graph section
\(U\to W\times_SU\), which is closed, followed by the base change of \(U\hookrightarrow S\), which is also closed. This proves the first assertion. Base change to \(X\times\{y\}\) proves the scheme-fiber statement.

Choose a homogeneous coordinate \(s_0\in R_1\) nonzero at \(\nu(y)\). On the affine projective chart \(s_0\ne0\), the ratios \(s_i^L/s_0^L\) of moving sections are pullbacks of regular functions on \(Y\). Their restrictions to the **whole** fiber \(F_y\), not merely its reduction, are constants \(\lambda_i\). Multiplication by the canonical exceptional section gives
\[
\beta_X^*s_i|_{F_y}=\lambda_i\,\beta_X^*s_0|_{F_y}.
\]
Thus the actual source restriction has rank at most one. On any positive-dimensional component not contained in \(E_X\), it has rank exactly one. \(\square\)

This closed-immersion argument uses the ordinary graph. It is not an assertion for an arbitrary birational model dominating that graph. For a formal neighborhood of \(y\), the corresponding closed immersion is into \(X\) times that neighborhood; its projection to \(X\) need not be a closed immersion.

## 3. Relative half-canonical vanishing from source atomicity

The pinned historical section-atomic Serre theorem proves, for **every** closed source subscheme \(D\subset X\) of dimension at most one,
\[
2\rho_D<r-1
\quad\Longrightarrow\quad
H^1(D,H|_D)=0,
\qquad
\rho_D=\operatorname{rank}\{R_1\to H^0(D,H|_D)\}.
\tag{3.1}
\]
Its proof retains all generic multiplicities, embedded points and isolated points. It is an internal pending-review input derived from (1.1), not a consequence of normality of \(Y\).

### Theorem 3.2

In the scope of Section 1, with \(r\ge4\),
\[
\boxed{R^1b_X{}_*\mathcal O_{\mathcal X_X}(E_X)=0,\qquad
R^1b_T{}_*\mathcal O_{\mathcal X_T}(E_T)=0.}
\tag{3.2}
\]

**Proof.** Apply (3.1) to the exact subscheme \(D_y\) of Proposition 2.1. Its restriction rank is at most one, so \(2\rho_{D_y}\le2<r-1\). Since \(L_X=b_X^*B\) is trivial on the fiber,
\[
\mathcal O_{F_y}(E_X)\simeq\mathcal O_{D_y}(H)
\]
after choosing a one-dimensional fiber trivialization of \(B\). Hence
\[
H^1(F_y,\mathcal O_{F_y}(E_X))=0
\quad\text{for every }y.
\]
For a proper morphism with fibers of dimension at most one, degree-one direct image commutes with arbitrary base change. Therefore
\[
(R^1b_X{}_*\mathcal O(E_X))\otimes k(y)
\simeq H^1(F_y,\mathcal O_{F_y}(E_X)).
\]
Coherence and Nakayama give the first vanishing. This is the top-degree base-change theorem; no flatness assertion is being inserted.

The canonical varieties \(\mathcal X_X,\mathcal X_T\) have rational singularities, and the crepant morphism \(\psi\) satisfies
\[
R\psi_*\mathcal O_{\mathcal X_X}(E_X)
=\mathcal O_{\mathcal X_T}(E_T).
\]
This follows from \(R\psi_*\mathcal O=\mathcal O\), \(E_X=\psi^*E_T\), and projection formula, or from the common crepant principalization. Leray transfers the vanishing to \(b_T\). \(\square\)

The theorem is about the twist \(E=K_{\mathcal X}/2\). It does not assert \(R^1b_*\mathcal O=0\). In particular it does not eliminate a nontrivial fiber or prove rationality of \(Y\).

## 4. All-order actual source jets

There is an independent global route to (3.2), and it gives complete cohomology in the half-canonical layer.

The preceding finite-base theorem gives the actual restriction surjections
\[
R_m\twoheadrightarrow H^0(B_0,mH)
\qquad(m\ge2).
\tag{4.1}
\]
This is already proved in finite-base-cubic-recovery.md, Sections 2–3. It must not be replaced by a claim that the degree-one system generates arbitrary jets.

### Proposition 4.2

For every \(n\ge2\), the actual source restriction map is surjective:
\[
\boxed{
R_n\twoheadrightarrow
H^0(X,(\mathcal O_X/I^{\,n-1})\otimes\mathcal O_X(nH)).
}
\tag{4.2}
\]

**Proof.** The actual degree-one sections generate \(I(H)\). Hence products of \(j\) such sections generate
\[
(I^j/I^{j+1})(jH)
\]
as an \(\mathcal O_{B_0}\)-module. For \(0\le j\le n-2\), the remaining coefficient degree satisfies \(n-j\ge2\). By (4.1), products in \(R_1^jR_{n-j}\) therefore surject onto
\[
H^0\bigl(B_0,(I^j/I^{j+1})(nH)\bigr).
\]
Given arbitrary data modulo \(I^{n-1}\), first match them modulo \(I\). Inductively correct the residual error in \(I^j/I^{j+1}\) using \(R_1^jR_{n-j}\); these corrections vanish modulo \(I^j\) and preserve all earlier layers. This finite induction proves (4.2). The argument is simultaneous at every base point and uses the actual global restriction maps. \(\square\)

### Proposition 4.3

For \(n\ge1\),
\[
\boxed{H^i(Z,\mathcal O_Z(F+nM))=0\qquad(i>0).}
\tag{4.3}
\]
For every integer \(n\),
\[
\boxed{H^1(Z,F+nM)=H^2(Z,F+nM)=0.}
\tag{4.4}
\]
At \(n=0\), the cohomology dimensions are \((1,0,0,1)\).

**Proof.** Put \(D_n=F+nM=nP-(n-1)F\). The established curvilinear ideal-power identity gives, for \(n\ge1\),
\[
p_*\mathcal O_Z(D_n)=\mathcal O_X(nH)I^{n-1}.
\tag{4.5}
\]
Also \(p_*\mathcal O_Z(F)=\mathcal O_X\), since \(F\) is effective and exceptional over smooth \(X\).

Here is an explicit relative-vanishing justification, including \(n=0\). Fix an ample divisor \(A_X\) on \(X\). Since
\[
D_n+P+up^*A_X-K_Z=(n+1)M+up^*A_X,
\]
the right side is nef and big for \(n\ge0\) and \(u\gg0\). Kawamata–Viehweg vanishing on the smooth \(Z\) kills every positive cohomology group of \(D_n+P+up^*A_X\). Serre vanishing applied to the finitely many coherent \(R^ip_*\mathcal O(D_n)\), followed by Leray and eventual global generation, gives
\[
R^ip_*\mathcal O_Z(D_n)=0\qquad(i>0,n\ge0).
\tag{4.6}
\]
The fixed twist \(P=p^*H\) causes no issue in this Serre argument.

For \(n\ge2\), the ideal sequence, (4.2), and nef-big vanishing for \(nH\) give
\[
H^i(X,nH\otimes I^{n-1})=0\qquad(i>0);
\]
the case \(n=1\) is the same nef-big vanishing directly. This proves (4.3). For \(n=0\), (4.6) identifies the cohomology with that of \(\mathcal O_X\), giving \((1,0,0,1)\) by strict CY.

Finally \(K_Z=2F\), so Serre duality exchanges \(F+nM\) and \(F-nM\). It gives (4.4) for negative \(n\) as well. It also shows \(h^0(F+nM)=0\) for \(n<0\), since the dual \(H^3(F-nM)\) vanishes by (4.3). \(\square\)

For \(n\gg0\), Serre vanishing on \(Y\) and Leray convert (4.3) into \(R^1b_*\mathcal O(E)=0\), using \(Rq_*\mathcal O(F)=\mathcal O(E)\) and the fact that \(b\) has fibers of dimension at most one. Thus this global-jet proof is independent of historical (3.1). We retain the common geometric scope of Section 1 rather than claiming an extension to an arbitrary first-map branch.

## 5. The half-canonical sheaf and its exact Hilbert numerator

Define
\[
\Theta=b_*\mathcal O_{\mathcal X}(E).
\tag{5.1}
\]
It is the same sheaf using either \(b_X\) or \(b_T\). Since \(b\) is small and both sides are normal, a divisorial valuation description gives
\[
\Theta=\mathcal O_Y(D),\qquad D=b_*E,\qquad
K_Y=2D,\qquad \Theta^{[2]}\simeq\omega_Y.
\tag{5.2}
\]
The brackets denote reflexive power. Thus \(\Theta\) is a rank-one reflexive **sheaf**, and \(\omega_Y\) is the canonical sheaf, without a prior Cohen–Macaulay or \(\mathbf Q\)-Cartier assumption on \(Y\).

Combining (3.2), projection formula and Section 4 gives
\[
H^1(Y,\Theta(nB))=H^2(Y,\Theta(nB))=0\quad(n\in\mathbf Z),
\tag{5.3}
\]
\[
H^i(Y,\Theta(nB))=0\quad(i>0,n\ge1),\qquad
(h^0,h^1,h^2,h^3)(Y,\Theta)=(1,0,0,1).
\tag{5.4}
\]
The finite pushforward \(\nu_*\Theta\) on \(\mathbf P^{r-1}\) therefore has Castelnuovo–Mumford regularity exactly \(4\). It is \(4\)-regular by (5.3)–(5.4), and it is not \(3\)-regular because \(H^3(Y,\Theta)\ne0\).

Let \(S=\operatorname{Sym}R_1\), with the usual degree-one grading. The full section module
\[
N=\bigoplus_{n\ge0}H^0(Y,\Theta(nB))
\tag{5.5}
\]
is a finitely generated Cohen–Macaulay \(S\)-module of dimension \(4\). Indeed it is the full graded section module, with zero negative pieces; the sheaf/local-cohomology exact sequence kills \(H^0_{\mathfrak m}(N)\) and \(H^1_{\mathfrak m}(N)\), and (5.3) kills the next two local-cohomology modules. No normal generation assertion about \(B\) is needed.

Because \(I_p\) is generated by a regular sequence of length three,
\[
\ell(\mathcal O_X/I^{n-1})
=\Delta\binom{n+1}{3}.
\]
Riemann–Roch and (4.3) yield
\[
\chi(Y,\Theta(nB))
=\frac d6n^3+\frac{c+2\Delta}{12}n,
\tag{5.6}
\]
first for positive \(n\), hence as an identity of Hilbert polynomials. Summing the positive-degree dimensions and retaining \(h^0(\Theta)=1\) gives
\[
\boxed{
\operatorname{Hilb}_{N}(t)=
\frac{1+(r-4)t+(d-2r+6)t^2+(r-4)t^3+t^4}{(1-t)^4}.
}
\tag{5.7}
\]
This is an exact module identity. Although the numerator is symmetric, \(N\) has not been made into an algebra: the natural product of two \(\Theta\)-sections lands in the canonical layer, not in \(\Theta\). In particular (5.7) is not a Gorenstein-ring assertion.

Two further module consequences are useful. A general sequence of four linear forms is regular on the Cohen–Macaulay module \(N\), so its finite quotient has the numerator of (5.7) as its Hilbert series. Nonnegativity gives
\[
d\ge2r-6,\qquad \Delta\le\frac23V-\frac16c+6.
\tag{5.8}
\]
This remains a linear inequality and does not improve the retained sublinear defect budget.

There is also a genuine graded module self-duality:
\[
\operatorname{Ext}^{r-4}_S(N,S(-r))\simeq N.
\tag{5.9}
\]
Indeed \(H^4_{\mathfrak m}(N)_n=H^3(Z,F+nM)\), and Serre duality with \(K_Z=2F\) identifies its vector-space dual with \(H^0(Z,F-nM)\). The pairings commute with multiplication by every element of \(R_1\). Thus the graded dual of \(H^4_{\mathfrak m}(N)\) is \(N\); graded local duality over \(S\) gives (5.9), with no extra shift. This is a proof from compatible pairings, not an inference from a palindromic numerator. It does not prove that the coordinate ring of \(Y\) is Cohen–Macaulay or Gorenstein.

## 6. An exact sheaf presentation of the small-fiber defect

Put
\[
\mathcal R=R^1b_*\mathcal O_{\mathcal X},\qquad
\lambda=\ell(\mathcal R).
\]
This is the same finite-length sheaf for either ordinary blowup. The restriction \(E\to Y\) is finite: it is proper and its reduced support is a finite union of planes, each embedded in \(Y\). The nonreduced Artin structure does not create positive-dimensional fibers.

Pushing the actual Cartier-divisor sequences
\[
0\to\mathcal O_{\mathcal X}\to\mathcal O_{\mathcal X}(E)
\to\mathcal O_E(E)\to0,
\]
\[
0\to\mathcal O_{\mathcal X}(E)\to\mathcal O_{\mathcal X}(2E)
\to\mathcal O_E(2E)\to0
\]
and using (3.2) gives
\[
\boxed{
0\to\mathcal O_Y\to\Theta\to b_*\mathcal O_E(E)
\to\mathcal R\to0,
}
\tag{6.1}
\]
\[
\boxed{
0\to\Theta\to\omega_Y\to b_*\mathcal O_E(2E)\to0.
}
\tag{6.2}
\]
The second sequence uses \(b_*\mathcal O_{\mathcal X}(2E)=\omega_Y\), valid by smallness and the canonical divisorial sheaf. These sequences identify the **entire** defect sheaf, including its local Artin action, rather than only its length.

Over a curvilinear Artin base point, the whole exceptional scheme is
\[
E_p=\mathbf P^2_{B_{0,p}},\qquad
\mathcal O_{E_p}(E)=\mathcal O_{\mathbf P^2_{B_{0,p}}}(-1).
\tag{6.3}
\]
The restriction \(L|_{E_p}\) is \(\mathcal O(1)\) after a line-bundle trivialization on the Artin base.

If the base is reduced, \(k_p=1\) for all \(p\), (6.1) specializes to
\[
0\to\mathcal O_Y\to\Theta\to
\bigoplus_p i_{p*}\mathcal O_{\Pi_p}(-1)
\to\mathcal R\to0.
\tag{6.4}
\]
Consequently the ideal sheaf of \(\bigcup_p\Pi_p\) annihilates \(\mathcal R\). At a point \(y\) lying on only one plane, the local defect \(\mathcal R_y\) is, after trivializing the twist, a cyclic Artin quotient of the regular two-dimensional local ring \(\mathcal O_{\Pi_p,y}\). This controls its possible module structure; it does not make its length equal to one.

## 7. Full fiber multiplicities and the reduced-base genus criterion

The preceding small-fiber note bounded the degree and component count of reduced fibers. The same Artin-plane intersection controls the full fundamental cycle.

Take a whole positive-dimensional fiber \(F_y=b_T^{-1}(y)\). Remove the maximal zero-dimensional subsheaf of \(\mathcal O_{F_y}\), giving a pure one-dimensional quotient \(\mathcal O_{F_y^{\rm pur}}\). Write its fundamental cycle
\[
[F_y^{\rm pur}]=\sum_i m_i[C_i],\qquad
e_i=E_T C_i=A(\beta_T)_*C_i\in\mathbf Z_{>0}.
\]
No component is contained in \(E_T\), so its defining section is a nonzerodivisor on the pure curve. The Cartier intersection is therefore a finite scheme of length
\[
\ell(F_y^{\rm pur}\cap E_T)=E_T[F_y^{\rm pur}]=\sum_i m_i e_i.
\]
It is a quotient of the full fiber–exceptional intersection. The existing scheme-theoretic plane calculation embeds each local intersection into \(B_{0,p}\), so
\[
\boxed{
\sum_i m_i e_i
\le\ell(F_y\cap E_T)
\le\sum_{p:\,y\in\Pi_p}k_p
\le\Delta.
}
\tag{7.1}
\]
This bounds all generic multiplicities on the \(T\)-side, as well as the number of curve components. On the \(X\)-side it bounds the positively \(H\)-graded portion only; \(f\)-null components have degree zero.

Now suppose every \(k_p=1\). Each \(b_T\)-fiber component meets an exceptional plane, since it has positive \(E_T\)-degree. Near such an intersection point the ordinary blowup is smooth and \(b_T\) embeds the plane. Two functions pulled back from \(Y\), whose differentials are independent on the plane, cut a smooth transverse curve germ. The whole positive-dimensional fiber is a closed subscheme of this regular one-dimensional germ with one-dimensional support, hence is that germ itself. Thus the full fiber is generically reduced on every component.

Its nilradical is consequently supported in dimension zero. If \(C_y=(F_y)_{\rm red}\), then
\[
H^1(F_y,\mathcal O_{F_y})=H^1(C_y,\mathcal O_{C_y}).
\tag{7.2}
\]
Normality of \(Y\) gives connected fibers, so \(C_y\) is connected and \(h^0(C_y,\mathcal O_{C_y})=1\). Top-degree base change gives the exact minimal-generator formula
\[
\boxed{
\dim_{\mathbf C}(\mathcal R_y/\mathfrak m_y\mathcal R_y)
=h^1(F_y,\mathcal O_{F_y})
=p_a(C_y).
}
\tag{7.3}
\]
In particular
\[
\boxed{\mathcal R_y=0\quad\Longleftrightarrow\quad p_a(C_y)=0.}
\tag{7.4}
\]
This is a statement about the full scheme fiber followed by Nakayama. It does not discard formal neighborhoods: if the fiber cohomology is zero, top-degree base change and Nakayama prove that no nonzero formal defect module remains. If it is nonzero, its length can strictly exceed its minimal number of generators. Thus the safe numerical inequality is
\[
\ell(\mathcal R_y)\ge p_a(C_y),
\]
not equality.

Combining (6.4) and (7.3), a reduced-base bad point lying on only one exceptional plane has \(p_a(C_y)=1\), although its local defect length can be larger. More generally the arithmetic genus is at most the number of exceptional planes through that point. The degree budget already gave a related inequality; the new content here is the cyclic or multi-generator local module presentation and the vanishing equivalence.

The criterion is for \(b_T\). It does not silently treat pre-existing \(H\)-null components of \(b_X\) as positive-degree components or infer their generic reducedness from intersection with \(E_X\).

## 8. What has and has not closed

The actual nontrivial fibers are now represented by complete source subschemes, not merely their reductions. Their half-canonical first cohomology vanishes, and all remaining untwisted defect is the explicit cokernel (6.1). The half-canonical section module is Cohen–Macaulay with exact Hilbert numerator (5.7), regardless of whether the first image is Cohen–Macaulay. Reduced base gives the full-fiber genus test (7.4) and a plane-supported local presentation.

These deductions do not force \(\mathcal R=0\), and even \(\mathcal R=0\) would not eliminate a nontrivial small \(K_{\mathcal X}\)-positive contraction. They do not force \(\Delta=0\), identify an integral movable source divisor of smaller complete volume, or establish the desired lower bound for the proper-quartic MMP threshold \(\tau\). All degrees in (7.1) are source-curve or exceptional-intersection degrees, not complete volumes of source divisors.

Thus no uniform \(V\)-bound, global Hodge bound, global birational boundedness, or deformation finiteness of all smooth models follows here. The progress is an exact restriction on the unresolved source-recovery defect inside this branch.

## Sources and verification

- Own work/finite-base-cubic-recovery.md, Sections 2–3, at commit 0a0d7f1ac5a367f9f1e647d6b3961bd53126953d: actual \(R_m|_{B_0}\)-surjectivity for every \(m\ge2\), with separate hypotheses and proof of the cubic quotient.
- Own work/curvilinear-small-image.md and work/small-fiber-source-curves.md at the same commit: ordinary-graph normality, \(K=2E\), smallness, reduced exceptional-plane embeddings, and whole Artin-plane fiber intersection budget. The last note supplied only the reduced source-fiber identification; Proposition 2.1 above strengthens it to the complete scheme.
- Pinned reference [section-atomic-serre-cohomology.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/section-atomic-serre-cohomology.md), blob abcd3d0edee89e1236d43af44ac5acac070d5166, read in full: (3.1), including the exact strict inequality and arbitrary scheme structures.
- [Stacks Project, Section 32.19, Base change in top degree](https://stacks.math.columbia.edu/tag/0EX2), Lemmas 32.19.1–32.19.2, read directly: proper fiber dimension at most one gives vanishing above degree one and arbitrary base change in degree one. [Lemma 37.72.2](https://stacks.math.columbia.edu/tag/0E7G) states explicitly the resulting neighborhood vanishing for \(R^1f_*\mathcal O\) when full-fiber \(H^1\) vanishes.
- [Jack Jeffries, Math 615: Local Cohomology](https://jack-jeffries.github.io/UM/LCnotes.pdf), Theorem 4.78, printed page 79, checked directly: the full section-module/sheaf local-cohomology comparison used in (5.5). The proof of the Cohen–Macaulay assertion here is given above rather than inferred merely from the symmetric numerator.

