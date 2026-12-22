# Conditional low-Chern specialization of the full-cone cutoff

Date: 2026-10-30 UTC. Seventh-continuation review note, based on own commit 08e391ee27eafd8b429f3419099c33a79a4f1fee. This is an exact numerical specialization of a pinned internal theorem, not a new proof of its orbifold Harder--Narasimhan argument. That theorem and the full-cone comparison retain their pending independent mathematical review status.

## 1. Input package and the conditional conclusion

Let \(f:X\to Y\) be a projective crepant resolution from a smooth strict projective complex Calabi--Yau threefold to a normal canonical local complete intersection threefold. Let \(A\) be ample Cartier, \(H=f^*A\), and write
\[
V=A^3=H^3,\qquad c=c_2(X)H,\qquad x=V^{1/4},\qquad
R=\bigoplus_{j\ge0}H^0(Y,jA).
\]
Here \(Y\) denotes the full CY ample model of \(H\), not the generally different normalized first image studied in the adjacent first-image notes. The ring is the **full CY section ring**. Assume the two actual-minimum numerical inputs
\[
0\le c<48x^3-36,
\tag{1.1}
\]
and
\[
A^2D\ge\delta:=\frac{2V+c-36}{12}>0
\quad\text{for every prime Weil divisor }D\subset Y.
\tag{1.2}
\]
In the established actual minimum-selector setting, (1.2) is the previously proved positive prime-degree floor \(\delta=h^0(X,H)-3\). The floor itself has no additional Chern ceiling or volume threshold beyond its stated nef minimum-selector and nonfibred hypotheses; positivity of \(\delta\) holds in the present range. The conditions \(V\ge137\), \(0\le c\le2V+24\) belong to the later weight-seven numerical application in that historical note. They are also automatic here: for \(x\ge136\),
\[
2V+24-(48x^3-36)=2x^3(x-24)+60>0.
\]
Strict transforms of prime Weil divisors on \(Y\) are prime Cartier divisors on the smooth \(X\), and projection gives \(A^2D=H^2D_X\). The floor therefore applies to all the required Weil divisors; one must not restrict it only to Cartier primes on \(Y\).

The additional historical full-cone input is
\[
c<m\delta-\frac{\delta^2}{V}
\quad\Longrightarrow\quad
\operatorname{Ext}^1_Y(\Omega_Y^1,\mathcal O_Y(-mA))=0
\qquad(m\in\mathbf Z_{\ge1}).
\tag{1.3}
\]
Together with its cotangent-complex comparison, this yields the exact conditional cutoffs
\[
\boxed{x\ge136\quad\Longrightarrow\quad T_R^1(-m)=0\quad(m\ge2),}
\tag{1.4}
\]
and
\[
\boxed{x\ge327\quad\Longrightarrow\quad T_R^1(-m)=0\quad(m\ge1).}
\tag{1.5}
\]
These are convenient sufficient thresholds, not asserted optimal thresholds. They use neither a finite degree-one base, curvilinear local ideals, nor the all-Chern Du Val/free-double theorem.

In the current residual at \(V\ge168^4\), the existing small-model package already supplies the displayed projective crepant model with isolated terminal Gorenstein threefold singularities, hence local complete intersection singularities. Consequently (1.4) applies throughout that current residual **if the additional full-cone criterion and comparison are adopted**. The number 136 is the numerical threshold for (1.3); it is not a new theorem constructing the required small ample model for every \(136^4\le V<168^4\).

## 2. Why ordinary cotangent Ext gives the whole cone group here

The pinned full-cone bridge gives
\[
T_R^1(k)\simeq\operatorname{Ext}^1_Y(L_{Y/\mathbf C},A^k)
\quad(k\in\mathbf Z).
\tag{2.1}
\]
Its whole-cone comparison uses the strict-CY vanishings and depth four of the full section ring; it does not need the semismall/source-injection part of the same note. In particular no genus restriction on exceptional-divisor resolutions enters (2.1).

For the normal lci \(Y\) here, \(L_{Y/\mathbf C}\) is quasi-isomorphic to its ordinary cotangent sheaf. Indeed, locally embed \(Y\) regularly into a smooth scheme \(P\). The lci cotangent complex is
\[
[I/I^2\longrightarrow\Omega_P^1|_Y]
\]
in degrees \(-1,0\), with \(I/I^2\) locally free. The conormal map is injective at the generic point, since \(Y\) is generically smooth over \(\mathbf C\). Its kernel is therefore torsion in a locally free sheaf over the integral normal scheme, and is zero. Its only cohomology is \(\Omega_Y^1\) in degree zero. This proves
\[
\operatorname{Ext}^1_Y(L_{Y/\mathbf C},A^{-m})
=\operatorname{Ext}^1_Y(\Omega_Y^1,A^{-m}).
\tag{2.2}
\]
Here \(\Omega_Y^1\) need not be locally free or reflexive. The assertion is about derived Ext, and does not replace it by \(H^1(Y,T_Y\otimes A^{-m})\). It includes locally nontrivial deformation directions at the singularities. The local two-term description follows from the Stacks Project, Section 92.14, Proposition 92.14.4: https://stacks.math.columbia.edu/tag/08SH .

## 3. Exact monotonicity reduction

