# Finite rational movable sectors and a rank-two marking descent

Date: 2026-10-29. Status: two concrete selection mechanisms, obtained from the inherited movable Chern and actual-wall statements together with this attempt's actual-member construction. Neither mechanism assumes a positive infimum of optimized lc thresholds. They do not settle the selector for an arbitrary fixed seed.

The first mechanism repairs the Chern–Dickson argument on **rational polyhedral subcones of the closed movable cone**, even when their generators are not known effective. It also admits a stronger finite-wall certificate: finitely many generator-directed histories supply both the chamber count and an actual lc coefficient. The second mechanism gives an explicit, terminating re-marking procedure in Picard rank two when one hyperbolic selfmap is supplied. Known rank-two cone and model finiteness are credited below; the quantitative descent and original-system coefficient are the outputs used here.

Throughout, \(Z\) is a smooth strict projective Calabi–Yau threefold over \(\mathbb C\), \(H\) is a very ample integral divisor, and

\[
V=N^1(Z)_{\mathbb R},\qquad
C=\overline{\operatorname{Mov}}(Z),\qquad
c_0(D)=c_2(Z)D.
\tag{1}
\]

Every marking \(\phi:X\dashrightarrow Z\) transports a Chern covector \(c_\phi\in V^*\). Markings are equivalent when an isomorphism of their sources is compatible with the maps to \(Z\). All chamber counts below use that equivalence. In particular, repeated markings are not counted as different ordinary smooth models.

## Inputs and dependency boundary

The reference is frozen at `535f63be490220aa2c32d32dcb444323f30d7892`. The following parts of its notes remain independent of the corrected type-III prime-bound argument.

1. **Movable Chern positivity:** \(c_\phi\in C^*\), and the covector is integral on the Cartier lattice. A nonnef integral \(E\in C\) has an available \(E\)-negative smooth projective flop; every such step decreases \(c_2E\) by at least two. Thus an \(E\)-negative history reaches a nef endpoint after at most \(\lfloor c_0(E)/2\rfloor\) steps. These are the rational descent and real-null parts of `general-exceptional-selection.md`, explicitly retained by its October 27 scope correction.
2. **Actual-wall data:** for each numerical line that actually flops somewhere, take its primitive generator \(\beta\) in the common free numerical curve lattice and orient it by \(H\beta>0\). The finite local spectrum is aggregated over torsion before numerical pushforward, and gives the positive integral weight \(w_\beta=\sum_d d n_\beta(d)>0\). A marked ample chamber has a finite inversion set
   \[
   I_\phi=\{\beta:A\beta<0\},\qquad A\in\operatorname{Amp}(X),
   \]
   independent of the chosen ample class, and
   \[
   c_\phi=c_0+2\sum_{\beta\in I_\phi}w_\beta\beta.
   \tag{2}
   \]
   Distinct marked ample chambers have distinct Chern covectors and hence distinct inversion sets. These are the unaffected “An envelope from actual flop lines” statements in `general-chern-chamber-selection.md`. Only actual wall lines are used; arbitrary positive seed GW coefficients are not declared to be walls.
3. **Actual-member conversion:** [local-elephant.md](local-elephant.md) and [local-refinement.md](local-refinement.md) prove that a marking with first virtual moment \(S\) admits an actual member of the original, unscaled system satisfying
   \[
   T\in|\phi^*H|,\qquad
   \operatorname{lct}(X,T)\ge
   \min\{1,5/(16S)\}.
   \tag{3}
   \]
   When \(S=0\), use coefficient one. Since \(\Delta_\phi=c_\phi(H)-c_0(H)=2S\), the same coefficient is \(\min\{1,5/(8\Delta_\phi)\}\) when \(\Delta_\phi>0\).

For the chamber-injectivity fact in item 2, transport an ample class of one model to the other and direct flops toward its ample endpoint. A nontrivial sequence strictly decreases its Chern degree. Equal covectors therefore imply the same marked ample model. This argument uses no lower bound on the Chern degree of a prime divisor.

The original closed-effective-cone Chern–Dickson theorem needed the unproved universal prime bound. The restriction below is a direct reuse of its order argument with **nonnegative movable evaluations**, so the affine shift and the disputed input disappear. The reference does not state this restricted repair as its own post-correction theorem. No repair for arbitrary pseudoeffective generators outside \(C\) is claimed here.

