# Quadratic normalization detects freeness on the actual source and jet model

**Fifth-batch refinement (2026-10-29 UTC).** Under the separately audited internal Du Val input, [all complete multiples are free from degree two](du-val-source-recovery.md), including \(|nQ_m|\) on the original qualified tuple without further generality. The theorem below retains its stated broader lc-based proof. The new [curvilinear classification](curvilinear-adjoint-equality.md) concerns the different quadratic **adjoint** defect, which can vanish without eliminating a finite degree-one base. The exact difference between the two gaps is proved in [graded-normalization-cohomology.md](graded-normalization-cohomology.md).

Date: 2026-10-29 (UTC). New deduction after the actual marked-tuple base-preservation theorem. The main result replaces the former fourth-degree source test and degree-1536 residual test by an exact quadratic test. It also identifies the two quadratic defects. No argument below makes that defect vanish or bounds the selected source volume.

All actual minimum-selector, nonfibred smooth-flop and adopted-input hypotheses remain those of assumption-audit.md. In particular, the marked-point geometry is applied only to the actual retained tuple, not to an arbitrary nef-big polarization.

## 1. Actual rings and the exact defect identity

Let \(X\) be the smooth strict CY source, \(H\) its integral nef-big minimum selector,
\[
V=H^3,\qquad c=c_2(X)H,\qquad
m=\lfloor V^{1/4}\rfloor\ge51,
\]
and
\[
N=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor-21.
\]
On the actual point blowup write
\[
\pi:T\to X,\qquad E=\sum_iE_i,\qquad
Q=Q_m=\pi^*H-mE.
\]
The complete \(U=H^0(T,Q)\) map, and hence the complete \(H\) map, is birational.

Distinguish
\[
R_H=\bigoplus_{n\ge0}H^0(X,nH),\qquad
A_H=\mathbf C[H^0(X,H)],\qquad B_H=\overline{A_H},
\]
and
\[
S_m=\bigoplus_{n\ge0}H^0(T,nQ),\qquad
B_U=\overline{\mathbf C[U]}.
\]
Normalizations are taken in their common graded fraction field.

The actual geometry in [marked-tuple-base-preservation.md](marked-tuple-base-preservation.md) identifies the normalized first \(U\)-image with the ordinary blowup of the normalized first \(H\)-image at the marked points. Its ample Cartier polarization is
\[
\beta^*B_H^{\mathrm{geom}}-m\sum_iE_i .
\]
Consequently
\[
\boxed{B_{U,n}=B_{H,n}\cap S_{m,n}\qquad(n\ge0).}
\tag{1}
\]
The already proved triangular jet correction gives
\(R_{H,n}=A_{H,n}+S_{m,n}\). Thus the natural comparison map is now an isomorphism:
\[
\boxed{
S_{m,n}/B_{U,n}\ \simeq\
R_{H,n}/B_{H,n}\qquad(n\ge0).
}
\tag{2}
\]
In particular the remaining high-jet defect is exactly the original first-image defect, in every individual degree.

The same geometry identifies the residual base ideal of \(|Q|\), up to integral closure, with the pullback of the original \(|H|\)-base ideal. Hence
\[
\boxed{|Q|\text{ free}\Longleftrightarrow |H|\text{ free}.}
\tag{3}
\]
Equality of raw ideal sheaves is not required or asserted. Equality of integral closures preserves every divisorial base order and detects the unit ideal.

The threshold consequences and their source-volume accounting are recorded in [uniform-residual-adjoint-recovery.md](uniform-residual-adjoint-recovery.md). The present note supplies a finite algebraic test for the remaining freeness condition.

## 2. The fixed-degree integral-closure criterion

