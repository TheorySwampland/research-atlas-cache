# Source jet systems give a linear cohomology bound and effective stabilization

Date: 2026-10-30 UTC. Continuation of the actual source-recovery attempt through `05e069caf7972ee1ff5c9bcd760f80cfbe5c41dc`. This note stays in the finite-curvilinear branch. Its new conclusions are \(\lambda\le\Delta\) in an explicit large-volume range, an effective stabilization degree, and a precise obstruction to the proposed klt-boundary shortcut.

## 1. Inherited branch and distinctions

Let \(X\) be the smooth strict projective CY threefold, \(H\) the actual integral nef-big minimum selector, and \(I=\mathfrak b_H\) its complete degree-one base ideal. Retain the audited actual assumptions: the first map is birational; \(r=h^0(X,H)\); and
\[
h^0(X,H-D)\le1
\quad\text{for every nonzero effective integral source divisor }D.
\tag{1.1}
\]
Assume that the raw base is finite curvilinear:
\[
I_p=(x,y,z^{k_p}),\qquad
\Delta=\sum_p k_p>0.
\tag{1.2}
\]
The passage from \(\delta_2=0\) to (1.2) retains the separately audited free-double / internal Du Val dependency. Nothing below upgrades that input's review status.

Use the chosen point principalization and the ordinary base blowup over the full CY ample model:
\[
p:Z\to X,\qquad p^*H=M+F,\qquad K_Z=2F,
\]
\[
q:Z\to\mathcal X=\operatorname{Bl}_{\mathfrak b_A}T,
\qquad L=\beta^*A-E,\qquad M=q^*L,\quad F=q^*E.
\tag{1.3}
\]
Here \(\mathcal X\) is normal Gorenstein canonical, \(K_{\mathcal X}=2E\), and \(q\) is crepant with \(Rq_*\mathcal O_Z=\mathcal O_{\mathcal X}\). Each reduced exceptional plane \(P_p\) satisfies
\[
L|_{P_p}=\mathcal O_{\mathbf P^2}(1),\qquad
E|_{P_p}=\mathcal O_{\mathbf P^2}(-1).
\tag{1.4}
\]
Set \(d=M^3=V-\Delta\). Let
\[
b:\mathcal X\to Y,\qquad g=bq:Z\to Y,\qquad M=g^*B
\tag{1.5}
\]
be the normalized first-image morphisms. The actual atomicity theorem proves that \(b\) is small, with finite non-isomorphism image \(\Sigma\). Thus
\[
\mathcal R=R^1g_*\mathcal O_Z,
\qquad\lambda=\operatorname{length}\mathcal R,
\qquad R^ig_*\mathcal O_Z=0\quad(i\ge2),
\tag{1.6}
\]
and \(\mathcal R\) is supported in \(\Sigma\).

The inherited cohomology identities are
\[
h^1(Z,M)=\Delta,\qquad
H^2(Z,nM)=H^3(Z,nM)=0\quad(n\ge1),
\tag{1.7}
\]
\[
h^1(Z,nM)=\lambda\quad(n\gg0),\qquad
\lambda=h^2(Y,\mathcal O_Y),
\tag{1.8}
\]
\[
\epsilon_n=\Delta\binom{n+2}{3}-h^1(Z,nM),\qquad
\lambda=0\iff Y\text{ is rational}\iff Y\text{ is Cohen--Macaulay}.
\tag{1.9}
\]
These are assertions about the normalized first image and its resolution. They are not statements that \(Y\) is the full CY ample model, or that \(H\) has become free.

## 2. Actual high-jet source sections produce new nef surface divisors

For an integer \(j\ge1\), put
\[
W_j=H^0(X,H\otimes I^{j+1}).
\tag{2.1}
\]
Every section of \(H\) already lies in \(H\otimes I\). The exact quotient sequence and the proved curvilinear colength formula give
\[
\boxed{\dim W_j\ge
r-\left\{\binom{j+3}{3}-1\right\}\Delta.}
\tag{2.2}
\]
Indeed
\[
\ell(I/I^{j+1})
=\ell(\mathcal O_X/I^{j+1})-\ell(\mathcal O_X/I)
=\left\{\binom{j+3}{3}-1\right\}\Delta.
\]
There is no surjectivity assumption about the source jet-evaluation map in this inequality.

