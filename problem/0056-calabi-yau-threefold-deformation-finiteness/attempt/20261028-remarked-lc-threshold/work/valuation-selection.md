# A local high-degree witness and the limits of valuation descent

Date: 2026-10-29. Status: a refinement of the necessary escape mechanism and a precise record of an attempted marking descent. The localization estimates below are proved. They do not produce the selfmap or fibration needed to exclude escape for an arbitrary seed.

## 1. Work with the actual base ideal

Fix the smooth strict projective seed \((Z,H)\). For a marked smooth model \(\phi:X\dashrightarrow Z\), let \(\mathfrak b_\phi\) be the base ideal of the **complete** transported system \(|\phi^*H|\). On a resolution of that system and of the marking,

\[
p:Y\longrightarrow X,\qquad r:Y\longrightarrow Z,\qquad
p^*\phi^*H=r^*H+F_\phi,\qquad F_\phi\ge0.
\tag{1}
\]

The equality of section spaces identifies \(r^*|H|\) with the entire moving part. Consequently \(F_\phi\) is the divisor of the pulled-back base ideal, not a bound obtained from a chosen subsystem. Define

\[
\kappa_\phi
=\sup_v\frac{v(\mathfrak b_\phi)}{A_X(v)}
=\max_{E\subset Y}\frac{\operatorname{ord}_E F_\phi}{A_X(E)}.
\tag{2}
\]

Here \(Y\) is taken to be a log resolution, the maximum ranges over its finitely many relevant prime divisors, and \(\kappa_\phi=0\) when the base ideal is trivial. The discrepancy is crepant invariant: \(A_X(v)=A_Z(v)\) for the same divisorial valuation of the common function field.

The [simultaneous hyperplane theorem](common-hyperplane.md) supplies one very general smooth \(S\in|H|\) such that its actual transform on every marked model satisfies

\[
\operatorname{lct}(X,\phi^{-1}_*S)
=\min\{1,\kappa_\phi^{-1}\}.
\tag{3}
\]

As usual the reciprocal of zero is infinity. In particular, threshold collapse below one is exactly divergence of the actual base-ideal cost (2). This paragraph imports the construction already proved in that companion note; it is not a new definition offered in place of the requested selection argument.

## 2. The large wall must be visible at a computing valuation

Choose an \(H\)-positive reverse directed history from \(Z\) to \((X,\phi)\), with its original extremal steps indexed by \(i\). Let \(q_{i,j}>0\) be the virtual degrees at the \(i\)-th original step, including virtual multiplicity, and put

\[
S_i=\sum_j q_{i,j},\qquad Q_i=\max_j q_{i,j}.
\tag{4}
\]

On one common resolution of all the models, let \(F_i\) denote the pullback difference at the \(i\)-th step. These are effective divisors and

\[
F_\phi=\sum_iF_i.
\tag{5}
\]

The [complete-local refinement theorem](local-refinement.md), using the [Du Val elephant estimate](local-elephant.md), proves for **each original step**, including a reducible exceptional fiber,

\[
0\le F_i(v)\le \frac{16}{5}S_iA_X(v)
\quad\text{for every divisorial valuation }v.
\tag{6}
\]

It is important to group by the original step. The refinement theorem preserves its total first moment \(S_i\), but no preservation of a degree cutoff on the individual refined simple links is needed or asserted here.

Let \(E\) compute (2), and call an original step visible at \(E\) when \(F_i(E)>0\). Then

\[
\kappa_\phi
=\sum_{i:F_i(E)>0}\frac{F_i(E)}{A_X(E)}
\le \frac{16}{5}
\sum_{i:F_i(E)>0}S_i.
\tag{7}
\]

For an integer \(Q\ge1\), use the seed budget already proved in the reference's `general-dual-contact.md`:

\[
B_Q(Z,H)=
\sum_{\substack{\beta\in\Lambda\\0<H\beta\le Q}}
(H\beta)\max\{N_Z(\beta),0\},\qquad
\sum_{i,j:\,q_{i,j}\le Q}q_{i,j}\le B_Q(Z,H)<\infty.
\tag{8}
\]

