# Small incidence factors and isolation of the positive-normal remainder

Date: 2026-10-28 (Asia/Shanghai). Status: fourth-batch proposed deductions in the actual nodal common-point ideal-kernel setting. The small-parameter count below corrects the previous nef-conormal note; the corrected branch is then closed by a separate geometric argument.

Fifth-batch continuation: [ribbon-base exclusion](tangent-ribbon-base.md) closes the positive-normal remainder isolated below, including dependent and vanishing quadratic jets. Thus, if every connected reduction of the full \(B\) is smooth, the actual kernel satisfies the fibered alternative or \(b\le49,\ L^3\le98\). This note's isolation proof and small-parameter correction are retained.


**Sixth-batch continuation.** The remaining arbitrary connected reductions are treated in [rational support trees](tangent-rational-tree.md), and [full-base duality](tangent-full-base.md) proves the bounded/fibered conclusion throughout the retained actual kernel sector. The isolation results below remain valid intermediate restrictions; smoothness of connected reductions is no longer needed for the final \(L^3\le98\) conclusion.

## Retained setting and results

Retain the actual kernel, full codimension-two lci scheme \(B\subset Y\), tangent graph, and Hessian package of [socle duality](tangent-socle.md). Write

\[
B=\coprod_i B_i,\quad b_i=h^0(\mathcal O_{B_i}),\quad b=\sum_i b_i,
\quad N_{B_i/Y}=M_{i,1}^{-1}\oplus M_{i,2}^{-1},
\]

where \(M_{i,j}\) are globally generated, \(M_{i,1}M_{i,2}=\omega_{B_i}^{-1}\), \(H^1(\mathcal O_{B_i})=0\), and \(\sum_i h^0(N_{B_i/Y})\le3\). Let \(d\) be the finite Stein degree of the normalized tangent graph; it counts the conjugate irreducible components of its geometric generic tangent curve \(C\). The supplied nef-big line bundle satisfies \(L^3=2b\).

The following consequences are useful independently of the new positive-normal analysis.

1. Under residue concentration, \(d=2\) forces \(B\) to be connected and the two components of \(C\) to have intersection length one or two. Thus a disconnected \(B\) excludes \(d=2\).
2. Suppose one connected \(B_i\) has smooth reduced support and is generically transversely noncurvilinear. If either Hessian degree on that support is zero, then \(Y\) is fibered or \(b\le49\), hence \(L^3\le98\). The other connected supports are unrestricted.
3. If every connected reduced support is smooth, any nonfibered case with \(b>49\) must have just one connected component, with reduced support a \((1,-3)\)-curve and
   \[
   (a_1,a_2)=(1,1),\qquad r=2,\qquad b=m,\qquad h^0(N_{B/Y})=2.
   \tag{I1}
   \]
   Here \(m\) is its generic transverse length. No preliminary list of allowed normal bundles is assumed. The companion [positive-normal theorem](tangent-positive-normal.md) further forces a type-three trace algebra and closes its independent quadratic-jet sector; dependent or vanishing jets remain.

As throughout this attempt, these statements concern the retained actual-kernel sector. They do not assert that every CY threefold admits such a kernel.

## A disconnected exceptional scheme excludes double Stein degree

Assume residue concentration, which the source supplies whenever \(b>9\). Each normalized component of \(C\) has genus at least two by [the conductor budget](tangent-conductor.md).

If \(d=2\), write \(C=C_1\cup C_2\). A numerically three-connected \(C\) would be honestly hyperelliptic by the source canonical obstruction and CFHR. A finite double cover of \(\mathbf P^1\) with two reduced components has degree one on each component and therefore rational normalizations, a contradiction. Hence \(C\) is not numerically three-connected. Since it is locally planar and connected, its total intersection length is

\[
\operatorname{length}(C_1\cap C_2)\in\{1,2\}.
\tag{I2}
\]

Lemma 1 of [trace integrality](tangent-trace-integrality.md) applies without any curvilinearity assumption. It gives

\[
B=B_0,\qquad \operatorname{Supp}(F\cap C)=\operatorname{Supp}(C_1\cap C_2).
\tag{I3}
\]

For clarity, the mechanism is the complete canonical restriction image \(\ker\ell+\overline Kt\). Each connected trace factor has just one canonical image. When (I2) holds, the canonical spans of the two positive-genus components either are disjoint away from the connector or meet in one point. Every factor must meet both conjugate components. The residue factor is forced onto the connector, where all actual global \(L\)-sections vanish. A second factor would have to occupy the same connector, although the section restricting to its idempotent is nonzero there. This contradiction is why a second connected factor is impossible.

## Correcting and closing the zero-degree Hessian branch

Let \((B_i)_{\mathrm{red}}=D\) be smooth. It is \(\mathbf P^1\): the surjection \(H^1(\mathcal O_{B_i})\to H^1(\mathcal O_D)\) gives genus zero. As in the socle note, \(\operatorname{Pic}(B_i)\to\operatorname{Pic}(D)\) is an isomorphism. Put

\[
M_{i,j}|_D=\mathcal O_D(a_j),\quad r=a_1+a_2,
\quad m=\operatorname{length}_{\mathbf C(D)}(\mathcal O_{B_i,\eta_D}).
\]

If \(a_2=0\), then \(M_{i,2}\simeq\mathcal O_{B_i}\), while \(M_{i,1}^{-1}\simeq\omega_{B_i}\). Serre duality therefore gives the exact value

\[
h^0(N_{B_i/Y})=b_i+h^0(\omega_{B_i})=b_i\le3.
\tag{I4}
\]

