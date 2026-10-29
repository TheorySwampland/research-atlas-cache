# A width-independent discrepancy bound from the general elephant

Date: 2026-10-28. Status: new local construction for every smooth simple threefold flop, and a global consequence for a supplied directed history of such flops. The argument uses actual sections and inversion of adjunction. The companion complete-local refinement addendum supplies the separate extension to reducible original contractions. The partial-surface identification, exceptional-cycle sign, inversion of adjunction and cancellation of the auxiliary multiple were checked within this batch.

## Local statement

Let

\[
X_-\xrightarrow{f_-}W\xleftarrow{f_+}X_+
\tag{1}
\]

be a smooth simple threefold flop near its contracted point. The exceptional sets are the irreducible smooth rational curves \(C_-\) and \(C_+\), and the local canonical bundles are trivial. Let \(L_+\) be an integral relatively ample line bundle, let \(L_-\) be its strict transform, and put

\[
q=L_+C_+=-L_-C_->0.
\tag{2}
\]

On a common resolution \(p:V\to X_-\), \(r:V\to X_+\), the identification away from the curves gives the exceptional divisor

\[
F_L=p^*L_- - r^*L_+\ge0.
\tag{3}
\]

The expression is interpreted as the corresponding exceptional Cartier b-divisor, with the two line bundles identified on their common open set. For a divisorial valuation \(v\), write \(F_L(v)\) for its coefficient. This is the relative base contribution of the negative-side system; it is not the divisor of one arbitrarily selected section.

For completeness, effectivity in (3) can be seen directly from relative sections. The two small contractions have the same rank-one reflexive pushforward of \(mL_\pm\), by extension from the common codimension-one locus. For sufficiently divisible \(m\), the positive-side evaluation is surjective. On a common resolution its pullback is the moving part of the negative-side relative system, whose fixed divisor is exactly \(mF_L\). Hence \(F_L\ge0\).

**Theorem.** If the flop has length \(\ell\in\{1,\ldots,6\}\), then every divisorial valuation satisfies

\[
\boxed{F_L(v)\le C_\ell q\,A_{X_-}(v),}
\qquad
(C_1,C_2,C_3,C_4,C_5,C_6)=(1,4,12,24,48,60).
\tag{4}
\]

The constants are independent of analytic width and of the classifying map to a universal flop. Only valuations with centre on \(C_-\) need consideration: the map is an isomorphism elsewhere and the exceptional contribution vanishes there.

This bound concerns a complete local relative section module. A separate comparison is required before replacing it by the base ideal of an arbitrarily prescribed global subsystem.

## The surface used by the construction

Take a generic hyperplane section \(S_0\) of \(W\) through the contracted point. Reid's lemma gives Du Val singularities and normal partial resolutions \(S_\pm\subset X_\pm\). Katz–Morrison's Main Theorem and Figure 1 identify the generic partial-resolution graph for a smooth irreducible small resolution; its type is

\[
\begin{array}{c|rrrrrr}
\ell&1&2&3&4&5&6\\\hline
\Delta_\ell&A_1&D_4&E_6&E_7&E_8&E_8.
\end{array}
\tag{5}
\]

The surviving vertex is the unique vertex with highest-root coefficient \(\ell\) in the corresponding primitive graph. Both sides therefore retain the same vertex \(v_\ell\), and \(S_-\) and \(S_+\) are the same partial resolution of \(S_0\), compatibly over \(S_0\). Its full minimal resolution is denoted

\[
\rho_\pm:\widetilde S\longrightarrow S_\pm.
\]

The other vertices are contracted by \(\rho_\pm\). The maps are crepant because all the surface singularities are Du Val.