For a fixed \(V=x^4\), regard \(c\) as a real variable and set
\[
\delta(c)=\frac{2x^4+c-36}{12},\qquad
F_m(c)=m\delta(c)-\frac{\delta(c)^2}{x^4}-c.
\]
For \(m=1,2\),
\[
\frac{\partial F_m}{\partial c}
=\frac m{12}-\frac{\delta(c)}{6x^4}-1<0
\tag{3.1}
\]
where \(\delta(c)>0\). Throughout \(x\ge136\) and \(c\ge0\), positivity is automatic. Thus the worst value allowed by (1.1) is its upper endpoint
\[
c_*=48x^3-36,\qquad
\delta_*:=\delta(c_*)=\frac{x^4}{6}+4x^3-6.
\]
The strict feedback gives \(F_m(c)>F_m(c_*)\). Direct expansion, without asymptotic truncation, gives
\[
\boxed{
F_m(c_*)=
\frac{6m-1}{36}x^4+
\left(4m-\frac{148}{3}\right)x^3-
16x^2+(38-6m)+\frac{48}{x}-\frac{36}{x^4}.
}
\tag{3.2}
\]
Once \(F_{m_0}(c)>0\) is known, every \(m\ge m_0\) follows because
\[
F_m(c)=F_{m_0}(c)+(m-m_0)\delta(c)
\tag{3.3}
\]
and \(\delta(c)>0\). No monotonicity in \(c\) is needed for the larger values of \(m\).

## 4. Universal positive-polynomial certificates

For \(m=2\), formula (3.2) is
\[
F_2(c_*)=
\frac{x^2}{36}(11x^2-1488x-576)
+26+\frac{48}{x}-\frac{36}{x^4}.
\tag{4.1}
\]
Put \(x=136+t\), with arbitrary real \(t\ge0\). The parenthesized polynomial becomes exactly
\[
11(136+t)^2-1488(136+t)-576
=\boxed{11t^2+1504t+512}>0.
\tag{4.2}
\]
The remaining term is also strictly positive for every \(x\ge1\), since
\[
26+\frac{48}{x}-\frac{36}{x^4}
=26+\frac{48x^3-36}{x^4}>0.
\tag{4.3}
\]
Equations (3.1)--(4.3) prove \(F_2(c)>0\) throughout the full real range \(x\ge136\); (3.3) proves (1.4).

For \(m=1\), formula (3.2) becomes
\[
F_1(c_*)=
\frac{x^2}{36}(5x^2-1632x-576)
+32+\frac{48}{x}-\frac{36}{x^4}.
\tag{4.4}
\]
Put \(x=327+t\), with arbitrary real \(t\ge0\). Now
\[
5(327+t)^2-1632(327+t)-576
=\boxed{5t^2+1638t+405}>0,
\tag{4.5}
\]
and
\[
32+\frac{48}{x}-\frac{36}{x^4}
=32+\frac{48x^3-36}{x^4}>0\qquad(x\ge1).
\tag{4.6}
\]
This proves \(F_1(c)>0\) for every real \(x\ge327\), hence (1.5). These are exact algebraic certificates for entire ranges, rather than finite numerical samples or evidence of geometric realizability.

## 5. Comparison and the remaining gap

The new fixed-quadric-hull/RNC exclusion in [atomic-quadric-hull.md](atomic-quadric-hull.md) is independent of (1.3). It needs smoothness, \(H^1(\mathcal O_X)=0\), completeness and birationality of the original moving system, section atomicity, and its explicit degree thresholds. The subsequent finite-curvilinear detector route gives \(\ker c_3=0\) without the orbifold HN input. It remains useful as a geometric source-prime obstruction with different dependencies.

With the larger package adopted here, the current \(x\ge168\) residual already has the stronger \(T_R^1(-3)=0\). The new detector route must therefore not be described as establishing a vanishing unavailable from all the historical inputs. Its independent geometric mechanism is the new result; (1.4)--(1.5) merely record a previously unstated consequence of the existing conditional criterion and current feedback.

Neither negative-weight tangent vanishing nor the absence of a graded extension supplies an upper bound for \(V\). Weight zero is not addressed. A volume contradiction would require an independent theorem forcing the relevant extension or producing a complete integral big movable competitor on the actual CY source. No such theorem is proved here. In particular nothing in this calculation forces the finite-base defect \(\Delta\) to vanish, bounds the old source-recovery MMP threshold \(\tau\), or establishes global Hodge/birational boundedness or deformation finiteness of all smooth models.

## 6. Exact pinned sources and status

All historical paths below are in TheorySwampland/calabi-yau-threefold at commit **535f63be490220aa2c32d32dcb444323f30d7892**, and were read in full in this continuation:

- `research/calabi-yau-threefold-hodge-bounds/work/cdv-full-cone-negative-tangent-vanishing.md`, blob **4a48adedcf19f915277866862b6ea80a51b4d306**. The criterion (1.3) and the existence of a bounded-degree effective Weil determinant are internal orbifold HN arguments, explicitly pending independent mathematical review. The primary Guenancia and GKPT results cited there do not by themselves state this full-cone theorem.
- `research/calabi-yau-threefold-hodge-bounds/work/semismall-cone-tangent-source-injection.md`, blob **f9bb402ef98847de49f720a4951ed559a82e7894**. Its full-cone cotangent-complex identification is the additional bridge used in (2.1), also pending independent review. The distinct semismall source-injection theorem in the same file is not required here.
- `research/calabi-yau-threefold-hodge-bounds/work/minimum-selector-positive-prime-degree.md`, blob **897bfea6f591760cd7445101321ae56afafeed81**. Supplies the actual positive prime-degree floor, under its stated selector hypotheses.
- Current own attempt `work/assumption-audit.md` and `work/dense-even-hodge-control.md` at own commit **08e391ee27eafd8b429f3419099c33a79a4f1fee**. Supply the precise scope of the low-Chern feedback and the existing small ample model for \(V\ge168^4\), retaining all their historical dependencies.

Primary input opened directly for the elementary lci bridge check: Stacks Project, Section 92.14, Proposition 92.14.4, https://stacks.math.columbia.edu/tag/08SH . Its two-term perfect cotangent-complex statement is supplemented above by the explicit generic-injectivity argument; it is not used as a citation for the internal orbifold vanishing theorem.
