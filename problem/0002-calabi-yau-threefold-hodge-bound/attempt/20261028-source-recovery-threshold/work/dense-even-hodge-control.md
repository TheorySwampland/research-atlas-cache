# Dense even surfaces and a smaller residual Hodge constant

Date: 2026-10-29 UTC. Sixth continuation. Status: new deductions from the explicitly inherited input package, pending independent mathematical review. This note improves a constant, not the exponent or the unresolved source-volume bound.

## 1. Scope and the two input levels

Let \(X\) be a smooth strict projective complex CY threefold, and let \(H\) be the nef-big representative of its **actual minimum positive integral movable volume** in the nonfibred smooth-flop class. Write

\[
V=H^3,\quad c=c_2(X)H,\quad \rho=h^{1,1}(X),\quad
s=h^{1,1}(X)+h^{2,1}(X),\quad x=V^{1/4}.
\]

Work in the inherited residual alternative \(s>42\) and assume \(V\ge168^4\). The audited input package gives

\[
c<48x^3-36,\qquad f:X\longrightarrow T,\qquad H=f^*A,
\tag{1.1}
\]

where \(f\) is small and crepant, \(T\) has isolated terminal Gorenstein singularities, and \(A\) is ample Cartier. The original degree-one map of \(H\) is birational by this attempt's retained-system argument. These are results in the pinned internal research record with their previously recorded dependencies; this note does not reclassify them as published theorems.

There are two separate conclusions:

* Using the published free-fourth-multiple input and the previous small-model Chern inequality, the new construction gives
  \[
  \boxed{s<2976V^{3/4}-2N_0-1874.}
  \tag{1.2}
  \]
* Additionally using the internal all-Chern Du Val theorem and the audited quartic-generation theorem, it gives
  \[
  \boxed{s<1048V^{3/4}-2N_0-722.}
  \tag{1.3}
  \]

The point count \(N_0\) is defined below. The second conclusion uses free \(2H\) and a new general \(6A\) very-ampleness deduction. The historical all-Chern conductor argument and quartic-generation theorem are explicitly **pending separate review**; they are not among the three adopted `openai/math` manuscripts. Equation (1.2) does not require these extra inputs. Both conclusions retain the earlier positivity, incidence, small-model, and intrinsic Chern inputs.

Neither constant is asserted for the other bounded alternatives or the range \(V<168^4\).

## 2. A dense point-generation lemma

Put

\[
m=\lfloor V^{1/4}\rfloor,\quad D_m=m(m+1)(m+2),\qquad
N_0=\left\lfloor\frac{V-36}{D_m}\right\rfloor.
\tag{2.1}
\]

Choose \(N_0\) sufficiently general distinct points in the isomorphism locus of \(f\), and let \(\pi:W\to X\) be their blowup, with total exceptional divisor \(E\). The inherited **actual** multipoint positivity theorem gives

\[
P=\pi^*H-mE\quad\text{nef and big}.
\tag{2.2}
\]

The single-point bound on the same source is \(\epsilon(H;z)>m+5\) at a very general point. This is inherited positivity, not inferred from a jet dimension count. The dense tuple here is chosen anew. We do not assert that a previously fixed reserve-21 tuple automatically extends to such a tuple.

**Lemma.** Suppose \(|qH|\) is free and birational, \(q\) is a positive integer, \(0<k<m\), and

\[
q(m-k)\ge3.
\tag{2.3}
\]

For a sufficiently general dense tuple as above, the complete system

\[
|qQ_k|=|q\pi^*H-qkE|
\tag{2.4}
\]

is free.

**Proof.** Set \(L=qH\) and \(r=qk\). Since \(K_W=2E\),

\[
q\pi^*H-(r+3)E
=\frac{r+3}{m}P+\left(q-\frac{r+3}{m}\right)\pi^*H
\tag{2.5}
\]

is nef-big by (2.2) and (2.3), including the equality case in (2.3). Kawamata--Viehweg vanishing applied to \(q\pi^*H-(r+1)E\) gives

\[
H^1\left(X,L\otimes\bigcap_i\mathfrak m_{z_i}^{r+1}\right)=0.
\tag{2.6}
\]

