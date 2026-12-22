# Socle duality and the ordinary-support tangent sector

Date: 2026-10-28 (Asia/Shanghai). Status: new deductions from the actual Hessian splitting and the embedded-deformation budget. Complete proposed proofs are recorded below; independent review is pending. The general CY3 deformation-finiteness problem remains open.

Third-batch continuation: [nef conormal supports](tangent-nef-conormal.md) handles arbitrary nonlinear (0,-2) neighborhoods using a formal retraction and finite-flat duality, and extends the bounded/fibered result to smooth nef-conormal supports. It also narrows the positive-normal (1,-3) remainder. The distinct [trace-integrality criterion](tangent-trace-integrality.md) closes every actual kernel having even one curvilinear connected global trace algebra.

## Result

Retain the actual nodal common-point ideal-kernel setting of [the source constraint][source] and [trace selection][trace]. In particular, the full degeneracy curve \(B\subset Y\) is a codimension-two regular immersion, \(Y\) is a smooth \(K\)-trivial threefold, and its connected components satisfy

\[
H^1(B_i,\mathcal O_{B_i})=0,\qquad
N_{B_i/Y}=M_{i,1}^{-1}\oplus M_{i,2}^{-1},\qquad
M_{i,1}M_{i,2}=\omega_{B_i}^{-1},
\tag{S1}
\]

where both \(M_{i,j}\) are globally generated. The actual point-object calculation gives the single global budget

\[
\sum_i h^0(B_i,N_{B_i/Y})\le3.
\tag{S2}
\]

Three consequences follow.

1. If a connected \(B_i\) has smooth reduced support \(D\simeq\mathbf P^1\) and is generically transversely noncurvilinear, write \(M_{i,j}|_D=\mathcal O_D(a_j)\). Then \(a_1,a_2\le2\). In particular its incidence degree \(r_D=a_1+a_2\) is at most four. This part makes no assumption on the splitting type of \(N_{D/Y}\).
2. If in addition \(N_{D/Y}=\mathcal O(-1)^{\oplus2}\), this noncurvilinear thickening is forced, in the ordinary formal neighborhood, to be \(I_B=(u^2,v^2)\). It has generic multiplicity four,
   \[
   h^0(\mathcal O_{B_i})=8,\qquad h^0(N_{B_i/Y})=2.
   \]
   Thus there is at most one such connected component in the actual kernel.
3. If **every** connected \(B_i\) has reduced support a single smooth \((-1,-1)\)-curve, then
   \[
   \boxed{Y\text{ admits a nontrivial fibration, or }b\le49,\ L^3\le98.}
   \tag{S3}
   \]
   No reducedness or transverse curvilinearity of \(B\) is assumed in this sector. The proof forces numerical three-connectedness unless \(b=8\) already.

The third statement closes a conditional sector of the common-point route. It does not prove that arbitrary actual exceptional supports have this form.

## The socle and the first thickening

Fix one connected \(B_i\), and abbreviate it to \(B\). Suppose \(B_{\mathrm{red}}=D\simeq\mathbf P^1\). Put

\[
M_j|_D=\mathcal O_D(a_j),\qquad a_j\ge0,\qquad r=a_1+a_2.
\]

For use below, restriction gives an isomorphism

\[
\operatorname{Pic}(B)\xrightarrow{\sim}\operatorname{Pic}(D).
\tag{S4}
\]

Indeed, let \(\mathcal J=\ker(\mathcal O_B\to\mathcal O_D)\). Constants make the map on \(H^0\) onto, and \(H^1(\mathcal O_B)=0\), so \(H^1(\mathcal J)=0\). In characteristic zero the finite logarithm identifies \(1+\mathcal J\) with \(\mathcal J\). The units sequence and \(H^2(\mathcal J)=0\) prove (S4).

Duality for the same-dimensional Cohen–Macaulay closed subscheme \(D\subset B\) gives

