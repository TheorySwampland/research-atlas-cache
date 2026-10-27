# Four-coefficient socle as a symplectic bundle kernel

Date: 2026-10-27. Source snapshot: `6a5d7c246b392972ddbc4c51fea1fe70cc464d35`.

Status: the bundle presentation, section identification, rank and first Chern class formulas, and negative-slope inequality are proved below, conditional only on the inherited generic top coefficient injection. A final stability criterion is conditional: full target rank without a divisorial rank defect and slope-semistability of its actual kernel have not been proved. This note proves neither the four-coefficient level statement nor RC. No finite exterior instance, enumeration, or numerical rank certificate was used.

## Setup

Let
\[
q=2s+3\ge7,\qquad M=6s+4,\qquad t=4s+1,
\]
let \(U\) be symplectic of dimension \(M\), and put
\[
E=\Lambda U,\qquad D=L^s,\qquad F=E/(D),\qquad
I=(a,b,c,d)F,\qquad R=F/I,
\]
where the coefficient degrees are \(2s+1,2s+2,2s+2,2s+3\).

Use the nonempty coefficient open on which
\[
\mu:F_{2s}\oplus E_{2s-1}^{\oplus2}\oplus E_{2s-2}
\longrightarrow F_t
\]
is injective. This is the inherited one-deletion top injection in the source's [joint strong-symbol theorem](https://github.com/ACACIA0047/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/20261027-joint-strong-symbol-socle.md), also recorded in its [four-coefficient Euler note](https://github.com/ACACIA0047/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/20261027-four-coefficient-euler-obstruction.md). Multiplication is written on the right when identifying graded left \(E\)-modules; equivalently, fixed signs can be inserted into the displayed left-multiplication convention.

The lower-degree descent of \(\mu\) identifies the coefficient ideal with four truncated cyclic modules having common top \(t\):
\[
I\simeq
\left(E/(D,E_{\ge2s+1})\right)(-2s-1)
\oplus\left(E/E_{\ge2s}\right)(-2s-2)^{\oplus2}
\oplus\left(E/E_{\ge2s-1}\right)(-2s-3).
\tag{1}
\]
In particular,
\[
I_t=F_{2s}\oplus E_{2s-1}^{\oplus2}\oplus E_{2s-2}
\]
under the coefficient map, not merely abstractly as vector spaces.

The companion [two-layer argument](two-layer-reduction.md) uses (1) to remove every socle degree below \(t-1\). Thus the one remaining levelness question is exactly
\[
\operatorname{Soc}(R)_{t-1}=0.
\tag{2}
\]

## Projective bundle presentation

Let \(P=\mathbb P(U)\) parameterize lines, and use
\[
0\longrightarrow\mathcal O_P(-1)
\longrightarrow U\otimes\mathcal O_P
\longrightarrow\mathcal Q\longrightarrow0.
\tag{3}
\]
The fixed \(D\) gives a section \(\overline D\) of \(\Lambda^{2s}\mathcal Q\).

Define
\[
\mathcal X=
\left(\Lambda^{2s}\mathcal Q/\mathcal O_P\,\overline D\right)
\oplus\left(\Lambda^{2s-1}\mathcal Q\right)^{\oplus2}
\oplus\Lambda^{2s-2}\mathcal Q
\tag{4}
\]
and
\[
\mathcal T=
\operatorname{coker}\!\left[
\Lambda^{2s+1}\mathcal Q
\xrightarrow{\ \overline D\wedge-\ }
\Lambda^{4s+1}\mathcal Q
\right].
\tag{5}
\]

Both sheaves are vector bundles. The first assertion follows because \(\overline D\) is nonzero at every line. For the second, fix a nonzero \(e\in U\), choose a symplectic partner \(f\), and write \(U=V\oplus\langle e,f\rangle\). In \(U/\langle e\rangle=V\oplus\langle f\rangle\), the form is \(L_V^s\), with \(\dim V=6s+2\). Its two source components are
\[
\Lambda^{2s+1}V,\qquad f\Lambda^{2s}V.
\]
The first is mapped isomorphically onto \(\Lambda^{4s+1}V\) by central Lefschetz, and the second injects into \(f\Lambda^{4s}V\). Thus the map in (5) is fiberwise injective.

