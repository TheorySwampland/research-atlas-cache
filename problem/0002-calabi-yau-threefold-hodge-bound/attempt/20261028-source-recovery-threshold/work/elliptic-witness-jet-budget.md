# Elliptic witnesses force all-order source jets and restrict residual lc boundaries

Date: 2026-10-30 UTC (2026-10-29 America/Los_Angeles). Tenth continuation after own commit `0a0d7f1ac5a367f9f1e647d6b3961bd53126953d`. The main deductions have been cross-checked internally; external independent mathematical review remains pending. This note retains the actual minimum selector and distinguishes a smooth elliptic witness from a rational or singular genus-one witness. It obtains an all-order source containment, a quadratic high-jet cost in one explicit subbranch, and necessary normal-bundle conditions for a residual log-canonical boundary. It does not bound the minimum volume.

## 1. Actual setup and the historical witness input

Use the smooth strict projective CY threefold and actual integral nef-big selector
\[
V=H^3,\qquad r=h^0(X,H),\qquad
I=\mathfrak b_{|H|},\qquad B_0=V(I),\qquad
\Delta=\ell(B_0)>0,
\]
with finite curvilinear complete base and actual section atomicity
\[
h^0(X,H-D)\le1\qquad(D>0\text{ effective}).
\tag{1.1}
\]
Keep the notation
\[
W_j=H^0(X,H\otimes I^{j+1})\quad(j\ge0),\qquad W_0=H^0(X,H).
\tag{1.2}
\]
The existing finite-curvilinear branch and its point principalization retain their free-double/internal Du Val dependencies. The normal-bundle and jet lemmas below, once the stated smooth curve is supplied, need only the hypotheses explicitly displayed.

