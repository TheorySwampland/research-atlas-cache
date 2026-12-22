# A common-pencil budget for every pair of base actions

Date: 2026-10-28, Asia/Shanghai. Status: new allocation theorem for actual finite conic boundary maps. Both trivial, mixed, and both nontrivial pencil-base actions are included. The proof keeps the actual common-polarization base terms; no bound on the relative Mordell–Weil translation is assumed. Imported cap-MMP hypotheses retain their source review status.

## Theorem and constants

Use the smooth projective semistable K3-path framework of the source and its two actual finite-boundary conic endpoints
\[
f_i:W_i\longrightarrow B_i,\qquad
h_i:S\longrightarrow B_i,\qquad i=1,2.
\tag{AC1}
\]
The common boundary \(S\) is a smooth projective K3; \(h_i\) is a finite double cover with nonsymplectic deck involution \(\sigma_i\). The source boundary-regularity argument makes \(W_i\) and \(B_i\) smooth, and \(B_i\) rational. Suppose both involutions preserve one primitive nonzero nef class \(F\), \(F^2=0\). Its complete linear system is a genus-one pencil.

Let \(m\in\{0,1,2\}\) be the number of involutions acting trivially on the pencil base. Put
\[
r=\operatorname{lcm}(1,\ldots,20),\qquad
T_m=8+12256m.
\tag{AC2}
\]
For the original cap/link occurrence list, with every repetition and its coefficient retained,
\[
A=A_1+A_2=\sum_\alpha c_\alpha C_\alpha,\qquad
c_\alpha\ge1/r,
\]
write \(M=\sum_\alpha c_\alpha\) and
\(G=\sum_\alpha c_\alpha g(\widetilde C_\alpha)\). Then
\[
\boxed{M\le34T_m,\qquad G\le(1+8mr)T_m.}
\tag{AC3}
\]
In particular:

| Trivial base actions \(m\) | \(T_m\) | Occurrence mass | Weighted normalization genus |
| --- | ---: | ---: | ---: |
| \(0\) | \(8\) | \(M\le272\) | \(G\le8\) |
| \(1\) | \(12264\) | \(M\le416976\) | \(G\le12264(1+8r)\) |
| \(2\) | \(24520\) | \(M\le833680\) | \(G\le24520(1+16r)\) |

The constants are deliberately coarse. They are independent of the K3, the pencil, the two involutions, the central polarization, and the orders of the generated automorphism group.

More precisely, there are individually invariant nef and big rational or real test classes \(P_i\), depending on the actual data, with
\[
P_i^2=4,\qquad P_iF=1,\qquad P_iC\ge1/34
\quad\text{for every prime curve }C\subset S.
\tag{AC4}
\]
With \(U_i=h_i^*\Delta_i\) the complete discriminant pullbacks, they satisfy
\[
\boxed{
P_1A_1+P_2A_2+\frac{P_1U_1+P_2U_2}{2}
\le T_m.
}
\tag{AC5}
\]
The theorem includes all reducible and nonreduced Kodaira fibers and does not require a section. It removes the base-action restriction from the preceding [finite-boundary vertical budget](reducible-pencil-vertical-budget.md). The present note proves the coefficient and genus inputs; terminal topology and whole-path Hodge transfer are separate deductions.

## Actual trace and the horizontal degree

All divisor equalities below are numerical unless indicated otherwise. The actual joint polarization supplies
\[
A_1=n_1+b_1-b_2\ge0,\qquad
A_2=n_2+b_2-b_1\ge0,
\tag{AC6}
\]
where \(b_i\) is nef and \(\sigma_i\)-invariant. These are the actual allocations and base terms of
[the pinned polarized cap MMP](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-cap-polarized-mmp.md),
at source commit \(8fd695b4692cba500887221f9a827c61d0c0cb93\).
The finite double-cover conic trace is
\[
n_i+\sigma_i^*n_i=4R_i-U_i,\qquad
U_i=h_i^*\Delta_i\ge0,
\tag{AC7}
\]
where \(R_i\) is the reduced ramification divisor. See
[the full-discriminant identity](full-discriminant-allocation.md) and
[source (CB6)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md).

