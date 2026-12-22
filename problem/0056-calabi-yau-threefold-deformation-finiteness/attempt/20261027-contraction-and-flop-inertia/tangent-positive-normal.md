# The positive-normal trace algebra and its quadratic tangent sector

Date: 2026-10-28 (Asia/Shanghai). Status: new fourth-batch deductions, pending independent mathematical review. This note studies the residual smooth-support case of the actual nodal common-point ideal kernel. It does not claim that the remaining higher-order branch exists, or that it has been excluded.

Fifth-batch continuation: [ribbon-base exclusion](tangent-ribbon-base.md) identifies the canonical ribbon below with the full base scheme whenever this component carries the concentrated residue. Its blowup then proves \(b\le9\), without a condition on the quadratic jets. Combined with the previous isolation theorem, this closes the whole large smooth-connected-reduction branch. [The ribbon-neighborhood calculation](tangent-ribbon-neighborhood.md) separately forces \(I_B\subseteq I_R^2\) under that actual-base hypothesis. The open higher-jet boundary at the end of this fourth-batch note is therefore historical.

## Hypotheses and results

Let one connected full exceptional component \(B\subset Y\) have reduction \(D\simeq\mathbf P^1\). Retain the actual-kernel hypotheses, in particular the codimension-two regular immersion, \(H^1(\mathcal O_B)=0\), and the full Hessian splitting. Assume the surviving positive-normal data

\[
N_{D/Y}=\mathcal O_D(1)\oplus\mathcal O_D(-3),\qquad
N_{B/Y}=M^{-1}\oplus M^{-1},\qquad
M|_D=\mathcal O_D(1),\qquad M\text{ globally generated},
\tag{P1}
\]

\[
\omega_B=M^{-2},\qquad
h^0(B,M^{-1})=1,\qquad
b_B=h^0(\mathcal O_B)=m,
\tag{P2}
\]

where \(m\) is the generic transverse length. The transverse embedding dimension is two. These are the large residual data isolated in [nef conormal supports](tangent-nef-conormal.md), with the correction and extension of its small branch recorded separately in the fourth-batch isolation note.

Write \(A=H^0(B,\mathcal O_B)\). The conclusions are:

1. A degree-one Hessian pencil gives a retraction \(\pi:B\to D\), and
   \[
   V:=\pi_*\mathcal O_B
   =\mathcal O_D(1)\oplus\mathcal O_D^{m-2}\oplus\mathcal O_D(-1).
   \tag{P3}
   \]
   This construction uses the global generation of \(M\), not a linearization of the ambient formal neighborhood.
2. The closed fiber of \(B\to\operatorname{Spec}A\) is the split ribbon
   \[
   R:\quad\mathcal O_R=\mathcal O_D\oplus\mathcal O_D(-1),\qquad
   \mathcal O_D(-1)^2=0.
   \tag{P4}
   \]
   Moreover
   \[
   \boxed{\dim\operatorname{Soc}(A)=3.}
   \tag{P5}
   \]
   There is a two-dimensional subspace of its socle whose quotient algebra is Gorenstein of dimension \(m-2\).
3. For any effective Cartier divisor \(H\subset B\) with \(\deg(\mathcal O_B(H)|_D)=1\), the actual restriction map satisfies
   \[
   \dim\ker[A\to H^0(\mathcal O_H)]
   =\dim\operatorname{coker}[A\to H^0(\mathcal O_H)]=1.
   \tag{P6}
   \]
   No assertion that \(A\) is itself Gorenstein or curvilinear is made.
4. If the two quadratic initial forms of the transverse complete intersection are linearly independent at the generic point of \(D\), then this component is sufficient for the bounded/fibered alternative
   \[
   Y\text{ fibered, or }b\le49,\qquad L^3\le98.
   \tag{P7}
   \]
   Here \(b=h^0(\mathcal O_{B_{\rm full}})\) includes all exceptional components. This last statement uses the actual tangent-curve and canonical-trace package, not only (P1)–(P2).

The other connected exceptional supports are unrestricted in (P7). In a hypothetical nonfibered case with \(b>49\), the split nodal pencil first gives Stein degree at most two. If the tangent curve is not numerically three-connected, Lemma 1 of the trace-integrality note then forces the full exceptional scheme to equal this one connected component.

## A Hessian pencil gives a retraction