There is a stronger historical source-curve existence result than the general high-jet Nadel construction. At the reference pin `535f63be490220aa2c32d32dcb444323f30d7892`, *minimum-selector-base-line-criterion.md* proves, for \(V\ge730\) and \(r\ge228\), that every complete base point on the full ample model lies on an integral degree-one curve. The sufficient threshold \(V\ge1368\) uses \(r\ge V/6\). Its primary input is Ein--Lazarsfeld, *Global generation of pluricanonical and adjoint linear series on smooth projective threefolds*, Theorem 3.2(I), [original paper, printed pp. 888--889](https://www.math.stonybrook.edu/robert.lazarsfeld/Reprints/Ein.Laz.PALS.pdf#page=14). This existence theorem is reused, not claimed as new here.

In the current finite-base branch the ample-model map is an isomorphism near every base point. Taking the strict transform of a historical witness gives an integral source curve \(C_p\) with
\[
HC_p=1,\quad p\in(C_p)_{\rm sm},\quad
H|_{C_p}\simeq\mathcal O_{C_p}(p),\quad
I\mathcal O_{C_p}=\mathcal I_{p/C_p},\quad p_a(C_p)\le1.
\tag{1.3}
\]
The same degree-one restriction argument can be made directly on the source. A nonzero restricted section has a Cartier zero divisor of degree one containing \(p\); this is exactly the reduced smooth point \(p\). Every other actual restricted section is proportional to it. In particular the actual restriction rank is one, and the source curve is a positive small first-image fiber component by *small-fiber-source-curves.md*.

Each such fixed curve works for all \(W_j\), independently of \(j\): a section in \(W_j\) restricts to a section of \(\mathcal O_{C_p}(-jp)\), so
\[
C_p\subset\operatorname{Bs}(W_j)\qquad(j\ge1).
\tag{1.4}
\]
This alone does not identify it with a multiplier-ideal support curve. That stronger identification will follow for the semistable smooth elliptic witnesses considered below.

Neither the historical theorem nor (1.3) makes a witness smooth elliptic. It can be rational or singular. Every statement below using a smooth elliptic curve includes that hypothesis.

## 2. A reduced base point forces a smooth elliptic witness to have rigid semistable normal bundle

### Proposition 2.1

Assume \(r\ge10\), the actual atomic hypothesis (1.1), and let \(C\subset X\) be a smooth elliptic curve with \(HC=1\) passing through a reduced point \(p\) of the complete finite base. Then
\[
L_C:=H|_C\simeq\mathcal O_C(p),\qquad
N:=N_{C/X},\qquad \det N\simeq\mathcal O_C,
\]
\[
\boxed{N\text{ is semistable of degree zero},\qquad H^0(C,N)=0.}
\tag{2.1}
\]
No member of \(|H|\) smooth along all of \(C\) is assumed.

**Proof.** Finite base ensures that an actual section restricts nontrivially to \(C\), and its degree-one zero divisor is \(p\). Write
\[
U=\ker\{H^0(X,H)\to H^0(C,L_C)\},\qquad
E=N^*\otimes L_C.
\]
The actual first normal jets give \(U\to H^0(C,E)\). Their evaluation at \(p\) has rank two. Indeed \(I_p=\mathfrak m_p\), so the first differentials of all actual sections span the three-dimensional cotangent space of \(X\). A section nonzero on \(C\) has a simple tangential zero at \(p\). All elements of \(U\) have zero tangential derivative, and deleting the one tangential direction leaves both conormal directions. Therefore
\[
\operatorname{im}\{U\to E_p\}=E_p.
\tag{2.2}
\]

Suppose \(N\) is unstable. A saturated positive-degree line subbundle \(M\) has quotient \(M^{-1}\), and the extension splits since \(H^1(C,M^2)=0\). Thus
\[
N=M\oplus M^{-1},\qquad
E=(L_CM^{-1})\oplus(L_CM).
\]
For (2.2), the first summand must have a section nonzero at \(p\). Its degree is \(1-\deg M\le0\), so this forces \(\deg M=1\) and \(M\simeq L_C\).

Consider the actual full ideal-power neighborhood \(C^{(2)}=V(I_C^2)\). Its exact sequence is
\[
0\to E=\mathcal O_C\oplus L_C^2
\to\mathcal O_{C^{(2)}}(H)\to L_C\to0.
\tag{2.3}
\]
The unique section of \(L_C\) lifts from an actual global section of \(H\). The connecting map to \(H^1(C,E)\) is zero. Since \(h^0(E)=3\), \(h^1(E)=1\) and \(H^1(L_C)=0\), this gives
\[
h^0(C^{(2)},H)=4,\qquad h^1(C^{(2)},H)=1.
\tag{2.4}
\]
Its actual ambient restriction rank is at most four. The pinned *section-atomic-serre-cohomology.md* gives
\[
2\rho_Z<r-1\ \Longrightarrow\ H^1(Z,H)=0
\tag{2.5}
\]
for every source scheme of dimension at most one. For \(r\ge10\), (2.4) contradicts (2.5). This historical atomic theorem, including its pending-review status, is an explicit dependency; no new Serre theorem is asserted here. Thus \(N\) is semistable.

If \(N\) had a nonzero section, semistability of degree zero would make it nowhere zero. The resulting subbundle \(\mathcal O_C\subset N\) gives a quotient \(E\twoheadrightarrow L_C\). All global sections of \(L_C\) vanish at \(p\). Hence all evaluations of sections of \(E\) at \(p\) would lie in the one-dimensional kernel of this quotient, contradicting (2.2). This proves \(H^0(N)=0\). \(\square\)

The conclusion is infinitesimal rigidity of this embedded smooth curve. It is not a claim that all degree-one witnesses are smooth, that a whole first-image fiber has genus one, or that all formal fibers are reduced.

## 3. Every order is constrained on the same actual elliptic curve

The next lemma needs semistability, but does not require the base point to be reduced. Thus it also applies to a thick curvilinear point whenever a smooth elliptic witness with semistable normal bundle is independently known.

### Proposition 3.1

Let \(C\subset X\) be a smooth elliptic curve such that
\[
HC=1,\qquad H|_C=L_C=\mathcal O_C(p),\qquad
p\in B_0,\qquad N_{C/X}\text{ semistable of degree zero}.
\tag{3.1}
\]
Then for every \(j\ge1\),
\[
\boxed{W_j\subset H^0(X,H\otimes I_C^j).}
\tag{3.2}
\]
The order-\(j\) normal term of any such section, after dividing by the canonical section of \(L_C\), belongs to
\[
\boxed{H^0(C,\operatorname{Sym}^jN^*).}
\tag{3.3}
\]
If this space is zero, (3.2) improves to \(I_C^{j+1}\).

**Proof.** A semistable degree-zero rank-two bundle on a smooth elliptic curve has a filtration by degree-zero line bundles; the same is true of its symmetric powers. This follows, in this rank, from Atiyah's Theorem 5, recalled in Section 5. Therefore twisting \(\operatorname{Sym}^mN^*\) by any negative-degree line bundle kills its section space.

The restriction of \(W_j\) to \(C\) is zero by degree, as in (1.4). Inductively suppose a section is in \(H\otimes I_C^m\). Its next normal term is a global section of
\[
L_C\otimes\operatorname{Sym}^mN^*.
\]
At \(p\), choose regular coordinates \((t,u,v)\) with \(C=(u=v=0)\). Since \(I_p\subset\mathfrak m_p\), a section in \(W_j\) belongs to \(\mathfrak m_p^{j+1}\). Its degree-\(m\) normal coefficients therefore vanish along \(C\) to order at least \(j+1-m\), as long as \(m\le j\). The normal term lies in
\[
H^0\!\left(C,
\operatorname{Sym}^mN^*\otimes
\mathcal O_C((m-j)p)\right).
\tag{3.4}
\]
For \(m<j\) this is zero. This proves (3.2) by induction through the actual ideal-power filtration. At \(m=j\), (3.4) is exactly (3.3). All neighborhoods are actual powers of the smooth embedded curve ideal. No primitive thickening is presumed to extend. \(\square\)

For \(j>2\) with \(\dim W_j\ge2\), this curve is indeed a component of the support of the intrinsic multiplier scheme in *high-jet-source-curves.md*. At its generic point, the local ring is regular of dimension two and
\[
\mathfrak b_j\subset\mathfrak m_C^j,\qquad
\operatorname{lct}_{\eta_C}(\mathfrak b_j)\le\frac2j.
\tag{3.5}
\]
The last inequality is already computed by the exceptional divisor of the ordinary blowup of the curve, whose log discrepancy is two. Since \(I\) is the unit ideal at that generic point, the mixed multiplier ideal equals \(\mathcal J(\mathfrak b_j^{2/j})\) there and is nontrivial. Thus **the same actual curve occurs in every admissible high-jet multiplier support**, not merely in the fixed locus. The general degree-one witness statement (1.4), without (3.1), does not give this conclusion.

## 4. A fat point on the exceptional plane and a quadratic jet budget

Suppose now that \(p\) is reduced. On its ordinary blowup, the strict transform of the smooth curve \(C\) meets the exceptional plane at its fixed tangent point \(q_p\). A section in \(W_j\) has degree-\((j+1)\) leading form on that plane. By (3.2), this leading form vanishes at least to order \(j\) at \(q_p\). Consequently its image lies in
\[
H^0\bigl(\mathbf P^2,\mathcal O(j+1)\otimes\mathcal I_{q_p}^{j}\bigr),
\qquad
h^0=\binom{j+3}{2}-\binom{j+1}{2}=2j+3.
\tag{4.1}
\]
In coordinates \([t:u:v]\) with \(q_p=[1:0:0]\), the only possible terms are \(t\) times a binary form of degree \(j\), plus a binary form of degree \(j+1\). The first term is the evaluation of (3.3), so there is the sharper estimate
\[
\boxed{\dim\operatorname{im}(W_j\to H^0(\mathbf P^2,\mathcal O(j+1)))
\le j+2+h^0(C,\operatorname{Sym}^jN^*).}
\tag{4.2}
\]
This is a necessary leading-jet condition on actual source sections. It does not assert that all forms in either target lift.

Select \(t\) distinct reduced base points, each equipped with a smooth elliptic degree-one witness. Their exceptional planes are disjoint on the ordinary blowup. The kernel of the full leading-jet map is \(W_{j+1}\), as in the inherited curvilinear Rees calculation. Equations (4.1) and the unrestricted target dimensions at the other points give
\[
\dim W_j-\dim W_{j+1}
\le(\Delta-t)\binom{j+3}{2}+t(2j+3)
\quad(j\ge0).
\tag{4.3}
\]
For \(j=0\), this is simply the three-generator first-jet bound. Summing from zero through \(j-1\) gives
\[
\boxed{\operatorname{codim}W_j
\le(\Delta-t)\left\{\binom{j+3}{3}-1\right\}
+t(j^2+2j).}
\tag{4.4}
\]
No disjointness of the source curves is needed; independence here occurs on the different exceptional planes.

In the explicit subbranch in which the entire base is reduced and every base point has a smooth elliptic degree-one witness, \(t=\Delta\), hence
\[
\boxed{\dim W_j\ge r-\Delta(j^2+2j).}
\tag{4.5}
\]
This replaces the previous sufficient cubic jet cost by a quadratic one. Orders on the scale \((r/\Delta)^{1/2}\), rather than \((r/\Delta)^{1/3}\), are available to the existing Nadel construction.

For example, if \(r/\Delta\ge36\), take
\[
j=\left\lfloor\sqrt{r/\Delta}\right\rfloor-2\ge4.
\]
Then (4.5) gives \(\dim W_j\ge2\), and \(j\ge\tfrac12\sqrt{r/\Delta}\). The already proved actual source-degree estimate therefore gives
\[
\boxed{\sum_{C_i\subset\operatorname{Supp}C_j}HC_i
\le\frac V{j^2}\le\frac{4V\Delta}{r}\le24\Delta.}
\tag{4.6}
\]
The last inequality uses only the retained \(r\ge V/6\). These are the distinct reduced support curves of the multiplier scheme. They include the chosen smooth elliptic witnesses by (3.5). This is an \(O(\Delta)\) source-curve degree budget; it is not a complete movable-divisor volume estimate. If a remaining point is thick or has no such smooth elliptic witness, its cubic contribution in (4.4) has not been removed.

## 5. Normal-bundle invariants obstruct residual log canonicity

Atiyah, *Vector bundles over an elliptic curve*, Proc. London Math. Soc. (3) 7 (1957), 414--452, Theorem 5 (printed p. 432), Lemma 15, and Theorem 9 (printed p. 438), supplies the primary bundle facts used here: [original paper](https://math.berkeley.edu/~nadler/atiyah.classification.pdf). In rank two, a semistable degree-zero bundle with trivial determinant has one of the forms
\[
N=P\oplus P^{-1},\qquad\text{or}\qquad
N=\mathscr F_2\otimes P,\quad P^2\simeq\mathcal O_C,
\tag{5.1}
\]
where \(P\in\operatorname{Pic}^0(C)\) and \(\mathscr F_2\) is the nonsplit extension of \(\mathcal O_C\) by itself. Moreover \(\operatorname{Sym}^j\mathscr F_2\simeq\mathscr F_{j+1}\), whose section space is one-dimensional and is generated by the \(j\)-th power of the distinguished trivial subline. A nontrivial degree-zero twist has no sections, as follows directly from its filtration. For Proposition 2.1, \(H^0(N)=0\) additionally excludes \(P=\mathcal O_C\) in both forms.

Let \(j>2\), and let an actual section in \(W_j\) give a residual divisor \(G_j\) on the chosen principalization or ordinary graph, with coefficient \(c=2/j\). Near the generic point of the strict transform of \(C\), the graph is the original smooth source, and \(G_j\) is the source divisor of that section. If this pair is lc there, then
\[
\boxed{\operatorname{ord}_C(G_j)=j.}
\tag{5.2}
\]
Indeed (3.2) gives the lower bound; blowing up the smooth curve gives the upper bound \(c\operatorname{ord}_C(G_j)\le2\).

Its nonzero order-\(j\) binary leading form comes from (3.3). Every root of that form, over an algebraic closure of the generic curve field, must have multiplicity at most \(j/2\):
\[
\boxed{\operatorname{mult}_{\zeta}(\text{leading form})\le j/2.}
\tag{5.3}
\]
Here is a direct valuation verification. After the ordinary blowup, its exceptional curve on the transverse surface has coefficient one. At a root of multiplicity \(m\), take local parameters \((u,t)\) with exceptional divisor \(u=0\) and residual equation \(f(0,t)\) of order \(m\). The weighted divisorial valuation \(v(u)=m,v(t)=1\) has log discrepancy \(m+1\) and \(v(f)\ge m\). Its log discrepancy for the pair is at most
\[
(m+1)-m-cm=1-cm.
\]
Log canonicity requires this to be nonnegative, which is (5.3). This is only a necessary condition; it does not verify lc when the condition holds.

### The indecomposable case is excluded from every such lc branch

If \(N=\mathscr F_2\otimes P\) with \(P^2=\mathcal O_C\), the space in (3.3) is zero unless \(P^j=\mathcal O_C\). In the latter case every nonzero member is a pure \(j\)-th power on the normal fiber. The former case contradicts (5.2), and the latter has a root of multiplicity \(j\), contradicting (5.3). Thus
\[
\boxed{N\text{ indecomposable semistable}\ \Longrightarrow\
(\mathcal X,(2/j)G_j)\text{ is not lc for every nonzero actual }G_j.}
\tag{5.4}
\]
This holds for all \(j>2\) for which such a divisor exists. It is not an exclusion of the actual normal bundle itself; it excludes the proposed residual lc boundary on that normal-bundle branch.

### The split case and the cubic residual test

For \(N=P\oplus P^{-1}\), the possible monomials in (3.3) are exactly
\[
x^a y^{j-a}\quad\text{such that}\quad P^{j-2a}\simeq\mathcal O_C,
\qquad 0\le a\le j.
\tag{5.5}
\]
For nontorsion \(P\), the space is zero when \(j\) is odd; when \(j\) is even it is spanned by \((xy)^{j/2}\). Therefore no odd residual index can be lc in this nontorsion case. The even leading form passes only the necessary root-multiplicity test, and lc is not established.

At a reduced base point Proposition 2.1 gives \(P\ne\mathcal O_C\). In particular, for \(j=3\), the exponent list in (5.5) is \(3,1,-1,-3\). Hence an lc cubic residual boundary forces
\[
\boxed{N=P\oplus P^{-1},\qquad
P\ne\mathcal O_C,\quad P^3\simeq\mathcal O_C.}
\tag{5.6}
\]
The leading cubic must have both pure monomials present: after choosing trivializations of \(P^3\), it is \(a x^3+b y^3\) with \(ab\ne0\). A lone monomial violates (5.3). The source system need not contain all such cubics; (5.6) and the nonzero-coefficient requirement are necessary conditions on its actual leading image.

## 6. Scope and dependencies

The new mechanism fixes one actual smooth elliptic source curve across all high-jet orders. It upgrades a common exceptional-plane zero to a fixed fat point of order \(j\), gives the mixed budget (4.4), and reduces the cost to a quadratic polynomial when all base points satisfy the explicit smooth elliptic reduced-point hypothesis. It also excludes indecomposable semistable normal bundles from the residual lc strategy, and restricts the cubic lc test at a reduced point to nontrivial three-torsion split normal data.

The inherited implication “lc residual boundary implies \(\lambda=\Delta\)” remains one-way. Failure of lc in (5.4), or failure of (5.6), does not imply \(\lambda<\Delta\). No existence of an lc residual boundary is proved. Rational witnesses, singular genus-one witnesses, thick points without an independently semistable smooth elliptic witness, and surviving three-torsion split data remain untreated by the strongest conclusions.

There is no new bound for the original MMP recovery threshold \(\tau\), no actual integral big movable divisor of smaller complete volume, and no uniform bound for \(V\). No conclusion about global Hodge or birational boundedness, or deformation finiteness of all smooth models, follows from this subbranch result.

Historical inputs read at the reference pin:

- *minimum-selector-base-line-criterion.md*, blob `94db24b077b958548c4361dc5fda76ed8964556d`: degree-one witness existence, and the actual nonbase degree-one restriction statement.
- *minimum-selector-degree-one-curve-algebra.md*, blob `75425bec8fbb723c7be3410271d9dd7a59836d69`: distinction between smooth, planar singular, and full-base degree-one curves; no smooth elliptic witness is inferred from it.
- *section-atomic-serre-cohomology.md*, blob `abcd3d0edee89e1236d43af44ac5acac070d5166`: actual-rank cohomological exclusion used only in Proposition 2.1.
- *elliptic-line-ribbon-normal-bundle.md*, blob `bebb4da48cdbbcc93f86f7e9e4da972a2c6f26cb`, and *elliptic-base-thickening-vanishing.md*, blob `1a887cda25ecc251acff73bb24c6b6560cdf55e4`: audit of previous normal-bundle and semistable-thickening statements. The new reduced-point proof does not assume the former's globally smooth containing surface or reuse a primitive-ribbon construction.

The all-order containment uses actual ideal powers. The global dimension improvement uses actual leading-jet maps on the original point blowup. Neither operation converts an auxiliary volume into a source volume or iterates the retained \(V^{3/4}\) estimate.
