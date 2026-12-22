# Full-base duality closes the actual common-point polarization sector

Date: 2026-10-28 (Asia/Shanghai). Status: sixth-batch proposed proof, with targeted internal cross-checks; pending independent mathematical review. The conclusion applies to the actual nodal codimension-two common-point ideal kernel and the explicitly retained ample-model and quotient-index package. It is not an existence theorem for that kernel on arbitrary Calabi--Yau threefolds, and it is not a solution of unrestricted deformation finiteness.

Seventh-batch continuation: the [natural contraction-fiber identification](tangent-fiber-base.md) gives \(J\mathcal O_Y=\mathfrak m_p\mathcal O_Y\) and \(e(J)\le2\) directly in the residue-concentrated branch. It removes the Lech bootstrap and Clifford improvement from this volume proof; the socle theorem below remains independently valid. For \(b>9\), the canonical full base is a reduced nodal rational chain, although the original \(B_0\) may be nonreduced. The [boundedness application](tangent-sector-boundedness.md) now proves finitely many of the specified smooth deformation classes throughout the retained parameter sector.

## Theorem and exact retained hypotheses

Retain the actual kernel setting of [the source constraint][source] and [trace selection][trace]. Thus \(Y\) is a smooth connected complex projective threefold with

\[
K_Y\simeq\mathcal O_Y,\qquad
H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0.
\]

The full gradient-minor scheme \(B\subset Y\) is a nonempty codimension-two local complete intersection. For each connected component \(B_i\), the actual Hessian supplies globally generated line bundles \(M_{i,1},M_{i,2}\) such that

\[
\begin{gathered}
H^1(\mathcal O_{B_i})=0,\qquad
N_{B_i/Y}=M_{i,1}^{-1}\oplus M_{i,2}^{-1},\\
\omega_{B_i}=(M_{i,1}M_{i,2})^{-1},\qquad
\sum_i h^0(N_{B_i/Y})\le3.
\end{gathered}
\tag{F1}
\]

Put

\[
A_i=H^0(\mathcal O_{B_i}),\qquad b_i=\dim_{\mathbf C}A_i,
\qquad b=\sum_i b_i.
\]

The supplied nef and big line bundle \(L\) has a crepant canonical ample model

\[
\varphi:Y\longrightarrow W,\qquad L=\varphi^*A,
\]

where \(W\) is normal canonical Gorenstein with \(K_W\simeq\mathcal O_W\), \(A\) is ample Cartier, and

\[
A^3=L^3=2b,\qquad
h^0(W,kA)=\frac b3 k^3+\left(\frac{2b}3+2\right)k
\quad(k>0),\qquad |2A|\text{ is free}.
\tag{F2}
\]

For \(b>9\), the actual trace functional is residue evaluation on one connected factor \(A_0\). The full \(|A|\) base ideal \(J\) is supported at a unique cDV point \(p\). The canonical-vertex calculation supplies the square-zero extension used in §4 below. The quotient-index and minimal-degree branch theorems are retained exactly as formulated in [the polarization note](tangent-curve-polarization.md), with their stated upstream inputs.

**Full-base theorem.** These hypotheses imply

\[
\boxed{Y\text{ admits a nontrivial fibration, or }
b\le49\text{ and }L^3\le98.}
\tag{F3}
\]

There is **no additional hypothesis** on the reductions of the connected \(B_i\), their normal bundles, local planarity of the full base, transverse curvilinearity, independence of quadratic jets, or numerical three-connectedness of the original tangent curve.

The key new estimate is

\[
\boxed{\dim\operatorname{Soc}(A_i)\le4\quad\text{for every }i.}
\tag{F4}
\]

It bounds the colength of the isolated full base ideal by five. Lech's inequality then makes its Hilbert--Samuel multiplicity at most sixty. This first bound permits an arbitrary smooth principalization to have a big moving line bundle; Clifford's inequality on a smooth complete-intersection curve improves that multiplicity to at most two. The degree calculation and inherited branch argument complete (F3).

## 1. Canonical closed fibers have genus zero and no embedded points

Fix one connected factor, and abbreviate it by \(B\), with \(A_B=H^0(\mathcal O_B)\) and maximal ideal \(\mathfrak n\). Properness makes \(A_B\) finite dimensional; connectedness makes it local, with residue field \(\mathbf C\). Define its canonical closed fiber

