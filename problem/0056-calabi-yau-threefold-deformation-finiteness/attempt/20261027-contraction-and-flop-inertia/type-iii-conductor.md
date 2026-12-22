# A normalization defect formula for type-III Chern degree

Date: 2026-10-27. Status: new derived result with a complete argument, pending independent mathematical review. The unrestricted deformation-finiteness problem remains unresolved. No universal prime-divisor bound is asserted.

Third-batch continuation: [quadratic conductor](type-iii-quadratic-conductor.md) proves that in actual degree-two Stein type the normalization is already a smooth P¹-bundle, so the q term below vanishes. It controls the section self-intersection when the full conductor morphism is locally free quadratic, a condition proved equivalent to smoothness of the image curve. The unrestricted singular-image case remains open.

Seventh-batch continuation: the [critical-Hilbert proof](type-iii-smooth-image.md) closes the degree-two singular-image sector: \(C\) is smooth, its vertical conductor vanishes, and \(c_2E\ge-2\). The degree-one conductor formula and its unresolved higher-type deficit below remain unchanged; no universal all-prime estimate is inferred.

Eighth-batch continuation: [the degree-one conic-normalization theorem](type-iii-conic-normalization.md) strengthens the vertical square budget. Minimality forces all coefficients to be one; the conductor is pulled back from the normalized base, the normalized surface is Du Val, and it is a flat Gorenstein conic bundle. The residual integer is its discriminant degree. This classifies the normalization and leaves the higher-type gluing to the image curve as the remaining degree-one issue.

## Goal and source boundary

The pinned source is `TheorySwampland/calabi-yau-threefold`, commit `8fd695b4692cba500887221f9a827c61d0c0cb93`, unit `research/calabi-yau-threefold-deformation-finiteness`.

Its [Euler correction](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-type-iii-euler-correction.md) supplies

\[
2E^3+c_2(X)E=12(1-p_a(C)).
\tag{N1}
\]

The gap is a replacement for the old smooth-base cube estimate when the reduced image curve is singular. The result below expresses the exact additional quantity that would have to compensate its arithmetic-genus defect. It uses neither log canonicity of \((X,E)\) nor a classification of arbitrary nonnormal exceptional surfaces.

## Setup

Let \(f:X\to Y\) be a primitive projective crepant divisorial contraction from a smooth projective threefold with \(K_X\simeq\mathcal O_X\). Let its exceptional prime \(E\) have reduced integral image curve \(C\). Write

\[
\tau:C^{\mathrm n}\to C,\qquad
g=g(C^{\mathrm n}),\qquad
\delta=\ell(\tau_*\mathcal O_{C^{\mathrm n}}/\mathcal O_C).
\]

Thus \(p_a(C)=g+\delta\). Let \(\nu:E^{\mathrm n}\to E\) be the normalization and \(\mu:S\to E^{\mathrm n}\) its minimal resolution. The normalizations and resolutions are projective.

Set

\[
M=(\nu\mu)^*(E|_E)=(\nu\mu)^*K_E.
\tag{N2}
\]

In particular \(M^2=E^3\). Canonical divisors are chosen compatibly through normalization, so that the divisor

\[
B=M-K_S
\tag{N3}
\]

has the usual effective conductor as its nonexceptional part. The coefficients of \(B\) are integral.

## Theorem

There is a smooth connected curve \(T\), a finite morphism \(T\to C^{\mathrm n}\) of degree \(e\in\{1,2\}\), and a morphism \(h:S\to T\) with general fiber \(\mathbb P^1\). Moreover:

1. The normal surface \(E^{\mathrm n}\) has rational singularities, and \(B\) is effective.
2. Contracting vertical \((-1)\)-curves gives a ruled surface \(S_0\to T\). For the successive contractions there are integers \(a_j\), and \(q=\sum_j a_j^2\geq0\).
3. If \(e=1\), then \(T=C^{\mathrm n}\), \(B\) is vertical, and its pushforward to \(S_0\) has the form \(\sum_p b_pF_p\), with \(b=\sum_p b_p\geq0\). The exact identities are

