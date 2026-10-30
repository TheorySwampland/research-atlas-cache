# Bounded generic K3 polarization degree gives an actual absolute selector

Date: 2026-10-28 (America/Los_Angeles).

Fourth batch of the same attempt. This note treats a discrete part of the remaining volume-contact problem from [k3-cocycle.md](k3-cocycle.md). A bounded positive generic-fibre square, imposed on an **integral ample divisor on the actual model**, gives finitely many ordinary smooth model types after actual re-marking. No bound on that divisor's absolute volume, on the transformed fibre's Chern value, or on the size or regularity of the fibrewise birational group is assumed.

The proof uses lattice discreteness on a fixed rational relative reduction cone and then an explicit finite list of absolute lifts. The simultaneous mixed-intersection result in [horizontal-selection.md](horizontal-selection.md) shows that this degree sector is quantitatively contained in the bounded-fibre-Chern sector; the present construction is a direct finite-history refinement, not an independent enlargement of the qualitative finite-model locus. It is not the assertion that the compact real contact set is rational, or that arbitrary real classes on it are nef or semiample.

## 1. The geometric degree and statement

Fix a projective contraction
\[
f:Y\longrightarrow B
\]
from a smooth strict projective Calabi–Yau threefold to a curve, with geometric generic fibre a K3 surface. Let \(F\) be the class of a general fibre, and fix a marking \(Y\dashrightarrow Z\) to the original polarized seed \((Z,H)\).

Write
\[
\Lambda=N^1(Y)_{\mathbb Z}/\text{torsion},\qquad
W=N^1(Y/B)_{\mathbb R},\qquad q:N^1(Y)_{\mathbb R}\to W,
\qquad \Lambda_B=q(\Lambda).
\]
Here \(\Lambda\) means the numerical Cartier lattice. The kernel identity
\[
\ker q=\mathbb RF
\tag{1.1}
\]
from [relative-marking.md](relative-marking.md) makes \(\Lambda_B\) a lattice. The primitive generator \(F_0\) of \(\Lambda\cap\mathbb RF\) is chosen with \(F_0\) a positive rational multiple of \(F\); primitivity of \(F\) itself is not assumed.

For a marking \(\phi:X\dashrightarrow Y\) and an integral ample Cartier divisor \(A_X\) on \(X\), let \(A=\phi_*A_X\) be its strict transform and define
\[
d_f(\phi,A_X)=F A^2=Q(qA).
\tag{1.2}
\]
This is a positive integer. Indeed \(A\) is big movable; its restriction to the generic K3 fibre is nef and big. Movability gives nefness on that surface, and bigness follows by restricting an ample-plus-effective decomposition to a general fibre.

The square in (1.2) is computed on \(Y\), equivalently on its generic K3 surface. When \(\phi\) is not a map over \(B\), it must not be replaced by \(A_X^2\phi^*F\) on \(X\); horizontal flop corrections can change that triple intersection.

**Theorem 1.** For every integer \(D\ge1\), only finitely many ordinary smooth projective model types \(X\) admit a marking and an integral ample divisor satisfying
\[
0<d_f(\phi,A_X)\le D.
\tag{1.3}
\]
An actual fibrewise birational map re-marks the supplied ample class into a fixed rational polyhedral subcone of \(\overline{\operatorname{Mov}}(Y)\), constructed from finite relative lattice data and finite absolute lifts. Consequently these ordinary models admit actual members of their selected original unscaled systems
\[
T\in|\theta^*H|,\qquad (X,\varepsilon_{f,D}T)\text{ lc}
\tag{1.4}
\]
for one \(\varepsilon_{f,D}>0\). No normality or smoothness of \(T\) is required.

The hypothesis concerns the generic K3 polarization of a supplied integral ample divisor, not a bounded original hyperplane correction. The auxiliary \(A_X\) chooses a marking; it does not replace \(H\) in (1.4).

**Relation to the fibre-Chern selector.** The mixed actual-wall formulas in [horizontal-selection.md](horizontal-selection.md) prove
\[
\frac{c_\phi(F)-24}{2}
\le FA^2-F_XA_X^2
\le Q(qA)-1,
\qquad
c_\phi(F)\le22+2Q(qA).
\tag{1.5}
\]
Here \(F_X=\phi^*F\), and the last step uses the positive integer \(F_XA_X^2\). Thus (1.3) already puts the model in the finite sector \(\mathcal X_{f,22+2D}\) of [fibre-chern-selection.md](fibre-chern-selection.md). The proof below supplies a separate actual marking construction and a finite list of movable generator histories from which the original-system coefficient is obtained.