The restriction map \(H^0(B,M)\to H^0(D,\mathcal O_D(1))\) has globally generating image. A one-dimensional subspace cannot generate \(\mathcal O_D(1)\), so the image is all of its two-dimensional space of sections. Choose two lifts of a basis. They generate \(M\) on \(B\) by Nakayama's lemma, since the underlying space is \(D\). They define

\[
\pi:B\longrightarrow\mathbf P^1
\]

whose restriction to \(D\) is an isomorphism. Identify the target with \(D\). The map is proper and quasi-finite, hence finite. It is flat: a local parameter on the smooth target is a nonzerodivisor on the Cohen–Macaulay curve \(B\). Its degree is \(m\), and \(M=\pi^*\mathcal O_D(1)\).

Finite-flat Gorenstein duality and \(\omega_B=\pi^*\omega_D\) give a \(V\)-module isomorphism

\[
V^\vee\simeq V.
\tag{P8}
\]

Choose its corresponding Frobenius functional \(\lambda:V\to\mathcal O_D\); the pairing \(\lambda(xy)\) is perfect and associative. If \(V=\bigoplus\mathcal O_D(e_j)\), then \(H^1(V)=0\) gives \(e_j\ge-1\). Self-duality gives \(e_j\le1\). Finally

\[
h^0(V(-1))=h^0(B,M^{-1})=1
\]

says there is exactly one \(+1\) summand, and therefore exactly one \(-1\) summand. This proves (P3). In particular this argument does not need the nef-conormal formal-retraction hypothesis used elsewhere.

## The evaluation algebra and the canonical ribbon

Let

\[
E=\operatorname{im}\bigl(A\otimes\mathcal O_D\longrightarrow V\bigr),
\qquad W=\mathcal O_D(1)\subset V
\]

where \(W\) is the unique maximal positive-degree subbundle. Evaluation shows

\[
E=W\oplus\mathcal O_D^{m-2},\qquad V/E=\mathcal O_D(-1).
\tag{P9}
\]

This is a unital subalgebra: products of global functions again come from global functions. Let \(J=\ker(V\to\mathcal O_D)\) be the nilradical and put

\[
K=E\cap J.
\]

The unit splits the reduction map, so

\[
K=W\oplus\mathcal O_D^{m-3}.
\tag{P10}
\]

It is generated by the global nilpotents \(\mathfrak m_A\).

In fact \(K\) is an ideal of all of \(V\), not only of \(E\). Multiplication by any \(a\in\mathfrak m_A\) preserves \(E\), so it induces an endomorphism of the line bundle \(V/E=\mathcal O_D(-1)\). Such an endomorphism is a scalar. Since \(a\) is nilpotent, that scalar is zero. Thus \(aV\subset E\), and reduction gives \(aV\subset J\), hence \(aV\subset K\). Global generation of \(K\) proves \(KV\subset K\).

Consequently \(V/K\) is an algebra whose underlying bundle is \(\mathcal O_D\oplus\mathcal O_D(-1)\). Its nilradical is the second summand. Its multiplication on that summand is a map \(\mathcal O_D(-2)\to\mathcal O_D(-1)\). If it were nonzero at a point, the corresponding length-two fiber algebra would have a nonzero idempotent, whereas every fiber has one reduced point. The multiplication is therefore zero. This proves (P4). Since \(K\) is generated by \(\mathfrak m_A\), this ribbon is precisely the closed fiber of the canonical morphism \(B\to\operatorname{Spec}A\).

The Frobenius orthogonal of \(E\) is \(W\): every pairing between \(W\) and \(E\) vanishes for degree reasons, and the ranks give equality. Hence the pairing on \(E\) descends to a perfect associative pairing on the constant algebra

\[
C:=E/W.
\]

Thus \(C\) is Gorenstein, of dimension \(m-2\). Also \(W\mathfrak m_A=0\), because multiplication by a global nilpotent on the line \(W\) is a nilpotent scalar. Taking global sections in \(0\to W\to E\to C\to0\) identifies \(C\) with the quotient of \(A\) by the two-dimensional socle subspace \(H^0(W)\).

For an ideal in a Frobenius algebra, the orthogonal equals its annihilator. Indeed \(x\perp K\) implies \(\lambda(xkv)=0\) for all \(k\in K,v\in V\), since \(kv\in K\); perfection implies \(xK=0\). Therefore

\[
\operatorname{Ann}_V(K)\simeq(V/K)^\vee
=\mathcal O_D\oplus\mathcal O_D(1).
\tag{P11}
\]

