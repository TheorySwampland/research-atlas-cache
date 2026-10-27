# The conormal bundle of the residual base ribbon

Date: 2026-10-28 (Asia/Shanghai). Status: fifth-batch auxiliary deductions in the actual common-point kernel setting. The [main ribbon-base exclusion argument](tangent-ribbon-base.md) makes the large positive-normal sector empty; the present note records independent necessary neighborhood conditions before that global contradiction. These local conditions do not, by themselves, prove a volume bound. The deductions are proposed proofs pending independent mathematical review.

## Setting and conclusions

Retain the connected residual component from [positive normal](tangent-positive-normal.md). Thus

\[
D=B_{\mathrm{red}}\simeq\mathbf P^1,\quad
N_{D/Y}=\mathcal O_D(1)\oplus\mathcal O_D(-3),\quad
N_{B/Y}=M^{-1}\oplus M^{-1},\quad M|_D=\mathcal O_D(1),
\]

\[
\pi:B\longrightarrow D,\quad M=\pi^*\mathcal O_D(1),\quad
\pi_*\mathcal O_B=\mathcal O_D(1)\oplus\mathcal O_D^{m-2}\oplus\mathcal O_D(-1).
\tag{N1}
\]

The canonical closed fiber of \(B\to\operatorname{Spec}H^0(\mathcal O_B)\) is the split ribbon

\[
R\subset B,\qquad
\mathcal O_R=\mathcal O_D\oplus\mathcal O_D(-1),\qquad
\mathcal O_D(-1)^2=0.
\tag{N2}
\]

Assume the actual global linear system has this scheme as its full base scheme and \(L|_R\simeq\mathcal O_R\). The main ribbon-base note derives precisely this fact from the Hilbert--Burch minors and residue concentration on this positive-normal component. Other connected exceptional components may exist, but they are not base components. It implies that \(I_R\otimes L\) is globally generated.

Put

\[
\mathcal F=I_R/I_R^2,\qquad H=M|_R.
\]

Then:

1. The ribbon is lci in \(Y\), and
   \[
   0\longrightarrow\mathcal O_D(-2)
   \longrightarrow\mathcal F|_D
   \longrightarrow\mathcal O_D(3)\longrightarrow0,
   \qquad
   \mathcal F|_D\simeq\mathcal O_D\oplus\mathcal O_D(1).
   \tag{N3}
   \]
   In particular the extension in (N3) is not a direct sum of its displayed end terms.
2. The full exceptional ideal satisfies
   \[
   \boxed{I_B\subseteq I_R^2.}
   \tag{N4}
   \]
   In transverse coordinates with \(I_R=(v,u^2)\), every quadratic initial form of \(I_B\) is therefore a multiple of \(v^2\). The generic quadratic tangent pencil cannot be nodal.
3. The conormal bundle on the full ribbon is the unique nontrivial extension, up to isomorphism,
   \[
   \boxed{0\longrightarrow\mathcal O_R
   \longrightarrow\mathcal F\longrightarrow H\longrightarrow0.}
   \tag{N5}
   \]
   Its finite direct image is
   \[
   \boxed{\pi_*\mathcal F\simeq\mathcal O_D^{\oplus4}.}
   \tag{N6}
   \]
4. At the generic point of \(D\), the transverse complete-intersection length obeys \(m\ge8\). This lower bound is not a realizability assertion.

The argument uses global generation of the actual full base ideal. It is not a theorem about arbitrary abstract thickenings satisfying only (N1).

## The ribbon embedding and its balanced restriction

The nilradical of \(R\) is \(J_R=\mathcal O_D(-1)\). Its inclusion in the smooth ambient threefold induces a surjection

\[
I_D/I_D^2=\mathcal O_D(-1)\oplus\mathcal O_D(3)
\longrightarrow J_R=\mathcal O_D(-1).
\]

The second summand has no nonzero map to \(\mathcal O_D(-1)\), so the map on the first summand is an isomorphism. Locally choose a lift \(u\) of that nilpotent direction and a complementary transverse parameter \(v\). The ribbon ideal has the form

\[
I_R=(v,u^2).
\tag{N7}
\]