If \(\sigma_i\) acts nontrivially on the pencil base, every fixed curve lies in one of the two fixed base fibers, so \(FR_i=0\). If its base action is trivial, its action on the relative differential of the generic genus-one curve is \(-1\), since its K3 two-form character is \(-1\). It is an inversion followed by a translation, with four fixed points on a general geometric fiber. Hence
\[
FR_i=\begin{cases}
0,&\text{nontrivial base action},\\
4,&\text{trivial base action}.
\end{cases}
\tag{AC8}
\]
Intersect (AC7) with \(F\) and sum:
\[
FA=8m-\frac{F(U_1+U_2)}2.
\]
Both effective sides have nonnegative \(F\)-degree. Consequently
\[
\boxed{0\le FA\le8m,\qquad F(U_1+U_2)\le16m.}
\tag{AC9}
\]
This recovers the horizontal part of the [general cap-fiber calculation](common-pencil-cap-fiber.md) directly from the full trace. In particular every horizontal original occurrence satisfies
\[
1\le FC_\alpha\le8mr.
\tag{AC10}
\]
No positive lower bound for \(Fb_i\) is assumed in this note.

## The common vertical functional

Let \(V\subset\operatorname{NS}(S)_{\mathbb R}\) be the span of \(F\) and all components of the reducible pencil fibers. For a full scheme fiber
\[
T=\sum_{j=1}^{k_T}m_jC_j\sim F,\qquad
s_T=\sum_jm_j,
\]
set
\[
\ell(C_j)=1/s_T,\qquad \ell(F)=1.
\tag{AC11}
\]
The preceding [vertical-budget proof, (RP7)–(RP12)](reducible-pencil-vertical-budget.md) establishes the following facts:

* \(\ell\) is well-defined on numerical vertical classes and invariant under every pencil-preserving automorphism.
* \(V_0=\ker(\ell:V\to\mathbb R)\) is negative definite, and \(V=\mathbb RF\oplus V_0\).
* The total finite root rank is at most \(\rho(S)-2\le18\).
* Every vertical prime has \(1/34\le\ell(C)\le1\).

These facts retain the whole-fiber relations. They use the genus-one fiber intersection statement and Kodaira table in
[Huybrechts, Chapter 11, Proposition 1.6 and Theorem 1.9](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf),
whose definition does not require a section.

For use below, omit one multiplicity-one component from every reducible fiber. The remaining component intersection matrix is the negative of a block diagonal ADE Cartan matrix \(\mathsf C\), of total rank at most eighteen. If \(C_j\) denotes these remaining components, then
\[
C_j-\ell(C_j)F
\]
form a basis of \(V_0\) with the same intersection matrix. Multiplicity-one components exist in every nonmultiple Kodaira fiber, including a genus-one pencil without a section. The kernel relations justify omitting them even when there is no global zero section.

## Canonical isotropic centers adapted to the actual base terms

Put \(u_i=Fb_i\ge0\). For each \(i\), choose an invariant class \(a_i\) with \(a_iF=1\), as follows:

* If \(u_i>0\), take \(a_i=b_i/u_i\).
* If \(u_i=0\), take any ample class \(H\), average \(H+\sigma_i^*H\), and normalize its \(F\)-degree to one.

Correct \(a_i\) by a signed vertical class so that its degree on every vertical prime becomes \(\ell(C)\). On a reducible fiber this is the solvable linear system
\[
I_Tx_i=(\,\ell(C_j)-a_iC_j\,)_j,
\tag{AC12}
\]
where \(I_T\) is its negative semidefinite intersection matrix. The right side is orthogonal to the kernel vector \((m_j)_j\), because
\[
\sum_jm_j(\ell(C_j)-a_iC_j)=1-a_iF=0.
\]
Average the resulting correction under \(\sigma_i\). Its component degrees remain unchanged, because \(\ell\) is invariant and \(a_i\) is individually invariant. Denote the corrected class by \(\widetilde q_i\), and set
\[
q_i=\widetilde q_i-\frac{\widetilde q_i^2}{2}F.
\tag{AC13}
\]
Then
\[
q_iF=1,\qquad q_i^2=0,\qquad
q_i|_V=\ell,\qquad \sigma_i^*q_i=q_i.
\tag{AC14}
\]
The subtraction in (AC13) changes neither the vertical component degrees nor the \(F\)-degree.

