# Degree-one image geometry: actual point unloading and the remaining base defect

**Fourth-continuation update:** [Marked-tuple base preservation](marked-tuple-base-preservation.md) identifies the first image exactly as \(Y_U=\operatorname{Bl}_{\mathcal P}Y_H\). Thus unloading returns the original first \(H\)-image, \(\delta_{\rm res}=V-d_H\), and the section increment below is exact in every degree. [Uniform residual adjoint recovery](uniform-residual-adjoint-recovery.md) proves \(\sigma_{\rm res}=\sigma_H\ge1/2\), so the pre-unloading endpoint is exactly \(2/m\). These strengthen the earlier conditional formulas without changing their source-volume boundary.

Date: 2026-10-29 (UTC). Status: new deductions after the full-\(U\) birationality theorem, within the inherited minimum-selector framework. This note proves a projective operation on the normalized first image, separately identifies the full point-divisor section model, and preserves the distinction between their volumes and the original source volume. The source trace and the full point-ring model are tracked separately throughout.


All minimum-selector, nonfibred smooth-flop and adopted-input hypotheses remain exactly those in [assumption-audit.md](assumption-audit.md). In particular, the available positivity and section atomicity are not asserted for an arbitrary nef-big polarization. The exact retained tuple and preceding birationality theorem are in [marked-companion-volume-exclusion.md](marked-companion-volume-exclusion.md).

## 1. Actual data and assertions

Use the actual full \(U\)-system of the current attempt. Write
\[
\pi:X_{\mathcal P}\to X,\qquad
Q_m=\pi^*H-m\sum_iE_i,
\qquad U=H^0(X_{\mathcal P},Q_m),
\]
with \(m=\lfloor V^{1/4}\rfloor\ge51\) and the exact retained count
\[
N=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor-21.
\]
The preceding marked-companion proof gives \(\mathbf C(U)=\mathbf C(X)\). The actual point positivity gives \(Q_{m+5}\) nef-big and simultaneous full \(m,m+1,m+2\) jets.

Principalize the residual \(U\)-base away from the marked planes:
\[
p:W\to X_{\mathcal P},\qquad a=\pi p.
\]
Let \(g:W\to Y\) map to the normalization of the first \(U\)-image, with its ample Cartier hyperplane \(B\). Thus \(g\) is now proper birational and
\[
P=p^*Q_m=M+F_{\rm res},\qquad
M=g^*B,\qquad F_{\rm res}\ge0.
\tag{1}
\]
The \(E_i\) are unchanged on \(W\), and \(F_{\rm res}\) is disjoint from them. Let \(T_i=g(E_i)\), embedded Veronese planes with \(B|_{T_i}=\mathcal O_{\mathbf P^2}(m)\).

The following are proved below.

1. \(g\) is an isomorphism on neighbourhoods of the entire marked planes. In particular, \(Y\) is smooth there and \(N_{T_i/Y}=\mathcal O_{\mathbf P^2}(-1)\).
2. The integral Cartier divisor
   \[
   D=B+m\sum_iT_i
   \tag{2}
   \]
   is semiample. Its projective contraction \(c:Y\to Y^-\) contracts exactly those planes to distinct smooth points. It descends to an ample **Cartier** line bundle \(L\) on \(Y^-\), with \(c^*L=D\).
3. There is an explicit smooth projective \(W^-\), obtained by the same residual blowups directly on \(X\), and a commuting diagram
   \[
   W\to W^-\xrightarrow{a^-}X,\qquad
   W^-\xrightarrow{g^-}Y^-,
   \]
   such that
   \[
   \boxed{(g^-)^*L=(a^-)^*H-F_{\rm res}^- .}
   \tag{3}
   \]
   All prescribed point conditions are removed; the whole residual base divisor is retained.
4. The exact restored volume is
   \[
   \boxed{L^3=D^3=B^3+Nm^3,}
   \tag{4}
   \]
   so the remaining loss is
   \[
   \boxed{
   0\le\delta_{\rm res}:=V-L^3
   =Q_m^3-M^3<26V^{3/4}.}
   \tag{5}
   \]
   In particular \(L^3=V-O(V^{3/4})\), not a sublinear source-volume competitor.