\[
Q=B/\mathfrak n\mathcal O_B.
\tag{F5}
\]

This denotes the quotient scheme, not a quotient of its underlying set. It has the same reduced support as \(B\), since \(\mathfrak n\) is nilpotent.

Let \(\mathcal K=\mathfrak n\mathcal O_B\). A finite vector-space generating set of \(\mathfrak n\) gives a surjection \(\mathcal O_B^{\oplus s}\twoheadrightarrow\mathcal K\). Its kernel has no second cohomology because \(\dim B=1\). Since \(H^1(\mathcal O_B)=0\), it follows that \(H^1(\mathcal K)=0\).

Consequently \(A_B\to H^0(\mathcal O_Q)\) is onto. Its kernel contains \(\mathfrak n\), but not the unit because \(Q\) is nonempty. The kernel is therefore exactly \(\mathfrak n\). The same quotient sequence gives \(H^1(\mathcal O_Q)=0\). Thus

\[
\boxed{H^0(\mathcal O_Q)=\mathbf C,\qquad
H^1(\mathcal O_Q)=0,\qquad \chi(\mathcal O_Q)=1.}
\tag{F6}
\]

Moreover \(Q\) is Cohen--Macaulay of pure dimension one. Its support is the pure one-dimensional support of the lci \(B\). If \(\mathcal O_Q\) had a nonzero subsheaf \(\mathcal T\) supported at finitely many points, then \(H^0(\mathcal T)\ne0\) would inject into \(H^0(\mathcal O_Q)=\mathbf C\). Such a section vanishes away from that finite support, whereas a nonzero constant does not. This contradiction excludes every embedded associated point. In dimension one that is precisely the remaining Cohen--Macaulay condition.

This proof neither assumes flatness of \(B\to\operatorname{Spec}A_B\) nor invokes cohomology and base change. It also does not assert that \(Q\) is Gorenstein or locally planar.

## 2. Globally generated line bundles on the closed fiber

Let \(N\) be a nontrivial globally generated line bundle on the proper Cohen--Macaulay curve \(Q\). A general global section avoids all its finitely many associated generic points. It is therefore a nonzerodivisor and defines an effective Cartier divisor. That divisor is nonempty: a nowhere vanishing section would trivialize \(N\).

Multiplication by this regular section embeds \(H^0(N^{-1})\) into \(H^0(\mathcal O_Q)=\mathbf C\). Its image must vanish on the nonempty zero divisor, so the image is zero. Hence

\[
H^0(Q,N^{-1})=0.
\tag{F7}
\]

Riemann--Roch for a line bundle on the full Cohen--Macaulay curve and Serre duality now give

\[
\boxed{h^0(Q,\omega_Q\otimes N)
=h^1(Q,N^{-1})=\deg_Q N-1.}
\tag{F8}
\]

The degree uses the full fundamental cycle of \(Q\), including its generic multiplicities. The sheaf \(\omega_Q\) need not be invertible; Serre duality with the line bundle \(N^{-1}\) is enough for (F8).

A nontrivial globally generated line bundle \(M\) on \(B\) remains nontrivial on \(Q\). If \(M|_Q\simeq\mathcal O_Q\), global generation supplies a section of \(M\) restricting to a nonzero element of \(H^0(\mathcal O_Q)=\mathbf C\). Its restriction is a unit everywhere on \(Q\). Since \(Q\) and \(B\) have the same support, Nakayama's lemma says this section trivializes \(M\) on all of \(B\), a contradiction. No Picard-group calculation or retraction to a singular reduced tree is needed.

## 3. The universal socle budget

Write \(M_1,M_2\) for the two Hessian bundles on the chosen \(B\). Same-dimensional finite duality for the Cohen--Macaulay quotient \(Q\subset B\), with \(B\) Gorenstein, gives

\[
\omega_Q=\mathcal Hom_B(\mathcal O_Q,\omega_B)
\lhook\joinrel\longrightarrow\omega_B.
\tag{F9}
\]

In particular

\[
\mathcal Hom_B(\mathcal O_Q,\mathcal O_B)
=\omega_Q\otimes(M_1M_2)|_Q
=\operatorname{Ann}_{\mathcal O_B}(\mathfrak n\mathcal O_B).
\tag{F10}
\]