The actual base terms have decompositions
\[
\boxed{b_i=u_iq_i+t_iF+v_i,\qquad v_i\in V_0.}
\tag{AC15}
\]
When \(u_i>0\), this follows from the construction from \(b_i/u_i\). When \(u_i=0\), nefness gives \(b_i^2\ge0\), whereas \(b_i\in F^\perp\) gives \(b_i^2\le0\). The radical of the negative semidefinite form on \(F^\perp\) is precisely \(\mathbb RF\), so \(b_i=t_iF\); then take \(v_i=0\). Thus zero \(u_i\) does not cause a division problem or introduce an extra hypothesis.

Since both \(q_i\) restrict to \(\ell\) on \(V\),
\[
q_1v_i=q_2v_i=0,\qquad i=1,2.
\tag{AC16}
\]
Write
\[
s=q_1q_2.
\]
The difference \(q_1-q_2\) belongs to \(F^\perp\), so
\[
-2s=(q_1-q_2)^2\le0,\qquad s\ge0.
\tag{AC17}
\]
The number \(s\) measures a possible displacement between the two centers. It is not assumed bounded.

## Uniformly positive nef and big test classes

Set
\[
P_i=q_i+2F.
\tag{AC18}
\]
Then \(P_i^2=4\) and \(P_iF=1\). If \(C\) is vertical, \(P_iC=\ell(C)\ge1/34\).

If \(C\) is horizontal, put \(a=FC\in\mathbb Z_{\ge1}\) and decompose
\[
C=a q_i+(q_iC)F+w,\qquad w\perp q_i,F.
\]
The span of \(q_i,F\) is a hyperbolic plane, so \(w^2\le0\). As a prime curve on a K3, \(C^2\ge-2\). It follows that
\[
-2\le C^2=2a(q_iC)+w^2\le2a(q_iC),
\]
and therefore
\[
\boxed{P_iC=q_iC+2a\ge2a-\frac1a\ge1.}
\tag{AC19}
\]
Thus \(P_i\) is nef, and its positive square makes it big. All its prime degrees are uniformly positive, including horizontal roots. This proves (AC4); integrality of \(P_i\), or a uniform denominator for it, is not needed.

The same decomposition also gives the useful genus estimate
\[
g(\widetilde C)\le1+\frac{C^2}{2}
\le1+aP_iC-2a^2
\quad(C\text{ horizontal}).
\tag{AC20}
\]

## A fiberwise involution has no invariant degree-zero horizontal class

Only the ramification estimate for a trivial base action needs the following additional fact.

**Lemma.** Let a nonsymplectic involution \(\sigma\) act trivially on the base of the K3 pencil. If \(x\in\operatorname{NS}(S)_{\mathbb R}\) is invariant and \(Fx=0\), then \(x\in V\).

**Proof.** First take an integral invariant class and its line bundle \(L\). On a K3, \(\operatorname{Pic}(S)=\operatorname{NS}(S)\), so numerical invariance is actual line-bundle invariance. Its restriction to the generic genus-one curve over \(\mathbb C(t)\) has degree zero.

Over an algebraic closure choose an origin on that curve. The involution is translation composed with inversion, because its differential character is \(-1\). Translation acts trivially on \(\operatorname{Pic}^0\), while inversion acts as multiplication by \(-1\). This description descends to the Jacobian of the possibly nontrivial genus-one torsor. Hence
\[
\sigma^*L_\eta\simeq L_\eta^{-1},\qquad
\sigma^*L_\eta\simeq L_\eta,
\]
and \(L_\eta^{\otimes2}\) is trivial.

