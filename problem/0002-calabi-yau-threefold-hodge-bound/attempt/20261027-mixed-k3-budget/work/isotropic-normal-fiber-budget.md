# Complete-fiber budgets for isotropic normal sums

Date: 2026-10-28, Asia/Shanghai. Status: a new integral linear-system classification and its actual matching/topology consequences, pending external independent mathematical review. The surface arguments are proved below. Arbitrary-link topology and the semistable smoothing formulas remain relative to the pinned source. The work is symbolic; no numerical examples or computational experiments are needed.

## Main conclusions

Let \(S\) be a smooth projective complex K3 surface and let \(F\ne0\) be a primitive nef integral class with \(F^2=0\). Write
\[
p:S\longrightarrow\mathbb P^1,\qquad
T_t=p^*(t)=\sum_j\mu_{tj}C_{tj}\sim F
\tag{IF1}
\]
for its genus-one pencil and its whole scheme fibers. A section of \(p\) is not assumed.

Let \(\alpha\in\operatorname{Pic}(S)\) satisfy \(F\alpha=0\) and have an effective integral representative. There are a unique effective integral divisor \(Z_{\rm fix}\) and a unique integer \(M\ge0\) with the following properties:

* every component of \(Z_{\rm fix}\) is a smooth rational component of a reducible fiber;
* no whole scheme fiber \(T_t\) can be subtracted from \(Z_{\rm fix}\) while retaining effectivity;
* the effective integral representatives of \(\alpha\) are exactly
\[
\boxed{
D=Z_{\rm fix}+\sum_t k_tT_t,\qquad
k_t\in\mathbb Z_{\ge0},\qquad \sum_tk_t=M.
}
\tag{IF2}
\]

In particular,
\[
\boxed{
|\alpha|=Z_{\rm fix}+p^*|\mathcal O_{\mathbb P^1}(M)|,
\qquad h^0(S,\alpha)=M+1.
}
\tag{IF3}
\]
The fixed divisor here need not have negative definite support: it can contain every reduced component of a nonreduced scheme fiber while still containing no whole scheme fiber. The coefficient condition in the second bullet is essential.

Two useful special cases are
\[
\begin{array}{rcl}
\alpha\equiv mF
&\Longrightarrow& Z_{\rm fix}=0,\quad M=m\in\mathbb Z_{\ge0},\\[2pt]
\alpha\equiv mF+Z,\quad Z\ge0\text{ integral},\quad FZ=0,
\quad \operatorname{Supp}Z\text{ negative definite}
&\Longrightarrow& Z_{\rm fix}=Z,\quad M=m\in\mathbb Z_{\ge0}.
\end{array}
\tag{IF4}
\]
The second statement assumes \(m\ge0\). Section 3 gives the precise integral correction when the negative part \(Z\) has rational coefficients.

For an effective divisor \(D=\sum_Cd_CC\), put
\[
\operatorname{mass}(D)=\sum_Cd_C,\qquad
\gamma(D)=\sum_Cd_C\,g(\widetilde C),\qquad
K=\operatorname{mass}(Z_{\rm fix}).
\]
Every divisor in (IF2) satisfies the joint bound
\[
\boxed{
\operatorname{mass}(D)+33\gamma(D)\le K+34M,
\qquad \gamma(D)\le M.
}
\tag{IF5}
\]
The number \(34\) comes from the largest scheme-multiplicity sum allowed by the Kodaira table and the rank-eighteen fiber-component bound on a complex K3.

Now let \(\alpha=N_-^0+N_+^0\) be the actual transported sum of two initial smooth cap normals. Allow ordinary smooth boundary-curve blowups on the caps and arbitrary smooth source-class internal links, with inverse normals at every double K3. Their actual total correction is an effective integral representative \(D\) of \(\alpha\).

