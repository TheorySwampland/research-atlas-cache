# Vertical base defects give an actual relative marking selector

Date: 2026-10-29. Status: a geometric consequence of the localized base-ideal analysis. For a fixed projective Calabi–Yau fibration, an exact support/Chern condition gives an honest relative minimal model, a finite set of possible base centres, and an actual re-marking into a finite atlas. The relative finiteness theorem is due to Kawamata; the support criterion and its use for the original-system lc question are the deductions here.

No finite relative birational group is assumed. The result controls an exact relative sector; it does not assert that a neighborhood of its fibration face is covered by that sector.

## 1. The support to be tested

Fix a smooth strict projective Calabi–Yau threefold \(Z\), a very ample integral divisor \(H\), and a projective surjective morphism with geometrically connected fibres

\[
f:Z\longrightarrow W,
\qquad W\text{ normal projective},\qquad 1\le\dim W\le2.
\tag{1}
\]

Choose a very ample integral divisor \(A\) on \(W\), and put \(L=f^*A\). For a marked smooth projective model \(\phi:X\dashrightarrow Z\), let \(\mathfrak b_\phi\) be the base ideal of the complete system \(|\phi^*H|\). Resolve the ideal and its induced map:

\[
p:Y\longrightarrow X,\qquad r:Y\longrightarrow Z,\qquad
p^*\phi^*H=r^*H+F_\phi,\qquad
\mathfrak b_\phi\mathcal O_Y=\mathcal O_Y(-F_\phi).
\tag{2}
\]

Take \(p\) to be an isomorphism outside the base locus. Since the marking is small and \(H\) is very ample, \(F_\phi\) is effective and exceptional over both marked models. Define the closed seed support

\[
B_\phi=r(\operatorname{Supp}F_\phi)\subset Z.
\tag{3}
\]

It is a finite union of curves and points, and is unchanged by further resolution. The condition needed below is

\[
\boxed{\dim f(B_\phi)\le0.}
\tag{4}
\]

Thus **every curve component** of this support must be contracted to a point by \(f\). In base dimension two, the weaker statement that \(f(B_\phi)\) is a proper subset of \(W\) does not suffice: that image could contain a curve. The finite set in (4) is allowed initially to depend on the marking.

This is a condition on the actual fixed part of the original transported complete system. It does not concern the conductor or normality of a transformed surface.

## 2. A support extension lemma

**Lemma.** If (4) holds, the rational map \(f\circ\phi\) extends to a morphism

\[
h:X\longrightarrow W,\qquad h\circ p=f\circ r.
\tag{5}
\]

**Proof.** A fibre of \(p\) outside the base locus is a single point. If \(x\) belongs to the base locus, every generator of \(\mathfrak b_\phi\) vanishes at \(x\), hence its pullback vanishes on the whole fibre \(p^{-1}(x)\). The invertible ideal identity in (2) therefore gives

\[
p^{-1}(x)\subseteq\operatorname{Supp}F_\phi.
\tag{6}
\]

The fibres of the proper birational map \(p\) are connected because \(X\) is normal. Their images under \(f\circ r\) are connected subsets of the finite set \(f(B_\phi)\), so are single points. Thus \(f\circ r\) is constant on every fibre of \(p\).

For an explicit algebraic descent, take the reduced image \(\Gamma\) of
\((p,f\circ r):Y\to X\times W\). The projection \(\Gamma\to X\) is proper, birational and has one-point fibres. It is consequently finite. Since \(X\) is normal, a finite birational map from the integral \(\Gamma\) is an isomorphism. Its inverse graph gives (5). \(\square\)

The descended morphism is projective because \(X\) and \(W\) are projective; its fibres are geometrically connected because the generic fibre agrees birationally with that of \(f\), and Stein factorization has the same normal base \(W\). Since \(K_X\sim0\), it is a relative minimal Calabi–Yau model of \(f\).

This lemma supplies the missing global morphism from support data. It does not try to extend a formal local automorphism to a global selfmap.

## 3. An exact Chern contact criterion

Let \(c_\phi\) be the transported Chern covector on \(N^1(Z)\), and \(c_0=c_2(Z)\). Use the actual-wall identity recalled in [dual-selection.md](dual-selection.md):

\[
c_\phi-c_0
=2\sum_{\beta\in I_\phi}w_\beta\beta,
\qquad w_\beta\in\mathbb Z_{>0}.
\tag{7}
\]

Each \(\beta\) is a primitive actual wall class, oriented by \(H\beta>0\), and \(I_\phi\) is the finite inversion set of the marked chamber. A positive multiple of each such \(\beta\) is effective on the seed: the coefficientwise GW argument identifies a positive exceptional coefficient with a seed coefficient, which requires a nonempty seed stable-map space. Therefore the seed nef class \(L\) satisfies \(L\beta\ge0\).

