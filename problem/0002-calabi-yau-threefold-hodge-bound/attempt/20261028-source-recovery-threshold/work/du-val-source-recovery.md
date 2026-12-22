# All-Chern input audit, one-canonical recovery, and complete multiples

Date: 2026-10-29 UTC. Continuation of the actual source-recovery attempt.

## 1. Status and exact scope

The historical input is stronger than the lc-general-section input used in the [previous residual-adjoint note](uniform-residual-adjoint-recovery.md). At pinned reference commit 535f63be490220aa2c32d32dcb444323f30d7892, the file

    research/calabi-yau-threefold-hodge-bounds/work/all-chern-canonical-section-normality.md

has blob SHA 4a74010a70ef6b9135bb7a54a13a82ba43cdf442. Its status line explicitly says that its source theorem is **pending separate mathematical review**. The new consequences below inherit that status; the normality theorem must not be relabelled as a published theorem.

The precise hypotheses of that inherited theorem are:

- \(X\) is a smooth strict projective CY threefold over \(\mathbb C\), with \(K_X\sim0\) and \(h^1(\mathcal O_X)=h^2(\mathcal O_X)=0\).
- No smooth model in its CY flop class admits a nontrivial fibration.
- \(H\) is the actual integral nef-big representative of the minimum positive movable volume in that flop class: \(H^3=V=\mu_{\rm mov}(X)\).
- \(V\ge730\), with the inherited minimum-selector, birationality, conductor and general-member proof chain adopted.

There is **no additional Chern inequality**. A general actual \(S\in|H|\) is integral, normal and Du Val. Its minimal resolution \(\nu:\Sigma\to S\) satisfies

\[
K_\Sigma=\nu^*(H|_S),\qquad K_\Sigma^2=V,\qquad
q(\Sigma)=0,\qquad p_g(\Sigma)=h^0(X,H)-1.
\]

The complete canonical map is birational, and the inherited note already proves that \(|2H|\) is free. This includes the actual retained-point regime \(m=\lfloor V^{1/4}\rfloor\ge51\).

### Audit of the input

The all-Chern note resolves the actual complete base ideal:

\[
a:Z\to X,\qquad a^*H=M+F,
\]

where \(M\) is free and big and \(F\) is exceptional because \(|H|\) has no fixed source prime. A smooth general \(T\in|M|\) has \(q(T)=0\) by Kawamata–Viehweg vanishing, duality and the divisor sequence. Choosing the source volume form makes \(K_Z\ge0\) exceptional. The degree-one equality

\[
H^0(Z,K_Z+M)=H^0(X,H)
\]

holds because complete \(H\)-sections vanish along \(F\), while adjoint sections descend on the isomorphism locus and extend across codimension two. Adjunction and strictness give \(p_g(T)=h^0(X,H)-1\). The corresponding integral Gorenstein slc divisor \(S\subset X\) has the same irregularity and geometric genus and nef-big canonical class. These are exactly the hypotheses of the inherited nef-big conductor-normality theorem.

The latter is in

    research/calabi-yau-threefold-hodge-bounds/work/nef-big-conductor-normality.md

with blob SHA 284c57c6ad56f57f0fcce7e363e7e317c10e8e60 at the same pinned commit. Its conductor/cusp and intersection proof remains a separate inherited research argument; the reduction above does not independently certify every step of that theorem. Its last paragraph explicitly points to the all-Chern extension, so importing only its earlier high-Chern application loses part of the pinned result.

## 2. Plt inversion sharpens every ordinary base discrepancy

Let \(\mathfrak b_H\) be the complete \(|H|\)-base ideal. For an exceptional divisorial valuation \(v\), let \(a_X(v)=A_X(v)-1\) be its **ordinary** discrepancy, and set \(b(v)=v(\mathfrak b_H)\).

**Proposition.** Under the all-Chern hypotheses,

\[
\boxed{b(v)\le a_X(v)\quad\text{for every exceptional divisorial }v.}
\tag{2.1}
\]

**Proof.** Fix a normal Du Val member \(S\in|H|\). It is klt. Plt inversion of adjunction makes \((X,S)\) plt near \(S\). If \(b(v)>0\), its centre lies in the base locus and hence in \(S\), so

\[
a_X(v)-v(S)>-1.
\]

Both terms are integers because \(X\) is smooth and \(S\) Cartier. Thus \(b(v)\le v(S)\le a_X(v)\). Valuations with zero base order cause no problem. There is no need to choose one member simultaneously attaining infinitely many base orders.

The primary proof was checked in Kollár, *Singularities of pairs*, arXiv:alg-geom/9601026v2, Theorem 7.5.1, PDF p. 43: for a normal \(X\), an irreducible Cartier \(S\), and effective \(\mathbb Q\)-boundary \(B\) with \(K_X+S+B\) \(\mathbb Q\)-Cartier, the pair \((X,S+B)\) is plt near \(S\) iff \((S,B|_S)\) is klt. Its connectedness proof is on the same page: <https://arxiv.org/pdf/alg-geom/9601026>. Here \(X\) is smooth, \(S\) Cartier, and \(B=0\). The statement also appears as Kollár–Mori Theorem 5.50 and in Höring–Secci, JIMJ 24 (2025), Theorem 2.7, PDF p. 6.