## 1. Chern–Dickson on the closed movable cone

Let

\[
P=\operatorname{Cone}(E_1,\ldots,E_r)\subset C
\tag{4}
\]

be rational polyhedral. Scale its nonzero generators so that each \(E_i\) is an integral Cartier class. Effectivity and semiampleness of those classes are not assumptions.

**Theorem 1.** Only finitely many distinct marked ample-chamber interiors meet \(P\).

**Proof.** Associate to such a chamber the vector

\[
v_\phi=(c_\phi(E_1),\ldots,c_\phi(E_r))
\in\mathbb Z_{\ge0}^{\,r}.
\tag{5}
\]

Suppose \(v_\phi\ge v_\psi\) coordinatewise for two distinct chambers. Since \(P\) is rational, its intersection with the open ample chamber of \(\phi\) contains a rational class \(A\). The coordinate inequalities give \(c_\phi(A)\ge c_\psi(A)\). On the \(\psi\)-model, \(A\) is big movable; direct flops to its ample \(\phi\)-model. At least one negative step is required, so \(c_\psi(A)>c_\phi(A)\), a contradiction.

Thus the vectors from distinct chambers form an antichain of nonnegative integer tuples. Dickson's lemma makes it finite. The cone need not span \(V\); density of its rational points suffices to choose \(A\). \(\square\)

This counts interiors meeting the cone. It does not count all closed nef chambers incident to one of its boundary points, and containment of an accumulation point in a thin cone is not a neighborhood-coverage assertion.

## 2. A finite-wall certificate and an actual coefficient

The inherited actual-wall formulas make Theorem 1 quantitative and produce a coefficient through finitely many auxiliary histories.

For each generator \(E_i\), perform a strictly \(E_i\)-negative history

\[
Z\dashrightarrow Z_i
\tag{6}
\]

to a smooth nef endpoint. The number of steps is at most \(\lfloor c_0(E_i)/2\rfloor\). Let \(H_i\) be the strict transform of \(H\) on \(Z_i\), and record

\[
J_i=\{\beta:E_i\beta<0\},\qquad
B_i=\frac{c_2(Z_i)H_i-c_2(Z)H}{2}.
\tag{7}
\]

These are data of the actual finite histories. More precisely, their crossed wall sets are exactly \(J_i\): a ray can first be crossed in an \(E_i\)-negative history only if its seed-oriented pairing with \(E_i\) is negative; after its orientation has reversed, it cannot be crossed back by such a history. Conversely every negative seed-oriented actual wall must reverse before \(E_i\) becomes nef. This is also the rational case of the reference's actual-wall attainment criterion. Consequently

\[
|J_i|\le\left\lfloor\frac{c_0(E_i)}2\right\rfloor,
\qquad
B_i=\sum_{\beta\in J_i}w_\beta(H\beta)\ge0.
\tag{8}
\]

Set

\[
\mathcal W_P=\bigcup_iJ_i,\qquad
N_P=|\mathcal W_P|,\qquad
B_P=\sum_{\beta\in\mathcal W_P}w_\beta(H\beta),
\qquad B=\sum_iB_i.
\tag{9}
\]

Thus \(B_P\le B\). The exact union avoids double counting; the easier quantity \(B\) needs only endpoint Chern degrees and is sufficient for member construction.

**Theorem 2.** Every marked ample chamber meeting \(P\) has inversion set contained in \(\mathcal W_P\). In particular

\[
\#\{\text{marked ample chambers meeting }P\}
\le2^{N_P}
\le2^{\sum_i\lfloor c_0(E_i)/2\rfloor}.
\tag{10}
\]

Every such marking has an actual \(T\in|\phi^*H|\) with

\[
\boxed{(X,\varepsilon_PT)\text{ lc},\qquad
\varepsilon_P=
\begin{cases}
1,&B=0,\\[2mm]
\min\{1,5/(16B)\},&B>0.
\end{cases}}
\tag{11}
\]

The same conclusion holds with the sharper \(B_P\) in place of \(B\).

**Proof.** Choose \(A\in P\cap\operatorname{Amp}(X)\), and write \(A=\sum_i a_iE_i\) with \(a_i\ge0\). If \(\beta\in I_\phi\), then \(A\beta<0\); at least one \(E_i\beta\) is negative. Hence

\[
I_\phi\subset\mathcal W_P.
\tag{12}
\]