Let \(b\) count connected cap blowup centers, let \(a_i\) be the number of interior fixed curves plus half the number of isolated fixed points in link \(i\), and let \(g_i\) be the total genus of its interior fixed curves. Then
\[
\boxed{
A:=b+\sum_i a_i,\qquad
G_{\rm eff}:=\sum_{\text{cap centers }C}g(C)+\sum_i g_i,
\qquad
A+33G_{\rm eff}\le K+34M.
}
\tag{IF6}
\]
In particular \(G_{\rm eff}\le M\). Every repeated center and every original defect coefficient is retained.

This theorem needs neither an involution group nor a cap MMP. It does not replace the actual common polarization by another K3 class. The generic conditional Hodge formulas are recorded in Section 7 for use by companion arguments.

## 1. Fiber matrices and integral differences

The primitive nef isotropic pencil is supplied by [Huybrechts, *Lectures on K3 surfaces*, Chapter 2, Proposition 3.10](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf), printed p. 32. Its fibers are connected, and
\[
\gcd_j(\mu_{tj})=1,\qquad
I_t\mu_t=0,\qquad
I_t=(C_{tj}C_{t\ell})_{j,\ell}.
\tag{IF7}
\]
Indeed a common divisor of the fiber multiplicities would make the integral class \(F\) divisible. The equation \(I_t\mu_t=0\) is just \(T_tC_{tj}=0\).

For clarity, the fiber-kernel argument can be written without invoking a contraction theorem. For a fixed fiber, set \(x_j=\mu_j y_j\). The symmetry of \(I=(I_{j\ell})\) and \(I\mu=0\) give
\[
x^{\mathsf t}Ix
=-\sum_{j<\ell} I_{j\ell}\mu_j\mu_\ell(y_j-y_\ell)^2.
\tag{IF8}
\]
Distinct components have nonnegative intersection, and their intersection graph is connected. Hence \(I\) is negative semidefinite with kernel exactly \(\mathbb R\mu\). This is the elementary form of the fiber statement in Huybrechts, Chapter 11, Proposition 1.6 and Corollary 1.7, printed pp. 209–210.

A prime \(C\) has \(FC=0\) precisely when it is vertical: if its map to \(\mathbb P^1\) is nonconstant, then \(FC\) is its positive degree. Consequently every effective representative of a class perpendicular to \(F\) is vertical.

Suppose \(D,D'\) are effective integral divisors with \(D\equiv D'\) and \(FD=FD'=0\). Include every component of each fiber meeting their supports, with coefficient zero when absent. Intersecting \(D-D'\) with the components of one fiber, and using (IF8), shows that its coefficient vector is a scalar multiple of \(\mu_t\). The scalar is an integer: if \(u\mu_{tj}\in\mathbb Z\) for all \(j\), a Bezout relation for the coprime \(\mu_{tj}\)'s gives \(u\in\mathbb Z\). Therefore
\[
\boxed{
D-D'=\sum_t n_tT_t,\qquad
n_t\in\mathbb Z,\qquad \sum_tn_t=0.
}
\tag{IF9}
\]
The last equality follows by taking numerical classes, since \(F\ne0\).

The argument works without a section, and retains the complete scheme multiplicities. Replacing a nonreduced fiber by its reduced support would destroy the integrality conclusion.

## 2. The complete linear system and its fixed divisor

Choose one effective integral representative
\[
D_0=\sum_{t,j}d_{tj}C_{tj}\equiv\alpha,
\]
again allowing zero coefficients on missing fiber components. Define
\[
k_t^0=
\left\lfloor\min_j\frac{d_{tj}}{\mu_{tj}}\right\rfloor,
\qquad
Z_{\rm fix}=D_0-\sum_t k_t^0T_t,\qquad
M=\sum_t k_t^0.
\tag{IF10}
\]
Only finitely many \(k_t^0\) are nonzero. The divisor \(Z_{\rm fix}\) is integral and effective. In every fiber it has at least one coefficient strictly smaller than the corresponding \(\mu_{tj}\), so no \(T_t\) is contained in \(Z_{\rm fix}\).