On a principalization, using the source-form representative \(K_Z=K_{Z/X}\ge0\), (2.1) gives

\[
\boxed{F\le K_Z,\qquad \sigma_H\ge1,\qquad
\mathcal J_X(\mathfrak b_H)=\mathcal O_X.}
\tag{2.2}
\]

If the base is nonempty, a log resolution computes

\[
\operatorname{lct}(\mathfrak b_H)
=\min_{b_i>0}\frac{a_i+1}{b_i}>1.
\tag{2.3}
\]

No uniform positive lower bound for \(\operatorname{lct}-1\) is asserted. For the empty base, use \(\sigma_H=\operatorname{lct}(\mathfrak b_H)=+\infty\).

This sharpens the previous \(F\le2K_Z\), \(\sigma_H\ge1/2\), and \(\operatorname{lct}\ge1\). The stronger input is the inherited Du Val theorem, not an unsupported upgrade of lc to plt.

## 3. The formerly proposed bad local strata are excluded

At the generic point of a base curve, the ordinary blowup has discrepancy one. Hence the generic complete-system order is exactly one. At a closed point, the ordinary point blowup has discrepancy two, so the complete-system order is at most two. Consequently:

\[
\boxed{\text{no generic curve order }2;\qquad
\text{no point order }3.}
\tag{3.1}
\]

The nonnormal general-\(H\) branch is excluded in this same exact minimum-selector regime. These conclusions cannot be transferred to arbitrary non-minimal nef-big polarizations or separated from the inherited conductor input.

If a base curve exists, its first blowup realizes \(a/b=1\), so \(\sigma_H=1\). The same conclusion holds if an original point has order two. These are conditional characterizations; no actual example realizing either configuration in the minimum-selector branch is supplied.

This does not prove \(|H|\) is free. A normal general surface may contain a fixed base curve of the ambient system while being generically smooth along it, and isolated base points remain possible from these arguments.

## 4. One canonical correction recovers the full source ring

Since \(K_Z-F\) is effective and exceptional,

\[
M+K_Z=a^*H+(K_Z-F).
\]

Normality of \(X\) and projection formula give an all-degree ring equality:

\[
\boxed{R(Z,M+K_Z)=R(X,H).}
\tag{4.1}
\]

The two-canonical correction previously used is unnecessary here. **Degree \(n\) in this ring is \(nM+nK_Z\).** It is not \(nM+K_Z\): the higher one-adjoint defects in the current note can still be positive.

For the actual reserve-twenty-one tuple, write

\[
\pi:T=\operatorname{Bl}_{\mathcal P}X\to X,\qquad
Q_\ell=\pi^*H-\ell E,\qquad
W=\operatorname{Bl}_{\mathcal P}Z.
\]

The marked-tuple theorem gives \(M_U=r^*M-mE\) and \(K_W=r^*K_Z+2E\). With \(p:W\to T\),

\[
M_U+K_W=p^*Q_{m-2}+r^*(K_Z-F),
\]

so

\[
\boxed{R(W,M_U+K_W)=R(T,Q_{m-2}).}
\tag{4.2}
\]

Base preservation identifies residual divisorial orders and multiplier ideals with the original ones. Thus \(\sigma_{\rm res}=\sigma_H\ge1\) and the residual coefficient-one multiplier ideal is trivial. The whole marked system still has \(\sigma_U=2/m\), attained at the marked divisors. The existing complete-volume formula therefore holds on the larger uniform interval

\[
\boxed{\operatorname{vol}_W(K_W+tM_U)
=t^3V-N\max\{tm-2,0\}^3\quad(0<t\le1).}
\tag{4.3}
\]

Rational parameters identify complete Veronese rings; real parameters follow by continuity. At \(t=1\), the full volume on the point blowup is \(V-N(m-2)^3\). Unloading the points recovers the original \(H\), with complete CY source volume \(V\). No second integral source class is produced. The old quartic-branch MMP threshold \(\tau\) is a different quantity; one cannot replace it by \(\sigma_H\).

## 5. Every complete multiple from degree two is free

The inherited note proves \(n=2\). The same argument extends to every integer \(n\ge2\).

**Proposition.** If \(X\) is smooth with \(K_X\sim0\), \(H\) is nef and big with \(H^3\ge5\), and \(|H|\) contains an integral normal Du Val member, then

\[
\boxed{|nH|\text{ is free for every integer }n\ge2.}
\tag{5.1}
\]

**Proof.** On the minimal resolution \(\nu:\Sigma\to S\), the canonical class is nef and \(K_\Sigma^2=H^3\ge5\). Reider's theorem applied to \(L=(n-1)K_\Sigma\) says a base point of \(|nK_\Sigma|\) would give an effective divisor \(C\) with either

\[
L C=0,\ C^2=-1,\quad\text{or}\quad
L C=1,\ C^2=0.
\]