Since \(K\) is generated by \(\mathfrak m_A\), we have \(H^0(D,\operatorname{Ann}_V(K))=\operatorname{Soc}(A)\). Formula (P11) gives \(1+2=3\), proving (P5).

## The restriction defect is exactly one

The Picard restriction isomorphism \(\operatorname{Pic}(B)\simeq\operatorname{Pic}(D)\) follows as in the preceding notes from \(H^1(\mathcal O_B)=0\), the nilpotent logarithm, and the absence of \(H^2\) on a curve. Consequently an effective Cartier divisor \(H\) with \(\deg(\mathcal O_B(H)|_D)=1\) has \(\mathcal O_B(H)\simeq M\). The condition concerns the Cartier restriction to \(D\), including its multiplicity, rather than only the support of \(H_{\rm red}\). The sequence

\[
0\longrightarrow M^{-1}\longrightarrow\mathcal O_B
\longrightarrow\mathcal O_H\longrightarrow0
\]

and Serre duality give

\[
h^0(M^{-1})=h^1(M^{-1})=1,
\qquad H^1(\mathcal O_B)=0.
\]

The resulting cohomology sequence proves (P6). Its kernel is a line in \(\operatorname{Soc}(A)\): the one-dimensional space \(H^0(M^{-1})\) is annihilated by the nilpotent maximal ideal of \(A\).

The same facts remain true after any field extension of \(\mathbf C\). In particular they apply to the degree-one clusters of the geometric generic incidence divisor below.

## Quadratic jets and a distinguished common factor

Let \(I=I_B\) and \(\mathfrak d=I_D\). Transverse embedding dimension two gives \(I\subset\mathfrak d^2\), and the quadratic-initial-form map is

\[
I/\mathfrak d I=\mathcal O_D(1)^2
\longrightarrow \mathfrak d^2/\mathfrak d^3
=\operatorname{Sym}^2(\mathcal O_D(-1)\oplus\mathcal O_D(3))
=\mathcal O_D(-2)\oplus\mathcal O_D(2)\oplus\mathcal O_D(6).
\tag{P12}
\]

There is no map from \(\mathcal O_D(1)\) to \(\mathcal O_D(-2)\). Thus, in transverse coordinates \(u,v\) associated with the conormal summands of degrees \(-1,3\), the two quadratic initial forms have the shape

\[
f_2=v(au+bv),\qquad g_2=v(cu+dv).
\tag{P13}
\]

The coefficients are evaluated in the function field of \(D\). In particular the generic length cannot be four: a length-four transverse complete intersection of embedding dimension two has two relatively prime quadratic initial forms, whereas (P13) has the common factor \(v\).

If the two forms are independent, \(ad-bc\ne0\). The generic pencil member

\[
h=g-sf
\]

has distinct tangent lines \(v=0\) and \((c-sa)u+(d-sb)v=0\), defined over the generic incidence field. Its completed local curve is a node. The restriction of \(f\) to the second branch has order exactly two, because independence makes its quadratic coefficient nonzero there. The restriction to the first branch has order \(m-2\), since the total intersection multiplicity \(i(f,g)=m\). Thus the two orders are

\[
2,\quad m-2.
\tag{P14}
\]

The split tangent lines also show that each of the two normalized exceptional branches has residue degree one over the reduced incidence surface. The conductor note's extended incidence divisibility therefore gives \(d\mid2\), where \(d\) is the Stein degree of the normalized tangent graph.

These last assertions also apply whenever the generic pencil is nodal with its tangent lines split over the incidence field; independence is only used for the precise orders in (P14). If the two quadratic forms are dependent, one must not retain the conclusion that one branch has order two.

## Canonical sections bound the long branch

We now use the full actual tangent-curve package. Argue in the nonfibered case with \(b>49\), so the trace is concentrated at a residue. If the generic quadratic jet is independent, the preceding section gives \(d\le2\). If \(d=1\), the existing numerically three-connected theorem already gives the desired contradiction. If \(d=2\) and the curve is numerically three-connected, the same theorem applies. Thus consider two components with connecting length at most two.

Lemma 1 of [trace integrality](tangent-trace-integrality.md) then says that the full exceptional scheme is connected, so it is the component \(B\) above and \(b=m\). The reduced incidence map has degree two. Its geometric generic fiber consists of two points, in one Galois orbit. The generic tangent curve is smooth away from these points, and at both it has the node just described. Connectedness and Galois transitivity force both nodes to join the two components. Writing their common genus as \(p\),