For any other effective integral \(D\equiv\alpha\), equation (IF9) gives
\[
D=Z_{\rm fix}+\sum_t a_tT_t,\qquad
a_t=k_t^0+n_t\in\mathbb Z,\qquad
\sum_ta_t=M.
\tag{IF11}
\]
If \(a_t<0\), the component whose coefficient in \(Z_{\rm fix}\) is smaller than \(\mu_{tj}\) has negative coefficient in \(D\). Thus every \(a_t\ge0\), proving the forward direction of (IF2). Conversely, every expression in (IF2) is effective and has class \(\alpha\).

On a projective K3, numerical equivalence of line bundles is linear equivalence: \(\operatorname{Pic}^0(S)=0\), the Picard group is torsion free, and its numerical intersection pairing is nondegenerate. Thus the classification is a statement about the complete linear system, not merely about its numerical cone.

For an irreducible fiber, \(\mu_{t1}=1\), so (IF10) removes its entire coefficient. The components left in \(Z_{\rm fix}\) therefore belong to reducible fibers. They are smooth rational curves by adjunction, or by the fiber statement cited above.

Multiplication by the canonical section of \(Z_{\rm fix}\) gives
\[
H^0(S,\mathcal O_S(MF))
\xrightarrow{\ \sim\ }
H^0(S,\mathcal O_S(\alpha)).
\tag{IF12}
\]
Surjectivity follows because every effective divisor in the target system contains \(Z_{\rm fix}\). Since \(p_*\mathcal O_S=\mathcal O_{\mathbb P^1}\), the source is \(H^0(\mathbb P^1,\mathcal O(M))\). This proves (IF3).

If \(M>0\), the moving system on \(\mathbb P^1\) has no fixed point, so \(Z_{\rm fix}\) is precisely the fixed divisor of \(|\alpha|\). For \(M=0\), it is the sole member. Thus both \(Z_{\rm fix}\) and \(M\) are independent of the initially chosen \(D_0\).

For the first case in (IF4), take any effective integral \(D\equiv mF\). Each component intersection \(DC_{tj}\) is zero, so (IF8) directly makes \(D\) a nonnegative real combination of whole fibers. Their coprime multiplicities make every coefficient integral. Their sum is \(m\). Thus \(m\) is a nonnegative integer and \(Z_{\rm fix}=0\), as claimed.

## 3. A negative part and its integral completion

Suppose more generally that the initial class is written
\[
\alpha\equiv mF+Z,\qquad
m\ge0,\qquad
Z=\sum_Cz_CC\ge0,\qquad
FZ=0,
\]
\[
z_C\in\mathbb Q,\qquad
\operatorname{Supp}Z\text{ has negative definite intersection matrix}.
\tag{IF13}
\]
The support may be empty. These are the elementary properties of a Zariski decomposition with isotropic positive part; no general decomposition theorem is needed below.

If an effective integral \(D\equiv\alpha\) exists, then \(D\) and \(Z\) are vertical. Intersecting \(D-Z\) with every fiber component and using (IF8) gives
\[
D=Z+\sum_t a_tT_t,\qquad \sum_ta_t=m.
\]
Negative definiteness means that \(Z\) cannot contain all components of any fiber: their complete intersection matrix has a nonzero kernel. For every fiber choose a component missing from \(Z\). Its coefficient in \(D\) is \(a_t\mu_{tj}\), so \(a_t\ge0\). Hence
\[
\boxed{
D=Z+\sum_t a_tT_t,\qquad a_t\ge0,\qquad\sum_ta_t=m.
}
\tag{IF14}
\]

Integrality now has a precise consequence. On a fiber meeting \(\operatorname{Supp}Z\), write \(z_{tj}=0\) for missing components. The conditions are
\[
z_{tj}+a_t\mu_{tj}\in\mathbb Z
\quad\text{for every }j.
\tag{IF15}
\]
If two real numbers satisfy these conditions, their difference is integral by the Bezout argument after (IF8). Whenever an integral representative exists, the conditions therefore determine a unique residue
\(\eta_t\in[0,1)\) modulo \(\mathbb Z\). On a fiber not meeting \(Z\), use \(\eta_t=0\).