The primary statement is Katz–Morrison, *Gorenstein threefold singularities with small resolutions via invariant theory for Weyl groups*, [arXiv:alg-geom/9202002](https://arxiv.org/pdf/alg-geom/9202002), Reid's lemma on printed p. 5, Figure 1 on p. 8, Main Theorem and Corollary on p. 9, and the type table in §8 on p. 47. The word **generic** is essential. A special elephant can have an arbitrarily larger ADE diagram even at fixed flop length, and must not be substituted into this construction.

## Section construction and exact exceptional cycle

Choose a sufficiently divisible positive integer \(m\) such that \(mL_+\) is relatively very ample over a sufficiently small affine or analytic representative of \(W\). No uniform value of \(m\) is required. Choose an actual general section, defining \(T_+\in|mL_+|\), such that

* \(B_+=T_+|_{S_+}\) avoids the finitely many Du Val points of \(S_+\);
* \(B_+\) is smooth near the exceptional curve and meets \(C_+\) transversely at \(mq\) distinct points;
* these points avoid the intersections with the exceptional curves contracted by \(\rho_+\).

Relative very ampleness and Bertini provide these properties simultaneously. This chooses a genuine positive-side threefold section directly. Equivalently, a suitable surface section can be lifted by relative vanishing, since \(S_+\) is principal over the local base. No degree-one generation theorem is needed.

Transport this section across the flop to obtain an effective Cartier divisor \(T_-\in|mL_-|\). Normality extends the section across the codimension-two exceptional curve. Neither \(T_+\) nor \(T_-\) contains its elephant as a component, because the chosen restriction is nonzero. Thus \(B_-=T_-|_{S_-}\) is an effective Cartier divisor.

Write the exceptional curves of \(\widetilde S\to S_0\) as \(E_i\), with intersection matrix \(-A\), where \(A\) is the Cartan matrix of \(\Delta_\ell\). Let \(\widetilde B_+\) be the lift of \(B_+\). Its exceptional intersection vector is

\[
\widetilde B_+E_j=mq\,\delta_{jv_\ell}.
\tag{6}
\]

The two surface divisors agree away from the exceptional locus, so

\[
\rho_-^*B_-=\widetilde B_+ +\sum_i z_iE_i.
\tag{7}
\]

On the other hand, the line bundle of \(B_-\) has degree \(-mq\) on the surviving curve and degree zero on curves contracted to the partial resolution. Intersecting (7) with every \(E_j\) therefore gives

\[
\sum_i z_i(E_iE_j)=-2mq\,\delta_{jv_\ell}.
\]

Consequently the full exceptional correction, including every component over the Du Val points of \(S_-\), is exactly

\[
\boxed{z_i=2mq\,(A^{-1})_{iv_\ell}.}
\tag{8}
\]

This retains the complete exceptional cycle. It is not enough to record the degree on the surviving curve alone. For example, the largest coefficient in the length-five column is attained at the adjacent central vertex, not at the surviving vertex.

## Exact finite Cartan computation

The following convention makes the constants independently reproducible. Number the central vertex of each star diagram by zero, then number each arm outward in the order displayed. The Cartan matrix has diagonal entries two and entry minus one on adjacent vertices. The distinguished vertex is central except for length five, when it is the first vertex on the four-vertex arm.

| Length | Arm length from the central vertex | Distinguished vertex | Column \((A^{-1})_{iv_\ell}\) in this order | \(C_\ell=2\max_i(A^{-1})_{iv_\ell}\) |
|---|---|---|---|---|
| 1 | none | central | \((1/2)\) | 1 |
| 2 | \((1,1,1)\) | central | \((2,1,1,1)\) | 4 |
| 3 | \((2,2,1)\) | central | \((6,4,2,4,2,3)\) | 12 |
| 4 | \((2,3,1)\) | central | \((12,8,4,9,6,3,6)\) | 24 |
| 5 | \((2,4,1)\) | first vertex of the second arm | \((24,16,8,20,15,10,5,12)\) | 48 |
| 6 | \((2,4,1)\) | central | \((30,20,10,24,18,12,6,15)\) | 60 |

Every displayed column satisfies \(A\mathbf c=\mathbf e_{v_\ell}\). The table was evaluated using exact rational Gaussian elimination, not floating-point estimation or a family of geometric examples.

## Log canonicity and cancellation of the auxiliary multiple

The exceptional divisor on the minimal Du Val resolution has simple normal crossings. The construction of \(B_+\) makes its lift transverse to that divisor at smooth, distinct points. All coefficients in (8) are nonnegative and at most \(C_\ell mq\). Since \(C_\ell mq\ge1\), the boundary

\[
\frac1{C_\ell mq}\left(\widetilde B_+ +\sum_i z_iE_i\right)
\]

has simple normal crossings and all coefficients at most one. Crepancy of \(\rho_-\) proves

\[
\left(S_-,\frac1{C_\ell mq}B_-\right)\text{ is lc near }C_-.
\tag{9}
\]

Inversion of adjunction for the normal Cartier divisor \(S_-\) in the smooth threefold gives

\[
\left(X_-,S_-+\frac1{C_\ell mq}T_-\right)
\text{ is lc near }C_-.
\tag{10}
\]

The relevant primary input is Kawakita, *Inversion of adjunction on log canonicity*, [arXiv:math/0511254](https://arxiv.org/pdf/math/0511254), in the same normal Cartier-divisor scope used by the reference's pair-specialization argument. In particular, after dropping \(S_-\), any valuation centred on \(C_-\) obeys

\[
v(T_-)\le C_\ell mq\,A_{X_-}(v).
\tag{11}
\]

The same implication is valid on a completed regular simple model in the precise scope needed here. At each closed point the elephant is smooth or Du Val, so a formal coordinate change puts its equation into a polynomial normal form. Approximate the remaining formal boundary equation by polynomials, use log-canonical-threshold continuity on this fixed klt surface, apply algebraic inversion of adjunction, and then pass to the limit using the same continuity in the smooth ambient ring. Completion compatibility and the needed continuity are Proposition 2.11 and Proposition 2.19(ii) of de Fernex–Ein–Mustaţă, *Log canonical thresholds on varieties with bounded singularities*, [arXiv:1004.3336](https://arxiv.org/pdf/1004.3336). The endpoint coefficient follows by taking smaller coefficients increasing to it. The full reduction is recorded in [local-refinement.md](local-refinement.md); this is not an uncited assertion of general formal inversion of adjunction.

The identical rational section on the two sides satisfies, on a common resolution,

\[
mF_L=p^*T_- - r^*T_+.
\]

The second term is effective. Hence

\[
mF_L(v)\le v(T_-)
\le C_\ell mq\,A_{X_-}(v).
\]

Dividing by \(m\) proves (4). The auxiliary multiple has completely disappeared. No assertion about semicontinuity of lower bounds under a deformation of the flop is used; the construction takes place on the original flop.

## Consequence for a supplied simple directed history

Suppose a marking \(\phi:X\dashrightarrow Z\) admits a finite \(D\)-negative history to the seed, where \(D=\phi^*H\), and each local nontrivial link is a smooth simple flop as in (1). Disjoint simple curves in one link can be treated in their disjoint neighbourhoods. Write \(\ell_i\) for the length and \(q_i\) for the degree in each simple piece.

On a common resolution of the history, the fixed exceptional divisor of the transported complete system telescopes as the sum of its local contributions. Because all the smooth models are crepant, the log discrepancy of a given valuation is the same on every model. Therefore (4) gives

\[
F_{\phi}(v)\le K_\phi A_X(v),
\qquad K_\phi=\sum_i C_{\ell_i}q_i.
\tag{12}
\]

Resolving the base ideal of the **original, unscaled** complete system \(|D|\) and taking a general member now gives an actual \(T\in|D|\) with

\[
\boxed{
\left(X,\min\{1,K_\phi^{-1}\}T\right)\text{ lc}.
}
\tag{13}
\]

For an empty history use coefficient one. This last use of the base-ideal/general-member formula is global; the high local multiples used to prove (4) have not replaced \(|D|\) by a multiple.

Let \(S_i=q_i\sum_{d=1}^{\ell_i}d n_{i,d}\) be the local first virtual moment and \(S=\sum_iS_i\) the Chern correction. Toda, *Non-commutative width and Gopakumar–Vafa invariants*, [arXiv:1411.1505](https://arxiv.org/pdf/1411.1505), Remark 1.4 on printed p. 3 states \(n_{i,d}\ge1\) for every \(1\le d\le\ell_i\); §2.1 defines the length. Therefore

\[
S_i\ge q_i\frac{\ell_i(\ell_i+1)}2,
\qquad
\frac{C_\ell}{\ell(\ell+1)/2}
=\left(1,\frac43,2,\frac{12}5,\frac{16}5,\frac{20}7\right).
\tag{14}
\]

The resulting quantitative member construction is

\[
\boxed{K_\phi\le\frac{16}5S,
\qquad \operatorname{lct}(X,T)\ge\min\left\{1,\frac5{16S}\right\}.}
\tag{15}
\]

For comparison, using only nonzero local multiplicity would give \(S_i\ge q_i\), hence the weaker \(K_\phi\le60S\). The main bound (15) uses the full cited positivity statement. Its constant follows from the displayed Cartan columns and that positivity; no uniform seed-Chern bound has been inserted.

## Extension to original extremal chains and the remaining global condition

The local theorem (4) handles every smooth **simple** flop, including lengths two through six and arbitrary analytic width. The global deduction (13) applies to an actually supplied compatible directed history of such links.

An arbitrary extremal projective contraction may have an intersecting reducible exceptional fibre; the six graphs in (5) do not classify those fibres. The [complete-local refinement addendum](local-refinement.md) now supplies the required separate argument. It constructs a negative-directed simple refinement on regular models over each completed contraction base, proves exact first-moment additivity through local deformation flatness and Leray, justifies the formal inversion-of-adjunction step, and transfers the valuation inequality back to the actual germ. Its intermediate models need not globalize as projective threefolds. Consequently (15) extends to every original directed extremal history, with its original total virtual moment \(S\).

A model-dependent bound in terms of \(S\) still does not make the optimized \(S\) uniformly bounded over all models of a fixed seed. The construction gives a quantitative conversion from a controlled marking to an actual unscaled lc member. In particular a \(Q\)-truncated selected marking yields coefficient \(\min\{1,5/(16B_Q(Z,H))\}\) by the inherited low-degree seed budget. The global marking-selection problem remains.