Choose a general smooth \(S\in|M|\), equivalently the strict transform of a general \(D_0\in|H|\). The latter is smooth because the base is finite and its ideal contains two independent linear terms. Set
\[
\ell=M|_S,\qquad J=F|_S.
\]
Then
\[
K_S=\ell+2J,\qquad
\ell^2=d,\quad\ell J=\Delta,\quad J^2=-\Delta.
\tag{2.3}
\]

### Lemma 2.1: source jet nefness

If \(\dim W_j\ge2\), the surface can be chosen generally enough that
\[
\boxed{\ell-jJ\text{ is nef},\qquad
(\ell-jJ)^2=d-j(j+2)\Delta.}
\tag{2.4}
\]

**Proof.** Atomicity (1.1) implies that the linear system \(W_j\) has no fixed source prime. Its source base locus therefore has dimension at most one. Since the complete \(|H|\)-base is finite, a general \(D_0\in|H|\) contains none of the finitely many curve components of that base locus.

Pullback of any section in \(W_j\) vanishes along \((j+1)F\), so it gives a section of
\[
p^*H-(j+1)F=M-jF.
\tag{2.5}
\]
Let \(C\subset S\) be an irreducible curve not contained in \(F\). Its source image is a curve in \(D_0\), and cannot be a curve component of the base locus of \(W_j\), by the chosen generality of \(D_0\). Some section in (2.5) therefore has a divisor not containing \(C\). Its intersection with \(C\) is nonnegative.

Now suppose \(C\subset F\). If \(q(C)\) is a point, both \(M\cdot C\) and \(F\cdot C\) are zero. Otherwise \(q(C)\) is a curve in one of the reduced exceptional planes, and (1.4) gives
\[
(M-jF)\cdot C
=(j+1)\deg_{\mathcal O_{\mathbf P^2}(1)}q_*C>0.
\tag{2.6}
\]
This accounts for all curves on \(S\), since the exceptional locus of the chosen point principalization \(p\) is contained in \(F\). It proves nefness. The square follows by expanding with (2.3). \(\square\)

This is a source argument. It does not identify the inverse image of a raw projective plane with one exceptional plane, and it needs no additional hypothesis on the finite normalization map to the raw image. It also does not assert that \(M-jF\) is nef on the threefold: its degree on a nontrivial small fiber is negative.

## 3. A linear bound for lambda

### Theorem 3.1