The actual four coefficient forms induce a morphism
\[
\sigma_{a,b,c,d}:\mathcal X\longrightarrow\mathcal T.
\tag{6}
\]
It is obtained by multiplication by their images in \(\Lambda\mathcal Q\), followed by the \(D\)-quotient. In the first summand the class \(\overline D\) maps to zero, so (6) is well defined. Its coefficients remain the same four exterior forms at every projective point; this is a specific family of bundle maps, not an independently chosen matrix in each fiber.

Set
\[
\mathcal K=\ker\sigma_{a,b,c,d}.
\tag{7}
\]
This coherent sheaf is torsion-free, since it is a subsheaf of \(\mathcal X\). No assertion of local freeness, expected rank, or semistability is needed for the next theorem.

## Exact socle identification

**Theorem.** On the inherited top-injection open,
\[
\boxed{\operatorname{Soc}(R)_{t-1}
\cong H^0\!\left(P,\mathcal K(1)\right).}
\tag{8}
\]

Let \(S=\operatorname{Sym}(U^*)\), and let \(v\in S_1\otimes U\) be the universal vector. For a graded module \(A\), write
\[
C_1(A)_t=
\frac{S_1\otimes A_t}{vA_{t-1}}.
\]
Since \(F\) has no penultimate socle, the short exact sequence
\(0\to I\to F\to R\to0\) gives the elementary identification
\[
\operatorname{Soc}(R)_{t-1}
\cong
\ker\!\left[C_1(I)_t\longrightarrow C_1(F)_t\right].
\tag{9}
\]
Explicitly, a socle representative \(r\in F_{t-1}\) has \(vr\in S_1\otimes I_t\); changing \(r\) by an element of \(I_{t-1}\) changes \(vr\) by \(vI_{t-1}\). Conversely, a vector in the kernel of (9) has a representative \(vr\), and the absence of penultimate socle in \(F\) supplies uniqueness before the \(I\)-quotient.

The standard exterior quotient sequence from (3), twisted by \(\mathcal O(1)\), yields
\[
H^0\!\left(\Lambda^r\mathcal Q(1)\right)
\cong
\frac{U^*\otimes\Lambda^rU}{v\Lambda^{r-1}U}.
\tag{10}
\]
Moreover \(H^1(\Lambda^r\mathcal Q(1))=0\) in every degree used here. These facts follow directly from the exterior Euler resolution: its line-bundle terms have twists between \(1-r\) and \(1\), and \(r\le4s+1<\dim P=6s+3\), so no intervening or top cohomology survives.

Applying (10) to (4), including the quotient by \(\mathcal O\,\overline D\), gives
\[
H^0(\mathcal X(1))=C_1(I)_t.
\tag{11}
\]
Applying (10) to the exact sequence (5) gives
\[
H^0(\mathcal T(1))=C_1(F)_t.
\tag{12}
\]
The higher-cohomology vanishing just noted ensures that these identifications are quotient identifications, not only maps into global sections. They intertwine (6) with the map in (9). Left exactness of global sections applied to (7) proves (8).

Thus positive rank of a fiber kernel does not decide levelness. The missing statement is the absence of global sections after exactly one twist.

## Symplectic target

The target in (5) has an intrinsic description. Let
\[
\mathcal N=\mathcal O(-1)^\perp/\mathcal O(-1)
\]
be the symplectic quotient bundle of rank \(M-2=6s+2\). The quotient of \(\mathcal Q\) by \(\mathcal N\) is \(\mathcal O(1)\). Central Lefschetz removes the component entirely in \(\mathcal N\), while the component with the remaining quotient line gives
\[
\boxed{\mathcal T\simeq
\mathcal O(1)\otimes P^{2s+2}(\mathcal N).}
\tag{13}
\]
Here \(P^{2s+2}\) means primitive exterior power with respect to the induced symplectic form. In removing \(L^{s-1}\), no nontrivial line-bundle twist is added because the symplectic form of \(\mathcal N\) is globally defined.

Equation (13) is consistent with the Chern-class calculation below. Homogeneity and irreducibility of this target do not imply semistability of the coefficient-dependent kernel (7).

## Rank and first Chern class

