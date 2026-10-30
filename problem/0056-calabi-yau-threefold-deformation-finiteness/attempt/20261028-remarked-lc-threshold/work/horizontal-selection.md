# Mixed intersection degree pays the horizontal Chern cost

Date: 2026-10-28 (America/Los_Angeles). Fourth batch of the same attempt. Status: a proved quantitative bridge from an actual integral ample divisor on the target model to the horizontal Chern budget. It clarifies that bounded integral generic K3 degree is contained in the preceding bounded-fibre-Chern sector. It does not construct a uniform bound on either quantity over all ordinary models.

## 1. An actual mixed-intersection inequality

Let \(Y\) be a smooth strict projective Calabi–Yau threefold. Fix a marking
\(\phi:X\dashrightarrow Y\) from another smooth projective model, an integral ample divisor \(A_X\) on \(X\), and its strict transform \(A\) on \(Y\).
Let \(L\) be an integral divisor with nonzero nef numerical class on \(Y\), and write \(L_X=\phi^*L\) for its strict transform.

The class \(L_X\) is nonzero and pseudoeffective: the seed-nef class is closed movable, and the small marking preserves that cone. Neither effectivity nor numerical semiampleness of \(L\) is needed for this general statement. For a supplied fibration pullback, \(L_X\) is also represented by the actual transformed effective divisor.

Define
\[
c_\phi(L)=c_2(X)L_X,\qquad c_0(L)=c_2(Y)L,\qquad
S_L(\phi)=\frac{c_\phi(L)-c_0(L)}2.
\tag{1}
\]

**Theorem.** For these actual integral classes,
\[
\boxed{
0\le S_L(\phi)
\le L A^2-L_XA_X^2
\le L A^2-1.
}
\tag{2}
\]
All intersections on the left of the subtraction are taken on \(Y\); those on its right are taken on \(X\). The inequality uses the integrality of \(A_X\), not just a real ample class normalized by an arbitrary scale.

### Proof by the local flop formulas

Use the inherited actual-wall notation from [dual-selection.md](dual-selection.md). Orient each actual wall class \(\beta\) positively by a fixed very ample divisor on \(Y\), and let \(I_\phi\) be the finite inversion set of the marked ample chamber of \(X\). Its local virtual multiplicities, aggregated in the common free numerical lattice, are \(n_\beta(d)\ge0\). Put
\[
w_\beta=\sum_{d\ge1}d\,n_\beta(d),\qquad
v_\beta=\sum_{d\ge1}d^3n_\beta(d).
\tag{3}
\]
For an actual wall, \(v_\beta\ge w_\beta>0\).