\[
\mathcal Hom_B(\mathcal O_D,\omega_B)=\omega_D.
\]

Since \(M_1^{-1}=\omega_B\otimes M_2\), the annihilator inclusion into \(M_1^{-1}\) gives

\[
H^0(D,\omega_D\otimes M_2|_D)
\hookrightarrow H^0(B,M_1^{-1}).
\]

Interchanging the indices yields the elementary socle estimate

\[
\boxed{
h^0(B,N_{B/Y})\ge
\max(a_1-1,0)+\max(a_2-1,0).
}
\tag{S5}
\]

This includes nonreduced \(B\); no normal bundle of its reduction has been substituted for \(N_{B/Y}\).

Now suppose the transverse Artin algebra of \(B\) has embedding dimension two at the generic point of \(D\). The transverse ideal then has no linear initial form. Its image in the vector bundle \(I_D/I_D^2\) is generically zero, hence zero everywhere. Therefore

\[
I_B\subseteq I_D^2.
\tag{S6}
\]

The first infinitesimal neighborhood \(Q=D^{(2)}\), defined in \(Y\) by \(I_D^2\), is consequently a closed subscheme of \(B\). It is Cohen–Macaulay. The exact sequence

\[
0\to N_{D/Y}^{\vee}\to\mathcal O_Q\to\mathcal O_D\to0
\]

dualizes, within the one-dimensional Gorenstein scheme \(B\), to

\[
0\to\omega_D\to\omega_Q
\to N_{D/Y}\otimes\omega_D\to0.
\tag{S7}
\]

There is no additional sheaf Ext term: all three modules are maximal Cohen–Macaulay over \(B\). This is the dimension-one canonical-module duality, also following from [Stacks, Lemma 47.16.5][duality].

The inclusion \(\mathcal Hom_B(\mathcal O_Q,M_1^{-1})\subseteq M_1^{-1}\) identifies the left sheaf with \(\omega_Q\otimes M_2\). Adjunction on the smooth rational curve in a \(K\)-trivial threefold gives \(\deg N_{D/Y}=-2\). Hence (S7) and Riemann–Roch on \(D\) give

\[
\begin{aligned}
\chi(\omega_Q\otimes M_2)
&=\chi(\omega_D\otimes\mathcal O_D(a_2))
+\chi(N_{D/Y}\otimes\omega_D\otimes\mathcal O_D(a_2))\\
&=(a_2-1)+(2a_2-4)=3a_2-5.
\end{aligned}
\tag{S8}
\]

It follows that

\[
h^0(B,M_1^{-1})\ge 3a_2-5,
\qquad
h^0(B,M_2^{-1})\ge 3a_1-5.
\tag{S9}
\]

If either \(a_j\ge3\), one summand of \(h^0(N_{B/Y})\) is at least four, contradicting (S2). Thus

\[
\boxed{0\le a_1,a_2\le2,\qquad r\le4.}
\tag{S10}
\]

The argument is intrinsic to the full first thickening and the actual deformation budget. It does not enumerate local monomial ideals.

## Rigidity over an ordinary exceptional curve

Assume now \(N_{D/Y}=\mathcal O_D(-1)^{\oplus2}\). The formal neighborhood of \(D\) is the formal completion of

\[
\operatorname{Tot}(\mathcal O_D(-1)^{\oplus2})
\]

along its zero section. Only this formal assertion is needed, because \(B\) is a finite-order thickening.

For completeness, the formal linearization is obtained by successive coordinate changes. The first neighborhood splits because \(H^1(T_D\otimes N_{D/Y}^{\vee})=0\). At each subsequent order, the discrepancies of local coordinate gluings lie in sums of

\[
T_D\otimes\operatorname{Sym}^m N_{D/Y}^{\vee},
\qquad
N_{D/Y}\otimes\operatorname{Sym}^{m+1}N_{D/Y}^{\vee}
\quad(m\ge1).
\]