\[
\boxed{E^3=8(1-g)-4b-q,}
\qquad
\boxed{c_2(X)E=4(g-1)-12\delta+8b+2q.}
\tag{N4}
\]

4. If \(e=2\), write \(r\) for the total ramification degree of \(T\to C^{\mathrm n}\). The pushforward of \(B\) has the form

\[
B_0=D_0+\sum_p b_pF_p,
\]

where \(D_0\) is a section of \(S_0\to T\), \(b=\sum_pb_p\geq0\), and \(d=D_0^2\). Then

\[
\boxed{E^3=4(1-g(T))-d-2b-q,}
\]

\[
\boxed{c_2(X)E=4(g-1)-12\delta+4r+2d+4b+2q.}
\tag{N5}
\]

The choices of a ruled model can change \(b,q\), and in the double-cover case also \(d\). The displayed combinations are independent of those choices because they equal the intrinsic cubic and Chern degrees.

### Consequence in the generically geometrically integral sector

When \(e=1\),

\[
c_2(X)E\geq4(g-1)-12\delta\geq-4-12\delta.
\tag{N6}
\]

In particular, if the image curve is smooth and the generic fiber of \(E\to C\) is geometrically integral, then \(c_2(X)E\geq-4\), even if \(E\) is nonnormal at special fibers and \((X,E)\) is not log canonical. This is a larger scope than the normal-exceptional-surface case.

## Proof

### The generic conic and the Stein base

The source Euler correction proves, by relative vanishing and the ideal sequence of \(E\),

\[
f_*\mathcal O_E=\mathcal O_C,
\qquad R^if_*\mathcal O_E=0\quad(i>0).
\tag{N7}
\]

Let \(K=\mathbb C(C)\). The generic fiber \(E_\eta\) is an integral projective Gorenstein curve over \(K\). Integrality follows by localizing the integral surface \(E\); Gorensteinness follows because \(E\) is a Cartier divisor in a smooth threefold, and the generic fiber is obtained by base change over the smooth generic point of \(C\). Equation (N7) gives

\[
H^0(E_\eta,\mathcal O)=K,
\qquad H^1(E_\eta,\mathcal O)=0.
\]

An integral proper Gorenstein genus-zero curve is a plane conic; see [Stacks, Lemma 53.10.3](https://stacks.math.columbia.edu/tag/0C6L). There are two possibilities in characteristic zero.

* The conic is smooth and geometrically integral. Its normalization has constant field \(K\).
* The conic has rank two and is integral over \(K\), but splits into two lines over a quadratic extension \(K'/K\). Its normalization is \(\mathbb P^1_{K'}\).

A rank-one conic is nonreduced and cannot occur. Take \(T\) to be the smooth normalization of \(C^{\mathrm n}\) in the constant field of the normalized generic fiber. It has degree \(e=1\) or \(2\) as asserted. The resulting smooth surface \(S\) has connected general fiber of genus zero over \(T\). A smooth conic over the function field of a complex curve is split by Tsen's theorem. Equivalently, the standard ruled-surface theorem gives a relative minimal model which is a \(\mathbb P^1\)-bundle over \(T\).

This argument classifies only the generic curve. It makes no assertion that every special fiber of \(E\to C\) is a conic or that the image curve is smooth.

### Rationality of the normalized surface singularity

The morphism \(E^{\mathrm n}\to C\) has Stein factor \(T\), so write it as \(\bar h:E^{\mathrm n}\to T\) followed by the finite map to \(C\). For a ruled smooth surface, including any sequence of point blowups on fibers,

\[
h_*\mathcal O_S=\mathcal O_T,
\qquad R^1h_*\mathcal O_S=0.
\]

Apply the Leray sequence for \(h=\bar h\mu\). Since the fibers of \(\bar h\) have dimension at most one,

\[
0\to R^1\bar h_*\mathcal O_{E^{\mathrm n}}
\to R^1h_*\mathcal O_S
\to \bar h_*R^1\mu_*\mathcal O_S
\to R^2\bar h_*\mathcal O_{E^{\mathrm n}}=0.
\]