The following elementary statement applies to either actual system. Let \(L\) have a birational complete first map on a smooth projective variety, and put
\[
R=\bigoplus_{n\ge0}H^0(nL),\qquad
B=\overline{\mathbf C[H^0(L)]}.
\]
Let \(\mathfrak b=\mathfrak b_{|L|}\) and
\(\mathfrak b_n=\mathfrak b_{|nL|}\). On a principalization
\[
p:W\to X,\qquad p^*L=M+F,
\]
the generated moving divisor \(M\) is the pullback of the ample hyperplane on the normalized first image. Thus
\[
B_n=H^0(W,nM)
=H^0(X,nL\otimes\overline{\mathfrak b^{\,n}}).
\tag{4}
\]
Here \(p_*\mathcal O_W(-nF)=\overline{\mathfrak b^{\,n}}\), by the valuative description of integral closure.

Products of degree-one sections give
\(\mathfrak b^n\subseteq\mathfrak b_n\). Equation (4) therefore gives the exact criterion
\[
\boxed{
B_n=R_n
\Longleftrightarrow
\mathfrak b_n\subseteq\overline{\mathfrak b^{\,n}}
\Longleftrightarrow
\overline{\mathfrak b_n}=\overline{\mathfrak b^{\,n}}.
}
\tag{5}
\]
Equivalently, none of the complete degree-\(n\) sections improves the required base orders on the finitely many Rees valuations of \(\mathfrak b\).

This compares a normalized degree-one ring with the complete degree-\(n\) space. It is neither projective normality of \(|nL|\) nor surjectivity of the product map \(\operatorname{Sym}^nH^0(L)\to H^0(nL)\).

Integral closure preserves all divisorial orders. If the base is nonempty, (5) implies
\[
\operatorname{lct}(\mathfrak b)
=n\,\operatorname{lct}(\mathfrak b_n).
\tag{6}
\]

## 3. A base-ideal threshold above \(3/2\) makes a general member smooth

**Lemma.** Let \(L\) be a line bundle on a smooth projective threefold over \(\mathbf C\), with nonempty complete system and base ideal \(\mathfrak b\). If
\[
\operatorname{lct}(\mathfrak b)>\frac32,
\]
then a general member of \(|L|\) is smooth.

**Proof.** A fixed prime divisor would give threshold at most one. Thus the base has dimension at most one. At any closed base point, order at least two would give threshold at most \(3/2\) by the ordinary point blowup. Consequently the linear parts of the global sections have rank at least one at every base point.

At the generic point of a base curve, suppose the linear parts had rank one in the two-dimensional normal space. In regular transverse parameters \(x,y\), the ideal would be contained in \((x,y^2)\). The transverse valuation of weights \((2,1)\) has log discrepancy three and ideal order at least two, again giving threshold at most \(3/2\). This valuation can be obtained by two ordinary smooth-curve blowups. Hence the linear-part rank is at least two on a dense open subset of each base curve.

The rank-one locus is therefore finite, and there is no rank-zero point. At a point with rank \(r\), requiring a section to be singular there imposes \(r\) independent linear conditions on the section parameter. Over the curve strata there are at least two conditions, and over the remaining finite set at least one. The incidence of a base point and a section singular there has dimension strictly smaller than the section parameter space. Its projection is closed because the base is projective. A general member is smooth along the base; Bertini gives smoothness off it. \(\square\)

The lemma does not assume that the base is a reduced finite scheme.

## 4. The quadratic source test

The following source statement does not need the marked-point construction.

**Theorem.** Let \(H\) be an integral nef-big divisor on a smooth strict CY threefold. Assume its complete first map is birational and \(H^3\ge5\). Then
\[
\boxed{
|H|\text{ free}
\Longleftrightarrow B_H=R_H
\Longleftrightarrow B_{H,2}=R_{H,2}.
}
\tag{7}
\]

### Complete-multiple log canonicity