Thus the complete \(L\)-space supplies all jets **through order \(r\)** at the marked points. This is precisely the jet hypothesis of the incidence lemma in [marked-tuple-base-preservation.md, Sections 2--4](marked-tuple-base-preservation.md). Its application here has generated birational source system \(|L|\), so it has no original base locus to retain.

For clarity, that lemma's exclusion uses the following ingredients. An extra universal base-point component dominating the tuple space has exactly one active marked point; the two endpoints of the resulting generically finite correspondence both dominate \(X\). They can therefore simultaneously satisfy the one-point positivity bound. Here

\[
\epsilon(L;z)=q\epsilon(H;z)>q(m+5)>r+5.
\]

On the blowup at the two endpoints, the combination with exceptional coefficients \(r+2\) and \(3\) is nef-big: split the two coefficients against single-point Seshadri bounds whose reciprocal sum is less than one. Vanishing then separates the imposed order-\(r\) condition from the putative extra base point, a contradiction. This argument needs jets through \(r\), not the two additional layers used elsewhere to identify a normalized image near its marked planes.

Finally, (2.6) supplies every leading degree-\(r\) form at each mark. These generate \(\mathcal O_{\mathbf P^2}(r)\) on the exceptional plane. Equivalently, by Nakayama the local base ideal is exactly \(\mathfrak m_{z_i}^r\). There is no residual infinitely near base locus. This proves (2.4). No minimality assumption is imposed on \(qH\); its positivity comes by scaling the original \(H\). \(\square\)

In particular:

\[
\begin{array}{c|c|c}
\text{source freeness input}&q&k\\\hline
|4H|\text{ free}&4&m-1\\
|2H|\text{ free}&2&m-2
\end{array}
\tag{2.7}
\]

The full maps of these multiples are birational because ratios of sections of \(H\) occur after multiplication by one fixed nonzero section of \((q-1)H\).

## 3. The actual even surface controls all source classes

Blow up the corresponding points on \(T\) to obtain \(\beta:B\to T\). There is an actual base-change diagram \(h:W\to B\), with \(h\) small and crepant. The divisor

\[
A_k=\beta^*A-kE
\]

is ample for \(0<k<m\): it is a convex combination with positive ample coefficient of \(\beta^*A-\varepsilon E\), for sufficiently small \(\varepsilon>0\), and the nef divisor \(\beta^*A-mE\). Moreover \(Q_k=h^*A_k\). Since \(h_*\mathcal O_W=\mathcal O_B\), the freeness just proved descends to \(qA_k\).

Take a general \(S_B\in|qA_k|\). It is smooth, avoids the finite singular locus of \(B\), and its pullback \(S\subset W\) is isomorphic to it. Connectedness follows by nef-big vanishing and Serre duality on \(W\). The complement \(B\setminus S_B\) is affine because \(qA_k\) is ample.

The argument of pinned `positive-hodge-production.md` now applies with the **new even integer \(q\)**. Namely, \(Rh_*\mathbb F_W[3]\) is perverse for \(\mathbb F=\mathbf Q\) and \(\mathbf F_2\): its extra stalk cohomology lies at finitely many points with fibres of dimension at most one, and self-duality supplies the cosupport conditions. Artin vanishing on the affine complement yields

\[
H^1(W,\mathbb F)\simeq H^1(S,\mathbb F),\qquad
H^2(W,\mathbb F)\hookrightarrow H^2(S,\mathbb F).
\tag{3.1}
\]

This uses all source classes, including those represented on \(B\) by non-Cartier Weil divisors. It does not need a mod-two decomposition theorem. The primary coefficient statement and compact-support vanishing were checked in de Cataldo--Migliorini, Section 2 and Theorem 5.1.1 (published PDF linked below).

Because \(q\) is even, the image of \(H^2(W,\mathbf F_2)\) is totally isotropic for the nondegenerate surface intersection pairing. If \(t=\dim H^1(W,\mathbf F_2)=\dim H^1(S,\mathbf F_2)\), universal coefficients give \(\dim H^2(W,\mathbf F_2)\ge b_2(W)+t\). Surface duality and \(b_1(S)=0\) give \(\dim H^2(S,\mathbf F_2)=b_2(S)+2t\). Hence the torsion contributions cancel and