In particular,

\[
\boxed{
k_f(\phi):=
\frac{c_\phi(L)-c_0(L)}2
=\sum_{\beta\in I_\phi}w_\beta(L\beta)
\in\mathbb Z_{\ge0}.
}
\tag{8}
\]

**Exact relative-sector theorem.** The following conditions are equivalent.

1. The actual base-defect support satisfies \(\dim f(B_\phi)\le0\).
2. The rational composition \(f\circ\phi\) is a morphism \(h:X\to W\).
3. The Chern excess in the fibration direction vanishes:
   \[
   c_\phi(L)=c_0(L),\quad\text{equivalently }k_f(\phi)=0.
   \tag{9}
   \]
4. Every wall in the \(H\)-directed inversion set is \(L\)-trivial:
   \[
   L\beta=0\qquad(\beta\in I_\phi).
   \tag{10}
   \]

**Proof.** The lemma proves \(1\Rightarrow2\). Formula (8) and positivity of its weights give \(3\Leftrightarrow4\).

For \(4\Rightarrow2\), take an \(H\)-positive reverse history from \(Z\) to \(X\). Initially \(L=f^*A\). At each step the \(L\)-degree of every contracted curve is zero. As \(A\) is ample, the current morphism to \(W\) contracts every such curve. It is constant on the connected fibres of that small contraction, descends to its target, and hence also gives a morphism from the flopped model to \(W\). Induction shows that the entire history is over \(W\), and proves condition 2.