The first-neighborhood contribution for the positive degree injects into the *opposite*, trivial inverse line bundle. It cannot be counted a second time. In particular the previous assertion \(b_i+1\le3\) for the \((1,-3)\), \((a_1,a_2)=(1,0)\) branch was not justified; (I4) is the corrected estimate.

Riemann--Roch gives \(mr=2b_i>0\). Generic transverse embedding dimension two and the lci condition give \(m\ge4\): a length-three local algebra of embedding dimension two has square-zero maximal ideal and socle dimension two, so is not Gorenstein. Since \(a_1=r\) is a positive integer, (I4) leaves exactly

\[
r=1,\qquad (b_i,m)=(2,4)\ \text{or}\ (3,6).
\tag{I5}
\]

This argument does not constrain the normal splitting type of \(D\). The length-three connected trace algebra need not be curvilinear, so the trace-factor theorem alone is insufficient for the second possibility.

Instead consider the actual generic tangent pencil along \(D\). Its transverse ideal is a two-generated complete intersection \(I\subset k[[u,v]]\), \(k=\mathbf C(D)\), of colength \(m\le6\). It has no linear initial form. If \(I\subset(u,v)^3\), then colength is at least six; equality would force \(I=(u,v)^3\), which needs four minimal generators. Thus colength would exceed six. Consequently

\[
\min\{\operatorname{ord}f,\operatorname{ord}g\}=2
\quad\text{for a minimal pair }I=(f,g).
\tag{I6}
\]

By the generic-pencil lemma in the conductor note, the geometric generic tangent curve has multiplicity two at the corresponding incidence point. Since \(r=1\), there is exactly one such point over \(\overline K\), defined over \(K=\mathbf C(\mathbf P^2)\). Its normalization has at most two points. That nonempty Galois-invariant set meets every conjugate component, so \(d\le2\).

If \(b\le49\) the desired bound already holds. Otherwise residue concentration applies. If \(d=1\), numerical three-connectedness and the established polarization theorem give the bounded/fibered alternative. If \(d=2\), (I3) forces \(B=B_i\), whence \(b=b_i\le3\), a contradiction. This proves the zero-degree result, including the previously omitted \((b_i,m)=(3,6)\) branch. The argument permits arbitrary other connected supports.

## No normal-type list is needed for the smooth-support reduction

Assume all connected reductions are smooth. Let \(B_i\) be a generically noncurvilinear one. Write

\[
N_{D/Y}=\mathcal O_D(k)\oplus\mathcal O_D(-2-k),\qquad k\ge-1.
\]

For a nonfibered object with \(b>49\), the preceding result forces \(a_1,a_2\ge1\). The exact first-neighborhood cost in the nef-conormal note is

\[
h^0(\omega_Q\otimes M_a|_Q)
=(a-1)_+ +(k+a-1)_+ +(a-k-3)_+,
\qquad a\ge1,
\tag{I7}
\]

and injects into the opposite Hessian inverse. If \(k\ge2\), each of the two costs is at least \(k\), violating the total budget three. Thus a noncurvilinear support can only have \(k=-1,0,1\); this is a conclusion, not an added hypothesis.

The \((0,-2)\) case is excluded by the nef-conormal proof. A noncurvilinear ordinary \((-1,-1)\) component is the quadratic thickening with \(b_i=8\) and cost two. If it is alone, the volume is already bounded. If other components exist, they use at most one remaining deformation dimension and are generically curvilinear; the broader ordinary-support conclusion in the nef-conormal note closes this case regardless of their normal bundles.

Only \(k=1\) remains. In (I7) the cost of degree one is one, and that of any degree at least two is at least three. Hence both degrees equal one. The Picard isomorphism identifies the two Hessian line bundles, so their inverse spaces have the same dimension. Each has dimension at least one, and the total budget makes both dimensions exactly one. This proves (I1) and permits at most one such noncurvilinear connected component.

If there is no noncurvilinear component, the earlier normalization theorem already gives the bounded/fibered conclusion. If a \((1,-3)\) component exists together with another component, every other component is generically curvilinear and has \(1\le r_j\le3\): positivity follows from \(m_jr_j=2b_j\), and the socle cost is at most the one remaining deformation dimension. At its horizontal incidence divisor the tangent graph is normal, giving \(d\mid r_j\). Thus \(d\ge2\) implies \(d=2\) or \(3\).

Degree two is impossible by disconnectedness and (I3). Degree three is coprime to the exceptional incidence degree two, so the [coprime-incidence theorem](tangent-coprime-incidence.md) makes \(C\) numerically four-connected, which under residue concentration forces \(d=1\), again a contradiction. Therefore an unbounded nonfibered case has just one connected component. Its trace algebra must be noncurvilinear by the existing trace-factor theorem.

This isolates the positive-normal case without claiming it exists. The companion positive-normal theorem now supplies its canonical ribbon, type-three trace algebra, degree-one restriction defect, and independent-quadratic-jet closure. Controlling the remaining dependent or vanishing jets would close the whole sector with smooth connected reductions, including smooth supports of arbitrary normal type.

## References and verification boundary

All external hypotheses are the actual-kernel and trace identities at source commit `8fd695b4692cba500887221f9a827c61d0c0cb93`, linked in the preceding notes. The canonical connectedness and honest-hyperelliptic inputs are CFHR, Theorems 3.3 and 3.6, with their exact use established in [trace integrality](tangent-trace-integrality.md). The short colength argument (I6) is elementary and does not assume a classification of plane complete intersections. No computational sampling or unstated global realizability is used.

The correction to the small branch is explicit in (I4)--(I5); the new geometric proof is what closes it. Reducible or singular connected reduced supports and the absence of an actual common-point kernel on a general CY threefold remain outside the smooth-support reduction.