\[
2(\rho+N_0)\le b_2(S)=e(S)-2.
\tag{3.2}
\]

For the point blowup, \(E_i^3=1\), \(c_2(W)E_i=0\), and \(c_2(W)\pi^*H=c\). Adjunction therefore gives the exact bound

\[
\boxed{
\rho+N_0\le
\frac{q^3(V-N_0k^3)+2q^2N_0k^2+qc-2}{2}.
}
\tag{3.3}
\]

No weak-Lefschetz injection of \(H^3(X)\) into the surface is asserted.

## 4. A general sixth multiple is very ample

Under the additional free-double input, the full section ring

\[
R=\bigoplus_{n\ge0}H^0(T,nA)
\]

is Cohen--Macaulay Gorenstein with \(\omega_R\simeq R\). This follows from nef-big vanishing on \(X\), Serre duality, and the small crepant presentation. The first system has no fixed divisor, three-dimensional image, and at least five sections. Thus the pinned `free-double-quartic-generation.md` applies and says \(R\) is generated in degrees at most four, including when the degree-one base contains curves.

**Lemma.** If the full ring of an ample Cartier \(A\) is generated in degrees at most four and \(|2A|\) is free, then \(6A\) is very ample.

**Proof.** The even Veronese \(R^{(2)}\), graded relative to \(2A\), is generated in degrees at most three. Indeed, in any monomial in generators of degrees \(1,2,3,4\), leave the even-weight generators singly and pair the odd-weight generators. The pairs have weights \(2,4,6\); there are an even number of odd-weight factors in an even monomial.

Let \(s\in H^0(2A)\). On the affine open \(D(s)\), its coordinate ring is the degree-zero localization of \(R^{(2)}\) at \(s\). It is generated by fractions \(g/s^j\), where \(g\) is a homogeneous generator of relative degree \(j\le3\). Each is

\[
\frac{g}{s^j}=\frac{g s^{3-j}}{s^3},
\]

a coordinate ratio of actual sections of \(6A\). Therefore the complete \(6A\)-morphism is a closed immersion on every preimage of the affine chart indexed by \(s^3\). Freeness of \(2A\) makes these charts cover \(T\); properness gives a closed immersion globally. \(\square\)

This does not assert that the sixth Veronese is generated in degree one. The stronger finite-base sixth-multiple theorem was already in the reference; the argument here applies with arbitrary degree-one base curves under the stated quartic-generation hypotheses.

## 5. Improved Chern coefficient and the constants

For a very ample Cartier \(L\) on the isolated terminal Gorenstein small model, the inherited intrinsic Chern theorem gives

\[
e(X)+6c_2(X)f^*L\ge \sigma(T)+\mathcal Q(L^3,c_2(X)f^*L)\ge0,
\tag{5.1}
\]

where \(\sigma(T)\) is its nonnegative local correction and

\[
\mathcal Q(d,c_L)=20d(1-u)^2(1+2u),\qquad
u=\sqrt{1-c_L/(10d)}.
\]

The singular version of (5.1) is the pinned internal `small-model-chern-bound.md`, not a newly verified published singular theorem. Applying it to the actual very ample \(L=6A\) yields

\[
e(X)+36c\ge\sigma(T)+\mathcal Q(216V,6c),
\]

and hence

\[
h^{2,1}(X)\le\rho+18c-\tfrac12\{\sigma(T)+\mathcal Q(216V,6c)\}.
\tag{5.2}
\]

With \(q=2\), \(k=m-2\), combine (3.3) and (5.2) to obtain

\[
\boxed{
s\le8(V-N_0k^3)+8N_0k^2+20c-2N_0-2
-\tfrac12\{\sigma(T)+\mathcal Q(216V,6c)\}.
}
\tag{5.3}
\]

Here the high-volume Chern bound in (1.1) ensures the square root is real; (5.1) also includes its intrinsic \(c_L\le10d\) conclusion.

The exact floor definition gives, for \(m\ge51\),

