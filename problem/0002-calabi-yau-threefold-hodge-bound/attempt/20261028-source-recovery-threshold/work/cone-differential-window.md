# The slice-lifting window is a low-degree differential defect

Date: 2026-10-29 America/Los_Angeles (2026-10-30 UTC). Ninth continuation, based on own commit 63896698cb0034c601d9660212cc57204727f4d1. Status: new deductions from the stated full-ring and ample-model hypotheses; the cotangent shifts, Euler comparison, Gaussian formula, sheaf generation, and final lifting inequality have been independently checked within this continuation. External mathematical review remains pending. The calculation identifies the higher lifting cost; it does not prove that the identified spaces vanish.

**Historical-priority clarification, tenth continuation.** At the fixed reference commit, [euler-contraction-cone-obstruction-duality.md](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/euler-contraction-cone-obstruction-duality.md), blob `6a31d9fd0eb8a850c0cd60eed09018144a831334`, already proves the negative-weight identifications for both \(T_R^1\) and \(T_R^2\), including the positive-weight Euler splitting. Those two identifications below are rederived inputs, not new results of the ninth continuation. The additions are the \(T_R^3,T_R^4\) identifications, the actual mixed Gaussian formula and sheaf generation, and their use in the slice-lifting budget. The next step is [cubic-normality-symbolic-defects.md](cubic-normality-symbolic-defects.md).

## 1. Scope and main formulas

Let \(T\) be the full Calabi--Yau ample model in the current high-volume residual, with ample Cartier \(A\), and let
\[
R=\bigoplus_{n\ge0}H^0(T,nA),\qquad
C=\operatorname{Spec}R,\qquad
\mathfrak m=R_{>0},\qquad U=C\setminus\{v\}.
\]
In particular \(T\) is a normal projective Gorenstein threefold, \(\omega_T\simeq\mathcal O_T\), with isolated terminal singularities. These are lci singularities. The inherited strict-CY and nef-big vanishing package gives
\[
H^1(T,nA)=H^2(T,nA)=0\qquad(n\in\mathbf Z).
\tag{1.1}
\]
We use the **full** section ring and its genuine \(\mathbf G_m\)-torsor
\[
U=\operatorname{Spec}_T\bigoplus_{n\in\mathbf Z}A^n.
\tag{1.2}
\]
No generation in degree one is assumed. The ring is normal, Cohen--Macaulay and Gorenstein of dimension four, with \(a(R)=0\). The grading normalization is rechecked below.

Write \(T_R^i=\operatorname{Ext}^i_R(L_{R/\mathbf C},R)\), with \(T_R^i(w)\) denoting its graded piece of weight \(w\), not a shifted module. Write \(\Omega_R=\Omega^1_{R/\mathbf C}\), \(\Omega_T=\Omega^1_{T/\mathbf C}\), and let \(\iota_E\) be contraction by the Euler derivation. For \(n>0\), put
\[
Q_n=\ker\bigl[\iota_E:(\Omega_R)_n\to R_n\bigr].
\]
Restriction to \(U\) sends this horizontal part into \(H^0(T,\Omega_T(nA))\); denote the map by
\[
\gamma_n:Q_n\longrightarrow H^0(T,\Omega_T(nA)).
\tag{1.3}
\]
With \(\vee\) denoting complex vector-space duality, the exact formulas are
\[
\boxed{
\begin{aligned}
T_R^1(-n)&\simeq H^2(T,\Omega_T(nA))^\vee,\\
T_R^2(-n)&\simeq H^1(T,\Omega_T(nA))^\vee,\\
T_R^3(-n)&\simeq(\operatorname{coker}\gamma_n)^\vee,\\
T_R^4(-n)&\simeq(\ker\gamma_n)^\vee
\end{aligned}
\qquad(n>0).
}
\tag{1.4}
\]
These include the singular orbits lying over the terminal points of \(T\); the puncture is not assumed smooth.

In weight four, the cokernel can be written without the intermediate quotient \(Q_4\). Define the mixed Gaussian map
\[
\Gamma_4:R_1\otimes R_3\ \oplus\ \bigwedge^2R_2
\longrightarrow H^0(T,\Omega_T(4A))
\tag{1.5}
\]
locally in a frame of \(A\) by
\[
f\otimes g\longmapsto f\,dg-3g\,df,
\qquad q\wedge q'\longmapsto q\,dq'-q'\,dq.
\]
The expressions transform correctly between frames. Then
\[
\boxed{T_R^3(-4)\simeq(\operatorname{coker}\Gamma_4)^\vee.}
\tag{1.6}
\]
In weight five,
\[
\boxed{T_R^4(-5)\simeq\bigl(H^0_{\mathfrak m}(\Omega_R)_5\bigr)^\vee.}
\tag{1.7}
\]
Thus this term is exactly degree-five differential torsion supported at the vertex, not a deformation contribution from a singular orbit away from it.