5. For all sufficiently large integers \(n\),
   \[
   \boxed{
   h^0(Y,nD)-h^0(Y,nB)
   =N\binom{nm+2}{3}.}
   \tag{6}
   \]
   This recovers precisely the prescribed point-jet length in every large degree.

The arguments of §§2–5 work with unequal orders \(m_i\), replacing \(Nm^3\) by \(\sum m_i^3\) and the right side of (6) by \(\sum_i\binom{nm_i+2}{3}\).

## 2. Why the first normalized image is smooth along the marked planes

The next-jet surjection gives differential rank three at **every** point of each \(E_i\), not just at its generic point. To see this, choose a linear form \(x_0\) nonzero in the tangent direction represented by the chosen point of \(E_i\), and complete it to local coordinates. On the chart
\[
x_0=t,\qquad x_1=tu,\qquad x_2=tv,
\]
prescribe the jets of four sections to be
\[
x_0^m,\quad x_0^{m-1}x_1,\quad x_0^{m-1}x_2,\quad x_0^{m+1}
\pmod{\mathfrak m^{m+2}}.
\]
After dividing by the first section and removing the common exceptional order, their ratios have first differentials \(du,dv,dt\) at \(t=0\).

The composite \(W\to Y\to\mathbf P(U^*)\) therefore has injective tangent map at every marked point on \(W\). Hence so does \(g\). The fibre of \(g\) through such a point has zero tangent space there, and is an isolated reduced point locally.

Because \(g\) is proper birational and \(Y\) is normal, \(g_*\mathcal O_W=\mathcal O_Y\), and every fibre is connected. An isolated point in a noetherian fibre is an open-and-closed component, so that fibre cannot contain any other point or positive-dimensional component. Thus the entire fibre over each point of \(T_i\) consists of its unique marked preimage.

The proper morphism \(g\) is consequently finite over a neighbourhood of that target point. A finite birational morphism to a normal variety is an isomorphism. Taking the union of these neighbourhoods gives an isomorphism around the whole \(T_i\).

This addresses the potentially dangerous extra-fibre issue: additional positive-dimensional fibres cannot hide elsewhere over the marked plane, because they would disconnect a fibre containing the isolated immersed marked point.

It follows that \(T_i\) is a Cartier divisor on \(Y\), smooth with normal bundle \(\mathcal O(-1)\). Cartierness is local near its support and trivial on the complement, so it holds even if \(Y\) is singular or not \(\mathbf Q\)-Gorenstein elsewhere.

## 3. A projective contraction without a \(\mathbf Q\)-Gorenstein assumption

Set \(D=B+\sum_i m_iT_i\), with disjoint planes. It is Cartier,
\[
D|_{T_i}\simeq\mathcal O_{T_i},
\tag{7}
\]
and it has positive degree on every curve not contained in a \(T_i\):
\[
DC=BC+\sum_i m_i(T_iC)>0.
\tag{8}
\]
Here each \(T_iC\ge0\) for a curve not contained in that effective Cartier divisor.

Nefness and bigness alone are not used to claim semiampleness. Instead use the following direct cohomological proof.

For \(n\) sufficiently large, \(nB\) is globally generated and
\(H^1(Y,nB)=0\), by Serre vanishing. Add the planes one copy at a time, up to \(nm_i\) copies of each \(T_i\). At the \(\ell\)-th step for \(T_i\), the restriction term in the divisor sequence is
\[
\mathcal O_{T_i}(nm_i-\ell).
\tag{9}
\]
Other marked planes are disjoint and do not alter this restriction.

Every line bundle on \(\mathbf P^2\) has zero \(H^1\). Induction therefore preserves \(H^1=0\) at all these steps, and makes the restriction map on \(H^0\) surjective at each step. At \(\ell=nm_i\) the restriction is \(\mathcal O_{T_i}\), so some global section is nonzero on all of \(T_i\). Later additions of disjoint planes preserve that nonvanishing.