Their summands are \(\mathcal O(m+2)\) and \(\mathcal O(m)\), respectively, so every \(H^1\) vanishes. The cocycles can be removed inductively while keeping the previous order fixed. This gives the required formal model; no analogous linearization is assumed for a \((0,-2)\) or \((1,-3)\) curve.

Projection to \(D\) restricts to a finite map \(\pi:B\to D\). It is flat: \(\mathcal O_B\) is Cohen–Macaulay and a local parameter on \(D\) is a nonzerodivisor on it. Write

\[
V=\pi_*\mathcal O_B.
\]

The formal coordinate algebra shows that \(V\) is a quotient of a finite direct sum of the bundles \(\operatorname{Sym}^mN_{D/Y}^{\vee}=\mathcal O_D(m)^{m+1}\). Thus \(V\) is globally generated and all its splitting degrees are nonnegative.

By (S4),

\[
M_j=\pi^*\mathcal O_D(a_j),\qquad
\omega_B=\pi^*\mathcal O_D(-r).
\]

Finite-flat Gorenstein duality gives

\[
V^{\vee}\simeq V(2-r).
\tag{S11}
\]

If the splitting degrees of \(V\) are \(\lambda_\nu\), global generation and (S11) imply

\[
0\le\lambda_\nu\le r-2.
\tag{S12}
\]

In particular \(r\ge2\). This observation applies to every full \(B\) with ordinary reduced support, including a curvilinear one.

Continue to assume transverse embedding dimension two. By (S10), \(r\le4\). Every map from \(\mathcal O_D(m)\) to \(V\) vanishes for \(m\ge3\), so the formal coordinate algebra gives

\[
I_D^3\mathcal O_B=0.
\tag{S13}
\]

On the other hand (S6) identifies the first nilpotent quotient with \(N_{D/Y}^{\vee}=\mathcal O(1)^2\). Each fiber algebra of the finite-flat Gorenstein map \(\pi\) therefore has embedding dimension two and cube-zero maximal ideal. Its square is a nonzero subspace of its socle. Gorensteinness makes that socle one-dimensional, so its Hilbert function is exactly

\[
(1,2,1).
\tag{S14}
\]

This proves that \(V\) has rank four. Let \(W_2=I_D^2\mathcal O_B\). It is a line bundle on \(D\): both \(V\) and \(V/W_2=\mathcal O\oplus\mathcal O(1)^2\) are locally free. It is a quotient of \(\mathcal O(2)^3\), so its degree is at least two. It injects into \(V\), whose largest splitting degree is at most two, so its degree is at most two. Consequently \(W_2=\mathcal O(2)\), and

\[
0\to\mathcal O(2)\to V\to
\mathcal O\oplus\mathcal O(1)^2\to0
\]

splits, because the relevant \(H^1\)'s vanish. Hence

\[
\boxed{
V=\mathcal O\oplus\mathcal O(1)^2\oplus\mathcal O(2),
\quad r=4,\quad a_1=a_2=2.
}
\tag{S15}
\]

The multiplication on the first nilpotent quotient is a nowhere-degenerate binary symmetric form

\[
\operatorname{Sym}^2(\mathcal O(1)^2)\to\mathcal O(2).
\]

Its coefficients are constants. Over \(\mathbf C\), a constant change of the two fiber coordinates makes its kernel the span of \(u^2,v^2\). Since (S13) already holds, the full ideal is

\[
\boxed{I_B=(u^2,v^2)}
\tag{S16}
\]

in the ordinary formal model, not merely to lowest order. Finally,

\[
\boxed{
b_i=h^0(V)=1+4+3=8,\qquad
h^0(N_{B/Y})=2h^0(V(-2))=2.
}
\tag{S17}
\]

These conclusions use the full kernel budget. The raw two-generator complete-intersection condition alone allows arbitrary powers, as explained in [the tangent conductor note](tangent-conductor.md).

## Closing the ordinary-support sector

Assume each connected component of the full \(B\) has reduced support a single smooth \((-1,-1)\)-curve. Write \(b=\sum b_i\).