Thus \(R\) is a codimension-two regular immersion. Restricting its conormal bundle to \(D\), the image in \(I_D/I_D^2\) is the complementary \(\mathcal O_D(3)\), while its kernel is the square of the ribbon nilpotent direction, namely \(\mathcal O_D(-2)\). This gives the exact sequence in (N3).

Because \(I_R\otimes L\) is generated and \(L|_R\) is trivial, \(\mathcal F\) and \(\mathcal F|_D\) are globally generated. The latter has rank two and degree one. Grothendieck splitting therefore gives precisely \(\mathcal O_D\oplus\mathcal O_D(1)\). This proves (N3) without making an ambient formal-linearization assumption.

The extension class of (N3) belongs to

\[
\operatorname{Ext}^1_D(\mathcal O_D(3),\mathcal O_D(-2))
=H^1(D,\mathcal O_D(-5)).
\tag{N8}
\]

It is a genuine nonlinear neighborhood datum; omitting it would incorrectly produce a negative quotient from a globally generated conormal bundle.

## The exceptional ideal vanishes to second order in the ribbon ideal

Inclusion of ideals induces a morphism

\[
(I_B/I_B^2)|_R=H^{\oplus2}
\longrightarrow\mathcal F.
\tag{N9}
\]

Its reduction on \(D\) is zero. Indeed transverse embedding dimension two gives \(I_B\subseteq I_D^2\). Hence the image of (N9) on \(D\) maps to zero in \(I_D/I_D^2\), and lies in the kernel \(\mathcal O_D(-2)\) of (N3). But

\[
\operatorname{Hom}_D(\mathcal O_D(1),\mathcal O_D(-2))=0.
\]

Therefore (N9) factors through \(J_R\mathcal F\). Since \(\mathcal F\) is locally free on the ribbon,

\[
J_R\mathcal F=J_R\otimes_{\mathcal O_D}\mathcal F|_D
=\mathcal O_D(-1)\oplus\mathcal O_D.
\]

A morphism from \(H\) to this sheaf is the same as a morphism from \(H|_D=\mathcal O_D(1)\). Both possible Hom groups vanish. Thus (N9) is identically zero. The surjection from \(I_B\) onto its indicated restricted conormal sheaf now gives

\[
I_B\subseteq I_R^2,
\]

as asserted. This is scheme-theoretic ideal containment, not only a statement about initial forms.

For (N7), the generators of \(I_R^2\) are \(v^2,u^2v,u^4\). Its ordinary quadratic terms are multiples of \(v^2\). This proves the claimed exclusion of a nodal generic quadratic pencil. In particular it excludes the independent quadratic case and also the previously remaining nodal case with dependent quadratic initial forms, within the strengthened actual-base hypotheses here.

## The extension on the full ribbon is forced to be nontrivial

Adjunction gives \(\det\mathcal F=\omega_R^{-1}\), since \(K_Y\) is trivial. The split ribbon in (N2) has \(\omega_R|_D=\mathcal O_D(-1)\). Also \(\operatorname{Pic}(R)\to\operatorname{Pic}(D)\) is an isomorphism: its nilpotent ideal is \(\mathcal O_D(-1)\), with vanishing \(H^1\), and there is no \(H^2\) on a curve. Consequently

\[
\det\mathcal F\simeq H.
\tag{N10}
\]

A globally generated rank-two bundle on a proper one-dimensional scheme has a section nonvanishing everywhere on its reduction: the incidence of sections vanishing at a point has codimension at least one in the section space. Nakayama then gives a nowhere vanishing section on the full ribbon. Taking its quotient produces

\[
0\to\mathcal O_R\to\mathcal F\to H\to0.
\tag{N11}
\]

Its extension space is one-dimensional:

\[
\operatorname{Ext}^1_R(H,\mathcal O_R)
=H^1(R,H^{-1})
=H^1(D,\mathcal O_D(-1)\oplus\mathcal O_D(-2))
\simeq\mathbf C.
\tag{N12}
\]

It remains to show that the class is nonzero.

By (N4), the first infinitesimal thickening \(R^{(2)}=V(I_R^2)\) is a closed subscheme of \(B\). The retraction \(\pi\) and line bundle \(M\) therefore restrict to it. Tensor