Off the planes, the globally generated \(nB\)-sections, multiplied by the defining section of \(n\sum m_iT_i\), generate \(nD\). Together with the preceding nonzero constants on each plane, this proves that \(|nD|\) is globally generated for all sufficiently large \(n\).

Let
\[
c:Y\to Y^-=\operatorname{Proj}R(Y,D)
\]
be the resulting contraction with connected fibres and normal projective target. It is birational: off the planes the included \(nB\)-subsystem is an embedding for \(n\) large. Equations (7)–(8) show that its only positive-dimensional fibres are the \(T_i\). Connectedness prevents two distinct disjoint planes, or an extra isolated point, from lying over the same image. Hence it contracts exactly the marked planes to distinct points and is an isomorphism elsewhere.

This proves projectivity without using a base-point-free theorem on a possibly non-\(\mathbf Q\)-Gorenstein \(Y\).

## 4. Smooth contraction points and integral descent via commuting blowups

There is a particularly concrete smooth model of the unloaded construction. Every centre of the residual principalization \(p\) is disjoint from the unchanged marked planes. A closed smooth centre away from these planes descends through the point blowup to a closed smooth centre away from the original \(q_i\). Blowups along disjoint centres commute.

Perform the same residual blowups directly on \(X\). Inductively this constructs a smooth projective \(W^-\) and a proper birational map \(a^-:W^-\to X\), still an isomorphism around the marked \(q_i\), such that
\[
W=\operatorname{Bl}_{\{q_i\}}W^-.
\tag{10}
\]
Let \(r:W\to W^-\) denote this ordinary point blowdown. No abstract contraction theorem or MMP step is needed: it is the explicit reordering of the original disjoint blowups.

The morphism \(c\circ g\) is constant on the fibres \(E_i\) of \(r\), and therefore descends to
\[
g^-:W^-\to Y^-.
\]
For completeness, descent can be checked on affine opens of \(Y^-\): properness of \(r\) supplies saturated source neighbourhoods, and \(r_*\mathcal O_W=\mathcal O_{W^-}\) descends their coordinate functions.

Since \(g^{-1}(T_i)=E_i\), the fibre of \(g^-\) over the contracted point of \(T_i\) is its single smooth point \(q_i\) on \(W^-\). Proper birationality and normality of \(Y^-\) again make \(g^-\) an isomorphism around it. Thus \(Y^-\) is smooth at all the new contraction points.

The divisor \(D\) defines a Cartier class outside those points after pushforward. Since the points are smooth, that class extends to a Cartier divisor \(L\) on \(Y^-\). The difference \(c^*L-D\) is supported on the \(T_i\). Its restriction to each plane is trivial by (7), while \(\mathcal O_{T_i}(T_i)=\mathcal O(-1)\); thus each difference coefficient is zero. Hence
\[
c^*L=D.
\tag{11}
\]
A positive multiple of \(L\) is the ample bundle of the projective contraction, so \(L\) is ample.

The same argument gives the pullback identity (3). Indeed \(g\) is an isomorphism over the marked planes, so
\[
g^*D=M+\sum_i m_iE_i=a^*H-F_{\rm res}.
\]
The divisor \(F_{\rm res}\) is disjoint from those planes and is the pullback under \(r\) of the unchanged residual divisor \(F_{\rm res}^-\). Since \(a=a^-r\), descending the displayed equality gives
\[
(g^-)^*L=(a^-)^*H-F_{\rm res}^-.
\]

## 5. Exact volume and Hilbert-function recovery

On each marked plane,
\[
B^2T_i=m_i^2,\qquad
BT_i^2=-m_i,\qquad T_i^3=1.
\]
All cross terms between different planes vanish. Therefore
\[
\begin{aligned}
D^3-B^3
&=\sum_i\left(3m_iB^2T_i+
3m_i^2BT_i^2+m_i^3T_i^3\right)\\
&=\sum_i m_i^3.
\end{aligned}
\tag{12}
\]