Choose a divisor \(D\) representing \(L\). The triviality of \(L_\eta^{\otimes2}\) says that \(2D_\eta\) is principal. A rational function realizing this on the generic fiber is a rational function on \(S\), and its divisor differs from \(2D\) only by a vertical divisor. Thus \(2x\), and hence \(x\), belongs to \(V\). Rational invariant degree-zero classes follow by clearing denominators. The invariant degree-zero subspace is rational, being defined by integral linear equations, so the real statement follows by linear extension. \(\square\)

This lemma is not used for an involution with nontrivial base action. It does not assert that every \(F\)-orthogonal normal class is vertical.

## Bounded ramification degree at a trivial base action

Suppose now that \(\sigma_i\) acts trivially on the base, and omit its subscript. The ramification class is invariant and \(FR=4\). By the lemma,
\[
R=4q+\beta F+v,\qquad v\in V_0.
\tag{AC21}
\]
We bound its vertical root part.

For any vertical root \(C\), the fixed-locus description of a nonsymplectic involution gives
\[
-2\le RC\le2.
\tag{AC22}
\]
Indeed, a pointwise fixed \(C\) is a component of \(R\), disjoint from the other fixed curves, and has \(RC=-2\). If \(C\) is preserved but not fixed pointwise, its nontrivial involution has two fixed points, and each meets the ambient fixed curve transversely, giving \(RC=2\). If \(C\) is exchanged with another component, \(0\le RC\le C\sigma(C)\le2\), using the Kodaira component intersections. The local inequality includes tangencies: in local coordinates with fixed curve \(y=0\), the ideals of \(C\) and \(\sigma(C)\) together are contained in the ideal of \(C\) and \(y=0\), so their intersection length is at least that of \(C\) with the fixed curve.

For the root basis chosen after (AC11), its fiber has \(s_T\ge2\). Equation (AC21) gives
\[
vC_j=RC_j-4\ell(C_j)\in[-4,2].
\tag{AC23}
\]
If \(b=(vC_j)_j\), the negative root norm is
\[
-v^2=b^{\mathsf T}\mathsf C^{-1}b.
\]
The inverse Cartan matrix has nonnegative entries and each row sum is at most \(170\), the already proved rank-at-most-nineteen bound used in
[the orbit-root note](orbit-root-discriminant-budget.md) and checked in
[the exact arithmetic record](../output/check.json). There are at most eighteen rows here. Therefore
\[
\boxed{-v^2\le4^2\cdot18\cdot170=48960.}
\tag{AC24}
\]
The empty root system gives \(v=0\) and satisfies the same estimate.

The finite ramification formula gives \(R=h^*(-K_B)\), so
\[
R^2=2K_B^2=20-2\rho(B)\le16.
\tag{AC25}
\]
Here the smooth rational base has \(K_B^2=10-\rho(B)\), and its descended rational ruling makes \(\rho(B)\ge2\). The latter also follows because the nonzero square-zero fiber class and an ample class are independent in \(N^1(B)\).

Using \(qv=Fv=0\), equations (AC21), (AC24), and (AC25) yield
\[
R^2=8\beta+v^2,\qquad
\beta\le\frac{16+48960}{8}=6122.
\]
Finally
\[
\boxed{PR=qR+2FR=\beta+8\le6130.}
\tag{AC26}
\]
This is uniform even if the fiberwise inversion is moved by a Jacobian translation of arbitrarily large height.

If the base action is nontrivial, \(R\) is instead a reduced vertical divisor in at most two fibers, so directly
\[
\boxed{PR=\ell(R)\le2.}
\tag{AC27}
\]

## The paired trace identity absorbs the displacement

