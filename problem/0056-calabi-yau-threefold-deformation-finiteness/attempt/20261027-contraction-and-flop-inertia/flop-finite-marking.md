# Finite marking in two Du Val surface sectors

Date: 2026-10-28 (Asia/Shanghai). Status: new deduction from the preceding Du Val transport theorem; proofs supplied, independent review pending. This note controls actual marked restrictions in two additional sectors. The bounds depend on the fixed seed prime and do not prove unrestricted CY3 deformation finiteness.

Fifth-batch boundary: [the Schoen construction](flop-schoen-obstruction.md) gives one fixed compact smooth strict CY3 and smooth rational \(E\) with \(E^3=0\), admitting infinitely many distinct marked negative ordinary flops as first steps. Both projective small resolutions are constructed. The markings form one automorphism orbit and all specified outputs are isomorphic. Thus unrestricted fixed-seed finiteness cannot extend to every rational \(K^2=0\) seed; the two positive-cube/irrational-ruled results here are unchanged. The example has a nef Chern-zero abelian-surface fiber and is outside the source's no-selector sector.

Eighth-batch selection target: [deformation invariance of the minimum nef-big cube](deformation-nef-spectrum.md) implies that, in one fixed birational class, a uniform nef-big cube on any smooth deformation representative of each output gives finitely many **ordinary** isomorphism classes of outputs. This is a precise sufficient alternative to controlling all markings. The fixed-seed bounds here and the marked-norm escape estimates do not yet produce that uniform cube; the Schoen marking obstruction is unchanged.

## 1. Setup and results

Retain the hypotheses of [Du Val transport](flop-duval-budget.md): a fixed prime Du Val Cartier divisor \(E=E_0\) in a smooth projective threefold with trivial canonical bundle, and an arbitrary finite path of projective elementary simple flops satisfying \(E_jC_j\le0\). Every ambient model is smooth. Let \(S_j\to E_j\) be the minimal resolution, and transport ambient divisor classes to the fixed vector space \(V=N^1(X_0)_{\mathbb R}\). Write

\[
R_j:V\longrightarrow N^1(S_j)_{\mathbb R},
\qquad R_j(D)=\pi_j^*(D_j|_{E_j}).
\tag{FM1}
\]

The earlier theorem supplies the following inputs: the surfaces remain Du Val; a negative step has actual intersection \(E_jC_j=-1\), primitive curve class, and width \(w_j\); its minimal resolutions are related by \(w_j\) smooth point blowdowns; a zero step identifies the minimal resolutions; and

\[
W:=\sum_{E_jC_j<0}w_j=\rho(S_0)-\rho(S_k).
\tag{FM2}
\]

The new conclusions are as follows.

**Theorem A (positive canonical square).** If \(s=E^3=K_{S_0}^2>0\), all negative-step marked numerical curve classes occurring in all such paths belong to a finite set. This follows from an explicit Hodge-index bound, without bounding the number of zero steps.

**Theorem B (irrational ruled resolution).** If \(S_0\) is birationally ruled over a smooth curve of genus at least one, then only finitely many minimal surface models, Du Val partial resolutions, and maps \(R_j\) occur along these paths, after the intrinsic identifications described below. In particular, the set of negative-step marked curve classes is finite. The same holds for zero-step curves contained in \(E_j\); no bound is asserted for flops disjoint from the prime.

**Theorem C (smooth irrational ruled seed).** In Theorem B, suppose moreover that \(E_0\) is smooth. Fix a birational morphism from \(E_0\) to a geometrically ruled surface over the same base, with \(n=\rho(E_0)-2\) successive point blowups. Let \(F\) be a numerical fiber class and \(e_1,\ldots,e_n\) the total-transform exceptional classes. Every negative-step marked covector is the restriction functional of one of the following \(2n\) effective curve classes on the original seed:

\[
\boxed{\quad e_i\quad\text{or}\quad F-e_i,\qquad 1\le i\le n.\quad}
\tag{FM3}
\]

Both classes in each pair are effective and are bounded above by \(F\) in the effective cone. A given path can use at most one class from each pair. Thus the remaining norm issue in this sector is the size of the seed fiber as the prime varies, not the production of arbitrarily large markings by a zero-step word on one fixed prime.