The cohomological proof in §3 gives more. Its \(H^0\)-increments at the successive copies of \(T_i\) are \(h^0(\mathbf P^2,\mathcal O(k))\), for \(k=nm_i-1,\ldots,0\). Thus
\[
\begin{aligned}
h^0(Y,nD)-h^0(Y,nB)
&=\sum_i\sum_{k=0}^{nm_i-1}\binom{k+2}{2}\\
&=\sum_i\binom{nm_i+2}{3},
\end{aligned}
\tag{13}
\]
for every sufficiently large \(n\).

For the actual equal-order construction,
\[
V-L^3=V-Nm^3-B^3=Q_m^3-M^3.
\]
Both \(p^*Q_m\) and \(M\) are nef, and their difference is effective; hence the right side is nonnegative. The established numerical bound \(Q_m^3<26m^3\le26V^{3/4}\) proves (5).

Since \(Nm^3=V-O(V^{3/4})\), the operation restores almost all the original source volume. Its newly produced ample volume is \(V-O(V^{3/4})\), not \(O(V^{3/4})\).

## 6. The exact residual source filtration

The point-unloaded polarization has source trace \(H\), but its complete ring still imposes residual conditions. Define
\[
\mathfrak a_n
=(a^-)_*\mathcal O_{W^-}(-nF_{\rm res}^-)\subseteq\mathcal O_X.
\tag{14}
\]
These are coherent ideals whose cosupport (the support of \(\mathcal O_X/\mathfrak a_n\)) has codimension at least two and avoids the marked points. Projection formula and birational normal pushforward give
\[
\boxed{
H^0(Y^-,nL)
=
H^0(X,nH\otimes\mathfrak a_n).
}
\tag{15}
\]
Every residual divisorial valuation is retained in (14). Taking the reflexive hull would erase precisely the outstanding conditions and return \(\mathcal O_X\); no such erasure is made here.

Because \(Q_{m+5}\) is nef-big,
\[
nQ_m-K_{X_{\mathcal P}}
=n\pi^*H-(nm+2)\sum E_i
\]
is nef-big for every \(n\ge1\). Kawamata–Viehweg vanishing therefore gives
\[
h^0(X,nH)-h^0(X_{\mathcal P},nQ_m)
=N\binom{nm+2}{3}.
\tag{16}
\]
Combining (13) and (16), for \(n\gg0\),
\[
\boxed{
h^0(X,nH)-h^0(Y^-,nL)
=
h^0(X_{\mathcal P},nQ_m)-h^0(Y,nB).
}
\tag{17}
\]
Point unloading preserves the entire remaining graded defect, rather than hiding it in an asymptotic statement.

In particular,
\[
\lim_{n\to\infty}\frac6{n^3}
\left(h^0(X,nH)-h^0(Y^-,nL)\right)
=\delta_{\rm res}.
\tag{18}
\]

If \(F_{\rm res}^-=0\), (3) and birational pushforward identify the entire ring with \(R(X,H)\), so \(Y^-\) is the original ample full-ring model and \(L^3=V\).

In (3), \(F_{\rm res}^-\) is effective and \(a^-\)-exceptional. On every curve contracted by \(g^-\),
\[
F_{\rm res}^-C=((a^-)^*H)C\ge0.
\]
Therefore \(F_{\rm res}^-\) is \(g^-\)-nef. If all its components were \(g^-\)-exceptional, the usual negativity lemma, on the smooth source and normal target, would force \(F_{\rm res}^-\le0\). No target \(\mathbf Q\)-Gorenstein hypothesis is required for this application.

For nonzero \(F_{\rm res}^-\), choose a component \(S\) mapping onto a prime \(G\subset Y^-\). A proper birational morphism to a normal target is an isomorphism at the generic point of \(G\). Hence
\[
\operatorname{ord}_G(\Omega_X)=a_X(S)>0.
\]
All other target prime coefficients are nonnegative: the corresponding valuations are either source primes, with coefficient zero, or exceptional over smooth \(X\), with positive discrepancy. Thus \(K_{Y^-}^{\Omega_X}\) is a nonzero effective canonical Weil divisor.

This conclusion concerns the canonical class of the target, not a claim of noncanonical singularities. It precludes a crepant CY interpretation but does not require \(K_{Y^-}\) to be \(\mathbf Q\)-Cartier.