Its global sections are exactly \(\operatorname{Ann}_{A_B}(\mathfrak n)=\operatorname{Soc}(A_B)\). This is the actual distinguished trace algebra, not an abstract replacement.

First suppose both \(M_j\) are nontrivial. Their restrictions to \(Q\) are nontrivial and globally generated, so (F8) applies. Their product also is nontrivial: regular sections give nonempty effective divisors and their positive degrees add. Put

\[
d_j=\deg_Q(M_j|_Q)>0,\qquad
\sigma=\dim\operatorname{Soc}(A_B).
\]

Equation (F10) and (F8) give the exact identity

\[
\boxed{\sigma=d_1+d_2-1.}
\tag{F11}
\]

Tensoring (F9) by \(M_1\) and by \(M_2\), respectively, gives

\[
\omega_Q M_1|_Q\hookrightarrow M_2^{-1},\qquad
\omega_Q M_2|_Q\hookrightarrow M_1^{-1}.
\]

Taking global sections, then using (F8) and (F1), yields

\[
d_1+d_2-2\le
h^0(M_1^{-1})+h^0(M_2^{-1})
=h^0(N_{B/Y})\le3.
\tag{F12}
\]

Therefore

\[
\boxed{d_1+d_2\le5,\qquad \sigma\le4.}
\tag{F13}
\]

If one Hessian bundle is trivial, say \(M_1=\mathcal O_B\), then \(M_2^{-1}=\omega_B\), and

\[
h^0(N_{B/Y})=h^0(\mathcal O_B)+h^0(\omega_B)
=b_i+h^1(\mathcal O_B)=b_i.
\]

Thus \(b_i\le3\), and \(\sigma\le b_i\le3\). Both Hessian bundles cannot be trivial because \(H^0(\omega_B)=0\) while \(B\) is nonempty. This proves (F4) in every case.

If \(D\) runs through the reduced components of \(B\), \(n_D\) is the generic multiplicity of \(Q\) along \(D\), and \(r_D=\deg((M_1M_2)|_D)\), then (F11)--(F13) also read

\[
\boxed{\sum_D n_Dr_D=\sigma+1\le5}
\tag{F14}
\]

when both Hessian bundles are nontrivial. This is a degree bound on the full canonical closed fiber. It does not bound its embedding dimension or the multiplicity of a component on which both Hessian degrees vanish.

## 4. From the socle to a uniform isolated base multiplicity

It suffices to treat \(b>49\). In particular \(b>9\), so residue concentration and the unique cDV base point apply. Let \(A_0\) be the selected trace factor and write

\[
P=\mathcal O_{W,p},\qquad I\subset P
\]

for the parameter ideal of the three actual gradient-minor sections. The canonical-vertex calculation gives

\[
0\longrightarrow A_0^*\longrightarrow\Lambda=P/I
\longrightarrow A_0\longrightarrow0,
\tag{F15}
\]

with square-zero kernel carrying its usual dual \(A_0\)-module structure. The full base ideal contains \(I\), and the image of \(J/I\) in \(A_0\) is its maximal ideal \(\mathfrak n_0\). Multiplying that kernel gives

\[
\mathfrak n_0A_0^*\subseteq(J/I)\cap A_0^*.
\]

Consequently

\[
\begin{aligned}
\operatorname{length}(P/J)
&\le1+\dim(A_0^*/\mathfrak n_0A_0^*)\\
&=1+\dim\operatorname{Soc}(A_0)\le5.
\end{aligned}
\tag{F16}
\]