\[
0\to\mathcal F\to\mathcal O_{R^{(2)}}\to\mathcal O_R\to0
\]

by \(M^{-1}|_{R^{(2)}}\). The ribbon splitting gives

\[
H^0(R,H^{-1})=0,\qquad h^1(R,H^{-1})=1.
\]

The cohomology sequence yields

\[
h^1(R^{(2)},M^{-1}|_{R^{(2)}})
=1+h^1(R,\mathcal F\otimes H^{-1}).
\tag{N13}
\]

On the other hand the quotient \(\mathcal O_B\to\mathcal O_{R^{(2)}}\), after tensoring by \(M^{-1}\), makes \(H^1(B,M^{-1})\) surject onto the left side of (N13); its kernel sheaf is supported on a curve, so \(H^2\) vanishes. Formula (N1) gives \(h^1(B,M^{-1})=1\). Therefore

\[
H^1(R,\mathcal F\otimes H^{-1})=0.
\tag{N14}
\]

If (N11) split, that group would contain \(H^1(H^{-1})\), which is one-dimensional. Equivalently, tensoring (N11) by \(H^{-1}\) shows that its connecting map \(H^0(\mathcal O_R)\to H^1(H^{-1})\) must be an isomorphism. This proves that the extension class is nonzero. All nonzero classes in the one-dimensional space (N12) give isomorphic middle bundles, proving (N5).

For the direct image, pushing (N11) along \(\pi:R\to D\) gives an extension of \(\mathcal O_D(1)\oplus\mathcal O_D\) by \(\mathcal O_D\oplus\mathcal O_D(-1)\). The only possible nonzero extension component is that of \(\mathcal O_D(1)\) by \(\mathcal O_D(-1)\), and it is nonzero by (N14). Its middle bundle is \(\mathcal O_D^{\oplus2}\). The other two trivial summands split off. This proves (N6).

## A concrete binary-cubic condition

Twist (N3) by \(\mathcal O_D(-1)\). Since its middle term is \(\mathcal O_D(-1)\oplus\mathcal O_D\), the connecting map is onto:

\[
H^0(D,\mathcal O_D(2))\longrightarrow
H^1(D,\mathcal O_D(-3)).
\tag{N15}
\]

Under Serre duality, the class \(\xi\) in (N8) is a functional on the space of binary cubics. The transpose of (N15) sends a linear form \(a\) to the functional \(q\mapsto\xi(aq)\) on binary quadrics. Its rank is two. Equivalently \(\xi\) is nonzero and is not an evaluation functional at one point of \(\mathbf P^1\), up to scalar: if rank were at most one, some nonzero linear form \(a\) would annihilate it after multiplication, so \(\xi\) would factor through the one-dimensional space of cubics modulo \(a\) times quadrics. In the dual binary-cubic notation, the excluded locus is the zero vector together with the pure-cube cone.

This is a coordinate-independent condition on the second ambient neighborhood. It must not be replaced by a formal linearization of a \((1,-3)\)-curve.

## Transverse length and scope

At the generic point of \(D\), work in the regular two-dimensional transverse local ring. The ideal \(I_R=(v,u^2)\) is a parameter ideal of multiplicity two. The complete-intersection ideal \(I_B\) is contained in \(I_R^2\), so monotonicity and the power formula for Hilbert--Samuel multiplicity give

\[
m=\ell(\mathcal O/I_B)=e(I_B)
\ge e(I_R^2)=4e(I_R)=8.
\tag{N16}
\]

No claim that all these conditions can occur in an actual kernel is made. The global ribbon-base contradiction is stronger for the large residual sector. This auxiliary argument explains why even the nodal dependent-jet remainder is already incompatible with the full base ideal, and supplies its exact remaining conormal structure without relying on the quotient-index calculation.

The only inputs are the proved positive-normal splitting and canonical ribbon, the actual global-generation statement for the full base ideal, elementary regular-immersion conormal sequences, Serre duality, and the standard multiplicity identities just displayed. The geometric contraction, involution and quotient-index analysis belong to the separate main note.