In the first case \(K_\Sigma C=0\), and \(C(C+K_\Sigma)=-1\) violates adjunction parity. The second case is impossible by divisibility for \(n\ge3\); for \(n=2\), the value \(C(C+K_\Sigma)=1\) violates parity. Hence \(|nK_\Sigma|\) is free.

Normality gives \(\nu_*\mathcal O_\Sigma=\mathcal O_S\), and \(nK_\Sigma=\nu^*(nK_S)\). Complete sections descend and generate \(nK_S\). The vanishing \(H^1(X,(n-1)H)=0\) lifts all these sections to \(nH\), so \(nH\) is generated along \(S\). The \(n\)-th power of the section defining \(S\) is nonzero off \(S\), proving the assertion.

The precise Reider alternatives were checked in Lazarsfeld, *Lectures on linear series*, Theorem 2.1(i), PDF p. 7; the same parity/divisibility argument is in its pluricanonical application, pp. 8–9. Original publication: Reider, *Vector bundles of rank 2 and linear systems on algebraic surfaces*, Annals 127 (1988), 309–316, <https://doi.org/10.2307/2007055>. Proof exposition: <https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.LLS.pdf>.

The actual selector meets these hypotheses by the inherited all-Chern theorem. The existing all-degree complete-base transfer already gives

\[
\boxed{|nQ_m|\text{ is free for every integer }n\ge2.}
\tag{5.2}
\]

There is a direct proof that sharpens the tuple quantifier. **Every fixed tuple already satisfying the degree-one marked-base theorem and its original simultaneous full jets works for all \(n\ge2\)**; no new countable intersection is needed for this freeness conclusion.

Indeed, let \(A_{H,n}\) be the image of \(\operatorname{Sym}^nH^0(X,H)\). The triangular jet-multiplication lemma in degree-one-section-rings.md §3 gives surjectivity

\[
A_{H,n}\longrightarrow
\bigoplus_i H^n|_{q_i}\otimes
\mathcal O_{X,q_i}/\mathfrak m_{q_i}^{nm}.
\]

The lemma uses only the original full \(H\)-jets through degree \(m+2\). Its monomial products actually span through degree \(n(m+2)\), more than required here.

Fix \(x\in\operatorname{Bs}|H|\); the marks avoid this base. Since \(nH\) is free, choose \(s\in H^0(X,nH)\) with \(s(x)\ne0\). Use the displayed surjectivity to choose \(w\in A_{H,n}\) with the same order-\(nm\) marked jets. Then \(s-w\) lies in \(H^0(X,nH\otimes I_{\mathcal P}^{nm})\), while \(w(x)=0\) because every degree-one factor vanishes at \(x\). Thus \(s-w\) is nonzero at \(x\). Away from the original base and away from the marked planes, degree-one base preservation makes \(Q_m\) already free, so its products generate \(nQ_m\) there. It is also free on the marked planes by the available leading jets, and its \(n\)-th powers generate there. This proves (5.2) simultaneously for all \(n\ge2\) on the original tuple.

This sharpens the previous degree-four statement for these actual complete systems. It is not a claim for arbitrary special tuples outside the degree-one theorem's hypotheses and does not apply a CY theorem directly to the non-CY blowup. It says nothing about generation of the whole \(H^0(nH)\) by degree-one products or equality of the normalized degree-one ring with the full section ring.

## 6. Remaining scope and source locators

The highlighted local bad strata were already excluded by a pinned input underused in the last handoff. The new consequences are one-canonical ordinary discrepancy dominance, a trivial residual multiplier ideal, a uniform profile through \(t=1\), and complete-multiple freeness from degree two. They do not prove degree-one freeness, a uniform \(V\)-bound, a bound for the old \(\tau\), or a smaller integral source volume. Nothing here establishes global Hodge or birational boundedness, or deformation finiteness of all smooth models.

- Pinned all-Chern theorem: <https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/all-chern-canonical-section-normality.md>.
- Pinned conductor theorem: <https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/nef-big-conductor-normality.md>.
- Current assumption audit, marked-tuple base preservation, quadratic-normalization test §6, and uniform residual adjoint recovery §§3–4, through commit c8735e1fee12997e18e32d5ed267442083da3aa8.
- Höring–Secci PDF, Theorem 2.7: <https://www.cambridge.org/core/services/aop-cambridge-core/content/view/DAE7545205334638AA4AE4F26CB60672/S1474748024000604a.pdf/fano-fourfolds-with-large-anticanonical-base-locus.pdf>.
- Kollár, *Singularities of pairs*, Theorem 7.5.1 and its proof, PDF p. 43: <https://arxiv.org/pdf/alg-geom/9601026>.
- Kollár–Mori, Chapter 5, Theorem 5.50: <https://www.cambridge.org/core/books/abs/birational-geometry-of-algebraic-varieties/singularities-of-the-minimal-model-program/12C833582BD42D6DFD60633A794D37C8>.
- Reider publication and Lazarsfeld proof exposition are linked in §5.