The test \(P_i\) is invariant under its own involution. Pairing (AC7) gives
\[
P_in_i=2P_iR_i-\frac12P_iU_i.
\]
Use the actual decomposition (AC15), and sum (AC6) tested against its respective \(P_i\). The base contribution is exactly
\[
\begin{aligned}
\sum_iP_i(b_i-b_j)
&=(q_1-q_2)(b_1-b_2)\\
&=-s(u_1+u_2),
\end{aligned}
\]
because both \(q_i\) annihilate \(V_0\) and have the same \(F\)-degree. Thus
\[
\boxed{
P_1A_1+P_2A_2+
\frac{P_1U_1+P_2U_2}{2}
+s(u_1+u_2)
=2(P_1R_1+P_2R_2).
}
\tag{AC28}
\]
Every term on the left is nonnegative: the divisors \(A_i,U_i\) are effective, the \(P_i\) nef, and \(s,u_i\ge0\). Equations (AC26)–(AC27) bound the right side by
\[
2\bigl(6130m+2(2-m)\bigr)
=8+12256m=T_m.
\]
This proves (AC5).

No replacement of the actual base terms by unrelated polarizations has occurred. The corrections construct tests while the exact cross term is still computed from the original \(b_1-b_2\). A potentially large displacement \(s\) enters with a favorable sign rather than as an unbounded error.

## Original occurrence mass and genus

Write the complementary allocation of each original occurrence as
\[
A_1=\sum_\alpha\lambda_\alpha c_\alpha C_\alpha,\qquad
A_2=\sum_\alpha(1-\lambda_\alpha)c_\alpha C_\alpha,
\qquad0\le\lambda_\alpha\le1.
\]
Define its tested degree
\[
z_\alpha=\lambda_\alpha P_1C_\alpha+
(1-\lambda_\alpha)P_2C_\alpha.
\]
By (AC4), \(z_\alpha\ge1/34\), and (AC5) gives
\[
\sum_\alpha c_\alpha z_\alpha=P_1A_1+P_2A_2\le T_m.
\tag{AC29}
\]
Consequently \(M\le34T_m\).

For a vertical prime, its normalization genus is zero if it is a component of a reducible fiber; an irreducible whole fiber has genus at most one and \(z_\alpha=\ell(F)=1\). Thus \(g(\widetilde C_\alpha)\le z_\alpha\) for all vertical terms.

For a horizontal prime put \(a_\alpha=FC_\alpha\). It satisfies \(a_\alpha\le8mr\) by (AC10), and \(z_\alpha\ge1\) by (AC19). The two estimates (AC20) may be averaged with the actual \(\lambda_\alpha\), giving
\[
\begin{aligned}
g(\widetilde C_\alpha)
&\le1+a_\alpha z_\alpha-2a_\alpha^2\\
&\le(1+a_\alpha)z_\alpha
\le(1+8mr)z_\alpha.
\end{aligned}
\]
Summing with the original coefficients and using (AC29) proves the genus bound (AC3).

The argument never places a positive lower bound on the split coefficients \(\lambda_\alpha c_\alpha\). The source lower bound is used only on the unsplit original \(c_\alpha\), exactly where (AC10) needs it.

## Output for terminal topology and remaining scope

Besides the mass and genus bounds, the proof supplies the paired discriminant estimates
\[
P_1U_1+P_2U_2\le2T_m,\qquad
F(U_1+U_2)\le16m,
\tag{AC30}
\]
and the uniformly positive test degrees (AC4). They include every coefficient of the full finite pullbacks. In particular they can control normalization genera and singularities of reduced inverse images even when the discriminants have horizontal components.

The coefficient argument works for all three choices of the two base actions. Finiteness of both actual boundary maps is still assumed: exceptional corrections and singular terminal models require a further geometric extension. No finite generated-group hypothesis, bound on a Jacobian translation height, or section of the common pencil was used.

The result remains inside the stated source K3-path framework. It neither constructs such a degeneration for an arbitrary strict projective Calabi–Yau threefold nor extends the boundary pencil to its smoothing. All imported source results retain their pending independent mathematical review status; the new argument is not a formal proof certificate.