The middle term is zero. Thus \(R^1\bar h_*\mathcal O_{E^{\mathrm n}}=0\), and \(\bar h_*R^1\mu_*\mathcal O_S=0\). The sheaf \(R^1\mu_*\mathcal O_S\) is supported on finitely many points; its direct image under \(\bar h\) can vanish only if it is zero. Hence \(E^{\mathrm n}\) has rational singularities.

### Effectivity of the resolution conductor

Finite normalization duality for the Gorenstein surface \(E\) gives

\[
\nu^*\omega_E\simeq
\omega_{E^{\mathrm n}}(\Delta)
\quad\text{in codimension one},\qquad \Delta\geq0.
\tag{N8}
\]

Here \(\Delta\) is the conductor divisor; see [Kollár, *Duality and normalization*, §4, (48.1) and Lemma 50](https://arxiv.org/abs/1811.00042). No semi-log-canonical hypothesis is part of this formula. On \(S\), the nonexceptional coefficients of \(B=M-K_S\) are therefore nonnegative.

For an exceptional irreducible curve \(Z\) of the minimal resolution \(\mu\), \(MZ=0\). Minimality rules out an exceptional smooth rational \((-1)\)-curve. By adjunction,

\[
K_SZ=2p_a(Z)-2-Z^2\geq0,
\]

so \(BZ\leq0\). Suppose that \(B\) has a negative part \(B_-\ne0\). Its support is entirely \(\mu\)-exceptional. Write \(B=B_+-B_-\) with disjoint effective supports. The exceptional intersection form is negative definite, while two effective divisors with no common component have nonnegative intersection. Therefore

\[
BB_-=B_+B_--B_-^2>0.
\]

But \(BZ\leq0\) on each component of \(B_-\) gives \(BB_-\leq0\), a contradiction. Thus \(B\geq0\).

If \(e=1\), the generic conic is smooth, so the normalization conductor and the resolution exceptional locus lie in special fibers. Hence \(B\) is vertical. If \(e=2\), the restriction of the dualizing sheaf of the generic conic to either geometric line has degree \(-1\). Thus, for a general fiber \(F\) of \(S\to T\),

\[
MF=-1,\qquad K_SF=-2,\qquad BF=1.
\tag{N9}
\]

Consequently the horizontal part of \(B\) has one component, of coefficient one and degree one over \(T\).

### Ruled contraction and the square budget

Choose any sequence of vertical \((-1)\)-curve contractions

\[
S=S_n\xrightarrow{\sigma_n}S_{n-1}\to\cdots\to S_0,
\]

ending at a \(\mathbb P^1\)-bundle over \(T\). Let \(M_j\) and \(B_j\) be the respective pushforwards of \(M\) and \(B\). Then \(M_j=K_{S_j}+B_j\), and every \(B_j\) is effective. If \(Z_j\) is the curve contracted by \(\sigma_j\), there is an integer \(a_j\) such that

\[
M_j=\sigma_j^*M_{j-1}+a_jZ_j.
\]

Since \(Z_j^2=-1\),

\[
M_j^2=M_{j-1}^2-a_j^2,\qquad
M^2=M_0^2-q,\qquad q=\sum_ja_j^2.
\tag{N10}
\]

No sign condition on \(a_j\) is needed. In particular, there is no hidden claim that anti-nefness persists through arbitrary contractions on the ruled resolution.

For \(e=1\), effectivity and verticality give \(B_0=\sum_pb_pF_p\), with integral \(b_p\geq0\). The ruled-surface identities

\[
K_{S_0}^2=8(1-g),\qquad K_{S_0}F_p=-2,\qquad F_p^2=0
\]

give \(M_0^2=8(1-g)-4b\). Combining with (N10) proves the first part of (N4); (N1) proves its second part.

For \(e=2\), the horizontal part pushes forward to a section \(D_0\), so \(B_0=D_0+\sum_pb_pF_p\). Put \(t=g(T)\). Adjunction on the smooth section gives

\[
K_{S_0}D_0=2t-2-d.
\]

Therefore

\[
(K_{S_0}+D_0+bF)^2=4(1-t)-d-2b.
\]

Equation (N10) proves the first part of (N5). Riemann–Hurwitz gives \(t=2g-1+r/2\); substitution into (N1) proves the Chern formula. This completes the proof.

## Exact cohomological defect

Let

\[
Q=\nu_*\mathcal O_{E^{\mathrm n}}/\mathcal O_E.
\]

By the rationality argument, \(R^1(f\nu)_*\mathcal O_{E^{\mathrm n}}=0\). Pushing forward the normalization sequence and using (N7) gives

\[
f_*Q=\mathcal O_T/\mathcal O_C,\qquad R^1f_*Q=0,
\tag{N11}
\]

where \(\mathcal O_T\) means the finite pushforward along \(T\to C\). Consequently

\[
\chi(Q)=p_a(C)-g(T).
\tag{N12}
\]

For \(e=1\), \(f_*Q=\tau_*\mathcal O_{C^{\mathrm n}}/\mathcal O_C\) has length \(\delta\), and

\[
\boxed{\chi(Q)=\delta.}
\tag{N13}
\]

The surface normalization has no residual geometric-genus correction. Nevertheless, (N13) alone does not compare \(\delta\) with the conductor square budget \(4b+q\). A nonzero sheaf on a fiber can be acyclic, and the blowdowns used to form \(b\) can contract components of the conductor. The base-curve conductor cannot simply be pulled back and identified with the surface conductor.

### The conductor scheme Euler identity

In the \(e=1\) sector one can retain an additional exact term. Let \(I\) be the conductor ideal, viewed both on \(E\) and on \(E^{\mathrm n}\), and let \(D\subset E\) be the conductor subscheme. Set \(s=\sum_j a_j\) and \(u=h^0(D,\mathcal O_D)\), with \(u=0\) if \(D\) is empty. Then

\[
\boxed{\delta=b+\frac{q-s}{2}-u,\qquad u\geq0.}
\tag{N16}
\]

To prove this, normalization duality identifies the conductor on \(E^{\mathrm n}\) with \(\omega_{E^{\mathrm n}}\otimes\nu^*\omega_E^{-1}\). Rationality of the normalized surface singularity and duality for its resolution give

\[
R\mu_*\mathcal O_S(-B)=I.
\]

Here the equality is in the derived category and the right side is concentrated in degree zero. Surface Riemann–Roch therefore gives

\[
\chi(I)=\chi(\mathcal O_S)+\frac{B(B+K_S)}2
=\chi(\mathcal O_S)+\frac{MB}{2}.
\]

Since the conductor is vertical in this sector, \(D\) maps to finitely many points of \(C\). The ideal sequence and (N7), together with the relative cohomological dimension bound \(R^2f_*I=0\), give \(R^1f_*\mathcal O_D=0\). Hence \(H^1(D,\mathcal O_D)=0\) and \(\chi(\mathcal O_D)=u\). The sequence of \(D\) now yields

\[
u=\chi(\mathcal O_E)-\chi(I)=-\delta-\frac{MB}{2}.
\]

At each ruled contraction, \(B_j=\sigma_j^*B_{j-1}+(a_j-1)Z_j\), so

\[
M_jB_j=M_{j-1}B_{j-1}-a_j(a_j-1).
\]

Using \(M_0B_0=-2b\) gives (N16). In particular,

\[
2\delta\leq2b+q-s.
\tag{N17}
\]

This is a genuine conductor constraint, but it is weaker than the compensation required in (N14). Substitution into (N14) shows that the missing estimate can equivalently be written

\[
6u\geq2b+2q-3s-2g-1.
\tag{N18}
\]

No bound of this strength for the full nonreduced conductor scheme is proved here. Formula (N16) keeps its contribution explicit, rather than replacing it by the number of reduced conductor components.

## What would repair the old lower bound

In the \(e=1\) sector, the exact equivalence is

\[
c_2(X)E\geq-6
\quad\Longleftrightarrow\quad
\boxed{4b+q\geq6\delta-2g-1.}
\tag{N14}
\]

The stronger classical-normalization bound \(c_2(X)E\geq4(g-1)\) is equivalent to \(4b+q\geq6\delta\). Thus the genuinely missing statement is a conductor compensation inequality, not a replacement of \(g\) by \(p_a\) in a ruled-surface formula.

In the \(e=2\) sector, the corresponding exact target is

\[
2r+d+2b+q\geq6\delta-2g-1.
\tag{N15}
\]

The term \(d\) has no positivity from the argument above. It must not be dropped. The familiar smooth-image nonnormal example with normalization \(\mathbb F_3\), conductor its negative section, and degree-two base map has \(g=\delta=b=q=0\), \(r=2\), \(d=-3\); (N5) gives \(E^3=7\) and \(c_2E=-2\), in agreement with the classical formulas. This is a consistency specialization, not an exhaustion of the double-cover sector.

## The Brown–Wemyss example

[Brown–Wemyss, Example 9.13 and Proposition 9.14](https://arxiv.org/html/2610.31073v1) have reduced image parametrized by \((s^3,s^4,s^5,0)\), so its local normalization defect is \(\delta=2\). The pinned source has already computed its non-log-canonical exceptional surface. No compactification preserving all required CY hypotheses is presently supplied.

At a nonzero parameter \(s\), the transverse quadratic form of

\[
x^5-3x^2yz+xy^3+z^3-t^2
\]

has rank three: the first three Hessian coordinates are congruent by diagonal rescaling to

\[
\begin{pmatrix}14&-3&-6\\-3&6&-3\\-6&-3&6\end{pmatrix},
\]

which has rank two, and the \(t\)-entry adds one. Thus the generic transverse singularity is \(A_1\), consistent with the geometrically integral generic-fiber sector. If a compact realization had no additional singular image points and rational normalization, (N4) would give

\[
c_2E=-28+8b+2q.
\]

The former \(-6\) bound would then require \(4b+q\geq11\). Neither the local value \(\delta=2\) nor the local tacnode computation determines the global \(b,q\). No numerical counterexample is inferred.

## Research consequence

The singular-image gap has been converted into an exact surface inequality. The generic-fiber dichotomy and the rationality of the normalized surface allow all nonnormality to be recorded by an effective conductor on a ruled resolution. In the geometrically integral sector, this yields the unconditional bound (N6) and recovers the classical lower bound whenever the image is smooth. In the singular-image sector, (N14) is the remaining obstruction; for the generic double-line sector, it is (N15).

No conclusion here reinstates the source's unrestricted negative-prime positive-cube argument, its two-flop shortcut, or its closed-effective-cone Chern–Dickson theorem. They remain conditional on a uniform lower bound over all relevant terminal contractions.

## Reference

* Pinned source Euler correction and singularity correction, commit above; used for (N1), (N7), and the provenance of the withdrawn estimate.
* [The Stacks Project, §53.10](https://stacks.math.columbia.edu/tag/0C6L), especially Lemma 53.10.3 and Lemma 53.10.5; generic genus-zero curve and normalization structure.
* [J. Kollár, with an appendix by H. Dao, *Duality and normalization, variations on a theme of Serre and Reid*, arXiv:1811.00042v2](https://arxiv.org/abs/1811.00042v2), §4; finite normalization/conductor duality. The statement is used in its Gorenstein scope.
* [R. Hartshorne, *Algebraic Geometry*, Chapter V, §§2–3](https://doi.org/10.1007/978-1-4757-3849-0); ruled surfaces, contraction of exceptional curves, and the blowup intersection formula. The numerical calculations used here are displayed in full.
* [G. Brown and M. Wemyss, *The Classification of Smooth 3-fold Flops*, arXiv:2610.31073v1](https://arxiv.org/html/2610.31073v1), Example 9.13, Proposition 9.14 and Remark 9.17; the local singular-image contraction and the scope correction to older classification claims.

No OpenAI input theorem is needed for this note. Its conclusion is a local-to-global Chern-degree reduction within the original research program, not a proof or disproof of deformation finiteness.