Set
\[
\boxed{
Z_{\rm sat}=Z+\sum_t\eta_tT_t,\qquad
M=m-\sum_t\eta_t.
}
\tag{IF16}
\]
The divisor \(Z_{\rm sat}\) is effective and integral. Since \(Z\) misses a component of each fiber and \(\eta_t<1\), it contains no whole scheme fiber. Every coefficient in (IF14) has the form \(a_t=\eta_t+k_t\), with \(k_t\in\mathbb Z_{\ge0}\). Consequently \(M=\sum_tk_t\) is a nonnegative integer and (IF2) holds with \(Z_{\rm fix}=Z_{\rm sat}\).

This also gives explicit obstructions before assigning any curves to caps or links: if one of the congruence systems (IF15) has no solution, or the resulting \(M\) is not a nonnegative integer, then there is no effective integral representative, hence no normally matched path of the indicated type.

Writing \(s_t=\sum_j\mu_{tj}\), the bound \(s_t\le34\) proved in Section 5 gives
\[
\begin{aligned}
K+34M
&=\operatorname{mass}(Z)+\sum_t\eta_ts_t
  +34m-34\sum_t\eta_t\\
&\le\operatorname{mass}(Z)+34m.
\end{aligned}
\tag{IF17}
\]
Thus the integral classification refines the direct real-coefficient budget.

When \(Z\) is integral, all \(\eta_t=0\), since zero solves (IF15). Therefore
\[
\boxed{Z_{\rm fix}=Z,\qquad M=m\in\mathbb Z_{\ge0}.}
\tag{IF18}
\]
This proves the second case in (IF4), including its coefficientwise fixed-part conclusion. It is stronger than simply proving that all corrections are vertical.

## 4. Effective normal representatives with negative semidefinite support

The fiber hypothesis can itself be recovered from a semidefinite support configuration.

Let
\[
Z_0=\sum_{j=1}^s d_jR_j,\qquad d_j\in\mathbb Z_{>0},
\qquad
\bigl(R_iR_j\bigr)\text{ negative semidefinite}.
\tag{IF19}
\]
Suppose \(\alpha\equiv Z_0\). If the matrix is negative definite, the [preceding uniqueness theorem](negative-support-normal-matching-budget.md) gives \(D=Z_0\) for every effective representative.

Otherwise take a connected support block whose matrix \(I\) is singular. We show directly that it contains a whole fiber. Choose a nonzero rational vector \(v\in\ker I\). Off-diagonal entries are nonnegative, so
\[
|v|^{\mathsf t}I|v|\ge v^{\mathsf t}Iv=0.
\tag{IF20}
\]
Negative semidefiniteness forces equality, hence \(|v|\in\ker I\). A zero coordinate of a nonnegative kernel vector forces all adjacent coordinates to be zero. Connectedness therefore makes every coordinate positive.

After clearing denominators and dividing their greatest common divisor, obtain a positive integral vector \(u\) with coprime entries. Its associated divisor
\[
T=\sum_j u_jR_j
\quad\text{satisfies}\quad
T^2=0,\quad TR_j=0\text{ on the block},\quad T\text{ nef}.
\tag{IF21}
\]
Nefness on all other prime curves follows from nonnegative intersections of distinct effective curves.

The nef-isotropic pencil theorem writes the class of \(T\) as \(dF\) for a primitive fiber class \(F\). The first case of (IF4), applied to the actual divisor \(T\), makes it a sum of whole fibers. Its support is connected, so it is one fiber repeated \(d\) times. Coprimality of the \(u_j\)'s then forces \(d=1\). Thus \(T\) is itself a whole scheme fiber.