\[
N_0k^2<x^3,
\qquad
\begin{cases}
V-N_0(m-2)^3<10x^3,\\
V-N_0(m-1)^3<7x^3.
\end{cases}
\tag{5.4}
\]

For example \(D_m-(m-2)^3=9m^2-10m+8\le9m^2\), while \(D_m-(m-1)^3=6m^2-m+1\le6m^2\). For either \(k=m-j\), use

\[
\frac{V-N_0k^3}{x^3}
<x\frac{D_m-k^3}{D_m}+\frac{k^3}{x^3}\left(1+\frac{36}{D_m}\right)
\]

and \(m\le x<m+1\). The bounds become respectively \(9m/(m+2)+1+36/D_m<10\) and \(6m/(m+2)+1+36/D_m<7\). Also \(N_0k^2/x^3<xk^2/D_m<1\).

Substitution into (3.3) gives

\[
\boxed{\rho+N_0<92V^{3/4}-37}\quad(q=2),
\tag{5.5}
\]

and (5.3) gives

\[
s<(80+8+960)V^{3/4}-2N_0-722,
\]

which is (1.3).

For the weaker-input route use \(q=4,k=m-1\) and the previous \(e(X)+96c\ge0\), without invoking free \(2H\) or the new \(6A\) argument. Then

\[
\rho+N_0<336V^{3/4}-73,
\qquad
s<\{64\cdot7+32+52\cdot48\}V^{3/4}-2N_0-1874.
\]

The coefficient is \(2976\), proving (1.2).

## 6. What the improvement does and does not change

The previous coefficient \(36\,243\,581\,184\) came from a uniform effective freeness multiple \(1536\). Actual jet separation and the incidence exclusion let us use the free even multiples \(2\) or \(4\) directly. Low-degree generation further reduces the very-ample multiple in the intrinsic Chern estimate from \(16A\) to \(6A\).

The volume variable is still the **same actual minimum \(V\)**. The surfaces are auxiliary divisors used for cohomological restriction; their smaller cubes are never compared with \(\mu_{\rm mov}\). The complete source traces remain multiples of \(H\). Neither a bound for \(V\), an actual source class of sublinear complete volume, nor the requested old-quartic threshold lower bound follows. In particular, this constant improvement does not close the original uniform Hodge-bound question, imply birational boundedness, or imply deformation finiteness for all smooth models.

## Sources and verification

Reference pin: `TheorySwampland/calabi-yau-threefold@535f63be490220aa2c32d32dcb444323f30d7892`.

* `research/calabi-yau-threefold-hodge-bounds-2/work/positive-hodge-production.md`, blob `6eb9dc1a72f3b84b182bad9f21b7701b207ef466`: actual dense point positivity, small-model even-surface restriction, torsion cancellation, and exact Chern calculation; read in full again.
* Same directory, `small-model-chern-bound.md`, blob `2eab749c5d4d65483280ab88f2d89f572a447e46`: intrinsic singular jet-Chern inequality, including its very-ample hypothesis and local correction; read in full again. Its pending-review status is retained.
* `research/calabi-yau-threefold-hodge-bounds/work/free-double-quartic-generation.md`, blob `51d87efd3e0cc7e421b7a798fbd4ffd4b5ebc58e`: full-ring generation with arbitrary degree-one base locus. Read in full and independently checked through the Artinian Gorenstein quotient argument.
* The all-Chern Du Val and published free-fourth-multiple inputs are located and distinguished in [du-val-source-recovery.md](du-val-source-recovery.md) and [SOURCES.md](../SOURCES.md). No extra high-Chern hypothesis is inserted into the free-double application.
* M. A. de Cataldo and L. Migliorini, *The perverse filtration and the Lefschetz hyperplane theorem*, Annals of Mathematics 171 (2010), [published primary PDF](https://annals.math.princeton.edu/wp-content/uploads/annals-v171-n3-p14-p.pdf), Section 2 and Theorem 5.1.1. The coefficient scope includes fields such as \(\mathbf F_2\), and the required affine compact-support vanishing is stated there.

The arithmetic certificate for this continuation checks the universal floor envelopes and the coefficients above. It does not certify the geometric incidence argument or any inherited theorem.
