# Finite bases, primitive cubics, and the actual adjoint recovery space

Date: 2026-10-29 UTC. Sixth continuation. Status: complete new deductions under the stated inputs, pending independent mathematical review. All statements below concern the same Hodge-bound unit. The new identities are conditional on the actual selector sector audited in the attempt. They do not construct a nonempty minimum-selector example.

## 1. Scope and notation

Let \(X\) be the smooth strict projective CY threefold of the current nonfibred smooth-flop sector, and let \(H\) be its actual nef-big integral minimum selector. Write
\[
R=\bigoplus_{n\ge0}R_n,\quad R_n=H^0(X,nH),\quad
V=H^3,\quad r=h^0(X,H).
\]
The complete first map is birational onto its three-dimensional image and has no fixed prime. On a principalization,
\[
p^*H=M+F,\quad d=M^3,\quad \Delta=V-d,\quad \eta=K_ZM^2.
\]
We retain the established adjoint formula
\[
\delta_n=h^0(nH)-h^0(K_Z+nM)
=\binom n3\Delta+\binom n2\delta_2.
\tag{1.1}
\]
The all-Chern Du Val input is an internal pending-review result. Its use to obtain free \(2H\), and the independent local implication
\[
\delta_2=0
\iff I=\mathcal O_X\ \text{or}\ I_p=(x,y,z^{k_p})\text{ at finitely many points},
\tag{1.2}
\]
have already been separated in the attempt's curvilinear-adjoint-equality.md. In this branch
\[
\Delta=\ell(B)=\sum k_p,\quad
\mathcal J(I^n)=I^{\max(n-2,0)},\quad
\delta_n=\Delta\binom n3.
\tag{1.3}
\]
Here \(B=V(I)\) is the **raw** complete degree-one base scheme.

All finite-base ring arguments below can be carried out directly on \(X\): nef-big vanishing and Serre duality give \(H^1(X,kH)=H^2(X,kH)=0\) for every integer \(k\), and general triples have finite intersection. Equivalently, they apply on the Cartier ample model \(f:X\to Y\), \(H=f^*A\). If \(B\) is finite, \(I_X=I_Y\mathcal O_X\) implies that \(f\) is an isomorphism near its support: every fiber over an ample-model base point is contained in the finite source base, and a proper birational morphism to a normal variety is an isomorphism over a neighborhood of a finite fiber. Thus finite-base lengths and local parameter ideals are unchanged. Neither this passage nor the following ring calculations changes the source divisor \(H\).

For primitive generators write
\[
q_3=\dim R_3/(R_1R_2),\qquad
q_4=\dim R_4/(R_1R_3+R_2^2).
\]
These quotients are not the normalized first-image defects \(\epsilon_n\). The cubic subalgebra \(\mathbf C[R_1,R_2,R_3]\) is not the normalized ring of the first degree-one image.

## 2. The finite-base theorem and the high-Chern scope check

The pinned historical birational-finite-base-quadratic-freeness.md proves, under CY vanishing, finite base, and a birational first map:

1. \(R_2\to H^0(B,2H)\) is surjective.
2. \(R\) is generated in degrees at most three.
3. \(R_n/(R_1R_{n-1})\simeq H^0(B,nH)\) for every \(n\ge4\).
4. If a residual complementary linear section \(\Gamma\subset\mathbf P^{r-4}\) is in linear general position and \(d=\ell(\Gamma)\ge r-2\), then restriction gives
   \[
   R_3/(R_1R_2)\ \xrightarrow{\sim}\ H^0(B,3H).
   \tag{2.1}
   \]

The historical document verifies the last degree condition in its high-Chern application. It does **not** limit the theorem itself to high Chern. In the present curvilinear branch that degree condition follows directly from the same trace calculation, without importing the high-Chern bound on \(r\) or the length-five budget.

Choose three sufficiently general \(s_1,s_2,s_3\in R_1\). At every curvilinear base point these generate \(I_p\), by Nakayama and invertibility of a general \(3\times3\) coefficient matrix on \(I_p/\mathfrak m_pI_p\). Their finite complete intersection therefore splits as
\[
T=B\sqcup\Gamma,\qquad \ell(T)=V,\qquad \ell(\Gamma)=d.
\tag{2.2}
\]
The residual \(\Gamma\) is a reduced general complementary section of the first image, contained in the open where the birational map is an isomorphism. It spans \(\mathbf P^{r-4}\). General complementary sections are in linear general position in characteristic zero; the primary source below states precisely this.