The inversion-set injectivity proves (10). Equation (2) gives

\[
S_\phi=\frac{c_\phi(H)-c_0(H)}2
=\sum_{\beta\in I_\phi}w_\beta(H\beta)
\le B_P\le B.
\tag{13}
\]

Apply the actual valuation/member construction (3). This gives a member of \(|\phi^*H|\), not of a replacement multiple. Neither normality nor smoothness of its transform is required. \(\square\)

Thus the coefficient is obtained from finitely many explicit auxiliary nef-endpoint constructions, not from a hypothesized positive minimum of thresholds. Each auxiliary history has its own proved finite length bound. Although its \(H\)-degrees need not be bounded by that length alone, the actual recorded endpoint degrees in (7) give the required finite budget.

If desired, one smooth seed member \(S\in|H|\) can serve every marking in this finite sector. Choose one base-ideal log resolution for each of the finitely many marked chambers in (10), and choose \(S\) in their finite common Bertini open set. Its transforms realize the general-member threshold and satisfy (11). This is the finite form of [common-hyperplane.md](common-hyperplane.md).

### Consequences for rational boundary geometry

If \(C\) itself is rational polyhedral, take \(P=C\). Equations (6)–(11) give a fixed-seed coefficient for all smooth models, indeed for all compatible marked chamber types. No numerical semiampleness theorem for the boundary generators is needed. Finiteness here concerns the one fixed birational class.

In Picard rank two, a rational boundary ray already has a finite one-sided chamber neighborhood inside \(C\): take its primitive integral generator \(E\) and an integral ample \(H\), and use \(P=\operatorname{Cone}(E,H)\). Its projectivization contains a relative neighborhood of that boundary point in the projectivized movable interval. Theorems 1–2 apply without any fibrewise-group, effectivity or semiampleness assumption. If both boundary rays are rational, they generate \(C\), so the global fixed-seed conclusion follows.

For two integral boundary generators \(E_1,E_2\), the same two-coordinate antichain argument used below gives the additional bound

\[
\#\{\text{all marked ample chambers}\}
\le c_0(E_1)+c_0(E_2)+1.
\tag{13a}
\]

The seed Chern vector is an anchor for that antichain because its ample chamber meets \(C\). This cardinality bound by itself is not an lc estimate; the actual coefficient still comes from the two generator histories and their recorded \(B_i\) in (7)–(11).

For a cone with irrational boundary, finitely many rational inner sectors need not cover approaching chambers. The statement just proved must not be extended across that missing coverage. In particular one rational edge in rank two controls that end of the interval, while an irrational opposite edge remains a possible escape direction.

## 3. A terminating rank-two re-marking procedure

Assume \(\dim V=2\) and suppose an actual birational selfmap \(g:Z\dashrightarrow Z\) induces

\[
G=g^*:V\longrightarrow V,\qquad
\det G=1,\qquad a=\operatorname{tr}G\in\mathbb Z,\quad a\ge3.
\tag{14}
\]

The map preserves \(C\). Its positive eigenvalues are \(\lambda>1\) and \(\lambda^{-1}\), with \(\lambda+\lambda^{-1}=a\), and its eigenrays are the two extremal rays of \(C\). Normalize their generators by

\[
H=e_++e_-,\qquad Ge_+=\lambda e_+,\quad Ge_-=\lambda^{-1}e_-.
\tag{15}
\]

Write \(b=c_0(H)\ge0\).

**Finite descent.** Start from any marking \(\phi:X\dashrightarrow Z\). If

\[
c_\phi(GH)<c_\phi(H)
\quad\text{or}\quad
c_\phi(G^{-1}H)<c_\phi(H),
\tag{16}
\]

replace \(\phi\) by \(g\circ\phi\) or \(g^{-1}\circ\phi\), respectively. The new height is the displayed smaller value. Heights are nonnegative integers; in fact their excesses over \(b\) are even integers by (2). The procedure therefore stops after at most \((c_{\phi_{\rm start}}(H)-b)/2\) strict reductions. It uses only the two specified maps and does not ask for a minimum over the whole birational group.

Let \(c\) denote a terminal covector, and put

\[
t=c(H),\qquad u=c(e_+),\quad v=c(e_-).
\]

Movable positivity gives \(u,v\ge0\). The two terminal inequalities are exactly