\[
C=C_1\cup C_2,\qquad C_1\cdot C_2=2,\qquad
p_a(C)=2p+1=m+1,\qquad m=2p.
\tag{P15}
\]

The incidence presentation from the source trace note identifies the finite canonical divisor \(F\cap C\) with the zero divisor of a section of \(\omega_B^{-1}=M^2\) on \(B\), after base extension. Since its two reduced points are distinct, it decomposes into Cartier divisors \(H_1+H_2\), each restricting with degree one to \(D\). Each \(H_i\) has length \(m\), and (P6) applies to the actual restriction \(A\to H^0(\mathcal O_{H_i})\).

At a node, let one normalized branch quotient of \(\mathcal O_{H_i}\) have length \(\ell\). The map to that quotient is surjective, so (P6) gives

\[
\dim\ker\bigl(A\to\overline K[[t]]/(t^\ell)\bigr)
\le m-\ell+1.
\tag{P16}
\]

Let \(V_j=H^0(C_j,\omega_{C_j})\) be the \(p\)-dimensional space of canonical sections supported on \(C_j\). Its restriction to the full finite divisor is injective, because the one-dimensional kernel of canonical restriction is generated by the section cutting out that divisor and is nonzero on both components. The complete canonical restriction image has image of dimension one modulo the actual trace algebra \(A\). Therefore at least \(p-1\) dimensions of \(V_j\) restrict to elements of \(A\).

Choose \(j\) opposite the component containing the branch of length \(\ell\). Those elements vanish on that branch. Formula (P16) implies

\[
p-1\le m-\ell+1,
\qquad\boxed{\ell\le p+2.}
\tag{P17}
\]

For the independent quadratic jets, use the branch of length \(\ell=m-2\) from (P14). Then

\[
p-1\le3,\qquad m=2p\le8,
\]

contradicting \(b=m>49\). This proves (P7).

More generally, if a surviving pencil is nodal but its two quadratic forms are dependent, let the two orders at either node be \(e\) and \(m-e\). Applying (P17) to both branches gives

\[
\boxed{|2e-m|\le4.}
\tag{P18}
\]

Thus a hypothetical large nonfibered nodal branch must have nearly equal, large vanishing orders on its two branches. This estimate does not exclude that case.

There is also a concrete consequence on the canonical ample model. If the full exceptional scheme is this connected component and residue concentration holds, the socle estimate in [the polarization note](tangent-curve-polarization.md) gives

\[
\operatorname{length}(\mathcal O_{W,p}/\mathfrak b)\le 1+\dim\operatorname{Soc}(A)=4,
\tag{P19}
\]

where \(\mathfrak b\) is the full isolated base ideal of the actual polarization. This is a colength bound. It does not by itself give the degree-two rational map or the multiplicity-two discrepancy calculation used by the three-connected theorem.

## Exact remaining boundary

The fifth-batch ribbon-base theorem supersedes this section for the large isolated component: its dependent and vanishing quadratic jets no longer need a separate classification to obtain the bounded/fibered conclusion. The local algebra statements here remain valid and do not themselves assert realizability. Singular or reducible connected reduced supports, and existence of the required actual kernel, remain outside that conclusion.

The new local structure alone does not force the trace algebra to be curvilinear: it instead forces type three. It also does not force linear independence of the two quadratic jets. The possible higher-order remainder consists of dependent quadratic jets, or vanishing quadratic jets, subject to (P1)–(P6); the nodal part of that remainder additionally obeys (P18). The ribbon and type-three statements provide concrete algebraic constraints for the next step, while (P7) closes the independent-jet sector.

No formal linearization of a \((1,-3)\) neighborhood, bound on the full transverse length, or realization of a local algebra by an actual Fourier–Mukai kernel is asserted.

## Dependencies

- The actual Hessian splitting and deformation budget: pinned [source constraint](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-source-constraint.md).
- The scheme-level incidence presentation, equation (21), and canonical trace restriction: pinned [trace selection](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-common-point-trace-selection.md).
- Finite-flat Gorenstein duality: [Stacks, Lemma 49.16.1](https://stacks.math.columbia.edu/tag/0C16).
- [Tangent conductor](tangent-conductor.md), for normalized-incidence divisibility and normalization genus.
- [Trace integrality](tangent-trace-integrality.md), for its canonical-separation Lemma 1 and the dimension-one image modulo the actual trace algebra.

All additional algebra arguments are given above. Search leads concerning Teter rings and Gorenstein colength were considered but are not used as theorem inputs.