If every component is generically transversely curvilinear, [the tangent normalization theorem](tangent-normalization.md) makes the geometric generic tangent curve smooth and geometrically connected, and (S3) follows from [the three-connected polarization theorem](tangent-curve-polarization.md).

Otherwise, (S17) and the global budget (S2) show that there is exactly one transversely noncurvilinear component, say \(B_0\). It has \(b_0=8\) and consumes two dimensions of that budget. If it is the only connected component, then \(b=8\), so the stated numerical bound already holds.

Suppose there is at least one other connected component \(B_j\). It is generically transversely curvilinear and has \(h^0(N_{B_j/Y})\le1\). Its two nonnegative Hessian degrees satisfy, by (S5),

\[
\max(a_{j,1}-1,0)+\max(a_{j,2}-1,0)\le1.
\]

Therefore \(r_j=a_{j,1}+a_{j,2}\le3\); equation (S12) also gives \(r_j\ge2\). The tangent graph is normal at the generic point of its exceptional surface. The earlier incidence argument gives

\[
d\mid r_j,\qquad r_j\in\{2,3\}.
\tag{S18}
\]

For \(B_0\), the pencil is \(v^2-su^2\). It has two geometric branches, and its normalized exceptional residue degree is two. Its incidence degree is four by (S15). The extended divisibility in [the tangent conductor note](tangent-conductor.md) gives

\[
d\mid8.
\tag{S19}
\]

Together (S18)–(S19) imply \(d\le2\). If any \(r_j=3\), they already force \(d=1\).

It remains to consider \(d=2\). The geometric generic tangent curve then has precisely two irreducible components. Its only singularities are the four ordinary nodes supplied by \(B_0\): a generic incidence hyperplane cuts \(D_0\) in four distinct points, and the generic quadratic pencil has two distinct tangent lines. Every other connected support is generically curvilinear, and the generic tangent curve is smooth there and outside the exceptional divisor.

These four nodes form one Galois orbit over \(K=\mathbf C(\mathbf P^2)\). Indeed the reduced incidence surface over the integral \(D_0\) is integral and maps generically finitely to \(\mathbf P^2\) with degree four.

Whether the two branches of a node belong to distinct irreducible components is Galois invariant. Thus either all four nodes connect the two components or all four are self-nodes. In the latter case there is no meeting point between the components, contradicting geometric connectedness of the tangent curve. All four nodes therefore connect the components.

For a reduced nodal curve with just these two components, the numerical connectedness of either proper subcurve is the number of cross-nodes, namely four. Hence the curve is numerically four-connected, in particular three-connected. The existing polarization theorem applies, proving (S3). \(\square\)

## Scope and next target

The proof controls arbitrary full thickenings within the stated ordinary-support sector. It does not assume that a thickening is monomial; the quadratic model is forced by duality, the first-thickening Euler estimate, and the actual dimension-three deformation budget.

The general estimate \(r_D\le4\) still applies to a connected component with any smooth rational reduced support and transverse embedding dimension two. Extending the rigidity and connectedness steps beyond ordinary support requires additional information about non-linear formal neighborhoods, reducible supports, and their conductor gluing. In particular, the formal linearization used here must not be transferred to a \((0,-2)\) or \((1,-3)\) curve.

No assertion is made that every Fourier–Mukai partner is described by this actual common-point kernel, or that every CY3 admits such a partner. The remaining global deformation-finiteness reductions retain their earlier scope.

## Reference

[source]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-source-constraint.md
[trace]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-trace-selection.md
[duality]: https://stacks.math.columbia.edu/tag/0A7U

The new proofs use the pinned actual-kernel structure, canonical-module duality, Riemann–Roch, finite-flat duality, and the explicitly checked ordinary formal neighborhood. The Stein and polarization implications refer to the proof notes in this same attempt. No universal Chern bound or unpublished boundedness statement is invoked.