This is the actual-ideal calculation from [the socle/colength section](tangent-curve-polarization.md#the-full-base-ideal-sees-the-socle), now combined with a bound that does not require the trace algebra to be curvilinear.

The local ring \(P\) has dimension three and multiplicity at most two because \(p\) is cDV (the smooth case has multiplicity one). Lech's inequality for an \(\mathfrak m_p\)-primary ideal says

\[
e(J,P)\le3!\,e(P)\,\operatorname{length}(P/J).
\]

All hypotheses hold, and (F16) gives

\[
\boxed{1\le e(J,P)\le60.}
\tag{F17}
\]

See [Lech, Theorem 3][lech], or the exact modern formulation in [Ma--Smirnov, Theorem 1][lech-modern]. Only the classical inequality is used. No strict or asymptotic improvement, regularity of \(P\), or regular-sequence hypothesis on \(J\) is required.

For the selected factor, (F5) is also the actual full base scheme upstairs. Indeed the three minor sections generate \(I_B L\), and restriction of all global sections is \(\ker\ell\). On \(B_0\) this image is \(\mathfrak n_0\), while on every other connected factor it contains the unit. Thus

\[
J\mathcal O_Y=I_Q,\qquad
Q=B_0/\mathfrak n_0\mathcal O_{B_0}.
\tag{F18}
\]

We will not assume that this Cohen--Macaulay genus-zero curve is locally planar.

## 5. An arbitrary smooth principalization suffices

Choose a projective smooth principalization of the full ideal \(J\mathcal O_Y\):

\[
\beta:\widetilde Y\longrightarrow Y,\qquad
J\mathcal O_{\widetilde Y}=\mathcal O_{\widetilde Y}(-G),\qquad
M=\beta^*L-G.
\tag{F19}
\]

It exists in characteristic zero and can be chosen as a sequence of blowups of smooth centers, with an isomorphism outside the base support. The full linear system makes \(M\) globally generated, and

\[
h^0(\widetilde Y,M)=h^0(Y,L)=b+2.
\tag{F20}
\]

All original sections vanish along the full ideal; conversely multiplication by the exceptional section embeds the moving space into \(H^0(\beta^*L)\).

The moving intersection is

\[
\boxed{M^3=A^3-e(J)=2b-e(J).}
\tag{F21}
\]

For a direct justification valid for arbitrary full base schemes, take three sufficiently general global sections of \(A\). They give a parameter reduction of the \(\mathfrak m_p\)-primary ideal \(J\). Since \(P\) is Cohen--Macaulay, their local intersection multiplicity at \(p\) is \(e(J)\). Away from \(p\), their intersection is the moving intersection computed by their lifts to \(M\), while their total Cartier intersection is \(A^3\). The exceptional divisor on the principalization has dimension two, so three general hyperplanes avoid its image under the moving morphism and create no additional intersection points there. If the moving image had dimension at most two, the moving intersection would be zero and the same identity would hold. This also explains why (F21) cannot be replaced by a colength identity.

By (F17), \(b>30\) makes \(M^3>0\), in particular for \(b>49\). Thus \(M\) is nef and big and its image is a threefold. This is the sole purpose of the initial constant sixty.

The pulled-back holomorphic volume form has effective zero divisor:

\[
K_{\widetilde Y}=\sum_j a_jE_j\ge0.
\tag{F22}
\]

This is the relative canonical divisor of a birational morphism between smooth varieties with \(K_Y\) trivial. We do not need \(K_{\widetilde Y}=G\). That equality held for a planar lci blowup, but is neither assumed nor generally true for this arbitrary principalization.

## 6. Complete sectional restriction and Clifford's inequality

Take a smooth complete intersection \(C_M\) of two general members of \(|M|\). Smoothness follows from Bertini. Kawamata--Viehweg vanishing and Serre duality on the smooth \(\widetilde Y\) give

\[
H^i(\widetilde Y,-kM)=0
\quad(0\le i\le2,\ k>0).
\tag{F23}
\]

Also \(H^1(\mathcal O_{\widetilde Y})=0\), by smooth projective birational invariance from \(Y\). The untwisted Koszul resolution of \(C_M\) gives \(H^0(\mathcal O_{C_M})=\mathbf C\), so \(C_M\) is connected and therefore integral. Twisting the same resolution by \(M\) gives

\[
0\longrightarrow\mathcal O_{\widetilde Y}(-M)
\longrightarrow\mathcal O_{\widetilde Y}^{\oplus2}
\longrightarrow I_{C_M}M\longrightarrow0.
\]

It follows that \(h^0(I_{C_M}M)=2\), \(H^1(I_{C_M}M)=0\), and

\[
\boxed{h^0(C_M,M|_{C_M})=b,}
\tag{F24}
\]

with surjective restriction from the whole moving section space.

Set \(d=M^3>0\) and \(\kappa=K_{\widetilde Y}M^2\ge0\). The last inequality follows from (F22) and nefness of \(M\). Adjunction gives

\[
\deg M|_{C_M}=d,\qquad
g(C_M)=1+d+\frac{\kappa}{2}\ge d+1.
\tag{F25}
\]

Riemann--Roch and (F24) imply

\[
h^1(C_M,M|_{C_M})
=b-d+g(C_M)-1=b+\frac{\kappa}{2}\ge b.
\]

Thus \(M|_{C_M}\) is a special line bundle on a smooth integral curve, with at least two sections and at least two residual sections. The classical Clifford inequality gives \(b\le d/2+1\). Combined with (F21), this is the decisive improvement

\[
\boxed{d\ge2b-2,\qquad e(J)=2b-d\le2.}
\tag{F26}
\]

Only the smooth-curve Clifford inequality is used; it is recalled in [Franciosi--Tenni, Introduction][clifford]. No Clifford theorem for a nonreduced or reducible curve is assumed. The original tangent curve's possible failure of numerical three-connectedness is irrelevant to this step.

## 7. The global map has degree two and minimal-degree image

Let \(h:\widetilde Y\to Z\subset\mathbf P^{b+1}\) be the moving morphism, of generic degree \(n\). Its image is nondegenerate of dimension three, so \(\deg Z\ge b-1\). By (F26) and positivity of the base multiplicity,

\[
2b-2\le d=2b-e(J)\le2b-1,\qquad
d=n\deg Z,\qquad n\le2.
\tag{F27}
\]

If \(n=1\), the general \(C_M\) maps birationally onto a nondegenerate integral curve in \(\mathbf P^{b-1}\). Surjectivity in (F24) ensures this span. The two possibilities give the following contradiction to Castelnuovo's bound:

| \(e(J)\) | Image-curve degree \(d\) | Lower bound for \(g(C_M)\) | Castelnuovo upper bound \(\pi(d,b-1)\) |
| --- | --- | --- | --- |
| \(1\) | \(2b-1\) | \(2b\) | \(b+2\) |
| \(2\) | \(2b-2\) | \(2b-1\) | \(b\) |

The displayed values follow by writing \(d-1=2(b-2)+\epsilon\), with \(\epsilon=2\) or \(1\), respectively. They hold for \(b\ge5\). In both rows the lower bound exceeds the upper bound. Therefore \(n=2\). The equality \(d=2\deg Z\) makes \(e(J)=2b-d\) even, and (F26) forces

\[
\boxed{e(J)=2,\qquad\deg Z=b-1.}
\tag{F28}
\]

This covers the smooth-point possibility in the initial multiplicity estimate; it does not silently assume \(e(\mathfrak m_p)=2\) before singularity is known. It also avoids the equality classification in Clifford's theorem. The classical irreducible-curve genus bound is the one used in the ribbon proof; see [Eisenbud--Green--Harris, §1][castelnuovo].

## 8. Completion using the retained index and branch theorems

The quadratic function-field extension in (F28) gives a birational involution of \(Y\). Comparison of the nowhere vanishing volume form on a common smooth resolution shows that it is an isomorphism in codimension one. It preserves \(L\), because it fixes the rational \(|L|\)-map. Therefore it acts on the full section ring and descends to a regular involution of \(W\). Its quotient is rational, since the minimal-degree image \(Z\) is rational.

The retained [quotient-index lemma](tangent-curve-polarization.md#the-quotient-index-dichotomy-needs-only-the-retained-data) now has all its hypotheses: (F2), the unique cDV base point, the regular involution and rational quotient, and the proved multiplicity two. Its Cartier branch gives \(b\le9\). In the other branch it gives the even equivariant cDV equation whose quadratic tangent cone is reduced.

For that remaining branch, the [normal quadratic blowup](tangent-curve-polarization.md#the-normal-quadratic-blowup-and-its-exact-charge) has

\[
J\mathcal O_{W'}=\mathcal O_{W'}(-E_p),\qquad
K_{W'}=E_p,\qquad E_p^3=2,
\tag{F29}
\]

where \(E_p\) is a reduced connected quadric. These equalities use Rees' multiplicity criterion on the singular cDV branch. The exact ideal equality, including the integral-equation argument, is explained in [the ribbon proof, §7](tangent-ribbon-base.md#7-the-normalized-blowup-gives-incompatible-orders-of-the-same-ideal).

The Stein double cover of \(Z\) has the effective even degree-two divisor \(\Delta\), reduced branch divisor \(R_{\rm br}\sim-2K_Z+\Delta\), and klt subpair

\[
\left(Z,\frac{R_{\rm br}-\Delta}{2}\right).
\]

Their verification from (F29) and the original volume form is in [the degree-two branch package](tangent-curve-polarization.md#the-degree-two-branch-package). The [minimal-image branch bound](tangent-curve-polarization.md#completion-of-the-branch-bound) gives a nontrivial fibration or \(b\le49\). Its smooth-scroll descent uses the connected quadric on \(W'\), so reducibility of the full base on \(Y\) causes no additional hypothesis.

This proves (F3). A nonfibered example with \(b>49\) cannot exist within the retained actual-kernel sector.

## 9. What has and has not been closed

The new inputs form the explicit chain

\[
\begin{gathered}
H^1(\mathcal O_{B_i})=0
\Longrightarrow Q_i\text{ is CM with }H^0=\mathbf C,\ H^1=0,\\
\text{Hessian duality and }h^0N\le3
\Longrightarrow\dim\operatorname{Soc}(A_i)\le4,\\
\operatorname{length}(P/J)\le5
\Longrightarrow e(J)\le60
\Longrightarrow M\text{ big for }b>30,\\
\text{smooth sectional Clifford and Castelnuovo}
\Longrightarrow e(J)=2\text{ and degree-two minimal image},\\
\text{retained index and branch package}
\Longrightarrow Y\text{ fibered or }L^3\le98.
\end{gathered}
\]

Sixty is a starting estimate, not the final base multiplicity. The argument uses a smooth principalization and only \(K_{\widetilde Y}\ge0\); it does not assume that an arbitrary singular blowup is normal or canonical. This removes the nonplanar and reducible-support obstruction left by the previous batches.

The [rational-tree note](tangent-rational-tree.md) records independent structure of the original tangent graph and trace factors. The [planar-base note](tangent-planar-base.md) retains the stronger conclusion \(b\le9\) when every generic component of a locally planar full base is nonreduced. Neither is an additional hypothesis for (F3).

The unrestricted problem still requires a valid route placing arbitrary Calabi--Yau threefolds in this actual-kernel sector, or providing another bounded selector. This note does not prove that route, replace hypotheses of the inherited quotient-index/branch results, or control arbitrary marked flop paths or singular Type III branch multiplicities. A nef-big volume bound for a supplied \(L\) is not by itself a complete universal deformation-finiteness theorem.

## References and verification boundary

[source]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-source-constraint.md
[trace]: https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-trace-selection.md
[lech]: https://archive.ymsc.tsinghua.edu.cn/pacm_download/116/6962-11512_2007_Article_BF02591323.pdf
[lech-modern]: https://arxiv.org/pdf/2203.06739
[clifford]: https://pagine.dm.unipi.it/franciosi/lavori/clifford.pdf
[castelnuovo]: https://www.numdam.org/item/AST_1993__218__187_0.pdf

- Same-dimensional canonical-module duality: [Stacks 47.16.5](https://stacks.math.columbia.edu/tag/0A7U), together with finite duality; the sheaf inclusion is also the automatic-adjunction construction in [CFHR, Lemma 2.4](https://people.dm.unipi.it/franciosi/lavori/embeddings.pdf). Cohen--Macaulayness of the quotient is proved before invoking it.
- C. Lech, *Note on multiplicities of ideals*, Ark. Mat. 4 (1960), Theorem 3, printed pp. 74--75; [original paper][lech]. The dimension/rank condition there is automatic for an \(\mathfrak m\)-primary ideal. [L. Ma and I. Smirnov, *Uniform Lech's inequality*, Theorem 1][lech-modern] states the precise classical inequality in modern notation.
- The smooth-curve Clifford inequality, recalled in [M. Franciosi and E. Tenni, *On Clifford's theorem for singular curves*, Introduction][clifford]. Only its classical smooth case is used.
- [D. Eisenbud, M. Green and J. Harris, *Higher Castelnuovo theory*, §1][castelnuovo], for the classical genus bound with the two displayed substitutions.
- The actual canonical-vertex extension, quotient-index theorem, Rees application and scroll branch estimates are inherited as documented in [polarization](tangent-curve-polarization.md) and [source](source.md). This is a focused verification of their new inputs, not a new audit of the entire source corpus or its accepted external manuscripts.

The canonical closed fiber and socle calculation, moving-intersection formula, complete sectional restriction, use of Clifford, and both possible base multiplicities were checked independently within this batch. Those checks are not external mathematical certification.