If
\[
\boxed{r-9\Delta\ge2,\qquad d>8\Delta,}
\tag{3.1}
\]
then one can choose \(S\) as above with
\[
H^i(S,n\ell)=0\quad(i>0,\ n\ge2).
\tag{3.2}
\]
For every \(n\ge1\),
\[
\boxed{h^1(Z,(n+1)M)\le h^1(Z,nM)\le\Delta,}
\tag{3.3}
\]
and in particular
\[
\boxed{0\le\lambda\le\Delta.}
\tag{3.4}

**Proof.** Equation (2.2) for \(j=2\) gives \(\dim W_2\ge r-9\Delta\). Lemma 2.1 therefore makes
\[
\ell-2J\text{ nef},\qquad(\ell-2J)^2=d-8\Delta>0.
\]
It is nef and big. Since
\[
n\ell-K_S=(n-2)\ell+(\ell-2J),
\tag{3.5}
\]
this difference is nef and big for every \(n\ge2\). Kawamata--Viehweg vanishing proves (3.2).

The exact divisor sequence for \(S\in|M|\) then makes
\[
H^1(Z,(n-1)M)\longrightarrow H^1(Z,nM)
\]
surjective for every \(n\ge2\). Start from \(h^1(Z,M)=\Delta\) and use the eventual value in (1.8). \(\square\)

### An explicit sufficient actual-volume threshold

Write \(m=\lfloor V^{1/4}\rfloor\), and retain the actual bounds
\[
\Delta<26m^3,\qquad r=\frac V6+\frac{c_2(X)H}{12},\qquad c_2(X)H\ge0.
\]
Integrality gives \(\Delta\le26m^3-1\). Hence
\[
r-9\Delta
\ge\frac{m^3(m-1404)}6+9,
\tag{3.6}
\]
\[
d-8\Delta=V-9\Delta
\ge m^3(m-234)+9.
\tag{3.7}
\]
Thus \(m\ge1404\) is a sufficient uniform threshold for (3.1). The geometric statement is (3.1), which can hold much earlier for individual selectors. These estimates use the existing length budget once to verify scope; no \(V^{3/4}\) estimate is fed recursively into a new source-volume claim.

The exact normalized-ring gap also improves in every degree. Monotonicity and the eventual value give \(\lambda\le h^1(Z,nM)\le\Delta\), hence
\[
\boxed{\Delta\left\{\binom{n+2}{3}-1\right\}
\le\epsilon_n\le\Delta\binom{n+2}{3}-\lambda
\quad(n\ge1).}
\tag{3.8}
\]
In particular \(3\Delta\le\epsilon_2\le4\Delta-\lambda\). This remains a statement about the normalized degree-one image gap, not the vanishing quadratic adjoint gap \(\delta_2\).

## 4. Hyperplane descent without a new singularity assumption

Choose \(S\) in the preceding argument so that its target hyperplane section \(S_Y\in|B|\) avoids \(\Sigma\). Let its defining section be \(s\). Because \(s\) is invertible on the finite support of \(\mathcal R\), multiplication is an isomorphism
\[
\mathcal R\otimes B^{-1}\xrightarrow{\ s\ }\mathcal R.
\]
Apply \(Rg_*\) to
\[
0\longrightarrow\mathcal O_Z(-M)
\xrightarrow{\ s\ }\mathcal O_Z
\longrightarrow\mathcal O_S\longrightarrow0.
\]
Using (1.6) gives directly
\[
\boxed{g_*\mathcal O_S=\mathcal O_{S_Y},\qquad
R^i g_*\mathcal O_S=0\quad(i>0).}
\tag{4.1}
\]
In particular the cohomology of all twists on \(S_Y\) agrees with the corresponding cohomology of the smooth \(S\). No assertion that a possibly special target section is Du Val is needed for (4.1).

For \(n\ge2\), (3.2) and the hyperplane exact sequence on \(Y\) show that
\[
H^2(Y,(n-1)B)\longrightarrow H^2(Y,nB)
\]
is an isomorphism. Serre vanishing for the ample \(B\) therefore implies
\[
\boxed{H^2(Y,nB)=0\quad(n\ge1).}
\tag{4.2}
\]
Leray, (1.7), and the finite support of \(\mathcal R\) also give
\[
H^3(Y,nB)=0\quad(n\ge1),
\tag{4.3}
\]
and the exact sequence
\[
0\longrightarrow H^1(Y,nB)
\longrightarrow H^1(Z,nM)
\longrightarrow H^0(Y,\mathcal R\otimes B^n)
\longrightarrow0.
\tag{4.4}
\]
Consequently
\[
\boxed{h^1(Z,nM)=\lambda+h^1(Y,nB)\quad(n\ge1),
\qquad h^1(Y,B)=\Delta-\lambda.}
\tag{4.5}
\]

## 5. No positive plateau: a complete effective-stabilization argument

Let \(\nu:Y\to\mathbf P^{r-1}\) denote the finite normalization map followed by the closed inclusion of the raw image, and put
\[
\mathscr F=\nu_*\mathcal O_Y.
\]
This is the coherent sheaf whose regularity is bounded below. It is not the ideal sheaf of the raw image, and its section module is not the full CY source ring.

For the chosen hyperplane \(H_0\), set \(\mathscr G=\mathscr F|_{H_0}\). Finite pushforward and (4.1) identify its twist cohomology with that of \(S\). Equation (3.2) makes \(\mathscr G\) **4-regular**: its only possibly relevant higher groups are
\[
H^1(H_0,\mathscr G(3))=0,
\qquad H^2(H_0,\mathscr G(2))=0.
\tag{5.1}
\]
Thus multiplication by ambient linear forms surjects
\[
H^0(S,n\ell)\otimes H^0(\mathbf P^{r-1},\mathcal O(1))
\longrightarrow H^0(S,(n+1)\ell)
\quad(n\ge4).
\tag{5.2}
\]
The definition, persistence of regularity, and multiplication theorem are read directly in Stacks Project, [Subsection 33.35.6, Tag 08A2](https://stacks.math.columbia.edu/tag/08A2), especially [Lemma 33.35.11, Tag 08A7](https://stacks.math.columbia.edu/tag/08A7).

For completeness, (5.2) also has a direct short proof on \(S\). Three general restricted source linear sections have no common zero on the surface. Twist their exact Koszul complex by \((n+1)\ell\). The only cohomology obstructions to multiplication are \(H^1(S,(n-1)\ell)\) and \(H^2(S,(n-2)\ell)\), both zero for \(n\ge4\). This proves the required multiplication statement without any projective-normality assumption.

### Lemma 5.1: strict descent of positive first cohomology

For \(n\ge4\), if \(h^1(Y,(n-1)B)>0\), then
\[
\boxed{h^1(Y,nB)<h^1(Y,(n-1)B).}
\tag{5.3}
\]

**Proof.** The groups are nonincreasing from degree one, by the hyperplane sequence and (3.2). Suppose equality held at some \(n\ge4\). The cohomology exact sequence then says that
\[
H^0(Y,nB)\longrightarrow H^0(S_Y,nB)
\]
is surjective. Multiplication (5.2) propagates this surjectivity to every higher degree: lift the degree-\(n\) surface sections, multiply by source linear sections, and repeat. The hyperplane sequence consequently makes all subsequent first-cohomology maps isomorphisms. Serre vanishing forces their common dimension to be zero, contradicting the assumed positive value. \(\square\)

Put \(e=h^1(Y,3B)\). By (4.5) and monotonicity,
\[
0\le e\le\Delta-\lambda.
\]
Lemma 5.1 forces the value to drop by at least one at every subsequent step while it is positive. Therefore
\[
H^1(Y,nB)=0\qquad(n\ge3+e).
\tag{5.4}
\]
Combining this with (4.5) proves the new effective statement:
\[
\boxed{h^1(Z,nM)=\lambda
\quad\text{for every }n\ge3+\Delta-\lambda.}
\tag{5.5}
\]
In particular the entirely explicit degree \(\Delta+3\) always suffices.

The three cohomology rows (4.2), (4.3), and (5.4) also prove
\[
\boxed{\operatorname{reg}_{\mathbf P^{r-1}}(\nu_*\mathcal O_Y)
\le4+\Delta-\lambda.}
\tag{5.6}
\]
Indeed at \(R=4+\Delta-\lambda\), the required first-cohomology twist is \(R-1\ge3+e\), while the second and third twists are positive. Support dimension three eliminates all higher rows.

This closes the previous stabilization gap. Monotonicity alone did not rule out a long positive plateau; the surface multiplication theorem is the additional input that now rules it out.

### An effective finite-degree CM/rationality test

Let \(N=\Delta+3\). Equations (1.9) and (5.5) yield
\[
\boxed{\lambda=\Delta\binom{N+2}{3}-\epsilon_N.}
\tag{5.7}
\]
Equivalently, writing \(c=c_2(X)H\),
\[
\lambda=h^0(Y,NB)-\frac V6N^3-\frac c{12}N
+\Delta\binom{N+2}{3}.
\tag{5.8}
\]
The established equivalence in (1.9) therefore becomes an effective one-degree test for the CM/rationality question. It still does not evaluate \(\lambda\) without actual section data, and it does not equate \(\lambda=0\) with \(\Delta=0\).

## 6. An earlier linear bound independent of the largest local thickness

The source jet lemma already improves the earlier range by taking \(j=1\). Suppose
\[
r-3\Delta\ge2,\qquad d>3\Delta.
\tag{6.1}
\]
Then \(\dim W_1\ge2\), and \(\ell-J\) is nef and big. Since
\[
n\ell-K_S=(n-3)\ell+2(\ell-J),
\]
surface first cohomology vanishes for \(n\ge3\). Also \(H^2(S,n\ell)=0\) for \(n\ge2\), because \((K_S-n\ell)\ell=2\Delta-(n-1)d<0\). Thus the surface sheaf is again 4-regular.

The threefold first cohomology is now nonincreasing from degree two. The previously proved direct plane-layer bound gives \(h^1(Z,2M)\le4\Delta\). Repeating Sections 4–5, with \(H^2(Y,nB)=0\) now starting at \(n=2\), proves
\[
\boxed{\lambda\le4\Delta,\qquad
h^1(Z,nM)=\lambda\quad(n\ge3+4\Delta-\lambda),}
\tag{6.2}
\]
\[
\boxed{\operatorname{reg}(\nu_*\mathcal O_Y)\le4+4\Delta-\lambda.}
\tag{6.3}
\]
The actual integer budgets give
\[
r-3\Delta\ge\frac{m^3(m-468)}6+3,
\qquad d-3\Delta\ge m^3(m-104)+4.
\]
Hence (6.1) holds uniformly for \(m\ge468\). There is no \(k_*\) factor in (6.2), even for nonreduced curvilinear bases: the source conditions use the full ideal power \(I^2\), rather than vanishing only on the reduced exceptional planes.

### The thickness-only fallback

For comparison, keep only the previous maximum-thickness hypotheses: let \(k=k_*\), assume the established nef-big divisor \(k\ell-J\), and assume \(d>3\Delta\). These are guaranteed in the preceding actual plane-span argument for \(m\ge468\).

The earlier proof gives
\[
H^1(S,n\ell)=0\quad(n\ge2k+1),
\qquad\lambda\le4k^2\Delta.
\]
Moreover \(H^2(S,n\ell)=0\) for \(n\ge2\), since
\[
(K_S-n\ell)\ell=2\Delta-(n-1)d<0.
\]
The preceding argument with \(\mathscr G\) now \((2k+2)\)-regular gives
\[
H^2(Y,nB)=0\quad(n\ge2k),
\]
\[
\boxed{h^1(Z,nM)=\lambda
\quad(n\ge2k+1+4k^2\Delta-\lambda),}
\tag{6.4}
\]
\[
\boxed{\operatorname{reg}(\nu_*\mathcal O_Y)
\le2k+2+4k^2\Delta-\lambda.}
\tag{6.5}
\]
The initial count is \(h^1(Y,(2k+1)B)\le4k^2\Delta-\lambda\), and positive values strictly decrease starting with the map to degree \(2k+2\). These indices explain the \(2k+1\) in (6.4). The fallback is useful when its individual plane-span hypotheses hold but the stronger jet budgets have not been checked. In the uniform \(m\ge468\) range, (6.2) is sharper and independent of thickness.

## 7. Why the high-jet klt-boundary shortcut is impossible when Delta is nonzero

Let \(j>2\), and suppose an effective Cartier divisor
\[
G_j\in|L-jE|
\]
exists. The high-jet spaces above provide such divisors whenever they are nonzero.

### Proposition 7.1

If \(\Delta>0\), then
\[
\boxed{\left(\mathcal X,\frac2jG_j\right)
\text{ is not klt},\qquad
\operatorname{lct}_{\mathcal X}(G_j)\le\frac2j.}
\tag{7.1}
\]
This assertion holds for every such divisor, not merely a special member.

**Proof.** If the pair were klt, then
\[
K_{\mathcal X}+\frac2jG_j\sim_{\mathbf Q}\frac2jL,
\qquad
L-\left(K_{\mathcal X}+\frac2jG_j\right)
\sim_{\mathbf Q}\left(1-\frac2j\right)L
\]
would be nef and big. Klt Kawamata--Viehweg vanishing would give \(H^1(\mathcal X,L)=0\). But crepant rational pullback identifies this group with \(H^1(Z,M)\), whose dimension is \(\Delta>0\). This is a contradiction. \(\square\)

There is a more explicit smooth-resolution version. Define
\[
\mathfrak a_j=\mathcal J_Z\!\left(\frac2j q^*G_j\right),
\qquad N_j=V(\mathfrak a_j).
\]
Since
\[
M-K_Z-\frac2j q^*G_j
\sim_{\mathbf Q}\left(1-\frac2j\right)M
\]
is nef and big, Nadel vanishing gives \(H^i(Z,M\otimes\mathfrak a_j)=0\) for every \(i>0\). The quotient sequence then gives
\[
\boxed{H^1(N_j,M|_{N_j})\simeq H^1(Z,M),
\qquad h^1(N_j,M|_{N_j})=\Delta.}
\tag{7.2}
\]
In particular \(N_j\) has positive-dimensional support on \(Z\). This does not assert that its image on \(Y\) has positive dimension: exceptional morphisms can contract that support.

There is also an exact relative identification. For a precise primary source, use Fujino, *Fundamental theorems for the log minimal model program* (2011), Theorem 3.4(i), [author PDF](https://www.math.kyoto-u.ac.jp/~fujino/2011-47-03-03.pdf), read directly. On a log resolution \(\mu:W\to Z\) of \(\Theta_j=(2/j)q^*G_j\), set
\[
D_W=K_W-\mu^*K_Z-\lfloor\mu^*\Theta_j\rfloor.
\]
Then
\[
D_W-\left(K_W+\{\mu^*\Theta_j\}\right)
=-\mu^*(K_Z+\Theta_j)
\sim_{\mathbf Q}-\frac2j(g\mu)^*B.
\]
The birational torsion-free theorem gives \(R^i(g\mu)_*\mathcal O_W(D_W)=0\) for \(i>0\). Local multiplier-ideal vanishing for \(\mu\) and Leray give \(R^ig_*\mathfrak a_j=0\). This argument uses a pullback identity, not an assertion that a negative pullback is absolutely big. Applying \(g_*\) to the ideal sequence therefore gives
\[
\mathcal A_j:=g_*\mathcal O_{N_j}
=\mathcal O_Y/g_*\mathfrak a_j,
\qquad R^1g_*\mathcal O_{N_j}=\mathcal R,
\qquad R^ig_*\mathcal O_{N_j}=0\quad(i\ge2).
\tag{7.3}
\]
The finite-dimensional Leray sequence shows
\[
h^1(Y,B\otimes\mathcal A_j)\ge\Delta-\lambda.
\tag{7.4}
\]
If the image of \(N_j\) has dimension at most one, its second cohomology vanishes and (7.4) is an equality. If that image is finite, both first and second cohomology vanish, forcing \(\Delta=\lambda\). Thus \(\lambda<\Delta\) forces a positive-dimensional image of \(N_j\); the equality formula is not asserted without the stated support-dimension condition.

The required smooth Nadel theorem and proof were read directly in Lazarsfeld, *A short course on multiplier ideals*, Theorem 2.4, [author PDF](https://www.math.stonybrook.edu/~roblaz/Reprints/Lazarsfeld.PCMI.Short.Course.MI.pdf). The klt vanishing formulation is Kollár, *Singularities of pairs*, Theorem 2.17.1, [arXiv PDF](https://arxiv.org/pdf/alg-geom/9601026).

Thus adding a coefficient smaller than one does not make this boundary klt. The exact degree-one cohomology forces failure at the particular coefficient needed to cancel the canonical exceptional divisor. This is an obstruction derived from the actual branch, not a counterexample imported from an unrelated small contraction.

The upper bound \(\operatorname{lct}_{\mathcal X}(G_j)\le2/j\) is a threshold for these actual residual divisors; it is not the historical proper-quartic MMP threshold \(\tau\). Using only the sufficient dimension count (2.2) certifies jet orders on the scale \((r/\Delta)^{1/3}\), hence \((V/\Delta)^{1/3}\) in the audited asymptotic regime. When \(\Delta\) has order \(V^{3/4}\), this is the familiar \(V^{1/12}\) scale. No upper bound on all possible jet orders, or new subcritical lower bound for \(\tau\), is inferred.

## 8. Scope of the advance

Under (3.1), the isolated defect now has the linear bound \(\lambda\le\Delta\), and the previously ineffective stabilization has the explicit bound \(\Delta+3\). The normalized first-image sheaf has regularity at most \(\Delta+4\), with the sharper \(-\lambda\) corrections in (5.5)–(5.6). Already for \(m\ge468\), the \(j=1\) source jet system gives \(\lambda\le4\Delta\) independently of the largest local thickness, with stabilization by \(4\Delta+3\). The thickness-only formula remains available under its weaker individual plane-span hypotheses.

No assertion here proves \(\lambda=0\), removes the finite curvilinear base, bounds \(V\), estimates the historical proper-quartic MMP threshold, or constructs a new integral movable divisor in the original CY flop class with sublinear complete volume. A globally generated adjoint or an auxiliary blowup volume is not treated as source-volume descent. The result concerns the displayed branch and its effective cohomology; global Hodge/birational boundedness and deformation finiteness of all smooth models remain separate.