\[
\lambda^{-1}v\le u\le\lambda v,
\qquad
\frac{t}{\lambda+1}\le u,v\le\frac{\lambda t}{\lambda+1}.
\tag{17}
\]

Thus a terminal nonzero Chern form lies uniformly inside the dual cone. These inequalities are consequences of an actual finite descent, not assumptions about the optimized threshold.

### Seed comparison and explicit coefficient

The seed Chern form already satisfies the same two reduction inequalities: the selfmarkings \(g^{\pm1}:Z\dashrightarrow Z\) have nonnegative excess in (2). Hence

\[
\max\{c_0(e_+),c_0(e_-)\}
\le\frac{\lambda b}{\lambda+1}.
\tag{18}
\]

Choose an ample class of the terminal marked model and normalize it as \(A=x e_++y e_-\), with \(x,y>0\) and \(x+y=1\). Direct flops from the seed to its ample model. Chern degree decreases, so

\[
\frac{t}{\lambda+1}
\le c(A)\le c_0(A)
\le\frac{\lambda b}{\lambda+1}.
\]

Therefore

\[
\boxed{t\le\lambda b,\qquad
0\le\Delta_\phi=t-b\le(\lambda-1)b<(a-1)b}
\quad(b>0).
\tag{19}
\]

Applying (3) to this **selected terminal marking** yields

\[
\boxed{
T\in|\phi^*H|,\qquad (X,\varepsilon_gT)\text{ lc},
\qquad
\varepsilon_g=\min\left\{1,\frac{5}{8(a-1)c_2(Z)H}\right\}.}
\tag{20}
\]

Only the trace of the supplied action and the seed Chern degree enter this rational coefficient. A sharper real bound follows from \(\lambda-1\) in (19). The final member remains in the original unscaled system.

If \(b=0\), the conclusion is simpler and does not require a selfmap. Since \(H\) is interior to \(C\) and \(c_0\in C^*\), one has \(c_0=0\). For any marked model an ample contact class \(A\) satisfies \(0\le c_\phi(A)\le c_0(A)=0\), so \(c_\phi=0\). Chern-covector injectivity leaves only the seed marked model; coefficient one suffices. In particular the hyperbolic case with an infinite group cannot occur with \(b=0\).

### An explicit bound for the number of model types

There is also a small two-coordinate antichain bound. Define the integral classes

\[
E_+=GH-H,\qquad E_-=G^{-1}H-H.
\tag{21}
\]

Their cone contains \(C\): in the basis \((e_+,e_-)\) they are positive multiples of \((1,-\lambda^{-1})\) and \((-\lambda^{-1},1)\). Terminality says

\[
c(E_+),c(E_-)\in\mathbb Z_{\ge0}.
\]

For terminal marked chambers these pairs form an antichain. Indeed, comparable pairs would order the two covectors on \(\operatorname{Cone}(E_+,E_-)\), hence on an ample class of the allegedly larger covector's model, contradicting directed Chern decrease exactly as in Theorem 1. This is the rank-two instance of the finite-selfmap augmented-cone argument in [reduced-envelope.md](reduced-envelope.md); here the two generators need not lie in \(C\).

The seed is among the terminal chambers. If its pair is \((u_0,v_0)\), an antichain containing that pair has at most \(u_0+v_0+1\) elements: there are at most \(u_0\) distinct first coordinates below \(u_0\), while all remaining nonseed elements must have distinct second coordinates below \(v_0\). Cayley–Hamilton gives \(G+G^{-1}=a\operatorname{id}\), and therefore

\[
u_0+v_0=c_0(E_++E_-)=(a-2)b.
\]

Every ordinary smooth model admits a terminal marking by the finite descent. Consequently

\[
\boxed{
\#\{X\text{ smooth strict projective}:X\dashrightarrow Z\}/\simeq
\le (a-2)c_2(Z)H+1.}
\tag{22}
\]

Repeated terminal markings can only enlarge the intermediate count, so (22) is an upper bound for genuinely different ordinary models.

### When the required selfmap exists