Set \(F_n=\operatorname{im}(R_n\to H^0(T,nH))\). The Koszul resolution for the three sections, with CY vanishing and Serre duality, gives
\[
\dim F_1=r-3=:a,\qquad
F_2=F_1^\perp,\qquad
F_3=\ker\bigl(\operatorname{Tr}:H^0(T,3H)\to\mathbf C\bigr),
\tag{2.3}
\]
where \(\omega_T\simeq\mathcal O_T(3H)\) and the degree-one/degree-two trace pairing is perfect. Also \(F_n=H^0(T,nH)\) for \(n\ge4\). The degree-one kernel is the span of \(s_1,s_2,s_3\); the degree-three kernel is \(\sum_i s_iR_2\).

Orthogonality in (2.3) follows because global cubics have trace zero. Equality follows from \(\dim F_1=r-3\) and \(\operatorname{codim}F_2=r-3\), the latter being the Serre dual of the inclusion \(\langle s_1,s_2,s_3\rangle\subset R_1\) in the degree-two Koszul sequence.

Since \(T_{\rm base}=B\), all of \(F_1\) vanishes on \(B\). Restriction identifies \(F_1\) with a subspace \(U\subset H^0(\Gamma,H)\simeq\mathbf C^d\) of dimension \(a\). Its injectivity is the spanning assertion. Hence \(d\ge a\). If \(d=a\), then \(U=\mathbf C^d\), and (2.3) forces \(F_2|_\Gamma=0\). This contradicts \(F_1^2\subset F_2\), since a nonzero coordinate of an element of \(U\) has nonzero square. Thus
\[
\boxed{d\ge a+1=r-2.}
\tag{2.4}
\]
This is the missing scope check needed to use the historical exact cubic quotient in the current low-Chern branch. It uses the actual parameter-ideal base, not an invented Hilbert table.

## 3. Direct proof of the exact cubic quotient in this branch