Let \(H=c_1(\mathcal O(1))\), and put
\[
\begin{aligned}
A&=\binom{M+1}{2s}-1,\\
B&=\binom{M-2}{2s+2}-\binom{M-2}{2s},\\
C&=\binom M{2s-1}.
\end{aligned}
\tag{14}
\]
Then
\[
\boxed{
\operatorname{rank}\mathcal X=A,\quad
c_1(\mathcal X)=CH,\quad
\operatorname{rank}\mathcal T=B,\quad
c_1(\mathcal T)=BH.}
\tag{15}
\]
Indeed, for a rank-\((M-1)\) quotient bundle with first Chern class \(H\),
\[
\operatorname{rank}\Lambda^r\mathcal Q=\binom{M-1}{r},
\qquad
c_1(\Lambda^r\mathcal Q)=\binom{M-2}{r-1}H.
\]
Pascal's identity applied to (4) gives \(A,C\); subtraction in (5) gives \(B\) both as rank and as first-Chern coefficient.

In particular,
\[
A-B=\chi(R)>0,
\tag{16}
\]
with the Euler characteristic from the source note. Thus (6) has a positive-dimensional kernel at every projective point, even if it has full target rank everywhere.

If (6) is generically surjective and its cokernel is supported in codimension at least two, then
\[
\operatorname{rank}\mathcal K=A-B,\qquad
c_1(\mathcal K)=(C-B)H.
\tag{17}
\]
The codimension condition matters. A divisorial cokernel contributes to the first Chern class of the kernel and cannot be silently discarded.

## Strict negative slope after one twist

Under (17),
\[
\mu_H(\mathcal K(1))
=\frac{C+A-2B}{A-B}.
\tag{18}
\]
The numerator is strictly negative uniformly.

To see this by a closed calculation, write \(k=2s\ge4\) and
\(Z=\binom{3k+2}{k}\). The binomial ratios give
\[
B=\frac{3k}{k+2}Z,
\]
\[
A=\frac{(3k+5)(3k+4)(3k+3)}
{(2k+5)(2k+4)(2k+3)}Z-1,
\]
and
\[
C=\frac{k(3k+4)(3k+3)}
{(2k+5)(2k+4)(2k+3)}Z.
\]
Consequently,
\[
\boxed{
C+A-2B
=-\frac{3(4k^3+21k^2+9k-20)}
{2(k+2)(2k+5)(2k+3)}Z-1<0.}
\tag{19}
\]
The polynomial \(4k^3+21k^2+9k-20\) is positive for all \(k\ge1\).

**Conditional criterion.** If the actual morphism (6) is surjective outside a codimension-at-least-two locus and \(\mathcal K\) is slope-semistable with respect to \(\mathcal O(1)\), then \(R\) is level of top degree \(t\).

Indeed, (19) makes the semistable torsion-free sheaf \(\mathcal K(1)\) have negative slope. A nonzero section would give, after saturation, a rank-one subsheaf of nonnegative slope, contradicting semistability. Hence \(H^0(\mathcal K(1))=0\), and (8) removes the penultimate socle. The two-layer theorem removes all lower socle degrees.

The same conclusion follows from the weaker numerical condition
\(\mu_{\max}(\mathcal K)<-1\), with no semistability assumption. Neither condition has been established here.

## Remaining mathematical burden

The presentation (6) supplies a concrete geometric route to the sufficient levelness theorem. It does not establish the two needed inputs:

1. Full target rank of the actual coefficient map in codimension one.
2. A maximal-slope bound, or semistability, for its actual kernel.

Neither generic matrix behavior nor stability of an unrelated Steiner bundle supplies these assertions. The eight restricted coefficient slots at a fixed vector arise from the same four global forms, and that constraint must be retained in a proof. Positive fiber rank is expected and is already forced by (16); it is compatible with the desired absence of \(H^0(\mathcal K(1))\).

If those inputs are proved, the source's [primitive separation theorem](https://github.com/ACACIA0047/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/20261027-primitive-separation-and-contraction-exclusion.md) and exact fixed-vector normal test then give the conditional actual residual detection described in its [final Euler continuation](https://github.com/ACACIA0047/syk-r-concentration/blob/6a5d7c246b392972ddbc4c51fea1fe70cc464d35/research/syk-r-charge-concentration-2/work/continuation-20261027-euler.md). This note does not remove the separate global RC obstruction.