## 2. Negative cotangent homology contributes only from degree five onward

On \(U\), normality and the lci hypothesis imply
\[
L_{U/\mathbf C}\simeq\Omega_U.
\tag{2.1}
\]
Here is the local check. In a regular embedding into a smooth ambient scheme, the cotangent complex is \([I/I^2\to\Omega_P|_U]\), in degrees \(-1,0\). The conormal term is locally free, and its map is injective generically because the variety is generically smooth in characteristic zero. Its kernel is therefore zero over the normal integral local ring. The two-term description is the lci cotangent-complex statement in Stacks Tag 08SH.

Consequently every \(H^{-q}(L_R)\), \(q\ge1\), is supported only at the vertex. Each is a finite module, hence has finite length; finiteness is Stacks Tag 08PZ. This argument remains valid at every nonvertex singular orbit: the local product with \(\mathbf G_m\) is lci and normal even though it is not smooth.

Over the four-dimensional Gorenstein ring, a finite-length module \(F\) satisfies
\[
\operatorname{Ext}_R^p(F,R)=0\qquad(p\ne4).
\tag{2.2}
\]
Use local duality at the vertex for \(p<4\), and the injective-dimension bound for \(p>4\). The latter is Stacks Lemma 47.21.6. The finite-column hyper-Ext spectral sequence for \(L_{<0}:=\tau_{\le-1}L_R\) has terms
\[
\operatorname{Ext}_R^p(H^{-q}(L_R),R),
\quad p\ge0,\ q\ge1,
\quad\text{total degree }p+q.
\]
Its only possible contributions have \(p=4\), hence total degree \(4+q\ge5\). The Ext direction is bounded by four, so there is no convergence issue from the possibly unbounded negative cotangent complex in these degrees. Thus
\[
R\operatorname{Hom}_R(L_{<0},R)\in D^{\ge5}.
\]
Dualizing \(L_{<0}\to L_R\to\Omega_R\) now gives
\[
\boxed{T_R^i\simeq\operatorname{Ext}_R^i(\Omega_R,R)
\qquad(0\le i\le4).}
\tag{2.3}
\]
The upper endpoint is four, not three: both neighboring groups from the negative cotangent part vanish in the long exact sequence at that endpoint.

## 3. The grading in local duality

The intermediate vanishings (1.1) make \(R\) Cohen--Macaulay. The top local cohomology is
\[
H^4_{\mathfrak m}(R)_n\simeq H^3(T,nA)
\simeq H^0(T,-nA)^\vee=R_{-n}^\vee.
\tag{3.1}
\]
The second isomorphism uses the chosen trivialization of \(\omega_T\), and the pairings respect multiplication. Taking the graded dual proves \(\omega_R\simeq R\), with no grading shift: \(a(R)=0\).

Graded local duality, in the form of Jeffries, Theorem 4.58, printed p. 73, therefore reads
\[
\boxed{
\operatorname{Ext}_R^i(N,R)_{-n}
\simeq\bigl(H^{4-i}_{\mathfrak m}(N)_n\bigr)^\vee
}
\tag{3.2}
\]
for a finite graded \(R\)-module \(N\). In particular the indices are \(3,2,1,0\) for \(i=1,2,3,4\), respectively.

One can verify the grading independently using a weighted polynomial presentation \(P=\mathbf C[x_1,\ldots,x_N]\). If \(w_j=\deg x_j\), the top Cech module has basis \(x_1^{-a_1}\cdots x_N^{-a_N}\), \(a_j\ge1\), and its graded dual is \(P(-\sum w_j)\). The usual Cech/free-resolution proof of local duality then gives (3.2), with \(\omega_R\simeq R\) from (3.1) canceling the canonical shift. This avoids a standard-grading assumption. The underlying local duality theorem is Stacks Section 47.18, Tag 0A81. The graded formulation in Jeffries applies to a positively graded ring over a field, not only a ring generated in degree one; its second displayed duality becomes exactly (3.2) when \(a(R)=0\).

Applying (3.2) to (2.3) gives
\[
T_R^i(-n)\simeq
\bigl(H^{4-i}_{\mathfrak m}(\Omega_R)_n\bigr)^\vee
\qquad(1\le i\le4).
\tag{3.3}
\]