The inherited Cartier ample contraction of \(nH\), followed by [Kawamata, Proposition 4.2](https://arxiv.org/pdf/math/0003169), gives a log canonical general member of the complete \(|nH|\) system for every \(n\ge1\). The contraction is crepant and has a Gorenstein canonical CY target, exactly as in the pinned degree-one-normalization-base-obstruction.md.

Thus, for its base ideal \(\mathfrak h_n\),
\[
\boxed{\operatorname{lct}(X,\mathfrak h_n)\ge1.}
\tag{8}
\]
Indeed the order of the base ideal along any valuation is at most the order of a general member and hence at most its log discrepancy.

### Quadratic equality forces a smooth member

Suppose \(B_{H,2}=R_{H,2}\). If \(|H|\) had nonempty base, (5), (6), and (8) would give
\[
\operatorname{lct}(\mathfrak h_1)
=2\operatorname{lct}(\mathfrak h_2)\ge2>\frac32.
\]
A general member \(D\in|H|\) is therefore smooth by §3. It is connected, hence integral: Serre duality and nef-big vanishing give \(H^1(X,-H)=0\).

### Reider's theorem makes the complete double free

On \(D\), adjunction gives
\[
K_D=H|_D.
\]
Set \(J=H|_D\). This is nef and \(J^2=H^3\ge5\). By [Reider's base-point theorem](https://annals.math.princeton.edu/1988/127-2/p04), a base point of \(|K_D+J|=|2K_D|\) would produce an effective divisor \(C\) on \(D\) satisfying either
\[
JC=0,\ C^2=-1,
\qquad\text{or}\qquad
JC=1,\ C^2=0.
\tag{9}
\]
Both contradict arithmetic adjunction: \(K_D=J\), while
\((K_D+C)C\) is even. This parity argument applies to reducible and nonreduced effective divisors as well.

For a precise primary proof exposition of the two alternatives, see [Lazarsfeld, Lectures on linear series, Theorem 2.1(i), PDF p. 7, with proof in §4](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.LLS.pdf). The same parity exclusion is illustrated there in the proof of Corollary 2.8.

Thus the complete system of \(2H|_D\) is free. The exact sequence
\[
0\to\mathcal O_X(H)\to\mathcal O_X(2H)
\to\mathcal O_D(2H)\to0
\]
and \(H^1(X,H)=0\) lift all these sections. The square of the section defining \(D\) is nonzero off \(D\), so \(|2H|\) is globally generated on all of \(X\).

Every normalized degree-two element nevertheless has order at least \(2\operatorname{ord}_F(\mathfrak h_1)\) at each positive base valuation of \(|H|\). A free complete double has a section of order zero at its centre. Hence \(B_{H,2}=R_{H,2}\) is impossible when the original base is nonempty.

Conversely, a free birational degree-one map has its normalized first image equal to the full section model, giving \(B_H=R_H\). This proves (7).

This is a test for freeness. It does not assert that \(|2H|\) is free for every nef-big \(H\), because the smooth-member argument used the normalized equality.

## 5. The exact quadratic test on the actual jet model

In the current residual sector \(V\ge51^4\), so the numerical hypothesis \(V\ge5\) in §4 is automatic. Combining (2), (3), and (7) gives
\[
\boxed{
B_{U,2}=S_{m,2}
\Longleftrightarrow
B_{H,2}=R_{H,2}
\Longleftrightarrow
|Q_m|\text{ free}
\Longleftrightarrow
|H|\text{ free}.
}
\tag{10}
\]
The free conditions are also equivalent to
\(B_U=S_m\) and \(B_H=R_H\), respectively.

Thus both previously separate normalization defects detect exactly the same freeness obstruction already in degree two.

### Actual degree-two witnesses

If \(|H|\) is not free, an actual source quadratic outside \(B_{H,2}\) can be exhibited by a valuation argument.

If \(\lambda=\operatorname{lct}(\mathfrak h_1)\le3/2\), choose a valuation computing it, with log discrepancy \(A\) and base order \(b\). Equation (8) for the complete double gives
\[
\operatorname{ord}_F(\mathfrak h_2)\le A
=\lambda b\le\frac32b<2b.
\]
Some actual section \(s\in H^0(X,2H)\) therefore violates its normalized degree-two base order.

If \(\lambda>3/2\), §3 and the same Reider argument make \(|2H|\) free. Every positive base valuation then admits a complete quadratic of order zero.

Finally triangular jet correction writes
\[
s=a+t,\qquad a\in A_{H,2},\quad t\in S_{m,2}.
\]
Every \(a\) has order at least \(2b\) at the original base valuation. If \(s\) has lower order, then \(t=s-a\) has that same lower order. Base preservation identifies this residual \(U\)-order with the original \(H\)-order. Therefore
\[
t\in S_{m,2}\setminus B_{U,2}.
\]
This is an actual quadratic jet section witnessing the remaining defect, not a rational divisor of small volume.

### Exact size and the available upper bound

Put \(q=Q_m^3=V-Nm^3\). The degree-by-degree isomorphism and the exact full point-ring polynomial give
\[
\begin{aligned}
\Delta_2
&:=\dim(S_{m,2}/B_{U,2})
=\dim(R_{H,2}/B_{H,2})\\
&\le h^0(T,2Q_m)\\
&=\frac43q-2Nm^2+\frac c6-\frac23Nm.
\end{aligned}
\tag{11}
\]
In the audited low-Chern sector \(c<48V^{3/4}\), using \(q<26V^{3/4}\) yields
\[
\boxed{0\le\Delta_2<\frac{128}{3}V^{3/4}.}
\tag{12}
\]
The exact expression (11) retains more information. Neither estimate forces the nonnegative integer \(\Delta_2\) to be zero.

## 6. All complete multiples: same base orders and generation from degree four

For a very-general retained tuple, base preservation also applies to every complete multiple. Here are the hypotheses and quantifiers explicitly.

Fix \(n\ge1\), and apply the geometric theorem to the complete space \(H^0(X,nH)\) and point order \(nm\). Products of original sections already supply all simultaneous jets through degree \(n(m+2)\), by the triangular multiplication lemma. Since
\[
nm+1\le n(m+2),
\]
the full \(nH\)-space has the required leading and next jets. Its complete first map is birational, because its product subsystem contains the original birational field. The complete point subsystem \(H^0(X,nH\otimes I_{\mathcal P}^{nm})\) also contains \(\operatorname{Sym}^nU\), so its own map is birational as well.

The one-point positivity needed to exclude extra correspondences scales exactly:
\[
\epsilon(nH;q)=n\epsilon(H;q)>n(m+5)\ge nm+5.
\tag{13}
\]
For a hypothetical correlated extra point \(x\), the dominant projections of its correspondence make both \(q\) and \(x\) individually very general. On their common ordinary blowup, the two one-point nef classes give
\[
\pi^*(nH)-(nm+2)E_q-3E_x
\]
nef-big by a convex combination with positive remaining coefficient of \(\pi^*(nH)\). This is the adjoint positivity for
\(\pi^*(nH)-nmE_q-E_x\). Kawamata--Viehweg therefore separates the order-\(nm\) fat point and the value at \(x\), contradicting an extra base point of the complete one-point system.

For each fixed \(n\), resolve the original complete \(|nH|\)-base independently of the marks and apply the incidence theorem on that fixed model. All resulting good-tuple conditions exclude at most a countable union of proper closed sets. Taking their union over \(n\ge1\) still gives only countably many proper closed sets. The original framework permits a very-general complex tuple; choose it in this common set. These claims are not made for an arbitrary special tuple.

Let \(\mathfrak b_n=\mathfrak b_{|nQ_m|}\) on \(T\), and
\(\mathfrak h_n=\mathfrak b_{|nH|}\) on \(X\). The conclusion is
\[
\boxed{
\overline{\mathfrak b_n}
=\overline{\mathfrak h_n\mathcal O_T}
\qquad(n\ge1).
}
\tag{14}
\]
The ideals are both the unit ideal near the marked planes. Their raw scheme structures need not be identical; the equation identifies all divisorial base orders.

Because the point blowup is an isomorphism away from the marks, (8) then gives
\[
\boxed{
\operatorname{lct}(T,\mathfrak b_n)
=\operatorname{lct}(X,\mathfrak h_n)\ge1
\qquad(n\ge1).
}
\tag{15}
\]
The value is \(+\infty\) for the unit ideal. This sharpens the earlier direct residual threshold bounds.

An ideal is the unit ideal exactly when its integral closure is. Hence
\[
\boxed{|nQ_m|\text{ free}\Longleftrightarrow |nH|\text{ free}
\qquad(n\ge1).}
\tag{16}
\]
The adopted [Liu, Theorem 1.2](https://arxiv.org/pdf/1809.00481), for the smooth CY source, therefore proves
\[
\boxed{|nQ_m|\text{ is free for every integer }n\ge4.}
\tag{17}
\]
This is an actual improvement from the previous uniform degree-1536 generation bound for this construction. Liu's theorem is applied to \(H\), and the separately proved base-preservation statement transfers freeness to \(Q_m\); the point blowup itself is not put into the CY theorem's scope.

## 7. What this adds to the source-recovery problem

The exact target is now the quadratic defect \(\Delta_2\). It simultaneously measures failure of freeness of the original minimum polarization and of its actual high-jet divisor. The source and jet normalization gaps are equal in every degree, and every nonfree configuration supplies a concrete degree-two witness.

Nef-big vanishing computes the larger full-ring spaces, but no lower bound here fills them with the normalized degree-one ring. Thus the work does not prove \(\Delta_2=0\).

Moreover, even freeness would not turn the small point-model cube into a smaller integral CY source volume. If both systems are free, the full point model is
\[
\operatorname{Bl}_{\mathcal P}Z_H
\]
with canonical divisor \(2\sum E_i\), and its polarization has cube
\[
q=V-Nm^3=O(V^{3/4}).
\]
Contracting those marked planes restores exactly \(Nm^3=V-O(V^{3/4})\) and returns the original source polarization of complete volume \(V\).

If the systems are nonfree, the original extracted base divisor is retained unchanged. Its ordinary-discrepancy endpoint is at least \(1/2\), while the marked planes alone give the exact pre-unloading endpoint \(2/m\), as detailed in uniform-residual-adjoint-recovery.md. These are smooth complete-volume recovery endpoints, not a newly proved estimate for the old retained-quartic MMP parameter.

No uniform bound for \(V\), global Hodge or birational boundedness, or finiteness of deformation types of all smooth models follows.

## Sources and independent review

- Current attempt [marked-tuple-base-preservation.md](marked-tuple-base-preservation.md), for the actual incidence lemma, elimination of all extra point correspondences, and equality of residual base orders.
- Current attempt [uniform-residual-adjoint-recovery.md](uniform-residual-adjoint-recovery.md), for the exact residual recovery endpoint and adjoint/source-volume distinction.
- Current attempt degree-one-section-rings.md, for triangular jet correction and the exact full point-ring Hilbert function.
- Pinned reference commit 535f63be490220aa2c32d32dcb444323f30d7892, degree-one-normalization-base-obstruction.md, for the Cartier crepant ample model, normalized-ring interpretation, and original complete-multiple log-canonicity input.
- [Kawamata, On effective non-vanishing and base-point-freeness, Proposition 4.2](https://arxiv.org/pdf/math/0003169).
- [Reider, Vector bundles of rank 2 and linear systems on algebraic surfaces, Annals of Mathematics 127 (1988), 309--316](https://annals.math.princeton.edu/1988/127-2/p04).
- [Lazarsfeld, Lectures on linear series, Theorem 2.1(i) and proof in §4](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.LLS.pdf), read directly for the precise Reider base-point alternatives.
- [Liu, Note on quasi-polarized canonical Calabi--Yau threefolds, Theorem 1.2](https://arxiv.org/pdf/1809.00481).

The ideal-threshold smoothness lemma, Reider parity argument and lifting step were independently audited. The original direct residual proof, using the earlier five-step positivity and its weaker threshold, reaches the same quadratic test without the final base-preservation theorem; the argument presented here uses the simpler source test plus the exact defect isomorphism.