Every other component of \(Z_0\) is disjoint from this connected block, so
\[
FR_j=0\quad\text{for all }j,\qquad F\alpha=0.
\tag{IF22}
\]
The integral classification (IF2)–(IF3) now applies to \(Z_0\). Any other singular connected block gives the same primitive fiber class: its nef isotropic class has zero intersection with \(F\), so the Hodge index theorem makes the two classes proportional, and primitivity makes them equal.

Consequently every fixed effective integral representative with negative semidefinite but not negative definite support determines a genus-one pencil and the exact fixed-divisor/whole-fiber description above. Formula (IF10) computes \(Z_{\rm fix},M\) from \(Z_0\). It also gives the coarse comparison
\[
\boxed{
K+34M\le34\,\operatorname{mass}(Z_0),
\qquad M\le\operatorname{mass}(Z_0).
}
\tag{IF23}
\]
Indeed subtracting \(k_t^0T_t\) decreases mass by \(k_t^0s_t\ge k_t^0\). The more informative constants remain \(K,M\) themselves, which separate fixed rational components from the movable fiber degree.

No finiteness or preservation hypothesis on a deck group is used in this argument.

## 5. A joint mass and genus budget

We record why the uniform constant is \(34\). Let \(r_t\) be the number of components of a reducible fiber. Its component space modulo the fiber direction is negative definite of dimension \(r_t-1\). Different fibers give orthogonal subspaces in \(F^\perp/\mathbb RF\). The Hodge index theorem therefore gives
\[
\sum_{t\ {\rm reducible}}(r_t-1)\le\rho(S)-2\le18.
\tag{IF24}
\]

The scheme multiplicities are those in [Huybrechts, Chapter 11, Theorem 1.9 and its Kodaira table](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf), printed pp. 211–212. Their sums are \(1\) for an irreducible fiber, \(n\) for \(I_n\), \(2\) for \(III\), \(3\) for \(IV\), \(2n+6\) for \(I_n^*\), and respectively \(12,18,30\) for \(IV^*,III^*,II^*\). In (IF24), \(I_n\) uses rank \(n-1\), and \(I_n^*\) uses rank \(n+4\). Hence
\[
\boxed{s_t:=\operatorname{mass}(T_t)\le34.}
\tag{IF25}
\]
The same comparison was used in the earlier [vertical functional construction](reducible-pencil-vertical-budget.md), but no finite-boundary map or involution hypothesis from that note is imported here.

A smooth fiber has mass one and genus one. All prime components of a singular fiber have normalization genus zero, including irreducible nodal and cuspidal fibers. Thus
\[
\gamma(T_t)=
\begin{cases}
1,&T_t\text{ is smooth},\\
0,&T_t\text{ is singular}.
\end{cases}
\tag{IF26}
\]
The divisor \(Z_{\rm fix}\) contains only rational components, so \(\gamma(Z_{\rm fix})=0\).

For the actual divisor \(D\) in (IF2), define
\[
M_{\rm sm}=\sum_{t:\ T_t\ {\rm smooth}}k_t.
\]
Mass and weighted normalization genus are additive even when components overlap. Therefore
\[
\operatorname{mass}(D)=K+\sum_t k_ts_t,\qquad
\gamma(D)=M_{\rm sm},\qquad 0\le M_{\rm sm}\le M.
\tag{IF27}
\]
Combining the smooth-fiber mass one with (IF25) gives
\[
\boxed{
\operatorname{mass}(D)\le K+34M-33M_{\rm sm},
\qquad \gamma(D)=M_{\rm sm}.
}
\tag{IF28}
\]
This proves (IF5). In particular one must not independently spend the maximum mass allowance and the maximum genus allowance: fibers contributing genus consume the part of the budget where the mass is only one.

For data of the form (IF13), (IF17) also yields
\(\operatorname{mass}(D)+33\gamma(D)\le\operatorname{mass}(Z)+34m\).

## 6. Actual normal matching and the given polarization