## 4. Euler differentiation removes the scalar Atiyah boundary in positive weight

The ordinary cotangent sequence of the line-bundle torsor descends to
\[
0\longrightarrow\Omega_T
\longrightarrow\mathcal E_A
\xrightarrow{\iota_E}\mathcal O_T
\longrightarrow0,
\tag{4.1}
\]
with \(\pi^*\mathcal E_A\simeq\Omega_U\). Its local transition is \(d\log t\mapsto d\log t+d\log g\). Therefore
\[
H^j(U,\Omega_U)_n\simeq H^j(T,\mathcal E_A(nA)).
\tag{4.2}
\]
These identities may be computed weight by weight on a finite affine Cech cover, so no unrestricted derived-sum interchange is needed.

For every global homogeneous function \(f\in R_n\),
\[
\iota_E(df)=nf.
\]
Thus, for \(n\ne0\), the map on global sections of (4.1) after twisting by \(nA\) is surjective, with a complex-linear splitting \(f\mapsto df/n\). This is **not** an \(\mathcal O_T\)-linear splitting or a holomorphic connection on \(A\). It only kills the connecting homomorphism from \(H^0(T,nA)\).

For \(n>0\), using (1.1) in the long exact sequence gives
\[
\begin{aligned}
H^1(T,\mathcal E_A(nA))&\simeq H^1(T,\Omega_T(nA)),\\
H^2(T,\mathcal E_A(nA))&\simeq H^2(T,\Omega_T(nA)).
\end{aligned}
\tag{4.3}
\]
For the first line, both the preceding scalar connecting map and \(H^1(T,nA)\) vanish. For the second, \(H^1(T,nA)=H^2(T,nA)=0\) suffice.

Since \(C\) is affine, local cohomology and the puncture give
\[
H^j_{\mathfrak m}(\Omega_R)_n
\simeq H^{j-1}(U,\Omega_U)_n\quad(j\ge2).
\]
Equations (3.3)--(4.3) prove the first two lines of (1.4). In particular the remaining \(T_R^2(-3)\) is exactly the dual of \(H^1(T,\Omega_T(3A))\), not an unspecified whole-cone obstruction space.

The same argument, together with Serre duality for the perfect lci cotangent sheaf, recovers the negative-weight comparison with \(\operatorname{Ext}^1_T(\Omega_T,A^{-n})\) directly in this lci scope. It does not remove the pending status of the separate orbifold HN vanishing criterion. It also does not extend the present calculation to a non-lci ample model without additional work.

## 5. Torsion, saturation, and the mixed Gaussian cokernel

The beginning of the puncture exact sequence is
\[
0\longrightarrow H^0_{\mathfrak m}(\Omega_R)
\longrightarrow\Omega_R
\longrightarrow\Gamma(U,\Omega_U)
\longrightarrow H^1_{\mathfrak m}(\Omega_R)
\longrightarrow0.
\tag{5.1}
\]
On the puncture, \(\Omega_U\) is reflexive. Indeed the isolated terminal lci singularities of \(T\) have codimension three; the conormal free resolution gives the required depth at least two along their \(\mathbf G_m\)-orbits. Away from those orbits the sheaf is locally free. Equivalently one may use the normal-lci reflexivity criterion recorded in Greb--Rollenske, Theorem 2.

Thus the middle target in (5.1) is \(\Omega_R^{**}\), and the two endpoint modules are the vertex-supported torsion and the finite saturation defect. In particular neither is being assigned to a nonvertex singular orbit. Only this interpretation uses the isolated-terminal/codimension-three strengthening; formulas (2.3) and (3.3) already followed from the normal lci puncture.

For \(n>0\), Euler differentiation gives compatible vector-space decompositions
\[
(\Omega_R)_n=dR_n\oplus Q_n,
\qquad
H^0(T,\mathcal E_A(nA))
=dR_n\oplus H^0(T,\Omega_T(nA)).
\tag{5.2}
\]
The map on \(dR_n\) is the identity; its injectivity follows from \(\iota_Edf=nf\). Consequently (5.1) identifies its endpoint degree-\(n\) pieces with \(\ker\gamma_n\) and \(\operatorname{coker}\gamma_n\), respectively. This proves the last two lines of (1.4).