## 2. Relative reduction and the lattice estimate

We use the following fixed geometric inputs, already justified in [k3-cocycle.md](k3-cocycle.md).

* There is a pointed closed relative movable cone \(C_B\subset W\). Generic restriction \(r:C_B\to N^1(Y_\eta)_{\mathbb R}\) maps it to the nef cone, and \(r(w)=0\) for \(w\in C_B\) forces \(w=0\). This follows from [Kawamata, Lemmas 4.1(3) and 4.2](https://arxiv.org/pdf/alg-geom/9701006): projection modulo vertical classes is proper on \(C_B\), and those classes are the generic-restriction kernel.
* [Li, Theorem 1.3 and Corollary 6.3](https://arxiv.org/pdf/2309.04673) supplies a fixed rational polyhedral cone \(\Sigma\) in the **actual** relative movable cone. Every rational relative movable class is sent into \(\Sigma\) by an actual \(g\in\operatorname{Bir}(Y/B)\). This argument uses that supplied cone directly; Dirichlet minimality and passage to a rational hull are unnecessary.
* The quadratic form
  \[
  Q(w)=r(w)^2
  \tag{2.1}
  \]
  is invariant under that group. Pairings of two classes of \(C_B\) are nonnegative. Two nonzero nef classes on the K3 surface with zero pairing are proportional isotropic classes, by Hodge index.

The next elementary lattice consequence is the new arithmetic input.

**Lemma 2.** For every \(D\ge1\),
\[
\mathcal W_D=\{w\in\Sigma\cap\Lambda_B:0<Q(w)\le D\}
\tag{2.2}
\]
is finite. Moreover, after fixing a norm and \(\Sigma\), there is a constant \(C_\Sigma\) such that
\[
\|w\|\le C_\Sigma(D+\sqrt D)
\qquad(w\in\mathcal W_D).
\tag{2.3}
\]

**Proof.** Triangulate \(\Sigma\) into finitely many simplicial rational cones and use integral generators \(u_1,\ldots,u_s\) for one cone. Its generators are linearly independent in their span. There is a positive integer \(N\), fixed for this cone, such that every relative lattice point in it has an expansion
\[
w=\sum_{i=1}^s a_i u_i,\qquad
a_i\in N^{-1}\mathbb Z_{\ge0}.
\tag{2.4}
\]
This is the finite-index lattice statement for the sublattice generated by the \(u_i\).

Put \(q_{ij}=r(u_i)r(u_j)\). Every \(q_{ij}\ge0\), and
\[
Q(w)=\sum_i a_i^2q_{ii}
       +2\sum_{i<j}a_i a_jq_{ij}.
\tag{2.5}
\]
If \(q_{ii}>0\), then \(a_i\le\sqrt{D/q_{ii}}\).

Suppose \(a_i>0\) and \(q_{ii}=0\). The class \(r(u_i)\) is nonzero. Since \(Q(w)>0\), there is an active \(j\) with \(a_j>0\) and \(q_{ij}>0\). Otherwise every active \(r(u_j)\) would be proportional to the same isotropic \(r(u_i)\), forcing \(Q(w)=0\). By (2.4), \(a_j\ge1/N\). Hence
\[
2a_i a_jq_{ij}\le D
\quad\Longrightarrow\quad
a_i\le \frac{ND}{2q_{ij}}.
\tag{2.6}
\]
All coefficients are bounded in terms of the fixed cone and \(D\). There are finitely many coefficient vectors in the discrete grid (2.4). Taking the maximum over the finitely many simplicial cones proves both assertions. \(\square\)

The strict inequality \(Q>0\) is essential: arbitrary multiples of a nonzero integral isotropic ray have \(Q=0\). Likewise integrality is essential: real points can approach an isotropic ray with one coefficient tending to infinity and another tending to zero while \(Q\) stays bounded. Lemma 2 does not turn the real compact contact locus into a finite set.

## 3. Finite absolute lifts without a fibre-Chern hypothesis

Choose an integral ample divisor \(H_0\) on \(Y\), and set
\[
\nu(v)=H_0^2v.
\]
It is nonnegative on \(C=\overline{\operatorname{Mov}}(Y)\), and \(\nu(F_0)>0\). Thus the following step requires only elementary positivity on the pseudoeffective cone; it does not use a lower bound for \(c_2\) on prime divisors.

For every \(w\in\mathcal W_D\), choose a Cartier lattice lift \(D_w\in\Lambda\). There is an explicitly chosen integer \(n_w\) with
\[
U_w=D_w+n_wF_0\in C.
\tag{3.1}
\]
To construct it, express \(w\) as a nonnegative rational combination of the fixed integral generators of \(\Sigma\). Choose globally movable lifts of those generators by sufficiently large base twists. Their same rational combination is a rational class \(L_w\in C\) with \(q(L_w)=w\). The difference \(L_w-D_w\) is a rational multiple of \(F_0\). Take any integer \(n_w\) at least that coefficient. Then (3.1) follows since \(F_0\in C\).

Every integral class with relative image \(w\) has the form
\[
A'=D_w+nF_0,\qquad n\in\mathbb Z.
\tag{3.2}
\]
If \(A'\in C\), positivity of \(\nu\) gives the fixed lower bound
\[
n\ge \ell_w:=
\left\lceil-\frac{\nu(D_w)}{\nu(F_0)}\right\rceil.
\tag{3.3}
\]
If \(n\ge n_w\), then
\[
A'=U_w+(n-n_w)F_0\in\operatorname{Cone}(F_0,U_w).
\tag{3.4}
\]
The remaining integral candidates form the finite set
\[
\mathcal E_D=
\bigcup_{w\in\mathcal W_D}
\{D_w+nF_0:\ell_w\le n<n_w,\ n\in\mathbb Z\}.
\tag{3.5}
\]

Define the rational polyhedral cone
\[
\widehat P_D=
\operatorname{Cone}\bigl(
F_0,\ U_w\ (w\in\mathcal W_D),\
E\ (E\in\mathcal E_D\cap C)
\bigr)
\subset C.
\tag{3.6}
\]
Only a finite list of Cartier classes is being examined in (3.5). No polyhedral description of the full movable cone is assumed. Members of the list which are outside \(C\) are irrelevant; each member retained in (3.6) has the nef endpoint supplied by rational movable descent. The assertion is geometric existence from finite data. It does not claim an independent algorithm deciding movable-cone membership for an arbitrary input threefold.

Equations (3.3)–(3.6) prove:
\[
q(A')\in\mathcal W_D,\quad A'\in C\cap\Lambda
\quad\Longrightarrow\quad A'\in\widehat P_D.
\tag{3.7}
\]
This is the finite absolute envelope. It allows arbitrarily large positive base twists, and the lower base twists are a finite lattice list. In particular no bound on the absolute lift cocycle is needed.

There is an exact discrete formulation. For each \(w\in\mathcal W_D\), let \(E_w=D_w+n_w^{\min}F_0\) be its lowest integral movable lift. Its existence follows from (3.1) and (3.3), and its selection examines only the finite interval \(\ell_w\le n\le n_w\). Since \(C+\mathbb R_{\ge0}F_0\subset C\),
\[
\{A'\in C\cap\Lambda:q(A')\in\mathcal W_D\}
=\bigcup_{w\in\mathcal W_D}
\bigl(E_w+\mathbb Z_{\ge0}F_0\bigr).
\tag{3.8}
\]
Thus this integral sector is generated by a finite set under addition of the fibre class. One may use \(\operatorname{Cone}(F_0,E_w)\) instead of the larger cone (3.6). The minimum here is a finite arithmetic lift choice whose existence was proved, not an assumed threshold bound over all models.

## 4. Actual re-marking, model finiteness and the original member

Start with \((X,\phi,A_X)\) satisfying (1.3). Use the actual relative reduction to choose \(g\in\operatorname{Bir}(Y/B)\) such that
\[
w'=q(g^*A)\in\Sigma.
\]
The action preserves the Cartier lattice and the generic K3 square, so
\[
w'\in\mathcal W_D.
\]
The class \(A'=g^*A\) remains integral and globally movable. Changing the marking to \(\phi'=g^{-1}\circ\phi\) makes \(A'\) an ample class of the same ordinary model \(X\). Equation (3.7) puts that marked ample chamber through \(\widehat P_D\).

The rational-movable Chern antichain theorem in [dual-selection.md](dual-selection.md) gives only finitely many compatible marked ample chambers meeting \(\widehat P_D\). Its hypotheses hold because every generator in (3.6) is an integral closed movable class. This proves Theorem 1's ordinary-model finiteness after the displayed actual choice of \(g\).

For the member coefficient, transport the finitely many generators \(E_i\) of \(\widehat P_D\) to the original seed \(Z\), take integral representatives, and run one \(E_i\)-directed history to its nef endpoint \(Z_i\). Record, with \(H_i\) the transformed original \(H\),
\[
B_i=\frac{c_2(Z_i)H_i-c_2(Z)H}{2},
\qquad B_D=\sum_i B_i.
\tag{4.1}
\]
The finite-generator wall budget and the actual local section construction give
\[
\varepsilon_{f,D}=
\begin{cases}
1,&B_D=0,\\[1mm]
\min\{1,5/(16B_D)\},&B_D>0.
\end{cases}
\tag{4.2}
\]
Thus (1.4) uses the original unscaled \(|\theta^*H|\). Alternatively, choose the finite marked atlas first and take the minimum discrepancy ratio on its finite base-ideal resolutions. Both procedures give actual members; neither assumes a positive optimized threshold.

The inherited actual-pair bridge now yields \(q_j\le\lfloor2/\varepsilon_{f,D}\rfloor\) for the selected hyperplane histories, and hence the first-twist and Chern bounds of [model-finiteness.md](model-finiteness.md). Formula (4.2) is computable from the supplied finite histories, not a numerical function of \(D\) independent of the seed.

## 5. A proper integral obstruction to genuine model escape

For an ordinary smooth model define
\[
\delta_f(X)=
\min_{\substack{\phi:X\dashrightarrow Y\\
                  A_X\ {\rm integral\ ample}}}
F(\phi_*A_X)^2.
\tag{5.1}
\]
The minimum exists: the set is nonempty and consists of positive integers. All markings, including those which do not preserve the displayed fibration, are allowed in (5.1). The fibrewise group is used only to reduce a supplied marking after its degree is known.

Theorem 1 proves that every finite sublevel of \(\delta_f\) contains only finitely many ordinary isomorphism types. Consequently, for pairwise nonisomorphic \(X_n\),
\[
\boxed{\delta_f(X_n)\longrightarrow\infty.}
\tag{5.2}
\]
More concretely, for every choice of markings and integral ample divisors on such a sequence,
\[
F(\phi_{n*}A_n)^2\longrightarrow\infty.
\tag{5.3}
\]

This conclusion follows from a proved finite-sector selector; merely defining the minimum in (5.1) is not the argument. It is also a quantitative consequence of the fibre-Chern obstruction through (1.5). In particular, if
\[
\gamma_f(X)=\min_{\phi:X\dashrightarrow Y}c_\phi(F),
\]
then
\[
\delta_f(X)\ge\frac{\gamma_f(X)-22}{2}.
\tag{5.4}
\]
Both minima allow all markings. Thus divergence of minimized fibre-Chern cost already forces divergence of the integral generic degree. The additional contribution of Sections 2–4 is the direct lattice reduction, finite absolute lift generation, and finite-history member construction.

## 6. Consequence for the compact volume-contact problem

The compact normalized classes in Section 6 of [k3-cocycle.md](k3-cocycle.md) may have bounded \(Q\) simply because they lie in a compact set. They are real or rational normalized classes, not uniformly bounded-denominator Cartier classes. Lemma 2 cannot be applied to them without restoring the integral scale.

Theorem 1 shows precisely what any attempted arithmetic completion must establish: one needs an integral ample divisor of bounded generic K3 degree in each relevant ordinary chamber, after allowing marking changes. A bound for real normalized classes, or a claim that their relative directions lie in \(\Sigma\), does not provide that divisor. In a genuine escaping sequence the minimal integral degrees must instead diverge as in (5.2).

There is still no proof that \(\delta_f(X)\) is bounded over all smooth models of an arbitrary fixed K3-fibred seed. Nor is the remaining relatively big, absolute volume-zero contact shown to be rational, nef, or semiample. The result gives a concrete finite-history selector within the known bounded-Chern sector; it does not close the unrestricted K3 collar or the general fixed-seed question.

If a later argument bounds \(\delta_f\) for all ordinary models of a seed, Theorem 1 immediately supplies the desired actual lc coefficient and fixed-birational-class finiteness. The already established alternating deformation/birational closure comparison then controls that entire component. A finite cover of all components, or bounded smooth representatives across all birational classes, is still the separate global input.