For \(2\Rightarrow1,3\), direct relative flops on \(X/W\) using the transform of \(H\). The relatively ample endpoint is \(Z/W\). Such a finite relative history is supplied by [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, Theorem 2.3](https://arxiv.org/pdf/alg-geom/9701006); the smooth-intermediate statement is the same threefold flop input used throughout the reference. Each small exceptional locus is a finite union of curves mapping to finitely many points of \(W\). The pullback defects telescope along this history, so their seed images, and therefore \(f(B_\phi)\), lie in a finite union of those point sets. Every relative wall is \(L\)-trivial, and the Chern transformation formula gives (9). \(\square\)

The use of a relative history in the last implication is legitimate: the transform of \(H\) is relatively movable, and its relative section algebra has \(Z\) as its relatively ample model. The theorem does not assume that an arbitrary history was already over \(W\).

There is consequently an integral gap:

\[
f\circ\phi\text{ not a morphism}
\quad\Longrightarrow\quad
c_\phi(L)\ge c_0(L)+2.
\tag{11}
\]

An inequality \(c_\phi(L)<c_0(L)+2\) already tests the exact relative sector. Merely having a normalized Chern form approach a contact face does not imply this unscaled inequality.

## 4. A finite set of base centres for the whole relative sector

Kawamata's same paper proves finite chamber and contraction-face orbits for a Calabi–Yau threefold over a positive-dimensional base: Theorem 3.6 applies when \(\dim W=2\), and Theorem 4.4 when \(\dim W=1\). The first part of his Conjecture 1.12(2), proved there, means finitely many ordinary relative minimal models up to isomorphism over \(W\). Lemma 1.15 passes from finitely many birational-group orbits of primitive birational faces to finitely many automorphism-group orbits on a fixed model.

Choose representatives

\[
h_a:Y_a\longrightarrow W,\qquad
\alpha_a:Y_a\dashrightarrow Z
\quad(1\le a\le t)
\tag{12}
\]

for the smooth relative model types, with markings over \(W\). On each \(Y_a\), choose finitely many representatives of the
\(\operatorname{Aut}(Y_a/W)\)-orbits of its relative extremal **flopping** contractions. Let \(P_f\subset W\) be the union of the images of all exceptional curves in these finitely many representative contractions.

Each representative small contraction has only finitely many exceptional curves, and all are vertical over \(W\). Thus \(P_f\) is finite.

**Uniform base-centre proposition.** For every marking satisfying the equivalent conditions of Section 3,

\[
\boxed{f(B_\phi)\subseteq P_f.}
\tag{13}
\]

**Proof.** Factor \(\phi\) into relative flops. Each intermediate smooth model is isomorphic over \(W\) to one of the \(Y_a\). Transport the next flopping contraction to that representative; its face lies in one of the finitely many chosen automorphism orbits. Both the isomorphism and the automorphism act over the identity of \(W\), so they leave the base image of the exceptional curves unchanged. That image belongs to \(P_f\). Every step of the history is therefore an isomorphism over \(W\setminus P_f\). Telescoping its effective pullback defects proves (13). \(\square\)

This strengthens the model-dependent finite image required by the extension lemma to one fixed finite set of base points for **all** relative markings.

If \(f\) is an equidimensional elliptic fibration over a surface, \(f^{-1}(P_f)\) is a fixed finite union of curves, and every \(B_\phi\) in the relative sector is contained in that union. For a fibration over a curve, \(f^{-1}(P_f)\) consists of finitely many whole surface fibres; it must not be called a finite set of seed curves. The same distinction is necessary for a nonequidimensional morphism to a surface.

Finite support does not by itself bound arbitrary-marking thresholds. The relative sector may still contain infinitely many marked chambers. The next step uses actual relative selfmaps to select markings.

## 5. Constructing the re-marking and the actual lc member

For the finite atlas (12), choose an \(H\)-directed history for each \(\alpha_a\), and record its first virtual moment \(S_a\). Set

\[
B_f=\max_{1\le a\le t}S_a,\qquad
\varepsilon_f=
\begin{cases}
1,&B_f=0,\\[1mm]
\min\{1,5/(16B_f)\},&B_f>0.
\end{cases}
\tag{14}
\]

These are finitely many actual histories and their recorded intersection data. Their finiteness comes from the relative model theorem; no positive threshold infimum is assumed.

Let \((X,\phi)\) satisfy the conditions of Section 3. Choose an isomorphism over \(W\),
\(u:X\to Y_a\), from its ordinary relative type. Then

\[
g=\alpha_a\circ u\circ\phi^{-1}
\in\operatorname{Bir}(Z/W),
\qquad
\phi'=g\circ\phi=\alpha_a\circ u.
\tag{15}
\]

This is an actual global selfmap of the fixed seed, and it changes only the marking of the given smooth model \(X\).

The [actual-member construction](local-refinement.md) applied to the finite atlas gives a member of the **original unscaled system**

\[
\boxed{
T\in|\phi'^*H|,
\qquad (X,\varepsilon_fT)\ \text{log canonical}.
}
\tag{16}
\]

One fixed very general smooth \(S\in|H|\) may be used throughout, by [common-hyperplane.md](common-hyperplane.md):
\(T=u^{-1}_*(\alpha_a^{-1}{}_*\!S)\).
The transformed member may be nonnormal. The coefficient in (14) depends on the chosen finite relative atlas, hence on the fixed data \((Z,H,f)\); it is independent of \(X\), of the input marking, and of its original threshold.

In particular, all ordinary smooth models admitting **some** marking with \(k_f=0\) form a finite set. The proof works with infinite \(\operatorname{Bir}(Z/W)\). It neither requires a finite relative group nor asserts that its elements act regularly on the seed.

### A small birational contraction

If instead \(f:Z\to W\) is a fixed projective small birational contraction, the same support and Chern proof applies. Kawamata's Theorem 2.5 gives finitely many marked relative models; here \(\operatorname{Bir}(Z/W)=\{1\}\). Thus support inside fibres of one supplied global small contraction already gives an actual coefficient for the original markings. Local completed contraction theory is compatible with this conclusion, but local contractions at separate centres have not been assumed to glue to such a global \(f\).

## 6. Consequence for genuine threshold escape

Fix \(f\) as in (1), and suppose \(X_n\) are pairwise nonisomorphic smooth models. Only finitely many can belong to the relative sector selected above. Therefore, for all sufficiently large \(n\), **every** marking \(\phi:X_n\dashrightarrow Z\) has

\[
\boxed{
\dim f(B_\phi)=1,\qquad
c_\phi(L)\ge c_0(L)+2.
}
\tag{17}
\]

So genuine escape cannot be supported only on vertical curve configurations for this fixed fibration. It must include a base-defect curve whose image under \(f\) is a curve. For any supplied finite list of fibrations, the statement holds for every one of them after discarding finitely many models.

The [local high-degree witness](valuation-selection.md) gives a different, simultaneous restriction: at a valuation computing a divergent threshold cost, some visible inversion wall has arbitrarily high \(H\)-degree. Equation (17) does not assert that this particular computing valuation, or that high-degree wall, is horizontal. A bounded horizontal correction could coexist with a large vertical correction before re-marking; excluding that mixed behavior needs another argument.

For K3 fibrations, [fibre-chern-selection.md](fibre-chern-selection.md) treats the stronger bounded-fibre-Chern condition. The equality sector above is its zero-horizontal-cost case, while the present support extension and finite-centre result apply also to elliptic and abelian fibrations.

No assertion is made that every smooth model of an arbitrary seed can be marked into one of these relative sectors. Such coverage would be an additional global geometric result. The selected sector concerns one fixed birational class and supplies no bounded representatives across all classes, nor the missing implication to global smooth deformation finiteness.