For homogeneous \(f\in R_a\), \(g\in R_b\), \(a+b=n\), the horizontal projection of \(f\,dg\) is
\[
f\,dg-\frac b n d(fg)
=\frac1n(a f\,dg-b g\,df).
\tag{5.3}
\]
Such terms span \(Q_n\). Terms with \(a=0\) or \(b=0\) have zero horizontal projection. At \(n=4\), the remaining partitions are \((1,3),(2,2),(3,1)\); the first and last have the same image, and the middle is alternating. Equation (5.3) proves (1.6).

For the kernel in weight five one must retain the actual Kahler relations. It is incorrect to identify \(T_R^4(-5)^\vee\) with the kernel of the raw tensor Gaussian map \(R_1\otimes R_4\oplus R_2\otimes R_3\to H^0(\Omega_T(5A))\): that raw kernel also contains universal Leibniz relations. The correct domain is \(Q_5\) in (1.3).

### A finite presentation of the weight-five domain

In the actual curvilinear branch, write a minimal weighted presentation
\[
R=P/I,\qquad P=\operatorname{Sym}(U_1\oplus U_2\oplus U_3),
\qquad\deg U_j=j.
\]
For \(n=4,5\) set
\[
E_n=\bigoplus_{j=1}^3 R_{n-j}\otimes U_j.
\]
Let \(dI_n\subset E_n\) be the derivatives of all degree-\(n\) equations, evaluated in \(R\), and define
\[
e_n:E_n\to R_n,\qquad h\otimes u\longmapsto jh\bar u
\quad(u\in U_j).
\]
Euler's identity gives \(dI_n\subset\ker e_n\), and
\[
\boxed{Q_n=\ker e_n/dI_n.}
\tag{5.4}
\]
Indeed \((\Omega_R)_n=E_n/dI_n\); derivatives of degree-\(n\) equations also include all required multiples of lower-degree derivatives because \(d(aF)=a\,dF\) after restriction to \(R\). This is an exact low-degree Jacobian quotient, with no normal-generation assumption.

## 6. The weight-four Gaussian forms generate the cotangent sheaf

The actual finite-curvilinear assumptions give one further geometric fact:
\[
\boxed{
\operatorname{im}\Gamma_4\otimes\mathcal O_T
\longrightarrow\Omega_T(4A)
\text{ is surjective}.
}
\tag{6.1}
\]
This is sheaf generation, not surjectivity of the vector-space map (1.5).

Outside the degree-one base choose \(s\in R_1\) nonvanishing. Since \(R\) is generated in degrees at most three, the affine algebra on \(T_s\) is generated by \(u/s^j\), \(u\in U_j\), \(1\le j\le3\). Their differentials generate \(\Omega_T\) on this open, including at singular points. Multiplying by \(s^4\) expresses each such differential as a scalar multiple of
\[
(4-j)s^{4-j}du-j u\,d(s^{4-j})
=(4-j)s^{3-j}(s\,du-j u\,ds),
\]
which belongs to the image of (1.5). This proves (6.1) away from the base.

At a base point the ample model is smooth, and the raw ideal is \((x,y,z^k)\). Choose \(u\in R_3\) nonzero there, possible by the actual cubic restriction surjectivity. For \(k=1\), the differentials of the degree-one sections span all three cotangent directions; the \((1,3)\)-Gaussian forms evaluate to \(-3u\,ds\) and span them.