This is the degree-one normalization/base obstruction after all prescribed points have been removed.

## 7. The different full section model of \(Q_m\)

The normalized first image \(Y\) must remain distinct from the full ring model.

Use the inherited Cartier ample contraction
\[
f:X\to Z_H,\qquad H=f^*A,
\]
where \(A\) is ample Cartier, \(Z_H\) is Gorenstein canonical and \(K_{Z_H}\sim0\). It is the full section model of \(H\); at sufficiently large \(V\) in the stated residual sector it is also the previously proved small terminal model.

Choose the actual very-general marked points in the open locus where \(f\) is an isomorphism, so their images are distinct smooth points of \(Z_H\). Let
\[
Z_{\mathcal P}=\operatorname{Bl}_{f(\mathcal P)}Z_H,
\qquad
A_m=\beta^*A-m\sum_iE_i'.
\]
There is a commutative crepant map \(f_{\mathcal P}:X_{\mathcal P}\to Z_{\mathcal P}\), and
\[
Q_m=f_{\mathcal P}^*A_m.
\]

The certified nefness of \(Q_{m+5}\) descends to \(A_{m+5}\). Since \(A\) is ample and the points are smooth, \(\beta^*A-\varepsilon\sum E_i'\) is ample for sufficiently small \(\varepsilon>0\). The class \(A_m\), with \(0<m<m+5\), is a positive convex combination of such an ample class and the nef class \(A_{m+5}\). Hence it is ample.

It follows that
\[
\boxed{
\operatorname{Proj}R(X_{\mathcal P},Q_m)
=Z_{\mathcal P},\qquad
K_{Z_{\mathcal P}}=2\sum_iE_i'.}
\tag{19}
\]
This full ring model is the actual ordinary point blowup of the CY ample model; no unknown residual extraction survives there. Contracting its marked planes returns \(Z_H\), and its polarization becomes \(A\) with volume \(V\).

In contrast, normalizing the first \(U\)-image preserves the residual base valuation filtration. Its point-unloaded model \(Y^-\) need not equal \(Z_H\) unless that filtration vanishes.

## 8. A further consequence for the original first \(|H|\)-image

Let \(d_H\) be the cube of the generated moving divisor of the original complete \(|H|\) on a common resolution. Then
\[
\boxed{V-26V^{3/4}<L^3\le d_H\le V.}
\tag{20}
\]

The very-general marked tuple is chosen outside the proper closed base locus of the original full \(|H|\); this already follows from the allowed very-general choice but should be stated when using §8.

Away from the marks, inclusion \(U\subset H^0(X,H)\) gives inclusion of base ideals
\[
\mathfrak b_U\subseteq\mathfrak b_{|H|}.
\]
At the marks the latter ideal is the unit ideal. After principalizing \(\mathfrak b_{|H|}\) on a further common resolution \(\rho:T\to W^-\), its full base divisor \(F_H\) therefore satisfies
\[
0\le F_H\le\rho^*F_{\rm res}^-.
\]
The actual generated full-\(|H|\) moving divisor consequently obeys
\[
M_H=\rho^*(a^-)^*H-F_H
\ge\rho^*((a^-)^*H-F_{\rm res}^-)
=\rho^*(g^-)^*L.
\]
Both divisors are nef-big, and volume monotonicity gives
\[
d_H=M_H^3\ge L^3=V-\delta_{\rm res}.
\]
The other inequality \(d_H\le V\) follows from the nonnegative full base divisor. This verifies (20) without discarding any source or infinitely-near base valuation.

This is a bound for an auxiliary first-image loss, not a new source divisor. The stronger comparison in every individual degree is proved in [degree-one-section-rings.md, §3](degree-one-section-rings.md#3-a-new-degree-by-degree-comparison-with-the-original-first-image).

## 9. Exact recovery endpoint before and after point unloading

Use the source CY volume form to define canonical divisors. Because all residual blowups are disjoint from the marked planes, on the actual smooth \(W\) one has
\[
a^*H-M=m\sum_iE_i+F_{\rm res},
\qquad
K_W=2\sum_iE_i+K_{\rm res}.
\tag{21}
\]
The residual canonical divisor is supported away from the \(E_i\), and the coefficient of a residual exceptional prime \(S\) is the **ordinary discrepancy** \(a_X(S)\), not its log discrepancy.

Define
\[
\sigma_{\rm res}
=\min_{\operatorname{ord}_S(F_{\rm res})>0}
\frac{a_X(S)}{\operatorname{ord}_S(F_{\rm res})},
\tag{22}
\]
with \(\sigma_{\rm res}=+\infty\) if the residual divisor is zero.

Section 2 of [intrinsic-recovery-threshold.md](intrinsic-recovery-threshold.md) applies to any such smooth common-model data with nef-big source trace and nef-big transfer divisor. It does not need the finite-cover hypotheses of that note's later Section 3. Applying the exact complete-ring and full-volume endpoint statement to (21) gives
\[
\boxed{\sigma_{\rm before}
=\min\{2/m,\sigma_{\rm res}\}.}
\tag{23}
\]
Explicitly, for rational \(0<t\le\sigma_{\rm before}\),
\[
H^0(W,n(K_W+tM))=H^0(X,ntH)
\]
in every sufficiently divisible degree, and
\[
\operatorname{vol}_W(K_W+tM)=t^3V.
\]
For \(t>\sigma_{\rm before}\), the full volume is strictly smaller than \(t^3V\), by the elementary positive-asymptotic-section-loss argument in that lemma.

After the actual point unloading,
\[
(a^-)^*H-(g^-)^*L=F_{\rm res}^-,
\qquad K_{W^-}=K_{\rm res}^-,
\]
with exactly the same coefficients on every residual prime. Thus
\[
\boxed{\sigma_{\rm after}=\sigma_{\rm res}.}
\tag{24}
\]
The endpoint weakly increases. It need not increase strictly: if \(\sigma_{\rm res}\le2/m\), the residual obstruction already controls both models. If \(F_{\rm res}=0\), the new endpoint is infinite.

Meanwhile the auxiliary moving volume increases by exactly \(Nm^3\), from \(M^3<26V^{3/4}\) to
\[
L^3=M^3+Nm^3=V-\delta_{\rm res}.
\]
Thus this actual construction explicitly exchanges the small auxiliary volume for the marked recovery cost. It does not retain a sublinear volume after removing that cost.

In particular, this specific small-volume model always satisfies
\[
\sigma_{\rm before}\le2/m.
\]
Along a hypothetical unbounded sequence of sources realizing the adopted setup, this is \(O(V^{-1/4})\). This is the smooth complete-volume recovery endpoint; it is **not** the old relative quotient-MMP number \(\tau\). No actual unbounded CY family has been constructed, and the statement must not be advertised as such a counterexample.

## Sources and evidence status

- [Marked-companion theorem](marked-companion-volume-exclusion.md), for the actual jets and principalization; [section-ring comparison](degree-one-section-rings.md), for the all-degree defect theorem.
- Reference snapshot 535f63be490220aa2c32d32dcb444323f30d7892:
  [degree-one-normalization-base-obstruction.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/degree-one-normalization-base-obstruction.md), for the distinction of the normalized first ring and full ring, Cartier ample model, and extracted canonical divisor obstruction.
- The specified iterated-degree-production.md and crepant-volume-recovery.md retain their warnings: source saturation restores the original polarization volume.
- [Jie Liu, Note on quasi-polarized canonical Calabi–Yau threefolds, Lemma 2.1(2)](https://arxiv.org/pdf/1809.00481), for integral Cartier descent of the nef-big source polarization. The contraction here is explicitly constructed by commuting the actual disjoint blowups.
- Serre vanishing, connected fibres of a proper birational morphism to a normal target, and finite-birational normal isomorphism are the standard algebraic-geometric inputs used explicitly above.

The new operations and identities require independent mathematical review. They do not prove a uniform source-volume bound, global Hodge/birational boundedness, or finiteness of all smooth deformation types.

