# An actual fibration switch removes the elliptic numerical-kernel obstruction

Date: 2026-10-28 (America/Los_Angeles). Fourth batch of the same attempt. Status: the bounded-base-Chern selector now applies to every nontrivial fibration of a smooth strict projective Calabi–Yau threefold. The new elliptic step constructs actual regular translations, extracts a nef isotropic base class from their cubic polynomial, proves that class semiample using surface geometry, and switches to an actual abelian surface pencil. A uniform cost bound over all ordinary models remains open.

The main consequence is Theorem 4 in §6. The extra numerical kernel is handled by a proved auxiliary fibration, not by imposing bounds on its coordinates or assuming an orbit limit is semiample.

## 1. Statement

Let
\[
f:Y\longrightarrow B
\]
be a projective contraction from a smooth strict projective Calabi–Yau threefold onto a normal projective surface. Its smooth generic fibre is a genus-one curve, possibly without a rational point. Set
\[
K=\ker\bigl(N^1(Y)_{\mathbb R}\longrightarrow
                 N^1(Y/B)_{\mathbb R}\bigr),\qquad
K_0=f^*N^1(B)_{\mathbb R},\qquad c_0=c_2(Y).
\tag{1}
\]
The inclusion \(K_0\subseteq K\) is automatic. It is the reverse inclusion that matters for [fibre-chern-selection.md](fibre-chern-selection.md).

**Theorem 1.** If \(K\ne K_0\), there is a nonzero rational nef class \(Q\in N^1(B)_{\mathbb Q}\) such that
\[
\boxed{Q^2=0,\qquad c_0(f^*Q)=0.}
\tag{2}
\]
More precisely, for any integral \(D\in K\setminus K_0\) and any ample integral \(A\) on \(Y\), one can choose an actual \(g\in\operatorname{Aut}(Y/B)\), acting trivially on all of \(N^1(Y/B)\), such that
\[
E=(g^*-I)A\in K,\qquad
P=(g^*-I)E=f^*Q\ne0,
\tag{3}
\]
and, for every integer \(n\),
\[
(g^{n})^*A=A+nE+\binom n2P.
\tag{4}
\]
The class \(E\) is a positive multiple of \(D\) modulo \(K_0\). Thus the class in (2) comes from actual global re-marking data, not from a formal unipotent matrix.

**Corollary 2.** Each of the following conditions implies \(K=K_0\):

1. \(\rho(B)=1\).
2. No nonzero rational nef class on \(B\) satisfies both equations in (2).
3. The functional \(Q\mapsto c_0(f^*Q)\) is strictly positive on the nonzero rational nef classes of \(B\).

Condition 2 is the precise geometric obstruction detected by the proof. Condition 3 is a convenient sufficient version. No claim is made that it holds for every elliptic fibration.

## 2. Vertical classes inside the numerical kernel