For \(k\ge2\), the same argument spans \(dx,dy\). Choose \(q,q'\in R_2\) with restrictions to \(B_p\) equal to \(1,z\), using the proved degree-two surjectivity. The \((2,2)\)-form \(q\,dq'-q'\,dq\) supplies the nonzero \(dz\) direction modulo \(dx,dy\). Thus all cotangent directions are spanned at the smooth point, and Nakayama's lemma completes the proof.

This removes a possible local explanation for the Gaussian cokernel in (1.6). A remaining cokernel measures extra global sections not in the displayed vector-space span, and cannot be discarded merely because those forms generate the sheaf. If \(K_4\) is the kernel of the surjection in (6.1), the cohomology sequence places the Gaussian cokernel in \(H^1(T,K_4)\); no vanishing for that kernel is supplied here.

## 7. The new form of the actual lifting budget

The previous continuation constructs \(\Delta-s\) independent classes in \(T_S^1(-2)\) for the actual regular slice \(S=R/(s_1,s_2,s_3)\). Its Koszul spectral-sequence estimate and (1.4) now give
\[
\boxed{
\Delta-s\le
h^2(T,\Omega_T(2A))
+3h^1(T,\Omega_T(3A))
+3\dim\operatorname{coker}\Gamma_4
+\dim H^0_{\mathfrak m}(\Omega_R)_5.
}
\tag{7.1}
\]
If the separately conditional full-negative tangent theorem is adopted, its weight-minus-two conclusion removes the first term, giving
\[
\boxed{
\Delta-s\le
3h^1(T,\Omega_T(3A))
+3\dim\operatorname{coker}\Gamma_4
+\dim H^0_{\mathfrak m}(\Omega_R)_5.
}
\tag{7.2}
\]
Both displayed higher-degree costs would vanish exactly if one established both
\[
\Gamma_4\text{ surjective on global sections},
\qquad H^0_{\mathfrak m}(\Omega_R)_5=0.
\tag{7.3}
\]
The present argument proves neither weight-specific vanishing from (6.1), the Cohen--Macaulay/Gorenstein property of \(R\), or the lci property of its puncture. The cone vertex is not assumed lci. In the strictly stronger case where the **entire affine cone** is lci, all \(T_R^i\) for \(i\ge2\) vanish; this is a different hypothesis from an lci ample model and is not available for the current residual.

The existing negative tangent vanishing controls \(H^2(T,\Omega_T(nA))\) by (1.4). It does not control the positive first cohomology in (7.2). Thus this calculation identifies three precise missing inputs rather than converting a negative tangent cutoff into an unjustified volume bound.

## 8. Sources and limits

Current own-unit inputs at **63896698cb0034c601d9660212cc57204727f4d1**:

- `work/curvilinear-slice-lifting.md`: actual slice deformations and the four-term lifting-window inequality.
- `work/finite-base-cubic-recovery.md`: full-ring generation in degrees at most three, actual degree-two and degree-three restriction surjectivity, and the curvilinear parameter base.
- `work/assumption-audit.md` and `work/low-chern-cone-cutoff.md`: the actual small ample model and the separately conditional orbifold HN conclusion. All their pending-review dependencies remain in force.

Pinned historical reference, read in full again: `research/calabi-yau-threefold-hodge-bounds/work/semismall-cone-tangent-source-injection.md`, in **TheorySwampland/calabi-yau-threefold@535f63be490220aa2c32d32dcb444323f30d7892**, blob **f9bb402ef98847de49f720a4951ed559a82e7894**. It supplies the already recorded punctured full-section-cone and Atiyah constructions. The present proof extends the explicit calculation to the higher window under the additional normal lci hypothesis; it does not treat the previous warning about an Ext-two kernel in arbitrary non-lci scope as a contradiction.

Primary sources opened directly:

- Stacks Project, Proposition 92.14.4, [Tag 08SL](https://stacks.math.columbia.edu/tag/08SL), in Section 92.14, Tag 08SH: local complete-intersection cotangent complex.
- Stacks Project, Lemma 92.5.4, [Tag 08PZ](https://stacks.math.columbia.edu/tag/08PZ): finite cotangent homology for a finite-type algebra.
- Stacks Project, Section 47.18, [Tag 0A81](https://stacks.math.columbia.edu/tag/0A81), especially Lemma 47.18.4, [Tag 0AAK](https://stacks.math.columbia.edu/tag/0AAK): local duality; the grading normalization is verified in Section 3 above.
- J. Jeffries, *Math 615: Local Cohomology* (Winter 2018), Theorem 4.58, printed p. 73 (PDF index 72), [author lecture notes](https://jack-jeffries.github.io/UM/LCnotes.pdf): graded local duality with its precise \(a\)-invariant shift. The graded conventions are in the same Section 4.5, including Definition 4.54.
- Stacks Project, Lemma 47.21.6, [Tag 0HB2](https://stacks.math.columbia.edu/tag/0HB2), in Section 47.21, Tag 0DW6: the finite injective dimension of a finite-dimensional Gorenstein ring.
- D. Greb and S. Rollenske, *Torsion and cotorsion in the sheaf of Kahler differentials on some mild singularities*, Theorem 2, printed p. 2, and Sections 1--2, [arXiv:1012.5940v2](https://arxiv.org/pdf/1012.5940). Its lci/reflexivity distinction is used only in the stated scope. Its examples are not being offered as counterexamples satisfying the actual CY minimum-selector or finite-base hypotheses.

No vanishing of either differential defect in (7.3) is claimed. No actual nonempty minimum-selector example is constructed. The new formulas do not lift \(S\)-deformations to \(R\), bound \(k_*\) or \(V\), estimate the source-recovery threshold \(\tau\), or establish global Hodge/birational boundedness or deformation finiteness of all smooth models.