Let \((V_-^0,S)\), \((V_+^0,S)\) be specified smooth projective anticanonical K3 caps, with actual initial normal classes \(N_-^0,N_+^0\). All markings are the ones under consideration. Blow up any finite sequence of smooth connected curves in the current boundary on either side. Their strict boundaries remain isomorphic to \(S\). Let \(B_\pm\) be the actual sums of their centers, counting repetitions.

Join the resulting caps by \(k\) smooth projective source-class K3 links, with inverse normals on every double surface and no triple locus. Precisely, each link \(U_i\) is birational to a \(\mathbb P^1\)-bundle over a K3, has two disjoint K3 boundaries satisfying \(K_{U_i}+S_{i,0}+S_{i,\infty}\sim0\), and uses the actual orbit identification of the pinned source. Its effective integral defect is denoted \(E_i\).

The normal transformation under a boundary-curve blowup and the telescoping link identity give
\[
\alpha=N_-^0+N_+^0,\qquad
N_\pm=N_\pm^0-B_\pm,\qquad
N_-+N_+\sim\sum_iE_i.
\tag{IF29}
\]
For the actual-link statements see the pinned
[link divisor budget](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-divisor-budget.md)
and [normal/polarization transport, (20)](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-link-polarization-transport.md). In particular
\[
\boxed{
D:=B_-+B_++\sum_iE_i\equiv\alpha
}
\tag{IF30}
\]
is an effective integral divisor.

If \(F\alpha=0\), the existence of the matched path itself supplies the effective representative required in Section 2. The integers \(K,M\) are invariants of the initial class and the given pencil, independent of how this representative is distributed among caps and links.

The source arbitrary-link bounds are
\[
a_i\le\operatorname{mass}(E_i),\qquad
g_i\le\gamma(E_i),\qquad
b_2(U_i)=23+a_i,\quad b_3(U_i)=2g_i.
\tag{IF31}
\]
They include isolated fixed points and do not assume that a link factors into smooth boundary blowups. Since a smooth connected cap center contributes one unit to mass and its genus to \(\gamma\), equations (IF30)–(IF31) give
\[
A\le\operatorname{mass}(D),\qquad
G_{\rm eff}\le\gamma(D).
\tag{IF32}
\]
Together with (IF28), these prove (IF6).

If the path carries one actual ample rational divisor, let \(H_\pm\) be its endpoint restrictions and \(L\) the sum of its generic orbit degrees over the links. The pinned transport theorem gives
\[
H_+-H_-\equiv L N_--Z_{\rm pol},
\qquad 0\le Z_{\rm pol}\le L\sum_iE_i.
\tag{IF33}
\]
Every term of \(D\) is vertical. Intersecting (IF33) with \(F\) therefore gives the additional exact identity
\[
\boxed{
F H_+-F H_-=L\,F N_-^0.
}
\tag{IF34}
\]
The individual initial normal need not itself be vertical. If it is perpendicular to \(F\), then the two actual polarizations have equal fiber degree. Nothing here permits replacing either polarization, dropping its initial-normal term, or inferring its ambient ampleness merely from a K3 numerical class.

## 7. Generic conditional Hodge consequences

For this subsection assume \(b_1(V_-^0)=b_1(V_+^0)=0\), as for rationally connected initial caps. Suppose the normally matched path admits the source proper semistable smoothing with smooth total space and strict projective Calabi–Yau general fiber \(X_t\).

Put
\[
B_0=b_2(V_-^0)+b_2(V_+^0),\qquad
G_0=\frac{b_3(V_-^0)+b_3(V_+^0)}2.
\]
The full rational-cohomology restriction map has rank \(22k+\kappa\), where \(0\le\kappa\le22\), by source restriction surjectivity and triangular elimination. Rational as well as elliptic cap centers are allowed: a curve blowup adds one to \(b_2\) and twice its genus to \(b_3\). Consequently the source path formulas give exactly
\[
\boxed{
h^{1,1}(X_t)=B_0+A-\kappa-1,\qquad
h^{2,1}(X_t)=G_0+G_{\rm eff}+21-\kappa.
}
\tag{IF35}
\]
The formulas are [FT40–FT41 of the pinned terminal-path note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-path-fano-terminal-bound.md), with the ordinary blowup contribution retained, or follow from
[the semistable topology formula](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/link-topology-projectivity.md).
Only those general rank, blowup and smoothing identities are used, not a Fano-endpoint boundedness assertion.