[Wilson, Proposition 2.1 and formulas (2.1.1)–(2.1.2)](https://arxiv.org/pdf/alg-geom/9707008) give the cubic and Chern changes. Polarizing the cubic identity and summing over a directed history gives
\[
\begin{aligned}
c_\phi(L)-c_0(L)
 &=2\sum_{\beta\in I_\phi}w_\beta(L\beta),\\
L A^2-L_XA_X^2
 &=\sum_{\beta\in I_\phi}
     v_\beta(L\beta)(A\beta)^2.
\end{aligned}
\tag{4}
\]
The use of the common inversion set and its seed-effective orientation is the inherited actual-wall result, not an assertion about every nonzero seed Gromov–Witten coefficient. In particular,
\[
L\beta\ge0
\tag{5}
\]
because \(L\) is seed nef and a positive multiple of each oriented actual wall class is seed effective.

The target class \(A_X\) is ample, so its transported class is strictly negative on every inverted seed-oriented wall:
\[
A\beta\in\mathbb Z_{<0}\qquad(\beta\in I_\phi).
\tag{6}
\]
Consequently
\[
v_\beta(L\beta)(A\beta)^2\ge w_\beta(L\beta).
\tag{7}
\]
Summing proves the first two inequalities in (2).

Finally, a nonzero pseudoeffective divisor class has strictly positive degree against \(A_X^2\). For completeness, if \(D A_X^2=0\), use \(A_X\pm\delta E_i\) ample for a basis \(E_i\) and small \(\delta>0\). Pseudoeffectivity gives \(D A_X(A_X\pm\delta E_i)\ge0\), hence \(D A_X E_i=0\) for every \(i\). Nondegeneracy of the Hodge index form \(D_1D_2A_X\) implies \(D=0\) numerically, a contradiction. Thus
\[
L_XA_X^2\in\mathbb Z_{>0}.
\tag{8}
\]
This proves the last inequality. When an effective representative of \(L_X\) is used, its normality or smoothness plays no role. \(\square\)

An equivalent proof can use the individual virtual curves along the actual history: the mixed change is a sum of \((L C)(A C)^2\), while the Chern change is twice the sum of \(L C\). The primitive-line notation above keeps the distinction between the first and third local moments explicit.

## 2. Consequence for a K3 pencil

Now let \(f:Y\to B\) be a K3 fibration over a smooth projective curve, and let \(F\) be the class of a general fibre. Then
\[
c_0(F)=24,\qquad
Q(A):=FA^2=(A|_{Y_\eta})^2.
\tag{9}
\]
The transported class \(A\) is globally movable. Its restriction to the generic K3 fibre is movable, hence nef, and is big because \(A\) is big on \(Y\). Thus \(Q(A)\) is a positive even integer.

Equation (2) yields the concrete estimate
\[
\boxed{
\frac{c_\phi(F)-24}{2}
\le Q(A)-F_XA_X^2
\le Q(A)-1,
\qquad
c_\phi(F)\le22+2Q(A).
}
\tag{10}
\]
More precisely, the square controls the weighted horizontal wall data:
\[
\sum_{\substack{\beta\in I_\phi\\F\beta>0}}
v_\beta(F\beta)(A\beta)^2
=Q(A)-F_XA_X^2
\le Q(A)-1.
\tag{11}
\]
Thus both the horizontal first moment and the number of horizontal inversion walls are at most \(Q(A)-1\). Each virtual positive \(F\)-degree is bounded by the same number. Vertical walls are absent from (11), so no bound on their original hyperplane degree is claimed before re-marking.

For every fixed finite \(D\), all ordinary models admitting some marking and some integral ample \(A_X\) with
\[
Q(\phi_*A_X)\le D
\tag{12}
\]
belong to the collection \(\mathcal X_{f,22+2D}\) proved finite in [fibre-chern-selection.md](fibre-chern-selection.md).
That theorem supplies actual re-markings and actual members of the original unscaled seed systems with one positive lc coefficient. Its finite atlas then gives the virtual hyperplane cutoff, first-twist cohomology bound and Chern correction described there.

This is a quantitative inclusion of sectors. The direct lattice and finite-history marking construction in [volume-contact.md](volume-contact.md) provides additional numerical information, but its qualitative model-finiteness conclusion under (12) is already implied by the bounded-fibre-Chern theorem through (10). Bounded integral generic square is therefore not an independent enlargement of that finite-model sector.

### Abelian fibres and more general base pullbacks

For an abelian-surface fibration over a curve, \(c_0(F)=0\), and exactly the same argument gives
\[
\boxed{c_\phi(F)\le2\bigl(Q(A)-1\bigr).}
\tag{13}
\]
The bounded-fibre-Chern theorem with its full-rank translation reduction in [kernel-translation.md](kernel-translation.md) consequently supplies a finite ordinary-model sector and actual lc selection from bounded integral generic abelian-surface degree as well. This implication does not require the generic numerical kernel to equal the base-pullback line.

For a fibration to a surface, take \(L=f^*A_B\) for a nonzero ample integral base divisor. Equation (2) bounds the base-pullback Chern value by the mixed degree \(L A^2\). The [elliptic-kernel and fibration-switch theorem](elliptic-kernel.md) removes the numerical-kernel hypothesis: extra kernel produces an actual abelian-surface pencil, whose Chern value is bounded by a fixed multiple of the original base value. Thus bounded mixed-degree sectors give finite ordinary models and actual lc selection for every supplied positive-dimensional Calabi–Yau threefold fibration. This conclusion uses that actual geometric switch, not an assumed bound on extra kernel coordinates.

### A necessary growth condition for ordinary-model escape

For a K3 fibration, if \(X_n\) are pairwise nonisomorphic, the preceding Chern theorem says \(c_{\phi_n}(F)\to\infty\) for every choice of markings \(\phi_n\).
Equation (10) then forces
\[
Q(\phi_{n*}A_n)\longrightarrow\infty
\tag{14}
\]
for **every** simultaneous choice of markings and integral ample divisors \(A_n\) on the \(X_n\). The abelian-surface version follows from (13) and the translation theorem.

One can also take minima over both choices because the quantities are nonempty sets of positive integers. The minimum generic square must diverge, so this statement cannot be manufactured by rescaling ample classes or repeatedly marking one ordinary model.
No converse uniform numerical estimate is asserted. For any fixed horizontal-cost cutoff, finiteness of the ordinary sector makes the optimized squares bounded on that finite set, but this gives no effective function and no bound covering every model.

## 3. The original hyperplane system as a special case

Taking \(L=H\) for the fixed very ample seed divisor gives
\[
S_H(\phi)\le HA^2-H_XA_X^2\le HA^2-1.
\tag{15}
\]
If the exact mixed defect
\[
B=HA^2-H_XA_X^2
\]
is positive, the already proved [actual-member conversion](local-refinement.md) yields
\[
T\in|\phi^*H|,\qquad
\left(X,\min\{1,5/(16B)\}\,T\right)
\text{ log canonical}.
\tag{16}
\]
If \(B=0\), then \(S_H=0\), the marked model is the seed chamber, and coefficient one works. This is an explicit bound for a supplied marking from actual intersection data. It does not show that uniformly bounded mixed degree can always be arranged.

## 4. Why relative reduction cannot lower the horizontal budget

Suppose \(g\in\operatorname{Bir}(Y)\) preserves a fibration over a curve, allowing an automorphism of its base. The numerical class of a general fibre is fixed:
\[
g^*F=F.
\]
For \(\phi_g=g\circ\phi\), therefore,
\[
c_{\phi_g}(F)=c_\phi(g^*F)=c_\phi(F).
\tag{17}
\]
Likewise the generic K3 or abelian-surface square is unchanged by the induced generic-fibre automorphism. Relative reduction and fibrewise translations can select a good marking within these levels; they cannot decrease either invariant.

To lower the horizontal budget, a genuinely new step must move the pencil to a different fibration class. Finiteness of fibration structures on one fixed model, where available, does not establish finitely many such classes across all the varying ordinary smooth models.

Thus (10) and (13) are real numerical bridges and give necessary escape conditions. The missing universal step remains the geometric selection of a marking and an integral ample divisor with bounded generic square, or a selfmap that changes the pencil and lowers its Chern cost. No such bound or selfmap is assumed here.

