# Mixed ramification, finite products, and an explicit topology bound

Date: 2026-10-28, Asia/Shanghai. Status: new surface estimates and source-relative Hodge bounds. The matching, arbitrary-link and semistable-smoothing inputs retain their recorded external independent-review boundary. No examples, experimental enumeration or numerical scripts are used.

## Statements and scope

Take two smooth canonical double covers
\[
\pi_\pm:S\longrightarrow Y_\pm
\]
of smooth projective rational surfaces by a projective K3 surface. The identifications with the same \(S\) are the actual path markings. Let \(\sigma_\pm\) be their deck involutions and \(R_\pm\) their reduced ramification divisors. Each branch divisor is smooth, possibly disconnected, and belongs to \(|-2K_{Y_\pm}|\).

Use the canonical bundle caps described in Section 1: the original split bundle is allowed, as are caps formed by contracting any collection of pairwise disjoint branch-transverse \((-1)\)-curves and resolving the resulting ambient nodes. Thus the preceding single-node construction is included, but it is not required. Allow arbitrary ordinary smooth connected boundary-curve blowups and arbitrary links in the pinned source class. Assume actual inverse-normal matching and a source semistable smoothing with smooth total space and strict smooth projective Calabi–Yau general fiber \(X_t\).

**Finite-product theorem.** If
\[
\sigma_-\sigma_+\quad\text{has finite order},
\tag{FP1}
\]
then
\[
\boxed{h^{1,1}(X_t)+h^{2,1}(X_t)<15\,000\,000.}
\tag{FP2}
\]
The constant is intentionally coarse. Equality of the two ramification classes, equality of quotient surfaces, or a common contraction configuration is not assumed. The proof does not need an MMP or a chosen common polarization beyond what the actual source smoothing requires.

If the involutions coincide, the previous \(6200\) bound applies. If they are distinct, their ramification divisors have no common components and are transverse, with
\[
\boxed{R_-R_+\le8.}
\tag{FP3}
\]
When the sum of all positive-genus ramification components has positive square, the proof improves (FP2) to \(h^{1,1}+h^{2,1}<12\,500\). The remaining case is controlled by an effective-divisor decomposition with bounded denominators.

There is also a reduction without (FP1). Define the nonnegative off-diagonal mixed intersection
\[
J=\sum_{\substack{C\subset R_-,\ C'\subset R_+\\C\ne C'}}CC'.
\tag{FP4}
\]
Shared components contribute no self-intersection to \(J\). For every such actual smoothing,
\[
\boxed{
h^{1,1}+h^{2,1}
\le66+\left(92\cdot2^{19}+\frac12\right)(288+8J).
}
\tag{FP5}
\]
Thus an unbounded Hodge sequence within this entire canonical-cap class must have unbounded off-diagonal mixed ramification intersection. A finite-order product cannot account for such a sequence. These are necessary conditions, not a construction of any unbounded sequence.

The earlier [finite deck-group theorem](finite-deck-group.md) already established qualitative boundedness under its terminal conic-MMP hypotheses by quotient boundedness. The present result gives a direct explicit bound for the canonical-cap class, with no equality of exceptional configurations and no bounded-family theorem in its proof. A companion actual-polarization argument can supply (FP1) in a further subclass; (FP1) is not derived for every normally matched path here.

## Inputs and references

All inherited source files are pinned at [8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds).