That result uses coefficientwise flop invariance away from the crossed numerical line, positivity of the local multiplicities, and the fact that an \(H\)-positive history does not repeat a positive numerical ray. The primary invariance and positivity inputs are [Li–Ruan, Theorem A, Corollary A.1 and Proposition 2.9](https://arxiv.org/pdf/math/9803036), and [Wilson, Proposition 2.1](https://arxiv.org/pdf/alg-geom/9707008); the numerical aggregation and the budget proof are retained without change.

Summing (6) only over the original steps with \(Q_i\le Q\) gives

\[
\boxed{
\sum_{\substack{i:F_i(E)>0\\Q_i>Q}}
\frac{F_i(E)}{A_X(E)}
\ \ge\
\kappa_\phi-\frac{16}{5}B_Q(Z,H).
}
\tag{9}
\]

**Local high-degree witness.** If
\(\kappa_\phi>(16/5)B_Q(Z,H)\), every chosen directed history has an original inversion wall which is visible at this same computing valuation \(E\) and has a virtual \(H\)-degree greater than \(Q\).

Indeed, (9) has positive right side, so at least one summand on its left is positive. The numerical inversion set is intrinsic to the marked chamber, as recalled in [the finite-sector note](model-finiteness.md); the individual visibility condition can depend on the history. The assertion is that the positive witness exists **for every history**, not that one fixed wall divisor has been proved independent of the history.

More quantitatively, for a fixed computing valuation define

\[
Q_{\mathrm{vis}}(E)
=\max\{q_{i,j}:F_i(E)>0\}.
\]

When \(\kappa_\phi>0\), equations (7)–(8) imply

\[
\kappa_\phi\le
\frac{16}{5}B_{Q_{\mathrm{vis}}(E)}(Z,H).
\tag{10}
\]

Thus a divergent threshold cost cannot be explained by large corrections supported entirely away from its computing valuation. An unbounded degree must enter the part of the history which that valuation actually sees.

### A geometric localization of the same bound

On the common resolution in (5), define
\(B_i=r(\operatorname{Supp}F_i)\subset Z\).
These are closed sets of codimension at least two. They are unchanged by further resolution of this fixed history. If \(F_i(v)>0\), then
\(c_Z(v)\subseteq B_i\).
It follows that

\[
\boxed{
\kappa_\phi\le
\frac{16}{5}
\max_{z\in Z}\sum_{i:\,z\in B_i}S_i.
}
\tag{11}
\]

The maximum involves finitely many incidence patterns. Formula (11) can be much smaller than the bound using \(\sum_iS_i\): costs over disjoint seed loci do not add at one valuation. It gives the actual member \(\phi^{-1}_*S\) the coefficient

\[
\min\left\{1,\,
\frac{5}{16\max_z\sum_{i:\,z\in B_i}S_i}\right\}.
\tag{12}
\]

The zero-denominator case means coefficient one. This is a local numerical improvement, not a new general finiteness hypothesis whose geometric verification has been supplied. In particular, assuming a uniform bound for every \(S_i\) would already bound all virtual degrees and invoke (8); adding an incidence bound would then improve the constant, but would not enlarge the known qualitative scope.

## 3. What a re-marking must actually improve

The natural attempted descent is to find \(g\in\operatorname{Bir}(Z)\) which reduces the defect at an \(E\) computing (2). There are two exact requirements which this proposal must respect.

First, re-marking has a signed cocycle. Write \(\phi_g=g\circ\phi\). For any integral Cartier divisor \(L\) on \(Z\), define the linearly extended pullback difference

\[
F_\phi(L)=p^*\phi^*L-r^*L
\]

on a common resolution. Resolving \(g\) as well gives

\[
\boxed{
F_{\phi_g}(H)=F_\phi(g^*H)+\phi^\#F_g(H).
}
\tag{13}
\]

Here \(\phi^\#\) means the identification and pullback of the corresponding b-divisor to the common function field. Both \(F_{\phi_g}(H)\) and \(F_g(H)\) are effective actual base divisors. However,
\(F_\phi(g^*H)\) **need not be effective**: \(g^*H\) is movable on the intermediate copy of \(Z\), and need not be nef there. One cannot apply the positive-history estimate (6) to this signed term as though it were a second positive cost.

Second, descent must test all the new exceptional coefficients. For a finite candidate set \(g_1,\ldots,g_t\), take one simultaneous log resolution \(p:Y\to X\) of the original base ideal and of all candidate base ideals. Include the full exceptional divisor in its simple-normal-crossing support, and put

\[
a_E=A_X(E)>0,\qquad
f_{j,E}=\operatorname{ord}_E F_{\phi_{g_j}}(H).
\]

The exact finite test is

\[
\kappa_{\phi_{g_j}}=\max_{E\subset Y}\frac{f_{j,E}}{a_E},
\qquad
\boxed{
\kappa_{\phi_{g_j}}<\kappa_\phi
\ \Longleftrightarrow\
f_{j,E}<\kappa_\phi a_E
\text{ for every }E\subset Y.
}
\tag{14}
\]

Thus lowering every ratio currently attaining \(\kappa_\phi\) is necessary for a strict decrease, but is still not sufficient. A different old divisor, or a divisor needed to resolve a new candidate ideal, can attain a larger ratio. Formula (14) is a finite, verifiable certificate once actual candidate selfmaps are given. It does not construct a candidate selfmap from a valuation or from an inversion wall.

The already proved attainment of the best marking makes the unresolved descent target precise. If a geometric argument supplied a fixed \(K\ge1\) and, whenever \(\kappa_\phi>K\), an actual selfmap satisfying all inequalities in (14), then an optimizing marking could not have \(\kappa_\phi>K\). No quantitative contraction factor would be necessary. The present note does **not** establish that selfmap-producing statement.

## 4. The precise failed mechanism

Suppose the optimized coefficients on pairwise nonisomorphic models \(X_n\) tend to zero, and choose optimizing markings and computing valuations \(E_n\). The common seed hyperplane theorem turns this into a statement about actual transforms of one fixed \(S\), while (9) forces high-degree inversion walls visible at \(E_n\), in every directed history, for each fixed cutoff \(Q\) and all sufficiently large \(n\).

This is more localized than divergence of the total Chern correction. It still does not force a fibration or a birational selfmap, for the following concrete reasons.

* The seed centers \(c_Z(E_n)\) may vary through curves or points, and their witnesses have unbounded \(H\)-degree. The finite-type bounded-degree stable-map space used in (8) therefore cannot turn this sequence into a bounded family of curves, let alone a family covering \(Z\). A countable set of centers is not by itself a positive-dimensional algebraic family.
* A very general seed hyperplane already has zero order at every fixed exceptional valuation appearing in its chosen log resolution. The bad coefficient there is \(F_\phi(E)\), which comes from the complete base ideal. Avoiding a point center, or avoiding containment of a curve center, removes no part of that coefficient. The one common \(S\) consequently does not supply a second divisor choice capable of improving the fixed marking.
* A local flop or a contraction near \(c_Z(E)\) changes a model; it is not automatically a global birational **selfmap of \(Z\)**. A descent on markings must supply the latter and then verify (13)–(14). The local high-degree witness supplies neither implication.

There is therefore no general marking selector proved here. The useful output is the local necessary condition (9), its incidence refinement (11), and the exact signed finite comparison (13)–(14) which an auxiliary geometric construction must satisfy. None imposes normality or smoothness on the actual transformed member, and none identifies its canonical ring with conductor control.

These conclusions concern a single fixed birational class. The genuine selectors proved in the companion notes can be combined with the finite-sector theorem to give model finiteness in their stated cases. This local obstruction record supplies no additional bridge to bounded representatives over all birational classes or to the original global deformation-finiteness problem.