If \(\rho(Z)=2\) and \(\operatorname{Bir}(Z)\) is infinite, a map as in (14) exists. This follows from the group analysis in Lazić–Peternell, *On the Cone conjecture for Calabi–Yau manifolds with Picard number two*, [arXiv:1207.3653v3](https://arxiv.org/pdf/1207.3653), §2, Lemma 3.2 and Theorem 3.9. Their Theorem 1.4 already proves the cone conjecture in the infinite-group case; the underlying rank-two finiteness implication is not claimed as a new theorem here.

The finite-kernel point can also be checked directly in the present strict threefold setting. A pseudo-automorphism acting trivially on the numerical lattice pulls an ample class to an ample class and is therefore regular; this is Lazić–Peternell Lemma 2.4. Since \(\operatorname{Pic}^0(Z)=0\), a fixed multiple of \(H\) is preserved linearly by that kernel. The polarized automorphism group is finite: contraction with a nowhere vanishing three-form identifies \(H^0(T_Z)\) with \(H^0(\Omega_Z^2)=0\), and the polarized group is an algebraic group of finite type. Thus the image in the lattice group is infinite.

Its subgroup fixing each extremal ray of the pointed two-dimensional cone has index at most two. A nonidentity element of this subgroup acts by two positive eigenvalues of product one; they cannot both equal one, so it gives \(\lambda,\lambda^{-1}\) with \(\lambda>1\), after inversion if necessary. Integrality makes its trace an integer at least three. No separate convention about simply connected Calabi–Yau manifolds is needed.

## 4. What is now controlled and what remains

The two mechanisms supply actual seedwise coefficients in complementary situations:

* a rational polyhedral closed-movable sector is controlled by finitely many generator-directed histories, including rational generators not known effective;
* a rank-two seed with infinite birational group admits a two-map integer descent, the explicit coefficient (20), and the ordinary model count (22);
* a rank-two seed with two rational movable boundary rays is covered by the first mechanism, irrespective of any semiampleness claim for those rays.

The first statement also applies when the absolute birational group is finite; it does not obtain rational sector coverage from finiteness of that group. In rank two, any remaining finite-group escape must approach an irrational movable boundary end not covered by the rational sectors. Higher-rank coverage still needs additional geometry or selfmaps. No assertion here excludes every such contact.

All conclusions concern smooth models of the one fixed seed. They neither give bounded polarized representatives covering all birational classes nor settle the original global deformation-finiteness problem. Those coverage and deformation bridges remain separate.

The complementary [reduced-envelope.md](reduced-envelope.md) uses the movable Chern–Dickson argument above as its starting point, then enlarges the allowable cone by the actual reduction inequalities of finitely many selfmaps. Its envelope criterion permits some generators outside \(C\); the finite-wall certificate of §2 instead requires generators in \(C\) and supplies the stronger explicit history budget in that scope.

### Inherited passage to the whole alternating component

The fixed-orbit conclusions above have a further consequence through an already established reference theorem. Write \(B(Z)\) for smooth projective birational saturation, \(D(Z)\) for the specified smooth projective deformation class, and \(\mathcal C(Z)\) for closure under arbitrary finite alternation of these operations. The reference's [general-model-realization.md, closure theorem](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-deformation-finiteness/work/general-model-realization.md#proof-of-the-closure-theorem) proves

\[
B(D(Z))=D(B(Z))=\mathcal C(Z),
\]

and equivalence between finite ordinary smooth model types in \(B(Z)\), finitely many specified smooth deformation classes in \(\mathcal C(Z)\), and algebraic boundedness of \(\mathcal C(Z)\). This is an inherited result, using the general commutation theorem and boundedness of each strict deformation class; no new family-uniform lc assertion is being supplied here.

Consequently, either **global** selector in this note—\(P=C\) rational polyhedral, or the rank-two hyperbolic descent—makes the entire alternating component \(\mathcal C(Z)\) algebraically bounded. More precisely, if the produced ordinary model count is \(N\), then \(\mathcal C(Z)\) has at most \(N\) of the specified smooth deformation classes. In the hyperbolic case one may take

\[
N=(a-2)c_2(Z)H+1.
\]

Every member of that component therefore also has finitely many ordinary smooth birational models, even if its visible automorphism group differs from the seed's. Neither the number of models nor the coefficient (20) is asserted to remain constant under deformation.

A rational sector that does not cover every model, or a local K3-fibration collar alone, does not yet give this global-selector hypothesis. Its control must first be combined with a proved coverage or descent argument. Finally, boundedness of each controlled alternating component supplies no finite list covering all strict Calabi–Yau threefolds; that global coverage remains a separate requirement.