Theorem B applies, in particular, to a Du Val prime that reaches a type-III endpoint whose smooth image curve has positive genus. The surface factorization in the preceding note makes its initial resolution birationally ruled over that curve.

## 2. An explicit bound when \(E^3>0\)

Set \(q_0(D,D')=E DD'\) on the fixed ambient marking. At each negative step let \(\gamma_j\) denote the actual primitive curve covector. Then \(\gamma_j(E)=-1\). Wilson's cubic formula and the Du Val local spectrum give

\[
q_k=q_0+\mathcal N,
\qquad
\mathcal N=\sum_{j\in J_-}w_j\gamma_j^{\otimes2},
\qquad
q_k(E,E)=s+W.
\tag{FM4}
\]

Zero steps do not enter this identity. Both \(q_0\) and \(q_k\) are pullbacks of surface intersection forms. Since the square of the restricted class \(E\) is positive, the surface Hodge index theorem applies to its orthogonal complement, even though that class need not be ample.

For any \(v\in V\) such that \(q_0(E,v)=0\), put

\[
B(v)=-q_0(v,v)\ge0,\qquad
T=\sum w_j\gamma_j(v)^2,\qquad
A=\sum w_j\gamma_j(v).
\]

Hodge index on the endpoint resolution gives

\[
(s+W)(-B(v)+T)\le A^2\le WT.
\]

Consequently

\[
\boxed{
\sum_{j\in J_-}w_j\gamma_j(v)^2
\le \left(1+\frac Ws\right)B(v).
}
\tag{FM5}
\]

For an arbitrary marked divisor \(D\), write

\[
a_D=\frac{q_0(E,D)}s,
\qquad v_D=D-a_DE,
\qquad B_D=\frac{q_0(E,D)^2}s-q_0(D,D)\ge0.
\]

Because \(w_j\ge1\), each negative curve satisfies

\[
\boxed{
|\gamma_j(D)|\le |a_D|+
\sqrt{\left(1+\frac{W_{\max}}s\right)B_D},
\qquad W_{\max}=\rho(S_0)-1.
}
\tag{FM6}
\]

One may replace \(W_{\max}\) by \(\rho(S_0)-2\) when the path ends at a ruled type-III surface. Applying (FM6) to a fixed integral basis of the ambient numerical divisor lattice gives a bounded set of integer covectors, hence a finite set. This proves Theorem A.

The argument is also a joint bound on the full positive quadratic correction, rather than merely a bound on an individual curve. It uses positivity of the **seed** cube as an explicit extra hypothesis; it does not infer that hypothesis from a sign of \(c_2E\).

## 3. Negative-definite root spaces on an irrational ruled surface

Let \(S\) be a smooth projective surface birationally ruled over a smooth curve \(B\) of genus \(g\ge1\). Choose a relatively minimal ruling and a sequence of point blowups presenting \(S\) over it. This gives a morphism \(p:S\to B\), and every rational curve on \(S\) is vertical: a nonconstant morphism \(\mathbb P^1\to B\) is ruled out by Riemann–Hurwitz.

All smooth rational curves of self-intersection \(-1\) or \(-2\) are therefore components of the finitely many singular fibers. In particular there are finitely many such curves. Let \(U(S)\subset N^1(S)_{\mathbb R}\) be the span of all the \((-2)\)-curves on \(S\). Then

\[
\boxed{\quad\text{the intersection form on }U(S)\text{ is negative definite.}\quad}
\tag{FM7}
\]

Here is a direct proof that also distinguishes this situation from an elliptic surface. The intersection matrix of a connected fiber is negative semidefinite, with kernel the full fiber divisor. By adjunction the general rational fiber has \(K_SF=-2\), whereas each \((-2)\)-curve has canonical degree zero. Hence the \((-2)\)-components of any fiber form a proper subset. Their intersection matrix is negative definite. Different fibers are disjoint, so the union of these subsets is again negative definite. Numerical linear relations among them would contradict that definiteness.

The fiber intersection assertion is Zariski's lemma. A statement and proof are available in Patrick Brosnan's [surface notes, Corollary 3.34](https://terpconnect.umd.edu/~pbrosnan/notes/Surfaces/sect0025.html). Alternatively, using the blowup basis introduced in §5 below, the vertical subspace orthogonal to \(K_S\) has basis \(e_i-F/2\) with diagonal pairing \(-I\), which proves (FM7) directly.

## 4. Finite restriction maps, including singular Du Val primes

Consider a block of zero-intersection flops, and identify every minimal resolution with the same smooth surface \(S\) by the unique isomorphisms over the common Du Val surface images. At one zero step, the restrictions of a marked ambient line bundle agree off the curves lying over the contraction point. On \(S\), all of those curves are \((-2)\)-curves. It follows that for the numerical restriction classes

\[
R_j(D)-R_0(D)\in U(S).
\tag{FM8}
\]

The equality includes a sum over the successive zero steps. It does not assert that the partial resolutions \(E_j\) themselves stay identical.

The cubic flop formula at \(E_jC_j=0\) gives

\[
R_j(D)^2=R_0(D)^2.
\tag{FM9}
\]

Decompose \(N^1(S)_{\mathbb R}=U(S)\oplus U(S)^\perp\). By (FM8), the perpendicular component is fixed. By (FM9), the component in the negative-definite space \(U(S)\) has fixed squared norm. Finally, every \(R_j(D)\) is integral for integral \(D\), because it is the pullback of an actual Cartier restriction. A bounded subset of the numerical divisor lattice is finite. Hence \(R_j(D)\) assumes finitely many values. Doing this for an integral ambient basis proves finiteness of \(R_j\) throughout the zero block.

There are also only finitely many possible Du Val partial resolutions of this fixed \(S\): their exceptional curves are chosen from its finite collection of \((-2)\)-curves. We count only contractions that actually occur; no assertion that every subset contracts is needed.

At a negative step, the preceding Du Val theorem gives a morphism \(b:S\to S^+\) consisting of point blowdowns. For a marked divisor its restriction on \(S^+\) is uniquely determined by that on \(S\):

\[
b^*R^+(D)-R(D)\text{ is supported on the exceptional curves of }b,
\qquad
b^*R^+(D)\cdot A=0
\tag{FM10}
\]

for each such exceptional curve \(A\). The negative-definite exceptional intersection matrix uniquely solves these equations; this is orthogonal projection to the pullback subspace.

At every stage there are only finitely many \((-1)\)-curves that could begin a point-blowdown sequence. Every resulting surface remains irrational ruled. Each point blowdown decreases the Picard number, so the tree of possible successive smooth surface models is finite. Interspersing the finite choices of zero-block restriction maps and the uniquely determined projections (FM10) still gives only finitely many total states. This proves Theorem B.

For a negative step, the strict transform of \(C_j\) on \(S_j\) is a smooth rational \((-1)\)-curve and

\[
\gamma_j(D)=R_j(D)\cdot\widetilde C_j.
\]

There are finitely many such curves on each of the finitely many states, completing the marked-covector assertion. Notice that the proof never assumes that every zero step is ordinary or that every partial-resolution change is already described by a chosen Weyl word.

## 5. Smooth seed: every negative curve comes from one of \(2n\) effective classes

Assume now \(E_0\) is smooth and irrational ruled. The preceding Du Val theorem makes every \(E_j\) smooth and every negative step an ordinary width-one flop. On the surfaces, a negative step is the blowdown of a \((-1)\)-curve. Zero steps are isomorphisms of smooth surfaces, but their ambient restrictions can change.

### 5.1 The reflection formula does not require width one at a zero step

Let \(EC=0\) and \(C\subset E\), with \(E\) smooth. Then \(C_E^2=-2\), and both \(E\) and \(E^+\) are the minimal resolution of their common \(A_1\) surface contraction. Use that intrinsic identification and write \(x_D=D|_E\), \(x_D^+=D^+|_{E^+}\). Since the line bundles agree off \(C\),

\[
x_D^+=x_D+a(D)C
\]

for a linear functional \(a\). Preservation of their squares gives

\[
2a(D)(x_D\cdot C)-2a(D)^2=0.
\]

Take an ambient relatively ample \(D_0\). Its transform is relatively antiample on the flopped side, so the degree on \(C\) changes sign and \(a(D_0)\ne0\). The displayed equation yields \(a(D_0)=D_0C\). Polarizing with any \(D\) then yields \(a(D)=DC\). Therefore

\[
\boxed{\quad R^+(D)=s_C R(D),\qquad s_C(x)=x+(xC)C.\quad}
\tag{FM11}
\]

This proof only uses the actual simple flop, the smooth surface and the preserved cubic pairing. In particular, higher-width zero flops cause the same surface reflection; their ambient width does not multiply (FM11).

For a negative step \(b:E_j\to E_{j+1}\), agreement off the exceptional \((-1)\)-curve and orthogonality of a pullback give

\[
b^*R_{j+1}(D)=R_j(D)+(D_jC_j)C_j.
\tag{FM12}
\]

### 5.2 Transporting the curve functional backwards

Inductively construct an isometric embedding

\[
T_j:N^1(E_j)_{\mathbb R}\longrightarrow N^1(E_0)_{\mathbb R}
\]

satisfying

\[
R_j(D)\cdot z=R_0(D)\cdot T_j(z).
\tag{FM13}
\]

At a zero step set \(T_{j+1}=T_j\circ s_{C_j}\); at a negative step set \(T_{j+1}=T_j\circ b^*\). These choices satisfy (FM13) by (FM11)–(FM12). Let \(v_j=T_j(C_j)\) at a negative step. Pullbacks at later stages are orthogonal to every previously removed \(v_j\). Thus the negative-step vectors obey

\[
v_j^2=-1,\qquad v_iv_j=0\ (i\ne j),\qquad
Fv_j=0,\qquad K_{E_0}v_j=-1.
\tag{FM14}
\]

For completeness, the canonical relation is

\[
K_{E_0}=T_j(K_{E_j})+\sum_{i<j,\ i\in J_-}v_i.
\]

It follows by \(K_{E_j}=b^*K_{E_{j+1}}+C_j\) at a negative step and by preservation of the canonical class at a zero step. The ruling fiber is fixed by both operations because every flopping curve contained in the prime is vertical. Pairing the relation with \(v_j\) proves the last assertion of (FM14).

### 5.3 The finite list and effectivity

Fix a presentation of \(E_0\) as \(n\) point blowups of a geometrically ruled surface over \(B\). In numerical divisor classes,

\[
F^2=0,\quad F e_i=0,\quad e_ie_l=-\delta_{il},
\qquad K F=-2,\quad Ke_i=-1.
\tag{FM15}
\]

Every integral class orthogonal to \(F\) has the form

\[
v=aF+\sum_{i=1}^n b_ie_i,
\qquad a,b_i\in\mathbb Z.
\]

Indeed, the coefficient of a ruled section is its intersection with \(F\), and the ruled base has numerical divisor rank two. Conditions \(v^2=-1\) and \(Kv=-1\) now say

\[
\sum b_i^2=1,\qquad 2a+\sum b_i=1.
\]

Hence \(v=e_i\) or \(v=F-e_i\), proving (FM3). Total-transform exceptional divisors \(e_i\) are effective. At the blowup creating \(e_i\), the total fiber through its center contains the exceptional divisor with positive multiplicity. Pulling this effective difference through all later blowups proves that \(F-e_i\) has an effective representative. Thus both \(e_i\) and its fiber complement are effective.

Distinct indices give mutually orthogonal classes, while

\[
e_i(F-e_i)=1.
\]

The pairwise orthogonality in (FM14) therefore prevents a path from using both members of one pair or repeating an index. Finally, by (FM13), the actual ambient negative covector is exactly \(D\mapsto R_0(D)v_j\). This proves Theorem C.

### 5.4 Quantitative consequence and remaining uniformity

Let \(H\) be a fixed ample seed divisor. Let \(c_H\) be a constant with \(\|\beta\|\le c_H(H\beta)\) for every \(\beta\in\overline{\mathrm{NE}}(X_0)\); it exists by compactness of the ample-degree-one cone slice. Theorem C gives

\[
\boxed{\quad \|\gamma_j\|\le c_H\,HF.\quad}
\tag{FM16}
\]

The general endpoint ruling fiber transports to the same seed class \(F\). Thus no separate marked curve norm is needed in this smooth positive-genus-image sector: a bound on the seed degree of that fiber suffices.

When the source Hessian package also applies, the spectral consequence of the preceding note becomes

\[
c_H^2(HF)^2\,\frac{c_2(X_0)E-c_2(X_k)E_k}{H^2E}
\ge 2(R_F-2)\varepsilon
\tag{FM17}
\]

for an endpoint sufficiently close to the seed null wall. For an accumulating sequence, assume the spectral charge is positive and uniform: \(R_F>2\) and one fixed \(\varepsilon>0\) works throughout. The additional source relation is \(c_2(X_0)E/(H^2E)\to0\). The endpoint Chern bound is at least \(4(g-1)\ge0\), so the ratio multiplying \((HF)^2\) in (FM17) tends to zero. Hence \(HF\to\infty\). This is a fiber-degree escape statement under those explicit hypotheses; when \(R_F=2\), (FM17) has zero right side and gives no such conclusion. It does not prove that these degrees are uniformly bounded as \(E\) varies.

## 6. Why the rational square-zero sector is different

The negative-definiteness assumption in §3 cannot be dropped merely because there are finitely many visible \((-2)\)-curves. On a rational elliptic surface a whole reducible fiber can consist of \((-2)\)-curves and have square zero.

Here is an explicit surface/lattice model. Choose a pencil of plane cubics containing the union of a line and a smooth conic that meet transversely. Take its other generator general enough that the nine base points are distinct, three on the line and six on the conic, and avoid the two intersection points. Blow up the nine points. The resulting rational elliptic surface has fiber class \(f=-K\), and the two indicated fiber components \(r_0,r_1\) satisfy

\[
r_0^2=r_1^2=-2,\qquad r_0r_1=2,\qquad f=r_0+r_1.
\]

Let \(e\) be an exceptional section through one of the three base points on the line. Then

\[
e^2=-1,\quad ef=1,\quad er_0=1,\quad er_1=0.
\]

The two integral reflections \(s_i(x)=x+(xr_i)r_i\) preserve the canonical class. Direct calculation gives

\[
\boxed{\quad (s_0s_1)^n(e)=e+n^2f-nr_1.\quad}
\tag{FM18}
\]

These classes all have square \(-1\) and canonical degree \(-1\), but their numerical norms are unbounded. For \(n\ge1\) they even have the effective expression

\[
e+n^2r_0+(n^2-n)r_1.
\]

This is a projective-surface example and an exact reflection calculation. It is **not** a claim that the reflection words are realized by projective smooth CY3 flops, or that the displayed divisors are irreducible sections. It identifies the precise failure of the finite-lattice argument at a semidefinite root span.

## 7. Sources and current scope

The actual flop and Du Val input is [the preceding proof note](flop-duval-budget.md), with its verified references to Wilson, Toda, inversion of adjunction and relative vanishing. Standard surface ingredients used here are the Hodge index theorem, point-blowup intersection and canonical formulas, the ruled-surface numerical lattice, and the fiber intersection lemma. A primary-author reference for the surface background is Miles Reid, [*Chapters on Algebraic Surfaces*](https://arxiv.org/abs/alg-geom/9602006): §C.1 for Hodge index, Proposition C.2.1 and Theorem C.2.2 for point blowups and factorization, Theorem C.3.1 for minimal ruled models, and §C.4.1 for the ruled fibers. These statements were checked directly. The fiber lemma is also linked at its statement in §3. The finite-state argument, norm estimate, higher-width-zero reflection proof and \(2n\)-class transport are the deductions supplied in this note.

The results leave rational seed resolutions with nonpositive canonical square, nonnormal seed primes, mixed-sign paths, and reducible flopping loci outside the stated conclusions. Even within the closed sectors, a fixed-prime bound is not a uniform bound over all primes on a fixed threefold. No unrestricted deformation-finiteness conclusion follows at this stage.