Choose trivializations over the finite schemes. The trace pairing on \(\Gamma\) is diagonal and perfect, and (2.3) becomes
\[
F_1=(0,U),\qquad
F_2=H^0(B,2H)\oplus U^\perp.
\]
Let \(U\cdot U^\perp\) denote the span of products in \(H^0(\Gamma,3H)\). Its annihilator under trace is
\[
\mathcal M_\Gamma=\{v\in H^0(\Gamma,\mathcal O_\Gamma):vU\subset U\}.
\tag{3.1}
\]
Indeed, \(\operatorname{Tr}(vuv')=0\) for all \(u\in U,v'\in U^\perp\) is exactly \(vU\subset U\).

Every evaluation vector on \(\Gamma\) is an eigenvector of the dual endomorphism of \(U\) induced by \(v\). Choose \(a\) evaluation vectors as a basis. By (2.4) there is one more. Linear general position says every coordinate of this additional vector in that basis is nonzero. Its eigenvector property makes all basis eigenvalues equal. Consequently \(\mathcal M_\Gamma=\mathbf C\), and finite-dimensional duality gives
\[
U\cdot U^\perp=\ker\operatorname{Tr}_\Gamma.
\tag{3.2}
\]
The cubic Koszul kernel is already contained in \(R_1R_2\), so
\[
R_3/(R_1R_2)
=F_3/(F_1F_2)
=\ker\operatorname{Tr}_{B\sqcup\Gamma}/(0,\ker\operatorname{Tr}_\Gamma).
\]
Restriction to \(B\) identifies this last quotient with \(H^0(B,3H)\): any prescribed data on \(B\) can have its trace canceled by data on nonempty \(\Gamma\). This proves (2.1), including its canonical realization by restriction.

The finite-base proof of generation in degree at most three is also simple here. For \(n\ge5\), \(F_{n-1}\) is the whole finite section space, and \(F_1F_{n-1}\) is exactly the space supported on \(\Gamma\); the evaluations of \(U\) have no common zero there. For \(n=4\) and \(B\ne\varnothing\), projection \(F_3\to H^0(\Gamma,3H)\) is surjective because one can adjust the trace on \(B\). The same conclusion follows. If \(B=\varnothing\), \(r\ge5\) gives \(\dim U\ge2\); the annihilator of \(U\ker\operatorname{Tr}_\Gamma\) consists of multipliers \(v\) with \(vU\subset\mathbf C\), which is zero. A multiplier with a zero coordinate must vanish because \(U\) has no common zero; an everywhere nonzero multiplier preserves \(\dim U\ge2\). We obtain
\[
R_n/(R_1R_{n-1})\simeq H^0(B,nH)\quad(n\ge4).
\tag{3.3}
\]
Restriction in every degree at least two is surjective. Products of restrictions of degrees \(2\) and \(n-2\) span \(H^0(B,nH)\): choose a degree-two section invertible on every component. Hence
\[
R_n=R_1R_{n-1}+R_2R_{n-2}\quad(n\ge4),
\]
which proves generation by \(R_1,R_2,R_3\). Thus \(q_4=0\), while \(q_3\) need not vanish.

## 4. New exact identification with the adjoint recovery space

Restriction (2.1) identifies the actual kernel, not just its dimension:
\[
R_1R_2=H^0(X,3H\otimes I).
\tag{4.1}
\]
The established curvilinear multiplier identity is \(\mathcal J(I^3)=I\). The log-resolution definition and projection formula give
\[
H^0(Z,K_Z+3M)=H^0(X,3H\otimes\mathcal J(I^3)).
\]
Therefore
\[
\boxed{
R_1R_2=H^0(X,3H\otimes I)=H^0(Z,K_Z+3M),\qquad
q_3=\ell(B)=\Delta=\delta_3.
}
\tag{4.2}
\]
Every missing one-adjoint cubic is exactly a primitive cubic generator of the full source ring. This specifies the same subspace of \(H^0(3H)\), strengthening the numerical identity \(\delta_3=\Delta\).

It does not identify \(R\) with the normalized degree-one image ring. Primitive cubics record the finite base, and the separate normalized defect \(\epsilon_2\) remains positive whenever \(B\ne\varnothing\).

### A wider finite-base decomposition

Suppose now only that the base is finite, and retain the historical exact-cubic hypotheses \(d\ge r-2\) and linear general position explicitly. Let \(Q_p\subset I_p\) be the parameter ideal cut out by three general sections. The actual complete intersection splits into its base-supported components and its residual \(d\) reduced points. Thus
\[
\Delta=\sum_p\ell(\mathcal O_{X,p}/Q_p),\qquad
q_3=\ell(B)=\sum_p\ell(\mathcal O_{X,p}/I_p),
\]
and
\[
\Delta-q_3=\sum_p\ell(I_p/Q_p)\ge0.
\tag{4.3}
\]
For sufficiently general triples the first length is also \(e(I_p)\), but (4.3) needs no reduction theorem: it follows from the actual finite complete intersection. Equality holds exactly when all raw local ideals \(I_p\) are parameter ideals.

Skoda's theorem on the smooth threefold gives
\[
\mathcal J(I^3)=I\,\mathcal J(I^2)\subset I.
\tag{4.4}
\]
Consequently the actual subspaces satisfy
\[
H^0(Z,K_Z+3M)\subset R_1R_2=H^0(X,3H\otimes I).
\]
Using (1.1) and (4.3),
\[
\boxed{
\dim\frac{R_1R_2}{H^0(Z,K_Z+3M)}
=\delta_3-q_3
=\sum_p\ell(I_p/Q_p)+3\delta_2.
}
\tag{4.5}
\]
This decomposes cubic adjoint recovery loss into the raw parameter-reduction loss and the quadratic multiplier loss. Under the current free-double hypothesis, equality of these two cubic subspaces is equivalent to \(\delta_2=0\), hence to the already proved curvilinear classification. Equality forces both nonnegative terms in (4.5) to vanish; the converse uses (1.3).

This is an actual finite-base statement with explicit hypotheses. A formal Artin algebra or numerical Hilbert function alone is not an example of a CY minimum selector.

## 5. Recovering the finite base algebra from degrees two and four

In the curvilinear branch, put
\[
A=R/(R_1),\qquad A_n=R_n/(R_1R_{n-1}).
\]
By (2.1) and (3.3),
\[
A_n\simeq H^0(B,nH)\quad(n\ge3),\qquad
A_2\twoheadrightarrow H^0(B,2H).
\tag{5.1}
\]
Let \(q\in R_2\) restrict to an invertible section on every component of \(B\), and let \(\bar q\in A_2\). Define
\[
m_q:A_2\longrightarrow A_4,\qquad K=\ker m_q.
\]
Compatibility of restriction with multiplication, the isomorphism \(A_4\simeq H^0(B,4H)\), and invertibility of \(q|_B\) give
\[
K=\ker\{A_2\to H^0(B,2H)\},\qquad
m_q:A_2/K\xrightarrow{\sim}A_4.
\tag{5.2}
\]
Define on \(A_2/K\)
\[
[u]\star[v]=m_q^{-1}(uv),
\tag{5.3}
\]
with product \(uv\) taken in \(A_4\). This is well-defined: \(K\) restricts to zero on \(B\), and restriction is an isomorphism in degree four. Under \(u\mapsto u|_B/q|_B\), it becomes ordinary multiplication in \(H^0(B,\mathcal O_B)\), with unit \([\bar q]\). Hence
\[
\boxed{
(A_2/K,\star)\simeq H^0(B,\mathcal O_B)
\simeq\prod_{p\in B}\mathbf C[z]/(z^{k_p}).
}
\tag{5.4}
\]
This recovers every curvilinear thickness, not merely support or total length, from actual degree-two and degree-four multiplication. It can audit proposed examples or family computations claiming to realize this branch.

There is a finite-length part that should not be discarded. If \(q_2=\dim A_2\), then \(\dim K=q_2-\Delta\). Every positive-degree element of \(A\) annihilates \(K\): the products lie in degrees at least four and restrict to zero on \(B\). Multiplication by \(q\) is an isomorphism \(A_n\to A_{n+2}\) for \(n\ge3\), and
\[
\operatorname{Hilb}_A(t)=1+q_2t^2+\frac{\Delta t^3}{1-t}.
\tag{5.5}
\]
Do not identify \(A_4\) with the primitive quartic quotient. It can be nonzero even though \(q_4=0\), since products from \(R_2^2\) supply it.

For \(B\ne\varnothing\), the largest local Loewy length in (5.4) is \(k_{\max}\), and the established local calculation reads \(\operatorname{lct}(I)=2+1/k_{\max}\). This base-ideal threshold is not the historical proper-quartic MMP threshold \(\tau\).

## 6. A sharper general quartic budget

The neighboring pinned canonical-quartic-fixed-quotient.md and canonical-degree-cycle-cohomology.md prove, with their own pending-review status, for
\[
|K_\Sigma|=|N|+Z_0,\qquad a=K_\Sigma Z_0,
\]
that
\[
q_4\le h^1(\mathcal O_{Z_0})\le a.
\tag{6.1}
\]
The current canonical-surface audit gives
\[
\Delta=a+b+Q,\qquad
\delta_2=a+\frac b2+\frac12\sum_i b_i(b_i-1),
\]
where \(b=NZ_0\ge0\), \(Q=\sum_i b_i^2\ge0\), and \(N^2=d+Q\). Hence \(q_4\le a\le\delta_2\). Hodge index gives
\[
(V-a)^2=(K_\Sigma N)^2\ge VN^2\ge Vd.
\]
As \(K_\Sigma N=V-a\ge0\),
\[
\boxed{
q_4\le\min\{\delta_2,\ V-\sqrt{V(V-\Delta)}\}
=\min\left\{\delta_2,\frac{\Delta}{1+\sqrt{1-\Delta/V}}\right\}.
}
\tag{6.2}
\]
The actual \(\Delta<26m^3\), \(m=\lfloor V^{1/4}\rfloor\ge51\), implies
\[
q_4<\frac{26}{1+5/\sqrt{51}}\,V^{3/4}
=(51-5\sqrt{51})V^{3/4},\qquad
q_4\le(13+o(1))V^{3/4}\quad(V\to\infty).
\tag{6.3}
\]
This sublinear primitive-quartic budget improves the earlier low-Chern bound expressed through a potentially linear negative Chern gap. It does not bound \(V\), and the degree-two part can remain large.

The fixed-cycle theorem also writes \(R=S+\sum_{j=1}^{q_4}S w_j\), with \(S=\mathbf C[R_1,R_2,R_3]\) and \(\deg w_j=4\). Thus (6.2) controls this module presentation. It does not identify \(S\), or its normalization, with the normalized degree-one image ring.

## 7. Consequences and exact limitations

The finite-base branch now has a precise actual obstruction:
\[
q_3=\Delta=\delta_3,\qquad
R_1R_2=H^0(K_Z+3M),\qquad R\text{ generated in degrees }\le3.
\]
Its finite algebra can be reconstructed from actual multiplication, and the cubic recovery loss outside the curvilinear locus has the exact nonnegative decomposition (4.5).

Low-degree generation and a free multiple neither eliminate \(B\) nor bound \(V\). A nonempty base would require \(\Delta\) primitive cubics, compatible with the present \(\Delta=O(V^{3/4})\) estimate; no realization is asserted. The free or very ample multiples obtained from this ring have complete source volume \(8V\) or \(216V\), not sublinear volume. There is no new integral movable source class, no \(\tau\ge aV^{-\gamma}\) estimate with \(\gamma<1/12\), and no global Hodge/birational boundedness. Closing this single finite-base branch would remain different from deformation finiteness of all smooth models.

## Sources and audit trail

Reference pin: TheorySwampland/calabi-yau-threefold@535f63be490220aa2c32d32dcb444323f30d7892, all under research/calabi-yau-threefold-hodge-bounds/work/.

- birational-finite-base-quadratic-freeness.md, blob f689047a07f448f44faa982be91dc017dfb30741. Read in full: exact finite-base cubic quotient and its residual-degree condition, cubic generation, and projectively normal sixth multiple.
- free-double-quartic-generation.md, blob 51d87efd3e0cc7e421b7a798fbd4ffd4b5ebc58e. Read in full: generation in degrees at most four under free double. It does not identify the normalized degree-one ring with the full ring.
- finite-base-multiplication-and-deformation.md, blob b5e46e2f34b1aaec0dcc26b0620505daa3189c2b. Read: degree-four refinement and higher-degree restriction quotient.
- thick-base-flat-persistence-classification.md, blob 08095190a1a33b7d9adec2b6e088b634da04cfd8. Read: parameter-component quadratic separation and exact trace calculation. Its length-five smoothing results are not imported.
- canonical-quartic-fixed-quotient.md, blob 4e474e24635bb3ab8fc8c5ff478036c4b165cfc9, and canonical-degree-cycle-cohomology.md, blob fec01bf1d278079cba91e00b6e56341f99f47754. Read: fixed-cycle description and aggregate \(q_4\le a\) bound. Their pending-review status remains explicit.
- low-chern-quartic-ring-interface.md, blob 02978126a3d1e0877b4e1c84ae0419587afa2ddf. Read: earlier low-Chern quartic count and module presentation.
- E. Ballico, *Subsets of a projective variety \(X\subset\mathbf P^n\) spanning a given \(P\in\mathbf P^n\)*, proof of Lemma 1, printed p. 5: general complementary linear sections are reduced and in linear general position. Primary PDF: https://ajms.ksu.edu.sa/sites/ajms.ksu.edu.sa/files/imce_images/subsets-of-a-projective-variety-x-pn-spanni_2012_arab-journal-of-mathematica.pdf . The initial direct PDF open timed out; the primary PDF was subsequently opened successfully in the root review, including the precise linear-general-position statement.
- R. Lazarsfeld, *A short course on multiplier ideals*, Theorem 3.13 and proof through Theorem 3.15, printed pp. 21–22: \(\mathcal J(I^m)=I\mathcal J(I^{m-1})\) for \(m\ge\dim X\). Author PDF read directly: https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.PCMI.Short.Course.MI.pdf .