Equations (IF6) and (IF32) yield
\[
\boxed{
\begin{aligned}
h^{1,1}(X_t)&\le B_0+K+34M-\kappa-1,\\
h^{2,1}(X_t)&\le G_0+M+21-\kappa,\\
h^{1,1}(X_t)+h^{2,1}(X_t)
&\le B_0+G_0+K+34M+20-2\kappa.
\end{aligned}
}
\tag{IF36}
\]
The last bound uses \(A+G_{\rm eff}\le A+33G_{\rm eff}\); it avoids adding the two separate worst-case allowances. Every constant is independent of the number of internal links and of the positions of the moving fibers.

For the especially useful integral negative-part presentation in (IF4), these become
\[
\boxed{
\begin{gathered}
A+33G_{\rm eff}\le\operatorname{mass}(Z)+34m,\qquad
G_{\rm eff}\le m,\\
h^{1,1}(X_t)+h^{2,1}(X_t)
\le B_0+G_0+\operatorname{mass}(Z)+34m+20-2\kappa.
\end{gathered}
}
\tag{IF37}
\]
This is the direct interface for a normal sum consisting of an elliptic fiber multiple and a fixed negative rational divisor. For \(Z=0\) it is the pure isotropic normal-sum theorem.

A separate rank argument may give a lower bound \(\kappa\ge r_0\). With that input alone one may replace the final term in (IF36) or (IF37) by \(20-2r_0\):
\[
\boxed{
h^{1,1}(X_t)+h^{2,1}(X_t)
\le B_0+G_0+K+34M+20-2r_0.
}
\tag{IF38}
\]
Equality of the two endpoint restriction images is not required for this substitution. The present note does not supply a new universal lower bound for \(\kappa\).

## Scope, sources, and remaining requirements

The exact classification is a theorem about integral effective divisors in a fixed class perpendicular to a primitive nef fiber. The matrix argument proves it directly; neither a common section nor a deck action is used. The semidefinite-support result explains when such a pencil is forced by a given initial effective representative. The rational negative-part discussion keeps its integral residue constraints, rather than rounding away actual components.

The topology consequence applies to actual matched paths in the pinned smooth K3-link class, with the stated initial caps and smoothing. It does not say that every divisor in (IF2) can be realized as a prescribed list of cap blowups and link defects, or that normal matching produces a shared ample bundle or a smoothing.

The parameters \(K=\operatorname{mass}(Z_{\rm fix})\), \(M=h^0(S,\alpha)-1\), and the initial cap Betti numbers remain inputs. They are not automatically bounded for arbitrary cap pairs. In particular, a section count controls the moving whole-fiber degree, but does not alone bound the fixed rational divisor. No degeneration of an arbitrary strict projective Calabi–Yau threefold into this class is asserted.

The direct pinned-source dependencies are the four files cited in Sections 6–7: the link divisor budget, link polarization transport, the general formulas in the terminal-path note, and the topology/projectivity note, all at commit \(8fd695b4692cba500887221f9a827c61d0c0cb93\). The fiber inputs use the already recorded Huybrechts reference, Chapter 2, Proposition 3.10, and Chapter 11, Proposition 1.6, Corollary 1.7 and Theorem 1.9. The numerical fiber-mass comparison also matches the earlier vertical-functional calculation, while the present fixed-divisor classification and its use on initial normal sums require none of that calculation's cap-MMP hypotheses.

The source automatic-action, arbitrary-link and semistable-topology inputs retain their pending independent mathematical review. The new integral classification, semidefinite reduction and their combined application likewise await external independent review.