The base is klt by the canonical bundle formula in [Ambro, Theorem 0.2](https://arxiv.org/pdf/math/0308143). A klt surface is \(\mathbb Q\)-factorial.

We will use
\[
K\cap\{\text{classes represented by vertical divisors}\}=K_0.
\tag{5}
\]
Here a vertical divisor has no component dominating \(B\). To prove the nontrivial inclusion, let \(V\) be such a divisor, numerically trivial over \(B\). Choose an effective Cartier divisor \(C\) on \(B\), with sufficient multiplicity along the images of its negative components, so that
\[
V+f^*C\ge0.
\]
For components mapping to points, choose a Cartier divisor through each point and increase its multiplicity. There are only finitely many components, so this is a finite choice. The resulting pseudoeffective divisor is still numerically trivial on every contracted curve. [Lehmann, Theorem 1.2](https://arxiv.org/pdf/1109.4382) makes its numerical class a pullback. Subtract \(f^*C\) to obtain (5).

All vector spaces and maps in (1) are rational. Accordingly, pullbacks obtained for rational input can be taken in \(f^*N^1(B)_{\mathbb Q}\).

The distinction between the two kernels is essential. A divisor in \(K\) restricts to a degree-zero line bundle on the generic fibre; it need not itself be vertical. The next step produces an actual translation from that line bundle before (5) is used.

## 3. Realizing a kernel direction by a regular translation

Let \(\eta\) be the generic point of \(B\), and \(J_\eta\) the Jacobian of the genus-one torsor \(Y_\eta\). Translation by \(J_\eta\) acts on \(Y_\eta\). The ample line bundle \(A_\eta\) gives the polarization isogeny
\[
\lambda_{A_\eta}:J_\eta\longrightarrow\operatorname{Pic}^0(Y_\eta),
\qquad u\longmapsto t_u^*A_\eta-A_\eta.
\tag{6}
\]
An isogeny over the ground field has a quasi-inverse up to a positive integer multiplication. Hence the point represented by \(D_\eta\) has a positive multiple in the image of (6) on ground-field points. Choose the corresponding actual translation \(t\). It gives an actual birational selfmap \(g_0\in\operatorname{Bir}(Y/B)\) with
\[
g_0^*A-A\sim mD+V,\qquad m>0,\quad V\text{ vertical}.
\tag{7}
\]
This is also the polarization construction used in the proof of [Kawamata, Lemma 3.5](https://arxiv.org/pdf/alg-geom/9701006), including the case with no section. Translation acts trivially on degree-zero line-bundle classes, so for every \(D'\in K\),
\[
g_0^*D'-D'\text{ is represented by a vertical divisor}.
\tag{8}
\]

Write \(W=N^1(Y/B)_{\mathbb R}\), and let \(V_{\mathrm{vert}}\subset W\) be the span of relative vertical classes. Kawamata's Lemma 3.5 says that the image of
\[
\operatorname{Bir}(Y/B)\longrightarrow\operatorname{GL}(W_{\mathbb Z})
\]
contains a finite-index free abelian subgroup acting properly discontinuously by translations on
\[
\mathcal W=\{w\in W/V_{\mathrm{vert}}:\deg w=1\}.
\tag{9}
\]
In particular, this subgroup has no nonidentity element acting trivially on \(\mathcal W\): a nontrivial element would have infinite order and an infinite point stabilizer.

Take a positive power of \(g_0\) whose relative representation lies in that subgroup. Equation (7) says its displacement at the class of \(A/\deg A_\eta\) in (9) is zero, since \(D\in K\) and \(V\) is vertical. Thus that power acts trivially on all of \(W\), not merely on its quotient. Denote this actual selfmap by \(g\).

The relative class of \(g^*A\) now equals that of \(A\) and is relatively ample. The relative ample chambers therefore coincide. [Kawamata, Lemma 1.5](https://arxiv.org/pdf/alg-geom/9701006), or the relative Proj of the same section algebra, shows that \(g\) is an actual regular automorphism over \(B\).

Taking powers in (7) still gives a positive multiple of \(D_\eta\), because translation acts trivially on \(\operatorname{Pic}^0(Y_\eta)\). Its vertical remainder lies in \(K\), and hence in \(K_0\) by (5). We have proved
\[
g^*A-A=aD+f^*R,\qquad a>0,\quad R\in N^1(B)_{\mathbb Q}.
\tag{10}
\]
Similarly, (8), triviality of the relative action, and (5) give
\[
(g^*-I)K\subseteq K_0,\qquad (g^*-I)K_0=0.
\tag{11}
\]
Equations (3)–(4) follow from (10)–(11) by the binomial formula. Notice that regularity was proved before using cubic or Chern invariance; there is no circular inference from those invariants.

## 4. The quadratic orbit term is nef and isotropic

Every \((g^n)^*A\) is ample. Dividing (4) by \(n^2\) and taking \(n\to+\infty\) gives
\[
\frac12P\in\operatorname{Nef}(Y).
\tag{12}
\]
If \(P=0\), division by \(n\) as \(n\to+\infty\) and by \(-n\) as \(n\to-\infty\) would put both \(E\) and \(-E\) in the nef cone. That cone is pointed, so \(E=0\), contrary to (10) and \(D\notin K_0\). Thus \(P\ne0\). Pullback along a surjective projective morphism detects nefness, so \(Q\ne0\) is nef on \(B\).

Because \(E\in K\), its generic-fibre degree is zero. Projection gives, for any base divisors \(Q_1,Q_2\),
\[
E\,f^*Q_1\,f^*Q_2=0.
\tag{13}
\]
Also \(P^3=0\), since the base is a surface. As \(g^*E=E+P\) and \(g^*P=P\), invariance of the mixed cubic \(EAP\) gives
\[
EAP=(E+P)(A+E)P
      =EAP+E^2P+AP^2,
\]
where (13) removes \(EP^2\). Therefore
\[
E^2P=-AP^2.
\tag{14}
\]

The cube of (4) is the constant polynomial \(A^3\). Its coefficient of \(n^4\) is
\[
\frac34AP^2+\frac32E^2P=-\frac34AP^2.
\tag{15}
\]
Terms involving \(EP^2\) or \(P^3\) vanish by (13). Equations (14)–(15) force \(AP^2=0\). Since
\[
AP^2=\deg(A_\eta)\,Q^2,\qquad \deg(A_\eta)>0,
\tag{16}
\]
we obtain \(Q^2=0\).

Finally, \(c_0\) is invariant under the regular automorphism \(g\). Applying it to (4) gives the polynomial identity
\[
c_0(A)=c_0(A)+n\,c_0(E)+\binom n2c_0(P).
\]
Thus \(c_0(P)=0\), proving (2). This argument also gives \(c_0(E)=0\), but no bound for the Chern forms of arbitrary other models is inferred from that equality.

If \(\rho(B)=1\), every nonzero nef class is a positive multiple of an ample class and has positive square. Hence (2) is impossible, proving Corollary 2.

## 5. The orbit limit gives an actual abelian surface pencil

The strictness of \(Y\) and the geometry of the base now turn (2) into a morphism. This is stronger than a statement about a real cone boundary.

**Lemma 3.** Every nonzero rational nef class \(Q\) on this base with \(Q^2=0\) has a semiample Cartier multiple. For the particular class in Theorem 1, its morphism gives a factorization
\[
Y\xrightarrow{f}B\xrightarrow{h}\mathbb P^1
\tag{17}
\]
whose general fibre is an abelian surface.

**Proof.** Apply [Ambro, Theorem 0.2, restated and proved as Theorem 4.1](https://arxiv.org/pdf/math/0308143), with boundary zero on \(Y\) and \(\omega=0\) on \(B\). There exists an **effective** rational boundary \(\Delta_B\) such that
\[
(B,\Delta_B)\text{ is klt},\qquad
K_B+\Delta_B\sim_{\mathbb Q}0.
\tag{18}
\]
Effectivity is part of the log-variety statement and is explicit at the end of Ambro's proof. It is needed for the Riemann–Roch inequality below.

Let \(\pi:\widetilde B\to B\) be a smooth projective resolution. Resolving the dominant rational map \(Y\dashrightarrow\widetilde B\) gives a smooth projective variety birational to \(Y\) dominating \(\widetilde B\). Pullback of holomorphic one-forms and two-forms is injective along that dominant map. Both spaces vanish on a smooth birational model of the strict \(Y\). Thus
\[
h^1(\widetilde B,\mathcal O_{\widetilde B})
=h^2(\widetilde B,\mathcal O_{\widetilde B})=0,\qquad
\chi(\mathcal O_{\widetilde B})=1.
\tag{19}
\]
The klt singularities of \(B\) are rational, so the same Euler characteristic holds on \(B\).

Choose a Cartier divisor \(D\) representing a positive integral multiple of \(Q\). It is nef, nonzero, and \(D^2=0\). On \(\widetilde B\), Riemann–Roch and the projection formula give
\[
\chi(\widetilde B,\mathcal O_{\widetilde B}(m\pi^*D))
=1-\frac m2D K_B
=1+\frac m2D\Delta_B\ge1.
\tag{20}
\]
The intersection of \(K_{\widetilde B}-m\pi^*D\) with a fixed ample class is negative for large \(m\), since \(\pi^*D\) is a nonzero nef class. Hence its space of sections is zero, and Serre duality gives \(h^2(m\pi^*D)=0\). Equation (20) supplies a nonzero section of some positive multiple of \(D\); sections descend since \(\pi_*\mathcal O_{\widetilde B}=\mathcal O_B\). Choose an effective \(E_B\sim mD\).

Take a small positive rational \(\epsilon\) such that
\((B,\Delta_B+\epsilon E_B)\) is klt. Its log canonical divisor is nef and satisfies
\[
K_B+\Delta_B+\epsilon E_B
\sim_{\mathbb Q}\epsilon mD.
\]
The surface log abundance theorem, for example [Fujino, Theorem 6.1](https://www.math.kyoto-u.ac.jp/~fujino/logsurface27.pdf), makes this divisor semiample. Thus \(D\) is semiample. This proves the required semiampleness from the specific surface hypotheses; no threefold nef-abundance conjecture is used.

Its Stein-factorized morphism \(h:B\to C\) has one-dimensional image because \(D\ne0\) and \(D^2=0\). Equation (19) implies \(C\simeq\mathbb P^1\). The composite in (17) has connected fibres. Its smooth general fibre \(S\) has \(K_S\sim0\) by adjunction, and its divisor class \(F'\) is a positive rational multiple of \(f^*Q\). For the class constructed in Theorem 1,
\[
c_2(S)=c_2(Y)F'=0.
\tag{21}
\]
The classification of smooth projective surfaces with trivial canonical bundle then makes \(S\) an abelian surface. This proves the lemma. \(\square\)

In particular, an extra elliptic numerical-kernel direction forces an actual abelian surface pencil on the same smooth threefold. It also follows that if \(Y\) has no abelian surface fibration, every elliptic fibration on it satisfies \(K=K_0\).

## 6. Bounded-base-Chern selection for every nontrivial fibration

**Theorem 4.** Let \(f:Y\to B\) be any projective contraction from a smooth strict projective Calabi–Yau threefold, with \(0<\dim B<3\). Fix an ample integral \(A_B\), set \(L=f^*A_B\), and prescribe a finite integer \(M\). Then
\[
\boxed{
\#\{X/\simeq:\ \exists\phi:X\dashrightarrow Y,\
               c_2(X)\phi^*L\le M\}<\infty.
}
\tag{22}
\]
No numerical-kernel, finite-group, virtually regular-group, or section hypothesis is imposed.

**Proof.** If \(\dim B=1\), its general fibre is K3 or abelian. The K3 case is [fibre-chern-selection.md](fibre-chern-selection.md); the abelian case is [kernel-translation.md](kernel-translation.md). Replacing the fibre class by its fixed positive multiple \(L\) does not affect the finite-sector conclusion.

Let \(\dim B=2\). If \(K=K_0\), the original bounded-base-Chern theorem applies directly. Otherwise fix once the actual abelian surface pencil of Lemma 3. Write its fibre class as
\[
F'=r f^*Q,\qquad r>0\text{ rational}.
\]
Choose an integer \(n>0\) for which \(nA_B-rQ\) is ample. Movable Chern nonnegativity on every marked smooth model gives
\[
0\le c_\phi(F')\le n c_\phi(L)\le nM.
\tag{23}
\]
The same initial marking \(\phi\) therefore belongs to a bounded-fibre-Chern sector of the **actual** abelian surface fibration. Its translation reduction, shifted antichain and finite atlas from [kernel-translation.md](kernel-translation.md) apply. This proves (22). \(\square\)

The fibration switch and the factor \(n\) in (23) are fixed by the seed geometry. The argument does not alter the target model in order to remove its base defects. It changes the auxiliary fibration used to choose an actual marking.

For a fixed marking \(Y\dashrightarrow Z\) and the original very ample integral \(H\) on \(Z\), the finite atlas gives actual selected markings \(\theta:X\dashrightarrow Z\), one common general seed member, and a positive rational coefficient with
\[
T\in|\theta^*H|,\qquad (X,\varepsilon T)\text{ lc}.
\tag{24}
\]
There is no scaling of \(H\) and no normality or smoothness requirement on \(T\). The actual-pair bridge bounds all virtual hyperplane degrees by \(\lfloor2/\varepsilon\rfloor\), and the fixed-seed budget bounds first-twist cohomology and Chern correction.

The mixed-intersection inequality in [horizontal-selection.md](horizontal-selection.md) gives an additional concrete entry criterion for (22): if an integral ample \(A_X\) has seed transform \(A\) with \(L A^2\le D\), then
\[
c_\phi(L)\le c_0(L)+2(D-1).
\tag{25}
\]
Thus every bounded mixed-degree sector has actual lc selection for every nontrivial fibration, with no extra kernel hypothesis.

## 7. The remaining absolute selection problem

Theorems 1 and 4 remove the additional numerical-kernel obstruction and the restriction to K3 fibres. They do not establish a common finite \(M\) that covers every ordinary model. If \(X_j\) are pairwise nonisomorphic models of this seed, Theorem 4 implies
\[
\min_{\phi:X_j\dashrightarrow Y}c_\phi(L)\longrightarrow\infty.
\tag{26}
\]
The minimum exists because the values are nonnegative integers. The conclusion allows the whole absolute birational group when choosing markings.

Maps preserving the fixed fibration also preserve \(L\) when they are over the identity of its base. The kernel translations therefore choose representatives within a cost level; they cannot themselves lower that level. The auxiliary abelian pencil switch controls that level through (23), but does not provide a uniform upper bound across all models.

The unrestricted task still needs an absolute mechanism covering the unbounded horizontal-cost regime. Bounded representatives across all birational classes are a separate global input. The available alternating-component comparison applies when a selector covers an entire fixed birational class; the finite sectors here alone do not supply that coverage.