- The [source link transport](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-link-polarization-transport.md), equations (20)–(22), gives the effective integral normal defects and their actual matching identity.
- The [source link divisor budget](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-divisor-budget.md) controls link Betti contributions by divisor multiplicity and normalization genus.
- The [source terminal-path note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md), FT14 and FT40–41, supplies the inverse-Cartan row bound \(170\), the two boundary restriction surjections, and the chain cohomology formulas. Its separate Fano boundedness statement is not used.
- The [source topology note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-topology-projectivity.md) supplies the smoothing and ordinary curve-blowup formulas.
- The previous [canonical-cap theorem, NC3–14 and NC16–23](canonical-double-cover-cap-topology-bound.md), [negative-support theorem](negative-support-normal-matching-budget.md), and [integral fiber theorem, IF9–16 and IF24–31](isotropic-normal-fiber-budget.md) are used at the stated hypotheses.
- Artebani–Sarti–Taki, [*K3 surfaces with non-symplectic automorphisms of prime order*, Theorem 3.1](https://arxiv.org/pdf/0903.3481), printed p. 10, gives the fixed-locus bounds recalled in Section 2.
- Mukai, [*Lecture notes on K3 and Enriques surfaces*, Basic Observation 3.4](https://www.impan.pl/~pragacz/mukai.pdf), printed p. 4, gives the finite-order symplectic fixed-point formula. The source was freshly checked for both finiteness of the fixed locus and its cardinality bound, not merely the automorphism-order bound used in the older note.

The nef-subdivisor construction, reference-divisor estimate, mixed-intersection reduction and constants below are proved directly. No general Zariski-decomposition theorem is needed as an additional input.

## 1. Zero, one, or several disjoint node contractions have the same cap data

Work with one canonical cover \(\pi:S\to Y\). Choose pairwise disjoint \((-1)\)-curves \(E_1,\ldots,E_\ell\) meeting the smooth branch transversely in two distinct points each; \(\ell=0\) is allowed. Let
\[
b:Y\longrightarrow B,
\qquad L=-K_B,
\qquad W=\mathbb P_B(\mathcal O_B\oplus L).
\]
The base \(B\) is smooth rational. In the quotient convention, \(-K_W=2\xi\). The pushed-forward branch has precisely \(\ell\) ordinary nodes. The double-cover surface \(T\in|2\xi|\) has one \(A_1\) point over each, and no other singularity. Blow up these \(\ell\) distinct ambient points. Denote the resulting smooth rational threefold by \(V^0\), its exceptional divisors by \(Q_j\), and the strict K3 boundary again by \(S\).

The local equation \(z^2=xy\) has multiplicity two, equal to the discrepancy of a smooth threefold point blowup. Thus the strict boundary remains anticanonical. Writing \(h=b\pi\) and \(C_j=\pi^*E_j\), the restrictions satisfy
\[
\xi|_S=h^*L,
\qquad Q_j|_S=C_j,
\qquad R=h^*L-\sum_jC_j.
\]
Consequently, independently of \(\ell\),
\[
\boxed{N_{S/V^0}=2R.}
\tag{FP6}
\]
For \(r=\rho(Y)\), the projective-bundle and point-blowup formulas give
\[
\boxed{
b_2(V^0)=r+1,
\qquad b_3(V^0)=0,
\qquad
I:=\operatorname{im}H^2(V^0,\mathbb Q)|_S
=\pi^*H^2(Y,\mathbb Q),
\quad\dim I=r.
}
\tag{FP7}
\]
Indeed \(\rho(B)=r-\ell\), and the \(\ell\) exceptional restrictions supply all the missing \(\pi^*E_j\). Pullback is injective because \(\pi_*\pi^*=2\). As before,
\[
\boxed{r=10-\frac{R^2}{2}\le20.}
\tag{FP8}
\]
The upper bound follows from \(I\subset\operatorname{NS}(S)_{\mathbb Q}\). All subsequent ordinary boundary blowups and source links are accounted for by their actual normal defects, not absorbed into these initial cap formulas.

Let \(D\) denote the actual effective integral sum of all additional cap centers, with repetitions, and all link defects. Set
\[
D_0=2R_-+2R_+.
\]
Normal matching gives \(D\equiv D_0\). The one-sided residual restriction-rank bound NC7 and the topology formulas therefore give
\[
\boxed{
h^{1,1}+h^{2,1}
\le22-|r_--r_+|+M(D)+G(D),
}
\tag{FP9}
\]
where \(M\) is total coefficient mass and \(G\) is coefficient-weighted normalization genus. This is exactly the previous NC12 argument: the only initial-cap data it uses are (FP6)–(FP8). In particular the previous equal-class \(6200\) theorem extends unchanged to the present zero-or-several-node construction.

## 2. Uniform information contained in the two fixed divisors

The deck involutions are nonsymplectic because their quotients are rational. The fixed-locus theorem says that each \(R_i\) is either two disjoint smooth elliptic curves, or one smooth genus-\(g\) curve and \(q\) disjoint smooth rational curves, with
\[
g\le10,
\qquad g+q\le11.
\]
If all components are rational, write their number as \(s\). Then \(R_i^2=-2s\), so (FP8) gives \(s\le10\). It follows in all cases that
\[
\boxed{
M(R_i)\le11,
\qquad
\sum_{C\subset R_i}\max\{C^2,0\}\le18,
\qquad M(D_0)\le44,
\qquad M(R_i)+G(R_i)\le12.
}
\tag{FP10}
\]
For the last inequality, the one-positive-genus case has \(M+G=1+q+g\le12\), the two-elliptic case has \(M+G=4\), and the all-rational case has \(M+G\le10\). In particular, if the actual correction divisor equals \(D_0\) as a divisor, (FP9) directly gives the stronger bound \(h^{1,1}+h^{2,1}\le70\). This extra equality is not imposed in (FP1)–(FP5); those statements allow every effective integral representative of its class.

A component shared by \(R_-\) and \(R_+\) is disjoint from every other component of their union, since it belongs to both individually disjoint fixed divisors. Every nonzero intersection between distinct components is therefore between a nonshared component of \(R_-\) and a nonshared component of \(R_+\). Their coefficients in \(D_0\) are both two.

If \(P\) is any effective real subdivisor of \(D_0\), coefficient by coefficient, then dropping its nonpositive diagonal terms gives
\[
\boxed{P^2\le288+8J.}
\tag{FP11}
\]
To check the diagonal constant, put \(\epsilon_\pm(C)\in\{0,1\}\) for membership in the two fixed divisors. The coefficient of \(C\) in \(D_0\) is \(m_C=2(\epsilon_-(C)+\epsilon_+(C))\), and
\[
m_C^2\le8(\epsilon_-(C)+\epsilon_+(C)).
\]
Equation (FP10) bounds the sum of its positive diagonal contributions by \(8(18+18)=288\). The off-diagonal contributions are at most \(8J\).

When there are no shared components, the sharper diagonal bound is \(144\). When moreover every component has genus at most one, all diagonal terms are nonpositive and
\[
\boxed{P^2\le8J.}
\tag{FP12}
\]

## 3. A maximal nef subdivisor and its denominators

Here is an elementary form of the effective-divisor decomposition needed below. Let \(D_0=\sum m_jC_j\) be any nonzero effective integral divisor on a smooth projective K3. Consider the compact coefficient polytope
\[
0\le p_j\le m_j,
\qquad
\left(\sum_jp_jC_j\right)C_i\ge0
\quad\text{for every }i.
\tag{FP13}
\]
It is nonempty because it contains zero. Any represented divisor is nef: prime curves outside the displayed support have nonnegative intersection with every \(C_j\). Choose a point maximizing \(\sum_jp_j\), and call its divisor \(P\).

The coordinatewise maximum of two feasible vectors is again feasible. For the test curve \(C_i\), choose the vector supplying the larger \(i\)-th coordinate; every other coordinate only increased and its intersection with \(C_i\) is nonnegative. Hence the maximizer is unique and dominates every feasible vector coordinatewise.

Set \(N=D_0-P\). If a component \(C_i\) of \(N\) had \(PC_i>0\), adding a sufficiently small positive multiple of it to \(P\) would preserve all the inequalities, contradicting maximality. If \(C_i^2\ge0\), the same addition is possible even with \(PC_i=0\). Therefore
\[
\boxed{
0\le P,N\le D_0,
\qquad P\text{ nef},
\qquad PN=0,
\qquad C_i^2=-2\text{ for every component of }N.
}
\tag{FP14}
\]
These last components are smooth rational curves by adjunction.

Their intersection matrix is negative definite. Otherwise a connected block has nonnegative largest eigenvalue. Its off-diagonal entries are nonnegative, so the Perron eigenvector can be chosen strictly positive on that block: this follows by adding a sufficiently large scalar matrix and applying the elementary Perron theorem for a connected nonnegative symmetric matrix. The associated positive divisor \(T\) has nonnegative intersection with every curve in that block, and with every support curve outside it. Since all the coefficients of \(N\) on the block are positive, \(P+\varepsilon T\le D_0\) for small \(\varepsilon>0\). This is another larger nef subdivisor, a contradiction.

Thus the negative matrix is a finite ADE matrix of rank at most \(19\). On its support write \(\mathsf C=-(C_iC_j)\). Orthogonality determines the coefficients of \(N\):
\[
\mathsf C\,\mathbf n=-(D_0C_i)_i.
\tag{FP15}
\]
The right side is integral. Hence \(P,N\) are rational divisors. If the support is empty take \(q=1\); otherwise \(q=\det\mathsf C\) clears the denominators. The elementary ADE determinant formulas are
\[
\det A_r=r+1,\quad
\det D_r=4,\quad
\det E_6=3,\quad
\det E_7=2,\quad
\det E_8=1.
\]
Each is at most \(2^r\). Multiplying over the blocks gives
\[
\boxed{1\le q\le2^{19},\qquad qP\text{ integral}.}
\tag{FP16}
\]
The formulas follow from leaf elimination in the standard Cartan matrices; they do not require enumerating possible divisors or K3 surfaces.

The decomposition has three cases. If \(P=0\), then \(D_0\) has negative-definite support. If \(P\ne0\) and \(P^2=0\), then an integral multiple of \(P\) lies on the primitive nef fiber ray, and \(PD_0=0\) makes the whole support vertical. If \(P^2>0\), \(H=qP\) is integral nef-big and can be used as a test class. These three cases exhaust the construction.

## 4. A reference-divisor norm bound

Let \(H\) be any integral nef-big class on a projective K3, \(d=H^2\ge2\). Let \(Q_1,\ldots,Q_s\) be all its null prime curves, and set
\[
\mathsf C=-(Q_iQ_j),
\qquad
K=\mathbf1^{\mathsf t}\mathsf C^{-1}\mathbf1\le3230.
\]
This is the rank-19 inverse-Cartan bound of NC16. Empty null support means \(K=0\). Write the fixed reference divisor as
\[
D_0=D_{0,\mathrm{out}}+\sum_j\nu_jQ_j,
\qquad K_0=\sum_j\nu_j,
\qquad B=HD_0.
\tag{FP17}
\]
The reference need not have nef positive-degree part, and no assumption is made on the signs of \(D_0Q_j\).

For every effective integral \(D\equiv D_0\),
\[
\boxed{
\begin{aligned}
M(D)&\le K_0+B+\sqrt{K(1/d+2)}\,B,\\
G(D)&\le B+\frac{B^2}{2d},\\
M(D)+G(D)&\le K_0+92B+\frac{B^2}{2d}.
\end{aligned}}
\tag{FP18}
\]
The last line uses \(K(1/d+2)\le8075<90^2\).

To prove it, write
\[
D=\sum_\alpha t_\alpha\Gamma_\alpha+\sum_jv_jQ_j,
\qquad c_\alpha=H\Gamma_\alpha\in\mathbb Z_{\ge1},
\qquad\sum_\alpha t_\alpha c_\alpha=B.
\]
Every outside prime has a nonnegative contact vector \(b_\alpha=(\Gamma_\alpha Q_j)_j\); put \(a_\alpha=\mathsf C^{-1}b_\alpha\ge0\). Intersecting the numerical equivalence with all null curves yields
\[
\boxed{
v=\nu+\sum_\alpha t_\alpha a_\alpha
-\mathsf C^{-1}(D_{0,\mathrm{out}}Q_j)_j
\le\nu+\sum_\alpha t_\alpha a_\alpha.
}
\tag{FP19}
\]
The discarded vector is nonnegative. Keeping the original null coefficients in \(\nu\) avoids paying an inverse-Cartan bound for the reference divisor itself.

As in NC21, orthogonal projection to \(H\) and the null-root lattice, Hodge index and \(\Gamma_\alpha^2\ge-2\) give
\[
a_\alpha^{\mathsf t}\mathsf C a_\alpha
\le c_\alpha^2/d+2.
\]
Thus
\[
\mathbf1^{\mathsf t}(v-\nu)
\le\sqrt K\sum_\alpha t_\alpha\sqrt{c_\alpha^2/d+2}
\le\sqrt{K(1/d+2)}\,B.
\tag{FP20}
\]
Outside mass is at most \(B\). The roots have genus zero, while
\[
g(\widetilde\Gamma_\alpha)
\le1+\frac{c_\alpha^2}{2d}.
\]
Since \(D\) is integral, \(t_\alpha\ge1\), so each occurring \(c_\alpha\le B\) and \(\sum t_\alpha c_\alpha^2\le B^2\). This proves every line of (FP18), including the case \(B=0\).

## 5. Reduction to the mixed intersection without a group hypothesis

Apply the decomposition of Section 3 to \(D_0=2R_-+2R_+\).

If \(P=0\), negative-support uniqueness gives \(D=D_0\). In fact all ramification components are then rational, so \(M(D_0)\le40\) and (FP9) gives \(h^{1,1}+h^{2,1}\le62\).

Suppose \(P\ne0\) and \(P^2=0\). Let \(F\) be the primitive nef integral class on its ray. Since \(FD_0=0\), the integral fiber theorem applies to the full linear system of \(D_0\). Write its fixed part as \(Z\), its mobile fiber number as \(M\), and \(K_0=M(Z)\). Applying its decomposition to \(D_0\) itself shows
\[
K_0+M\le M(D_0)\le44.
\]
Its joint mass/genus estimate therefore gives
\[
M(D)+33G(D)\le K_0+34M
\le34M(D_0)\le1496,
\]
and hence
\[
\boxed{h^{1,1}+h^{2,1}\le1518.}
\tag{FP21}
\]
This deliberately coarse estimate only uses the integral fiber theorem, so does not depend on any additional classification of the two deck actions on that pencil.

Finally suppose \(p=P^2>0\), and use \(H=qP\) from (FP16). Orthogonality gives
\[
HD_0=qp,
\qquad H^2=q^2p,
\qquad \frac{(HD_0)^2}{2H^2}=\frac p2.
\tag{FP22}
\]
The null reference mass is at most \(44\). Equations (FP9), (FP11) and (FP18) imply
\[
\begin{aligned}
h^{1,1}+h^{2,1}
&\le66+92qp+\frac p2\\
&\le66+\left(92\cdot2^{19}+\frac12\right)(288+8J).
\end{aligned}
\tag{FP23}
\]
The right side also exceeds the two preceding uniform bounds. This proves (FP5) in all cases, including shared components and unequal ramification genera.

## 6. A finite symplectic product bounds the actual mixed intersection

Assume \(\sigma_-\ne\sigma_+\) and \(\tau=\sigma_-\sigma_+\) has finite order. The group generated by the involutions is finite dihedral, since \(\sigma_-\tau\sigma_-=\tau^{-1}\). The product is nonidentity and symplectic.

Mukai's fixed-point formula states that its order \(n\) is between two and eight and
\[
\#\operatorname{Fix}(\tau)
=\frac{24}{n\prod_{p\mid n}(1+1/p)}\le8.
\tag{FP24}
\]
In particular its fixed locus is finite. A shared ramification component would be fixed pointwise by \(\tau\), so none exists.

Every point of \(R_-\cap R_+\) is fixed by the whole generated group. A finite holomorphic group action at a fixed point is simultaneously linearizable: averaging local coordinates against the inverse tangent representation gives an equivariant coordinate map with derivative the identity. Average also a Hermitian metric on the tangent space. Each deck involution is then an orthogonal reflection with eigenvalues \(1,-1\), and its \(1\)-eigenline is the tangent line of its fixed curve.

If these lines were equal for the two involutions, their orthogonal reflections would be equal. The product would have identity derivative, hence would be locally the identity by the finite-group linearization, and then globally the identity. This contradicts \(\sigma_-\ne\sigma_+\). The fixed curves are therefore transverse. Each intersection has multiplicity one and is a fixed point of \(\tau\), proving (FP3). Here \(J=R_-R_+\).

This argument controls the actual intersection multiplicities. Merely counting the support of the common fixed locus, without transversality, would not establish the required bound.

## 7. The absolute constant

Continue with distinct involutions and \(J\le8\). Let \(H_{\mathrm{pos}}\) denote the sum of all positive-genus components of the two ramification divisors, each included once. In this section it is a surface test divisor, not an endpoint polarization. Each such component is nef, since it is irreducible with nonnegative self-intersection. Thus \(H_{\mathrm{pos}}\) is integral nef.

If \(H_{\mathrm{pos}}^2>0\), use it directly in (FP18). By the fixed-locus bounds and the mixed intersection estimate,
\[
H_{\mathrm{pos}}D_0
=2H_{\mathrm{pos}}(R_-+R_+)
\le2(36+2J)\le104.
\tag{FP25}
\]
The inequality counts a positive-genus/positive-genus mixed contact twice and every other mixed contact at most once. Its self-intersection is an even positive integer, hence at least two; the null reference mass is at most \(44\). Therefore
\[
\boxed{
h^{1,1}+h^{2,1}
\le66+92\cdot104+\frac{104^2}{4}
=12\,338<12\,500.
}
\tag{FP26}
\]

If \(H_{\mathrm{pos}}^2=0\), including \(H_{\mathrm{pos}}=0\), no ramification component can have genus at least two: its positive self-intersection would make the nef sum have positive square. Thus all diagonal terms in the support of \(D_0\) are nonpositive. For its maximal nef subdivisor,
\[
P^2\le8J\le64.
\tag{FP27}
\]
The cases \(P=0\) and \(P^2=0\) are already bounded by Section 5. Suppose \(P^2>0\).

We can improve the denominator in (FP16). Every connected block of the negative part consists of rational ramification components. Such a negative-definite block is a finite ADE tree; its edges each contribute one to \(J\). A block with \(r\) vertices has \(r-1\) such edges, so \(r\le9\). Its determinant is therefore among the positive integers at most ten. Equations (FP15) show that the common multiple
\[
\boxed{q_*=\operatorname{lcm}(1,\ldots,10)=2520}
\tag{FP28}
\]
clears the coefficients of every block simultaneously. This is a common multiple, not an assertion that the determinant of the full disconnected negative matrix is at most ten. Isolated vertices are also covered.

Use \(H=q_*P\) in (FP18) and (FP22). Then
\[
HD_0\le2520\cdot64=161\,280,
\qquad
\frac{(HD_0)^2}{2H^2}=\frac{P^2}{2}\le32.
\]
It follows that
\[
\boxed{
h^{1,1}+h^{2,1}
\le66+92\cdot161\,280+32
=14\,837\,858<15\,000\,000.
}
\tag{FP29}
\]
All substitutions are analytic bounds for entire classes of divisors; no sampled configurations are involved.

If the involutions coincide, their actual ramification divisors agree, and the previous equal-class \(6200\) theorem applies via (FP6)–(FP9). This also lies below (FP2), completing the finite-product theorem.

## 8. Remaining boundary

The new estimate controls every effective integral representative of the normal sum, including representatives with new components. It therefore does not assume that actual corrections remain on the ramification support. The finite-product hypothesis bounds the mixed intersection directly, while the general estimate identifies the mixed intersection as the remaining unbounded numerical input for this canonical-cap class.

The proof does not establish finite order for an arbitrary pair of transported quotient involutions, does not realize arbitrary effective representatives as geometric defects, and does not construct a common polarization or a smoothing. General initial caps need not have (FP6)–(FP8). The unrestricted strict Calabi–Yau threefold problem still needs a universal geometric reduction or a separate absolute invariant bound.
